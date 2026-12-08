"""Video 15: Kız Kulesi nasıl yapıldı – tek dünya, yandan kesit (2D), kamera hareketli."""
import json, math, random, re, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render as R
from render import stamp_text, font, FA, F9, W, H, SS, OW, OH, FPS, TOTAL, st, en, tr_up, prog
import brand

WHITE = (255, 255, 255); BLACK = (12, 12, 16); YEL = (255, 210, 63); RED = (228, 50, 50); GREEN = (40, 140, 95)
BLUE = (40, 110, 200); WATER_L = (120, 200, 230); ROCK = (104, 90, 76); ROCK_D = (64, 55, 46); ROCK_L = (196, 160, 128)
STONE = (156, 144, 124); STONE_D = (92, 84, 72); MORTAR = (205, 92, 64); WOOD = (150, 98, 54); WOOD_L = (205, 140, 80)
FIRE = (255, 120, 30); BYZ = (176, 160, 136); WHITE_ST = (226, 220, 206); LEAD = (112, 122, 130)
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

# ---------- kamera (dünya birimi = 1080 karede 1 px, z=1) ----------
# dünya: kaya merkezi x=0, su yüzeyi y=0 (aşağı +), deniz tabanı ~ +700
T_HORA = cue("mortar", "horasan", "porasan"); T_FIRE = cue("fire", "alev"); T_TAS = cue("rebuild", "taştan"); T_1832 = cue("rebuild", "mahmut") - .9
K = [(0, 0, 40, 1.0), (st("rock") - .2, 0, 60, 1.18), (en("rock"), 0, 60, 1.25), (st("customs") + 1.2, -90, 30, .88), (en("customs"), -60, 30, .9),
     (st("problem") + .8, 0, 40, 1.12), (en("problem"), 0, 60, 1.05), (st("rubble") + 1.0, 0, 150, .92), (en("rubble"), 0, 120, .95),
     (st("byz") + .6, 0, 20, 1.0), (st("mortar"), 0, 0, 1.0), (st("mortar") + 1.1, 40, -220, 3.2), (en("mortar"), 40, -220, 3.2),
     (st("wood") + .01, 0, -40, 1.15), (en("wood"), 0, -60, 1.25), (en("fire"), 0, -40, 1.1), (st("rebuild") + 1, 0, 20, 1.0),
     (en("rebuild"), 0, 20, 1.02), (st("layers") + .6, 0, 150, .9), (en("layers"), 0, 150, .9), (TOTAL - .5, 0, 40, 1.0), (TOTAL + 1, 0, 40, 1.0)]
def cam(t):
    for a, b in zip(K[:-1], K[1:]):
        if a[0] <= t <= b[0]:
            p = smooth((t - a[0]) / max(.01, b[0] - a[0]))
            z = math.exp(lerp(math.log(a[3]), math.log(b[3]), p))
            cx, cy = lerp(a[1], b[1], p), lerp(a[2], b[2], p)
            sh = 0
            if st("fire") <= t <= en("fire") + .3: sh = 6 * math.sin(t * 47) * vis(t, T_FIRE, en("fire"), .2, .3)
            return cx + sh, cy, z
    return 0, 40, 1.0
class V:
    def __init__(s, t):
        s.cx, s.cy, s.z = cam(t)
    def P(s, x, y): return ((540 + (x - s.cx) * s.z) * SS, (1000 + (y - s.cy) * s.z) * SS)
    def S(s, l): return l * s.z * SS

# ---------- sabit geometri ----------
ROCK_PTS = [(-190, 700), (-150, 420), (-120, 200), (-85, 40), (-60, -18), (-20, -42), (20, -38), (55, -20), (80, 30), (120, 220), (150, 430), (195, 700)]
random.seed(11)
CRACKS = [((random.uniform(-90, 90), random.uniform(40, 620)), random.uniform(-30, 30), random.uniform(20, 50)) for _ in range(16)]
# taş kalkan: alt katmandan üste doğru dökülme sırası
STONES = []
random.seed(7)
for i in range(560):
    side = random.choice((-1, 1)); x = side * random.uniform(70, 340)
    k = clamp01((abs(x) - 110) / 230)
    top = -14 + k * 300
    y = random.uniform(top, 700)
    if abs(x) < 120 and y < 250 + (abs(x) - 70) * 4: continue        # kayanın içine düşmesin
    r = random.uniform(13, 27); g = random.randint(-18, 18)
    STONES.append((x, y, r, (STONE[0] + g, STONE[1] + g, STONE[2] + g)))
STONES.sort(key=lambda s: -s[1])
PLAT = (-300, -14, 300, 22)       # düz zemin (x0, y0, x1, y1)

# ---------- zamanlar ----------
T_DIK = cue("hook", "dikerdin"); T_KAYA = cue("rock", "kaya"); T_GUM = cue("customs", "gümrük"); T_VERGI = cue("customs", "vergi")
T_KUCUK = cue("problem", "küçük"); T_BUYUK = cue("problem", "büyük"); T_DALGA = cue("problem", "dalgaları")
T_TEK = cue("rubble", "teknelerle"); T_KIRAR = cue("rubble", "kırar"); T_ZEMIN = cue("rubble", "zemin")
T_CURUT = cue("mortar", "çürütür"); T_KIREC = cue("mortar", "kireç"); T_ATES = cue("wood", "ateş"); T_AHSAP = cue("wood", "ahşap")
T_DAMAT = cue("rebuild", "damat"); T_LAY = st("layers"); T_2500 = cue("layers", "2500", "yılın") - .2
def rubble_frac(t): return smooth((t - T_TEK - .3) / max(1., T_KIRAR - T_TEK - .2))
def wave_amp(t):
    a = 9 + 18 * vis(t, T_DALGA - .2, en("problem"), .4, .6)
    a *= 1 - .45 * vis(t, T_KIRAR, en("rubble") + .5, .6, .6)
    return a

# ---------- arka plan ----------
SKY_T, SKY_B, SEA_T, SEA_B = np.array((12, 20, 42.)), np.array((76, 104, 140.)), np.array((38, 118, 150.)), np.array((5, 22, 38.))
def bg(v, t, fire=0.):
    ys = (np.arange(H) / SS - 1000) / v.z + v.cy          # dünya y
    sky = np.clip((ys + 1400) / 1400, 0, 1)[:, None]; sea = np.clip(ys / 750, 0, 1)[:, None]
    c_sky = SKY_T + (SKY_B - SKY_T) * sky
    if fire > 0: c_sky = c_sky + np.array((90, 20, -20.)) * fire * sky
    c_sea = SEA_T + (SEA_B - SEA_T) * sea
    col = np.where((ys < 0)[:, None], c_sky, c_sea)
    arr = np.repeat(np.clip(col, 0, 255).astype(np.uint8)[:, None, :], W, axis=1)
    img = Image.fromarray(arr, "RGB").convert("RGBA")
    d = ImageDraw.Draw(img)
    # karşı kıyı silueti (Avrupa yakası, uzakta)
    sil = [v.P(x, -40 - 30 * math.sin(x / 300) - 20 * math.sin(x / 90)) for x in range(-1600, 1601, 40)]
    d.polygon([v.P(-1600, 0)] + sil + [v.P(1600, 0)], fill=(30, 40, 62))
    for x in range(-1500, 1500, 260):     # minare/kubbe izlenimi
        bx, by = v.P(x, -70 - 30 * math.sin(x / 300))
        d.rectangle((bx - v.S(5), by - v.S(50), bx + v.S(5), by), fill=(30, 40, 62))
    # deniz tabanı
    floor = [v.P(x, 690 + 30 * math.sin(x / 140)) for x in range(-1600, 1601, 30)]
    d.polygon([v.P(-1600, 2000)] + floor + [v.P(1600, 2000)], fill=(36, 42, 38))
    return img

def current(img, v, t, a):
    if a <= 0: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, y in enumerate(range(90, 660, 120)):
        for k in range(-6, 7):
            x = ((k * 300 + (i % 2) * 150 + t * 140) % 3600) - 1800
            if abs(x) < 230 and y > 0: continue
            p0 = v.P(x, y); p1 = v.P(x + 110, y)
            d.line([p0, p1], fill=A(WATER_L, a * .8), width=int(v.S(6)))
            d.polygon([v.P(x + 130, y), v.P(x + 104, y - 13), v.P(x + 104, y + 13)], fill=A(WATER_L, a * .8))
    img.alpha_composite(lay)

def waves(d, v, t, amp):
    pts = [v.P(x, amp * math.sin(x / 40 + t * 3.2) + amp * .4 * math.sin(x / 17 - t * 5)) for x in range(-1700, 1701, 10)]
    d.line(pts, fill=(170, 222, 236), width=int(max(2, v.S(5))))

def rock(d, v):
    d.polygon([v.P(*p) for p in ROCK_PTS], fill=ROCK, outline=ROCK_D)
    for (x, y), dx, l in CRACKS:
        d.line([v.P(x, y), v.P(x + dx, y + l)], fill=ROCK_D, width=int(max(1, v.S(3))))

def rubble(d, v, t):
    f = rubble_frac(t)
    if f <= 0: return
    n = int(len(STONES) * f)
    for i, (x, y, r, c) in enumerate(STONES[:n + 12]):
        if i >= len(STONES): break
        ti = T_TEK + .3 + (i / len(STONES)) * max(1., T_KIRAR - T_TEK - .2)
        pf = clamp01((t - ti) / .45)
        if pf <= 0: continue
        yy = lerp(-10, y, pf * pf)
        p = v.P(x, yy); rr = v.S(r)
        d.ellipse((p[0] - rr, p[1] - rr * .8, p[0] + rr, p[1] + rr * .8), fill=c, outline=STONE_D)

def platform(d, v, a=1.):
    if a <= 0: return
    x0, y0, x1, y1 = PLAT
    w = (x1 - x0) * a
    d.rectangle((*v.P(-w / 2, y0), *v.P(w / 2, y1)), fill=(124, 114, 98), outline=STONE_D)
    for x in range(int(-w / 2), int(w / 2), 40):
        d.line([v.P(x, y0), v.P(x, y1)], fill=STONE_D, width=int(max(1, v.S(2))))

def boat(d, v, x, y, s=1., sail=False):
    hull = [v.P(x - 60 * s, y - 14 * s), v.P(x + 60 * s, y - 14 * s), v.P(x + 44 * s, y + 8 * s), v.P(x - 44 * s, y + 8 * s)]
    d.polygon(hull, fill=(110, 70, 40), outline=(60, 38, 20))
    if sail:
        d.line([v.P(x, y - 14 * s), v.P(x, y - 120 * s)], fill=(60, 38, 20), width=int(v.S(4)))
        d.polygon([v.P(x - 44 * s, y - 112 * s), v.P(x + 44 * s, y - 112 * s), v.P(x + 50 * s, y - 34 * s), v.P(x - 50 * s, y - 34 * s)], fill=(226, 214, 184))
        for k in range(-3, 4):
            d.line([v.P(x + k * 14 * s, y), v.P(x + k * 14 * s - 12 * s, y + 26 * s)], fill=(80, 50, 28), width=int(v.S(3)))

def hut(d, v, a, shake=0.):
    if a <= 0: return
    sc = back(a); dx = shake
    d.rectangle((*v.P(-38 * sc + dx, -42 - 56 * sc), *v.P(38 * sc + dx, -36)), fill=(170, 130, 86), outline=(90, 62, 36))
    d.polygon([v.P(-50 * sc + dx, -42 - 56 * sc), v.P(dx, -42 - 96 * sc), v.P(50 * sc + dx, -42 - 56 * sc)], fill=(150, 64, 44))

# ---------- kule ----------
def _rect(d, v, x0, y0, x1, y1, fill, outline=STONE_D, joints=None):
    d.rectangle((*v.P(x0, y0), *v.P(x1, y1)), fill=fill, outline=outline, width=int(max(1, v.S(2))))
    if joints:
        for y in range(int(y1) - 18, int(y0), -18):
            d.line([v.P(x0, y), v.P(x1, y)], fill=joints, width=int(max(1, v.S(1.6))))
def _win(d, v, x, y, w=12, h=26, col=(40, 46, 60)):
    d.rectangle((*v.P(x - w / 2, y - h + w / 2), *v.P(x + w / 2, y)), fill=col)
    d.pieslice((*v.P(x - w / 2, y - h), *v.P(x + w / 2, y - h + w)), 180, 360, fill=col)

def tower_byz(d, v, burnt=0.):
    """Bizans kule + kale duvarı (taş) – üst kısmı sonradan ahşap"""
    _rect(d, v, -270, -60, -60, -14, BYZ, joints=STONE_D); _rect(d, v, 70, -60, 270, -14, BYZ, joints=STONE_D)
    for x in range(-270, -60, 30): _rect(d, v, x, -76, x + 16, -60, BYZ)
    for x in range(70, 270, 30): _rect(d, v, x, -76, x + 16, -60, BYZ)
    _rect(d, v, -60, -260, 70, -14, BYZ, joints=STONE_D)
    for x in range(-60, 70, 26): _rect(d, v, x, -278, x + 14, -260, BYZ)
    for x in (-25, 35): _win(d, v, x, -180)

def tower_wood(d, v, a=1., burnt=0.):
    """Osmanlı dönemi ahşap üst kat + ahşap fener"""
    if a <= 0: return
    col = tuple(int(lerp(c, 40, burnt)) for c in WOOD); colL = tuple(int(lerp(c, 50, burnt)) for c in WOOD_L)
    h = 1 - smooth(1 - a)
    _rect(d, v, -50, -260 - 110 * h, 60, -260, col, outline=(70, 44, 22))
    for x in range(-40, 60, 18): d.line([v.P(x, -260 - 110 * h), v.P(x, -260)], fill=(90, 58, 30), width=int(max(1, v.S(2))))
    if h > .95:
        _rect(d, v, -26, -440, 36, -370, colL, outline=(70, 44, 22))
        d.polygon([v.P(-38, -440), v.P(5, -500), v.P(48, -440)], fill=col)

def tower_final(d, v, prog_h=1.):
    """bugünkü Kız Kulesi silueti (beyaz taş, kurşun kubbe, fener)"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    _rect(dl, v, -280, -150, -50, -14, WHITE_ST, joints=(200, 190, 172)); _rect(dl, v, 60, -120, 260, -14, WHITE_ST, joints=(200, 190, 172))
    dl.polygon([v.P(-292, -150), v.P(-165, -188), v.P(-38, -150)], fill=LEAD)
    dl.polygon([v.P(48, -120), v.P(160, -150), v.P(272, -120)], fill=LEAD)
    for x in (-240, -190, -140, -90): _win(dl, v, x, -40)
    for x in (100, 150, 200): _win(dl, v, x, -40)
    _rect(dl, v, -50, -330, 60, -14, WHITE_ST, joints=(200, 190, 172))
    for y in (-250, -170, -90): _win(dl, v, 5, y, 16, 34)
    _rect(dl, v, -62, -346, 72, -330, (210, 204, 190))
    _rect(dl, v, -30, -420, 40, -346, (232, 232, 236), outline=(120, 120, 126))
    for x in (-18, 5, 28): dl.line([v.P(x, -420), v.P(x, -346)], fill=(120, 120, 126), width=int(max(1, v.S(2))))
    dl.pieslice((*v.P(-40, -460), *v.P(50, -380)), 180, 360, fill=LEAD)
    dl.line([v.P(5, -460), v.P(5, -500)], fill=LEAD, width=int(max(1, v.S(4))))
    dl.polygon([v.P(5, -500), v.P(42, -490), v.P(5, -480)], fill=RED)
    if prog_h < 1:
        cut = v.P(0, -14 - 520 * prog_h)[1]
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, max(0, cut), W, H), fill=255)
        lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", (W, H), 0), m))
    return lay

def rising(layer_fn, v, p):
    """katman çizimini alttan yukarı büyüt"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer_fn(ImageDraw.Draw(lay), v)
    if p < 1:
        cut = v.P(0, -14 - 300 * p)[1]
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, max(0, cut), W, H), fill=255)
        lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", (W, H), 0), m))
    return lay

# ---------- etiketler ----------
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

def badge(img, txt, col, a, t0):
    if a <= .01: return
    f = font(FA, 60 * SS); txt = tr_up(txt); l, t_, r, b = f.getbbox(txt)
    sc = .85 + .15 * back((a if a < 1 else 1))
    w, h = r - l + 50 * SS, b - t_ + 34 * SS
    lay = Image.new("RGBA", (int(w) + 20, int(h) + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((10, 10, w + 10, h + 10), radius=14 * SS, fill=A(col, a))
    d.text((10 + w / 2, 10 + h / 2), txt, font=f, fill=A(WHITE, a), anchor="mm")
    img.alpha_composite(lay, (60 * SS, int(150 * SS)))

BADGES = [(0, "Kız Kulesi", RED), (st("customs") + .3, "MÖ 5. yüzyıl", BLUE), (st("problem"), "Sorun", RED), (st("rubble"), "Muhtemel çözüm", GREEN),
          (st("byz"), "12. yüzyıl", BLUE), (st("mortar"), "Yeni sorun", RED), (T_HORA - .1, "Muhtemel çözüm", GREEN), (st("wood"), "Ahşap fener", WOOD),
          (T_FIRE - .3, "1721", RED), (st("rebuild") + .2, "Taş kule", GREEN), (T_1832, "1832", BLUE), (T_LAY, "2.500 yıl", (150, 110, 40)), (st("end"), "Kız Kulesi", RED)]
def badges(img, t):
    cur = None
    for i, (t0, txt, col) in enumerate(BADGES):
        if t >= t0: cur = i
    if cur is None: return
    t0 = BADGES[cur][0]; a = clamp01((t - t0) / .25)
    badge(img, BADGES[cur][1], BADGES[cur][2], a, t0)

# ---------- altyazı ----------
ENT = {}
for k in ("kule", "kuleyi", "kulenin", "kulesi"): ENT[k] = WHITE_ST
for k in ("kaya", "kayanın", "kayayı", "kayayla"): ENT[k] = ROCK_L
for k in ("boğazın", "akıntının", "akıntı", "denizin", "sudan", "dalgaları", "dalganın", "tuzlu", "su", "suyla", "karadenizden"): ENT[k] = WATER_L
for k in ("gümrük", "vergi"): ENT[k] = YEL
for k in ("taşlar", "taş", "taştan", "zemin", "zemine"): ENT[k] = (206, 194, 170)
for k in ("horasan", "harcı", "harç", "kireç", "kiremit"): ENT[k] = MORTAR
for k in ("ateş", "alev", "yanıyor", "fener"): ENT[k] = FIRE
for k in ("ahşap",): ENT[k] = WOOD_L
for k in ("sorun", "küçük", "çürütür"): ENT[k] = RED
for k in ("muhtemelen", "ihtimalle"): ENT[k] = (120, 220, 160)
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

# ---------- efektler ----------
def glow(img, xy, r, col, a):
    if a <= .01: return
    s = 8; sm = Image.new("RGBA", (W // s, H // s), (0, 0, 0, 0))
    ImageDraw.Draw(sm).ellipse(((xy[0] - r) / s, (xy[1] - r) / s, (xy[0] + r) / s, (xy[1] + r) / s), fill=A(col, a))
    sm = sm.filter(ImageFilter.GaussianBlur(r / s / 2.2))
    img.alpha_composite(sm.resize((W, H), Image.BILINEAR))

def flames(img, v, t, a, cx=5, base=-260, top=-500, n=46):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(n):
        rnd = random.Random(i); ph = rnd.random() * 6.28; sp = rnd.uniform(.6, 1.4)
        u = ((t * sp * .9 + rnd.random()) % 1.0)
        x = cx + rnd.uniform(-70, 70) * (1 - u * .5) + 10 * math.sin(t * 6 + ph)
        y = lerp(base + 40, top, u * (.5 + .5 * a))
        r = lerp(46, 10, u) * (.6 + .6 * a)
        col = (255, int(lerp(200, 60, u)), int(lerp(40, 10, u)))
        p = v.P(x, y); rr = v.S(r)
        d.ellipse((p[0] - rr, p[1] - rr * 1.4, p[0] + rr, p[1] + rr * .6), fill=A(col, a * (1 - u * .7)))
    for i in range(16):
        rnd = random.Random(100 + i); u = ((t * .35 + rnd.random()) % 1.0)
        x = cx + rnd.uniform(-60, 60) + u * 120; y = lerp(top, top - 380, u); r = lerp(30, 90, u)
        p = v.P(x, y); rr = v.S(r)
        d.ellipse((p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr), fill=(70, 66, 66, int(150 * a * (1 - u))))
    img.alpha_composite(lay)

def splashes(img, v, t, a):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(30):
        rnd = random.Random(300 + i); side = rnd.choice((-1, 1)); per = rnd.uniform(.8, 1.4); u = ((t / per + rnd.random()) % 1.0)
        x0 = side * rnd.uniform(70, 110); vx = side * rnd.uniform(60, 160); vy = -rnd.uniform(140, 260)
        x = x0 + vx * u; y = -10 + vy * u + 420 * u * u
        p = v.P(x, y); rr = v.S(rnd.uniform(5, 10))
        d.ellipse((p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr), fill=(220, 240, 250, int(220 * a * (1 - u))))
    img.alpha_composite(lay)

def coins(img, v, t):
    if not (T_VERGI - .2 <= t <= en("customs") + .8): return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(6):
        u = clamp01((t - T_VERGI - i * .14) / .6)
        if u <= 0 or u >= 1: continue
        x = lerp(-300, 0, u); y = lerp(-80, -120, u) - 140 * math.sin(u * math.pi)
        p = v.P(x, y); rr = v.S(16)
        d.ellipse((p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr), fill=YEL, outline=(160, 120, 20), width=int(v.S(3)))
    img.alpha_composite(lay)

# ---------- harç yakın planı ----------
def mortar_close(t, a):
    img = Image.new("RGBA", (W, H), (28, 30, 36, 255)); d = ImageDraw.Draw(img)
    rnd = random.Random(3)
    rows = list(range(470, 1760, 120)); fill_p = smooth((t - T_HORA) / 1.6)
    for r, y in enumerate(rows):
        off = (r % 2) * 110
        for x in range(-220 + off, 1100, 220):
            g = rnd.randint(-14, 14)
            d.rectangle((x * SS + 8 * SS, y * SS + 8 * SS, (x + 212) * SS, (y + 112) * SS), fill=(200 + g, 190 + g, 170 + g))
    def jcol(x):
        if t < T_HORA or x / 1080 > fill_p: return (122, 120, 116)
        return MORTAR
    for r, y in enumerate(rows):
        for x in range(0, 1080, 20): d.rectangle((x * SS, y * SS, (x + 20) * SS, (y + 8) * SS), fill=jcol(x))
        off = (r % 2) * 110
        for x in range(-220 + off, 1100, 220): d.rectangle((x * SS, y * SS, (x + 8) * SS, (y + 120) * SS), fill=jcol(x))
    # çürüyen harç: çatlak + dökülen kırıntı (horasandan önce)
    rot = vis(t, T_CURUT - .2, T_HORA + .3, .4, .5)
    if rot > 0:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(26):
            q = random.Random(500 + i); y = rows[q.randrange(len(rows))]; x = q.uniform(40, 1040)
            dl.line([(x * SS, (y + 2) * SS), ((x + q.uniform(-30, 30)) * SS, (y + 6) * SS)], fill=(40, 36, 32, int(255 * rot)), width=int(4 * SS))
            u = ((t * .8 + q.random()) % 1.0); dl.ellipse(((x - 4) * SS, (y + 10 + u * 160) * SS, (x + 4) * SS, (y + 18 + u * 160) * SS), fill=(122, 120, 116, int(230 * rot * (1 - u))))
        img.alpha_composite(lay)
    # tuzlu su damlaları: önce harca çarpar, horasandan sonra geri seker
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for i in range(10):
        q = random.Random(700 + i); per = q.uniform(1.0, 1.5); u = ((t / per + q.random()) % 1.0)
        tx = q.uniform(120, 960); ty = rows[q.randrange(2, len(rows) - 1)] + 4
        if u < .5: x, y = tx - 160 * (1 - u * 2), ty - 160 * (1 - u * 2)
        else:
            if t > T_HORA: x, y = tx - 160 * (u - .5) * 2, ty - 160 * (u - .5) * 2 + 60 * (u - .5)
            else: x, y = tx, ty + 30 * (u - .5)
        dl.ellipse(((x - 13) * SS, (y - 13) * SS, (x + 13) * SS, (y + 13) * SS), fill=(150, 220, 255, int(230 * (1 - max(0, u - .7) / .3))))
    img.alpha_composite(lay)
    class _V:
        z = 1
        def P(s, x, y): return (x * SS, y * SS)
        def S(s, l): return l * SS
    vv = _V()
    label(img, vv, "Tuzlu su", (300, 830), (300, 700), WATER_L, vis(t, st("mortar") + 1.2, T_HORA - .3, .3, .3))
    label(img, vv, "Sıradan harç çürür", (560, 1070), (540, 1480), (190, 190, 190), vis(t, T_CURUT, T_HORA - .2, .3, .3))
    label(img, vv, "Horasan harcı", (460, 1068), (330, 1480), MORTAR, vis(t, T_HORA + .3, en("mortar"), .3, .3))
    label(img, vv, "Kireç + kiremit kırığı", (760, 1308), (600, 1720), WHITE, vis(t, T_KIREC, en("mortar"), .3, .3))
    if a < 1: img.putalpha(img.getchannel("A").point(lambda v_: int(v_ * a)))
    return img

# ---------- kare ----------
def frame(t):
    v = V(t)
    fire_a = vis(t, T_FIRE - .1, st("rebuild") + .6, .5, .8)
    img = bg(v, t, fire_a * .8)
    current(img, v, t, vis(t, 0, en("problem") + .5, .1, .8) * .9 + vis(t, st("layers"), TOTAL, .5, .3) * .4)
    d = ImageDraw.Draw(img)
    rubble(d, v, t)
    # bitmiş taş kalkan: başta (kanca) ve sonda görünür
    loop_a = 1 - clamp01((t - (T_DIK - .4)) / .5)
    end_a = clamp01((t - st("rubble")) / .01)
    if loop_a > 0 and t < st("rubble"):
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for (x, y, r, c) in STONES:
            p = v.P(x, y); rr = v.S(r); dl.ellipse((p[0] - rr, p[1] - rr * .8, p[0] + rr, p[1] + rr * .8), fill=c, outline=STONE_D)
        if loop_a < 1: lay.putalpha(lay.getchannel("A").point(lambda q: int(q * loop_a)))
        img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    rock(d, v)
    # kaya parlaması
    if st("rock") - .2 <= t <= en("rock") + .5:
        a = vis(t, T_KAYA - .2, en("rock"), .3, .4)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).line([v.P(*p) for p in ROCK_PTS[2:-2]], fill=A(YEL, a), width=int(v.S(8)), joint="curve")
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
    # zemin
    plat_a = smooth((t - T_ZEMIN) / .6) if t < TOTAL else 1
    if t < st("rubble"): plat_a = loop_a
    platform(d, v, plat_a)
    # yapılar
    if t < T_DIK + .2:                                  # kanca: bugünkü kule, sonra silinir
        lay = tower_final(d, v); a = 1 - clamp01((t - (T_DIK - .4)) / .5)
        if a < 1: lay.putalpha(lay.getchannel("A").point(lambda q: int(q * a)))
        img.alpha_composite(lay)
    hut_a = clamp01((t - T_GUM) / .45) * (1 - clamp01((t - st("rubble") - .3) / .4))
    if hut_a > 0:
        sh = 4 * math.sin(t * 30) * vis(t, T_DALGA, en("problem"), .3, .3)
        hut(d, v, hut_a, sh)
    # büyük yapı denemesi (problem): hayalet bina + kırmızı çarpı
    gb = vis(t, T_BUYUK - .1, T_DALGA - .1, .3, .3)
    if gb > 0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        wob = 10 * math.sin(t * 9) * gb
        dl.rectangle((*v.P(-200 + wob, -380), *v.P(200 + wob, -40)), fill=(255, 255, 255, int(60 * gb)), outline=(255, 255, 255, int(200 * gb)), width=int(v.S(4)))
        c = v.P(0, -210); r = v.S(120)
        dl.line([(c[0] - r, c[1] - r), (c[0] + r, c[1] + r)], fill=A(RED, gb), width=int(v.S(16))); dl.line([(c[0] - r, c[1] + r), (c[0] + r, c[1] - r)], fill=A(RED, gb), width=int(v.S(16)))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
    # Bizans kulesi yükselir; sonra kalır (yangına kadar alt kısım)
    if st("byz") <= t < st("rebuild") + 9:
        p = smooth((t - st("byz") - .3) / 2.2)
        if t >= T_TAS + 2.3: p = 0
        if p > 0: img.alpha_composite(rising(tower_byz, v, p))
        d = ImageDraw.Draw(img)
        wood_a = smooth((t - st("wood") - .2) / 1.0) * (1 - smooth((t - T_DAMAT) / .8))
        burnt = smooth((t - T_FIRE) / 2.5)
        if st("wood") <= t: tower_wood(d, v, wood_a, burnt)
    # taş kule (yeniden)
    if t >= T_TAS - .1:
        p = smooth((t - T_TAS + .1) / 2.2) if t < st("end") else 1
        img.alpha_composite(tower_final(d, v, p)); d = ImageDraw.Draw(img)
    # boats + ships
    if st("customs") <= t <= en("customs") + 1:
        for k in range(2):
            x = lerp(-900, 900, clamp01((t - st("customs") - k * 3.5) / 9.0))
            if -880 < x < 880: boat(d, v, x if abs(x) > 150 else (x - 160 if x < 0 else x + 160), -4, 1.0, True)
    if T_TEK - .5 <= t <= en("rubble"):
        for k, side in enumerate((-1, 1)):
            u = clamp01((t - T_TEK + .5 - k * .4) / 1.2); out = clamp01((t - en("rubble") + 1.2) / 1.2)
            x = side * lerp(900, 330, sout(u)) + side * 600 * out
            boat(d, v, x, -4, .9, False)
            for j in range(3):
                q = ((t * 1.6 + j / 3 + k * .5) % 1.0)
                if T_TEK < t < T_KIRAR:
                    p = v.P(x - side * 30 + j * 10, -10 + q * 260); rr = v.S(15)
                    d.ellipse((p[0] - rr, p[1] - rr * .8, p[0] + rr, p[1] + rr * .8), fill=STONE, outline=STONE_D)
    amp = wave_amp(t)
    waves(d, v, t, amp)
    splashes(img, v, t, vis(t, T_DALGA, en("problem"), .3, .5) + .4 * vis(t, T_KIRAR - .3, T_ZEMIN, .3, .3))
    coins(img, v, t)
    # ateş: kule tepesinde fener ışığı -> yangın
    lamp = vis(t, T_ATES - .2, T_FIRE, .3, .2) + vis(t, st("end") - .2, TOTAL, .4, .2) + (1 - clamp01((t - (T_DIK - .4)) / .5))
    if lamp > 0:
        y = -400 if (t > T_TAS or t < T_DIK) else -405
        glow(img, v.P(5, y), v.S(110), YEL, min(1, lamp) * .7)
    if fire_a > 0:
        glow(img, v.P(5, -330), v.S(330), (255, 100, 30), fire_a * .55)
        flames(img, v, t, fire_a * (1 - clamp01((t - T_DAMAT) / .8)))
    # ---- etiketler ----
    label(img, v, "Akıntı", (-470, 260), (230, 1330), WATER_L, vis(t, 1.2, T_DIK - .3, .3, .3))
    label(img, v, "Doğal kaya", (40, 300), (800, 1500), ROCK_L, vis(t, T_KAYA, en("rock") + .2, .3, .3))
    label(img, v, "Karadeniz'den gelen gemiler", (-420, -60), (330, 640), WHITE, vis(t, st("customs") + .5, T_GUM - .2, .3, .3))
    label(img, v, "Gümrük noktası", (0, -130), (760, 640), YEL, vis(t, T_GUM + .2, en("customs"), .3, .3))
    label(img, v, "Kaya çok küçük", (0, -42), (760, 640), RED, vis(t, T_KUCUK, T_BUYUK - .1, .3, .3))
    label(img, v, "Kış dalgaları", (110, -20), (800, 700), WATER_L, vis(t, T_DALGA + .2, en("problem"), .3, .3))
    label(img, v, "Taş kalkan", (260, 380), (820, 1560), (206, 194, 170), vis(t, T_TEK + 1.5, en("rubble"), .3, .3))
    label(img, v, "Dalga kırılır", (-330, 0), (250, 700), WATER_L, vis(t, T_KIRAR, en("rubble"), .3, .3))
    label(img, v, "Düz zemin", (200, -14), (800, 820), YEL, vis(t, T_ZEMIN + .1, en("rubble"), .3, .3))
    label(img, v, "Kule + kale duvarı", (-150, -70), (300, 640), BYZ, vis(t, st("byz") + 1.0, en("byz"), .3, .3))
    label(img, v, "Ahşap", (60, -330), (800, 600), WOOD_L, vis(t, T_AHSAP - .1, en("wood"), .3, .3))
    label(img, v, "Fener", (5, -440), (300, 560), YEL, vis(t, T_ATES, T_AHSAP - .2, .3, .3))
    label(img, v, "Tamamen taş", (60, -200), (810, 620), WHITE_ST, vis(t, T_TAS + .8, T_1832 - .1, .3, .3))
    label(img, v, "II. Mahmut", (5, -400), (800, 560), YEL, vis(t, T_1832 + .3, en("rebuild"), .3, .3))
    lt = [(0, "Kaya · MÖ 5. yy", (30, 360), (300, 1640), ROCK_L), (.8, "Taş kalkan", (-260, 400), (240, 1450), (206, 194, 170)),
          (1.6, "Bizans zemini", (-200, 0), (260, 1130), BYZ), (2.4, "Osmanlı taş kule", (60, -200), (800, 760), WHITE_ST)]
    for dt, txt, anc, at, col in lt: label(img, v, txt, anc, at, col, vis(t, T_LAY + .2 + dt, en("layers") + .2, .3, .4))
    # kanca başlığı (kapak ile aynı soru)
    a = vis(t, 0, 2.9, .01, .3)
    if a > 0:
        stamp_text(img, "DENİZİN ORTASINA", (W / 2, 1230 * SS), FA, 110, fill=WHITE, alpha=a)
        stamp_text(img, "KULE?", (W / 2, 1380 * SS), FA, 150, fill=YEL, alpha=a)
    if T_DIK - .1 <= t <= en("rock"):
        q = vis(t, T_DIK - .1, en("hook") + .3, .2, .3)
        stamp_text(img, "?", (W / 2, 620 * SS), FA, 300, fill=YEL, alpha=q, scale=.6 + .4 * back((t - T_DIK + .1) / .4))
    if T_2500 <= t:
        stamp_text(img, "2.500 YIL", (W / 2, 1330 * SS), FA, 150, fill=YEL, alpha=vis(t, T_2500, en("layers"), .2, .4), scale=.7 + .3 * back((t - T_2500) / .4))
    # harç yakın planı (çapraz geçiş)
    ma = vis(t, st("mortar") + .8, en("mortar"), .4, .35)
    if ma > 0: img.alpha_composite(mortar_close(t, ma))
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
