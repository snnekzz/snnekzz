"""InfoBox tarzı ortak kütüphane: kolaylaştırıcılar, kamera, etiket/rozet/altyazı, HUD, render.
Kullanım (her video klasöründe, timing.json + words.json + render.py fontları yanında):
    from ib import *
    K = [(t, cx, cy, zoom), ...]          # kamera anahtar kareleri
    BADGES = [(t, "metin", renk), ...]; ENT.update({...}); HUD_ITEMS = [...]
    def frame(t): v = V(t); img = ...; finish(img, t) ile bitir
    if __name__ == "__main__": main(frame)
"""
import json, math, random, re, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render as R
from render import stamp_text, font, FA, F9, W, H, SS, OW, OH, FPS, TOTAL, st, en, tr_up, prog
import brand
_orig_rect = ImageDraw.ImageDraw.rectangle
def _safe_rect(self, xy, *a, **k):
    if len(xy) == 4: x0, y0, x1, y1 = xy
    else: (x0, y0), (x1, y1) = xy
    return _orig_rect(self, (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)), *a, **k)
ImageDraw.ImageDraw.rectangle = _safe_rect
WHITE = (255, 255, 255); BLACK = (12, 12, 16); YEL = (255, 210, 63); RED = (228, 50, 50); GREEN = (40, 140, 95); BLUE = (40, 110, 200)
ORANGE = (245, 140, 30); FC = "caveat.ttf"
def clamp01(x): return max(0., min(1., x))
def smooth(x): x = clamp01(x); return x * x * x * (x * (6 * x - 15) + 10)
def sout(x): x = clamp01(x); return math.sin(x * math.pi / 2)
def back(x):
    x = clamp01(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def vis(t, t0, t1, fi=.35, fo=.35):
    if t < t0 or t > t1 + fo: return 0.
    return min(sout((t - t0) / fi), 1 - clamp01((t - t1) / fo))
def lerp(a, b, p): return a + (b - a) * p
def A(c, a): return tuple(c[:3]) + (int(255 * clamp01(a)),)

WORDS = json.load(open("words.json"))
def _n(w): return re.sub(r"[^\wçğıöşü]", "", w.replace("İ", "i").replace("I", "ı").lower())
def cue(scene, *needles, offset=0.0):
    s0, s1 = st(scene) - .3, en(scene) + .3
    for nd in needles:
        for w in WORDS:
            if s0 <= w["s"] + .05 <= s1 and nd in _n(w["w"]): return w["s"] + .05 + offset
    return st(scene) + offset

K = [(0, 0, 0, 1.0), (1e9, 0, 0, 1.0)]       # video dosyası kendi K listesini atar: ib.K = [...]
def cam(t):
    for a, b in zip(K[:-1], K[1:]):
        if a[0] <= t <= b[0]:
            p = smooth((t - a[0]) / max(.01, b[0] - a[0]))
            return lerp(a[1], b[1], p), lerp(a[2], b[2], p), math.exp(lerp(math.log(a[3]), math.log(b[3]), p))
    return K[-1][1], K[-1][2], K[-1][3]
class V:
    """dünya -> ekran. Dünya birimi: 1080 genişlikte z=1 iken 1 px. Ekran merkezi (540, 1000)."""
    def __init__(s, t): s.cx, s.cy, s.z = cam(t)
    def P(s, x, y): return ((540 + (x - s.cx) * s.z) * SS, (1000 + (y - s.cy) * s.z) * SS)
    def S(s, l): return l * s.z * SS
def tex_bg(tex, v, X0, Y0, PX):
    """büyük statik doku resminden kamera görüşünü kes (dokunun dünya başlangıcı X0,Y0; PX px/birim)"""
    x0 = (v.cx - 540 / v.z - X0) * PX; x1 = (v.cx + 540 / v.z - X0) * PX
    y0 = (v.cy - 1000 / v.z - Y0) * PX; y1 = (v.cy + 920 / v.z - Y0) * PX
    return tex.transform((W, H), Image.EXTENT, (x0, y0, x1, y1), Image.BILINEAR).convert("RGBA")
# ---------- etiket / rozet / altyazı ---------- ----------
def label(img, v, txt, anchor, at, col=YEL, a=1., size=34):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ax, ay = v.P(*anchor); bx, by = at[0] * SS, at[1] * SS
    f = font(F9, size * SS); txt = tr_up(txt); l, t_, r, b = f.getbbox(txt); w, h = r - l, b - t_
    bx = min(max(bx, 50 * SS + w / 2), W - 50 * SS - w / 2)
    d.line([(ax, ay), (bx, by)], fill=A(col, a), width=int(4 * SS)); d.ellipse((ax - 9 * SS, ay - 9 * SS, ax + 9 * SS, ay + 9 * SS), fill=A(col, a))
    d.rounded_rectangle((bx - w / 2 - 20 * SS, by - h / 2 - 16 * SS, bx + w / 2 + 20 * SS, by + h / 2 + 18 * SS), radius=12 * SS, fill=(10, 14, 22, int(235 * a)), outline=A(col, a), width=int(2 * SS))
    d.text((bx, by), txt, font=f, fill=A(col, a), anchor="mm")
    img.alpha_composite(lay)
def sign(img, txt, x, y, a, col=YEL, size=40, bg=(10, 14, 22)):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = font(F9, size * SS); txt = tr_up(txt); l, t_, r, b = f.getbbox(txt); w, h = r - l, b - t_
    x = min(max(x * SS, 50 * SS + w / 2), W - 50 * SS - w / 2); y *= SS
    d.rounded_rectangle((x - w / 2 - 22 * SS, y - h / 2 - 16 * SS, x + w / 2 + 22 * SS, y + h / 2 + 18 * SS), radius=12 * SS, fill=bg + (int(235 * a),), outline=A(col, a), width=int(3 * SS))
    d.text((x, y), txt, font=f, fill=A(col, a), anchor="mm")
    img.alpha_composite(lay)
def hand(img, text, x, y, size, a, col=YEL, rot=-6):
    if a <= .01: return
    f = font(FC, size * SS); l, t_, r, b = f.getbbox(text, stroke_width=4 * SS)
    lay = Image.new("RGBA", (r - l + 40, b - t_ + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20 - l, 20 - t_), text, font=f, fill=A(col, a), stroke_width=int(4 * SS), stroke_fill=(0, 0, 0, int(200 * a)))
    lay = lay.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(lay, (int(x * SS - lay.width / 2), int(y * SS - lay.height / 2)))
def badge(img, txt, col, a):
    if a <= .01: return
    f = font(FA, 60 * SS); txt = tr_up(txt); l, t_, r, b = f.getbbox(txt)
    w, h = r - l + 50 * SS, b - t_ + 34 * SS
    lay = Image.new("RGBA", (int(w) + 20, int(h) + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((10, 10, w + 10, h + 10), radius=14 * SS, fill=A(col, a))
    d.text((10 + w / 2, 10 + h / 2), txt, font=f, fill=A(WHITE, a), anchor="mm")
    img.alpha_composite(lay, (60 * SS, int(150 * SS)))
BADGES = []      # [(t0, "metin", renk)]
def badges(img, t):
    cur = None
    for i, (t0, _, _) in enumerate(BADGES):
        if t >= t0: cur = i
    if cur is not None: badge(img, BADGES[cur][1], BADGES[cur][2], clamp01((t - BADGES[cur][0]) / .25))
ENT = {}         # kelime -> renk (altyazıda anlam rengi)
def caption_top(img, t):
    c = next((c for c in R.CAPS if c["start"] <= t < c["end"]), None)
    if not c: return
    size = 48 * SS; f = font(F9, size); sp = f.getlength(" ")
    words = [tr_up(w) for w in c["words"]]
    cur = max(i for i, wt in enumerate(c["wt"]) if wt <= t)
    ws = [f.getlength(w) for w in words]; tw = sum(ws) + sp * (len(words) - 1)
    if tw > W * .9:
        size *= W * .9 / tw; f = font(F9, size); sp = f.getlength(" "); ws = [f.getlength(w) for w in words]; tw = sum(ws) + sp * (len(words) - 1)
    a = sout((t - c["start"]) / .15)
    lay = Image.new("RGBA", (W, int(size * 2.2)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x = W / 2 - tw / 2; y = size * 1.1
    for i, w in enumerate(words):
        ec = ENT.get(_n(c["words"][i]))
        if ec is None and re.sub(r"[^\d]", "", c["words"][i]): ec = YEL
        if i == cur:
            bg_ = ec or BLUE; fg = BLACK if sum(bg_) > 500 else WHITE
            d.rounded_rectangle((x - 12 * SS, y - size * .62, x + ws[i] + 12 * SS, y + size * .58), radius=int(10 * SS), fill=bg_ + (255,))
            d.text((x, y), w, font=f, fill=fg, anchor="lm")
        else:
            d.text((x, y), w, font=f, fill=(ec or WHITE), anchor="lm", stroke_width=int(size / 9), stroke_fill=(0, 0, 0, 220))
        x += ws[i] + sp
    if a < 1: lay.putalpha(lay.getchannel("A").point(lambda v_: int(v_ * a)))
    img.alpha_composite(lay, (0, int(330 * SS - size * 1.1)))

def glow(img, xy, r, col, a):
    if a <= .01: return
    s = 8; sm = Image.new("RGBA", (W // s, H // s), (0, 0, 0, 0))
    ImageDraw.Draw(sm).ellipse(((xy[0] - r) / s, (xy[1] - r) / s, (xy[0] + r) / s, (xy[1] + r) / s), fill=A(col, a))
    img.alpha_composite(sm.filter(ImageFilter.GaussianBlur(r / s / 2.2)).resize((W, H), Image.BILINEAR))

def confetti(img, t, t0, a):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(70):
        q = random.Random(i); u = clamp01((t - t0) / 1.8)
        x = (540 + q.uniform(-480, 480)) * SS; y = (700 + q.uniform(-200, 100) + u * q.uniform(300, 900)) * SS
        c = q.choice((YEL, RED, (80, 180, 255), GREEN, WHITE)); r = q.uniform(6, 12) * SS
        d.rectangle((x - r, y - r / 2, x + r, y + r / 2), fill=A(c, a * (1 - u * .6)))
    img.alpha_composite(lay)

def falling_rocks(img, v, t, a):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(14):
        q = random.Random(900 + i); per = q.uniform(1.0, 1.8); u = ((t / per + q.random()) % 1.0)
        x = q.uniform(-300, 350); y = lerp(-900, 100, u * u)
        p = v.P(x + 20 * math.sin(u * 8), y); r = v.S(q.uniform(10, 24))
        d.polygon([(p[0] - r, p[1]), (p[0], p[1] - r), (p[0] + r * .8, p[1] - r * .2), (p[0] + r * .4, p[1] + r)], fill=(120, 108, 92, int(255 * a)))
    img.alpha_composite(lay)


def caption_mid(img, t, y=1180):
    """InfoBox tarzı TEK KELİME altyazı: ekranın ortasında, büyük beyaz, siyah kontur; anahtar kelime renkli."""
    c = next((c for c in R.CAPS if c["start"] <= t < c["end"]), None)
    if not c: return
    i = max(i for i, wt in enumerate(c["wt"]) if wt <= t)
    raw = c["words"][i]; w = tr_up(raw.strip(",.;:"))
    t0 = c["wt"][i]; sc = .82 + .18 * back((t - t0) / .12)
    col = ENT.get(_n(raw)) or (YEL if re.sub(r"[^\d]", "", raw) else WHITE)
    size = 96
    f = font(F9, size * SS)
    if f.getlength(w) > W * .86: size *= W * .86 / f.getlength(w)
    stamp_text(img, w, (W / 2, y * SS), F9, size, fill=col, alpha=1., scale=sc)

HUD_ITEMS = []   # [(t_başla, t_bitti, "KULE", "90 m")]: üstte oyun benzeri yapım listesi
def hud(img, t, y=150):
    """InfoBox tarzı yapım takip çubuğu: o an inşa edilen parça + değer; bitince yeşil tik."""
    cur = None
    for it in HUD_ITEMS:
        if it[0] <= t: cur = it
    if not cur: return
    t0, t1, name, val = cur
    a = clamp01((t - t0) / .25); done = t >= t1; p = clamp01((t - t0) / max(.1, t1 - t0))
    lay = Image.new("RGBA", (W, 120 * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, x1, yy = 60 * SS, W - 60 * SS, 20 * SS; h = 70 * SS
    d.rounded_rectangle((x0, yy, x1, yy + h), radius=h // 2, fill=(14, 18, 26, int(225 * a)), outline=(255, 255, 255, int(200 * a)), width=3 * SS)
    d.rounded_rectangle((x0 + 6 * SS, yy + 6 * SS, x0 + 6 * SS + (x1 - x0 - 12 * SS) * p, yy + h - 6 * SS), radius=(h - 12 * SS) // 2, fill=A(GREEN if done else ORANGE, .55 * a))
    f = font(F9, 34 * SS)
    d.text((x0 + 34 * SS, yy + h / 2), tr_up(name), font=f, fill=A(WHITE, a), anchor="lm")
    d.text((x1 - (110 if done else 34) * SS, yy + h / 2), tr_up(val), font=f, fill=A(YEL, a), anchor="rm")
    if done:
        cx, cy = x1 - 60 * SS, yy + h / 2
        d.ellipse((cx - 24 * SS, cy - 24 * SS, cx + 24 * SS, cy + 24 * SS), fill=A(GREEN, a))
        d.line([(cx - 11 * SS, cy), (cx - 3 * SS, cy + 9 * SS), (cx + 13 * SS, cy - 10 * SS)], fill=A(WHITE, a), width=5 * SS)
    img.alpha_composite(lay, (0, int(y * SS)))

def finish(img, t, caption="mid", cap_y=1180, glow_fx=0.):
    """her karenin sonu: rozet/HUD, altyazı, filigran, küçültme, son kararma"""
    if glow_fx > 0: img = bloom(img, glow_fx)
    if HUD_ITEMS: hud(img, t)
    else: badges(img, t)
    caption_mid(img, t, cap_y) if caption == "mid" else (caption_karaoke(img, t, cap_y) if caption == "karaoke" else caption_top(img, t))
    brand.watermark(img, t, TOTAL)
    out = img.convert("RGB").resize((OW, OH), Image.LANCZOS)
    fade = 1 - prog(t, TOTAL - .4, .4)
    if fade < 1: out = Image.blend(Image.new("RGB", (OW, OH)), out, fade)
    return out

def render_chunk(frame, i0, i1, outp):
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", outp], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()

def main(frame):
    """python3 renderXX.py still 1 5 9   |  python3 renderXX.py sheet 1 5 9 ...  |  python3 renderXX.py chunk i0 i1 out.mp4"""
    if sys.argv[1] in ("still", "sheet"):
        ims = []
        for tt in sys.argv[2:]:
            im = frame(float(tt)); im.save(f"v_{float(tt):05.1f}.png"); ims.append(im.resize((270, 480)))
        if sys.argv[1] == "sheet":   # tek bakışta kontrol: 9'arlı paftalar (daha az token)
            for k in range(0, len(ims), 9):
                sh = Image.new("RGB", (280 * 9, 490), (20, 20, 20))
                for i, im in enumerate(ims[k:k + 9]): sh.paste(im, (i * 280, 5))
                sh.save(f"sheet{k // 9}.png")
    else:
        render_chunk(frame, int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])

# ======== Ömer Desezen-AI tarzı ekler (07.12.2026) ========
def telemetry(img, label, value, a=1., x=1020, y=150, col=(255, 150, 40), size=90):
    """sağ üstte canlı sayaç: küçük etiket + büyük turuncu sayı (yolculuk mesafesi, hız, adet). value: str"""
    if a <= .01: return
    f1 = font(F9, 22 * SS); f2 = font(FA, size * SS)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((x * SS, y * SS), tr_up(label), font=f1, fill=(200, 210, 230, int(220 * a)), anchor="ra")
    d.text((x * SS, (y + 30) * SS), value, font=f2, fill=A(col, a), anchor="ra")
    img.alpha_composite(lay)

def countdown(img, label, sec, a=1., x=120, y=300, col=(255, 70, 50)):
    """gerilim sayacı: 'ÇARPIŞMAYA 29 sn' (sol üst)"""
    if a <= .01: return
    f1 = font(F9, 24 * SS); f2 = font(FA, 96 * SS)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((x * SS, y * SS), tr_up(label), font=f1, fill=(220, 220, 230, int(230 * a)))
    d.text((x * SS, (y + 30) * SS), f"{max(0, int(math.ceil(sec)))} sn", font=f2, fill=A(col, a))
    img.alpha_composite(lay)

def bloom(img, strength=.6, radius=18):
    """parlak öğelere ışıma (gece sahneleri için son işlem)"""
    sm = img.resize((W // 4, H // 4), Image.BILINEAR)
    arr = np.asarray(sm.convert("RGB"), np.float32)
    lum = arr.max(-1, keepdims=True); hi = np.clip((lum - 170) / 85, 0, 1) * arr
    g = Image.fromarray(hi.astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius / 4)).resize((W, H), Image.BILINEAR)
    base = np.asarray(img.convert("RGB"), np.float32) + np.asarray(g, np.float32) * strength
    out = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    return out

def glow_path(img, pts, p=1., col=(255, 160, 50), width=6, head=True):
    """ekran noktaları (1080 ölçeği) boyunca p oranına kadar parlayan iz + baş noktası"""
    if p <= 0 or len(pts) < 2: return
    n = max(2, int(len(pts) * clamp01(p)))
    q = [(x * SS, y * SS) for x, y in pts[:n]]
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line(q, fill=col + (110,), width=int(width * 3 * SS), joint="curve")
    lay = lay.filter(ImageFilter.GaussianBlur(width * SS)); d = ImageDraw.Draw(lay)
    d.line(q, fill=col + (255,), width=int(width * SS), joint="curve")
    if head:
        x, y = q[-1]; r = width * 2.2 * SS; d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 255))
    img.alpha_composite(lay)

def caption_karaoke(img, t, y=1640, hi=(255, 150, 40)):
    """alt yazı: grup cümle; söylenmiş kelimeler beyaz, o anki turuncu, söylenmemişler soluk"""
    c = next((c for c in R.CAPS if c["start"] <= t < c["end"]), None)
    if not c: return
    size = 46 * SS; f = font(F9, size); sp = f.getlength(" ")
    words = c["words"]; ws = [f.getlength(w) for w in words]; tw = sum(ws) + sp * (len(words) - 1)
    if tw > W * .9:
        size *= W * .9 / tw; f = font(F9, size); sp = f.getlength(" "); ws = [f.getlength(w) for w in words]; tw = sum(ws) + sp * (len(words) - 1)
    cur = max(i for i, wt in enumerate(c["wt"]) if wt <= t)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); x = W / 2 - tw / 2
    for i, w in enumerate(words):
        col = (255, 255, 255, 255) if i < cur else (hi + (255,) if i == cur else (255, 255, 255, 90))
        d.text((x, y * SS), w, font=f, fill=col, anchor="lm", stroke_width=int(size / 14), stroke_fill=(0, 0, 0, 160))
        x += ws[i] + sp
    img.alpha_composite(lay)

# ======== 3danlattik tarzı ekler (07.12.2026): tipli karakterler, ifade, emoji balonu, yakın plan yüz ========
SKIN = (236, 196, 160)
def karakter(d, v, x, y, s=1., govde=(70, 90, 140), pantolon=(50, 50, 60), tip="", ifade="normal", kol=0., yurume=0., t=0.):
    """basit 2D karakter: yüz + ifade + tipe göre aksesuar.
    tip: 'amca' (kasket+bıyık+yelek), 'teyze' (başörtü), 'isci' (baret+yelek), 'natir' (peştamal), 'polis', 'cocuk', 'hukumdar' (taç), '' (sade)
    ifade: normal / mutlu / saskin / kizgin / uzgun.  yurume: 0-1 adım animasyonu gücü.  kol: -1..1 kol kaldırma."""
    k = s; ph = math.sin(t * 9) * yurume
    P = lambda a, b: v.P(x + a * k, y + b * k); S_ = lambda l: max(1, int(v.S(l * k)))
    if tip == "cocuk": k *= .75
    # bacaklar
    for sx, sgn in ((-1, 1), (1, -1)):
        d.line([P(sx * 7, -40), P(sx * 7 + sgn * 10 * ph, 0)], fill=pantolon, width=S_(9))
        d.ellipse((*P(sx * 7 + sgn * 10 * ph - 7, -4), *P(sx * 7 + sgn * 10 * ph + 7, 3)), fill=(40, 34, 30))
    # gövde
    if tip == "natir":
        d.rounded_rectangle((*P(-15, -86), *P(15, -44)), radius=S_(8), fill=SKIN)
        d.rectangle((*P(-17, -50), *P(17, -30)), fill=(200, 50, 50))
        for yy in (-46, -38): d.line([P(-17, yy), P(17, yy)], fill=(255, 255, 255), width=S_(3))
    else:
        d.rounded_rectangle((*P(-16, -88), *P(16, -40)), radius=S_(8), fill=govde)
        if tip in ("amca", "isci"):
            yc = (60, 60, 64) if tip == "amca" else (250, 150, 30)
            d.polygon([P(-16, -86), P(-4, -86), P(-6, -42), P(-16, -42)], fill=yc); d.polygon([P(16, -86), P(4, -86), P(6, -42), P(16, -42)], fill=yc)
        if tip == "polis": d.rectangle((*P(-16, -60), *P(16, -54)), fill=(240, 240, 240))
    # kollar
    for sx in (-1, 1):
        lift = kol if sx == 1 else kol * .3
        d.line([P(sx * 16, -84), P(sx * 26, -64 - 34 * lift), P(sx * 24 + sx * 6 * lift, -46 - 50 * lift)], fill=govde if tip != "natir" else SKIN, width=S_(8), joint="curve")
        d.ellipse((*P(sx * 24 + sx * 6 * lift - 5, -50 - 50 * lift), *P(sx * 24 + sx * 6 * lift + 5, -40 - 50 * lift)), fill=SKIN)
    # baş
    hx, hy = 0, -106
    if tip == "teyze":
        d.ellipse((*P(hx - 20, hy - 23), *P(hx + 20, hy + 22)), fill=(150, 60, 110)); d.polygon([P(-20, hy + 4), P(20, hy + 4), P(24, hy + 30), P(-24, hy + 30)], fill=(150, 60, 110))
        d.ellipse((*P(hx - 12, hy - 14), *P(hx + 12, hy + 15)), fill=SKIN)
    else: d.ellipse((*P(hx - 15, hy - 17), *P(hx + 15, hy + 17)), fill=SKIN)
    # gözler + kaşlar + ağız
    ey = hy - 3; er = 2.6 if ifade != "saskin" else 4
    for sx in (-1, 1):
        d.ellipse((*P(sx * 6 - er, ey - er), *P(sx * 6 + er, ey + er)), fill=(30, 26, 24))
        if ifade == "kizgin": d.line([P(sx * 2, ey - 6), P(sx * 10, ey - 9)], fill=(40, 30, 26), width=S_(2))
        elif ifade == "uzgun": d.line([P(sx * 2, ey - 9), P(sx * 10, ey - 6)], fill=(40, 30, 26), width=S_(2))
        else: d.line([P(sx * 3, ey - 8), P(sx * 9, ey - 8)], fill=(40, 30, 26), width=S_(2))
    my = hy + 9
    if ifade == "mutlu": d.chord((*P(-6, my - 5), *P(6, my + 5)), 0, 180, fill=(120, 30, 30))
    elif ifade == "saskin": d.ellipse((*P(-3, my - 3), *P(3, my + 4)), fill=(90, 30, 30))
    elif ifade == "uzgun": d.arc((*P(-6, my), *P(6, my + 8)), 200, 340, fill=(90, 30, 30), width=S_(2))
    else: d.line([P(-5, my), P(5, my)], fill=(90, 40, 40), width=S_(2))
    if tip == "amca":
        d.line([P(-7, my - 3), P(7, my - 3)], fill=(90, 90, 90), width=S_(4))                                # bıyık
        d.chord((*P(hx - 17, hy - 24), *P(hx + 17, hy - 2)), 180, 360, fill=(80, 80, 86)); d.rectangle((*P(-4, hy - 13), *P(22, hy - 9)), fill=(80, 80, 86))   # kasket
    elif tip == "isci": d.chord((*P(hx - 18, hy - 28), *P(hx + 18, hy - 2)), 180, 360, fill=(250, 200, 30)); d.rectangle((*P(-20, hy - 15), *P(20, hy - 11)), fill=(250, 200, 30))
    elif tip == "polis": d.rectangle((*P(-15, hy - 22), *P(15, hy - 12)), fill=(30, 50, 110)); d.rectangle((*P(-4, hy - 14), *P(20, hy - 10)), fill=(20, 20, 20))
    elif tip == "hukumdar": d.polygon([P(-12, hy - 15), P(-12, hy - 28), P(-6, hy - 20), P(0, hy - 30), P(6, hy - 20), P(12, hy - 28), P(12, hy - 15)], fill=(240, 190, 50))
    elif tip == "": d.chord((*P(hx - 15, hy - 19), *P(hx + 15, hy - 2)), 180, 360, fill=(60, 44, 32))

def emote(img, v, x, y, simge="?", a=1., col=YEL, size=60):
    """karakterin başı üstünde '?' '!' '💡' benzeri işaret (zıplayarak belirir)"""
    if a <= .01: return
    p = v.P(x, y); stamp_text(img, simge, p, FA, size, fill=col, alpha=a, scale=.6 + .4 * back(a))

def yakin_yuz(img, ifade="saskin", t=0., a=1., ten=SKIN):
    """komik süper yakın plan: ekranı dolduran yüz (iri gözler). Kısa ara çekim (0,5–1 sn) için."""
    if a <= .01: return
    lay = Image.new("RGBA", img.size, ten + (int(255 * a),)); d = ImageDraw.Draw(lay)
    cx, cy = W / 2, H * .42; r = W * .2; jit = math.sin(t * 30) * W * .004
    for sx in (-1, 1):
        ex = cx + sx * W * .2 + jit
        d.ellipse((ex - r, cy - r * .9, ex + r, cy + r * .9), fill=(255, 255, 255, int(255 * a)), outline=(40, 30, 26, int(255 * a)), width=int(W * .01))
        pr = r * (.45 if ifade == "saskin" else .32)
        d.ellipse((ex - pr, cy - pr, ex + pr, cy + pr), fill=(40, 30, 26, int(255 * a)))
        by = cy - r * (1.25 if ifade == "saskin" else 1.05)
        d.line([(ex - r * .9, by + (r * .3 * sx if ifade == "kizgin" else 0)), (ex + r * .9, by - (r * .3 * sx if ifade == "kizgin" else 0))], fill=(60, 40, 30, int(255 * a)), width=int(W * .02))
    my = H * .66
    if ifade == "saskin": d.ellipse((cx - W * .08, my - W * .1, cx + W * .08, my + W * .1), fill=(110, 30, 30, int(255 * a)))
    else: d.chord((cx - W * .18, my - W * .12, cx + W * .18, my + W * .12), 0, 180, fill=(110, 30, 30, int(255 * a)))
    img.alpha_composite(lay)

def kesit_ac(img, v, x0, x1, y_zemin, derinlik, p, alt_ciz=None):
    """zemini yarıp altını gösterme geçişi: p 0→1 zemin iki yana açılır, alt_ciz(d, v) altta çizilir"""
    if p <= 0: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    h = derinlik * smooth(p)
    d.rectangle((*v.P(x0, y_zemin), *v.P(x1, y_zemin + h)), fill=(70, 48, 36, 255))
    if alt_ciz: alt_ciz(d, v)
    d.rectangle((*v.P(x0, y_zemin - 6), *v.P(x1, y_zemin + 2)), fill=(200, 140, 60, int(255 * min(1, p * 3))))
    img.alpha_composite(lay)
