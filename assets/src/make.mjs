// Makes the pictures in assets/ from art.html: node make.mjs. Needs Node 22+ and a Chromium-based browser (CHROME=path to it).
// The two fonts are not in the repository: Sofia Sans Extra Condensed as x.ttf and Sofia Sans Condensed as c.ttf, from Google Fonts (SIL OFL 1.1).
import {spawn} from 'node:child_process';
import {mkdtempSync, readFileSync, rmSync, writeFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {dirname, join} from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';
const here = dirname(fileURLToPath(import.meta.url)), home = mkdtempSync(join(tmpdir(), 'art-'));
const b = spawn(process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  ['--headless', '--no-sandbox', '--use-mock-keychain', '--hide-scrollbars', '--allow-file-access-from-files', '--remote-debugging-port=0', `--user-data-dir=${home}`, 'about:blank']);
const limit = setTimeout(() => { console.log('timed out'); b.kill('SIGKILL'); process.exit(1); }, 60000);
let log = '';
const ws = await new Promise(r => b.stderr.on('data', d => { log += d; const m = log.match(/ws:\/\/\S+/); if (m) r(m[0]); }));
const tabs = await (await fetch(`http://127.0.0.1:${new URL(ws).port}/json`)).json();
const s = new WebSocket(tabs.find(t => t.type === 'page').webSocketDebuggerUrl), wait = {}; let n = 0;
await new Promise(r => { s.onopen = r; });
s.onmessage = e => { const m = JSON.parse(e.data); wait[m.id]?.(m.result ?? m.error); };
const call = (method, params = {}) => new Promise(r => { wait[++n] = r; s.send(JSON.stringify({id: n, method, params})); });
const cards = JSON.parse(readFileSync(join(here, '../../fields/professions.json'))).professions.map(({title, ru, group}) => ({title, ru, group}));
await call('Page.enable');
await call('Page.addScriptToEvaluateOnNewDocument', {source: `window.P=${JSON.stringify(cards)}`});
for (const [p, l] of ['cover', 'levels', 'professions'].flatMap(p => [[p, 'en'], [p, 'ru']]).concat([['icon', '']])) {
  await call('Emulation.setDeviceMetricsOverride', {width: 1280, height: 640, deviceScaleFactor: 2, mobile: false});
  await call('Page.navigate', {url: `${pathToFileURL(join(here, 'art.html'))}?p=${p}&l=${l}`});
  await new Promise(r => setTimeout(r, 700));
  const js = async x => (await call('Runtime.evaluate', {expression: x, awaitPromise: true, returnByValue: true})).result.value;
  const height = await js('document.fonts.ready.then(() => Math.ceil(document.body.firstElementChild.getBoundingClientRect().height))');
  console.log(p, l, height, await js('[...document.fonts].map(f => f.status).join()'));
  const shot = await call('Page.captureScreenshot', {format: 'png', captureBeyondViewport: true, clip: {x: 0, y: 0, width: l ? 1280 : 640, height, scale: 1}});
  writeFileSync(l ? join(here, '..', `${p}-${l}.png`) : join(here, '../../.claude-plugin/icon.png'), Buffer.from(shot.data, 'base64'));
}
clearTimeout(limit); b.once('exit', () => { rmSync(home, {recursive: true, force: true}); process.exit(0); }); b.kill();
