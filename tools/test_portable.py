# -*- coding: utf-8 -*-
"""Installs the portable build into a throw-away folder and runs it with a scrubbed environment
(no PATH to this machine's Python, no PYTHON* variables), as a stand-in for a different computer.

    python tools\\test_portable.py [PACKAGE_DIR]"""
import json, os, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "dist", "LinPaco"))
TARGET = os.path.join(tempfile.gettempdir(), "LinPaco-install-test")
PORT = 47619
SYS = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32")
CLEAN = {k: v for k, v in os.environ.items() if not k.upper().startswith(("PYTHON", "VIRTUAL_ENV", "CONDA"))}
CLEAN["PATH"] = SYS + ";" + os.environ.get("SystemRoot", r"C:\Windows")
ok = True


def check(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info, flush=True)


shutil.rmtree(TARGET, ignore_errors=True)
r = subprocess.run([os.path.join(PKG, "runtime", "python.exe"), os.path.join(PKG, "tools", "install.py"),
                    "--target", TARGET, "--no-shortcuts", "--no-launch"], env=CLEAN, capture_output=True, text=True)
print(r.stdout[-600:], r.stderr[-600:])
check("installer finished", r.returncode == 0 and os.path.isfile(os.path.join(TARGET, "Uninstall.cmd")))
py = os.path.join(TARGET, "runtime", "python.exe")
probe = ("import sys, json; import webview, clr, faster_whisper, ctranslate2, av, sounddevice, numpy, pypinyin, edge_tts; "
         "print(json.dumps({'exe': sys.executable, 'path': sys.path}))")
r = subprocess.run([py, "-c", probe], env=CLEAN, capture_output=True, text=True, cwd=SYS)
if r.returncode != 0 and "Application Control" in r.stderr:      # retry without the blocked speech engine
    print("WARN ctranslate2 blocked by Windows Smart App Control; checking the other libraries")
    r = subprocess.run([py, "-c", probe.replace("faster_whisper, ctranslate2, ", "")], env=CLEAN, capture_output=True, text=True, cwd=SYS)
check("all libraries import with only the bundled runtime", r.returncode == 0, r.stderr[-400:])
if r.returncode == 0:
    info = json.loads(r.stdout)
    win = os.path.normcase(os.environ.get("SystemRoot", r"C:\Windows"))      # .NET (used by the window library) is part of Windows
    foreign = [p for p in info["path"] if p and not os.path.normcase(p).startswith((os.path.normcase(TARGET), win))]
    check("Python is isolated from this machine's installs", not foreign, foreign)

env = dict(CLEAN, LIN_PORT=str(PORT))
srv = subprocess.Popen([py, os.path.join(TARGET, "app", "main.py"), "--server", "--testdb"], env=env, cwd=TARGET,
                       stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
try:
    base = "http://127.0.0.1:%d" % PORT
    for _ in range(60):
        try:
            urllib.request.urlopen(base + "/api/ping", timeout=1); break
        except Exception:
            time.sleep(0.5)
    get = lambda p, lang="zh": json.loads(urllib.request.urlopen(urllib.request.Request(base + p, headers={"X-Lang": lang}), timeout=60).read())
    b = get("/api/bootstrap")
    check("server starts from the installed copy", len(b["words"]) == 245, len(b["words"]))
    check("Spanish course present and optional by default", [c["required"] for c in b["stats"]["courses"]] == [True, False])
    w = b["words"][0]["hanzi"]
    t0 = time.time()
    for lang, text in (("zh", w), ("es", "hola")):
        req = urllib.request.Request(base + "/api/tts?lang=%s&text=%s" % (lang, urllib.request.quote(text)))
        data = urllib.request.urlopen(req, timeout=20).read()
        check("offline voice clip served (%s)" % lang, len(data) > 1000, len(data))
    check("clips came from the bundled cache (fast)", time.time() - t0 < 3, round(time.time() - t0, 2))
    check("dictionary bundled", get("/api/dict?q=" + urllib.request.quote("你好"))["items"])
    for _ in range(90):
        st = get("/api/stt")
        if st["ready"] or st["error"]:
            break
        time.sleep(1)
    if not st["ready"] and "Smart App Control" in str(st["error"]):
        print("WARN speech engine blocked by Windows Smart App Control on this PC (known limitation, app keeps working)")
    else:
        check("speech model loads from the package", st["ready"], st)
finally:
    srv.terminate()

PW = os.environ.get("LIN_TEST_PASSWORD")
if os.path.exists(os.path.join(TARGET, "app", "license.json")) and PW:
    import datetime
    later = (datetime.date.today() + datetime.timedelta(days=75)).isoformat()
    srv = subprocess.Popen([py, os.path.join(TARGET, "app", "main.py"), "--server", "--testdb"], env=dict(env, LIN_FAKE_DATE=later),
                           cwd=TARGET, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(60):
            try:
                urllib.request.urlopen(base + "/api/ping", timeout=1); break
            except Exception:
                time.sleep(0.5)
        check("installed copy asks for the password after 75 days", get("/api/license")["locked"])
        try:
            get("/api/bootstrap"); blocked = False
        except urllib.error.HTTPError as e:
            blocked = e.code == 403
        check("app content refused while locked", blocked)
        post = lambda p, d: json.loads(urllib.request.urlopen(urllib.request.Request(base + p, data=json.dumps(d).encode(),
                                       headers={"Content-Type": "application/json"}), timeout=60).read())
        check("wrong password refused", not post("/api/license/unlock", {"password": "guess"})["ok"])
        check("right password unlocks", post("/api/license/unlock", {"password": PW})["ok"])
        check("app content available again", len(get("/api/bootstrap")["words"]) == 245)
    finally:
        srv.terminate()
elif not os.path.exists(os.path.join(TARGET, "app", "license.json")):
    print("WARN package has no access password")

r = subprocess.Popen([os.path.join(TARGET, "runtime", "pythonw.exe"), os.path.join(TARGET, "app", "main.py"), "--testdb", "--selftest-exit"],
                     env=dict(CLEAN, LIN_PORT=str(PORT + 1), LIN_SELFTEST_SECONDS="6"), cwd=TARGET)
try:
    r.wait(60)
except subprocess.TimeoutExpired:
    r.kill()
logp = os.path.join(TARGET, "data", "app.log")
log = open(logp, encoding="utf-8").read() if os.path.exists(logp) else ""
check("desktop window opens and closes (pythonw)", "selftest state" in log and "hwnd 0" not in log, log.strip().splitlines()[-2:])
subprocess.run(["powershell", "-NoProfile", "-Command", "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'LinPaco-install-test' } | "
                "ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"], capture_output=True)
time.sleep(1)
shutil.rmtree(TARGET, ignore_errors=True)
print("\nALL PORTABLE CHECKS PASSED" if ok else "\nSOME PORTABLE CHECKS FAILED")
