# -*- coding: utf-8 -*-
"""Windows integration: shortcuts, startup, daily reminder task, optional website blocking.
Everything here is per-user and reversible. Nothing touches Windows security or Task Manager."""
import ctypes
import os
import subprocess
import sys

import core

ROOT = core.ROOT


def _first(*paths):
    return next((p for p in paths if os.path.exists(p)), paths[-1])


# Portable / installed copies carry their own Python in runtime\; the development copy uses .venv\.
PYW = _first(os.path.join(ROOT, "runtime", "pythonw.exe"), os.path.join(ROOT, ".venv", "Scripts", "pythonw.exe"))
PY = _first(os.path.join(ROOT, "runtime", "python.exe"), os.path.join(ROOT, ".venv", "Scripts", "python.exe"))
MAIN = os.path.join(ROOT, "app", "main.py")
ICON = os.path.join(ROOT, "web", "img", "lin.ico")
TASK = "Lin Laoshi Daily Chinese Lesson"
APPNAME = "Lin & Paco - Language Immersion"
LEGACY_NAMES = ("Lin Laoshi - Chinese Immersion",)      # shortcuts made by older versions
NOWIN = 0x08000000


def ps(script, timeout=60):
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script],
                           capture_output=True, text=True, timeout=timeout, creationflags=NOWIN)
        return r.returncode == 0, (r.stdout + r.stderr).strip()
    except Exception as e:
        return False, repr(e)


def _shortcut(folder_expr, args=""):
    script = (
        "$w = New-Object -ComObject WScript.Shell; "
        "$p = Join-Path (%s) '%s.lnk'; "
        "$s = $w.CreateShortcut($p); $s.TargetPath = '%s'; $s.Arguments = '\"%s\" %s'; "
        "$s.WorkingDirectory = '%s'; $s.IconLocation = '%s'; $s.Description = 'Daily Chinese and Spanish lessons with Lin and Paco'; $s.Save(); $p"
        % (folder_expr, APPNAME, PYW, MAIN, args, ROOT, ICON))
    return ps(script)


def create_desktop_shortcut():
    return _shortcut("[Environment]::GetFolderPath('Desktop')")


def create_startmenu_shortcut():
    return _shortcut("[Environment]::GetFolderPath('Programs')")


def set_startup(on):
    if on:
        return _shortcut("[Environment]::GetFolderPath('Startup')", "--startup")
    names = ",".join("'%s.lnk'" % n for n in (APPNAME,) + LEGACY_NAMES)
    return ps("foreach ($n in @(%s)) { $p = Join-Path ([Environment]::GetFolderPath('Startup')) $n; if (Test-Path $p) { Remove-Item $p -Force } }" % names)


def startup_enabled():
    names = ",".join("'%s.lnk'" % n for n in (APPNAME,) + LEGACY_NAMES)
    ok, out = ps("@(%s) | ForEach-Object { Test-Path (Join-Path ([Environment]::GetFolderPath('Startup')) $_) }" % names)
    return ok and "True" in out


def set_reminder(time_hhmm):
    """Create / replace / remove the daily scheduled task (per-user, no admin needed)."""
    if not time_hhmm:
        return ps("Unregister-ScheduledTask -TaskName '%s' -Confirm:$false -ErrorAction SilentlyContinue" % TASK)
    script = (
        "$a = New-ScheduledTaskAction -Execute '%s' -Argument '\"%s\" --daily' -WorkingDirectory '%s'; "
        "$t = New-ScheduledTaskTrigger -Daily -At '%s'; "
        "$s = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -ExecutionTimeLimit ([TimeSpan]::Zero); "
        "Register-ScheduledTask -TaskName '%s' -Action $a -Trigger $t -Settings $s -Description 'Opens your daily Chinese lesson' -Force | Out-Null"
        % (PYW, MAIN, ROOT, time_hhmm, TASK))
    return ps(script)


def reminder_time():
    ok, out = ps("$t = Get-ScheduledTask -TaskName '%s' -ErrorAction SilentlyContinue; if ($t) { ([datetime]$t.Triggers[0].StartBoundary).ToString('HH:mm') }" % TASK)
    return out.strip() if ok and out.strip() else None


def set_site_block(on, sites=""):
    """Optional: add/remove a clearly marked block in the hosts file. Needs one UAC approval each time."""
    tool = os.path.join(ROOT, "tools", "hosts_tool.py")
    arg = "add" if on else "remove"
    script = ("Start-Process -FilePath '%s' -ArgumentList '\"%s\" %s \"%s\"' -Verb RunAs -Wait -WindowStyle Hidden"
              % (PY, tool, arg, sites.replace("'", "")))
    return ps(script, timeout=120)


def site_block_active():
    try:
        with open(os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", "drivers", "etc", "hosts"),
                  encoding="utf-8", errors="ignore") as f:
            return "# >>> LIN-LAOSHI-FOCUS" in f.read()
    except Exception:
        return False


# ---- foreground helpers (used by the Commitment Mode watchdog)
user32 = ctypes.windll.user32 if sys.platform == "win32" else None
kernel32 = ctypes.windll.kernel32 if sys.platform == "win32" else None


def foreground_info():
    """(pid, exe name lower) of the foreground window, or (0, '') on the secure desktop."""
    hwnd = user32.GetForegroundWindow()
    if not hwnd:
        return 0, ""
    pid = ctypes.c_ulong(0)
    user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    name = ""
    h = kernel32.OpenProcess(0x1000, False, pid.value)
    if h:
        buf = ctypes.create_unicode_buffer(520)
        size = ctypes.c_ulong(520)
        if kernel32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(size)):
            name = os.path.basename(buf.value).lower()
        kernel32.CloseHandle(h)
    return pid.value, name


def force_foreground(hwnd):
    try:
        user32.ShowWindow(hwnd, 9)                     # SW_RESTORE
        user32.keybd_event(0x12, 0, 0, 0)              # tap ALT so Windows allows the focus change
        user32.keybd_event(0x12, 0, 2, 0)
        user32.SetForegroundWindow(hwnd)
    except Exception:
        pass
