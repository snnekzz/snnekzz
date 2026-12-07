import ib, render23 as M
from kapak_ortak import *
from PIL import ImageDraw, ImageFont
ib.caption_mid = lambda *a, **k: None; M.stamp_text = lambda *a, **k: None; ib.brand.watermark = lambda *a, **k: None
M.tagw = lambda *a, **k: None; M.telemetry = lambda *a, **k: None
OUT = "/home/user/snnekzz/videolar/21-kombi/"
bg = M.frame(M.T_KAP + .8).convert("RGBA"); v = bg.copy()
top_shade(v, 1000, 220)
pillx(v, "NASIL ÇALIŞIR?", 540, 270, 36, (40, 110, 200), WHITE)
text(v, "MUSLUĞU AÇTIN", 540, 400, 110, WHITE, 7)
text(v, "KOMBİDE", 540, 550, 150, YEL, 10)
text(v, "NE OLUYOR?", 540, 700, 110, WHITE, 7)
bottom_shade(v, 900, 210)
pillx(v, "6 ADIMDA SICAK SU", 540, 1350, 40, (230, 90, 40), WHITE)
d = ImageDraw.Draw(v); d.rectangle((0, 1430, 1080, 1520), fill=(200, 30, 40))
f = ImageFont.truetype("mont900.ttf", 40); d.text((540, 1475), "SENSÖR · ALEV · VANA · EŞANJÖR", font=f, fill=WHITE, anchor="mm")
f2 = ImageFont.truetype("mont900.ttf", 28); d.text((540, 1950), "BİLİNMEYENİN PEŞİNDE", font=f2, fill=(230, 230, 230), anchor="mm")
v.convert("RGB").save(OUT + "kapak-dikey.jpg", quality=93)
yatay(bg, 500, "KOMBİDE", "NE OLUYOR?", "NASIL ÇALIŞIR?", (40, 110, 200), OUT + "kapak-yatay.jpg", s1=110, s2=110)
print("ok")
