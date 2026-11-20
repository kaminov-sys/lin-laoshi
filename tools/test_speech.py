# -*- coding: utf-8 -*-
"""Feeds synthesized Mandarin into the recognition + scoring pipeline (no microphone needed)."""
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app"))
import speech

t = time.time()
speech.load_stt(block=True)
print("model load s:", round(time.time() - t, 1), "status:", speech.stt_status())
cases = [("你好", "你好"), ("谢谢", "谢谢"), ("我想去中国。", "我想去中国。"), ("马", "妈"), ("买", "卖"), ("老师", "学生")]
for expected, spoken in cases:
    x = speech.decode_audio(speech.tts(spoken, None, len(spoken) <= 2, "zh"))
    t = time.time()
    heard = speech.transcribe(x, "zh")
    r = speech.compare_speech(expected, heard)
    pc = speech.pitch_contour(x)
    print("expect %-6s spoke %-6s -> heard %-8r score %3d verdict %-5s (%.1fs) pitch pts %d" % (
        expected, spoken, heard, r["score"], r["verdict"], time.time() - t, sum(1 for v in pc if v is not None)))

print("--- Spanish ---")
for expected, spoken in [("hola", "hola"), ("gracias", "gracias"), ("la estación", "la estación"), ("Quiero aprender español.", "Quiero aprender español."),
                         ("perro", "pero"), ("el libro", "la casa"), ("Me llamo Ana.", "Me llamo Ana.")]:
    x = speech.decode_audio(speech.tts(spoken, None, False, "es"))
    t = time.time()
    heard = speech.transcribe(x, "es")
    r = speech.compare_speech_es(expected, heard)
    print("expect %-26r spoke %-26r -> heard %-28r score %3d %-5s %s (%.1fs)" % (expected, spoken, heard, r["score"], r["verdict"], [d["label"] for d in r["detail"]], time.time() - t))
