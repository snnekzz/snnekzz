import ib, render25 as M
from kapak_ortak import *
from PIL import ImageDraw, ImageFont
ib.caption_mid = lambda *a, **k: None; M.stamp_text = lambda *a, **k: None; ib.brand.watermark = lambda *a, **k: None; M.sign = lambda *a, **k: None
OUT = "/home/user/snnekzz/videolar/23-soyadi-kanunu/"
bg = M.frame(M.T_KALK - .2).convert("RGBA"); v = bg.copy()
top_shade(v, 1000, 210)
pillx(v, "SOYADI KANUNU · 1934", 540, 270, 36, (200, 40, 40), WHITE)
text(v, "1934'E KADAR", 540, 400, 110, WHITE, 7)
text(v, "SOYADIN", 540, 550, 160, YEL, 10)
text(v, "YOKTU!", 540, 710, 130, WHITE, 8)
bottom_shade(v, 900, 210)
pillx(v, "YOKLAMADA 5 MEHMET", 540, 1350, 40, (230, 120, 40), WHITE)
d = ImageDraw.Draw(v); d.rectangle((0, 1430, 1080, 1520), fill=(30, 60, 140))
f = ImageFont.truetype("mont900.ttf", 40); d.text((540, 1475), "ZADE · OĞLU · PAŞA YASAK · İNÖNÜ", font=f, fill=WHITE, anchor="mm")
f2 = ImageFont.truetype("mont900.ttf", 28); d.text((540, 1950), "BİLİNMEYENİN PEŞİNDE", font=f2, fill=(230, 230, 230), anchor="mm")
v.convert("RGB").save(OUT + "kapak-dikey.jpg", quality=93)
yatay(bg, 700, "1934'E KADAR", "SOYADIN YOKTU", "SOYADI KANUNU", (200, 40, 40), OUT + "kapak-yatay.jpg", s1=90, s2=100)
print("ok")
