import ib, render21 as M
from kapak_ortak import *
from PIL import ImageDraw, ImageFont
ib.caption_mid = lambda *a, **k: None; ib.hud = lambda *a, **k: None; M.stamp_text = lambda *a, **k: None; ib.brand.watermark = lambda *a, **k: None
M.ptag = lambda *a, **k: None
OUT = "/home/user/snnekzz/videolar/19-dunya-dursaydi/"
bg = M.frame(M.T_DUR + .05).convert("RGBA"); v = bg.copy()
top_shade(v, 1000, 200)
pillx(v, "YA GERÇEKLEŞSEYDİ?", 540, 270, 36, (140, 80, 220), WHITE)
text(v, "DÜNYA", 540, 400, 130, WHITE, 8)
text(v, "DURSAYDI?", 540, 570, 170, YEL, 11, rot=-3)
bottom_shade(v, 900, 210)
pillx(v, "SEN ŞU AN 1.260 KM/SA GİDİYORSUN", 540, 1350, 36, (200, 40, 40), WHITE)
d = ImageDraw.Draw(v); d.rectangle((0, 1430, 1080, 1520), fill=(30, 60, 140))
f = ImageFont.truetype("mont900.ttf", 40); d.text((540, 1475), "1.670 KM/SA RÜZGÂR · 6 AY GECE", font=f, fill=WHITE, anchor="mm")
f2 = ImageFont.truetype("mont900.ttf", 28); d.text((540, 1950), "BİLİNMEYENİN PEŞİNDE", font=f2, fill=(230, 230, 230), anchor="mm")
v.convert("RGB").save(OUT + "kapak-dikey.jpg", quality=93)
yatay(bg, 400, "DÜNYA", "DURSAYDI?", "YA GERÇEKLEŞSEYDİ?", (140, 80, 220), OUT + "kapak-yatay.jpg", s1=120, s2=130)
print("ok")
