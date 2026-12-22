# -*- coding: utf-8 -*-
"""Database, daily-session logic, spaced repetition bookkeeping and gamification — per course.

A course is a language ('zh' Chinese with Lin Laoshi, 'es' Spanish with Maestro Paco). The active
course for a request is held per thread (set by server.py from the X-Lang header)."""
import contextlib
import datetime as dt
import hashlib
import hmac
import json
import math
import os
import sqlite3
import threading
import time

import srs
from content import words as zh_words, extra as zh_extra, es_words, es_extra

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.environ.get("LIN_DATA_DIR") or os.path.join(ROOT, "data")
os.makedirs(DATA, exist_ok=True)
DB_PATH = os.environ.get("LIN_DB_PATH") or os.path.join(DATA, "lin.db")

LANGS = ("zh", "es")
LANG_INFO = {
    "zh": {"name": "Chinese", "native": "中文", "teacher": "Lin Laoshi", "level_prefix": "HSK ", "levels": {}},
    "es": {"name": "Spanish", "native": "Español", "teacher": "Maestro Paco", "level_prefix": "", "levels": {1: "A1", 2: "A2", 3: "B1", 4: "B2"}},
}
_COURSES = {}


def course(lang=None):
    lang = lang or cur_lang()
    if lang not in _COURSES:
        wm, ex = (zh_words, zh_extra) if lang == "zh" else (es_words, es_extra)
        ws = wm.load_words()
        for w in ws:
            w.setdefault("ex_tokens", w["ex_seg"].split(" "))
            w.setdefault("ex_target", w["hanzi"])
        _COURSES[lang] = {"words": ws, "by": {w["hanzi"]: w for w in ws}, "categories": wm.CATEGORIES, "extra": ex}
    return _COURSES[lang]


def words(lang=None):
    return course(lang)["words"]


def by_term(lang=None):
    return course(lang)["by"]


# ------------------------------------------------------------------ current course (per thread)
_ctx = threading.local()


def set_lang(lang):
    _ctx.lang = lang if lang in LANGS else "zh"


def cur_lang():
    return getattr(_ctx, "lang", "zh")


@contextlib.contextmanager
def using(lang):
    prev = cur_lang()
    set_lang(lang)
    try:
        yield
    finally:
        set_lang(prev)


DEFAULTS = {
    "name": "", "voice": "zh-CN-XiaoxiaoNeural", "voice_es": "es-ES-AlvaroNeural", "commitment": True, "daily_time": "19:00",
    "reminder": False, "startup": False, "pass_score": 80, "new_per_day": 4, "sfx": True,
    "onboarded": False, "focus_category": "", "focus_category_es": "", "block_sites": False, "ollama_model": "qwen2.5:3b",
    "speak_banter": True, "max_lock_minutes": 120, "review_cap": 24, "last_lang": "zh",
    "required_zh": True, "required_es": False, "license_since": None, "license_seen": None,
    "blocked_sites": "youtube.com, facebook.com, instagram.com, tiktok.com, x.com, twitter.com, reddit.com, netflix.com",
}
PER_LANG = ("voice", "focus_category")   # stored as key (zh) / key_es (es)

_lock = threading.RLock()
_conn = None
_fake_date = os.environ.get("LIN_FAKE_DATE")  # testing only

SCHEMA = """
CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS cards(
    lang TEXT NOT NULL DEFAULT 'zh', hanzi TEXT, status TEXT, introduced TEXT, stability REAL, difficulty REAL,
    due TEXT, last_review TEXT, reps INTEGER DEFAULT 0, lapses INTEGER DEFAULT 0,
    correct INTEGER DEFAULT 0, wrong INTEGER DEFAULT 0, leech INTEGER DEFAULT 0, PRIMARY KEY(lang, hanzi));
CREATE TABLE IF NOT EXISTS reviews(id INTEGER PRIMARY KEY, ts REAL, date TEXT, hanzi TEXT,
    ex_type TEXT, correct INTEGER, ms INTEGER, context TEXT, srs INTEGER DEFAULT 0, grade INTEGER, lang TEXT DEFAULT 'zh');
CREATE TABLE IF NOT EXISTS confusions(lang TEXT NOT NULL DEFAULT 'zh', hanzi TEXT, other TEXT, n INTEGER, PRIMARY KEY(lang, hanzi, other));
CREATE TABLE IF NOT EXISTS days(lang TEXT NOT NULL DEFAULT 'zh', date TEXT, state TEXT, completed INTEGER DEFAULT 0,
    completed_at REAL, skipped INTEGER DEFAULT 0, PRIMARY KEY(lang, date));
CREATE TABLE IF NOT EXISTS xp_log(id INTEGER PRIMARY KEY, ts REAL, date TEXT, amount INTEGER, reason TEXT, lang TEXT DEFAULT 'zh');
CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, ts REAL, date TEXT, kind TEXT, value TEXT, lang TEXT DEFAULT 'zh');
CREATE TABLE IF NOT EXISTS achievements(key TEXT PRIMARY KEY, ts REAL);
CREATE INDEX IF NOT EXISTS idx_reviews_date ON reviews(lang, date);
CREATE INDEX IF NOT EXISTS idx_events_kind ON events(kind);
"""


def _migrate(c):
    """One-time upgrade of a single-course (Chinese only) database. Backs the file up first."""
    tables = {r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if "cards" not in tables:
        return
    cols = {r[1] for r in c.execute("PRAGMA table_info(cards)")}
    if "lang" in cols:
        return
    bak = DB_PATH + ".pre-spanish.bak"
    if not os.path.exists(bak):
        dst = sqlite3.connect(bak)
        c.backup(dst)
        dst.close()
    c.execute("BEGIN")
    try:
        for t, keep in (("cards", "hanzi,status,introduced,stability,difficulty,due,last_review,reps,lapses,correct,wrong,leech"),
                        ("confusions", "hanzi,other,n"), ("days", "date,state,completed,completed_at,skipped")):
            c.execute("ALTER TABLE %s RENAME TO %s_v1" % (t, t))
        for stmt in SCHEMA.split(";"):
            if stmt.strip() and ("cards(" in stmt or "confusions(" in stmt or "days(" in stmt):
                c.execute(stmt)
        c.execute("INSERT INTO cards(lang,hanzi,status,introduced,stability,difficulty,due,last_review,reps,lapses,correct,wrong,leech) "
                  "SELECT 'zh',hanzi,status,introduced,stability,difficulty,due,last_review,reps,lapses,correct,wrong,leech FROM cards_v1")
        c.execute("INSERT INTO confusions(lang,hanzi,other,n) SELECT 'zh',hanzi,other,n FROM confusions_v1")
        c.execute("INSERT INTO days(lang,date,state,completed,completed_at,skipped) SELECT 'zh',date,state,completed,completed_at,skipped FROM days_v1")
        for t in ("reviews", "xp_log", "events"):
            if "lang" not in {r[1] for r in c.execute("PRAGMA table_info(%s)" % t)}:
                c.execute("ALTER TABLE %s ADD COLUMN lang TEXT DEFAULT 'zh'" % t)
        for t in ("cards_v1", "confusions_v1", "days_v1"):
            c.execute("DROP TABLE " + t)
        c.execute("DROP INDEX IF EXISTS idx_reviews_date")
        c.execute("COMMIT")
    except Exception:
        c.execute("ROLLBACK")
        raise


def conn():
    global _conn
    if _conn is None:
        c = sqlite3.connect(DB_PATH, check_same_thread=False, isolation_level=None)
        c.row_factory = sqlite3.Row
        c.execute("PRAGMA journal_mode=WAL")
        c.execute("PRAGMA synchronous=NORMAL")
        _migrate(c)
        c.executescript(SCHEMA)
        _conn = c
    return _conn


def q(sql, args=()):
    with _lock:
        return conn().execute(sql, args).fetchall()


def q1(sql, args=()):
    r = q(sql, args)
    return r[0] if r else None


def today():
    if _fake_date:
        return _fake_date
    return (dt.datetime.now() - dt.timedelta(hours=4)).date().isoformat()  # day rolls over at 04:00


def set_fake_date(d):
    global _fake_date
    _fake_date = d


def add_days(date, n):
    return (dt.date.fromisoformat(date) + dt.timedelta(days=n)).isoformat()


def days_between(a, b):
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


# ------------------------------------------------------------------ settings
def raw_settings():
    s = dict(DEFAULTS)
    for r in q("SELECT key, value FROM settings"):
        try:
            s[r["key"]] = json.loads(r["value"])
        except Exception:
            pass
    return s


def get_settings():
    """Settings as seen by the current course: 'voice' / 'focus_category' resolve to that course's value."""
    s = raw_settings()
    if cur_lang() != "zh":
        for k in PER_LANG:
            s[k] = s.get(k + "_" + cur_lang(), DEFAULTS.get(k + "_" + cur_lang()))
    return s


def set_settings(d):
    with _lock:
        for k, v in d.items():
            if k in PER_LANG and cur_lang() != "zh":
                k = k + "_" + cur_lang()
            if k in DEFAULTS:
                conn().execute("INSERT OR REPLACE INTO settings VALUES(?,?)", (k, json.dumps(v)))
    return get_settings()


# ------------------------------------------------------------------ xp / events
def add_xp(amount, reason):
    if amount:
        q("INSERT INTO xp_log(ts,date,amount,reason,lang) VALUES(?,?,?,?,?)", (time.time(), today(), int(amount), reason, cur_lang()))


def total_xp():
    return q1("SELECT COALESCE(SUM(amount),0) s FROM xp_log")["s"]


def level_for(xp):
    lvl = int((math.sqrt(1 + 8 * xp / 100.0) - 1) / 2) + 1
    floor = 100 * (lvl - 1) * lvl // 2
    ceil = 100 * lvl * (lvl + 1) // 2
    return {"level": lvl, "floor": floor, "next": ceil, "xp": xp}


def add_event(kind, value=""):
    q("INSERT INTO events(ts,date,kind,value,lang) VALUES(?,?,?,?,?)", (time.time(), today(), kind, str(value), cur_lang()))


def count_events(kind, since=None, lang=None):
    sql, args = "SELECT COUNT(*) c FROM events WHERE kind=?", [kind]
    if since:
        sql += " AND date>=?"; args.append(since)
    if lang:
        sql += " AND lang=?"; args.append(lang)
    return q1(sql, args)["c"]


# ------------------------------------------------------------------ cards
def card_rows(lang=None):
    return {r["hanzi"]: dict(r) for r in q("SELECT * FROM cards WHERE lang=?", (lang or cur_lang(),))}


def status_of(c):
    if c["stability"] and c["stability"] >= 21:
        return "mastered"
    if c["reps"] >= 2:
        return "review"
    return "learning"


def introduce(hanzi, known=False):
    t, L = today(), cur_lang()
    if q1("SELECT 1 FROM cards WHERE lang=? AND hanzi=?", (L, hanzi)):
        return
    if known:
        q("INSERT INTO cards(lang,hanzi,status,introduced,stability,difficulty,due,last_review,reps) VALUES(?,?,?,?,?,?,?,?,?)",
          (L, hanzi, "review", t, 12.0, 4.0, add_days(t, 12), t, 2))
    else:
        q("INSERT INTO cards(lang,hanzi,status,introduced,due) VALUES(?,?,?,?,?)", (L, hanzi, "learning", t, add_days(t, 1)))


def record_answer(hanzi, correct, ex_type="", ms=0, chosen=None, context="practice"):
    """Log an answer; update SRS if the card is due. Returns info for the UI."""
    t, L = today(), cur_lang()
    out = {"xp": 0, "srs": False}
    c = q1("SELECT * FROM cards WHERE lang=? AND hanzi=?", (L, hanzi))
    did_srs, grade = 0, None
    if c:
        c = dict(c)
        if c["due"] <= t and c["last_review"] != t and context != "game":
            elapsed = days_between(c["last_review"] or c["introduced"], t)
            if correct:
                grade = 4 if (ms and ms < 3500 and c["reps"] >= 3 and c["lapses"] == 0) else (2 if ms and ms > 15000 else 3)
            else:
                grade = 1
            s, d, ivl = srs.schedule(c["stability"], c["difficulty"], elapsed, grade)
            c.update(stability=s, difficulty=d, due=add_days(t, ivl), last_review=t,
                     reps=c["reps"] + 1, lapses=c["lapses"] + (0 if correct else 1))
            did_srs = 1
            out.update(srs=True, interval=ivl)
        elif not correct and context != "game" and c["due"] > add_days(t, 1):
            c["due"] = add_days(t, 1)                     # struggled outside schedule: bring it back tomorrow
            if c["stability"]:
                c["stability"] = max(0.5, c["stability"] * 0.6)
        c["correct"] += 1 if correct else 0
        c["wrong"] += 0 if correct else 1
        tot = c["correct"] + c["wrong"]
        c["leech"] = 1 if (c["lapses"] >= 3 or (c["wrong"] >= 5 and c["correct"] / max(1, tot) < 0.6)) else 0
        c["status"] = status_of(c)
        q("UPDATE cards SET status=?,stability=?,difficulty=?,due=?,last_review=?,reps=?,lapses=?,correct=?,wrong=?,leech=? WHERE lang=? AND hanzi=?",
          (c["status"], c["stability"], c["difficulty"], c["due"], c["last_review"], c["reps"], c["lapses"],
           c["correct"], c["wrong"], c["leech"], L, hanzi))
        out["wrong_total"] = c["wrong"]
    q("INSERT INTO reviews(ts,date,hanzi,ex_type,correct,ms,context,srs,grade,lang) VALUES(?,?,?,?,?,?,?,?,?,?)",
      (time.time(), t, hanzi, ex_type, 1 if correct else 0, int(ms or 0), context, did_srs, grade, L))
    if not correct and chosen and chosen != hanzi:
        q("INSERT INTO confusions VALUES(?,?,?,1) ON CONFLICT(lang,hanzi,other) DO UPDATE SET n=n+1", (L, hanzi, chosen))
    if correct:
        out["xp"] = 5 if context in ("daily", "review") else 3
        add_xp(out["xp"], "answer")
    elif context == "daily":
        st = day_state()
        if hanzi not in st["mistakes"]:
            st["mistakes"].append(hanzi)
            save_day(st)
    return out


# ------------------------------------------------------------------ daily session
FLAGS = ["review", "discovery", "recognition", "pronunciation", "application", "exam", "mistakes"]


def pick_new_words(n, exclude=()):
    have = set(card_rows()) | set(exclude)
    focus = get_settings()["focus_category"]
    pool = [w for w in words() if w["hanzi"] not in have]
    if focus:
        pool.sort(key=lambda w: (w["category"] != focus, w["order"]))
    return [w["hanzi"] for w in pool[:n]]


def due_cards(date, cap):
    rows = q("SELECT * FROM cards WHERE lang=? AND due<=? ORDER BY leech DESC, due ASC, wrong DESC LIMIT ?", (cur_lang(), date, cap))
    by = by_term()
    return [r["hanzi"] for r in rows if r["hanzi"] in by]


def day_state(create=True):
    t, L = today(), cur_lang()
    r = q1("SELECT * FROM days WHERE lang=? AND date=?", (L, t))
    if r:
        st = json.loads(r["state"])
        st["completed"] = bool(r["completed"])
        st["skipped"] = bool(r["skipped"])
        return st
    if not create:
        return None
    s = get_settings()
    review = due_cards(t, s["review_cap"])
    new = pick_new_words(s["new_per_day"])
    st = {"date": t, "new": new, "review": review, "flags": {f: False for f in FLAGS},
          "mistakes": [], "exam_attempts": 0, "exam_best": 0, "listening": 0, "started": time.time(),
          "pauses": 0, "leave_attempts": 0}
    if not review:
        st["flags"]["review"] = True
    if not new:                                   # curriculum exhausted: review-only day
        for f in ("discovery", "recognition", "pronunciation", "application", "exam"):
            st["flags"][f] = True
    q("INSERT OR IGNORE INTO days(lang,date,state) VALUES(?,?,?)", (L, t, json.dumps(st)))
    st["completed"] = False
    st["skipped"] = False
    return st


def save_day(st):
    st = dict(st)
    completed = st.pop("completed", False)
    st.pop("skipped", None)
    q("UPDATE days SET state=? WHERE lang=? AND date=?", (json.dumps(st), cur_lang(), st["date"]))
    return completed


def current_stage(st):
    for f in FLAGS:
        if not st["flags"][f]:
            return f
    return "done"


def complete_stage(stage, data):
    """Called by the UI when a stage's exercises are finished. Enforces order and rules."""
    st = day_state()
    data = data or {}
    res = {"ok": True}
    if st["completed"]:
        return {"ok": True, "day": public_day(st)}
    if stage != current_stage(st):
        return {"ok": False, "error": "Stage out of order", "day": public_day(st)}
    s = get_settings()
    if stage == "discovery":
        for h in st["new"]:
            introduce(h)
    elif stage == "recognition":
        st["listening"] = int(data.get("listening", 0))
        if st["listening"] < len(st["new"]):
            return {"ok": False, "error": "Listening exercises incomplete", "day": public_day(st)}
    elif stage == "exam":
        score = int(data.get("score", 0))
        st["exam_attempts"] += 1
        st["exam_best"] = max(st["exam_best"], score)
        by = by_term()
        for h in data.get("wrong", []):
            if h in by and h not in st["mistakes"]:
                st["mistakes"].append(h)
        if score < s["pass_score"]:
            save_day(st)
            return {"ok": True, "passed": False, "score": score, "day": public_day(st)}
        res["passed"] = True
        res["score"] = score
        if score == 100 and st["exam_attempts"] == 1:
            add_event("perfect_exam")
    st["flags"][stage] = True
    add_xp(20, "stage:" + stage)
    if stage == "exam" and not st["mistakes"]:
        st["flags"]["mistakes"] = True
    save_day(st)
    if current_stage(st) == "done":
        q("UPDATE days SET completed=1, completed_at=? WHERE lang=? AND date=?", (time.time(), cur_lang(), st["date"]))
        add_xp(100, "day_complete")
        add_event("day_complete", dt.datetime.now().hour)
        st["completed"] = True
        res["day_complete"] = True
    res["day"] = public_day(st)
    res["unlocked"] = check_achievements()
    return res


def replace_known(hanzi):
    """Learner proved they already know a new word: schedule it far out and swap in another."""
    st = day_state()
    if hanzi not in st["new"] or st["flags"]["discovery"]:
        return {"ok": False}
    introduce(hanzi, known=True)
    repl = pick_new_words(1, exclude=st["new"])
    i = st["new"].index(hanzi)
    if repl:
        st["new"][i] = repl[0]
    else:
        st["new"].pop(i)
    save_day(st)
    add_xp(10, "known")
    return {"ok": True, "day": public_day(st), "replacement": repl[0] if repl else None}


def required_langs():
    s = raw_settings()
    return [l for l in LANGS if s.get("required_" + l, True)]


# ------------------------------------------------------------------ access password (distributed copies only)
# A copy built with tools\build_portable.py --password carries app\license.json (a salted PBKDF2 hash, never the
# password). Such a copy asks for the password 60 days after installation and again every 60 days after each unlock.
LICENSE_FILE = os.environ.get("LIN_LICENSE_FILE") or os.path.join(ROOT, "app", "license.json")
_fails = {"n": 0, "until": 0.0}


def _license():
    try:
        with open(LICENSE_FILE, encoding="utf-8") as f:
            lic = json.load(f)
        return lic if lic.get("hash") and lic.get("salt") else None
    except Exception:
        return None


def license_state():
    lic = _license()
    if not lic:
        return {"enabled": False, "locked": False}
    s, t = raw_settings(), today()
    since, seen = s.get("license_since"), s.get("license_seen")
    if not since:                                   # first run of this copy = the installation date
        since = t
        set_settings({"license_since": t})
    tampered = bool(seen and t < add_days(seen, -2))  # the clock was moved back to dodge the renewal
    if not seen or t > seen:
        set_settings({"license_seen": t})
    period = int(lic.get("period_days", 60))
    left = period - days_between(since, t)
    return {"enabled": True, "locked": tampered or left <= 0, "days_left": max(0, left), "period": period,
            "tampered": tampered, "renew_on": add_days(since, period)}


def license_unlock(password):
    lic = _license()
    if not lic:
        return {"ok": True}
    now = time.time()
    if now < _fails["until"]:
        return {"ok": False, "error": "wait", "wait": int(_fails["until"] - now) + 1}
    h = hashlib.pbkdf2_hmac("sha256", (password or "").encode("utf-8"), bytes.fromhex(lic["salt"]), int(lic["iterations"])).hex()
    if hmac.compare_digest(h, lic["hash"]):
        _fails["n"] = 0
        set_settings({"license_since": today(), "license_seen": today()})
        add_event("license_unlock", today())
        return dict(license_state(), ok=True)
    _fails["n"] += 1
    if _fails["n"] >= 5:
        _fails.update(n=0, until=now + 30)
        return {"ok": False, "error": "wait", "wait": 30}
    return {"ok": False, "error": "wrong", "tries_left": 5 - _fails["n"]}


def course_status(lang):
    with using(lang):
        st = day_state()
        return {"lang": lang, "completed": st["completed"], "skipped": st["skipped"], "stage": current_stage(st),
                "required": lang in required_langs(), "new": len(st["new"]), "streak": streak()[0]}


def lock_needed():
    """Commitment Mode holds the screen while any required course is neither completed nor skipped today."""
    s = raw_settings()
    if not (s["onboarded"] and s["commitment"]) or license_state()["locked"]:
        return False
    return any(not (c["completed"] or c["skipped"]) for c in (course_status(l) for l in required_langs()))


def courses_summary():
    return [dict(course_status(l), **LANG_INFO[l]) for l in LANGS]


def emergency_exit(reason=""):
    """Skip every unfinished required course for today (that is what unlocks the computer)."""
    for l in required_langs():
        with using(l):
            st = day_state()
            if not st["completed"]:
                q("UPDATE days SET skipped=1 WHERE lang=? AND date=?", (l, st["date"]))
                add_event("emergency_exit", reason)
    return {"ok": True}


def public_day(st):
    d = dict(st)
    d["stage"] = current_stage(st)
    r = q1("SELECT completed, skipped FROM days WHERE lang=? AND date=?", (cur_lang(), st["date"]))
    d["completed"] = bool(r["completed"]) if r else False
    d["skipped"] = bool(r["skipped"]) if r else False
    d["pass_score"] = get_settings()["pass_score"]
    return d


# ------------------------------------------------------------------ stats
def streak(lang=None):
    done = {r["date"] for r in q("SELECT date FROM days WHERE completed=1 AND lang=?", (lang or cur_lang(),))}
    t = today()
    d = t if t in done else add_days(t, -1)
    n = 0
    while d in done:
        n += 1
        d = add_days(d, -1)
    best, run, prev = 0, 0, None
    for x in sorted(done):
        run = run + 1 if prev and days_between(prev, x) == 1 else 1
        best = max(best, run)
        prev = x
    return n, best


def week_start(date=None):
    d = dt.date.fromisoformat(date or today())
    return (d - dt.timedelta(days=d.weekday())).isoformat()


WEEKLY = [
    ("xp", "Earn 500 XP this week", 500),
    ("reviews", "Answer 120 questions this week", 120),
    ("days", "Complete 5 daily sessions this week", 5),
    ("games", "Win 5 mini-games this week", 5),
    ("speak", "Record 20 pronunciation attempts this week", 20),
]


def weekly_challenge():
    """Shared across courses: every course you study counts."""
    ws = week_start()
    idx = dt.date.fromisoformat(ws).isocalendar()[1] % len(WEEKLY)
    kind, title, goal = WEEKLY[idx]
    if kind == "xp":
        p = q1("SELECT COALESCE(SUM(amount),0) s FROM xp_log WHERE date>=? AND reason!='weekly'", (ws,))["s"]
    elif kind == "reviews":
        p = q1("SELECT COUNT(*) c FROM reviews WHERE date>=?", (ws,))["c"]
    elif kind == "days":
        p = q1("SELECT COUNT(*) c FROM days WHERE completed=1 AND date>=?", (ws,))["c"]
    elif kind == "games":
        p = count_events("game_win", ws)
    else:
        p = count_events("speak", ws)
    key = "weekly-" + ws
    claimed = bool(q1("SELECT 1 FROM achievements WHERE key=?", (key,)))
    if p >= goal and not claimed:
        q("INSERT OR IGNORE INTO achievements VALUES(?,?)", (key, time.time()))
        add_xp(150, "weekly")
        add_event("weekly_done", ws)
        claimed = True
    return {"title": title, "goal": goal, "progress": min(p, goal), "done": claimed, "reward": 150}


ACHIEVEMENTS = [
    ("first_day", "第一天", "First Step", "Complete your first daily session", "🌱", lambda s: s["days_done"] >= 1),
    ("streak3", "三天", "Warming Up", "3-day streak in a course", "🔥", lambda s: s["best_streak"] >= 3),
    ("streak7", "一周", "Seven-Day Streak", "7 days in a row in a course", "🏮", lambda s: s["best_streak"] >= 7),
    ("streak30", "一个月", "Iron Discipline", "30 days in a row in a course", "🐉", lambda s: s["best_streak"] >= 30),
    ("words10", "十个词", "First Ten", "Learn 10 words", "🥉", lambda s: s["words"] >= 10),
    ("words50", "五十", "Fifty Words", "Learn 50 words", "🥈", lambda s: s["words"] >= 50),
    ("words100", "一百", "First 100 Words", "Learn 100 words", "🥇", lambda s: s["words"] >= 100),
    ("words200", "两百", "Two Hundred", "Learn 200 words", "🏆", lambda s: s["words"] >= 200),
    ("master10", "掌握", "Solid Ground", "Master 10 words (3+ week memory)", "🧱", lambda s: s["mastered"] >= 10),
    ("tamer5", "驯服", "Nemesis Tamer", "Master 5 words you used to forget", "🦁", lambda s: s["tamed"] >= 5),
    ("tamer50", "克星", "Difficult-Word Master", "Master 50 difficult words", "👑", lambda s: s["tamed"] >= 50),
    ("perfect_exam", "满分", "Flawless", "100% on a final exam at the first attempt", "💯", lambda s: s["ev"]("perfect_exam") >= 1),
    ("conv1", "对话", "First Conversation", "Finish a conversation with a teacher", "💬", lambda s: s["ev"]("conversation") >= 1),
    ("listen100", "顺风耳", "Golden Ears", "100% in a listening challenge", "👂", lambda s: s["ev"]("listening_perfect") >= 1),
    ("speaker10", "开口", "Finding Your Voice", "10 well-pronounced recordings", "🎙️", lambda s: s["ev"]("speak_good") >= 10),
    ("writer20", "书法", "Calligrapher", "Write 20 Chinese characters from memory", "🖌️", lambda s: s["ev"]("char_written") >= 20),
    ("games10", "玩家", "Player", "Win 10 mini-games", "🎮", lambda s: s["ev"]("game_win") >= 10),
    ("boss", "打败老板", "Boss Slayer", "Defeat a boss-level exam", "⚔️", lambda s: s["ev"]("boss_win") >= 1),
    ("grammar6", "语法", "Grammarian", "Complete 6 grammar lessons", "📐", lambda s: s["ev_distinct"]("grammar_done") >= 6),
    ("reviews500", "五百", "Five Hundred Answers", "Answer 500 questions", "📚", lambda s: s["answers"] >= 500),
    ("xp1000", "一千", "Four Digits", "Earn 1,000 XP", "⭐", lambda s: s["xp"] >= 1000),
    ("xp5000", "五千", "Scholar", "Earn 5,000 XP", "🌟", lambda s: s["xp"] >= 5000),
    ("early", "早起", "Early Bird", "Finish a daily session before 9 a.m.", "🌅", lambda s: s["early"]),
    ("weekly", "挑战", "Challenger", "Complete a weekly challenge", "🎯", lambda s: s["ev"]("weekly_done") >= 1),
    ("es_first", "¡Olé!", "Into the Arena", "Complete your first Spanish lesson", "🌹", lambda s: s["es_days"] >= 1),
    ("bilingual", "双语", "Bilingual Day", "Complete Chinese and Spanish on the same day", "🌍", lambda s: s["both_days"] >= 1),
    ("conj100", "¡Torero!", "Verb Matador", "100 correct conjugations", "🗡️", lambda s: s["ev"]("conj_ok") >= 100),
]


def _snapshot():
    allcards = [dict(r) for r in q("SELECT * FROM cards")]
    best = max(streak(l)[1] for l in LANGS)
    hours = [int(r["value"]) for r in q("SELECT value FROM events WHERE kind='day_complete'") if str(r["value"]).isdigit()]
    done = q("SELECT lang, date FROM days WHERE completed=1")
    per_date = {}
    for r in done:
        per_date.setdefault(r["date"], set()).add(r["lang"])
    return {
        "days_done": len(done), "best_streak": best, "words": len(allcards),
        "mastered": sum(1 for c in allcards if c["stability"] and c["stability"] >= 21),
        "tamed": sum(1 for c in allcards if c["lapses"] >= 2 and c["stability"] and c["stability"] >= 10),
        "answers": q1("SELECT COUNT(*) c FROM reviews")["c"], "xp": total_xp(),
        "early": any(4 <= h < 9 for h in hours),
        "es_days": sum(1 for r in done if r["lang"] == "es"),
        "both_days": sum(1 for v in per_date.values() if set(LANGS) <= v),
        "ev": count_events,
        "ev_distinct": lambda k: q1("SELECT COUNT(DISTINCT lang || value) c FROM events WHERE kind=?", (k,))["c"],
    }


def check_achievements():
    s = _snapshot()
    have = {r["key"] for r in q("SELECT key FROM achievements")}
    new = []
    for key, zh, title, desc, emoji, cond in ACHIEVEMENTS:
        if key not in have:
            try:
                ok = cond(s)
            except Exception:
                ok = False
            if ok:
                q("INSERT OR IGNORE INTO achievements VALUES(?,?)", (key, time.time()))
                add_xp(50, "achievement")
                new.append({"key": key, "zh": zh, "title": title, "desc": desc, "emoji": emoji})
    return new


def stats():
    t, L = today(), cur_lang()
    cards = card_rows()
    cur, best = streak()
    xp = total_xp()
    since30 = add_days(t, -30)
    r = q1("SELECT COALESCE(SUM(correct),0) c, COUNT(*) n FROM reviews WHERE lang=? AND srs=1 AND date>=?", (L, since30))
    retention = round(100 * r["c"] / r["n"]) if r["n"] else None
    upcoming = []
    for i in range(7):
        d = add_days(t, i)
        if i == 0:
            n = sum(1 for c in cards.values() if c["due"] <= d and c["last_review"] != t)
        else:
            n = sum(1 for c in cards.values() if c["due"] == d)
        upcoming.append({"date": d, "n": n})
    week = []
    for i in range(6, -1, -1):
        d = add_days(t, -i)
        x = q1("SELECT COALESCE(SUM(amount),0) s FROM xp_log WHERE date=? AND lang=?", (d, L))["s"]
        a = q1("SELECT COUNT(*) n, COALESCE(SUM(correct),0) c FROM reviews WHERE date=? AND lang=?", (d, L))
        dr = q1("SELECT completed, skipped FROM days WHERE date=? AND lang=?", (d, L))
        week.append({"date": d, "xp": x, "answers": a["n"], "correct": a["c"],
                     "completed": bool(dr and dr["completed"]), "skipped": bool(dr and dr["skipped"])})
    hsk = {}
    for w in words():
        h = hsk.setdefault(w["hsk"], {"total": 0, "learned": 0})
        h["total"] += 1
        h["learned"] += 1 if w["hanzi"] in cards else 0
    level = 1
    for lv in sorted(hsk):
        level = lv
        if hsk[lv]["learned"] < 0.8 * hsk[lv]["total"]:
            break
    skills = {}
    for r in q("SELECT ex_type, COUNT(*) n, SUM(correct) c FROM reviews WHERE lang=? AND date>=? GROUP BY ex_type", (L, since30)):
        skills[r["ex_type"] or "other"] = {"n": r["n"], "c": r["c"] or 0}
    conf = [dict(r) for r in q("SELECT hanzi, other, n FROM confusions WHERE lang=? AND n>=1 ORDER BY n DESC LIMIT 60", (L,))]
    have = {r["key"]: r["ts"] for r in q("SELECT key, ts FROM achievements")}
    ach = [{"key": k, "zh": zh, "title": ti, "desc": de, "emoji": em, "unlocked": k in have, "ts": have.get(k)}
           for k, zh, ti, de, em, _ in ACHIEVEMENTS]
    best_day = q1("SELECT date, SUM(amount) s FROM xp_log GROUP BY date ORDER BY s DESC LIMIT 1")
    return {
        "lang": L, "today": t, "xp": xp, "level": level_for(xp), "streak": cur, "best_streak": best,
        "words": len(cards), "total_words": len(words()),
        "mastered": sum(1 for c in cards.values() if c["stability"] and c["stability"] >= 21),
        "learning": sum(1 for c in cards.values() if c["status"] == "learning"),
        "leeches": [h for h, c in cards.items() if c["leech"]],
        "retention": retention, "upcoming": upcoming, "week": week, "hsk": hsk, "hsk_level": level,
        "skills": skills, "confusions": conf, "achievements": ach, "weekly": weekly_challenge(),
        "records": {"best_streak": best, "best_day_xp": best_day["s"] if best_day else 0,
                    "best_day": best_day["date"] if best_day else None,
                    "answers": q1("SELECT COUNT(*) c FROM reviews WHERE lang=?", (L,))["c"],
                    "days_done": q1("SELECT COUNT(*) c FROM days WHERE completed=1 AND lang=?", (L,))["c"],
                    "speak_good": count_events("speak_good", lang=L), "games_won": count_events("game_win", lang=L),
                    "chars_written": count_events("char_written"), "conj_ok": count_events("conj_ok"),
                    "conversations": count_events("conversation", lang=L)},
        "grammar_done": [r["value"] for r in q("SELECT DISTINCT value FROM events WHERE kind='grammar_done' AND lang=?", (L,))],
        "yesterday_missed": bool(len(cards) and not q1("SELECT 1 FROM days WHERE lang=? AND date=? AND completed=1", (L, add_days(t, -1)))
                                 and q1("SELECT 1 FROM days WHERE lang=? AND completed=1", (L,))),
        "courses": courses_summary(), "lock_needed": lock_needed(),
    }


def course_content():
    """Everything the UI needs for the current course besides progress."""
    L, c = cur_lang(), course()
    ex = c["extra"]
    if L == "zh":
        pron = {"tone_sets": ex.TONE_SETS, "tone_pairs": ex.TONE_PAIRS, "initials": ex.INITIALS, "finals": ex.FINALS, "tricky": ex.TRICKY}
        studio = {"radicals": ex.RADICALS}
    else:
        pron = {"sounds": ex.SOUNDS, "stress_sets": ex.STRESS_SETS, "pairs": ex.PAIRS}
        studio = {"verbs": ex.VERBS, "persons": ex.PERSONS, "persons_en": ex.PERSONS_EN}
    return {
        "lang": L, "lang_info": LANG_INFO[L],
        "categories": {k: {"title": v[0], "emoji": v[1]} for k, v in c["categories"].items()},
        "phrases": {k: {"title": v[0], "emoji": v[1], "items": [dict(zip(("seg", "pinyin", "english", "note"), p)) for p in v[2]]}
                    for k, v in ex.PHRASES.items()},
        "grammar": ex.GRAMMAR, "scenarios": ex.SCENARIOS, "listening": ex.LISTENING,
        "pron": pron, "radicals": studio.get("radicals", []), "studio": studio, "teacher": ex.TEACHER,
    }


def bootstrap():
    cards = card_rows()
    ws = []
    for w in words():
        x = dict(w)
        x["card"] = cards.get(w["hanzi"])
        ws.append(x)
    out = course_content()
    out.update(words=ws, settings=get_settings(), day=public_day(day_state()), stats=stats())
    return out
