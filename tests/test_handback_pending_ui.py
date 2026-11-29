"""Sending a fix check back must not leave the card stuck on "1 step" / "Waiting for Claude" until a reload.

The page kept its pending copy as "Sent the fix check back to Claude: ..." while the server logged "Sent the review
findings back to Claude: ..." (it judged the hand-back differently), so the copy never matched the logged entry, stayed
pending for good, and the card looked unanswered even after Claude's done report. Now the server answers with the line
it logged and the page uses it. Drives the real index.html + i18n.js in headless Chrome over raw CDP, with /api faked by
a stub server on a free port (never the live board, never .task_board). The stub logs the OTHER line on purpose: the
page must follow whatever the server logged.

Run: python3 tests/test_handback_pending_ui.py  (stdlib + node 22+ + Google Chrome).
INDEX=<file> serves another index.html (e.g. the previous commit's, to see the test fail on the old page);
OLD_SERVER=1 leaves "message" out of the hand-back answer, as the server did before the fix."""
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
from datetime import datetime, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TMP = tempfile.mkdtemp(prefix="handback-pending-test-")
NODE = os.environ.get("NODE") or shutil.which("node") or "/Users/antoinecm/.nvm/versions/node/v24.12.0/bin/node"
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
INDEX = os.environ.get("INDEX") or os.path.join(ROOT, "index.html")
OLD_SERVER = bool(os.environ.get("OLD_SERVER"))
SERVED = {"/": INDEX, "/index.html": INDEX, "/i18n.js": os.path.join(ROOT, "i18n.js")}
OLD = "2026-11-29T09:00:00+00:00"
LOGGED = "Sent the review findings back to Claude: "
CHECK_DONE = "Fix check passed.\n\n- Finding 1 (major): fixed, behavior kept (re-ran the repro)."

COLS = [{"id": "prog", "name": "Review", "done": False, "role": "review"},
        {"id": "done", "name": "Done", "done": True}]
TASKS = [{"id": "c1", "title": "Card c1", "notes": "", "priority": "", "tags": [], "column": "prog", "parent": None,
          "order": 0, "created": OLD, "updated": OLD, "agent": {"id": "a1", "started": OLD}}]
def entry(frm, status, message):
    return {"from": frm, "status": status, "at": OLD, "message": message}
AGENTS = {"c1": {"id": "fc1", "sessionId": "sfc1", "state": "idle", "phase": "finished", "reason": "", "handback": "Claude",
                 "log": [entry("you", "launch", "Sent"), entry("claude", "done", "Built it"),
                         entry("you", "review", "Fix check started by the board (sonnet, session fc1)"),
                         entry("claude", "done", CHECK_DONE)],
                 "mcp_uses": [], "mcp": None}}
BOARD = {"version": 1, "columns": COLS, "tasks": TASKS}
LOCK = threading.Lock()


class Stub(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send_json(self, obj, code=200):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("X-Board-Rev", "1")
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        p = self.path.split("?")[0]
        if p == "/__finish":
            with LOCK:
                a = AGENTS["c1"]
                a.update(state="idle", phase="finished", log=a["log"] + [entry("claude", "done", "The fix check passed, so the task is finished.")])
            return self.send_json({"ok": True})
        if p == "/api/projects":
            return self.send_json([{"id": "demo", "name": "demo", "path": TMP, "board": os.path.join(TMP, ".task_board")}])
        if p == "/api/tasks":
            return self.send_json(BOARD)
        if p == "/api/agents":
            with LOCK:
                return self.send_json(AGENTS)
        if p == "/api/app-copy":
            return self.send_json({"current": ROOT, "copies": [{"path": ROOT, "main": True}]})
        if p.startswith("/api/"):
            return self.send_json({})
        if p in SERVED:
            b = open(SERVED[p], "rb").read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8" if p != "/i18n.js" else "text/javascript")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            return self.wfile.write(b)
        self.send_response(404)
        self.end_headers()

    def do_PUT(self):
        self.rfile.read(int(self.headers.get("Content-Length") or 0))
        return self.send_json({"ok": True})

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
        if self.path.split("?")[0] != "/api/agent/handback":
            return self.send_json({"ok": True})
        line = LOGGED + body["text"]
        e = {"from": "you", "status": "reply", "at": datetime.now(timezone.utc).isoformat(), "message": line}
        with LOCK:
            a = AGENTS["c1"]
            a.update(id="w2", sessionId="sw2", state="working", phase="working", handback=None, log=a["log"] + [e])
        return self.send_json({"id": "w2"} if OLD_SERVER else {"id": "w2", "message": line})


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


DRIVER = r"""
import { spawn } from 'node:child_process';
const [url, chrome, dport, profile] = process.argv.slice(2);
const proc = spawn(chrome, ['--headless=new', `--remote-debugging-port=${dport}`, `--user-data-dir=${profile}`,
  '--no-first-run', '--no-default-browser-check', 'about:blank'], { stdio: 'ignore' });
const quit = (code) => { try { proc.kill(); } catch {} setTimeout(() => process.exit(code), 300); };
setTimeout(() => { console.log(JSON.stringify({ error: 'HUNG driver' })); quit(2); }, 60000);
let targets;
for (let i = 0; i < 75 && !targets; i++) {
  try { targets = await (await fetch(`http://127.0.0.1:${dport}/json`)).json(); } catch { await new Promise(r => setTimeout(r, 200)); }
}
const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r, { once: true }));
let id = 0; const pending = new Map(); const errors = [];
ws.addEventListener('message', ({ data }) => {
  const m = JSON.parse(data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
  else if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
});
const send = (method, params = {}) => new Promise(r => { pending.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
const ev = async (expression) => { const r = await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true, replMode: true }); return r.result.exceptionDetails ? { exc: r.result.exceptionDetails.exception?.description } : r.result.result.value; };
const sleep = (ms) => new Promise(res => setTimeout(res, ms));
await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1300, height: 900, deviceScaleFactor: 1, mobile: false });
await send('Page.navigate', { url });
let ready = null;
for (let i = 0; i < 100 && ready !== true; i++) {
  await sleep(100);
  ready = await ev(`typeof polledOnce !== 'undefined' && polledOnce && state.tasks.length > 0 && Object.keys(agents).length > 0`);
}
const res = { ready };
const look = `({ box: $('#d-reply-wrap').classList.contains('on'), pending: (pending.c1 || []).length,
  msgs: [...document.querySelectorAll('#d-log > li .msg')].map((m) => m.textContent) })`;
await ev(`openDetail('c1'); showTab('conversation')`); await sleep(100);
res.check = await ev(`checkAllGood(agents.c1.log)`);
// Nothing typed: the page sends its default "read the fix check" word.
await ev(`$('#d-reply').value = ''`);
await ev(`await sendFindingsBack(task('c1'))`);
for (let i = 0; i < 3; i++) { await ev(`await pollAgents()`); await sleep(150); }
res.sent = await ev(look);
// The worker reads it and posts its done report: the card is finished, nothing may stay pending.
await fetch(`${url}__finish`);
for (let i = 0; i < 3; i++) { await ev(`await pollAgents()`); await sleep(150); }
res.after = await ev(look);
res.errors = errors;
console.log(JSON.stringify(res));
quit(0);
"""

fails = passes = 0


def check(name, got, want=True):
    global fails, passes
    ok = got == want
    fails += not ok
    passes += ok
    print(("ok  " if ok else "FAIL") + f" {name}" + ("" if ok else f": got {got!r}, want {want!r}"))


def main():
    port, dport = free_port(), free_port()
    srv = ThreadingHTTPServer(("127.0.0.1", port), Stub)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    driver = os.path.join(TMP, "driver.mjs")
    open(driver, "w").write(DRIVER)
    try:
        p = subprocess.run([NODE, driver, f"http://127.0.0.1:{port}/", CHROME, str(dport), os.path.join(TMP, "chrome")],
                           capture_output=True, text=True, timeout=90)
    finally:
        srv.shutdown()
    try:
        res = json.loads(p.stdout.strip().splitlines()[-1])
    except Exception:
        print("FAIL driver gave no result\nstdout:", p.stdout[-2000:], "\nstderr:", p.stderr[-2000:])
        return 1
    if "error" in res:
        print("FAIL", res["error"])
        return 1
    print("page:", INDEX, "| server answer:", "old (no message)" if OLD_SERVER else "new (with message)")
    check("page loaded and polled", res["ready"])
    check("no page errors", res["errors"], [])
    want = LOGGED + "Read the fix check. If everything is good, finish the task."
    check("the page sees a clean fix check", res["check"])
    check("after the send: nothing left pending", res["sent"]["pending"], 0)
    check("after the send: the logged line shows once", res["sent"]["msgs"].count(want), 1)
    check("after the done: nothing left pending", res["after"]["pending"], 0)
    check("after the done: the done report is the last message", res["after"]["msgs"][-1:],
          ["The fix check passed, so the task is finished."])
    check("after the done: no stale fix-check copy", [m for m in res["after"]["msgs"] if m.startswith("Sent the fix check")], [])
    print(f"\n{passes} passed, {fails} failed  (temp dir {TMP})")
    shutil.rmtree(TMP, ignore_errors=True)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
