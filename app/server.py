# -*- coding: utf-8 -*-
"""Local HTTP server: static UI + JSON API. Bound to 127.0.0.1 only."""
import json
import mimetypes
import os
import threading
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import core
import speech
import winsys

WEB = os.path.join(core.ROOT, "web")
PORT = int(os.environ.get("LIN_PORT", "47615"))
ctl = None            # window controller, injected by main.py
mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("font/ttf", ".ttf")


class NullCtl:
    """Used when the UI runs in a plain browser (testing)."""
    locked = False

    def state(self):
        return {"locked": False, "fullscreen": False, "paused_until": 0, "desktop": False}

    def lock(self): pass
    def unlock(self): pass
    def pause(self, minutes): return False
    def quit(self): pass
    def show(self): pass
    def pop_events(self): return []
    def toggle_fullscreen(self): pass


def get_ctl():
    return ctl or NullCtl()


# ------------------------------------------------------------------ Ollama (optional local AI chat)
OLLAMA = "http://127.0.0.1:11434"


def ollama_status():
    try:
        with urllib.request.urlopen(OLLAMA + "/api/tags", timeout=1.5) as r:
            models = [m["name"] for m in json.loads(r.read()).get("models", [])]
        want = core.get_settings()["ollama_model"]
        model = want if want in models else next((m for m in models if m.split(":")[0] == want.split(":")[0]), None)
        return {"running": True, "models": models, "model": model or (models[0] if models else None)}
    except Exception:
        return {"running": False, "models": [], "model": None}


def ollama_chat(messages, mode):
    st = ollama_status()
    if not st["model"]:
        return {"error": "no_model"}
    s = core.get_settings()
    cards = core.card_rows()
    known = [h for h in cards][:400]
    lvl = core.stats()["hsk_level"]
    if core.cur_lang() == "es":
        system = (
            "You are Maestro Paco, an enthusiastic, theatrical Spanish teacher from Seville who talks like a proud matador "
            "(¡olé!, bullfighting metaphors) while chatting with your student %s. The student is around CEFR %s and knows these words: %s. "
            "Speak simple Spanish (Spain) using mostly those words; keep it to one or two short sentences and always end with a question. "
            "If the student's last message has Spanish mistakes, correct it. If they write in English, help them say it in Spanish. "
            'Reply ONLY with JSON: {"zh": "your reply in Spanish", "en": "English translation of your reply", '
            '"correction": "corrected version of the student’s Spanish, or empty string if it was fine or not Spanish", '
            '"note": "one short teaching tip in English, can be playful, or empty"}'
            % (s["name"] or "the student", core.LANG_INFO["es"]["levels"].get(lvl, "A1"), ", ".join(known) or "(almost none yet)"))
    else:
        system = (
        "You are 林老师 (Teacher Lin), a friendly but demanding, witty Mandarin teacher talking with your student %s. "
        "The student is around HSK %d and knows these words: %s. "
        "Speak simple Mandarin using mostly those words; keep your Chinese to one or two short sentences. "
        "Always keep the conversation going with a question. If the student's last message contains Chinese with mistakes, correct it. "
        "If the student writes in English, help them say it in Chinese. "
        'Reply ONLY with JSON: {"zh": "your reply in simplified Chinese", "en": "English translation of your reply", '
        '"correction": "corrected version of the student\'s Chinese, or empty string if it was fine or not Chinese", '
        '"note": "one short teaching tip in English, can be playful, or empty"}'
        % (s["name"] or "the student", lvl, "、".join(known) or "(almost none yet)"))
    if mode == "correct":
        system += " The student explicitly wants their sentence corrected: be precise in 'correction' and explain why in 'note'."
    if mode == "translate":
        system += " The student wants a translation: put the %s translation in 'zh' and the English meaning in 'en'." % core.LANG_INFO[core.cur_lang()]["name"]
    body = {"model": st["model"], "stream": False, "format": "json",
            "messages": [{"role": "system", "content": system}] + messages[-12:], "options": {"temperature": 0.6}}
    req = urllib.request.Request(OLLAMA + "/api/chat", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            content = json.loads(r.read())["message"]["content"]
        try:
            out = json.loads(content)
        except Exception:
            out = {"zh": content, "en": "", "correction": "", "note": ""}
        out = {k: str(out.get(k) or "") for k in ("zh", "en", "correction", "note")}
        out["pinyin"] = speech.to_pinyin(out["zh"]) if out["zh"] and core.cur_lang() == "zh" else ""
        out["model"] = st["model"]
        return out
    except Exception as e:
        return {"error": repr(e)}


# ------------------------------------------------------------------ API
def api_get(path, qs):
    if path == "/api/ping":
        return {"ok": True, "app": "lin-laoshi"}
    if path == "/api/license":
        return core.license_state()
    if path == "/api/bootstrap":
        b = core.bootstrap()
        b["license"] = core.license_state()
        b["voices"] = speech.voices_for(core.cur_lang())
        b["window"] = get_ctl().state()
        b["stt"] = speech.stt_status()
        b["system"] = {"site_block": winsys.site_block_active()}
        return b
    if path == "/api/poll":
        return {"events": get_ctl().pop_events(), "window": get_ctl().state(), "level": speech.rec_level(),
                "today": core.today(), "lock_needed": core.lock_needed()}
    if path == "/api/stats":
        return {"stats": core.stats(), "day": core.public_day(core.day_state())}
    if path == "/api/rec/level":
        return {"level": speech.rec_level()}
    if path == "/api/stt":
        return speech.stt_status()
    if path == "/api/voicepack":
        return speech.voicepack_status()
    if path == "/api/chat/status":
        return ollama_status()
    if path == "/api/dict":
        return speech.lookup(qs.get("q", [""])[0], core.cur_lang())
    if path == "/api/pitch":
        return {"pitch": speech.reference_contour(qs.get("text", [""])[0], qs.get("slow", ["1"])[0] == "1")}
    if path == "/api/system":
        return {"startup": winsys.startup_enabled(), "reminder": winsys.reminder_time(),
                "site_block": winsys.site_block_active()}
    return None


def api_post(path, d):
    c = get_ctl()
    if path == "/api/license/unlock":
        return core.license_unlock(d.get("password", ""))
    if path == "/api/answer":
        r = core.record_answer(d.get("hanzi"), bool(d.get("correct")), d.get("ex_type", ""), d.get("ms", 0),
                               d.get("chosen"), d.get("context", "practice"))
        return r
    if path == "/api/day/stage":
        r = core.complete_stage(d.get("stage"), d.get("data"))
        if r.get("day_complete") and not core.lock_needed():
            c.unlock()
            if winsys.site_block_active():
                threading.Thread(target=winsys.set_site_block, args=(False,), daemon=True).start()
        return r
    if path == "/api/introduce":
        for hz in d.get("hanzi", [])[:8]:
            if hz in core.by_term():
                core.introduce(hz)
        core.add_event("bonus_words", len(d.get("hanzi", [])))
        return {"ok": True, "unlocked": core.check_achievements()}
    if path == "/api/day/known":
        return core.replace_known(d.get("hanzi"))
    if path == "/api/day/emergency":
        if (d.get("phrase") or "").strip().lower() != "i choose to skip today":
            return {"ok": False, "error": "phrase"}
        core.emergency_exit(d.get("reason", ""))
        c.unlock()
        if winsys.site_block_active():
            threading.Thread(target=winsys.set_site_block, args=(False,), daemon=True).start()
        return {"ok": True}
    if path == "/api/day/leave":
        st = core.day_state()
        st["leave_attempts"] = st.get("leave_attempts", 0) + 1
        core.save_day(st)
        return {"ok": True}
    if path == "/api/event":
        core.add_event(d.get("kind", "misc"), d.get("value", ""))
        core.add_xp(min(int(d.get("xp", 0)), 200), d.get("kind", "misc"))
        return {"unlocked": core.check_achievements(), "stats": core.stats()}
    if path == "/api/settings":
        s = core.set_settings(d)
        return {"settings": s}
    if path == "/api/system":
        out = {}
        if "startup" in d:
            out["startup"] = winsys.set_startup(bool(d["startup"]))[0]
            core.set_settings({"startup": bool(d["startup"])})
        if "reminder" in d:
            ok, msg = winsys.set_reminder(d["reminder"] or None)
            out["reminder"] = ok
            out["reminder_msg"] = msg
            core.set_settings({"reminder": bool(d["reminder"])})
            if d["reminder"]:
                core.set_settings({"daily_time": d["reminder"]})
        if "site_block" in d:
            winsys.set_site_block(bool(d["site_block"]), core.get_settings()["blocked_sites"])
            out["site_block"] = winsys.site_block_active()
        if d.get("desktop_shortcut"):
            out["desktop_shortcut"] = winsys.create_desktop_shortcut()[0]
        return out
    if path == "/api/window":
        a = d.get("action")
        if a == "lock":
            if core.lock_needed():
                c.lock()
        elif a == "unlock":
            if not core.lock_needed():
                c.unlock()
        elif a == "pause":
            st = core.day_state()
            if st.get("pauses", 0) >= 2:
                return {"ok": False, "error": "No pauses left today"}
            st["pauses"] = st.get("pauses", 0) + 1
            core.save_day(st)
            c.pause(5)
        elif a == "quit":
            if c.locked and core.lock_needed():
                return {"ok": False, "error": "locked"}
            c.quit()
        elif a == "fullscreen":
            c.toggle_fullscreen()
        elif a == "show":
            c.show()
        return {"ok": True, "window": c.state()}
    if path == "/api/rec/start":
        try:
            speech.rec_start()
            return {"ok": True, "device": speech._rec.get("device")}
        except speech.NoMicError as e:
            return {"ok": False, "error": "no_mic", "message": str(e)}
        except Exception as e:
            return {"ok": False, "error": repr(e), "message": "The microphone could not be started: %s" % e}
    if path == "/api/rec/stop":
        r = speech.analyse_recording(d.get("expected", ""), core.cur_lang())
        core.add_event("speak", d.get("expected", ""))
        if r.get("verdict") == "good":
            core.add_event("speak_good", d.get("expected", ""))
            core.add_xp(8, "speak")
        r["unlocked"] = core.check_achievements()
        return r
    if path == "/api/rec/cancel":
        speech.rec_cancel()
        return {"ok": True}
    if path == "/api/voicepack":
        speech.build_voicepack(d.get("voice"))
        return speech.voicepack_status()
    if path == "/api/chat":
        return ollama_chat(d.get("messages", []), d.get("mode", "chat"))
    return None


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def _ok_origin(self):
        host = (self.headers.get("Host") or "").split(":")[0]
        if host not in ("127.0.0.1", "localhost"):
            return False
        origin = self.headers.get("Origin")
        if origin and urllib.parse.urlparse(origin).hostname not in ("127.0.0.1", "localhost"):
            return False
        return True

    LICENSE_OPEN = {"/api/ping", "/api/license", "/api/license/unlock", "/api/poll", "/api/window"}

    def _license_blocked(self, path):
        return path.startswith("/api/") and path not in self.LICENSE_OPEN and core.license_state()["locked"]

    def _set_lang(self, qs):
        lang = self.headers.get("X-Lang") or (qs.get("lang") or [None])[0]
        if lang not in core.LANGS:
            lang = core.raw_settings().get("last_lang", "zh")
        core.set_lang(lang)

    def _send(self, code, body, ctype="application/json", extra=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        try:
            self.wfile.write(body)
        except Exception:
            pass

    def _file(self, path, cache=False):
        if not os.path.isfile(path):
            return self._send(404, b"not found", "text/plain")
        ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype == "application/javascript":
            ctype += "; charset=utf-8"
        with open(path, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "max-age=86400" if cache else "no-store")
        self.end_headers()
        try:
            self.wfile.write(data)
        except Exception:
            pass

    def do_GET(self):
        if not self._ok_origin():
            return self._send(403, b"forbidden", "text/plain")
        u = urllib.parse.urlparse(self.path)
        path, qs = u.path, urllib.parse.parse_qs(u.query)
        self._set_lang(qs)
        if self._license_blocked(path):
            return self._send(403, {"error": "license"})
        try:
            if path == "/api/tts":
                p = speech.tts(qs.get("text", [""])[0], qs.get("voice", [None])[0], qs.get("slow", ["0"])[0] == "1", core.cur_lang())
                if not p:
                    return self._send(503, {"error": "Voice unavailable (offline and not cached)"})
                return self._file(p, cache=True)
            if path == "/api/rec/last.wav":
                return self._file(os.path.join(speech.REC_DIR, "last.wav"))
            if path.startswith("/api/"):
                r = api_get(path, qs)
                return self._send(200 if r is not None else 404, r if r is not None else {"error": "unknown"})
            rel = "index.html" if path in ("/", "") else urllib.parse.unquote(path.lstrip("/"))
            full = os.path.normpath(os.path.join(WEB, rel))
            if not full.startswith(WEB):
                return self._send(403, b"forbidden", "text/plain")
            return self._file(full, cache=rel.startswith(("fonts/", "hanzi/", "vendor/")))
        except Exception as e:
            import traceback
            traceback.print_exc()
            return self._send(500, {"error": repr(e)})

    def do_POST(self):
        if not self._ok_origin():
            return self._send(403, b"forbidden", "text/plain")
        try:
            self._set_lang(urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query))
            if self._license_blocked(urllib.parse.urlparse(self.path).path):
                return self._send(403, {"error": "license"})
            n = int(self.headers.get("Content-Length") or 0)
            d = json.loads(self.rfile.read(n) or b"{}") if n else {}
            r = api_post(urllib.parse.urlparse(self.path).path, d)
            return self._send(200 if r is not None else 404, r if r is not None else {"error": "unknown"})
        except Exception as e:
            import traceback
            traceback.print_exc()
            return self._send(500, {"error": repr(e)})


def serve():
    httpd = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    httpd.daemon_threads = True
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def already_running():
    try:
        with urllib.request.urlopen("http://127.0.0.1:%d/api/ping" % PORT, timeout=1) as r:
            return json.loads(r.read()).get("app") == "lin-laoshi"
    except Exception:
        return False


def tell_running(action="show"):
    try:
        req = urllib.request.Request("http://127.0.0.1:%d/api/window" % PORT, data=json.dumps({"action": action}).encode(),
                                     headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=2).read()
    except Exception:
        pass
