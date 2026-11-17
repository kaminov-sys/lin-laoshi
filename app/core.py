# -*- coding: utf-8 -*-
"""Database, daily-session logic, spaced repetition bookkeeping and gamification."""
import datetime as dt
import json
import math
import os
import sqlite3
import threading
import time

import srs
from content import words as words_mod
from content import extra

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.environ.get("LIN_DATA_DIR") or os.path.join(ROOT, "data")
os.makedirs(DATA, exist_ok=True)
DB_PATH = os.environ.get("LIN_DB_PATH") or os.path.join(DATA, "lin.db")

WORDS = words_mod.load_words()
BY_HANZI = {w["hanzi"]: w for w in WORDS}

DEFAULTS = {
    "name": "", "voice": "zh-CN-XiaoxiaoNeural", "commitment": True, "daily_time": "19:00",
    "reminder": False, "startup": False, "pass_score": 80, "new_per_day": 4, "sfx": True,
    "onboarded": False, "focus_category": "", "block_sites": False, "ollama_model": "qwen2.5:3b",
    "speak_banter": True, "max_lock_minutes": 120, "review_cap": 24,
    "blocked_sites": "youtube.com, facebook.com, instagram.com, tiktok.com, x.com, twitter.com, reddit.com, netflix.com",
}

_lock = threading.RLock()
_conn = None
_fake_date = os.environ.get("LIN_FAKE_DATE")  # testing only


def conn():
    global _conn
    if _conn is None:
        _conn = sqlite3.connect(DB_PATH, check_same_thread=False, isolation_level=None)
        _conn.row_factory = sqlite3.Row
        _conn.execute("PRAGMA journal_mode=WAL")
        _conn.execute("PRAGMA synchronous=NORMAL")
        _conn.executescript("""
        CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT);
        CREATE TABLE IF NOT EXISTS cards(
            hanzi TEXT PRIMARY KEY, status TEXT, introduced TEXT, stability REAL, difficulty REAL,
            due TEXT, last_review TEXT, reps INTEGER DEFAULT 0, lapses INTEGER DEFAULT 0,
            correct INTEGER DEFAULT 0, wrong INTEGER DEFAULT 0, leech INTEGER DEFAULT 0);
        CREATE TABLE IF NOT EXISTS reviews(id INTEGER PRIMARY KEY, ts REAL, date TEXT, hanzi TEXT,
            ex_type TEXT, correct INTEGER, ms INTEGER, context TEXT, srs INTEGER DEFAULT 0, grade INTEGER);
        CREATE TABLE IF NOT EXISTS confusions(hanzi TEXT, other TEXT, n INTEGER, PRIMARY KEY(hanzi, other));
        CREATE TABLE IF NOT EXISTS days(date TEXT PRIMARY KEY, state TEXT, completed INTEGER DEFAULT 0,
            completed_at REAL, skipped INTEGER DEFAULT 0);
        CREATE TABLE IF NOT EXISTS xp_log(id INTEGER PRIMARY KEY, ts REAL, date TEXT, amount INTEGER, reason TEXT);
        CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, ts REAL, date TEXT, kind TEXT, value TEXT);
        CREATE TABLE IF NOT EXISTS achievements(key TEXT PRIMARY KEY, ts REAL);
        CREATE INDEX IF NOT EXISTS idx_reviews_date ON reviews(date);
        CREATE INDEX IF NOT EXISTS idx_events_kind ON events(kind);
        """)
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
def get_settings():
    s = dict(DEFAULTS)
    for r in q("SELECT key, value FROM settings"):
        try:
            s[r["key"]] = json.loads(r["value"])
        except Exception:
            pass
    return s


def set_settings(d):
    with _lock:
        for k, v in d.items():
            if k in DEFAULTS:
                conn().execute("INSERT OR REPLACE INTO settings VALUES(?,?)", (k, json.dumps(v)))
    return get_settings()


# ------------------------------------------------------------------ xp / events
def add_xp(amount, reason):
    if amount:
        q("INSERT INTO xp_log(ts,date,amount,reason) VALUES(?,?,?,?)", (time.time(), today(), int(amount), reason))


def total_xp():
    return q1("SELECT COALESCE(SUM(amount),0) s FROM xp_log")["s"]


def level_for(xp):
    lvl = int((math.sqrt(1 + 8 * xp / 100.0) - 1) / 2) + 1
    floor = 100 * (lvl - 1) * lvl // 2
    ceil = 100 * lvl * (lvl + 1) // 2
    return {"level": lvl, "floor": floor, "next": ceil, "xp": xp}


def add_event(kind, value=""):
    q("INSERT INTO events(ts,date,kind,value) VALUES(?,?,?,?)", (time.time(), today(), kind, str(value)))


def count_events(kind, since=None):
    if since:
        return q1("SELECT COUNT(*) c FROM events WHERE kind=? AND date>=?", (kind, since))["c"]
    return q1("SELECT COUNT(*) c FROM events WHERE kind=?", (kind,))["c"]


# ------------------------------------------------------------------ cards
def card_rows():
    return {r["hanzi"]: dict(r) for r in q("SELECT * FROM cards")}


def status_of(c):
    if c["stability"] and c["stability"] >= 21:
        return "mastered"
    if c["reps"] >= 2:
        return "review"
    return "learning"


def introduce(hanzi, known=False):
    t = today()
    if q1("SELECT 1 FROM cards WHERE hanzi=?", (hanzi,)):
        return
    if known:
        q("INSERT INTO cards(hanzi,status,introduced,stability,difficulty,due,last_review,reps) VALUES(?,?,?,?,?,?,?,?)",
          (hanzi, "review", t, 12.0, 4.0, add_days(t, 12), t, 2))
    else:
        q("INSERT INTO cards(hanzi,status,introduced,due) VALUES(?,?,?,?)", (hanzi, "learning", t, add_days(t, 1)))


def record_answer(hanzi, correct, ex_type="", ms=0, chosen=None, context="practice"):
    """Log an answer; update SRS if the card is due. Returns info for the UI."""
    t = today()
    out = {"xp": 0, "srs": False}
    c = q1("SELECT * FROM cards WHERE hanzi=?", (hanzi,))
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
        q("UPDATE cards SET status=?,stability=?,difficulty=?,due=?,last_review=?,reps=?,lapses=?,correct=?,wrong=?,leech=? WHERE hanzi=?",
          (c["status"], c["stability"], c["difficulty"], c["due"], c["last_review"], c["reps"], c["lapses"],
           c["correct"], c["wrong"], c["leech"], hanzi))
        out["wrong_total"] = c["wrong"]
    q("INSERT INTO reviews(ts,date,hanzi,ex_type,correct,ms,context,srs,grade) VALUES(?,?,?,?,?,?,?,?,?)",
      (time.time(), t, hanzi, ex_type, 1 if correct else 0, int(ms or 0), context, did_srs, grade))
    if not correct and chosen and chosen != hanzi:
        q("INSERT INTO confusions VALUES(?,?,1) ON CONFLICT(hanzi,other) DO UPDATE SET n=n+1", (hanzi, chosen))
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
    pool = [w for w in WORDS if w["hanzi"] not in have]
    if focus:
        pool.sort(key=lambda w: (w["category"] != focus, w["order"]))
    return [w["hanzi"] for w in pool[:n]]


def due_cards(date, cap):
    rows = q("SELECT * FROM cards WHERE due<=? ORDER BY leech DESC, due ASC, wrong DESC LIMIT ?", (date, cap))
    return [r["hanzi"] for r in rows if r["hanzi"] in BY_HANZI]


def day_state(create=True):
    t = today()
    r = q1("SELECT * FROM days WHERE date=?", (t,))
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
    q("INSERT INTO days(date,state) VALUES(?,?)", (t, json.dumps(st)))
    st["completed"] = False
    st["skipped"] = False
    return st


def save_day(st):
    st = dict(st)
    completed = st.pop("completed", False)
    st.pop("skipped", None)
    q("UPDATE days SET state=? WHERE date=?", (json.dumps(st), st["date"]))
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
        for h in data.get("wrong", []):
            if h in BY_HANZI and h not in st["mistakes"]:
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
        q("UPDATE days SET completed=1, completed_at=? WHERE date=?", (time.time(), st["date"]))
        add_xp(100, "day_complete")
        hour = dt.datetime.now().hour
        add_event("day_complete", hour)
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


def emergency_exit(reason=""):
    st = day_state()
    q("UPDATE days SET skipped=1 WHERE date=?", (st["date"],))
    add_event("emergency_exit", reason)
    return {"ok": True}


def public_day(st):
    d = dict(st)
    d["stage"] = current_stage(st)
    r = q1("SELECT completed, skipped FROM days WHERE date=?", (st["date"],))
    d["completed"] = bool(r["completed"]) if r else False
    d["skipped"] = bool(r["skipped"]) if r else False
    d["pass_score"] = get_settings()["pass_score"]
    return d


# ------------------------------------------------------------------ stats
def streak():
    done = {r["date"] for r in q("SELECT date FROM days WHERE completed=1")}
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
    ("streak3", "三天", "Warming Up", "3-day streak", "🔥", lambda s: s["best_streak"] >= 3),
    ("streak7", "一周", "Seven-Day Streak", "7 days in a row", "🏮", lambda s: s["best_streak"] >= 7),
    ("streak30", "一个月", "Iron Discipline", "30 days in a row", "🐉", lambda s: s["best_streak"] >= 30),
    ("words10", "十个词", "First Ten", "Learn 10 words", "🥉", lambda s: s["words"] >= 10),
    ("words50", "五十", "Fifty Words", "Learn 50 words", "🥈", lambda s: s["words"] >= 50),
    ("words100", "一百", "First 100 Words", "Learn 100 words", "🥇", lambda s: s["words"] >= 100),
    ("words200", "两百", "Two Hundred", "Learn 200 words", "🏆", lambda s: s["words"] >= 200),
    ("master10", "掌握", "Solid Ground", "Master 10 words (3+ week memory)", "🧱", lambda s: s["mastered"] >= 10),
    ("tamer5", "驯服", "Nemesis Tamer", "Master 5 words you used to forget", "🦁", lambda s: s["tamed"] >= 5),
    ("tamer50", "克星", "Difficult-Word Master", "Master 50 difficult words", "👑", lambda s: s["tamed"] >= 50),
    ("perfect_exam", "满分", "Flawless", "100% on a final exam at the first attempt", "💯", lambda s: s["ev"]("perfect_exam") >= 1),
    ("conv1", "对话", "First Conversation", "Finish a conversation with Teacher Lin", "💬", lambda s: s["ev"]("conversation") >= 1),
    ("listen100", "顺风耳", "Golden Ears", "100% in a listening challenge", "👂", lambda s: s["ev"]("listening_perfect") >= 1),
    ("speaker10", "开口", "Finding Your Voice", "10 well-pronounced recordings", "🎙️", lambda s: s["ev"]("speak_good") >= 10),
    ("writer20", "书法", "Calligrapher", "Write 20 characters from memory", "🖌️", lambda s: s["ev"]("char_written") >= 20),
    ("games10", "玩家", "Player", "Win 10 mini-games", "🎮", lambda s: s["ev"]("game_win") >= 10),
    ("boss", "打败老板", "Boss Slayer", "Defeat a boss-level exam", "⚔️", lambda s: s["ev"]("boss_win") >= 1),
    ("grammar6", "语法", "Grammarian", "Complete 6 grammar lessons", "📐", lambda s: s["ev_distinct"]("grammar_done") >= 6),
    ("reviews500", "五百", "Five Hundred Answers", "Answer 500 questions", "📚", lambda s: s["answers"] >= 500),
    ("xp1000", "一千", "Four Digits", "Earn 1,000 XP", "⭐", lambda s: s["xp"] >= 1000),
    ("xp5000", "五千", "Scholar", "Earn 5,000 XP", "🌟", lambda s: s["xp"] >= 5000),
    ("early", "早起", "Early Bird", "Finish a daily session before 9 a.m.", "🌅", lambda s: s["early"]),
    ("weekly", "挑战", "Challenger", "Complete a weekly challenge", "🎯", lambda s: s["ev"]("weekly_done") >= 1),
]


def _snapshot():
    cards = card_rows()
    cur, best = streak()
    hours = [int(r["value"]) for r in q("SELECT value FROM events WHERE kind='day_complete'") if str(r["value"]).isdigit()]
    return {
        "days_done": q1("SELECT COUNT(*) c FROM days WHERE completed=1")["c"],
        "streak": cur, "best_streak": best, "words": len(cards),
        "mastered": sum(1 for c in cards.values() if c["stability"] and c["stability"] >= 21),
        "tamed": sum(1 for c in cards.values() if c["lapses"] >= 2 and c["stability"] and c["stability"] >= 10),
        "answers": q1("SELECT COUNT(*) c FROM reviews")["c"], "xp": total_xp(),
        "early": any(4 <= h < 9 for h in hours),
        "ev": count_events,
        "ev_distinct": lambda k: q1("SELECT COUNT(DISTINCT value) c FROM events WHERE kind=?", (k,))["c"],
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
    t = today()
    cards = card_rows()
    cur, best = streak()
    xp = total_xp()
    since30 = add_days(t, -30)
    r = q1("SELECT COALESCE(SUM(correct),0) c, COUNT(*) n FROM reviews WHERE srs=1 AND date>=?", (since30,))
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
        x = q1("SELECT COALESCE(SUM(amount),0) s FROM xp_log WHERE date=?", (d,))["s"]
        a = q1("SELECT COUNT(*) n, COALESCE(SUM(correct),0) c FROM reviews WHERE date=?", (d,))
        dr = q1("SELECT completed, skipped FROM days WHERE date=?", (d,))
        week.append({"date": d, "xp": x, "answers": a["n"], "correct": a["c"],
                     "completed": bool(dr and dr["completed"]), "skipped": bool(dr and dr["skipped"])})
    hsk = {}
    for w in WORDS:
        h = hsk.setdefault(w["hsk"], {"total": 0, "learned": 0})
        h["total"] += 1
        h["learned"] += 1 if w["hanzi"] in cards else 0
    level = 1
    for lv in sorted(hsk):
        level = lv
        if hsk[lv]["learned"] < 0.8 * hsk[lv]["total"]:
            break
    skills = {}
    for r in q("SELECT ex_type, COUNT(*) n, SUM(correct) c FROM reviews WHERE date>=? GROUP BY ex_type", (since30,)):
        skills[r["ex_type"] or "other"] = {"n": r["n"], "c": r["c"] or 0}
    conf = [dict(r) for r in q("SELECT hanzi, other, n FROM confusions WHERE n>=1 ORDER BY n DESC LIMIT 60")]
    have = {r["key"]: r["ts"] for r in q("SELECT key, ts FROM achievements")}
    ach = [{"key": k, "zh": zh, "title": ti, "desc": de, "emoji": em, "unlocked": k in have, "ts": have.get(k)}
           for k, zh, ti, de, em, _ in ACHIEVEMENTS]
    best_day = q1("SELECT date, SUM(amount) s FROM xp_log GROUP BY date ORDER BY s DESC LIMIT 1")
    return {
        "today": t, "xp": xp, "level": level_for(xp), "streak": cur, "best_streak": best,
        "words": len(cards), "total_words": len(WORDS),
        "mastered": sum(1 for c in cards.values() if c["stability"] and c["stability"] >= 21),
        "learning": sum(1 for c in cards.values() if c["status"] == "learning"),
        "leeches": [h for h, c in cards.items() if c["leech"]],
        "retention": retention, "upcoming": upcoming, "week": week, "hsk": hsk, "hsk_level": level,
        "skills": skills, "confusions": conf, "achievements": ach, "weekly": weekly_challenge(),
        "records": {"best_streak": best, "best_day_xp": best_day["s"] if best_day else 0,
                    "best_day": best_day["date"] if best_day else None,
                    "answers": q1("SELECT COUNT(*) c FROM reviews")["c"],
                    "days_done": q1("SELECT COUNT(*) c FROM days WHERE completed=1")["c"],
                    "speak_good": count_events("speak_good"), "games_won": count_events("game_win"),
                    "chars_written": count_events("char_written"), "conversations": count_events("conversation")},
        "grammar_done": [r["value"] for r in q("SELECT DISTINCT value FROM events WHERE kind='grammar_done'")],
        "yesterday_missed": bool(len(cards) and not q1("SELECT 1 FROM days WHERE date=? AND completed=1", (add_days(t, -1),))
                                 and q1("SELECT 1 FROM days WHERE completed=1")),
    }


def bootstrap():
    cards = card_rows()
    ws = []
    for w in WORDS:
        x = dict(w)
        x["card"] = cards.get(w["hanzi"])
        ws.append(x)
    return {
        "words": ws,
        "categories": {k: {"title": v[0], "emoji": v[1]} for k, v in words_mod.CATEGORIES.items()},
        "phrases": {k: {"title": v[0], "emoji": v[1], "items": [dict(zip(("seg", "pinyin", "english", "note"), p)) for p in v[2]]}
                    for k, v in extra.PHRASES.items()},
        "grammar": extra.GRAMMAR, "scenarios": extra.SCENARIOS, "listening": extra.LISTENING,
        "pron": {"tone_sets": extra.TONE_SETS, "tone_pairs": extra.TONE_PAIRS, "initials": extra.INITIALS,
                 "finals": extra.FINALS, "tricky": extra.TRICKY},
        "radicals": extra.RADICALS, "teacher": extra.TEACHER,
        "settings": get_settings(), "day": public_day(day_state()), "stats": stats(),
    }
