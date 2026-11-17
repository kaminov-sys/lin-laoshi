# -*- coding: utf-8 -*-
"""Draws the app icon (a vermilion seal with 林)."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(ROOT, "web", "img")
os.makedirs(out, exist_ok=True)
S = 512
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle((24, 24, S - 24, S - 24), radius=112, fill=(213, 64, 46, 255))
d.rounded_rectangle((52, 52, S - 52, S - 52), radius=88, outline=(255, 255, 255, 70), width=10)
font = None
for p in (os.path.join(ROOT, "web", "fonts", "LXGWWenKaiLite-Regular.ttf"), r"C:\Windows\Fonts\msyhbd.ttc", r"C:\Windows\Fonts\msyh.ttc"):
    try:
        font = ImageFont.truetype(p, 330)
        break
    except Exception:
        pass
box = d.textbbox((0, 0), "林", font=font)
d.text(((S - (box[2] - box[0])) / 2 - box[0], (S - (box[3] - box[1])) / 2 - box[1]), "林", font=font, fill=(255, 255, 255, 255))
img.save(os.path.join(out, "lin.png"))
img.save(os.path.join(out, "lin.ico"), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print("icon written")
