"""Video 20: Haliç zinciri (konsept 5) – DEM haritası (halic_tex) + yandan kütük/yokuş kesiti. ib.py kullanır."""
import ib
from ib import *

TEX = Image.open("halic_tex.png").convert("RGB"); E = np.load("halic_E.npy")
LON0, LON1, LAT1, LAT0 = 28.925, 29.045, 41.075, 40.985
def ll(lon, lat): return ((lon - LON0) / (LON1 - LON0) * TEX.width, (LAT1 - lat) / (LAT1 - LAT0) * TEX.height)
CH_A = ll(28.978, 41.0165); CH_B = ll(28.9745, 41.0218)          # zincir uçları (Eugenius tarafı – Galata tarafı)
FLEET = ll(28.999, 41.034); KASIM = ll(28.9655, 41.0315); HILL = ll(28.985, 41.0385)
ROUTE = [FLEET, ll(28.994, 41.037), HILL, ll(28.975, 41.0375), KASIM]
WALLS = [ll(28.978, 41.0140), ll(28.970, 41.0180), ll(28.960, 41.0230), ll(28.949, 41.0275), ll(28.940, 41.0320)]
def _south_shore():
    pts = []
    for x in range(int(CH_A[0]) - 1500, int(CH_A[0]) + 1, 60):
        y = int(CH_A[1] + 260)
        while y > 600 and E[y, x] > 0.5: y -= 4
        pts.append((x, y + 10))
    return pts
WALLS = _south_shore()
INSIDE = [ll(28.962, 41.0290), ll(28.955, 41.0320), ll(28.968, 41.0270)]
GOLD = (255, 200, 80); SAIL = (240, 232, 210); HULL = (110, 70, 40); CHAIN = (190, 196, 206)

T_ZIN = cue("hook", "zincir"); T_SEN = cue("hook", "olsan", "sen"); T_KIR = cue("break", "kır"); T_OLM = cue("break", "olmuyor")
T_ETR = cue("idea", "etrafından"); T_KARA = cue("idea", "karadan")
T_KUT = cue("logs", "kütükler"); T_CEK = cue("logs", "çekilip"); T_TEP = cue("logs", "tepeler")
T_RUZ = cue("joke", "rüzgâr", "rüzgar"); T_DAL = cue("joke", "dalga"); T_YOK = cue("joke", "yokuş")
T_GOR = cue("inside", "görüyor"); T_KIL = cue("inside", "kilit"); T_KAPI = cue("inside", "kapı")
T_SUR = cue("fall", "surlarını", "haliç"); T_29 = cue("fall", "mayıs", "dokuz"); T_MUZ = cue("end", "müzelerde"); T_DOL = cue("end", "etrafından")

mid = ((CH_A[0] + CH_B[0]) / 2, (CH_A[1] + CH_B[1]) / 2)
ib.K = [(0, 2050, 2150, .52), (T_ZIN - .3, 2050, 2150, .52), (T_ZIN + 1.0, mid[0] + 60, mid[1], .75), (en("hook"), mid[0] + 60, mid[1], .8),
        (st("break") + .4, mid[0] + 80, mid[1], 1.6), (en("break"), mid[0] + 80, mid[1], 1.7), (st("idea") + .6, 2050, 2050, .55), (en("idea"), 2050, 2050, .55),
        (st("inside"), 2000, 2050, .55), (T_GOR + .5, 1700, 2200, .62), (en("inside"), 1700, 2250, .62), (st("fall") + .6, 1600, 2350, .55), (en("fall"), 1600, 2350, .55),
        (st("end"), 2050, 2150, .52), (TOTAL + 1, 2050, 2150, .52)]
ib.BADGES = [(0, "1453 · Haliç", RED), (st("break"), "Deneme 1: kır", RED), (T_OLM, "Olmadı", RED), (st("idea"), "Yeni fikir", GREEN), (st("logs"), "Plan: kara yolu", GREEN),
             (st("inside"), "Başardın", GREEN), (st("fall"), "29 Mayıs 1453", BLUE), (st("end"), "Ders", ORANGE)]
ib.ENT.update({k: CHAIN for k in ("zincir", "zinciri", "zincirin")})
ib.ENT.update({k: GOLD for k in ("karadan", "etrafından", "dolaş", "dolaşırsın", "kütükler", "kütüklerin", "yokuş")})
ib.ENT.update({k: RED for k in ("sorun", "olmuyor", "yok")})
ib.ENT.update({"haliçin": (110, 200, 240), "haliç": (110, 200, 240), "gemilerin": SAIL, "gemiler": SAIL, "sen": ORANGE})

def ship(d, v, x, y, s=1., ang=0., col=SAIL):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return v.P(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.polygon([R(-40, -9), R(34, -9), R(46, 0), R(34, 9), R(-40, 9)], fill=HULL, outline=(60, 38, 20))
    for k in range(-3, 4): d.line([R(k * 9, -9), R(k * 9 - 4, -20)], fill=(70, 44, 24), width=int(max(1, v.S(2 * s))))
    d.polygon([R(-6, -26), R(10, -26), R(14, 26), R(-10, 26)], fill=col)

def chain_line(img, v, t, a=1., broken=False):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    n = 26
    for i in range(n):
        u = i / (n - 1); x = lerp(CH_A[0], CH_B[0], u); y = lerp(CH_A[1], CH_B[1], u) + 6 * math.sin(u * math.pi)
        p = v.P(x, y); r = max(v.S(9), 7 * SS)
        d.ellipse((p[0] - r * 1.4, p[1] - r, p[0] + r * 1.4, p[1] + r), outline=A(CHAIN, a), width=int(max(3 * SS, v.S(4))))
    img.alpha_composite(lay)
    glow(img, v.P(*mid), v.S(160), (200, 220, 255), .25 * a)

def lock_icon(img, x, y, a, open_=False, col=YEL):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); x, y = x * SS, y * SS; s = SS
    d.rounded_rectangle((x - 40 * s, y - 10 * s, x + 40 * s, y + 50 * s), radius=8 * s, fill=A(col, a))
    dx = 30 * s if open_ else 0
    d.arc((x - 26 * s + dx, y - 50 * s, x + 26 * s + dx, y + 10 * s), 180, 360, fill=A(col, a), width=9 * s)
    d.line([(x - 26 * s + dx, y - 20 * s), (x - 26 * s + dx, y - 4 * s)], fill=A(col, a), width=9 * s)
    if not open_: d.line([(x + 26 * s, y - 20 * s), (x + 26 * s, y - 4 * s)], fill=A(col, a), width=9 * s)
    img.alpha_composite(lay)

def bulb(img, x, y, a):
    if a <= .01: return
    glow(img, (x * SS, y * SS), 90 * SS, (255, 230, 120), .7 * a)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); x, y = x * SS, y * SS; s = SS
    d.ellipse((x - 40 * s, y - 50 * s, x + 40 * s, y + 30 * s), fill=A((255, 230, 120), a)); d.rectangle((x - 18 * s, y + 26 * s, x + 18 * s, y + 52 * s), fill=A((160, 160, 170), a))
    img.alpha_composite(lay)

# ---------- yandan kesit (kütük + yokuş) ----------
def profile():
    pts = []
    for (x0, y0), (x1, y1) in zip(ROUTE[:-1], ROUTE[1:]):
        for k in range(30):
            u = k / 30; x, y = lerp(x0, x1, u), lerp(y0, y1, u)
            pts.append(max(0., float(E[int(np.clip(y, 0, E.shape[0] - 1)), int(np.clip(x, 0, E.shape[1] - 1))])))
    pts.append(0.); h = np.array(pts); h = np.convolve(np.pad(h, 6, mode="edge"), np.ones(13) / 13, "valid")
    h[:4] = 0; h[-4:] = 0; return h
PROF = profile(); PN = len(PROF)
def side_scene(t):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(img)
    for y in range(0, 1100): c = int(lerp(110, 200, y / 1100)); d.line([(0, y * SS), (W, y * SS)], fill=(c - 40, c, 230))
    p = clamp01((t - T_CEK) / max(1., en("joke") - T_CEK))                           # gemi ilerlemesi
    view0 = p * .55                                                                     # kamera yatay kayar
    def gx(i): return (i / (PN - 1) - view0) * 1080 * 1.9
    def gy(hm): return 1250 - hm * 5.0
    base = [(gx(i) * SS, gy(PROF[i]) * SS) for i in range(PN)]
    d.polygon([(base[0][0], H)] + base + [(base[-1][0], H)], fill=(110, 130, 80))
    d.rectangle((0, gy(0) * SS + 2, W, H), fill=(110, 130, 80))
    for xx0, xx1, yy in ((-1e9, gx(3), gy(0)), (gx(PN - 4), 1e9, gy(0))):
        d.rectangle((max(0, xx0 * SS), yy * SS, min(W, xx1 * SS), H), fill=(40, 120, 170))
    # kütükler
    lp = clamp01((t - T_KUT + .2) / 1.6) if t < T_CEK else 1
    for i in range(3, int((PN - 3) * lp)):
        if i % 2: continue
        x, y = gx(i), gy(PROF[i]); d.ellipse(((x - 9) * SS, (y - 12) * SS, (x + 9) * SS, (y + 2) * SS), fill=(140, 96, 52), outline=(80, 52, 28))
    # gemi
    if t > T_CEK - .3:
        i = 3 + p * (PN - 8); i0 = int(i); fr = i - i0
        hm = PROF[i0] * (1 - fr) + PROF[min(PN - 1, i0 + 1)] * fr
        slope = (PROF[min(PN - 1, i0 + 2)] - PROF[max(0, i0 - 2)]) * 5.0 / (4 * 1080 * 1.9 / (PN - 1))
        x, y = gx(i), gy(hm) - 22; ang = -math.atan(slope)
        class _V:
            z = 1
            def P(s, a, b): return (a * SS, b * SS)
            def S(s, l): return l * SS
        ship(ImageDraw.Draw(img), _V(), x, y, 3.0, ang, col=(225, 220, 205) if t > T_RUZ else SAIL)
        d = ImageDraw.Draw(img)
        for k in range(6):                                                              # çeken insanlar + halat
            hx = x + 150 + k * 46; hi = int(np.clip(i + (150 + k * 46) / (1080 * 1.9) * (PN - 1), 0, PN - 1)); hy = gy(PROF[hi])
            d.line([((x + 120) * SS, (y - 10) * SS), (hx * SS, (hy - 30) * SS)], fill=(200, 180, 140), width=2 * SS)
            d.ellipse(((hx - 7) * SS, (hy - 62) * SS, (hx + 7) * SS, (hy - 48) * SS), fill=(50, 40, 40)); d.line([(hx * SS, (hy - 48) * SS), ((hx + 6) * SS, (hy - 16) * SS)], fill=(50, 40, 40), width=8 * SS)
            d.line([((hx + 6) * SS, (hy - 16) * SS), ((hx + 14) * SS, hy * SS)], fill=(50, 40, 40), width=6 * SS)
    ptag = lambda txt, x, y, a, col=ORANGE, sz=30: sign(img, txt, x, y, a, col, sz, bg=(20, 16, 12)) if a > .01 else None
    ptag("YAĞLANMIŞ KÜTÜKLER", 300, 1330, vis(t, T_KUT, T_TEP, .3, .3))
    ptag("BOĞAZ", 120, 1190, vis(t, st("logs"), en("joke"), .3, .3), (110, 200, 240), 26); ptag("HALİÇ", 980, 1190, vis(t, T_TEP - .4, en("joke"), .3, .3), (110, 200, 240), 26)
    ptag("GALATA'NIN ARKASINDAKİ TEPELER", 540, 640, vis(t, T_TEP - .2, en("logs") + .1, .3, .3), GOLD, 34)
    telemetry(img, "Karadan geçiş", f"%{int(100 * p)}", vis(t, T_CEK, en("joke"), .3, .3))
    for k, (txt, tt, col) in enumerate((("RÜZGÂR: YOK", T_RUZ, WHITE), ("DALGA: YOK", T_DAL, (110, 200, 240)), ("YOKUŞ: VAR", T_YOK, RED))):
        ptag(txt, 540, 520 + k * 90, vis(t, tt, en("joke") + .2, .2, .3), col, 46)
    return img

def museum(t, a):
    img = Image.new("RGBA", (W, H), (24, 22, 26, 255)); d = ImageDraw.Draw(img)
    glow(img, (540 * SS, 820 * SS), 420 * SS, (255, 230, 180), .35); d = ImageDraw.Draw(img)
    d.rectangle((180 * SS, 520 * SS, 900 * SS, 1180 * SS), outline=(200, 210, 220), width=4 * SS)
    d.rectangle((160 * SS, 1180 * SS, 920 * SS, 1260 * SS), fill=(70, 60, 54))
    for k in range(4):
        cy = 640 + k * 130; cx = 540 + (k % 2) * 0
        if k % 2 == 0: d.ellipse(((cx - 90) * SS, (cy - 60) * SS, (cx + 90) * SS, (cy + 60) * SS), outline=(120, 110, 100), width=26 * SS)
        else: d.rounded_rectangle(((cx - 26) * SS, (cy - 80) * SS, (cx + 26) * SS, (cy + 80) * SS), radius=26 * SS, outline=(105, 96, 88), width=24 * SS)
    sign(img, "HALİÇ ZİNCİRİ · İSTANBUL MÜZELERİ", 540, 1330, 1, GOLD, 32)
    if a < 1: img.putalpha(img.getchannel("A").point(lambda q: int(q * a)))
    return img

def frame(t):
    if st("logs") - .1 <= t < en("joke") + .1:
        return finish(side_scene(t), t, cap_y=1580)
    v = V(t); img = tex_bg(TEX, v, 0, 0, 1)
    d = ImageDraw.Draw(img)
    # surlar
    wa = vis(t, T_SUR - .2, en("fall"), .3, .4)
    if wa > 0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.line([v.P(*p) for p in WALLS], fill=A(RED, wa), width=int(v.S(14)), joint="curve"); img.alpha_composite(lay)
        p = v.P(*WALLS[2]); sign(img, "HALİÇ SURLARI", p[0] / SS, p[1] / SS + 60, wa, RED, 32)
    chain_line(img, v, t, 1.)
    d = ImageDraw.Draw(img)
    # filo (Boğaz'da) – içeri geçince Haliç'te
    inside = t > T_GOR - .6 and not (t > T_DOL + .5)
    if not inside:
        for k in range(6):
            x = FLEET[0] + 120 - (k % 3) * 70 + (0 if t < st("idea") else 0); y = FLEET[1] + 260 + (k // 3) * 90 + 12 * math.sin(t * 1.5 + k)
            ship(d, v, x, y, 1.0, -1.9)
    else:
        for k in range(6):
            x, y = INSIDE[k % 3]; ship(d, v, x + (k // 3) * 60, y + (k // 3) * 30, 1.0, 2.6)
    # kanca: sen etiketi
    if t < st("break"):
        p = v.P(FLEET[0] + 120, FLEET[1] + 200); sign(img, "SEN", p[0] / SS, p[1] / SS, vis(t, T_SEN - .2, st("break"), .2, .3), ORANGE, 32)
        p = v.P(*mid); sign(img, "DEV DEMİR ZİNCİR", p[0] / SS + 120, p[1] / SS - 90, vis(t, T_ZIN, en("hook"), .2, .3), CHAIN, 34)
    # kırma denemesi
    if st("break") <= t <= en("break") + .3:
        u = (t - T_KIR) / 1.2
        bx = mid[0] + 140 - 120 * math.sin(clamp01(u) * math.pi) if u > 0 else mid[0] + 140
        ship(d, v, bx, mid[1] + 20, 1.2, math.pi)
        if 0.35 < u < .9:
            for k in range(14):
                q = random.Random(k); ang = q.uniform(0, 6.28); r = v.S(q.uniform(10, 60) * (u - .35) * 2)
                c = v.P(mid[0] + 20, mid[1] + 20); d.ellipse((c[0] + math.cos(ang) * r - 6, c[1] + math.sin(ang) * r - 6, c[0] + math.cos(ang) * r + 6, c[1] + math.sin(ang) * r + 6), fill=(255, 220, 120))
        xa = vis(t, T_OLM - .1, en("break") + .2, .15, .3)
        if xa > 0: stamp_text(img, "OLMUYOR", (W / 2, 760 * SS), FA, 150, fill=RED, alpha=xa, rot=6, scale=.7 + .3 * back((t - T_OLM) / .3))
    # fikir
    if st("idea") <= t <= en("idea") + .3:
        bulb(img, 540, 620, vis(t, st("idea") + .2, en("idea"), .3, .3))
        if t > T_ETR - .2:
            pts = [v.P(*p) for p in ROUTE]; glow_path(img, [(x / SS, y / SS) for x, y in pts], smooth((t - T_KARA + .3) / 1.4), GOLD, 6)
            p = v.P(*HILL); sign(img, "KARADAN!", p[0] / SS, p[1] / SS - 70, vis(t, T_KARA, en("idea"), .2, .3), GOLD, 44)
    # içeride
    if st("inside") <= t <= en("inside") + .3:
        pts = [v.P(*p) for p in ROUTE]; glow_path(img, [(x / SS, y / SS) for x, y in pts], 1, GOLD, 5, head=False)
        p = v.P(*INSIDE[0]); sign(img, "ZİNCİRİN ARKASINDA!", p[0] / SS, p[1] / SS - 80, vis(t, T_GOR - .2, T_KIL - .1, .3, .3), GOLD, 36)
        pm = v.P(*mid); lock_icon(img, pm[0] / SS + 40, pm[1] / SS - 140, vis(t, T_KIL - .1, en("inside"), .3, .3))
        if t > T_KIL: sign(img, "KİLİT SAĞLAM", pm[0] / SS + 40, pm[1] / SS - 40, vis(t, T_KIL, en("inside"), .3, .3), YEL, 32)
        ph = v.P(*HILL)
        if t > T_KAPI - .1: sign(img, "KAPI BURADAN AÇILDI", ph[0] / SS, ph[1] / SS - 70, vis(t, T_KAPI - .1, en("inside"), .3, .3), GREEN, 34)
    if st("fall") <= t: stamp_text(img, "29 MAYIS 1453", (W / 2, 760 * SS), FA, 130, fill=YEL, alpha=vis(t, T_29 - .2, en("fall"), .2, .3))
    # müze
    ma = vis(t, T_MUZ - .4, T_DOL - .4, .4, .4)
    if ma > 0: img.alpha_composite(museum(t, ma))
    if t > T_DOL - .3:
        pts = [v.P(*p) for p in ROUTE]; glow_path(img, [(x / SS, y / SS) for x, y in pts], smooth((t - T_DOL + .3) / 1.2), GOLD, 6)
    a = vis(t, 0, T_ZIN - .3, .01, .3)
    if a > 0:
        stamp_text(img, "ZİNCİRİ", (W / 2, 640 * SS), FA, 130, fill=WHITE, alpha=a)
        stamp_text(img, "NASIL GEÇERDİN?", (W / 2, 790 * SS), FA, 120, fill=YEL, alpha=a)
    return finish(img, t, cap_y=1580)

if __name__ == "__main__": main(frame)
