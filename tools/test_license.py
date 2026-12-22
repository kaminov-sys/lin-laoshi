# -*- coding: utf-8 -*-
"""Access-password rules, with simulated dates and a throw-away database."""
import hashlib, json, os, shutil, sys, tempfile
tmp = tempfile.mkdtemp(prefix="lin_lic_")
lic_path = os.path.join(tmp, "license.json")
salt = os.urandom(16)
json.dump({"salt": salt.hex(), "iterations": 1000, "period_days": 60,
           "hash": hashlib.pbkdf2_hmac("sha256", b"Test-Only-Pass-9", salt, 1000).hex()}, open(lic_path, "w"))
os.environ.update(LIN_DATA_DIR=tmp, LIN_LICENSE_FILE=lic_path, LIN_FAKE_DATE="2027-01-01")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app"))
import core

fails = []
def check(name, cond, info=""):
    print(("PASS " if cond else "FAIL ") + name, info)
    if not cond: fails.append(name)

st = core.license_state()
check("fresh install is open, 60 days left", st["enabled"] and not st["locked"] and st["days_left"] == 60, st)
core.set_fake_date("2027-02-28")          # day 58
check("still open on day 58", not core.license_state()["locked"])
core.set_fake_date("2027-03-02")          # day 60
st = core.license_state()
check("locked after 60 days", st["locked"], st)
core.set_settings({"onboarded": True, "commitment": True})
check("Commitment Mode never holds the screen while the password is asked", not core.lock_needed())
r = core.license_unlock("wrong")
check("wrong password refused", not r["ok"] and r["error"] == "wrong" and r["tries_left"] == 4, r)
check("unlock is case-sensitive", not core.license_unlock("test-only-pass-9")["ok"])
r = core.license_unlock("Test-Only-Pass-9")
check("right password unlocks for another 60 days", r["ok"] and not r["locked"] and r["days_left"] == 60, r)
check("Commitment Mode works again after unlocking", core.lock_needed())
core.set_fake_date("2027-04-30")          # 59 days after unlock
check("open 59 days after unlock", not core.license_state()["locked"])
core.set_fake_date("2027-05-01")          # 60 days after unlock
check("asks again every 60 days", core.license_state()["locked"])
core.license_unlock("Test-Only-Pass-9")
core.set_fake_date("2027-04-01")          # clock moved back a month
st = core.license_state()
check("moving the clock back locks it", st["locked"] and st["tampered"], st)
core.set_fake_date("2027-05-01")
for i in range(4):
    core.license_unlock("nope%d" % i)
r = core.license_unlock("nope")
check("5 wrong tries -> 30 s pause", r["error"] == "wait" and r["wait"] == 30, r)
r = core.license_unlock("Test-Only-Pass-9")
check("even the right password waits out the pause", not r["ok"] and r["error"] == "wait", r)
os.environ["LIN_LICENSE_FILE"] = os.path.join(tmp, "missing.json"); core.LICENSE_FILE = os.environ["LIN_LICENSE_FILE"]
check("copies without a license file are never locked", core.license_state() == {"enabled": False, "locked": False})
core._conn.close()
shutil.rmtree(tmp, ignore_errors=True)
print("\nFAILED: %s" % fails if fails else "\nALL LICENSE CHECKS PASSED")
