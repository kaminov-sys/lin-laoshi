# -*- coding: utf-8 -*-
import asyncio, edge_tts, os, time


async def main():
    vs = await edge_tts.list_voices()
    for v in vs:
        if v["Locale"].startswith("zh-CN") or "Multilingual" in v["ShortName"]:
            print(v["ShortName"], v["Gender"], v.get("VoiceTag", {}).get("VoicePersonalities"))
    os.makedirs("data/test", exist_ok=True)
    t = time.time()
    await edge_tts.Communicate("你好，我是林老师。今天我们学习四个新词。", "zh-CN-XiaoxiaoNeural").save("data/test/a.mp3")
    print("clip1", os.path.getsize("data/test/a.mp3"), round(time.time() - t, 2))
    t = time.time()
    await edge_tts.Communicate("谢谢", "zh-CN-XiaoxiaoNeural", rate="-35%").save("data/test/b.mp3")
    print("clip2", os.path.getsize("data/test/b.mp3"), round(time.time() - t, 2))
    await edge_tts.Communicate("Not bad! But don't get cocky. 我们再来一次。", "zh-CN-XiaoxiaoNeural").save("data/test/c.mp3")
    print("clip3", os.path.getsize("data/test/c.mp3"))

asyncio.run(main())
