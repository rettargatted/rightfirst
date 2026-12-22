#!/usr/bin/env node
// Measures a page against the thresholds of websites.md. Installs nothing, uses a Chromium-based browser already on the computer; needs Node 22+.
// node measure.mjs <file.html or address> [folder for screenshots]
import {spawn} from 'node:child_process';
import {existsSync, globSync, mkdirSync, mkdtempSync, rmSync, writeFileSync} from 'node:fs';
import {homedir, tmpdir} from 'node:os';
import {join, resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

const [page, folder] = process.argv.slice(2);
if (!page) { console.log('node measure.mjs <page> [folder for screenshots]'); process.exit(2); }
const H = homedir(), app = n => `/Applications/${n}.app/Contents/MacOS/${n}`, shell = '*/{headless_shell,chrome-headless-shell}';
const own = process.env.TASKOUTFIT_BROWSER ?? '';
const bin = [own.replace(/^~/, H), ...globSync([join(H, 'Library/Caches/ms-playwright/chromium*', shell), join(H, '.cache/ms-playwright/chromium*', shell), join(H, '.cache/puppeteer/chrome-headless-shell/*/*/chrome-headless-shell')]),
  app('Google Chrome'), app('Chromium'), app('Microsoft Edge'), app('Brave Browser'), '/usr/bin/google-chrome', '/usr/bin/chromium', '/opt/pw-browsers/chromium'].find(x => x && existsSync(x));
if (!bin) { console.log('No browser found: set TASKOUTFIT_BROWSER to the path of a Chromium-based one. The page was not checked.'); process.exit(3); }

const url = /^(https?|file):/.test(page) ? page : pathToFileURL(resolve(page)).href;
const home = mkdtempSync(join(tmpdir(), 'taskoutfit-'));
// Inside Claude Code's sandbox the browser cannot start its own one; go without it for local pages only.
const local = /^(file:|https?:\/\/(localhost|127\.0\.0\.1)([:/]|$))/.test(url);
const p = spawn(bin, ['--headless', ...(local ? ['--no-sandbox'] : []), '--use-mock-keychain', '--hide-scrollbars', '--enable-unsafe-swiftshader', '--remote-debugging-port=0', '--user-data-dir=' + home, 'about:blank']);
let step = 'start', log = '';
const end = (code, text) => { console.log(text); p.removeAllListeners('exit'); p.once('exit', () => { rmSync(home, {recursive: true, force: true}); process.exit(code); }); p.kill('SIGKILL'); setTimeout(() => process.exit(code), 1500); };
setTimeout(() => end(4, 'The measuring did not finish in 60 seconds, step: ' + step), 60000).unref();
p.on('exit', () => { console.log(/ermission denied|not permitted/.test(log) ? 'The browser is blocked by the sandbox: run the same command outside it.' : 'The browser closed: ' + log.slice(0, 200)); process.exit(4); });
const ws = await new Promise(r => p.stderr.on('data', d => { log += d; const m = log.match(/ws:\/\/\S+/); if (m) r(m[0]); }));
const tabs = await (await fetch(`http://127.0.0.1:${new URL(ws).port}/json`)).json();
const s = new WebSocket(tabs.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(r => { s.onopen = r; });
let id = 0, bytes = 0; const wait = {}, errors = new Set();
s.onmessage = e => {
  const m = JSON.parse(e.data), q = m.params;
  if (m.id) wait[m.id](m);
  else if (m.method === 'Runtime.exceptionThrown') errors.add((q.exceptionDetails.exception?.description ?? q.exceptionDetails.text).split('\n')[0]);
  else if (m.method === 'Runtime.consoleAPICalled' && q.type === 'error') errors.add(q.args.map(a => a.value ?? a.description).join(' ').slice(0, 200));
  else if (m.method === 'Network.loadingFinished') bytes += q.encodedDataLength;
  else if (m.method === 'Log.entryAdded' && q.entry.level === 'error') errors.add((q.entry.text + ' ' + (q.entry.url ?? '')).slice(0, 200));
};
const go = (method, params = {}) => new Promise((ok, no) => { step = method; wait[++id] = m => m.error ? no(new Error(method + ': ' + m.error.message)) : ok(m.result); s.send(JSON.stringify({id, method, params})); });
const run = async fn => { const r = await go('Runtime.evaluate', {expression: `(${fn})()`, returnByValue: true, awaitPromise: true}); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description); return r.result.value; };
const sleep = ms => new Promise(r => setTimeout(r, ms));

const watch = `window.__z = {lcp: 0, cls: 0};
new PerformanceObserver(l => { for (const e of l.getEntries()) __z.lcp = e.startTime; }).observe({type: 'largest-contentful-paint', buffered: true});
new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) __z.cls += e.value; }).observe({type: 'layout-shift', buffered: true});`;

const look = () => {
  const name = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : e.classList[0] ? '.' + e.classList[0] : '') + ' "' + (e.innerText || e.getAttribute('aria-label') || '').trim().slice(0, 25) + '"';
  const seen = e => { const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1 && e.checkVisibility({opacityProperty: true, visibilityProperty: true}); };
  const cv = document.createElement('canvas').getContext('2d', {willReadFrequently: true});
  const rgba = c => { cv.clearRect(0, 0, 1, 1); cv.fillStyle = '#000'; cv.fillStyle = c; cv.fillRect(0, 0, 1, 1); const d = cv.getImageData(0, 0, 1, 1).data; return [d[0], d[1], d[2], d[3] / 255]; };
  const over = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat(1);
  const lum = c => { const [r, g, b] = c.map(v => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; };
  const back = e => { const layers = []; for (let x = e; x; x = x.parentElement) { const st = getComputedStyle(x); if (st.backgroundImage !== 'none' || ['VIDEO', 'CANVAS'].includes(x.tagName)) return null; const c = rgba(st.backgroundColor); if (c[3] > 0) layers.push(c); if (c[3] === 1) break; if (st.position === 'fixed' || st.position === 'absolute') { if (!layers.some(l => l[3] === 1)) return null; } } return layers.reverse().reduce((b, l) => over(l, b), [255, 255, 255, 1]); };
  const poor = [], unsure = []; let texts = 0;
  for (const e of document.querySelectorAll('body *')) {
    if (![...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()) || !seen(e) || e.closest('[aria-hidden=true],:disabled,script,style,noscript')) continue;
    texts++;
    const st = getComputedStyle(e), b = back(e);
    if (!b) { unsure.push(name(e)); continue; }
    const a = lum(over(rgba(st.color), b)), z = lum(b), k = (Math.max(a, z) + .05) / (Math.min(a, z) + .05), px = parseFloat(st.fontSize);
    const need = px >= 24 || (px >= 18.66 && st.fontWeight >= 700) ? 3 : 4.5;
    if (k < need) poor.push(name(e) + ' ' + k.toFixed(2) + ' of ' + need);
  }
  const small = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button]')].filter(e => {
    if (!seen(e)) return false;
    if (e.tagName === 'A' && getComputedStyle(e).display === 'inline' && e.closest('p,li') && e.closest('p,li').innerText.trim() !== e.innerText.trim()) return false; // a link inside a sentence: the WCAG exception
    const r = (e.closest('label') ?? e).getBoundingClientRect(); return r.width < 24 || r.height < 24;
  }).map(e => { const r = e.getBoundingClientRect(); return name(e) + ' ' + Math.round(r.width) + '×' + Math.round(r.height); });
  const d = document, noName = [...d.querySelectorAll('a[href],button')].filter(e => seen(e) && !(e.innerText.trim() || e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || e.title || e.querySelector('img[alt]:not([alt=""]),svg title'))).map(name);
  const field = [...d.querySelectorAll('input:not([type=hidden]):not([type=submit]):not([type=button]),select,textarea')].filter(e => seen(e) && !e.labels?.length && !e.getAttribute('aria-label') && !e.getAttribute('aria-labelledby')).map(name);
  return {poor, unsure, texts, small, noName, field, h1: d.querySelectorAll('h1').length, title: d.title.trim(), view: !!d.querySelector('meta[name=viewport][content*="device-width"]'), lang: d.documentElement.lang, desc: d.querySelector('meta[name=description]')?.content?.trim() ?? '',
    font: [...d.fonts].filter(f => f.status === 'error').map(f => f.family), alt: [...d.images].filter(i => !i.hasAttribute('alt')).length, size: [...d.images].filter(i => seen(i) && !(i.getAttribute('width') && i.getAttribute('height')) && getComputedStyle(i).aspectRatio === 'auto').length};
};
const wide = () => { const w = innerWidth, out = document.documentElement.scrollWidth - w; return {out, who: out > 0 ? [...document.querySelectorAll('body *')].filter(e => e.getBoundingClientRect().right > w + 1).slice(0, 3).map(e => e.tagName.toLowerCase() + (e.classList[0] ? '.' + e.classList[0] : '')) : []}; };
const scroll = async () => { for (let y = 0; y < document.documentElement.scrollHeight && y < 30000; y += innerHeight * .8) { scrollTo({top: y, behavior: 'instant'}); await new Promise(r => setTimeout(r, 120)); } scrollTo({top: 0, behavior: 'instant'}); await new Promise(r => setTimeout(r, 400)); };
const forever = () => document.getAnimations().filter(a => a.playState === 'running' && a.effect?.getComputedTiming().iterations === Infinity).length;

const lines = []; let bad = 0;
const say = (ok, what, list = []) => { if (ok === false) bad++; lines.push(`${ok === null ? '?' : ok ? '✓' : '✗'} ${what}${list.length ? ': ' + list.slice(0, 5).join('; ') + (list.length > 5 ? ` and ${list.length - 5} more` : '') : ''}`); };
try {
  for (const d of ['Runtime', 'Page', 'Network', 'Log']) await go(d + '.enable');
  await go('Network.setCacheDisabled', {cacheDisabled: true});
  await go('Page.addScriptToEvaluateOnNewDocument', {source: watch});
  const open = async (width, height, reduce) => {
    await go('Emulation.setDeviceMetricsOverride', {width, height, deviceScaleFactor: 1, mobile: width < 700 && !reduce});
    await go('Emulation.setEmulatedMedia', {features: [{name: 'prefers-reduced-motion', value: reduce ? 'reduce' : 'no-preference'}]});
    bytes = 0;
    const r = await go('Page.navigate', {url});
    if (r.errorText) throw new Error('the page did not open: ' + r.errorText);
    await sleep(2500);
  };
  for (const [title, width, height] of [['Phone', 390, 844], ['Computer', 1440, 900]]) {
    await open(width, height, false);
    const v = await run(() => __z);
    if (folder) { mkdirSync(folder, {recursive: true}); writeFileSync(join(resolve(folder), title + '-first-screen.png'), Buffer.from((await go('Page.captureScreenshot', {format: 'png'})).data, 'base64')); }
    await run(scroll);
    const cls = (await run(() => __z)).cls, r = await run(look);
    lines.push(`\n${title} ${width}×${height}`);
    say(v.lcp ? v.lcp <= 2500 : null, `LCP ${(v.lcp / 1000).toFixed(2)} s of 2.5 (this computer, not visitors)`);
    say(cls <= .1, `CLS ${cls.toFixed(3)} of 0.1`);
    say(r.poor.length ? false : r.texts > r.unsure.length ? true : null, `contrast: ${r.texts - r.unsure.length} of ${r.texts} texts checked, weak: ${r.poor.length}`, r.poor);
    if (r.unsure.length) say(null, 'background is a picture or gradient, look by eye', r.unsure);
    say(!r.small.length, `press targets under 24×24: ${r.small.length}`, r.small);
    if (width > 700) {
      lines.push('\nPage');
      say(r.h1 === 1, `h1: ${r.h1}`); say(r.view, `meta viewport: ${r.view ? 'present' : 'missing, the page will be tiny on a phone'}`); say(!!r.title, `title: ${r.title || 'missing'}`); say(!!r.lang, `language: ${r.lang || 'not set'}`); say(!!r.desc, `description: ${r.desc ? r.desc.length + ' characters' : 'missing'}`);
      say(!r.font.length, `fonts that failed to load: ${r.font.length}`, r.font); say(!r.alt, `pictures without alt: ${r.alt}`); say(!r.size, `pictures without sizes: ${r.size}`);
      say(!r.noName.length, `buttons and links without a name: ${r.noName.length}`, r.noName); say(!r.field.length, `fields without a label: ${r.field.length}`, r.field);
      if (/^http/.test(url)) say(null, `loaded ${(bytes / 1048576).toFixed(2)} MB`);
    }
    if (folder) writeFileSync(join(resolve(folder), title + '-full.png'), Buffer.from((await go('Page.captureScreenshot', {format: 'png', captureBeyondViewport: true})).data, 'base64'));
  }
  await open(320, 640, true);
  const w = await run(wide), f = await run(forever);
  say(w.out <= 0, `sideways scroll at 320 wide: ${Math.max(0, w.out)} px`, w.who);
  say(f === 0, `endless CSS animations under prefers-reduced-motion: ${f} (check canvas and scripts by eye)`);
  say(!errors.size, `console errors: ${errors.size}`, [...errors]);
  end(bad ? 1 : 0, `${url}\n${lines.join('\n')}\n\nFailed: ${bad}. Not measured: INP, the look, keyboard use, whether buttons work.`);
} catch (e) { end(4, 'The measuring broke off: ' + e.message.split('\n')[0]); }
