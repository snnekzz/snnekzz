"""Kız Kulesi kapakları: bugünkü kule + taş kalkan kesiti, 'DENİZİN ORTASINA KULE?'"""
import render17 as M
from kapak_ortak import *
mute(M); M.badges = lambda *a: None; M.stamp_text = lambda *a, **k: None
OUT = "/home/user/snnekzz/videolar/15-kiz-kulesi/"
bg = M.frame(0.05).convert("RGBA")
v = bg.copy()
top_shade(v, 760, 200)
pillx(v, "KIZ KULESİ", 540, 120, 34, RED, WHITE)
text(v, "DENİZİN ORTASINA", 540, 260, 96, WHITE, 6)
text(v, "KULE?", 540, 430, 190, YEL, 12, rot=-3)
bottom_shade(v)
text(v, "2.500 yıllık çözüm", 540, 1800, 84, (250, 205, 40), 4, rot=-5, font="caveat.ttf")
v.convert("RGB").save(OUT + "kapak-dikey.jpg", quality=93)
yatay(bg, 500, "DENİZİN ORTASINA", "KULE?", "KIZ KULESİ NASIL YAPILDI", RED, OUT + "kapak-yatay.jpg", s1=80, s2=170)
print("ok")
