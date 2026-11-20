# -*- coding: utf-8 -*-
"""Launches the real desktop window on the test database with a fresh (unfinished) day and checks
Commitment Mode: fullscreen, always-on-top, close refused, quit refused, emergency exit releases."""
import ctypes, ctypes.wintypes as wt, json, os, subprocess, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 47617
BASE = "http://127.0.0.1:%d" % PORT
u32 = ctypes.windll.user32
env = dict(os.environ, LIN_FAKE_DATE=sys.argv[1] if len(sys.argv) > 1 else "2026-11-19", LIN_PORT=str(PORT), LIN_SELFTEST_SECONDS="600")


def call(path, body=None, timeout=8):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def windows_of(pid):
    out = []
    @ctypes.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
    def cb(h, _):
        p = wt.DWORD()
        u32.GetWindowThreadProcessId(h, ctypes.byref(p))
        if u32.IsWindowVisible(h):      # venv python.exe is a launcher: match by title, not PID
            n = u32.GetWindowTextLengthW(h)
            b = ctypes.create_unicode_buffer(n + 1)
            u32.GetWindowTextW(h, b, n + 1)
            if "Language Immersion" in b.value:
                out.append((h, b.value, p.value))
        return True
    u32.EnumWindows(cb, 0)
    return out


ok = True
def check(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info, flush=True)


p = subprocess.Popen([os.path.join(ROOT, ".venv", "Scripts", "python.exe"), os.path.join(ROOT, "app", "main.py"), "--testdb", "--selftest-exit"], env=env, cwd=ROOT)
try:
    t0 = time.time(); st = None
    while time.time() - t0 < 30:
        time.sleep(1)
        try:
            st = call("/api/poll")["window"]
            if st["locked"]:
                break
        except Exception:
            pass
    print("lock after %.1fs" % (time.time() - t0), st)
    check("commitment lock engaged on unfinished day", st and st["locked"] and st["fullscreen"])
    time.sleep(1.5)
    wins = windows_of(p.pid)
    check("window found", wins, wins)
    if wins:
        h = wins[0][0]
        r = wt.RECT(); u32.GetWindowRect(h, ctypes.byref(r))
        sw, sh = u32.GetSystemMetrics(0), u32.GetSystemMetrics(1)
        check("covers the screen", r.right - r.left >= sw and r.bottom - r.top >= sh, (r.left, r.top, r.right, r.bottom, sw, sh))
        check("always on top", u32.GetWindowLongW(h, -20) & 8)
        u32.PostMessageW(h, 0x0010, 0, 0)  # WM_CLOSE (what Alt+F4 / the X button send)
        time.sleep(2)
        check("close refused while locked", p.poll() is None)
        time.sleep(2.5)   # the app UI polls events itself, shows the "Not so fast" dialog and records the attempt
        n = 0
        for lang in ("zh", "es"):
            req = urllib.request.Request(BASE + "/api/stats", headers={"X-Lang": lang})
            with urllib.request.urlopen(req, timeout=8) as r:
                n += json.loads(r.read())["day"].get("leave_attempts", 0)
        check("leave attempt reached the UI and was recorded", n >= 1, n)
    r = call("/api/window", {"action": "quit"})
    check("quit API refused while locked", r.get("error") == "locked", r)
    r = call("/api/day/emergency", {"phrase": "wrong phrase"})
    check("emergency exit needs exact phrase", not r["ok"])
    r = call("/api/day/emergency", {"phrase": "I choose to skip today", "reason": "test"})
    time.sleep(1.5)
    st = call("/api/poll")["window"]
    check("emergency exit releases the lock", r["ok"] and not st["locked"] and not st["fullscreen"], st)
    if wins:
        check("no longer on top", not (u32.GetWindowLongW(wins[0][0], -20) & 8))
        u32.PostMessageW(wins[0][0], 0x0010, 0, 0)
        try:
            p.wait(15)
        except subprocess.TimeoutExpired:
            pass
        check("window closes normally once released", p.poll() is not None)
finally:
    for w in windows_of(0):
        subprocess.run(["taskkill", "/F", "/PID", str(w[2])], capture_output=True)
    if p.poll() is None:
        p.kill()
print("\nALL DESKTOP CHECKS PASSED" if ok else "\nSOME DESKTOP CHECKS FAILED")
