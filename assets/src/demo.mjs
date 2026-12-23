// Makes assets/demo-en.gif and demo-ru.gif from demo.html: node demo.mjs. Needs ffmpeg. Needs Node 22+ and a Chromium-based browser (CHROME=path to it).
// The two fonts are not in the repository: Sofia Sans Extra Condensed as x.ttf and Sofia Sans Condensed as c.ttf, from Google Fonts (SIL OFL 1.1).
import {execFileSync, spawn} from 'node:child_process';
import {mkdtempSync, rmSync, writeFileSync} from 'node:fs';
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
await call('Page.enable');
await call('Emulation.setDeviceMetricsOverride', {width: 1280, height: 660, deviceScaleFactor: 1, mobile: false});
const seconds = [.5, .5, 1.2, 1.4, 1.6, 1.4, 2.4, 1.6, 4, 3, 5];
for (const l of ['en', 'ru']) {
  let list = '';
  for (const [i, t] of seconds.entries()) {
    await call('Page.navigate', {url: `${pathToFileURL(join(here, 'demo.html'))}?l=${l}&s=${i}`});
    await new Promise(r => setTimeout(r, 350));
    await call('Runtime.evaluate', {expression: 'document.fonts.ready.then(() => 1)', awaitPromise: true});
    const file = join(home, `${l}${i}.png`);
    writeFileSync(file, Buffer.from((await call('Page.captureScreenshot', {format: 'png'})).data, 'base64'));
    list += `file '${file}'\nduration ${t}\n`;
  }
  writeFileSync(join(home, 'list.txt'), list + `file '${join(home, `${l}${seconds.length - 1}.png`)}'\n`);
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', join(home, 'list.txt'), '-vf',
    'split[a][b];[a]palettegen=max_colors=64:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle', '-fps_mode', 'vfr', join(here, '..', `demo-${l}.gif`)]);
}
clearTimeout(limit); b.once('exit', () => { rmSync(home, {recursive: true, force: true}); process.exit(0); }); b.kill();
