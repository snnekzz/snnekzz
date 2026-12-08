"""Yerebatan kapağı – InfoBox kalıbı: turuncu 'SIFIRDAN İNŞA ET' hapı + 3 satır soru + ölçü hapı + 3 sayılık kırmızı şerit"""
import ib, render19 as M
from kapak_ortak import *
from PIL import ImageDraw, ImageFont
ib.caption_mid = lambda *a, **k: None; ib.hud = lambda *a, **k: None; M.stamp_text = lambda *a, **k: None; ib.brand.watermark = lambda *a, **k: None
OUT = "/home/user/snnekzz/videolar/17-yerebatan/"
bg = M.frame(0.05).convert("RGBA"); v = bg.copy()
top_shade(v, 820, 210)
pillx(v, "SIFIRDAN İNŞA ET", 540, 130, 36, (245, 140, 30), WHITE)
text(v, "YERİN ALTINDA", 540, 270, 104, WHITE, 7)
text(v, "336 SÜTUN", 540, 420, 150, YEL, 10)
text(v, "NEDEN?", 540, 560, 104, WHITE, 7)
bottom_shade(v, 600, 200)
pillx(v, "140 × 70 METRE", 540, 1640, 40, (40, 110, 200), WHITE)
d = ImageDraw.Draw(v); d.rectangle((0, 1740, 1080, 1830), fill=(200, 30, 40))
f = ImageFont.truetype("mont900.ttf", 40); d.text((540, 1785), "336 SÜTUN · 9 METRE · 50 BİN TON ÇAMUR", font=f, fill=WHITE, anchor="mm")
f2 = ImageFont.truetype("mont900.ttf", 28); d.text((540, 1875), "BİLİNMEYENİN PEŞİNDE", font=f2, fill=(230, 230, 230), anchor="mm")
v.convert("RGB").save(OUT + "kapak-dikey.jpg", quality=93)
yatay(bg, 400, "YERALTINDA", "336 SÜTUN", "SIFIRDAN İNŞA ET", (245, 140, 30), OUT + "kapak-yatay.jpg", s1=100, s2=140)
print("ok")
