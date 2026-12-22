# -*- coding: utf-8 -*-
"""Installer / uninstaller for the portable package. Runs with the package's own Python.

  install.py                    copy to %LOCALAPPDATA%\\Programs\\LinPaco, add shortcuts, open the app
  install.py --target DIR       install somewhere else
  install.py --no-shortcuts --no-launch   (used by the automated test)
  install.py --uninstall        remove shortcuts, startup entry and daily reminder, then the program files

Everything is per-user: no admin rights, no registry changes besides what Windows does for shortcuts."""
import argparse
import os
import shutil
import subprocess
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_TARGET = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "Programs", "LinPaco")
APPNAME = "Lin & Paco - Language Immersion"
LEGACY = ("Lin Laoshi - Chinese Immersion",)
TASK = "Lin Laoshi Daily Chinese Lesson"
PROGRAM_PARTS = ("runtime", "app", "web", "tools")
KEEP_IN_DATA = ("lin.db", "lin.db-wal", "lin.db-shm", "webview", "rec", "app.log")
NOWIN = 0x08000000


def ps(script):
    r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script],
                       capture_output=True, text=True, creationflags=NOWIN)
    return r.returncode == 0, (r.stdout + r.stderr).strip()


def webview2_present():
    import winreg
    key = r"SOFTWARE\Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}"
    for hive, path in ((winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node" + key[8:]), (winreg.HKEY_LOCAL_MACHINE, key),
                       (winreg.HKEY_CURRENT_USER, key)):
        try:
            with winreg.OpenKey(hive, path) as k:
                v, _ = winreg.QueryValueEx(k, "pv")
                if v and v != "0.0.0.0":
                    return v
        except OSError:
            pass
    return None


def copy_tree(src, dst):
    files = [(dp, f) for dp, _, fs in os.walk(src) for f in fs]
    total, done = len(files), 0
    for dp, f in files:
        rel = os.path.relpath(dp, src)
        os.makedirs(os.path.join(dst, rel), exist_ok=True)
        shutil.copy2(os.path.join(dp, f), os.path.join(dst, rel, f))
        done += 1
        if done % 400 == 0 or done == total:
            print("\r   copying … %d%%" % (100 * done // total), end="", flush=True)
    print()


def shortcuts(target, create):
    pyw, main = os.path.join(target, "runtime", "pythonw.exe"), os.path.join(target, "app", "main.py")
    icon = os.path.join(target, "web", "img", "lin.ico")
    folders = "@([Environment]::GetFolderPath('Desktop'), [Environment]::GetFolderPath('Programs'))"
    if create:
        return ps("$w = New-Object -ComObject WScript.Shell; foreach ($f in %s) { $s = $w.CreateShortcut((Join-Path $f '%s.lnk')); "
                  "$s.TargetPath = '%s'; $s.Arguments = '\"%s\"'; $s.WorkingDirectory = '%s'; $s.IconLocation = '%s'; "
                  "$s.Description = 'Daily Chinese and Spanish lessons with Lin and Paco'; $s.Save() }"
                  % (folders, APPNAME, pyw, main, target, icon))
    names = ",".join("'%s.lnk'" % n for n in (APPNAME,) + LEGACY)
    return ps("foreach ($f in @([Environment]::GetFolderPath('Desktop'), [Environment]::GetFolderPath('Programs'), [Environment]::GetFolderPath('Startup'))) "
              "{ foreach ($n in @(%s)) { $p = Join-Path $f $n; if (Test-Path $p) { Remove-Item $p -Force } } }" % names)


UNINSTALL_CMD = r'''@echo off
title Lin ^& Paco - uninstall
"%~dp0runtime\python.exe" "%~dp0tools\install.py" --uninstall
if errorlevel 1 ( pause & exit /b )
echo Removing program files ...
cd /d "%TEMP%"
(goto) 2>nul & rmdir /s /q "%~dp0runtime" & rmdir /s /q "%~dp0app" & rmdir /s /q "%~dp0web" & rmdir /s /q "%~dp0tools" & del /q "%~dp0Uninstall.cmd"
'''


def install(a):
    target = os.path.abspath(a.target)
    print("Lin & Paco - Language Immersion")
    print("================================")
    if os.path.normcase(target) == os.path.normcase(PKG):
        sys.exit("This copy is already the installed one.")
    print("Installing to:", target)
    wv = webview2_present()
    print("Microsoft Edge WebView2 Runtime:", ("found (%s)" % wv) if wv else "NOT FOUND")
    if not wv:
        print("   The app window needs it. Install it free from Microsoft: search \"WebView2 Runtime\" on microsoft.com,")
        print("   or simply install/update Microsoft Edge. Then run this installer again (your files are kept).")
    upgrade = os.path.isdir(os.path.join(target, "runtime"))
    if upgrade:
        print("An earlier installation was found — updating it. Your progress is kept.")
        for part in PROGRAM_PARTS:
            shutil.rmtree(os.path.join(target, part), ignore_errors=True)
    os.makedirs(target, exist_ok=True)
    for part in PROGRAM_PARTS:
        print(" -", part)
        copy_tree(os.path.join(PKG, part), os.path.join(target, part))
    print(" - data (voices, dictionary, speech model)")
    src_data, dst_data = os.path.join(PKG, "data"), os.path.join(target, "data")
    os.makedirs(dst_data, exist_ok=True)
    for item in os.listdir(src_data):
        s, d = os.path.join(src_data, item), os.path.join(dst_data, item)
        if item in KEEP_IN_DATA:
            if item == "lin.db" and not os.path.exists(d):
                shutil.copy2(s, d)
                print("   your learning progress was copied in")
            continue
        if os.path.isdir(s):
            copy_tree(s, d)
        else:
            shutil.copy2(s, d)
    with open(os.path.join(target, "Uninstall.cmd"), "w", newline="\r\n") as fh:
        fh.write(UNINSTALL_CMD)
    if not a.no_shortcuts:
        ok, msg = shortcuts(target, True)
        print("Desktop and Start-menu shortcuts:", "created" if ok else "FAILED " + msg)
    print("\nDone. Open \"%s\" from the desktop or the Start menu." % APPNAME)
    print("Daily reminder and start-with-Windows can be switched on inside the app (Settings).")
    if not a.no_launch and wv:
        subprocess.Popen([os.path.join(target, "runtime", "pythonw.exe"), os.path.join(target, "app", "main.py")], cwd=target)
        print("Starting the app …")


def uninstall(a):
    here = PKG
    print("Uninstalling Lin & Paco from", here)
    ans = input("Type YES to remove the app (shortcuts, daily reminder, startup entry and program files): ").strip()
    if ans != "YES":
        print("Cancelled.")
        sys.exit(1)
    shortcuts(here, False)
    ps("Unregister-ScheduledTask -TaskName '%s' -Confirm:$false -ErrorAction SilentlyContinue" % TASK)
    data = os.path.join(here, "data")
    if os.path.isdir(data):
        keep = input("Also delete your learning progress and downloaded voices? Type DELETE to remove them, or press Enter to keep: ").strip()
        if keep == "DELETE":
            shutil.rmtree(data, ignore_errors=True)
            print("Progress deleted.")
        else:
            print("Progress kept in", data)
    print("Shortcuts and reminder removed.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", default=DEFAULT_TARGET)
    ap.add_argument("--no-shortcuts", action="store_true")
    ap.add_argument("--no-launch", action="store_true")
    ap.add_argument("--uninstall", action="store_true")
    a = ap.parse_args()
    (uninstall if a.uninstall else install)(a)
