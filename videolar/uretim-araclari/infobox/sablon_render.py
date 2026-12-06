"""ŞABLON: yeni video için kopyala -> renderNN.py. Sadece SAHNE kısmını yaz; gerisi ib.py'de.
InfoBox teknikleri: üstte yapım HUD'u (HUD_ITEMS), ortada tek kelime altyazı (caption_mid), kısa turuncu nesne etiketleri,
karakterler (kisi), kamera anahtar kareleri (ib.K)."""
import ib
from ib import *

# --- zamanlar (kelime tetikleri: 2 harfli iğne kullanma) ---
T1 = cue(R.T["segs"][0]["scene"], "a")          # örnek
# --- kamera ---
ib.K = [(0, 0, 0, 1.0), (TOTAL, 0, -100, 1.2)]
# --- HUD (ilk sahneden itibaren) ---
ib.HUD_ITEMS = [(0.0, 3.0, "Temel", "300 m"), (3.0, 6.0, "Duvar", "40 m")]
ib.ENT.update({"kule": YEL})

def kisi(d, v, x, y, s=1., col=(40, 40, 46), kol=0.):
    """basit karakter silueti (kafa + gövde + kollar). kol: -1..1 kol kaldırma"""
    d.ellipse((*v.P(x - 10 * s, y - 70 * s), *v.P(x + 10 * s, y - 50 * s)), fill=col)
    d.rounded_rectangle((*v.P(x - 14 * s, y - 50 * s), *v.P(x + 14 * s, y - 14 * s)), radius=int(v.S(6 * s)), fill=col)
    for sx in (-1, 1):
        d.line([v.P(x + sx * 14 * s, y - 46 * s), v.P(x + sx * 30 * s, y - 30 * s - 20 * s * kol)], fill=col, width=int(v.S(6 * s)))
        d.line([v.P(x + sx * 7 * s, y - 14 * s), v.P(x + sx * 10 * s, y)], fill=col, width=int(v.S(7 * s)))

def tag(img, v, txt, x, y, a=1.):
    """InfoBox tarzı kısa turuncu nesne etiketi (çizgisiz)"""
    if a <= .01: return
    p = v.P(x, y); sign(img, txt, p[0] / SS, p[1] / SS, a, ORANGE, 30, bg=(20, 16, 12))

def frame(t):
    v = V(t)
    img = Image.new("RGBA", (W, H), (120, 170, 210, 255)); d = ImageDraw.Draw(img)
    d.rectangle((*v.P(-2000, 300), *v.P(2000, 3000)), fill=(90, 130, 70))
    kisi(d, v, 0, 300, 2.0, kol=math.sin(t * 3))
    tag(img, v, "Usta", 0, 120, 1)
    return finish(img, t)            # caption="top" ile eski üst altyazı

if __name__ == "__main__": main(frame)
