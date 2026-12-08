"""Video 19: Dünya'nın dönüşü aniden dursaydı (konsept 4) – 3D küre (globe3d) + 2.5D perspektif sokak. ib.py kullanır."""
import ib
from ib import *
import globe3d as G

PURPLE = (200, 150, 255); CYAN = (110, 200, 240)
IST = (41.0, 29.0)
# ---------- zamanlar ----------
T_IST = cue("hook", "istanbul"); T_DOG = cue("hook", "1260", "doğuya"); T_EKV = cue("hook", "ekvatorda", "ecuador"); T_1670 = cue("hook", "1670", "yetmiş", "altı")
T_DUR = cue("stop", "dursaydı"); T_SEN = cue("stop", "senaryo"); T_FIZ = cue("stop", "fizik")
T_SENF = cue("fly", "durmazsın"); T_BAG = cue("fly", "bağlı"); T_SAV = cue("fly", "savrulmaya"); T_UCAK = cue("fly", "uçağından")
T_HAVA = cue("wind", "hava"); T_RUZ = cue("wind", "rüzgâr", "rüzgar"); T_REK = cue("wind", "ölçülmüş"); T_4 = cue("wind", "dört")
T_OKY = cue("ocean", "okyanuslar"); T_DAL = cue("ocean", "dalgalar")
T_DON = cue("daynight", "dönmeden"); T_6G = cue("daynight", "gündüz"); T_6N = cue("daynight", "gece")
T_SIS = cue("bulge", "şişkin"); T_AKAR = cue("bulge", "akar"); T_KITA = cue("bulge", "kıta"); T_IKI = cue("bulge", "okyanus"); T_AVR = cue("bulge", "avrupa")
T_NEY = cue("end", "neyse"); T_YOL = cue("end", "yoluna")

STOP_T = T_DUR
def rot_at(t):
    """Dünya dönüş açısı: duruşa kadar dönüyor, sonra donuyor; finalde yeniden dönüyor."""
    w = 6.0
    if t < STOP_T: return w * t
    base = w * STOP_T + w * .25 * (1 - math.exp(-(t - STOP_T) * 8)) / 1    # ani fren
    if t > T_NEY + .5: base += w * (t - T_NEY - .5) * clamp01((t - T_NEY - .5) / 2)
    return base

# kamera anahtar kareleri: (t, lat0, lon0, dist, cy_px)
GK = [(0, 32, 26, 3.4, -80), (T_EKV - .2, 30, 28, 3.6, -80), (T_EKV + .8, 12, 30, 4.4, -80), (en("hook"), 12, 32, 4.4, -80),
      (st("stop"), 20, 30, 3.8, -80), (en("stop"), 20, 30, 3.6, -80),
      (st("wind"), 10, 20, 4.6, -100), (en("wind"), 10, 10, 4.6, -100), (st("ocean") + .3, 30, -20, 3.2, -100), (en("ocean"), 30, -5, 3.0, -100),
      (st("bulge"), 15, 20, 4.4, -100), (T_AVR - .3, 25, 20, 4.2, -100), (en("bulge"), 40, 15, 3.4, -100),
      (T_NEY + .4, 25, 25, 4.0, -80), (T_YOL, 32, 38, 3.4, -80), (TOTAL + 1, 32, 40, 3.4, -80)]
def gcam(t):
    for a, b in zip(GK[:-1], GK[1:]):
        if a[0] <= t <= b[0]:
            p = smooth((t - a[0]) / max(.01, b[0] - a[0]))
            return G.GlobeCam(lerp(a[1], b[1], p), lerp(a[2], b[2], p) + rot_at(t) * .7, lerp(a[3], b[3], p), fov=34, cy=lerp(a[4], b[4], p))
    a = GK[-1]; return G.GlobeCam(a[1], a[2] + rot_at(t) * .7, a[3], fov=34, cy=a[4])

def to_big(im): return im.resize((W, H), Image.BICUBIC).convert("RGBA")
def ptag(img, txt, x, y, a=1., col=ORANGE, size=30):
    if a > .01: sign(img, txt, x, y, a, col, size, bg=(16, 14, 22))

def globe_frame(t, **kw):
    cam = gcam(t); rot = rot_at(t)
    sun = (0.55, 0.35, 0.75)
    im = G.render(cam, rot=rot, sun=sun, **kw)
    return cam, rot, to_big(im)

# ---------- 2.5D sokak ----------
HZ = 820    # ufuk (1080 ölçeğinde)
def street(t):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(img)
    for y in range(0, HZ):                                       # gökyüzü
        c = int(lerp(90, 190, y / HZ)); d.line([(0, y * SS), (W, y * SS)], fill=(c - 40, c, 235))
    d.rectangle((0, HZ * SS, W, H), fill=(70, 74, 80))
    sh = 0
    if t > T_SAV - .2: sh = 10 * math.sin(t * 40) * clamp01((t - T_SAV + .2) / .3)
    vx = 540 + sh
    def pp(x, z):        # zemin noktası: x (dünya, m), z derinlik -> ekran
        k = 600 / (z + 6); return ((vx + x * k) * SS, (HZ + 1.6 * k * 60 / 6) * SS)
    for z in range(0, 80, 4):                                     # zemin ızgarası
        a, b = pp(-60, z), pp(60, z); d.line([a, b], fill=(84, 88, 96), width=SS * 2)
    for x in range(-60, 61, 6):
        d.line([pp(x, 0), pp(x, 80)], fill=(84, 88, 96), width=SS * 2)
    d.polygon([pp(-4, 0), pp(4, 0), pp(4, 80), pp(-4, 80)], fill=(54, 56, 62))
    # binalar (3D kutu: ön yüz + yan yüz + çatı)
    for side in (-1, 1):
        for i in range(7):
            z0 = 70 - i * 10; z1 = z0 - 7; x0 = side * 9; x1 = side * 22; hgt = 14 + (i * 7 % 10)
            fl = [pp(x0, z1), pp(x1, z1)]; fr = [pp(x0, z0), pp(x1, z0)]
            def up(p, z): k = 600 / (z + 6); return (p[0], p[1] - hgt * k * SS * .5)
            front = [fl[0], fl[1], up(fl[1], z1), up(fl[0], z1)]
            sidef = [fr[0], fl[0], up(fl[0], z1), up(fr[0], z0)]
            base_c = (200 - i * 8, 180 - i * 6, 160 - i * 5)
            d.polygon(sidef, fill=tuple(int(c * .75) for c in base_c)); d.polygon(front, fill=base_c)
            k = 600 / (z1 + 6)
            for wy in range(2, hgt - 2, 4):
                for wx in (.25, .6):
                    xx = lerp(fl[0][0], fl[1][0], wx); yy = fl[0][1] - wy * k * SS * .5
                    d.rectangle((xx - 4 * SS * k / 30, yy - 6 * SS * k / 30, xx + 4 * SS * k / 30, yy), fill=(60, 70, 90))
    # savrulan nesneler
    fly = clamp01((t - T_SAV + .2) / .2)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    objs = [("tree", -3, 10), ("car", 1, 14), ("person", -1.5, 6), ("car", 2.5, 24), ("tree", 3.5, 30), ("person", 0.5, 18), ("person", -2.5, 34), ("car", -2, 40)]
    for k, (kind, x, z) in enumerate(objs):
        speed = 40 + k * 7
        xx = x + (t - T_SAV) * speed * fly if t > T_SAV else x
        if t > T_SENF and kind == "person" and k == 2 and t < T_SAV: xx = x + (t - T_SENF) * 2
        px, py = pp(xx, z); s = 600 / (z + 6) / 30 * SS
        if px > W + 200 * SS: continue
        if fly > 0:
            for j in range(4): dl.line([(px - (20 + j * 30) * s * 3, py - (10 + j * 8) * s), (px - (60 + j * 30) * s * 3, py - (10 + j * 8) * s)], fill=(255, 255, 255, 120), width=int(3 * s))
        if kind == "tree":
            dl.rectangle((px - 3 * s, py - 40 * s, px + 3 * s, py), fill=(90, 60, 40)); dl.ellipse((px - 22 * s, py - 80 * s, px + 22 * s, py - 30 * s), fill=(50, 120, 60))
        elif kind == "car":
            c = CAR[k % 4]; dl.rounded_rectangle((px - 34 * s, py - 22 * s, px + 34 * s, py), radius=int(6 * s), fill=c); dl.rectangle((px - 18 * s, py - 36 * s, px + 16 * s, py - 20 * s), fill=c)
            for wx in (-20, 20): dl.ellipse((px + wx * s - 8 * s, py - 8 * s, px + wx * s + 8 * s, py + 8 * s), fill=(20, 20, 20))
        else:
            col = ORANGE if k == 2 else (40, 40, 48)
            dl.ellipse((px - 7 * s, py - 62 * s, px + 7 * s, py - 48 * s), fill=col); dl.rounded_rectangle((px - 10 * s, py - 48 * s, px + 10 * s, py - 16 * s), radius=int(4 * s), fill=col)
            dl.line([(px - 4 * s, py - 16 * s), (px - 8 * s, py)], fill=col, width=int(5 * s)); dl.line([(px + 4 * s, py - 16 * s), (px + 8 * s, py)], fill=col, width=int(5 * s))
            if k == 2: sign(lay, "SEN", px / SS, (py - 80 * s) / SS, 1, ORANGE, 30, bg=(16, 14, 22))
    img.alpha_composite(lay)
    # uçak
    if t > T_UCAK - .3:
        u = (t - T_UCAK + .3) / 3.0; px = lerp(-200, 1300, u * .6) * SS; py = 330 * SS
        d = ImageDraw.Draw(img); s = SS * 1.2
        d.polygon([(px - 80 * s, py), (px + 80 * s, py - 6 * s), (px + 95 * s, py), (px + 80 * s, py + 6 * s)], fill=(235, 238, 244))
        d.polygon([(px - 10 * s, py), (px + 20 * s, py), (px - 30 * s, py + 50 * s)], fill=(210, 214, 222)); d.polygon([(px - 70 * s, py), (px - 55 * s, py), (px - 75 * s, py - 30 * s)], fill=(210, 214, 222))
        ptag(img, "UÇAK ≈ 900 KM/SA", px / SS, py / SS - 60, vis(t, T_UCAK - .2, en("fly"), .2, .3), WHITE)
    return img
CAR = [(220, 60, 50), (60, 120, 200), (240, 200, 60), (230, 230, 230)]

def wind_lines(img, cam, rot, t, a):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(3); n = 260
    lat = rng.uniform(-65, 65, n); lon0 = rng.uniform(-180, 180, n); sp = 30 + 60 * np.cos(np.radians(lat))
    lon = lon0 + (t * sp) % 360
    for k in range(n):
        lons = np.array([lon[k] - 12 * np.cos(np.radians(lat[k])), lon[k]])
        x, y, v = cam.project(np.array([lat[k], lat[k]]), lons, rot, 1.03)
        if v.all(): d.line([(x[0] * SS, y[0] * SS), (x[1] * SS, y[1] * SS)], fill=(235, 245, 255, int(200 * a)), width=SS * 2)
    img.alpha_composite(lay)

def orbit_scene(t):
    img = Image.new("RGBA", (W, H), (4, 6, 14, 255)); d = ImageDraw.Draw(img)
    rng = np.random.default_rng(9)
    for _ in range(500): x, y = rng.integers(0, W), rng.integers(0, H); d.point((x, y), fill=(200, 200, 220))
    cx, cy, rx, ry = 540, 900, 380, 230
    d.ellipse(((cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS), outline=(90, 110, 160), width=SS * 2)
    glow(img, (cx * SS, cy * SS), 150 * SS, (255, 200, 80), .8); d = ImageDraw.Draw(img)
    d.ellipse(((cx - 60) * SS, (cy - 60) * SS, (cx + 60) * SS, (cy + 60) * SS), fill=(255, 220, 110))
    ang = (t - st("daynight")) / max(1, en("daynight") - st("daynight")) * 2 * math.pi + math.pi / 2
    ex, ey = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
    sdir = np.array([cx - ex, -(cy - ey) * 2.5, 260.]); sdir /= np.linalg.norm(sdir)
    cam = G.GlobeCam(10, 0, 3.0, fov=40, w=220, h=220)
    gi = G.render(cam, rot=0, sun=tuple(sdir), stars=False, night=.08)
    gi = gi.resize((220 * SS, 220 * SS), Image.BICUBIC)
    img.alpha_composite(gi, (int(ex * SS - gi.width / 2), int(ey * SS - gi.height / 2)))
    lit = sdir[2] > 0 and sdir[0] * 0 + 1
    day = math.cos(ang) < 0
    stamp_text(img, "6 AY GÜNDÜZ" if math.sin(ang) > 0 else "6 AY GECE", (W / 2, 520 * SS), FA, 110, fill=YEL if math.sin(ang) > 0 else (150, 170, 255), alpha=vis(t, T_DON, en("daynight"), .3, .3))
    ptag(img, "DÜNYA DÖNMÜYOR", 540, 1180, vis(t, st("daynight"), en("daynight"), .3, .3), PURPLE, 36)
    return img

def frame(t):
    s0 = st("fly"); s1 = en("fly")
    if s0 <= t < s1 + .2:
        img = street(t)
        ptag(img, "1.260 KM/SA →", 540, 600, vis(t, T_SAV, s1, .2, .3), RED, 46)
        if t < T_SAV: ptag(img, "SENARYO", 540, 560, vis(t, s0, T_SAV, .2, .2), PURPLE, 36)
        return finish(img, t, cap_y=1580)
    if st("daynight") - .2 <= t < en("daynight") + .2:
        return finish(orbit_scene(t), t, cap_y=1580)
    kw = {}
    if st("ocean") <= t <= en("ocean") + .4: kw["wave"] = ((t - st("ocean")) * 25, vis(t, st("ocean"), en("ocean"), .3, .4))
    if st("bulge") <= t:
        kw["bulge"] = .22 * (1 - smooth((t - T_AKAR + .2) / 1.5)) * vis(t, st("bulge"), en("bulge"), .4, .01)
        kw["morph"] = smooth((t - T_AKAR) / 2.5) * (1 - smooth((t - T_NEY) / 1.5))
    cam, rot, img = globe_frame(t, **kw)
    # sarsıntı + flaş
    if T_DUR - .05 <= t <= en("stop"):
        sh = int(14 * SS * math.sin(t * 60) * clamp01(1 - (t - T_DUR) / 1.2)) if t > T_DUR else 0
        if sh: img = ImageChops_offset(img, sh)
        fa = clamp01(1 - (t - T_DUR) / .5) if t > T_DUR else 0
        if fa > 0: img.alpha_composite(Image.new("RGBA", img.size, (255, 40, 40, int(120 * fa))))
        stamp_text(img, "DUR!", (W / 2, 560 * SS), FA, 200, fill=RED, alpha=vis(t, T_DUR, T_SEN - .1, .1, .3), scale=.6 + .4 * back((t - T_DUR) / .3))
        ptag(img, "SENARYO · FİZİK GERÇEK", 540, 600, vis(t, T_SEN, en("stop"), .2, .3), PURPLE, 38)
    # İstanbul iğnesi + hız
    pin_a = vis(t, T_IST - .2, en("hook"), .3, .3) + vis(t, T_NEY + .5, TOTAL, .3, .2) + vis(t, 0, T_IST, .01, .2)
    if pin_a > 0:
        x, y, v = cam.project(IST[0], IST[1], rot, 1.0)
        if v:
            d = ImageDraw.Draw(img); X, Y = x * SS, y * SS
            d.ellipse((X - 12 * SS, Y - 12 * SS, X + 12 * SS, Y + 12 * SS), fill=ORANGE, outline=WHITE, width=3 * SS)
            ptag(img, "SEN · İSTANBUL", x, y - 50, min(1, pin_a))
            if t > T_DOG - .2 and (t < T_EKV or t > T_NEY):
                x2, y2, v2 = cam.project(IST[0], IST[1] + 14, rot, 1.0)
                lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
                dl.line([(X, Y), (x2 * SS, y2 * SS)], fill=(255, 80, 60, 255), width=7 * SS)
                dl.polygon([(x2 * SS + 18 * SS, y2 * SS), (x2 * SS - 6 * SS, y2 * SS - 14 * SS), (x2 * SS - 6 * SS, y2 * SS + 14 * SS)], fill=(255, 80, 60, 255))
                img.alpha_composite(lay)
                n = int(1260 * clamp01((t - T_DOG + .2) / .8)) if t < T_EKV else 1260
                stamp_text(img, f"{n:,}".replace(",", ".") + " KM/SA", (W / 2, 520 * SS), FA, 120, fill=YEL)
    # ekvator halkası
    ea = vis(t, T_EKV - .1, en("hook") + .2, .3, .3) + vis(t, T_RUZ, en("wind"), .3, .3)
    if ea > 0:
        lons = np.arange(-180, 181, 3); x, y, v = cam.project(np.zeros_like(lons, dtype=float), lons.astype(float), rot, 1.005)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(len(lons) - 1):
            if v[i] and v[i + 1]: dl.line([(x[i] * SS, y[i] * SS), (x[i + 1] * SS, y[i + 1] * SS)], fill=(255, 210, 63, int(255 * min(1, ea))), width=6 * SS)
        img.alpha_composite(lay)
        if t < en("hook") + .3: stamp_text(img, "EKVATOR: 1.670 KM/SA", (W / 2, 520 * SS), FA, 100, fill=YEL, alpha=min(1, ea))
    # rüzgâr
    if st("wind") <= t <= en("wind") + .3:
        wa = vis(t, T_HAVA - .1, en("wind"), .3, .3)
        wind_lines(img, cam, rot, t, wa)
        if t > T_RUZ: stamp_text(img, "RÜZGÂR 1.670 KM/SA", (W / 2, 500 * SS), FA, 100, fill=WHITE, alpha=vis(t, T_RUZ, en("wind"), .2, .3))
        ba = vis(t, T_REK - .1, en("wind"), .3, .3)
        if ba > 0:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            g = smooth((t - T_REK) / .8); x0 = 140 * SS
            dl.rectangle((x0, 1300 * SS, x0 + 800 * SS * .245 * g, 1350 * SS), fill=(110, 200, 240, int(255 * ba)))
            dl.rectangle((x0, 1380 * SS, x0 + 800 * SS * g, 1430 * SS), fill=(230, 60, 50, int(255 * ba)))
            img.alpha_composite(lay)
            ptag(img, "REKOR: 408 KM/SA", 330, 1270, ba, CYAN, 30); ptag(img, "DURAN DÜNYA: 1.670", 760, 1460, ba, RED, 30)
        if t > T_4: stamp_text(img, "×4", (W / 2, 640 * SS), FA, 170, fill=RED, alpha=vis(t, T_4, en("wind"), .2, .3), scale=.7 + .3 * back((t - T_4) / .3))
    if st("ocean") <= t <= en("ocean") + .3:
        ptag(img, "OKYANUS DOĞUYA YÜRÜYOR →", 540, 520, vis(t, T_OKY, en("ocean"), .3, .3), CYAN, 40)
        if t > T_DAL: stamp_text(img, "DEV DALGALAR", (W / 2, 640 * SS), FA, 120, fill=WHITE, alpha=vis(t, T_DAL, en("ocean"), .2, .3))
    if st("bulge") <= t <= en("bulge") + .3:
        ptag(img, "EKVATOR ŞİŞKİN (ABARTILI)", 540, 520, vis(t, T_SIS - .1, T_AKAR, .3, .3), YEL, 38)
        ptag(img, "SULAR KUTUPLARA", 540, 520, vis(t, T_AKAR, T_KITA - .1, .3, .3), CYAN, 40)
        ptag(img, "EKVATORDA DEV KITA", 540, 1300, vis(t, T_KITA, en("bulge"), .3, .3), (220, 190, 140), 40)
        ptag(img, "KUZEY OKYANUSU", 540, 520, vis(t, T_IKI, T_AVR - .1, .3, .3), CYAN, 40)
        ptag(img, "AVRUPA SULAR ALTINDA", 540, 520, vis(t, T_AVR, en("bulge"), .3, .3), RED, 44)
        ptag(img, "TEMSİLÎ · ESRİ MODELİ", 540, 1420, vis(t, T_AKAR, en("bulge"), .3, .3), WHITE, 24)
    a = vis(t, 0, T_IST - .3, .01, .3)
    if a > 0:
        stamp_text(img, "DÜNYA", (W / 2, 480 * SS), FA, 130, fill=WHITE, alpha=a)
        stamp_text(img, "DURSAYDI?", (W / 2, 630 * SS), FA, 160, fill=YEL, alpha=a)
    return finish(img, t, cap_y=1580)

def ImageChops_offset(img, dx):
    out = Image.new("RGBA", img.size, (0, 0, 0, 255)); out.paste(img, (dx, 0)); return out

if __name__ == "__main__": main(frame)
