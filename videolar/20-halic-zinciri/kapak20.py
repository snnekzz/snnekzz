import ib, render22 as M
from kapak_ortak import *
from PIL import ImageDraw, ImageFont
ib.caption_mid = lambda *a, **k: None; ib.badges = lambda *a, **k: None; M.stamp_text = lambda *a, **k: None; ib.brand.watermark = lambda *a, **k: None
M.sign = lambda *a, **k: None
OUT = "/home/user/snnekzz/videolar/20-halic-zinciri/"
bg = M.frame(M.st("inside") + 3.5).convert("RGBA"); v = bg.copy()
top_shade(v, 820, 210)
pillx(v, "SEN OLSAN NASIL ÇÖZERDİN?", 540, 130, 34, (245, 140, 30), WHITE)
text(v, "ÖNÜNDE DEV", 540, 280, 110, WHITE, 7)
text(v, "BİR ZİNCİR", 540, 430, 150, YEL, 10)
text(v, "NE YAPARDIN?", 540, 570, 100, WHITE, 7)
bottom_shade(v, 600, 200)
pillx(v, "HALİÇ · 1453", 540, 1640, 40, (200, 40, 40), WHITE)
d = ImageDraw.Draw(v); d.rectangle((0, 1740, 1080, 1830), fill=(30, 60, 140))
f = ImageFont.truetype("mont900.ttf", 40); d.text((540, 1785), "ZİNCİR · KÜTÜKLER · TEPELER", font=f, fill=WHITE, anchor="mm")
f2 = ImageFont.truetype("mont900.ttf", 28); d.text((540, 1875), "BİLİNMEYENİN PEŞİNDE", font=f2, fill=(230, 230, 230), anchor="mm")
v.convert("RGB").save(OUT + "kapak-dikey.jpg", quality=93)
yatay(bg, 700, "DEV ZİNCİR", "NE YAPARDIN?", "HALİÇ · 1453", (200, 40, 40), OUT + "kapak-yatay.jpg", s1=100, s2=110)
print("ok")
