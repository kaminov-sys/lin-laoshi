# -*- coding: utf-8 -*-
"""Lin Laoshi — Chinese Immersion. Desktop entry point.

  main.py             open the app
  main.py --startup   (Windows startup) open only if today's session is unfinished
  main.py --daily     (scheduled reminder) same, and bring an already-open app to the front
  main.py --server    run only the local server (for testing in a browser)
"""
import os
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if "--testdb" in sys.argv:                 # automated tests: throw-away database + separate port
    os.environ["LIN_DB_PATH"] = os.path.join(os.getcwd(), "data", "test", "test.db")
    os.environ.setdefault("LIN_PORT", "47616")
    os.makedirs(os.path.dirname(os.environ["LIN_DB_PATH"]), exist_ok=True)

import core      # noqa: E402
import server    # noqa: E402
import speech    # noqa: E402
import winsys    # noqa: E402

LOG = os.path.join(core.DATA, "app.log")


def log(*a):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + " ".join(str(x) for x in a) + "\n")
    except Exception:
        pass


class Controller:
    """Owns the window. Commitment Mode = fullscreen + always-on-top + close interception + gentle
    refocus. Deliberately NOT blocked: Task Manager, Ctrl+Alt+Del, Win+L, the in-app emergency exit,
    and an automatic release after `max_lock_minutes`."""

    def __init__(self):
        self.window = None
        self.locked = False
        self.fullscreen = False
        self.paused_until = 0
        self.lock_started = 0
        self.events = []
        self.quitting = False
        self._lk = threading.Lock()
        self._away = 0

    # -- helpers
    def hwnd(self):
        try:
            return int(self.window.native.Handle.ToInt64())
        except Exception:
            return 0

    def push(self, kind, **kw):
        with self._lk:
            self.events.append(dict(kind=kind, **kw))
            self.events = self.events[-20:]

    def pop_events(self):
        with self._lk:
            ev, self.events = self.events, []
        return ev

    def state(self):
        return {"locked": self.locked, "fullscreen": self.fullscreen, "desktop": True,
                "paused_until": self.paused_until if self.paused_until > time.time() else 0}

    def _set_fullscreen(self, on):
        if self.window and on != self.fullscreen:
            try:
                self.window.toggle_fullscreen()
                self.fullscreen = on
            except Exception as e:
                log("fullscreen error", e)

    def _set_top(self, on):
        try:
            self.window.on_top = on
        except Exception as e:
            log("on_top error", e)

    # -- actions
    def lock(self):
        if self.locked or not self.window:
            return
        self.locked = True
        self.lock_started = time.time()
        self.paused_until = 0
        self._set_fullscreen(True)
        self._set_top(True)
        log("commitment lock on")

    def unlock(self):
        if not self.locked:
            return
        self.locked = False
        self._set_top(False)
        self._set_fullscreen(False)
        log("commitment lock off")

    def pause(self, minutes):
        self.paused_until = time.time() + minutes * 60
        self._set_top(False)
        try:
            self.window.minimize()
        except Exception:
            pass
        return True

    def toggle_fullscreen(self):
        if not self.locked:
            self._set_fullscreen(not self.fullscreen)

    def show(self):
        try:
            self.window.restore()
            self.window.show()
            winsys.force_foreground(self.hwnd())
        except Exception as e:
            log("show error", e)

    def quit(self):
        self.quitting = True
        try:
            self.window.destroy()
        except Exception:
            os._exit(0)

    # -- events
    def on_closing(self):
        if self.quitting or not self.locked:
            return True
        self.push("leave")
        return False                       # cancel the close: objectives are not finished

    def watchdog(self):
        me = os.getpid()
        allowed = {"taskmgr.exe", "lockapp.exe", "consent.exe", "logonui.exe", "shellexperiencehost.exe"}
        while not self.quitting:
            time.sleep(2.0)
            try:
                if not self.locked:
                    continue
                s = core.get_settings()
                if time.time() - self.lock_started > 60 * s["max_lock_minutes"]:
                    log("auto-release after max lock time")
                    self.unlock()
                    self.push("released")
                    continue
                if self.paused_until:
                    if time.time() < self.paused_until:
                        continue
                    self.paused_until = 0
                    self._set_top(True)
                    self.show()
                    self.push("resume")
                    continue
                pid, exe = winsys.foreground_info()
                if pid == 0 or pid == me or exe in allowed:
                    self._away = 0
                    continue
                self._away += 1
                if self._away >= 2:        # ~4 s somewhere else
                    self._away = 0
                    self._set_top(True)
                    self.show()
                    self.push("nag", exe=exe)
            except Exception as e:
                log("watchdog error", e)


def main():
    args = sys.argv[1:]
    auto = "--startup" in args or "--daily" in args
    if "--server" in args:
        server.serve()
        speech.load_stt()
        print("Serving on http://127.0.0.1:%d" % server.PORT, flush=True)
        while True:
            time.sleep(3600)

    if server.already_running():
        if not auto or not core.public_day(core.day_state())["completed"]:
            server.tell_running("show")
        return
    s = core.get_settings()
    day = core.public_day(core.day_state())
    if auto and (day["completed"] or day["skipped"] or not s["onboarded"]):
        return                                         # nothing to nag about

    # allow the teacher to speak without a click, and keep WebView2 data inside the app folder
    os.environ["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = "--autoplay-policy=no-user-gesture-required"
    import webview

    ctl = Controller()
    server.ctl = ctl
    server.serve()
    speech.load_stt()

    want_lock = bool(s["onboarded"] and s["commitment"] and not day["completed"] and not day["skipped"])
    win = webview.create_window(
        "林老师 · Chinese Immersion", "http://127.0.0.1:%d/" % server.PORT,
        width=1400, height=880, min_size=(1100, 720), background_color="#F4EEE3", text_select=False)
    ctl.window = win
    win.events.closing += ctl.on_closing

    def started():
        threading.Thread(target=ctl.watchdog, daemon=True).start()
        if want_lock:
            time.sleep(0.8)
            ctl.lock()
        if "--selftest-exit" in args:                  # used by the automated test only
            time.sleep(float(os.environ.get("LIN_SELFTEST_SECONDS", "8")))
            log("selftest state", ctl.state(), "hwnd", ctl.hwnd())
            ctl.quit()

    log("start", args)
    webview.start(started, private_mode=False, storage_path=os.path.join(core.DATA, "webview"))
    log("exit")
    os._exit(0)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        log("FATAL", traceback.format_exc())
        raise
