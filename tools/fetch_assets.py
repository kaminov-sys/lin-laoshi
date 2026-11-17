# -*- coding: utf-8 -*-
"""One-time asset download: stroke-order data, fonts, dictionary, speech model.
Safe to re-run; skips what already exists."""
import io, json, os, sys, urllib.request, zipfile, gzip

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "app"))
WEB = os.path.join(ROOT, "web")
DATA = os.path.join(ROOT, "data")
UA = {"User-Agent": "Mozilla/5.0"}


def get(url, timeout=60):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def save(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)


def step(name, fn):
    try:
        print("[..]", name, flush=True)
        fn()
        print("[ok]", name, flush=True)
    except Exception as e:  # keep going, report
        print("[FAIL]", name, "->", repr(e), flush=True)


def hanzi_writer():
    p = os.path.join(WEB, "vendor", "hanzi-writer.min.js")
    if not os.path.exists(p):
        save(p, get("https://cdn.jsdelivr.net/npm/hanzi-writer@3.7.2/dist/hanzi-writer.min.js"))


def hanzi_data():
    from content.words import load_words
    from content import extra
    chars = set()
    for w in load_words():
        chars.update(c for c in w["hanzi"] + w["example"] if "一" <= c <= "鿿")
    for txt in extra.all_chinese_text():
        chars.update(c for c in txt if "一" <= c <= "鿿")
    out = os.path.join(WEB, "hanzi")
    os.makedirs(out, exist_ok=True)
    missing = [c for c in sorted(chars) if not os.path.exists(os.path.join(out, "%04x.json" % ord(c)))]
    print("   characters:", len(chars), "to fetch:", len(missing), flush=True)
    from concurrent.futures import ThreadPoolExecutor

    def one(c):
        try:
            d = get("https://cdn.jsdelivr.net/npm/hanzi-writer-data@2.0.1/%s.json" %
                    urllib.request.quote(c), 30)
            json.loads(d)
            save(os.path.join(out, "%04x.json" % ord(c)), d)
            return None
        except Exception as e:
            return c
    with ThreadPoolExecutor(8) as ex:
        bad = [c for c in ex.map(one, missing) if c]
    if bad:
        print("   could not fetch:", "".join(bad), flush=True)


def fonts():
    fdir = os.path.join(WEB, "fonts")
    targets = {
        "LXGWWenKaiLite-Regular.ttf":
            "https://cdn.jsdelivr.net/gh/lxgw/LxgwWenKai-Lite@v1.330/fonts/TTF/LXGWWenKaiLite-Regular.ttf",
        "Fraunces.woff2":
            "https://cdn.jsdelivr.net/fontsource/fonts/fraunces:vf@latest/latin-wght-normal.woff2",
        "Manrope.woff2":
            "https://cdn.jsdelivr.net/fontsource/fonts/manrope:vf@latest/latin-wght-normal.woff2",
    }
    for name, url in targets.items():
        p = os.path.join(fdir, name)
        if not os.path.exists(p):
            try:
                save(p, get(url, 180))
                print("   font", name, os.path.getsize(p) // 1024, "KB", flush=True)
            except Exception as e:
                print("   font FAILED", name, repr(e), flush=True)


def cedict():
    p = os.path.join(DATA, "cedict.txt")
    if os.path.exists(p):
        return
    raw = get("https://www.mdbg.net/chinese/export/cedict/cedict_1_0_ts_utf-8_mdbg.txt.gz", 180)
    save(p, gzip.decompress(raw))
    print("   cedict", os.path.getsize(p) // 1024, "KB", flush=True)


def whisper():
    from faster_whisper import WhisperModel
    WhisperModel("small", device="cpu", compute_type="int8",
                 download_root=os.path.join(DATA, "models"))


if __name__ == "__main__":
    which = sys.argv[1:] or ["hanzi_writer", "fonts", "cedict", "hanzi_data", "whisper"]
    for n in which:
        step(n, globals()[n])
