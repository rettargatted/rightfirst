// Screenshots of a page at phone and computer size, the size of its content and its console errors. Started by screenshot.sh.
// screenshot.mjs <browser> <address> <folder> ["JS to run before the screenshot"] ["JS to run after a reload"]
import {spawn} from 'node:child_process';
import {mkdirSync, mkdtempSync, rmSync, writeFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join, resolve} from 'node:path';

const [bin, url, folder, js, after] = process.argv.slice(2);
const home = mkdtempSync(join(tmpdir(), 'taskoutfit-'));
// Inside Claude Code's sandbox the browser cannot start its own one; go without it for local pages only.
const local = /^(file:|https?:\/\/(localhost|127\.0\.0\.1)([:/]|$))/.test(url);
const p = spawn(bin, ['--headless', ...(local ? ['--no-sandbox'] : []), '--use-mock-keychain', '--hide-scrollbars', '--remote-debugging-port=0', '--user-data-dir=' + home, 'about:blank']);
let step = 'start', log = '';
const end = (code, text) => {
  console.log(text);
  step = 'end';
  p.once('exit', () => { rmSync(home, {recursive: true, force: true}); process.exit(code); });
  p.kill('SIGKILL');
  setTimeout(() => process.exit(code), 1000);
};
setTimeout(() => end(1, 'no screenshot in 45 seconds, stuck at: ' + step), 45000).unref();
p.on('error', e => { console.log('the browser did not start: ' + e.message); process.exit(4); });
p.on('exit', () => {
  if (step !== 'start') return;
  rmSync(home, {recursive: true, force: true});
  console.log(/ermission denied|not permitted/.test(log) ? "the browser is blocked by Claude Code's sandbox: run the same command outside it" : 'the browser did not start: ' + log.slice(0, 200));
  process.exit(4);
});
const ws = await new Promise(r => p.stderr.on('data', d => { log += d; const m = log.match(/ws:\/\/\S+/); if (m) r(m[0]); }));
step = 'connect';
const tabs = await (await fetch(`http://127.0.0.1:${new URL(ws).port}/json`)).json();
const s = new WebSocket(tabs.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(r => { s.onopen = r; });
let id = 0;
const wait = {}, errors = new Set();
s.onmessage = e => {
  const m = JSON.parse(e.data);
  if (m.id) wait[m.id](m.result ?? {});
  else if (m.method === 'Runtime.exceptionThrown') errors.add((m.params.exceptionDetails.exception?.description ?? m.params.exceptionDetails.text).split('\n')[0]);
  else if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') errors.add(m.params.args.map(a => a.value ?? a.description).join(' ').slice(0, 200));
};
const go = (method, params = {}) => new Promise(r => { step = method; wait[++id] = r; s.send(JSON.stringify({id, method, params})); });
const run = async code => {
  const r = await go('Runtime.evaluate', {expression: code, returnByValue: true, awaitPromise: true, replMode: true});
  return r.exceptionDetails ? 'JS error: ' + (r.exceptionDetails.exception?.description ?? '').split('\n')[0] : r.result?.value;
};
const pause = ms => new Promise(r => setTimeout(r, ms));
await go('Runtime.enable');
mkdirSync(folder, {recursive: true});
const report = [];
for (const [name, width, height] of [['phone', 360, 640], ['computer', 1280, 800]]) {
  await go('Emulation.setDeviceMetricsOverride', {width, height, deviceScaleFactor: 1, mobile: width < 700});
  if (report.length) await run('try { localStorage.clear(); sessionStorage.clear() } catch {}');  // the second size starts clean
  const nav = await go('Page.navigate', {url});
  if (nav.errorText) end(1, `the page did not open: ${nav.errorText}`);
  await pause(1500);
  const said = js ? await run(js) : undefined;
  if (js) await pause(400);
  const [w, h] = JSON.parse(await run('JSON.stringify([document.documentElement.scrollWidth, document.documentElement.scrollHeight])'));
  const file = join(resolve(folder), name + '.png');
  writeFileSync(file, Buffer.from((await go('Page.captureScreenshot', {format: 'png'})).data, 'base64'));
  let kept;
  if (after) {
    await go('Page.reload');
    await pause(1500);
    kept = await run(after);
  }
  report.push(`${name} ${width}x${height}: ${file}; content ${w}x${h}${w > width ? ', RUNS OFF THE SIDE' : ''}${said === undefined ? '' : '; JS returned: ' + said}${after ? '; after reload: ' + kept : ''}`);
}
end(0, report.join('\n') + `\nconsole errors: ${errors.size}${errors.size ? ' ' + [...errors].slice(0, 5).join(' | ') : ''}`);
