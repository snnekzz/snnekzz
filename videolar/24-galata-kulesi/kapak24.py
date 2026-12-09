import ib, render26 as M
from kapak_ortak import *
from PIL import ImageDraw, ImageFont
ib.caption_mid = lambda *a, **k: None; M.stamp_text = lambda *a, **k: None; ib.brand.watermark = lambda *a, **k: None; M.sign = lambda *a, **k: None
ib.HUD_ITEMS = []; M.HUD_ALL = []
OUT = "/home/user/snnekzz/videolar/24-galata-kulesi/"
bg = M.frame(M.T_YNY + 1.0).convert("RGBA"); v = bg.copy()
top_shade(v, 1000, 210)
pillx(v, "SIFIRDAN SEN YAP · 1348", 540, 270, 36, (200, 40, 40), WHITE)
text(v, "GALATA KULESİ'Nİ", 540, 400, 100, WHITE, 7)
text(v, "SIFIRDAN", 540, 550, 160, YEL, 10)
text(v, "SEN YAP!", 540, 710, 130, WHITE, 8)
bottom_shade(v, 900, 210)
pillx(v, "YANGIN · FIRTINA · BETON", 540, 1350, 40, (230, 120, 40), WHITE)
d = ImageDraw.Draw(v); d.rectangle((0, 1430, 1080, 1520), fill=(30, 60, 140))
f = ImageFont.truetype("mont900.ttf", 40); d.text((540, 1475), "3,75 m DUVAR · 66,9 m · 670+ YIL", font=f, fill=WHITE, anchor="mm")
f2 = ImageFont.truetype("mont900.ttf", 28); d.text((540, 1950), "BİLİNMEYENİN PEŞİNDE", font=f2, fill=(230, 230, 230), anchor="mm")
v.convert("RGB").save(OUT + "kapak-dikey.jpg", quality=93)
yatay(bg, 700, "GALATA KULESİ'Nİ", "SIFIRDAN SEN YAP", "1348'DEN BUGÜNE", (200, 40, 40), OUT + "kapak-yatay.jpg", s1=80, s2=76)
print("ok")
