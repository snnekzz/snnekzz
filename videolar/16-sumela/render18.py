"""Video 16: Sümela Manastırı nasıl yapıldı – önden uçurum görünümü (2D), tek dünya, kamera hareketli."""
import json, math, random, re, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render as R
from render import stamp_text, font, FA, F9, W, H, SS, OW, OH, FPS, TOTAL, st, en, tr_up, prog
import brand
import sum_tex as TX
_orig_rect = ImageDraw.ImageDraw.rectangle
def _safe_rect(self, xy, *a, **k):
    if len(xy) == 4: x0, y0, x1, y1 = xy
    else: (x0, y0), (x1, y1) = xy
    return _orig_rect(self, (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)), *a, **k)
ImageDraw.ImageDraw.rectangle = _safe_rect

WHITE = (255, 255, 255); BLACK = (12, 12, 16); YEL = (255, 210, 63); RED = (228, 50, 50); GREEN = (40, 140, 95); BLUE = (40, 110, 200)
WATER = (110, 200, 240); ROCK_L = (200, 180, 150); WOOD = (138, 90, 50); WOOD_L = (205, 140, 80); STONE = (226, 212, 184); STONE_D = (150, 134, 110)
ROOF = (150, 70, 52); BIG = (236, 228, 208); STEEL = (180, 196, 210); GOLD = (230, 180, 60); CAVE = (24, 20, 18)
FC = "caveat.ttf"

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

# ---------- zamanlar ----------
T_TARLA = cue("hook", "tarla"); T_YOK = cue("hook", "yok"); T_UCUR = cue("hook", "uçurumun"); T_300 = cue("hook", "300", "metre"); T_TEB = cue("hook", "tebrikler")
T_MAG = cue("cave", "doğal", "mağara"); T_GEN = cue("cave", "genişletiliyor"); T_KIL = cue("cave", "kiliseye"); T_DUV = cue("cave", "duvar"); T_KIRA = cue("cave", "kira")
T_COZ1 = cue("cells", "çözüm"); T_UYKU = cue("cells", "uykuda")
T_ALEX = cue("alexios", "trabzon"); T_YAP = cue("alexios", "yeniden")
T_SU = cue("water", "çeşme"); T_KEM = cue("water", "kemerli", "yaslanmış"); T_MUS = cue("water", "yoksa")
T_BIG = cue("big", "balkonlu"); T_PANS = cue("big", "pansiyon")
T_MUB = cue("icon", "mübadelesiyle", "nüfus"); T_SAK = cue("icon", "saklıyorlar"); T_DON = cue("icon", "dönüp", "geri"); T_YUN = cue("icon", "yunanistan")
T_KAYA = cue("rock", "düşüyor"); T_2015 = cue("rock", "2015"); T_360 = cue("rock", "360", "tonluk"); T_KAZ = cue("rock", "kazıklar"); T_EMN = cue("rock", "emniyet")
T_SAP = cue("chapel", "şapel"); T_GEC = cue("chapel", "geçit")
T_HER = cue("end", "yüzyıl"); T_MAG2 = cue("end", "mağarayla")

# ---------- kamera ----------
K = [(0, 0, -90, 1.05), (T_TARLA - .1, 0, -90, 1.05), (T_TARLA + .6, -200, 380, 1.0), (T_UCUR, -200, 380, 1.0), (T_UCUR + 1.4, -80, 120, .62),
     (en("hook"), -80, 120, .62), (st("cave") + 1.0, 30, -100, 1.6), (en("cave"), 30, -100, 1.7), (st("cells") + .8, 120, -110, 1.35),
     (en("cells"), 140, -110, 1.45), (st("alexios") + 1, 20, -110, 1.15), (en("alexios"), 20, -110, 1.1), (st("water") + 1.2, -280, -60, .95),
     (en("water"), -300, -60, .95), (st("big") + .8, -80, -110, 1.1), (en("big"), -80, -120, 1.15), (st("icon") + 1, -150, -40, .95),
     (en("icon"), -200, -40, .9), (st("rock") + 1.0, 0, -320, .85), (en("rock") - 2, 20, -330, .95), (en("rock"), 0, -400, .8),
     (st("chapel") + 1, 60, -560, 1.0), (en("chapel"), 60, -480, .95), (T_HER + .3, -60, -150, .78), (TOTAL - .6, 0, -90, 1.05), (TOTAL + 1, 0, -90, 1.05)]
def cam(t):
    for a, b in zip(K[:-1], K[1:]):
        if a[0] <= t <= b[0]:
            p = smooth((t - a[0]) / max(.01, b[0] - a[0]))
            return lerp(a[1], b[1], p), lerp(a[2], b[2], p), math.exp(lerp(math.log(a[3]), math.log(b[3]), p))
    return 0, -90, 1.05
class V:
    def __init__(s, t): s.cx, s.cy, s.z = cam(t)
    def P(s, x, y): return ((540 + (x - s.cx) * s.z) * SS, (1000 + (y - s.cy) * s.z) * SS)
    def S(s, l): return l * s.z * SS

TEX = Image.open("sum_tex.png")
def bg(v):
    x0 = (v.cx - 540 / v.z - TX.X0) * TX.PX; x1 = (v.cx + 540 / v.z - TX.X0) * TX.PX
    y0 = (v.cy - 1000 / v.z - TX.Y0) * TX.PX; y1 = (v.cy + 920 / v.z - TX.Y0) * TX.PX
    return TEX.transform((W, H), Image.EXTENT, (x0, y0, x1, y1), Image.BILINEAR).convert("RGBA")

# ---------- yapılar (dünya koordinatı; çıkıntı tabanı y=0) ----------
def _r(d, v, x0, y0, x1, y1, fill, outline=None, w=2):
    d.rectangle((*v.P(x0, y0), *v.P(x1, y1)), fill=fill, outline=outline, width=int(max(1, v.S(w))) if outline else 0)
def _arch_win(d, v, x, y, w=14, h=28, col=(46, 40, 38)):
    d.rectangle((*v.P(x - w / 2, y - h + w / 2), *v.P(x + w / 2, y)), fill=col)
    d.pieslice((*v.P(x - w / 2, y - h), *v.P(x + w / 2, y - h + w)), 180, 360, fill=col)

def ledge(d, v):
    d.polygon([v.P(-420, 0), v.P(330, 0), v.P(300, 40), v.P(-380, 46)], fill=(108, 96, 82))

def cave(d, v, grow=1.):
    w = lerp(150, 330, grow); h = lerp(130, 270, grow)
    d.ellipse((*v.P(40 - w / 2, -h), *v.P(40 + w / 2, h * .25)), fill=CAVE)
    d.rectangle((*v.P(40 - w / 2 - 4, 0), *v.P(40 + w / 2 + 4, 60)), fill=(108, 96, 82))

def church(d, v, a):
    if a <= 0: return
    k = back(a)
    x0, x1 = 40 - 70 * k, 40 + 70 * k
    _r(d, v, x0, -130 * k, x1, 0, (196, 170, 130), (90, 70, 50))
    for i, c in enumerate(((180, 60, 50), (40, 80, 150), (200, 160, 60))):      # fresk renk lekeleri
        xx = lerp(x0 + 18, x1 - 18, i / 2)
        d.ellipse((*v.P(xx - 14 * k, -100 * k), *v.P(xx + 14 * k, -60 * k)), fill=c)
    d.line([v.P(40, -150 * k), v.P(40, -128 * k)], fill=GOLD, width=int(v.S(4))); d.line([v.P(32, -142 * k), v.P(48, -142 * k)], fill=GOLD, width=int(v.S(4)))

CELLS = [(-190, -150, 0), (-150, -90, 1), (210, -170, 2), (250, -100, 3), (190, -40, 4), (-120, -210, 5)]
def wood_cells(d, v, t, a):
    if a <= 0: return
    for x, y, i in CELLS:
        sw = 3 * math.sin(t * 2.2 + i) + (14 * math.sin(t * 9) * vis(t, T_UYKU, T_UYKU + 1.3, .2, .3) if i == 3 else 0)
        k = back(clamp01(a * 1.6 - i * .12))
        if k <= 0: continue
        w, h = 70 * k, 56 * k
        side = 1 if x > 40 else -1
        anchor = (x + side * 40, y)
        d.line([v.P(*anchor), v.P(x + sw * .4, y - h / 2)], fill=(70, 46, 26), width=int(v.S(4)))       # kayaya bağlantı kirişi
        d.line([v.P(x - w / 2, y + h / 2), v.P(x + side * 50, y + h / 2 + 50)], fill=(70, 46, 26), width=int(v.S(4)))
        pts = [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)]
        c, s_ = math.cos(math.radians(sw)), math.sin(math.radians(sw))
        rp = [v.P(x + (px - x) * c - (py - y) * s_, y + (px - x) * s_ + (py - y) * c) for px, py in pts]
        d.polygon(rp, fill=WOOD, outline=(70, 46, 26))
        for f in (.33, .66):
            px = x - w / 2 + w * f; d.line([v.P(px, y - h / 2), v.P(px, y + h / 2)], fill=(100, 66, 36), width=int(max(1, v.S(2))))
        d.polygon([v.P(x - w / 2 - 6, y - h / 2), v.P(x, y - h / 2 - 22 * k), v.P(x + w / 2 + 6, y - h / 2)], fill=(110, 70, 40))

def stone_complex(d, v, p=1., dim=0.):
    def col(c): return tuple(int(lerp(ch, ch * .55, dim)) for ch in c)
    blocks = [(-160, -150, -40, 0, 3), (-40, -200, 120, 0, 4), (120, -240, 270, 0, 4), (270, -150, 330, 0, 2)]
    for i, (x0, y0, x1, y1, fl) in enumerate(blocks):
        q = smooth(p * 1.8 - i * .25)
        if q <= 0: continue
        top = lerp(y1, y0, q)
        _r(d, v, x0, top, x1, y1, col(STONE), col(STONE_D))
        if q > .98:
            d.polygon([v.P(x0 - 8, y0), v.P((x0 + x1) / 2, y0 - 34), v.P(x1 + 8, y0)], fill=col(ROOF))
            for f in range(fl):
                yy = y1 - 14 - f * (y1 - y0) / fl
                for xx in np.arange(x0 + 18, x1 - 8, 28): _arch_win(d, v, xx, yy, 12, 26, col((60, 52, 48)))

def big_building(d, v, p, dim=0.):
    if p <= 0: return
    def col(c): return tuple(int(lerp(ch, ch * .55, dim)) for ch in c)
    x0, x1, y0, y1 = -330, -20, -330, 30
    top = lerp(y1, y0, smooth(p))
    _r(d, v, x0, top, x1, y1, col(BIG), col(STONE_D))
    if p > .98:
        d.polygon([v.P(x0 - 10, y0), v.P(x1 + 10, y0), v.P(x1 - 20, y0 - 40), v.P(x0 + 20, y0 - 40)], fill=col(ROOF))
        for f in range(5):
            yy = y1 - 18 - f * 70
            for xx in range(x0 + 22, x1 - 10, 32): _arch_win(d, v, xx, yy - 10, 14, 30, col((58, 50, 46)))
            _r(d, v, x0 - 14, yy, x1 + 14, yy + 6, col(WOOD))                         # balkon
            for xx in range(x0 - 10, x1 + 14, 16): d.line([v.P(xx, yy), v.P(xx, yy - 16)], fill=col(WOOD), width=int(max(1, v.S(2))))
            d.line([v.P(x0 - 14, yy - 16), v.P(x1 + 14, yy - 16)], fill=col(WOOD), width=int(max(1, v.S(2))))

AQ_X = list(range(-860, -330, 66))
def aqueduct(d, v, p, t, flow=0.):
    if p <= 0: return
    n = len(AQ_X)
    deck = -20
    for i, x in enumerate(AQ_X):
        q = smooth(p * (n + 2) / 2 - (n - 1 - i) * .5)       # sağdan sola (manastırdan dağa) çizilir
        if q <= 0: continue
        base = 60 + (-330 - x) * .45
        hgt = (base - deck) * q
        d.rectangle((*v.P(x, base - hgt), *v.P(x + 66, base)), fill=(170, 150, 120), outline=(110, 94, 72), width=int(max(1, v.S(2))))
        if q > .95:
            d.chord((*v.P(x + 12, deck + 30), *v.P(x + 54, base + 60)), 180, 360, fill=(90, 80, 68))
            d.rectangle((*v.P(x + 12, (deck + 30 + base + 60) / 2), *v.P(x + 54, base)), fill=(90, 80, 68))
    if p > .99:
        _r(d, v, AQ_X[0], deck - 14, -330, deck, (150, 132, 104))
        if flow > 0:
            for k in range(14):
                xx = AQ_X[0] + ((t * 160 + k * 38) % (-330 - AQ_X[0]))
                d.line([v.P(xx, deck - 7), v.P(xx + 22, deck - 7)], fill=A(WATER, flow), width=int(v.S(7)))

def monk(d, v, x, y, s=1., col=(30, 26, 24)):
    d.ellipse((*v.P(x - 9 * s, y - 62 * s), *v.P(x + 9 * s, y - 44 * s)), fill=col)
    d.polygon([v.P(x - 16 * s, y), v.P(x - 9 * s, y - 44 * s), v.P(x + 9 * s, y - 44 * s), v.P(x + 16 * s, y)], fill=col)

def icon_box(d, v, x, y, s=1.):
    d.rectangle((*v.P(x - 18 * s, y - 50 * s), *v.P(x + 18 * s, y)), fill=GOLD, outline=(150, 100, 20), width=int(v.S(3)))
    d.ellipse((*v.P(x - 10 * s, y - 42 * s), *v.P(x + 10 * s, y - 22 * s)), fill=(255, 236, 160))
    d.rectangle((*v.P(x - 10 * s, y - 22 * s), *v.P(x + 10 * s, y - 6 * s)), fill=(40, 70, 140))

BLOCK = [(-80, -600), (90, -640), (160, -560), (120, -470), (-40, -470), (-120, -530)]   # 360 tonluk kaya
def rock_block(d, v, a, net=0., piles=0.):
    if a <= 0: return
    d.polygon([v.P(*p) for p in BLOCK], fill=(150, 136, 118), outline=(90, 80, 68))
    if piles > 0:
        for k, (x, y) in enumerate(((-60, -520), (20, -560), (100, -530), (40, -490))):
            l = 160 * smooth(piles * 1.4 - k * .12)
            d.line([v.P(x, y), v.P(x + l * .7, y + l * .7)], fill=STEEL, width=int(v.S(6)))
            d.ellipse((*v.P(x - 8, y - 8), *v.P(x + 8, y + 8)), fill=STEEL)
    if net > 0:
        n = smooth(net)
        for k in range(-8, 9):
            x = 40 + k * 30
            d.line([v.P(x - 260 * n * .0, -650), v.P(x, -650 + 200 * n)], fill=A(STEEL, n), width=int(max(1, v.S(2))))
            y = -650 + (k + 8) * 12 * n
            d.line([v.P(-150, y), v.P(200, y)], fill=A(STEEL, n), width=int(max(1, v.S(2))))

# ---------- etiket / rozet / altyazı ----------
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
BADGES = [(0, "Sümela Manastırı", RED), (st("cave"), "1. sorun: zemin", RED), (T_MAG - .1, "Çözüm: mağara", GREEN), (st("cells"), "2. sorun: yatak", RED),
          (T_COZ1, "Çözüm: ahşap hücre", GREEN), (st("alexios"), "14. yüzyıl", BLUE), (st("water"), "3. sorun: su", RED), (T_KEM - .2, "Çözüm: su kemeri", GREEN),
          (st("big"), "19. yüzyıl", BLUE), (st("icon"), "1923", BLUE), (st("rock"), "Asıl düşman: kaya", RED), (T_2015 - .1, "2015", BLUE),
          (st("chapel"), "Sürpriz", (150, 90, 200)), (st("end"), "Sümela Manastırı", RED)]
def badges(img, t):
    cur = None
    for i, (t0, _, _) in enumerate(BADGES):
        if t >= t0: cur = i
    if cur is not None: badge(img, BADGES[cur][1], BADGES[cur][2], clamp01((t - BADGES[cur][0]) / .25))

ENT = {}
for k in ("uçurumun", "uçurumda", "uçuruma", "uçurumun", "kayada", "kayaya", "kayalar", "kaya", "dağa", "kayalığın"): ENT[k] = ROCK_L
for k in ("mağara", "mağarayla", "kiliseye"): ENT[k] = (230, 200, 150)
for k in ("ahşap", "hücreler", "hücrelerin", "balkonlu"): ENT[k] = WOOD_L
for k in ("su", "suyu", "çeşme", "kemeri", "kemerli", "kemer", "musluk"): ENT[k] = WATER
for k in ("sorun", "düşman", "düşüyor", "kapatılıyor"): ENT[k] = RED
for k in ("bedava", "pansiyon", "tebrikler", "yok"): ENT[k] = YEL
for k in ("ikonlarını", "ikonu", "ikon"): ENT[k] = GOLD
for k in ("çelik", "kazıklar", "ağla", "emniyet"): ENT[k] = STEEL
for k in ("şapel", "geçit", "gizli", "sürpriz"): ENT[k] = (200, 150, 255)
for k in ("aleksios", "imparatoru"): ENT[k] = (200, 170, 255)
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

# ---------- kare ----------
def frame(t):
    v = V(t); img = bg(v); d = ImageDraw.Draw(img)
    final_a = 1 - clamp01((t - (T_UCUR - .3)) / .5)                 # kanca: bitmiş manastır görünür, sonra silinir
    if t > T_HER - .2: final_a = 1
    ledge(d, v)
    cave(d, v, smooth((t - T_GEN) / 1.2) if final_a < 1 else 1)
    cave_glow = vis(t, T_MAG - .1, T_GEN + .2, .3, .3)
    if cave_glow > 0: glow(img, v.P(40, -110), v.S(220), YEL, cave_glow * .5); d = ImageDraw.Draw(img)
    church(d, v, max(final_a, clamp01((t - T_KIL) / .5)))
    dim = vis(t, T_MUB + .3, T_YUN + .3, .6, .8) * .8
    stone_p = smooth((t - T_YAP + .2) / 2.0) if t >= T_YAP - .2 else 0
    if final_a > 0 and t < T_UCUR + .5: stone_p = 1
    wood_a = clamp01((t - T_COZ1) / 1.2) * (1 - smooth((t - T_YAP) / 1.0))
    if stone_p > 0 or final_a > 0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); stone_complex(ImageDraw.Draw(lay), v, stone_p if final_a < 1 else 1, dim)
        aa = max(final_a, 1. if t >= T_YAP - .2 else 0.)
        if aa < 1: lay.putalpha(lay.getchannel("A").point(lambda q: int(q * aa)))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
    wood_cells(d, v, t, wood_a)
    aq_p = 1. if (final_a > 0 or t > T_KEM + 3) else smooth((t - T_KEM) / 2.6)
    flow = vis(t, T_KEM + 2.4, en("water") + 1, .4, .5) + (final_a if t < T_UCUR else 0)
    if aq_p > 0 and (t >= T_KEM or final_a > 0):
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); aqueduct(ImageDraw.Draw(lay), v, aq_p, t, flow)
        if final_a < 1 and t < T_KEM: lay.putalpha(lay.getchannel("A").point(lambda q: int(q * final_a)))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
    big_p = 1. if final_a > 0 else smooth((t - T_BIG) / 1.6)
    if big_p > 0 and (t >= T_BIG or final_a > 0):
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); big_building(ImageDraw.Draw(lay), v, big_p, dim)
        if final_a < 1 and t < T_BIG: lay.putalpha(lay.getchannel("A").point(lambda q: int(q * final_a)))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
    # pansiyon tabelası
    pa = vis(t, T_PANS - .1, en("big") + .3, .25, .3)
    if pa > 0:
        p = v.P(-20, -200); d.line([p, v.P(60, -200)], fill=(70, 46, 26), width=int(v.S(4)))
        sign(img, "PANSİYON ★★★", p[0] / SS + 150, p[1] / SS + 40, pa, YEL, 40)
        d = ImageDraw.Draw(img)
    # kanca: tarla
    ta = vis(t, T_TARLA - .1, T_UCUR - .1, .3, .3)
    if ta > 0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.polygon([v.P(-560, 560), v.P(160, 560), v.P(260, 640), v.P(-660, 640)], fill=(150, 190, 80, int(255 * ta)))
        for k in range(8): dl.line([v.P(-600 + k * 110, 640), v.P(-520 + k * 90, 560)], fill=(120, 160, 60, int(255 * ta)), width=int(v.S(4)))
        xa = vis(t, T_YOK - .05, T_UCUR - .1, .15, .3)
        if xa > 0:
            c = v.P(-200, 600); r = v.S(150)
            dl.line([(c[0] - r, c[1] - r * .6), (c[0] + r, c[1] + r * .6)], fill=A(RED, xa), width=int(v.S(22)))
            dl.line([(c[0] - r, c[1] + r * .6), (c[0] + r, c[1] - r * .6)], fill=A(RED, xa), width=int(v.S(22)))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        sign(img, "DÜZ TARLA", 540, 1240, ta, (150, 210, 90), 44)
    # 300 m ölçü oku
    ma = vis(t, T_300 - .2, en("hook") + .4, .4, .4)
    if ma > 0:
        g = smooth((t - T_300 + .2) / .8)
        p0 = v.P(-520, 560); p1 = v.P(-520, lerp(560, 0, g))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.line([p0, p1], fill=A(YEL, ma), width=int(v.S(8)))
        for p in (p0, p1): dl.line([(p[0] - v.S(30), p[1]), (p[0] + v.S(30), p[1])], fill=A(YEL, ma), width=int(v.S(8)))
        img.alpha_composite(lay)
        stamp_text(img, "300 m", (p0[0] + v.S(150), (p0[1] + p1[1]) / 2), FA, 110, fill=YEL, alpha=ma * g)
        d = ImageDraw.Draw(img)
    confetti(img, t, T_TEB, vis(t, T_TEB, en("hook") + .2, .1, .4))
    hand(img, "Tebrikler!", 540, 760, 120, vis(t, T_TEB, en("hook") + .2, .2, .3), YEL, -6)
    # mağara yazıları
    label(img, v, "Doğal mağara", (40, -60), (800, 1360), (230, 200, 150), vis(t, T_MAG, T_KIL - .1, .3, .3))
    label(img, v, "Kaya kilisesi", (40, -100), (800, 1360), (230, 200, 150), vis(t, T_KIL + .1, T_DUV - .1, .3, .3))
    for k, (txt, tt) in enumerate((("DUVAR: BEDAVA", T_DUV), ("TAVAN: BEDAVA", T_DUV + .9), ("KİRA: YOK", T_KIRA))):
        sign(img, txt, 540, 1250 + k * 110, vis(t, tt, en("cave") + .2, .2, .3), YEL, 46)
    # hücreler
    label(img, v, "Kayaya tutturulmuş ahşap hücre", (250, -100), (560, 1450), WOOD_L, vis(t, T_COZ1 + .6, T_UYKU - .1, .3, .3))
    za = vis(t, st("cells") + .5, en("cells"), .3, .3)
    if za > 0 and wood_a > .5:
        for k in range(3):
            u = ((t * .7 + k / 3) % 1.0); p = v.P(250 + u * 60, -140 - u * 90)
            stamp_text(img, "z", p, FA, 40 + 30 * u, fill=WHITE, alpha=za * (1 - u))
    hand(img, "Dikkat!", 760, 1150, 100, vis(t, T_UYKU, en("cells"), .2, .3), RED, 8)
    # Aleksios
    label(img, v, "III. Aleksios: taş yapılar", (50, -180), (540, 1400), STONE, vis(t, T_YAP + .6, en("alexios"), .3, .3))
    # su
    label(img, v, "Su kemeri", (-600, -40), (360, 1350), WATER, vis(t, T_KEM + .8, en("water"), .3, .3))
    hand(img, "Musluk yoksa, kemer var.", 540, 1560, 84, vis(t, T_MUS - .2, en("water") + .2, .3, .3), WATER, -4)
    if T_SU <= t < T_KEM:
        stamp_text(img, "ÇEŞME: YOK", (W / 2, 1300 * SS), FA, 110, fill=RED, alpha=vis(t, T_SU, T_KEM - .2, .2, .2))
    # büyük bina
    label(img, v, "Keşiş hücreleri + misafir odaları", (-180, -150), (540, 1420), BIG, vis(t, T_BIG + 1.6, T_PANS - .2, .3, .3))
    # ikon / mübadele
    if st("icon") <= t <= en("icon") + .5:
        ia = vis(t, st("icon"), en("icon"), .3, .4)
        for k in range(4):                                                     # keşişler ayrılıyor
            u = clamp01((t - T_MUB - k * .3) / 3.0)
            if 0 < u < 1: monk(d, v, lerp(-40 + k * 40, -760, u), 40, 1.1)
        hole = (-420, 44)
        sa = clamp01((t - T_SAK) / .8)
        if t < T_DON:
            if sa < 1: icon_box(d, v, hole[0], hole[1] - 60 * (1 - sa), 1.2)
            if sa > 0: d.ellipse((*v.P(hole[0] - 40, hole[1] - 6), *v.P(hole[0] + 40, hole[1] + 10)), fill=(70, 56, 40))
        else:
            u = clamp01((t - T_DON) / 1.0); w2 = clamp01((t - T_DON - 1.2) / 2.0)
            monk(d, v, lerp(-760, hole[0] + 30, sout(u)) - w2 * 400, 40, 1.1)
            if u >= 1: icon_box(d, v, hole[0] - w2 * 400, hole[1] - 20, 1.2)
        label(img, v, "Saklanan ikon", (hole[0], 0), (330, 1450), GOLD, vis(t, T_SAK + .3, T_DON - .2, .3, .3))
        if t >= T_YUN - .2:
            sign(img, "← YUNANİSTAN", 300, 1300, vis(t, T_YUN - .2, en("icon") + .2, .25, .3), GOLD, 52)
    # kaya
    fr = vis(t, T_KAYA - .3, T_360, .3, .5)
    falling_rocks(img, v, t, fr); d = ImageDraw.Draw(img)
    if T_2015 <= t <= T_360:
        stamp_text(img, "KAPALI", (W / 2, 1250 * SS), FA, 170, fill=RED, alpha=vis(t, T_2015, T_360 - .2, .15, .3), rot=8, scale=.7 + .3 * back((t - T_2015) / .3))
    if t >= T_360 - .2 and t <= en("rock") + .5 or (t > T_HER and False):
        ra = vis(t, T_360 - .2, en("rock"), .3, .4)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        rock_block(ImageDraw.Draw(lay), v, 1, clamp01((t - T_KAZ - .4) / 1.4), clamp01((t - T_KAZ + .3) / 1.4))
        if ra < 1: lay.putalpha(lay.getchannel("A").point(lambda q: int(q * ra)))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        label(img, v, "360 ton kaya", (40, -640), (760, 600), RED, vis(t, T_360, T_KAZ - .1, .3, .3))
        label(img, v, "16 m çelik kazık + çelik ağ", (100, -530), (560, 600), STEEL, vis(t, T_KAZ + .4, en("rock"), .3, .3))
        hand(img, "Dağa emniyet kemeri!", 540, 1500, 96, vis(t, T_EMN - .1, en("rock") + .2, .3, .3), YEL, -5)
    # gizli şapel
    sa = vis(t, T_SAP - .3, en("chapel") + .3, .4, .4)
    if sa > 0:
        glow(img, v.P(60, -760), v.S(120), (200, 150, 255), sa * .6); d = ImageDraw.Draw(img)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rectangle((*v.P(30, -790), *v.P(90, -740)), fill=A((210, 190, 160), sa)); dl.polygon([v.P(24, -790), v.P(60, -820), v.P(96, -790)], fill=A(ROOF, sa))
        ga = vis(t, T_GEC - .1, en("chapel") + .3, .3, .4)
        if ga > 0:
            for k in range(14):
                y = lerp(-260, -740, k / 13)
                if (k + int(t * 6)) % 2: dl.ellipse((*v.P(110 - 7 + 10 * math.sin(k), y - 7), *v.P(110 + 7 + 10 * math.sin(k), y + 7)), fill=A((200, 150, 255), ga))
        img.alpha_composite(lay)
        label(img, v, "Bilinmeyen şapel", (60, -790), (760, 560), (200, 150, 255), sa)
        label(img, v, "Gizli geçit", (115, -500), (300, 1300), (200, 150, 255), vis(t, T_GEC, en("chapel") + .3, .3, .4))
    # final: katmanlar
    for k, (txt, anc, at, col) in enumerate((("Mağara kilisesi", (40, -60), (800, 1250), (230, 200, 150)), ("14. yy taş yapılar", (200, -200), (800, 1380), STONE),
                                              ("Su kemeri", (-640, -30), (300, 1330), WATER), ("19. yy bina", (-180, -250), (300, 1150), BIG))):
        label(img, v, txt, anc, at, col, vis(t, T_HER + .2 + k * .5, T_MAG2 - .3, .3, .3))
    # kanca başlığı (kapakla aynı)
    a = vis(t, 0, T_TARLA - .3, .01, .3)
    if a > 0:
        stamp_text(img, "UÇURUMA", (W / 2, 1260 * SS), FA, 130, fill=WHITE, alpha=a)
        stamp_text(img, "MANASTIR?", (W / 2, 1420 * SS), FA, 150, fill=YEL, alpha=a)
    badges(img, t)
    caption_top(img, t)
    brand.watermark(img, t, TOTAL)
    out = img.convert("RGB").resize((OW, OH), Image.LANCZOS)
    fade = 1 - prog(t, TOTAL - .4, .4)
    if fade < 1: out = Image.blend(Image.new("RGB", (OW, OH)), out, fade)
    return out

def render_chunk(i0, i1, outp):
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", outp], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    if sys.argv[1] == "still":
        for tt in sys.argv[2:]: frame(float(tt)).save(f"v_{float(tt):05.1f}.png")
    else:
        render_chunk(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
