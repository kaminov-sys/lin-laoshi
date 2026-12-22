# -*- coding: utf-8 -*-
"""Simulates several days of learning against a throw-away database."""
import os, sys, shutil, tempfile, json
tmp = tempfile.mkdtemp(prefix="lin_test_")
os.environ["LIN_DATA_DIR"] = tmp
os.environ["LIN_FAKE_DATE"] = "2026-01-05"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app"))
import core, srs

fails = []
def check(name, cond, info=""):
    print(("PASS " if cond else "FAIL ") + name, info)
    if not cond: fails.append(name)

def migration_test():
    import sqlite3
    old = os.path.join(tmp, "old.db")
    c = sqlite3.connect(old)
    c.executescript("""
    CREATE TABLE settings(key TEXT PRIMARY KEY, value TEXT);
    CREATE TABLE cards(hanzi TEXT PRIMARY KEY, status TEXT, introduced TEXT, stability REAL, difficulty REAL, due TEXT, last_review TEXT,
        reps INTEGER DEFAULT 0, lapses INTEGER DEFAULT 0, correct INTEGER DEFAULT 0, wrong INTEGER DEFAULT 0, leech INTEGER DEFAULT 0);
    CREATE TABLE reviews(id INTEGER PRIMARY KEY, ts REAL, date TEXT, hanzi TEXT, ex_type TEXT, correct INTEGER, ms INTEGER, context TEXT, srs INTEGER DEFAULT 0, grade INTEGER);
    CREATE TABLE confusions(hanzi TEXT, other TEXT, n INTEGER, PRIMARY KEY(hanzi, other));
    CREATE TABLE days(date TEXT PRIMARY KEY, state TEXT, completed INTEGER DEFAULT 0, completed_at REAL, skipped INTEGER DEFAULT 0);
    CREATE TABLE xp_log(id INTEGER PRIMARY KEY, ts REAL, date TEXT, amount INTEGER, reason TEXT);
    CREATE TABLE events(id INTEGER PRIMARY KEY, ts REAL, date TEXT, kind TEXT, value TEXT);
    CREATE TABLE achievements(key TEXT PRIMARY KEY, ts REAL);
    INSERT INTO cards(hanzi,status,introduced,due,reps,correct) VALUES('你好','review','2026-01-01','2026-01-03',2,5);
    INSERT INTO days VALUES('2026-01-01','{}',1,1.0,0);
    INSERT INTO xp_log(ts,date,amount,reason) VALUES(1,'2026-01-01',300,'x');
    INSERT INTO reviews(ts,date,hanzi,ex_type,correct) VALUES(1,'2026-01-01','你好','mc_meaning',1);
    """)
    c.commit(); c.close()
    keep = core.DB_PATH
    core.DB_PATH = old; core._conn = None
    r = core.q1("SELECT lang, correct FROM cards WHERE hanzi='你好'")
    check("migration keeps cards as Chinese", r and r["lang"] == "zh" and r["correct"] == 5)
    check("migration keeps days / xp / reviews", core.q1("SELECT COUNT(*) c FROM days WHERE lang='zh' AND completed=1")["c"] == 1
          and core.total_xp() == 300 and core.q1("SELECT lang FROM reviews")["lang"] == "zh")
    check("migration made a backup", os.path.exists(old + ".pre-spanish.bak"))
    core._conn.close(); core._conn = None; core.DB_PATH = keep

migration_test()

def run_day(date, wrong=(), exam_scores=(100,)):
    core.set_fake_date(date)
    st = core.public_day(core.day_state())
    new, review = st["new"], st["review"]
    if review:
        for h in review:
            core.record_answer(h, h not in wrong, "mc_meaning", 4000, "我" if h in wrong else None, "review")
        r = core.complete_stage("review", {}); assert r["ok"], r
    r = core.complete_stage("recognition", {"listening": 4})
    check(date + " stage order enforced", r["ok"] is False)
    assert core.complete_stage("discovery", {})["ok"]
    r = core.complete_stage("recognition", {"listening": 2})
    check(date + " listening requirement enforced", r["ok"] is False)
    for h in new:
        core.record_answer(h, h not in wrong, "mc_audio", 3000, new[0] if h in wrong else None, "daily")
    assert core.complete_stage("recognition", {"listening": 4})["ok"]
    assert core.complete_stage("pronunciation", {})["ok"]
    assert core.complete_stage("application", {})["ok"]
    for i, sc in enumerate(exam_scores):
        r = core.complete_stage("exam", {"score": sc, "wrong": [h for h in new if h in wrong] if sc < 100 else []})
        if sc < 80:
            check(date + " exam below pass score rejected", r.get("passed") is False and core.public_day(core.day_state())["stage"] == "exam")
    st = core.public_day(core.day_state())
    if st["mistakes"]:
        check(date + " mistakes stage required", st["stage"] == "mistakes" and not st["completed"], st["mistakes"])
        r = core.complete_stage("mistakes", {})
    st = core.public_day(core.day_state())
    check(date + " day completed", st["completed"] and st["stage"] == "done")
    return new, review

n1, r1 = run_day("2026-01-05")
check("day1 exactly 4 new words", len(n1) == 4, n1)
check("day1 no reviews", r1 == [])
check("day1 words are the first four", n1 == [w["hanzi"] for w in core.words()[:4]])
core.set_fake_date("2026-01-05")
check("same day does not regenerate", core.day_state()["new"] == n1)

n2, r2 = run_day("2026-01-06", wrong={n1[0]}, exam_scores=(50, 100))
check("day2 4 different new words", len(n2) == 4 and not set(n1) & set(n2), n2)
check("day2 reviews yesterday's words", set(r2) == set(n1), r2)
cards = core.card_rows()
check("wrong word comes back tomorrow", cards[n1[0]]["due"] == "2026-01-07", cards[n1[0]]["due"])
check("correct word pushed out by FSRS", cards[n1[1]]["due"] > "2026-01-07", cards[n1[1]]["due"])
check("wrong answer tracked", cards[n1[0]]["wrong"] == 1 and cards[n1[0]]["lapses"] == 1)
check("confusion recorded", any(r["hanzi"] == n1[0] for r in core.q("SELECT * FROM confusions")))

n3, r3 = run_day("2026-01-07")
check("day3 reviews struggled word + yesterday's", n1[0] in r3 and set(n2) <= set(r3), r3)
check("day3 does not review words not due", n1[1] not in r3)
s = core.stats()
check("streak = 3", s["streak"] == 3, s["streak"])
check("12 words learned", s["words"] == 12)
check("xp positive, level computed", s["xp"] > 300 and s["level"]["level"] >= 2, (s["xp"], s["level"]))
check("first_day achievement", any(a["key"] == "first_day" and a["unlocked"] for a in s["achievements"]))
check("streak3 achievement", any(a["key"] == "streak3" and a["unlocked"] for a in s["achievements"]))

# skip a day -> streak resets, backlog still due
core.set_fake_date("2026-01-09")
st = core.public_day(core.day_state())
check("after missed day: streak 0 and flagged", core.stats()["streak"] == 0 and core.stats()["yesterday_missed"])
check("after missed day: overdue words are queued", set(n3) <= set(st["review"]), st["review"])
# persistence across "restart"
core._conn.close(); core._conn = None
st2 = core.public_day(core.day_state())
check("state survives restart", st2["new"] == st["new"] and len(core.card_rows()) == 12)
# crash mid-session: partial flags persist
assert core.complete_stage("review", {})["ok"]; assert core.complete_stage("discovery", {})["ok"]
core._conn.close(); core._conn = None
check("mid-session progress survives crash", core.public_day(core.day_state())["stage"] == "recognition")
# known-word replacement
core.set_fake_date("2026-01-10")
st = core.public_day(core.day_state())
r = core.replace_known(st["new"][0])
check("known word replaced, still 4", r["ok"] and len(r["day"]["new"]) == 4 and st["new"][0] not in r["day"]["new"])
# emergency exit
core.emergency_exit("test")
check("emergency exit marks skipped, not completed", core.public_day(core.day_state())["skipped"] and not core.public_day(core.day_state())["completed"])
# FSRS sanity
s1, d1, i1 = srs.schedule(None, None, 0, 3); s2_, d2_, i2 = srs.schedule(s1, d1, i1, 3); s3_, d3_, i3 = srs.schedule(s2_, d2_, i2, 3)
check("FSRS intervals grow", i1 < i2 < i3, (i1, i2, i3))
sf, df, i_f = srs.schedule(s3_, d3_, i3, 1)
check("FSRS lapse shrinks stability + returns tomorrow", sf < s3_ and i_f == 1, (round(s3_, 1), round(sf, 1)))

# ---- Spanish course: independent progress, shared commitment
core.set_fake_date("2026-01-12")
core.set_settings({"onboarded": True, "commitment": True, "required_es": True})
with core.using("es"):
    esd = core.public_day(core.day_state())
    check("es: 4 Spanish words, first in curriculum", esd["new"] == [w["hanzi"] for w in core.words("es")[:4]], esd["new"])
    check("es: pronunciation guide generated", core.by_term("es")["hola"]["pinyin"] == "HO·la")
zh_today = core.public_day(core.day_state())
check("zh day unaffected by es", set(zh_today["new"]).isdisjoint(esd["new"]))
check("lock needed while both unfinished", core.lock_needed())
run_day("2026-01-12")
check("lock still needed: Spanish unfinished", core.lock_needed())
with core.using("es"):
    n_es, _ = run_day("2026-01-12")
    check("es words stored under es", set(core.card_rows("es")) == set(n_es) and not set(n_es) & set(core.card_rows("zh")))
check("lock released when both complete", not core.lock_needed())
check("bilingual + Spanish achievements", {"es_first", "bilingual"} <= {a["key"] for a in core.stats()["achievements"] if a["unlocked"]})
core.set_fake_date("2026-01-13")
core.set_settings({"required_es": False})
run_day("2026-01-13")
check("optional Spanish does not hold the lock", not core.lock_needed())
core.set_settings({"required_es": True})
check("emergency exit skips every required course", core.emergency_exit("t")["ok"] and not core.lock_needed())
with core.using("es"):
    core.set_settings({"voice": "es-ES-ElviraNeural"})
check("per-course voice settings", core.get_settings()["voice"].startswith("zh-") and core.raw_settings()["voice_es"] == "es-ES-ElviraNeural")
b = core.bootstrap(); json.dumps(b)
with core.using('es'):
    json.dumps(core.bootstrap())
check("bootstrap serialises", len(b["words"]) == len(core.words()), len(b["words"]))
core._conn.close()
shutil.rmtree(tmp, ignore_errors=True)
print("\nFAILED: %s" % fails if fails else "\nALL BACKEND CHECKS PASSED")
