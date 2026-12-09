import render18 as M
from kapak_ortak import *
mute(M); M.badges = lambda *a: None; M.stamp_text = lambda *a, **k: None
OUT = "/home/user/snnekzz/videolar/16-sumela/"
bg = M.frame(0.05).convert("RGBA"); v = bg.copy()
top_shade(v, 760, 200)
pillx(v, "SÜMELA MANASTIRI", 540, 120, 34, RED, WHITE)
text(v, "UÇURUMA", 540, 270, 120, WHITE, 7)
text(v, "MANASTIR?", 540, 440, 170, YEL, 12, rot=-3)
bottom_shade(v)
text(v, "300 metre yukarıda!", 540, 1800, 84, (250, 205, 40), 4, rot=-5, font="caveat.ttf")
v.convert("RGB").save(OUT + "kapak-dikey.jpg", quality=93)
yatay(bg, 450, "UÇURUMA", "MANASTIR?", "SÜMELA NASIL YAPILDI", RED, OUT + "kapak-yatay.jpg", s1=100, s2=150)
print("ok")
