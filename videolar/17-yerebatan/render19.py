"""Video 17: Yerebatan Sarnıcı'nı sıfırdan inşa et – yandan kesit (yer üstü saray + yeraltı sarnıç). ib.py kullanır."""
import ib
from ib import *

# ---------- statik doku ----------
X0, Y0, X1, Y1, PX = -1400, -1400, 1400, 1400, 2
def make_tex():
    Wt, Ht = (X1 - X0) * PX, (Y1 - Y0) * PX
    ys = (np.arange(Ht) / PX + Y0)[:, None]
    rng = np.random.default_rng(3)
    nz = np.array(Image.fromarray((rng.random((Ht // 24, Wt // 24)) * 255).astype(np.uint8)).resize((Wt, Ht), Image.BICUBIC), np.float32) / 255
    sky = np.array((120, 170, 215.)) + (np.array((200, 222, 236.)) - np.array((120, 170, 215.))) * np.clip((ys + 1400) / 1400, 0, 1)[..., None]
    soil_t, soil_b = np.array((150, 112, 76.)), np.array((88, 62, 42.))
    soil = soil_t + (soil_b - soil_t) * np.clip(ys / 1200, 0, 1)[..., None]
    soil = soil * (.85 + .3 * nz[..., None])
    img = np.where((ys < 0)[..., None], np.broadcast_to(sky, (Ht, Wt, 3)), soil)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    P = lambda x, y: ((x - X0) * PX, (y - Y0) * PX)
    random.seed(2)
    for _ in range(900):
        x = random.uniform(X0, X1); y = random.uniform(30, 1400); r = random.uniform(4, 14)
        d.ellipse((*P(x - r, y - r * .7), *P(x + r, y + r * .7)), fill=(110, 84, 60))
    d.rectangle((*P(X0, -6), *P(X1, 14)), fill=(96, 120, 70))                 # zemin çizgisi (çim)
    im.save("tex19.png")
import os
if not os.path.exists("tex19.png"): make_tex()
TEX = Image.open("tex19.png")

# ---------- zamanlar ----------
T_SU = cue("hook", "suya"); T_SEN = cue("hook", "sende"); T_HAV = cue("hook", "havuz"); T_GUN = cue("hook", "güneş"); T_TOZ = cue("hook", "toz")
T_ALT = cue("hook", "altına"); T_JUS = cue("dig", "justinianus"); T_SAR = cue("dig", "sarnıç")
T_COK = cue("cols", "çöker"); T_SUT = cue("cols", "sütun"); T_336 = cue("cols", "336", "otuz"); T_12 = cue("cols", "sıra", "iki"); T_9 = cue("cols", "metre", "dokuz")
T_140 = cue("size", "140", "kırka"); T_FUT = cue("size", "futbol"); T_MED = cue("medusa", "medusa"); T_YAN = cue("medusa", "yan"); T_TERS = cue("medusa", "ters")
T_EFS = cue("medusa", "efsanede"); T_BURA = cue("medusa", "burada"); T_KAY = cue("lost", "kayboluyor"); T_BAT = cue("lost", "batılı")
T_CAM = cue("mud", "çamur"); T_BUL = cue("mud", "bulaşık"); T_ZIY = cue("mud", "ziyarete"); T_DEP = cue("quake", "deprem"); T_GUC = cue("quake", "güçlendiriliyor")
T_2022 = cue("quake", "2022", "yirmi"); T_DEPO = cue("end", "deposu"); T_SARAY = cue("end", "saray"); T_BARD = cue("end", "bardak")

# ---------- kamera ----------
ib.K = [(0, 0, -260, 1.15), (T_HAV - .3, 0, -260, 1.15), (T_HAV + .4, 0, -150, 1.0), (T_ALT - .2, 0, -150, 1.0), (T_ALT + 1.0, 0, 200, .95),
        (st("dig") + .5, 0, 240, 1.0), (en("dig"), 0, 240, 1.0), (T_SUT, 0, 250, 1.0), (T_9, -150, 260, 1.5), (en("cols"), -150, 260, 1.5),
        (st("size") + .4, 0, 250, .95), (en("size"), 0, 250, .95), (st("medusa") + .6, 330, 330, 2.6), (en("medusa"), 330, 330, 2.6),
        (st("lost") + .8, 0, 120, .85), (en("lost"), 0, 120, .85), (st("mud") + .6, 0, 260, 1.05), (en("mud"), 0, 260, 1.05),
        (st("quake") + .5, 0, 220, .95), (en("quake"), 0, 220, .95), (T_SARAY, 0, 0, .8), (TOTAL - .6, 0, -260, 1.15), (TOTAL + 1, 0, -260, 1.15)]

# HUD yapım çubuğu
ib.HUD_ITEMS = [(st("dig"), en("dig"), "Sarnıç", "yeraltı"), (T_SUT, T_12, "Sütunlar", "336"), (T_9 - .2, en("cols"), "Sütun boyu", "9 m"),
                (st("size"), en("size") - .3, "Alan", "140×70 m"), (st("medusa"), en("medusa") - .3, "Medusa", "2 baş"),
                (st("lost"), en("lost") - .3, "Batı'da keşif", "16. yy"), (T_CAM - .3, T_ZIY, "Çamur", "50.000 ton"), (st("quake"), T_2022 + .4, "Deprem güçlendirme", "2022")]
ib.ENT.update({k: (110, 200, 240) for k in ("suya", "suyu", "suyuyla", "su", "havuz", "sarnıç")})
ib.ENT.update({k: YEL for k in ("sütun", "sütunla", "336", "saray", "sarayın", "saray'ın")})
ib.ENT.update({k: RED for k in ("çöker", "deprem", "düşman")})
ib.ENT.update({"medusa": (170, 230, 140), "medusanın": (170, 230, 140), "çamur": (190, 140, 90), "bulaşık": (190, 140, 90), "sende": ORANGE})

WATER = (60, 150, 200); STONE = (196, 184, 160); BRICK = (170, 96, 70); DARK = (30, 26, 24); GOLDC = (230, 180, 60)
CH = (-420, 120, 420, 400)          # oda: x0, tavan, x1, taban
COLX = [-390 + i * 60 for i in range(14)]

def kisi(d, v, x, y, s=1., col=(40, 40, 46), kol=0., crown=False, hat=False):
    d.ellipse((*v.P(x - 10 * s, y - 70 * s), *v.P(x + 10 * s, y - 50 * s)), fill=col)
    d.rounded_rectangle((*v.P(x - 14 * s, y - 50 * s), *v.P(x + 14 * s, y - 14 * s)), radius=int(v.S(6 * s)), fill=col)
    for sx in (-1, 1):
        d.line([v.P(x + sx * 14 * s, y - 46 * s), v.P(x + sx * 28 * s, y - 28 * s - 22 * s * kol)], fill=col, width=int(v.S(6 * s)))
        d.line([v.P(x + sx * 7 * s, y - 14 * s), v.P(x + sx * 10 * s, y)], fill=col, width=int(v.S(7 * s)))
    if crown: d.polygon([v.P(x - 11 * s, y - 70 * s), v.P(x - 11 * s, y - 82 * s), v.P(x - 4 * s, y - 75 * s), v.P(x, y - 84 * s), v.P(x + 4 * s, y - 75 * s), v.P(x + 11 * s, y - 82 * s), v.P(x + 11 * s, y - 70 * s)], fill=GOLDC)
    if hat: d.rectangle((*v.P(x - 16 * s, y - 72 * s), *v.P(x + 16 * s, y - 68 * s)), fill=col); d.rectangle((*v.P(x - 9 * s, y - 86 * s), *v.P(x + 9 * s, y - 70 * s)), fill=col)

def palace(d, v):
    d.rectangle((*v.P(-260, -150), *v.P(160, 0)), fill=(226, 214, 190), outline=(150, 134, 110), width=int(v.S(2)))
    d.pieslice((*v.P(-120, -240), *v.P(20, -100)), 180, 360, fill=(120, 132, 140))
    for x in range(-240, 150, 40): d.rectangle((*v.P(x, -110), *v.P(x + 18, -60)), fill=(70, 60, 54))
    d.line([v.P(-50, -240), v.P(-50, -290)], fill=(80, 80, 80), width=int(v.S(4))); d.polygon([v.P(-50, -290), v.P(-10, -280), v.P(-50, -270)], fill=(150, 30, 40))

def tag(img, v, txt, x, y, a=1., col=ORANGE):
    if a <= .01: return
    p = v.P(x, y); sign(img, txt, p[0] / SS, p[1] / SS, a, col, 30, bg=(20, 16, 12))

def chamber(d, v, t, dig=1., cols_n=14, water=0., mud=0., sag=0., brace=0.):
    x0, top, x1, bot = CH
    w = (x1 - x0) * dig
    cx0, cx1 = -w / 2, w / 2
    d.rectangle((*v.P(cx0, top), *v.P(cx1, bot)), fill=DARK)
    if dig >= 1:
        # tonoz (tuğla kemerler) – çökme: sarkma
        for i in range(15):
            ax = x0 + i * 60 - 30
            yy = top + sag * 60 * math.sin(math.pi * (i + .5) / 15)
            d.chord((*v.P(ax, yy - 30), *v.P(ax + 60, yy + 50)), 180, 360, fill=BRICK)
        d.rectangle((*v.P(x0, top - 30 + sag * 30), *v.P(x1, top + 10 + sag * 30)), fill=BRICK)
    if water > 0:
        wl = lerp(bot, top + 60, water)
        lay_c = (40, 120, 170)
        d.rectangle((*v.P(cx0, wl), *v.P(cx1, bot)), fill=lay_c)
        pts = [v.P(x, wl + 4 * math.sin(x / 30 + t * 3)) for x in range(int(cx0), int(cx1) + 1, 12)]
        d.line(pts, fill=(140, 210, 240), width=int(max(1, v.S(3))))
    for i, x in enumerate(COLX[:cols_n]):
        d.rectangle((*v.P(x - 9, top + 20), *v.P(x + 9, bot - 18)), fill=STONE, outline=(130, 120, 100), width=int(max(1, v.S(1.5))))
        d.rectangle((*v.P(x - 16, top + 10), *v.P(x + 16, top + 24)), fill=(214, 204, 182))     # başlık
        d.rectangle((*v.P(x - 16, bot - 20), *v.P(x + 16, bot)), fill=(214, 204, 182))           # kaide
        if brace > 0:
            d.rectangle((*v.P(x - 12, top + 20), *v.P(x + 12, bot - 18)), outline=A((90, 180, 255), brace), width=int(max(1, v.S(3))))
    if mud > 0:
        d.rectangle((*v.P(x0, bot - 70 * mud), *v.P(x1, bot)), fill=(110, 80, 50))

def medusa(d, v, x, y, rot, s=1.):
    lay = Image.new("RGBA", (int(v.S(120 * s)), int(v.S(120 * s))), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); c = lay.width / 2; k = v.S(1 * s)
    for a in range(0, 360, 30):
        dl.line([(c + 30 * k * math.cos(math.radians(a)), c + 30 * k * math.sin(math.radians(a))), (c + 52 * k * math.cos(math.radians(a + 15)), c + 52 * k * math.sin(math.radians(a + 15)))], fill=(120, 150, 100), width=int(6 * k))
    dl.ellipse((c - 32 * k, c - 36 * k, c + 32 * k, c + 36 * k), fill=(186, 176, 150), outline=(110, 100, 80), width=int(3 * k))
    for sx in (-1, 1): dl.ellipse((c + sx * 12 * k - 5 * k, c - 10 * k, c + sx * 12 * k + 5 * k, c), fill=(60, 54, 46))
    dl.arc((c - 12 * k, c + 6 * k, c + 12 * k, c + 22 * k), 200, 340, fill=(60, 54, 46), width=int(3 * k))
    lay = lay.rotate(rot, resample=Image.BICUBIC)
    return lay, v.P(x, y)

def plan_card(img, t, a):
    """kuşbakışı plan: 12×28 sütun noktası + futbol sahası karşılaştırması"""
    if a <= .01: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = 90 * SS, 560 * SS, 990 * SS, 1010 * SS
    d.rounded_rectangle((x0 - 20 * SS, y0 - 60 * SS, x1 + 20 * SS, y1 + 80 * SS), radius=20 * SS, fill=(12, 16, 24, int(235 * a)))
    d.rectangle((x0, y0, x1, y1), fill=(30, 50, 70, int(255 * a)), outline=A(WHITE, a), width=3 * SS)
    n = int(336 * clamp01((t - st("size")) / 1.2))
    for k in range(n):
        r, c = divmod(k, 28)
        px = x0 + (c + .5) * (x1 - x0) / 28; py = y0 + (r + .5) * (y1 - y0) / 12
        d.ellipse((px - 5 * SS, py - 5 * SS, px + 5 * SS, py + 5 * SS), fill=A(STONE, a))
    fa = a * clamp01((t - T_FUT) / .4)
    if fa > 0:
        fw = (x1 - x0) * 105 / 140; fh = (y1 - y0) * 68 / 70; fx = x0 + (x1 - x0 - fw) / 2; fy = y0 + (y1 - y0 - fh) / 2
        d.rectangle((fx, fy, fx + fw, fy + fh), fill=(60, 160, 70, int(150 * fa)), outline=(255, 255, 255, int(255 * fa)), width=3 * SS)
        d.line([(fx + fw / 2, fy), (fx + fw / 2, fy + fh)], fill=(255, 255, 255, int(255 * fa)), width=3 * SS)
        d.ellipse((fx + fw / 2 - 40 * SS, fy + fh / 2 - 40 * SS, fx + fw / 2 + 40 * SS, fy + fh / 2 + 40 * SS), outline=(255, 255, 255, int(255 * fa)), width=3 * SS)
    f = font(F9, 34 * SS)
    d.text(((x0 + x1) / 2, y0 - 30 * SS), "140 M", font=f, fill=A(YEL, a), anchor="mm")
    d.text((x1 + 2 * SS, (y0 + y1) / 2), "70 M", font=f, fill=A(YEL, a), anchor="lm") if False else d.text(((x0 + x1) / 2, y1 + 40 * SS), "70 M GENİŞLİK · 336 SÜTUN", font=f, fill=A(YEL, a), anchor="mm")
    img.alpha_composite(lay)

def particles(img, v, t, a, kind):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(30):
        q = random.Random(i + (0 if kind == "vapor" else 100)); u = ((t * .5 + q.random()) % 1.0)
        if kind == "vapor":
            x = q.uniform(-60, 120) + 15 * math.sin(u * 6 + i); y = lerp(-20, -260, u); r = lerp(8, 26, u); c = (240, 245, 250, int(160 * a * (1 - u)))
        elif kind == "dust":
            x = lerp(-500, 400, u) ; y = -30 + q.uniform(-60, 30) + 20 * math.sin(u * 9 + i); r = q.uniform(4, 9); c = (170, 130, 80, int(220 * a))
        else:   # dirt falling from ceiling
            x = q.uniform(-400, 400); y = lerp(CH[1] + 20, CH[3], u * u); r = q.uniform(4, 9); c = (120, 90, 60, int(240 * a))
        p = v.P(x, y); rr = v.S(r); d.ellipse((p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr), fill=c)
    img.alpha_composite(lay)

def frame(t):
    v = V(t)
    if st("quake") <= t <= en("quake"):
        sh = 8 * math.sin(t * 50) * vis(t, T_DEP, T_GUC, .2, .4); v.cx += sh
    img = tex_bg(TEX, v, X0, Y0, PX); d = ImageDraw.Draw(img)
    # yer üstü
    palace(d, v)
    emp_kol = 1 if t > T_BARD - .3 or t < .1 else 0
    kisi(d, v, 260, 0, 1.4, (120, 40, 60), kol=emp_kol, crown=True)
    cupy = -60
    d.rectangle((*v.P(290, cupy - 16), *v.P(302, cupy + 4)), fill=(200, 220, 240))
    if t > T_BARD - .3 or t < T_SU: d.rectangle((*v.P(291, cupy - 10), *v.P(301, cupy + 3)), fill=(80, 160, 220))     # bardak dolu
    tag(img, v, "İmparator", 260, -150, vis(t, T_SU - .2, T_HAV - .2, .3, .3))
    tag(img, v, "Boş bardak", 296, -110, vis(t, T_SU, T_SEN - .1, .3, .3), (110, 200, 240))
    sa = vis(t, T_SEN - .1, st("dig") + 1, .2, .4)
    if sa > 0: kisi(d, v, 360, 0, 1.4, (60, 60, 70), kol=.5); tag(img, v, "Sen", 360, -150, sa)
    # açık havuz denemesi
    pa = vis(t, T_HAV - .1, T_ALT - .1, .3, .3)
    if pa > 0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rectangle((*v.P(-480, -4), *v.P(-280, 26)), fill=(70, 160, 210, int(255 * pa)))
        if t > T_GUN - .2:
            sx, sy = v.P(-330, -430); r = v.S(50); dl.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(255, 210, 60, int(255 * pa)))
        img.alpha_composite(lay)
        if t > T_GUN: particles(img, v, t, pa, "vapor")
        if t > T_TOZ: particles(img, v, t, pa, "dust")
        xa = vis(t, T_TOZ + .5, T_ALT - .1, .2, .3)
        if xa > 0:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); c = v.P(-380, -40); r = v.S(110)
            dl.line([(c[0] - r, c[1] - r * .6), (c[0] + r, c[1] + r * .6)], fill=A(RED, xa), width=int(v.S(16))); dl.line([(c[0] - r, c[1] + r * .6), (c[0] + r, c[1] - r * .6)], fill=A(RED, xa), width=int(v.S(16)))
            img.alpha_composite(lay)
        tag(img, v, "Açık havuz", -380, -90, pa, (110, 200, 240))
        d = ImageDraw.Draw(img)
    # yeraltı sarnıç
    final = t < T_ALT - .3 or t > T_DEPO
    dig = 1. if (final or t > en("dig")) else smooth((t - T_JUS) / 2.2)
    if t >= T_ALT - .3 or final:
        cols_n = 14 if (final or t > T_336 + .8) else (0 if t < T_SUT else int(14 * clamp01((t - T_SUT) / max(.5, T_336 + .8 - T_SUT))))
        water = 1. if final else (vis(t, T_KAY - .3, T_CAM - .6, .8, .8) + vis(t, T_ZIY, T_DEPO, .8, .4) * .6)
        mud = vis(t, T_CAM - .5, T_ZIY - .2, .3, .5) * (1 - clamp01((t - T_BUL) / 1.0)) if not final else 0
        sag = vis(t, T_COK - .1, T_SUT, .3, .3) if not final else 0
        brace = vis(t, T_GUC, en("quake"), .4, .4)
        if dig > 0: chamber(d, v, t, dig, cols_n, water, mud, sag, brace)
        if sag > 0: particles(img, v, t, sag, "dirt"); d = ImageDraw.Draw(img)
    tag(img, v, "Büyük Saray", -50, -320, vis(t, T_JUS, en("dig"), .3, .3), WHITE)
    tag(img, v, "Sarnıç", 0, 260, vis(t, T_SAR, en("dig"), .3, .3), (110, 200, 240))
    if T_COK - .1 <= t <= T_SUT: stamp_text(img, "ÇÖKER!", (W / 2, 820 * SS), FA, 140, fill=RED, alpha=vis(t, T_COK - .1, T_SUT - .1, .15, .2), rot=6)
    # 336 sayacı
    if T_SUT <= t <= en("cols") + .3:
        n = int(336 * clamp01((t - T_SUT) / max(.5, T_336 + .3 - T_SUT)))
        stamp_text(img, str(n), (W / 2, 760 * SS), FA, 170, fill=YEL, alpha=vis(t, T_SUT, en("cols"), .2, .3))
    if T_12 <= t <= en("cols") + .3: stamp_text(img, "12 × 28", (W / 2, 910 * SS), FA, 90, fill=WHITE, alpha=vis(t, T_12, en("cols"), .2, .3))
    ma = vis(t, T_9 - .1, en("cols"), .3, .3)
    if ma > 0:
        x = COLX[4] + 34
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.line([v.P(x, CH[1] + 22), v.P(x, CH[3] - 2)], fill=A(YEL, ma), width=int(v.S(4)))
        for yy in (CH[1] + 22, CH[3] - 2): dl.line([v.P(x - 10, yy), v.P(x + 10, yy)], fill=A(YEL, ma), width=int(v.S(4)))
        img.alpha_composite(lay); p = v.P(x + 40, (CH[1] + CH[3]) / 2); stamp_text(img, "9 m", p, FA, 70, fill=YEL, alpha=ma)
    plan_card(img, t, vis(t, st("size"), en("size"), .35, .35))
    # medusa
    if st("medusa") - .3 <= t <= en("medusa") + .5:
        mx = COLX[-1]
        for k, (rot, tt) in enumerate(((90, T_YAN), (180, T_TERS))):
            a = clamp01((t - tt + .3) / .4) * (1 - clamp01((t - en("medusa")) / .4))
            if a > 0:
                lay, p = medusa(d, v, mx - 50 + k * 60, CH[3] - 40, rot, .85)
                lay.putalpha(lay.getchannel("A").point(lambda q: int(q * a)))
                img.alpha_composite(lay, (int(p[0] - lay.width / 2), int(p[1] - lay.height / 2)))
        tag(img, v, "Yan", mx - 50, CH[3] - 95, vis(t, T_YAN, en("medusa"), .2, .3)); tag(img, v, "Ters", mx + 10, CH[3] + 15, vis(t, T_TERS, en("medusa"), .2, .3))
        hand(img, "Taş kesilen: Medusa!", 540, 1360, 92, vis(t, T_BURA, en("medusa") + .2, .3, .3), (170, 230, 140), -5)
    # kayboluş + gezgin
    if st("lost") <= t <= en("lost") + .5:
        ga = vis(t, T_BAT - .2, en("lost"), .3, .4)
        if ga > 0:
            d = ImageDraw.Draw(img); kisi(d, v, -300, 0, 1.6, (60, 50, 90), hat=True)
            glow(img, v.P(-268, -40), v.S(50), YEL, ga * .7); tag(img, v, "Batılı gezgin", -300, -160, ga)
        tag(img, v, "Unutulan su deposu", 0, 260, vis(t, T_KAY, T_BAT - .2, .3, .3), (110, 200, 240))
    # çamur
    if st("mud") <= t <= en("mud") + .5:
        if T_CAM <= t: stamp_text(img, "50.000 TON", (W / 2, 800 * SS), FA, 130, fill=(200, 150, 90), alpha=vis(t, T_CAM, T_ZIY - .2, .2, .3))
        hand(img, "1.500 yıllık bulaşık!", 540, 1360, 92, vis(t, T_BUL - .1, en("mud") + .2, .3, .3), (200, 150, 90), -4)
        za = vis(t, T_ZIY - .1, en("mud") + .3, .3, .3)
        if za > 0:
            d = ImageDraw.Draw(img)
            d.rectangle((*v.P(-420, 300), *v.P(420, 312)), fill=(150, 110, 70))          # yürüme yolu
            for k in range(5): kisi(d, v, -300 + k * 140, 300, 1.0, (70, 70, 80))
            tag(img, v, "1987: ziyarete açık", 0, 190, za, GREEN)
    if st("quake") <= t <= en("quake") + .3:
        tag(img, v, "Depreme karşı güçlendirme", 0, 190, vis(t, T_GUC, en("quake"), .3, .3), (90, 180, 255))
        if t > T_2022 - .2: stamp_text(img, "2022", (W / 2, 800 * SS), FA, 150, fill=GREEN, alpha=vis(t, T_2022 - .2, en("quake"), .2, .3))
    if T_DEPO <= t: tag(img, v, "Su deposu = saray", 0, 90, vis(t, T_DEPO, T_BARD - .3, .3, .3), YEL)
    # kanca başlığı (kapakla aynı)
    a = vis(t, 0, T_SU - .2, .01, .3)
    if a > 0:
        stamp_text(img, "YERALTINDA", (W / 2, 760 * SS), FA, 120, fill=WHITE, alpha=a)
        stamp_text(img, "336 SÜTUN?", (W / 2, 900 * SS), FA, 140, fill=YEL, alpha=a)
    return finish(img, t, cap_y=1580)

if __name__ == "__main__": main(frame)
