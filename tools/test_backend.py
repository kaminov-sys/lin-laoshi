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
check("day1 words are the first four", n1 == [w["hanzi"] for w in core.WORDS[:4]])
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
b = core.bootstrap(); json.dumps(b)
check("bootstrap serialises", len(b["words"]) == len(core.WORDS), len(b["words"]))
core._conn.close()
shutil.rmtree(tmp, ignore_errors=True)
print("\nFAILED: %s" % fails if fails else "\nALL BACKEND CHECKS PASSED")
