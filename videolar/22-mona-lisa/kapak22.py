import ib, render24 as M
from kapak_ortak import *
from PIL import ImageDraw, ImageFont
ib.caption_mid = lambda *a, **k: None; ib.badges = lambda *a, **k: None; M.stamp_text = lambda *a, **k: None; ib.brand.watermark = lambda *a, **k: None
M.sign = lambda *a, **k: None; M.emote = lambda *a, **k: None
OUT = "/home/user/snnekzz/videolar/22-mona-lisa/"
bg = M.frame(M.T_SAK + .6).convert("RGBA"); v = bg.copy()
top_shade(v, 820, 220)
pillx(v, "NASIL YAPILDI?", 540, 130, 36, (200, 40, 40), WHITE)
text(v, "MONA LİSA'YI", 540, 280, 110, WHITE, 7)
text(v, "ÜNLÜ YAPAN", 540, 430, 140, YEL, 10)
text(v, "BİR HIRSIZLIK!", 540, 580, 110, (255, 90, 80), 7)
bottom_shade(v, 600, 200)
pillx(v, "1911 · LOUVRE", 540, 1640, 40, (40, 110, 200), WHITE)
d = ImageDraw.Draw(v); d.rectangle((0, 1740, 1080, 1830), fill=(200, 30, 40))
f = ImageFont.truetype("mont900.ttf", 40); d.text((540, 1785), "BEYAZ ÖNLÜK · 28 AY · PICASSO", font=f, fill=WHITE, anchor="mm")
f2 = ImageFont.truetype("mont900.ttf", 28); d.text((540, 1875), "BİLİNMEYENİN PEŞİNDE", font=f2, fill=(230, 230, 230), anchor="mm")
v.convert("RGB").save(OUT + "kapak-dikey.jpg", quality=93)
yatay(bg, 400, "MONA LİSA", "NASIL ÇALINDI?", "1911 · LOUVRE", (200, 40, 40), OUT + "kapak-yatay.jpg", s1=110, s2=100)
print("ok")
