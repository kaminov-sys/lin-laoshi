# -*- coding: utf-8 -*-
"""Voice: neural TTS with disk cache, microphone recording, local speech recognition,
pitch (tone) contours, pinyin comparison and dictionary lookup."""
import asyncio
import difflib
import hashlib
import os
import re
import threading
import time
import wave

import numpy as np

import core

AUDIO_DIR = os.path.join(core.DATA, "audio")
REC_DIR = os.path.join(core.DATA, "rec")
MODEL_DIR = os.path.join(core.DATA, "models")
for d in (AUDIO_DIR, REC_DIR):
    os.makedirs(d, exist_ok=True)

VOICES = [
    {"id": "zh-CN-XiaoxiaoNeural", "lang": "zh", "name": "Xiaoxiao 晓晓", "gender": "Female", "style": "Warm, natural — recommended"},
    {"id": "zh-CN-XiaoyiNeural", "lang": "zh", "name": "Xiaoyi 晓伊", "gender": "Female", "style": "Lively, bright"},
    {"id": "zh-CN-YunxiNeural", "lang": "zh", "name": "Yunxi 云希", "gender": "Male", "style": "Lively, sunny"},
    {"id": "zh-CN-YunjianNeural", "lang": "zh", "name": "Yunjian 云健", "gender": "Male", "style": "Deep, energetic"},
    {"id": "zh-CN-YunyangNeural", "lang": "zh", "name": "Yunyang 云扬", "gender": "Male", "style": "Professional newsreader"},
    {"id": "es-ES-AlvaroNeural", "lang": "es", "name": "Álvaro", "gender": "Male", "style": "Spain · Paco's voice — recommended"},
    {"id": "es-MX-JorgeNeural", "lang": "es", "name": "Jorge", "gender": "Male", "style": "Mexico · friendly"},
    {"id": "es-ES-ElviraNeural", "lang": "es", "name": "Elvira", "gender": "Female", "style": "Spain · clear"},
    {"id": "es-ES-XimenaNeural", "lang": "es", "name": "Ximena", "gender": "Female", "style": "Spain · warm"},
    {"id": "es-MX-DaliaNeural", "lang": "es", "name": "Dalia", "gender": "Female", "style": "Mexico · bright"},
]
VOICE_IDS = {v["id"] for v in VOICES}
VOICE_LANG = {v["id"]: v["lang"] for v in VOICES}


def voices_for(lang):
    return [v for v in VOICES if v["lang"] == lang]


def default_voice(lang=None):
    with core.using(lang or core.cur_lang()):
        v = core.get_settings()["voice"]
    return v if VOICE_LANG.get(v) == (lang or core.cur_lang()) else voices_for(lang or core.cur_lang())[0]["id"]

# ------------------------------------------------------------------ TTS


def tts_path(text, voice, slow):
    key = hashlib.sha1(("%s|%s|%s" % (voice, int(bool(slow)), text)).encode("utf-8")).hexdigest()
    return os.path.join(AUDIO_DIR, voice, key + ".mp3")


def tts(text, voice=None, slow=False, lang=None):
    """Return path of an mp3 for the text (generating + caching if needed), or None when offline."""
    text = (text or "").strip()
    if not text:
        return None
    voice = voice if voice in VOICE_IDS else default_voice(lang)
    p = tts_path(text, voice, slow)
    if os.path.exists(p) and os.path.getsize(p) > 500:
        return p
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".%d.tmp" % threading.get_ident()
    try:
        import edge_tts
        rate = "-35%" if slow else "+0%"

        async def run():
            await edge_tts.Communicate(text, voice, rate=rate).save(tmp)
        asyncio.run(run())
        if os.path.getsize(tmp) < 500:
            raise RuntimeError("empty audio")
        os.replace(tmp, p)
        return p
    except Exception:
        try:
            os.remove(tmp)
        except OSError:
            pass
        return None


_pack = {"running": False, "done": 0, "total": 0, "failed": 0, "voice": ""}


def voicepack_status():
    return dict(_pack)


def all_audio_items(lang="zh"):
    items = []
    for w in core.words(lang):
        items += [(w["hanzi"], False), (w["hanzi"], True), (w["example"], False)]
    items += core.course(lang)["extra"].audio_texts()
    seen, out = set(), []
    for it in items:
        if it not in seen:
            seen.add(it)
            out.append(it)
    return out


def build_voicepack(voice=None, workers=6):
    """Pre-generate every curriculum clip so lessons work offline."""
    if _pack["running"]:
        return
    voice = voice if voice in VOICE_IDS else default_voice()
    items = all_audio_items(VOICE_LANG[voice])
    _pack.update(running=True, done=0, total=len(items), failed=0, voice=voice)

    def work():
        from concurrent.futures import ThreadPoolExecutor

        def one(it):
            ok = None
            for attempt in range(3):
                ok = tts(it[0], voice, it[1])
                if ok:
                    break
                time.sleep(1.5 * (attempt + 1))
            _pack["done"] += 1
            if not ok:
                _pack["failed"] += 1
        with ThreadPoolExecutor(workers) as ex:
            list(ex.map(one, items))
        _pack["running"] = False
    threading.Thread(target=work, daemon=True).start()


# ------------------------------------------------------------------ pinyin helpers
_TONE = {"ā": ("a", 1), "á": ("a", 2), "ǎ": ("a", 3), "à": ("a", 4), "ē": ("e", 1), "é": ("e", 2), "ě": ("e", 3), "è": ("e", 4),
         "ī": ("i", 1), "í": ("i", 2), "ǐ": ("i", 3), "ì": ("i", 4), "ō": ("o", 1), "ó": ("o", 2), "ǒ": ("o", 3), "ò": ("o", 4),
         "ū": ("u", 1), "ú": ("u", 2), "ǔ": ("u", 3), "ù": ("u", 4), "ǖ": ("v", 1), "ǘ": ("v", 2), "ǚ": ("v", 3), "ǜ": ("v", 4), "ü": ("v", 0)}
_MARKS = {"a": "āáǎà", "e": "ēéěè", "i": "īíǐì", "o": "ōóǒò", "u": "ūúǔù", "v": "ǖǘǚǜ"}


def numbered_to_marks(syl):
    """'hao3' -> 'hǎo', 'lv4' -> 'lǜ'."""
    m = re.match(r"^([a-zA-Zü:]+)([1-5])$", syl)
    if not m:
        return syl
    s, tone = m.group(1).replace("u:", "v").replace("ü", "v"), int(m.group(2))
    if tone == 5:
        return s.replace("v", "ü")
    low = s.lower()
    idx = -1
    for ch in "ae":
        if ch in low:
            idx = low.index(ch)
            break
    if idx < 0 and "ou" in low:
        idx = low.index("o")
    if idx < 0:
        for i in range(len(low) - 1, -1, -1):
            if low[i] in "aeiouv":
                idx = i
                break
    if idx < 0:
        return s
    marked = _MARKS[low[idx]][tone - 1]
    return (s[:idx] + marked + s[idx + 1:]).replace("v", "ü")


def hanzi_syllables(text):
    """[(hanzi, base_syllable, tone)] for every Chinese character in text (tone 5 = neutral)."""
    from pypinyin import pinyin, Style
    chars = [c for c in text if "一" <= c <= "鿿"]
    if not chars:
        return []
    py = pinyin("".join(chars), style=Style.TONE3, neutral_tone_with_five=True, errors="ignore")
    out = []
    for c, p in zip(chars, py):
        m = re.match(r"^([a-zü]+)([1-5])?$", p[0])
        out.append((c, m.group(1) if m else p[0], int(m.group(2) or 5) if m else 5))
    return out


def to_pinyin(text):
    from pypinyin import pinyin, Style
    return " ".join(p[0] for p in pinyin(text, style=Style.TONE, errors="ignore"))


def marked_syllables(pinyin_marked):
    """Parse authoritative tone-marked pinyin ('nǐ hǎo', 'péngyou') into [(base, tone)] is ambiguous for
    multi-syllable words, so we only extract the tone sequence in order of marked vowels."""
    tones = []
    for ch in pinyin_marked:
        if ch in _TONE and _TONE[ch][1]:
            tones.append(_TONE[ch][1])
    return tones


def compare_speech(expected, heard):
    """Compare what whisper heard with the expected Chinese text, syllable by syllable."""
    exp = hanzi_syllables(expected)
    got = hanzi_syllables(heard)
    a = [e[1] for e in exp]
    b = [g[1] for g in got]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    detail = [{"hanzi": e[0], "syl": e[1], "tone": e[2], "state": "missing", "heard_tone": None} for e in exp]
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                e, g = exp[i1 + k], got[j1 + k]
                d = detail[i1 + k]
                same = e[2] == g[2] or 5 in (e[2], g[2])   # neutral tone is context-dependent: don't penalise
                d["state"] = "ok" if same else "tone"
                d["heard_tone"] = g[2]
                d["heard"] = g[0]
        elif tag == "replace":
            for k in range(min(i2 - i1, j2 - j1)):
                d = detail[i1 + k]
                d["state"] = "wrong"
                d["heard"] = got[j1 + k][0]
                d["heard_syl"] = got[j1 + k][1]
    TN = {1: "1st", 2: "2nd", 3: "3rd", 4: "4th", 5: "neutral"}
    for d in detail:
        d["label"] = {"ok": "✓ " + TN[d["tone"]], "tone": "tone: heard %s, need %s" % (TN.get(d["heard_tone"], "?"), TN[d["tone"]]),
                      "wrong": "heard “%s”" % d.get("heard_syl", "?"), "missing": "not heard"}[d["state"]]
    return _score(detail)


def _score(detail):
    n = max(1, len(detail))
    ok = sum(1 for d in detail if d["state"] == "ok")
    tone = sum(1 for d in detail if d["state"] == "tone")
    score = round(100 * (ok + 0.5 * tone) / n)
    verdict = "good" if score >= 85 else ("tone" if (ok + tone) / n >= 0.8 else "bad")
    return {"score": score, "verdict": verdict, "detail": detail, "sound_match": round(100 * (ok + tone) / n)}


def _es_norm(w):
    import unicodedata
    w = "".join(c for c in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ]", "", w.replace("ñ", "ñ"))


def _es_words(text):
    return [w for w in re.split(r"[\s¿?¡!.,;:—\"«»()]+", text) if re.search(r"\w", w)]


def compare_speech_es(expected, heard):
    """Word-by-word comparison. Accents are ignored (Whisper's spelling, not your voice, decides them);
    a word that is close but not identical counts as 'close'."""
    exp, got = _es_words(expected), _es_words(heard)
    a, b = [_es_norm(w) for w in exp], [_es_norm(w) for w in got]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    detail = [{"hanzi": w, "state": "missing", "label": "not heard"} for w in exp]
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                detail[i1 + k].update(state="ok", label="✓", heard=got[j1 + k])
        elif tag == "replace":
            for k in range(min(i2 - i1, j2 - j1)):
                r = difflib.SequenceMatcher(a=a[i1 + k], b=b[j1 + k]).ratio()
                close = r >= 0.75
                detail[i1 + k].update(state="tone" if close else "wrong", heard=got[j1 + k],
                                      label=("close: “%s”" if close else "heard “%s”") % got[j1 + k])
    return _score(detail)


# ------------------------------------------------------------------ recording
_rec = {"stream": None, "chunks": [], "t0": 0, "rate": 16000}
SR = 16000
NO_MIC = ("Windows doesn't have a working microphone right now. Connect your headset, or plug a mic into the "
          "headphone jack, and check Settings › System › Sound › Input. If the laptop's built-in microphone is "
          "missing from that list, restarting Windows usually brings it back.")


class NoMicError(RuntimeError):
    pass


def _refresh_devices():
    """PortAudio reads the device list once; re-read it so a headset connected after launch is found."""
    import sounddevice as sd
    if _rec.get("stream") is None:
        try:
            sd._terminate()
            sd._initialize()
        except Exception:
            pass


def _pick_input():
    """Windows' default recording device, or else the first real microphone on a normal (non kernel-streaming) API."""
    import sounddevice as sd
    try:
        d = sd.query_devices(kind="input")
        if d and d["max_input_channels"] > 0:
            return None, d
    except Exception:
        pass
    apis = {i: a["name"] for i, a in enumerate(sd.query_hostapis())}
    for i, d in enumerate(sd.query_devices()):
        name = d["name"].lower()
        if (d["max_input_channels"] > 0 and "WDM-KS" not in apis.get(d["hostapi"], "")
                and not any(x in name for x in ("stereo mix", "what u hear", "loopback"))):
            return i, d
    raise NoMicError(NO_MIC)


def mic_available():
    try:
        _refresh_devices()
        _pick_input()
        return True
    except Exception:
        return False


def rec_start():
    import sounddevice as sd
    rec_cancel()
    _rec["chunks"] = []
    _refresh_devices()
    dev, info = _pick_input()

    def cb(indata, frames, t, status):
        _rec["chunks"].append(indata.copy())
    last = None
    for rate in (SR, int(info.get("default_samplerate") or 48000)):   # some devices only accept their native rate
        try:
            st = sd.InputStream(device=dev, samplerate=rate, channels=1, dtype="float32", callback=cb)
            st.start()
            break
        except Exception as e:
            last = e
    else:
        raise NoMicError("The microphone “%s” could not be opened (%s). Another app may be using it exclusively." % (info["name"], last))
    _rec.update(stream=st, t0=time.time(), rate=rate, device=info["name"])
    return True


def rec_cancel():
    st = _rec.get("stream")
    if st is not None:
        try:
            st.stop()
            st.close()
        except Exception:
            pass
    _rec["stream"] = None


def rec_level():
    ch = _rec["chunks"]
    if not ch or _rec["stream"] is None:
        return 0.0
    return float(min(1.0, np.sqrt(np.mean(ch[-1] ** 2)) * 12))


def rec_stop():
    """Stop recording; return (samples float32 mono 16 kHz, wav path)."""
    rec_cancel()
    if not _rec["chunks"]:
        return np.zeros(0, dtype="float32"), None
    x = np.concatenate(_rec["chunks"]).reshape(-1)
    _rec["chunks"] = []
    rate = _rec.get("rate", SR)
    if rate != SR and len(x):                       # resample to the 16 kHz Whisper expects
        n = int(len(x) * SR / rate)
        x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype("float32")
    peak = float(np.max(np.abs(x))) if len(x) else 0.0
    if peak > 0.001:
        x = x / peak * 0.9
    path = os.path.join(REC_DIR, "last.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())
    return x, path


# ------------------------------------------------------------------ speech recognition (local Whisper)
_model = {"m": None, "loading": False, "error": None}


def stt_ready():
    return _model["m"] is not None


def stt_status():
    have = os.path.isdir(MODEL_DIR) and any("whisper" in d for d in os.listdir(MODEL_DIR))
    return {"ready": stt_ready(), "loading": _model["loading"], "installed": have, "error": _model["error"],
            "mic": mic_available()}


def load_stt(block=False):
    if _model["m"] is not None or _model["loading"]:
        return

    def work():
        _model["loading"] = True
        try:
            from faster_whisper import WhisperModel
            flat = os.path.join(MODEL_DIR, "whisper-small")      # plain-folder copy used by the portable build
            src = flat if os.path.isfile(os.path.join(flat, "model.bin")) else "small"
            _model["m"] = WhisperModel(src, device="cpu", compute_type="int8", download_root=MODEL_DIR,
                                       cpu_threads=min(8, os.cpu_count() or 4), local_files_only=True)
        except Exception as e:
            msg = repr(e)
            if "Application Control" in msg or getattr(e, "winerror", None) == 4551:
                msg = ("Windows Smart App Control blocked the speech-recognition engine (ctranslate2.dll, which its "
                       "makers do not digitally sign). Pronunciation still shows your melody next to the teacher's; "
                       "only automatic scoring is unavailable on this computer.")
            _model["error"] = msg
        _model["loading"] = False
    if block:
        work()
    else:
        threading.Thread(target=work, daemon=True).start()


def transcribe(samples, lang="zh"):
    if _model["m"] is None:
        load_stt(block=True)
    if _model["m"] is None:
        return None
    prompt = "以下是普通话的句子。" if lang == "zh" else "Hola. Esta es una frase en español."
    segs, _ = _model["m"].transcribe(samples, language=lang, beam_size=5, temperature=0.0,
                                     initial_prompt=prompt, condition_on_previous_text=False,
                                     vad_filter=False, without_timestamps=True)
    text = ("" if lang == "zh" else " ").join(s.text.strip() for s in segs).strip()
    if lang == "zh":
        try:
            text = _to_simplified(text)
        except Exception:
            pass
    return text


_T2S = None


def _to_simplified(text):
    """Whisper sometimes answers in traditional characters; map through CC-CEDICT pairs."""
    global _T2S
    if _T2S is None:
        _T2S = {}
        load_dict()
        for trad, simp in _DICT_T2S:
            if len(trad) == 1 and trad != simp:
                _T2S[trad] = simp
    return "".join(_T2S.get(c, c) for c in text)


# ------------------------------------------------------------------ pitch contour
def decode_audio(path):
    """Decode any audio file to mono float32 at 16 kHz using PyAV."""
    import av
    c = av.open(path)
    rs = av.AudioResampler(format="flt", layout="mono", rate=SR)
    out = []
    for frame in c.decode(audio=0):
        for f in rs.resample(frame):
            out.append(f.to_ndarray().reshape(-1))
    for f in rs.resample(None):
        out.append(f.to_ndarray().reshape(-1))
    c.close()
    return np.concatenate(out) if out else np.zeros(0, dtype="float32")


def pitch_contour(x, points=80):
    """Autocorrelation pitch tracker. Returns semitones relative to the speaker's median (None = unvoiced)."""
    if x is None or len(x) < SR // 5:
        return []
    x = x.astype("float64")
    x = x - np.mean(x)
    win, hop = int(0.04 * SR), int(0.01 * SR)
    lo, hi = SR // 450, SR // 70
    rms_all = np.sqrt(np.mean(x ** 2)) + 1e-9
    f0 = []
    hann = np.hanning(win)
    for i in range(0, len(x) - win, hop):
        fr = x[i:i + win]
        if np.sqrt(np.mean(fr ** 2)) < 0.35 * rms_all:
            f0.append(np.nan)
            continue
        fr = fr * hann
        spec = np.fft.rfft(fr, 2 * win)
        ac = np.fft.irfft(spec * np.conj(spec))[:win]
        if ac[0] <= 0:
            f0.append(np.nan)
            continue
        ac = ac / ac[0]
        seg = ac[lo:hi]
        k = int(np.argmax(seg))
        if seg[k] < 0.5:
            f0.append(np.nan)
            continue
        f0.append(SR / (k + lo))
    f0 = np.array(f0)
    voiced = f0[~np.isnan(f0)]
    if len(voiced) < 5:
        return []
    med = np.median(voiced)
    f0[(f0 > med * 1.9) | (f0 < med / 1.9)] = np.nan          # octave errors
    st = 12 * np.log2(f0 / med)
    idx = np.where(~np.isnan(st))[0]                           # trim leading / trailing silence
    st = st[idx[0]:idx[-1] + 1]
    sm = st.copy()                                             # median smooth
    for i in range(len(st)):
        w = st[max(0, i - 2):i + 3]
        w = w[~np.isnan(w)]
        sm[i] = np.median(w) if len(w) >= 2 and not np.isnan(st[i]) else np.nan
    if len(sm) > points:
        pos = np.linspace(0, len(sm) - 1, points).astype(int)
        sm = sm[pos]
    return [None if np.isnan(v) else round(float(v), 2) for v in sm]


def reference_contour(text, slow=True, lang=None):
    p = tts(text, None, slow, lang)
    if not p:
        return []
    try:
        return pitch_contour(decode_audio(p))
    except Exception:
        return []


def analyse_recording(expected, lang=None):
    lang = lang or core.cur_lang()
    x, path = rec_stop()
    dur = len(x) / SR
    res = {"duration": round(dur, 2), "wav": bool(path), "text": None, "stt": stt_status()}
    if dur < 0.3 or float(np.sqrt(np.mean(x ** 2))) < 0.003:
        res["error"] = "silent"
        return res
    res["pitch"] = pitch_contour(x)
    short = len(expected) <= 4 if lang == "zh" else len(expected.split()) <= 1
    res["ref_pitch"] = reference_contour(expected, slow=short, lang=lang) if expected else []
    try:
        text = transcribe(x, lang)
    except Exception as e:
        text = None
        res["stt_error"] = repr(e)
    if text is not None:
        res["text"] = text
        if lang == "zh":
            res["heard_pinyin"] = to_pinyin(text)
            res.update(compare_speech(expected, text))
        else:
            res["heard_pinyin"] = ""
            res.update(compare_speech_es(expected, text))
    return res


# ------------------------------------------------------------------ dictionary (CC-CEDICT, optional)
_DICT = None
_DICT_T2S = []
_EN_INDEX = None


def load_dict():
    global _DICT, _EN_INDEX
    if _DICT is not None:
        return _DICT
    _DICT = {}
    p = os.path.join(core.DATA, "cedict.txt")
    if os.path.exists(p):
        rx = re.compile(r"^(\S+) (\S+) \[([^\]]+)\] /(.+)/\s*$")
        with open(p, encoding="utf-8") as f:
            for line in f:
                if line.startswith("#"):
                    continue
                m = rx.match(line)
                if not m:
                    continue
                trad, simp, py, defs = m.groups()
                _DICT_T2S.append((trad, simp))
                defs = [d for d in defs.split("/") if d and not d.startswith("CL:")]
                if not defs or defs[0].startswith(("variant of", "old variant", "surname ")):
                    if simp in _DICT:
                        continue
                e = _DICT.setdefault(simp, {"pinyin": " ".join(numbered_to_marks(s) for s in py.split()), "defs": []})
                e["defs"] += defs[:6]
    return _DICT


def lookup_es(query):
    """Spanish has no offline dictionary bundled: search the course (words, phrases) both directions."""
    q = _es_norm(query)
    ql = query.strip().lower()
    out = []
    for w in core.words("es"):
        bare = _es_norm(re.sub(r"^(el|la|los|las) ", "", w["hanzi"].lower()))
        if q and (q == _es_norm(w["hanzi"]) or q == bare or re.search(r"\b%s\b" % re.escape(ql), w["english"].lower())):
            out.append({"hanzi": w["hanzi"], "pinyin": w["pinyin"], "defs": [w["english"]], "mine": True})
    words_in = [t for t in _es_words(query)]
    if len(words_in) > 1 and not out:
        for t in words_in:
            r = lookup_es(t)["items"]
            out += r[:1]
    for v in core.course("es")["extra"].VERBS:
        forms = v["present"] + v["preterite"]
        if q in [_es_norm(f) for f in forms] and not any(o["hanzi"] == v["inf"] for o in out):
            out.append({"hanzi": v["inf"], "pinyin": "", "defs": ["%s (a form of %s)" % (v["en"], v["inf"])], "mine": True})
    return {"kind": "es", "pinyin": "", "items": out[:10]}


def lookup(query, lang=None):
    """Dictionary lookup for Chinese text (segment greedily) or an English word."""
    if (lang or core.cur_lang()) == "es":
        return lookup_es(query)
    d = load_dict()
    query = query.strip()
    out = []
    if re.search(r"[一-鿿]", query):
        i = 0
        while i < len(query):
            if not ("一" <= query[i] <= "鿿"):
                i += 1
                continue
            for L in range(min(6, len(query) - i), 0, -1):
                w = query[i:i + L]
                mine = core.by_term("zh").get(w)
                if mine or w in d:
                    out.append({"hanzi": w, "pinyin": mine["pinyin"] if mine else d[w]["pinyin"],
                                "defs": [mine["english"]] if mine else d[w]["defs"][:4]})
                    i += L
                    break
            else:
                i += 1
        return {"kind": "zh", "pinyin": to_pinyin(query), "items": out}
    ql = query.lower()
    for w in core.words("zh"):
        if re.search(r"\b%s\b" % re.escape(ql), w["english"].lower()):
            out.append({"hanzi": w["hanzi"], "pinyin": w["pinyin"], "defs": [w["english"]], "mine": True})
    if d and len(out) < 8:
        cands = []
        for h, e in d.items():
            for k, df in enumerate(e["defs"][:3]):
                dl = df.lower()
                if dl == ql or dl == "to " + ql:
                    cands.append((k, len(h), h))
                    break
        cands.sort()
        have = {o["hanzi"] for o in out}
        for _, _, h in cands[:8]:
            if h not in have:
                out.append({"hanzi": h, "pinyin": d[h]["pinyin"], "defs": d[h]["defs"][:4]})
    return {"kind": "en", "items": out[:10]}
