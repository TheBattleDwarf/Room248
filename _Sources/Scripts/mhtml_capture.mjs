// Save web pages as .mhtml with headless Chrome, via the DevTools protocol (Page.captureSnapshot):
// the same format as Chrome's "Save page as > Webpage, single file".
// Usage: node mhtml_capture.mjs <chrome.exe> <jobs.json> <profile dir>
//   jobs.json: [{"url": "...", "out": "C:/.../file.mhtml"}, ...]
// Uses a throwaway profile, one tab, and a pause between pages. Needs Node 22+ (built-in WebSocket).
import { spawn } from "node:child_process";
import { readFileSync, writeFileSync } from "node:fs";

const [chrome, jobsFile, profile] = process.argv.slice(2);
const jobs = JSON.parse(readFileSync(jobsFile, "utf8"));
const port = 9300 + Math.floor(Math.random() * 500);
const proc = spawn(chrome, ["--headless=new", `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`,
  "--no-first-run", "--no-default-browser-check", "--disable-extensions", "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function target() {
  for (let i = 0; i < 60; i++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
      const page = list.find((t) => t.type === "page");
      if (page) return page.webSocketDebuggerUrl;
    } catch { /* not up yet */ }
    await sleep(500);
  }
  throw new Error("Chrome did not start");
}

let ws, id = 0;
const pending = new Map(), waiters = [];
function send(method, params = {}) {
  const n = ++id;
  ws.send(JSON.stringify({ id: n, method, params }));
  return new Promise((res, rej) => pending.set(n, { res, rej }));
}
function once(method, ms) {
  return new Promise((res) => {
    const t = setTimeout(() => res(null), ms);
    waiters.push({ method, cb: (p) => { clearTimeout(t); res(p); } });
  });
}

try {
  ws = new WebSocket(await target());
  await new Promise((r) => ws.addEventListener("open", r));
  ws.addEventListener("message", (e) => {
    const m = JSON.parse(e.data);
    if (m.id && pending.has(m.id)) {
      const p = pending.get(m.id); pending.delete(m.id);
      m.error ? p.rej(new Error(m.error.message)) : p.res(m.result);
    } else if (m.method) {
      for (let i = waiters.length - 1; i >= 0; i--) if (waiters[i].method === m.method) { waiters[i].cb(m.params); waiters.splice(i, 1); }
    }
  });
  await send("Page.enable");
  let ok = 0;
  for (const job of jobs) {
    try {
      const loaded = once("Page.loadEventFired", 60000);
      await send("Page.navigate", { url: job.url });
      await loaded;
      await sleep(2000); // let late images and fonts arrive
      const { data } = await send("Page.captureSnapshot", { format: "mhtml" });
      writeFileSync(job.out, data, "utf8");
      ok++;
      console.log(`ok ${job.out.split(/[\\/]/).pop()}`);
    } catch (e) {
      console.log(`ERROR ${job.url}: ${e.message}`);
    }
    await sleep(1500);
  }
  console.log(`${ok} of ${jobs.length} saved`);
} finally {
  try { ws?.close(); } catch {}
  proc.kill();
}
