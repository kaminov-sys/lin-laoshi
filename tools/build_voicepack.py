# -*- coding: utf-8 -*-
"""Pre-generates every curriculum audio clip for the chosen voice so lessons work offline."""
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app"))
import speech

voice = sys.argv[1] if len(sys.argv) > 1 else None
speech.build_voicepack(voice)
while True:
    time.sleep(5)
    s = speech.voicepack_status()
    print("%d/%d failed=%d" % (s["done"], s["total"], s["failed"]), flush=True)
    if not s["running"]:
        break
print("DONE voice=%s" % s["voice"])
