# -*- coding: utf-8 -*-
"""Builds a self-contained copy of the app (its own Python, all lesson audio, the speech model) that runs
or installs on any 64-bit Windows 10/11 PC without downloads or admin rights.

    .venv\\Scripts\\python.exe tools\\build_portable.py --password PASSWORD [--days 60] [--out FOLDER] [--with-progress]

--password: installed copies ask for it 60 days after installation and every 60 days after each unlock
(only a salted hash is stored in the package). --no-password builds an unrestricted copy.

--with-progress also packs a snapshot of your learning history (data\\lin.db), so a new computer starts
where you left off. Without it the package starts fresh."""
import argparse
import hashlib
import json
import os
import shutil
import sqlite3
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = sys.base_prefix                       # the real Python install behind the .venv
VENV_SITE = os.path.join(ROOT, ".venv", "Lib", "site-packages")
MARKER = "LinPaco.portable"
SNAPSHOT = os.path.join(ROOT, "data", "models", "models--Systran--faster-whisper-small", "snapshots")

SKIP_LIB = {"site-packages", "test", "idlelib", "tkinter", "turtledemo", "ensurepip", "__pycache__", "lib2to3"}
SKIP_SITE = {"__pycache__", "pip", "setuptools", "_distutils_hack", "distutils-precedence.pth"}
VC_RUNTIME = ["msvcp140.dll", "msvcp140_1.dll", "msvcp140_2.dll", "vcruntime140.dll", "vcruntime140_1.dll", "concrt140.dll"]


def log(*a):
    print(*a, flush=True)


def ignore_names(skip):
    def f(d, names):
        return [n for n in names if n in skip or n.endswith(".pyc") or (n.startswith("pip-") and n.endswith(".dist-info"))
                or (n.startswith("setuptools-") and n.endswith(".dist-info"))]
    return f


def build_runtime(rt):
    os.makedirs(rt)
    for f in os.listdir(BASE):
        if f.lower().endswith((".exe", ".dll")) and f.lower() not in ("py.exe", "pyw.exe"):
            shutil.copy2(os.path.join(BASE, f), rt)
    shutil.copytree(os.path.join(BASE, "DLLs"), os.path.join(rt, "DLLs"),
                    ignore=lambda d, n: [x for x in n if x.lower().startswith(("_tkinter", "tcl", "tk"))])
    shutil.copytree(os.path.join(BASE, "Lib"), os.path.join(rt, "Lib"), ignore=ignore_names(SKIP_LIB))
    shutil.copytree(VENV_SITE, os.path.join(rt, "Lib", "site-packages"), ignore=ignore_names(SKIP_SITE))
    sysdir = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32")
    for f in VC_RUNTIME:                          # app-local C++ runtime, for PCs without the VC++ redistributable
        if os.path.exists(os.path.join(sysdir, f)) and not os.path.exists(os.path.join(rt, f)):
            shutil.copy2(os.path.join(sysdir, f), rt)
    ver = "python%d%d" % sys.version_info[:2]
    if any(f.endswith(".pth") for f in os.listdir(os.path.join(rt, "Lib", "site-packages"))):
        raise SystemExit(".pth files found in site-packages: add their paths to the ._pth file before building")
    with open(os.path.join(rt, ver + "._pth"), "w") as fh:   # isolate: only these paths, no user site-packages
        fh.write("Lib\nDLLs\nLib\\site-packages\n.\n")


def build_data(dst, with_progress):
    src = os.path.join(ROOT, "data")
    os.makedirs(dst)
    shutil.copytree(os.path.join(src, "audio"), os.path.join(dst, "audio"),
                    ignore=lambda d, n: [x for x in n if x.endswith(".tmp")])
    if os.path.exists(os.path.join(src, "cedict.txt")):
        shutil.copy2(os.path.join(src, "cedict.txt"), dst)
    snaps = [os.path.join(SNAPSHOT, s) for s in os.listdir(SNAPSHOT)] if os.path.isdir(SNAPSHOT) else []
    flat = os.path.join(src, "models", "whisper-small")
    model_src = flat if os.path.isfile(os.path.join(flat, "model.bin")) else (snaps[0] if snaps else None)
    if model_src:                                  # resolve the download cache's links into real files
        out = os.path.join(dst, "models", "whisper-small")
        os.makedirs(out)
        for f in os.listdir(model_src):
            shutil.copyfile(os.path.join(model_src, f), os.path.join(out, f))
    else:
        log("WARNING: speech model not found — pronunciation scoring will be unavailable in the package")
    if with_progress and os.path.exists(os.path.join(src, "lin.db")):
        s, d = sqlite3.connect(os.path.join(src, "lin.db")), sqlite3.connect(os.path.join(dst, "lin.db"))
        s.backup(d)
        d.close(); s.close()
        log("   included your learning progress (lin.db)")


def folder_size(p):
    n = 0
    for dp, _, fs in os.walk(p):
        n += sum(os.path.getsize(os.path.join(dp, f)) for f in fs)
    return n


LAUNCH_USB = r'''@echo off
rem Runs the app straight from this folder (USB stick or anywhere). Progress is saved in the "data" folder next to it.
start "" "%~dp0runtime\pythonw.exe" "%~dp0app\main.py"
'''
INSTALL_CMD = r'''@echo off
title Lin ^& Paco - installer
"%~dp0runtime\python.exe" "%~dp0tools\install.py" %*
echo.
pause
'''
README = """Lin & Paco - Language Immersion (portable)
==========================================

Daily Chinese with Lin Laoshi (required) and Spanish with Maestro Paco (optional).

ON ANOTHER COMPUTER (Windows 10 or 11, 64-bit)
  1. Plug in the USB stick and open this folder.
  2. Double-click  "Install on this computer.cmd".
     It copies the app to your user folder (no admin rights, no internet needed),
     adds a desktop and Start-menu shortcut, and opens the app.
     Lessons, voices and speech recognition all work offline.
  3. You can then remove the USB stick.

  Or, to try it without installing: double-click "Run from USB (no install).cmd".
  In that case your progress is stored on the USB stick itself.

TO UNINSTALL
  Run "Uninstall.cmd" in the installed folder
  (%LOCALAPPDATA%\\Programs\\LinPaco). It asks before deleting your progress.

NOTES
  - The app window needs the Microsoft Edge WebView2 Runtime. Windows 11 always has it,
    and nearly all Windows 10 PCs do too. The installer checks and tells you if it is missing.
  - Each computer keeps its own progress. To carry progress over, build the package
    with --with-progress (see the README in the project folder).
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "dist", "LinPaco"))
    ap.add_argument("--with-progress", action="store_true")
    ap.add_argument("--password", help="access password asked every --days days on installed copies")
    ap.add_argument("--days", type=int, default=60)
    ap.add_argument("--no-password", action="store_true", help="build without the access password")
    a = ap.parse_args()
    if not a.password and not a.no_password:
        sys.exit("Give --password PASSWORD (or --no-password for an unrestricted copy).")
    out = os.path.abspath(a.out)
    if os.path.exists(out):
        if not os.path.exists(os.path.join(out, MARKER)):
            sys.exit("Refusing to overwrite %s: it is not a previous portable build." % out)
        shutil.rmtree(out)
    t0 = time.time()
    os.makedirs(out)
    log("[1/4] Python runtime …"); build_runtime(os.path.join(out, "runtime"))
    log("[2/4] app + interface …")
    shutil.copytree(os.path.join(ROOT, "app"), os.path.join(out, "app"), ignore=ignore_names({"__pycache__", "license.json"}))
    if a.password:
        salt = os.urandom(16)
        it = 200000
        lic = {"salt": salt.hex(), "iterations": it, "period_days": a.days,
               "hash": hashlib.pbkdf2_hmac("sha256", a.password.encode("utf-8"), salt, it).hex()}
        with open(os.path.join(out, "app", "license.json"), "w", encoding="utf-8") as fh:
            json.dump(lic, fh)
        log("   access password set: asked every %d days (only its hash is stored)" % a.days)
    shutil.copytree(os.path.join(ROOT, "web"), os.path.join(out, "web"), ignore=lambda d, n: [x for x in n if x.startswith("_")])
    os.makedirs(os.path.join(out, "tools"))
    for f in ("install.py", "hosts_tool.py"):
        shutil.copy2(os.path.join(ROOT, "tools", f), os.path.join(out, "tools", f))
    log("[3/4] voices, dictionary, speech model …"); build_data(os.path.join(out, "data"), a.with_progress)
    log("[4/4] launchers …")
    for name, text in (("Run from USB (no install).cmd", LAUNCH_USB), ("Install on this computer.cmd", INSTALL_CMD)):
        with open(os.path.join(out, name), "w", newline="\r\n") as fh:
            fh.write(text)
    with open(os.path.join(out, "READ ME FIRST.txt"), "w", encoding="utf-8", newline="\r\n") as fh:
        fh.write(README)
    with open(os.path.join(out, MARKER), "w") as fh:
        fh.write(time.strftime("%Y-%m-%d %H:%M"))
    files = sum(len(fs) for _, _, fs in os.walk(out))
    log("Done in %.0fs: %s  (%.0f MB, %d files)" % (time.time() - t0, out, folder_size(out) / 1e6, files))


if __name__ == "__main__":
    main()
