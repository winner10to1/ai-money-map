// A small driver for a private hidden Chrome. Used for pictures and for rendering the video frame by frame.
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const CHROME = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
export async function launch({ width = 1920, height = 1080, scale = 1, args = [] } = {}) {
  const dir = mkdtempSync(join(tmpdir(), 'aimm-chrome-'));
  const p = spawn(CHROME, ['--headless=new', '--remote-debugging-port=0', '--user-data-dir=' + dir, '--no-first-run', '--no-default-browser-check', '--hide-scrollbars', '--mute-audio', '--disable-extensions', '--force-color-profile=srgb', `--window-size=${width},${height}`, ...args, 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
  const ws = await new Promise((ok, no) => { let b = ''; p.stderr.on('data', d => { b += d; const m = b.match(/ws:\/\/\S+/); if (m) ok(m[0]) }); p.on('exit', () => no(new Error('Chrome closed: ' + b.slice(-400)))); setTimeout(() => no(new Error('Chrome did not start')), 20000) });
  const s = new WebSocket(ws); await new Promise((ok, no) => { s.onopen = ok; s.onerror = no });
  let id = 0; const wait = new Map(), on = [];
  s.onmessage = m => { const d = JSON.parse(m.data); if (d.id) { const w = wait.get(d.id); wait.delete(d.id); d.error ? w.no(new Error(d.error.message)) : w.ok(d.result) } else on.forEach(f => f(d)) };
  const raw = (method, params = {}, sessionId) => new Promise((ok, no) => { wait.set(++id, { ok, no }); s.send(JSON.stringify({ id, method, params, sessionId })) });
  const close = async () => { try { await raw('Browser.close') } catch {} await new Promise(r => { p.on('exit', r); setTimeout(r, 4000) }); try { rmSync(dir, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }) } catch {} };
  const page = async (url, w = width, h = height, dpr = scale, mobile = false) => {
    const { targetId } = await raw('Target.createTarget', { url: 'about:blank' }); const { sessionId } = await raw('Target.attachToTarget', { targetId, flatten: true });
    const send = (m, q) => raw(m, q, sessionId), logs = [];
    on.push(d => { if (d.sessionId == sessionId && (d.method == 'Runtime.exceptionThrown' || d.method == 'Runtime.consoleAPICalled')) logs.push(d.params.exceptionDetails?.exception?.description || d.params.exceptionDetails?.text || d.params.args?.map(a => a.value ?? a.description).join(' ')) });
    await send('Page.enable'); await send('Runtime.enable'); await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: dpr, mobile });
    const go = async u => { const load = new Promise(r => on.push(d => d.sessionId == sessionId && d.method == 'Page.loadEventFired' && r())); await send('Page.navigate', { url: u }); await load };
    const run = async js => { const r = await send('Runtime.evaluate', { expression: js, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value };
    const shot = async (format = 'png', quality, clip) => Buffer.from((await send('Page.captureScreenshot', { format, quality, clip, optimizeForSpeed: true })).data, 'base64');
    if (url) await go(url); return { send, go, run, shot, logs };
  };
  return { page, close, raw };
}
export const sleep = ms => new Promise(r => setTimeout(r, ms));
