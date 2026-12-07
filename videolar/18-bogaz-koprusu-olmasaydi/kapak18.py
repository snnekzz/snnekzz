import ib, render20 as M
from kapak_ortak import *
from PIL import ImageDraw, ImageFont
ib.caption_mid = lambda *a, **k: None; ib.hud = lambda *a, **k: None; M.stamp_text = lambda *a, **k: None; ib.brand.watermark = lambda *a, **k: None
M.sign = lambda *a, **k: None
OUT = "/home/user/snnekzz/videolar/18-bogaz-koprusu-olmasaydi/"
bg = M.frame(M.st("traffic") + 2.5).convert("RGBA"); v = bg.copy()
top_shade(v, 1000, 210)
pillx(v, "YA OLMASAYDI?", 540, 270, 36, (140, 80, 220), WHITE)
text(v, "BOĞAZ KÖPRÜSÜ", 540, 400, 110, WHITE, 7)
text(v, "OLMASAYDI", 540, 550, 150, YEL, 10)
text(v, "NE OLURDU?", 540, 700, 100, WHITE, 7)
bottom_shade(v, 900, 210)
pillx(v, "GÜNDE 200.000 ARAÇ", 540, 1350, 40, (40, 110, 200), WHITE)
d = ImageDraw.Draw(v); d.rectangle((0, 1430, 1080, 1520), fill=(200, 30, 40))
f = ImageFont.truetype("mont900.ttf", 40); d.text((540, 1475), "1973 · 1.560 METRE · 64 METRE YÜKSEKTE", font=f, fill=WHITE, anchor="mm")
f2 = ImageFont.truetype("mont900.ttf", 28); d.text((540, 1950), "BİLİNMEYENİN PEŞİNDE", font=f2, fill=(230, 230, 230), anchor="mm")
v.convert("RGB").save(OUT + "kapak-dikey.jpg", quality=93)
yatay(bg, 300, "KÖPRÜ", "OLMASAYDI?", "YA OLMASAYDI?", (140, 80, 220), OUT + "kapak-yatay.jpg", s1=110, s2=130)
print("ok")
