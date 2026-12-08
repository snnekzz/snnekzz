"""Video 18: Boğaz Köprüsü olmasaydı (konsept 3) – yandan Boğaz kesiti, 1 birim = 1 m (yatay). ib.py kullanır."""
import ib, os
from ib import *

X0, Y0, X1, Y1, PX = -1900, -2200, 1900, 1700, 2
SHORE = 640
def ground_y(x):
    ax = abs(x)
    if ax < SHORE: return None
    return -6 - (ax - SHORE) * .09 - 18 * math.sin(ax / 90) * min(1, (ax - SHORE) / 300)
def make_tex():
    Wt, Ht = (X1 - X0) * PX, (Y1 - Y0) * PX
    ys = (np.arange(Ht) / PX + Y0)[:, None]
    sky = np.array((110, 165, 215.)) + (np.array((215, 228, 238.)) - np.array((110, 165, 215.))) * np.clip((ys + 1500) / 1500, 0, 1)[..., None]
    sea = np.array((40, 120, 160.)) + (np.array((10, 40, 70.)) - np.array((40, 120, 160.))) * np.clip(ys / 900, 0, 1)[..., None]
    img = np.where((ys < 0)[..., None], np.broadcast_to(sky, (Ht, Wt, 3)), np.broadcast_to(sea, (Ht, Wt, 3)))
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    P = lambda x, y: ((x - X0) * PX, (y - Y0) * PX)
    random.seed(4)
    for side in (-1, 1):
        xs = np.arange(SHORE, 1901, 10)
        pts = [P(side * x, ground_y(side * x)) for x in xs]
        d.polygon([P(side * SHORE, 40)] + pts + [P(side * 1900, 40)], fill=(96, 120, 76))
        for x in range(SHORE + 30, 1900, 34):                     # evler
            gy = ground_y(side * x); h = random.uniform(16, 40); w = random.uniform(18, 28); c = random.choice(((226, 214, 196), (210, 190, 170), (236, 228, 214), (200, 170, 150)))
            d.rectangle((*P(side * x - w / 2, gy - h), *P(side * x + w / 2, gy + 4)), fill=c)
            d.polygon([P(side * x - w / 2 - 2, gy - h), P(side * x, gy - h - 10), P(side * x + w / 2 + 2, gy - h)], fill=(160, 80, 60))
    im.save("tex20.png")
if not os.path.exists("tex20.png"): make_tex()
TEX = Image.open("tex20.png")

# ---------- zamanlar ----------
T_YOK = cue("hook", "yok"); T_NE = cue("hook", "yaparsın"); T_1973a = cue("ferry", "1973", "dokuz"); T_VAP = cue("ferry", "vapurla"); T_KUY = cue("ferry", "kuyruklar")
T_DAR = cue("darius", "darius"); T_GEM = cue("darius", "gemilerden"); T_TEK = cue("darius", "şeritli", "tek")
T_ACI = cue("build", "açılıyor"); T_UC = cue("build", "üç", "yılda"); T_UZ = cue("build", "uzunluğu"); T_KUL = cue("build", "kulesi"); T_GEMI = cue("build", "gemiler"); T_64 = cue("build", "64", "altmış")
T_YUR = cue("walk", "yürüyerek"); T_1978 = cue("walk", "1978", "yetmiş"); T_32 = cue("traffic", "32", "otuz"); T_BUG = cue("traffic", "bugün"); T_200 = cue("traffic", "200", "yüz"); T_ALTI = cue("traffic", "altı")
T_OLM = cue("whatif", "olmasaydı"); T_HER = cue("whatif", "sabah", "araç"); T_DIG = cue("whatif", "diğer"); T_TUN = cue("whatif", "tüneller"); T_VKUY = cue("whatif", "kuyruğu")
T_SEN = cue("end", "sen"); T_BEK = cue("end", "beklerdin")

ib.K = [(0, 760, -120, 1.5), (T_NE + .2, 760, -120, 1.5), (st("ferry") + 1, 380, -150, .95), (en("ferry"), 400, -150, .95),
        (st("darius") + .8, 100, -150, .85), (en("darius"), 100, -150, .85), (st("build") + 1, 0, -260, .66), (en("build"), 0, -260, .66),
        (st("walk") + .6, -150, -200, 1.4), (en("walk"), -100, -200, 1.4), (st("traffic") + .6, 0, -220, .9), (en("traffic"), 0, -220, .9),
        (st("whatif") + .6, 300, -240, .7), (en("whatif"), 300, -240, .7), (T_SEN + .3, 760, -120, 1.5), (TOTAL + 1, 760, -120, 1.5)]
ib.HUD_ITEMS = [(st("build") + .3, T_KUL - .2, "Kuleler", "2 kule"), (T_KUL - .2, T_GEMI - .2, "Ana açıklık", "1.074 m"),
                (T_UZ - .1, T_KUL - .2, "Toplam uzunluk", "1.560 m"), (T_GEMI - .2, en("build"), "Deniz yüksekliği", "64 m"),
                (st("traffic"), T_200 + .5, "Günlük araç", "200.000")]
ib.HUD_ITEMS.sort(key=lambda x: x[0])
ib.ENT.update({k: (110, 200, 240) for k in ("boğazı", "vapurla", "vapurlar", "vapur", "gemilerden", "gemiler", "denizden")})
ib.ENT.update({k: YEL for k in ("köprü", "köprüden", "köprüyle", "köprüler", "darius")})
ib.ENT.update({k: RED for k in ("yok", "kapatıldı", "kuyruklar", "kuyruğu", "olmasaydı")})
ib.ENT.update({"sen": ORANGE, "üsküdardasın": ORANGE, "üsküdarda": ORANGE})

TW = 537; TH = -330; DECK = -128; ANCH = 780     # dikeyde 2x abartı (temsilî)
CAR_COLS = [(220, 60, 50), (60, 120, 200), (240, 200, 60), (230, 230, 230), (60, 160, 90), (40, 40, 46)]

def kisi(d, v, x, y, s=1., col=(40, 40, 46), kol=0., spear=False):
    d.ellipse((*v.P(x - 10 * s, y - 70 * s), *v.P(x + 10 * s, y - 50 * s)), fill=col)
    d.rounded_rectangle((*v.P(x - 14 * s, y - 50 * s), *v.P(x + 14 * s, y - 14 * s)), radius=int(max(1, v.S(6 * s))), fill=col)
    for sx in (-1, 1):
        d.line([v.P(x + sx * 14 * s, y - 46 * s), v.P(x + sx * 28 * s, y - 28 * s - 22 * s * kol)], fill=col, width=int(max(1, v.S(6 * s))))
        d.line([v.P(x + sx * 7 * s, y - 14 * s), v.P(x + sx * 10 * s, y)], fill=col, width=int(max(1, v.S(7 * s))))
    if spear: d.line([v.P(x + 26 * s, y), v.P(x + 26 * s, y - 100 * s)], fill=(120, 100, 70), width=int(max(1, v.S(3 * s))))

def car(d, v, x, y, c, s=1.):
    d.rounded_rectangle((*v.P(x - 9 * s, y - 7 * s), *v.P(x + 9 * s, y)), radius=int(max(1, v.S(2 * s))), fill=c)
    d.rectangle((*v.P(x - 5 * s, y - 11 * s), *v.P(x + 5 * s, y - 7 * s)), fill=c)

def ferry(d, v, x, y=0, s=1., cars=6):
    d.polygon([v.P(x - 70 * s, y - 10 * s), v.P(x + 70 * s, y - 10 * s), v.P(x + 60 * s, y + 6 * s), v.P(x - 60 * s, y + 6 * s)], fill=(236, 236, 240), outline=(60, 60, 70))
    d.rectangle((*v.P(x - 30 * s, y - 34 * s), *v.P(x + 30 * s, y - 22 * s)), fill=(236, 236, 240), outline=(60, 60, 70))
    d.rectangle((*v.P(x - 4 * s, y - 50 * s), *v.P(x + 4 * s, y - 34 * s)), fill=(200, 40, 40))
    for k in range(cars): car(d, v, x - 50 * s + k * 20 * s, y - 10 * s, CAR_COLS[k % 6], s)

def queue(d, v, n, x0=SHORE + 20, dirn=1):
    for k in range(int(n)):
        x = x0 + dirn * k * 44; gy = ground_y(x)
        if gy is None: continue
        car(d, v, x, gy, CAR_COLS[k % 6], 2.0)

def bridge(d, v, tower=1., cable=1., deck=1., col=(214, 220, 228), dash=False, alpha=1.):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); A_ = lambda c: c + (int(255 * alpha),)
    for sx in (-1, 1):
        th = TH * tower
        if tower > 0:
            dl.rectangle((*v.P(sx * TW - 16, th), *v.P(sx * TW + 16, 8)), fill=A_(col)); dl.rectangle((*v.P(sx * TW - 22, th - 10), *v.P(sx * TW + 22, th + 6)), fill=A_(col))
            dl.rectangle((*v.P(sx * TW - 10, DECK - 4), *v.P(sx * TW + 10, DECK + 4)), fill=A_(col))
    if cable > 0:
        pts = []
        for i in range(0, 101):
            u = i / 100; x = -TW + 2 * TW * u; y = TH + (DECK - 6 - TH) * (1 - (2 * u - 1) ** 2)
            pts.append((x, y))
        n = int(len(pts) * cable)
        if n > 1: dl.line([v.P(*p) for p in pts[:n]], fill=A_((150, 156, 170)), width=int(max(1, v.S(7))))
        for sx in (-1, 1):
            k = clamp01(cable * 1.5 - .5)
            if k > 0: dl.line([v.P(sx * TW, TH), v.P(sx * lerp(TW, ANCH, k), lerp(TH, ground_y(sx * ANCH) or -40, k))], fill=A_((150, 156, 170)), width=int(max(1, v.S(7))))
        for i in range(1, 40):
            x = -TW + 2 * TW * i / 40; u = i / 40
            if u > cable: break
            y = TH + (DECK - 6 - TH) * (1 - (2 * u - 1) ** 2)
            dl.line([v.P(x, y), v.P(x, DECK)], fill=A_((170, 176, 186)), width=int(max(1, v.S(2))))
    if deck > 0:
        w = ANCH * deck
        if dash:
            for x in range(int(-w), int(w), 40): dl.rectangle((*v.P(x, DECK - 3), *v.P(x + 22, DECK + 4)), fill=A_(col))
        else:
            dl.rectangle((*v.P(-w, DECK - 10), *v.P(w, DECK + 12)), fill=A_(col)); dl.rectangle((*v.P(-w, DECK + 6), *v.P(w, DECK + 12)), fill=A_((150, 156, 166)))
    return lay

def pontoon(d, v, p):
    n = int(30 * p)
    for k in range(n):
        x = -620 + k * 43
        d.ellipse((*v.P(x - 24, -18), *v.P(x + 24, 12)), fill=(120, 80, 44), outline=(70, 44, 22))
    if p >= 1: d.rectangle((*v.P(-640, -12), *v.P(640, -6)), fill=(170, 130, 80))

def no_walk_sign(img, x, y, a, r=110):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); x, y, r = x * SS, y * SS, r * SS
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(255 * a)), outline=A(RED, a), width=int(r * .18))
    k = r / 60
    d.ellipse((x - 8 * k, y - 40 * k, x + 8 * k, y - 24 * k), fill=(20, 20, 20, int(255 * a)))
    d.line([(x, y - 22 * k), (x - 4 * k, y + 10 * k)], fill=(20, 20, 20, int(255 * a)), width=int(9 * k))
    d.line([(x - 4 * k, y + 10 * k), (x - 16 * k, y + 36 * k)], fill=(20, 20, 20, int(255 * a)), width=int(8 * k)); d.line([(x - 4 * k, y + 10 * k), (x + 12 * k, y + 36 * k)], fill=(20, 20, 20, int(255 * a)), width=int(8 * k))
    d.line([(x - 16 * k, y - 8 * k), (x + 16 * k, y - 4 * k)], fill=(20, 20, 20, int(255 * a)), width=int(7 * k))
    d.line([(x - r * .7, y - r * .7), (x + r * .7, y + r * .7)], fill=A(RED, a), width=int(r * .16))
    img.alpha_composite(lay)

def clock(img, a):
    if a <= .01: return
    sign(img, "⏰ 08:00".replace("⏰ ", ""), 880, 420, a, YEL, 64)

def frame(t):
    v = V(t); img = tex_bg(TEX, v, X0, Y0, PX); d = ImageDraw.Draw(img)
    whatif = vis(t, T_OLM - .2, en("whatif") + .2, .5, .6)
    # köprü
    if st("build") <= t < T_OLM + .2:
        tw = smooth((t - st("build") - .2) / 1.6); cb = smooth((t - T_UC) / 2.0); dk = smooth((t - T_UZ) / 2.2)
        if t > en("build"): tw = cb = dk = 1
        img.alpha_composite(bridge(d, v, tw, cb, dk))
    elif T_OLM + .2 <= t < T_SEN:
        img.alpha_composite(bridge(d, v, 1, 1, 1, col=(190, 150, 230), dash=True, alpha=1 - .6 * whatif))
    d = ImageDraw.Draw(img)
    # vapur + kuyruk (hook, ferry, whatif, end)
    fv = vis(t, 0, st("darius") + .2, .01, .4) + vis(t, T_VKUY - .5, TOTAL, .4, .2)
    if fv > 0:
        u = (t * .06) % 2; x = lerp(560, -560, u if u < 1 else 2 - u)
        ferry(d, v, x, 0, 2.4)
        n = 6 if t < T_KUY else 6 + 18 * clamp01((t - T_KUY) / 1.5)
        if t > T_VKUY - .5: n = 24 + 10 * clamp01((t - T_VKUY) / 1.5)
        queue(d, v, n)
        tag = lambda txt, x, y, a, col=ORANGE: (sign(img, txt, v.P(x, y)[0] / SS, v.P(x, y)[1] / SS, a, col, 30, bg=(20, 16, 12)) if a > .01 else None)
        tag("Araba vapuru", x, -150, vis(t, T_VAP, en("ferry"), .3, .3))
        tag("Kuyruk", SHORE + 200, -110, vis(t, T_KUY, en("ferry"), .3, .3) + vis(t, T_VKUY, en("whatif"), .3, .3), RED)
        d = ImageDraw.Draw(img)
    # sen karakteri
    sx = SHORE + 20 - 30; sy = ground_y(SHORE + 20) or -10
    sa = 1 if (t < st("ferry") + 1 or t > T_SEN - .5) else 0
    if sa: kisi(d, v, sx - 10, sy, .9, (230, 120, 30), kol=.6 if t < T_NE else 0)
    if t < st("ferry") + 1 or t > T_SEN - .3:
        p = v.P(sx - 10, sy - 90); sign(img, "SEN", p[0] / SS, p[1] / SS, 1 if t < st("ferry") + .6 or t > T_SEN else .0, ORANGE, 30, bg=(20, 16, 12))
        sign(img, "08:00", 880, 520, 1, YEL, 70)
    if t < st("ferry") + .6:
        p = v.P(-300, -60); sign(img, "KÖPRÜ YOK", p[0] / SS, p[1] / SS, vis(t, T_YOK - .1, st("ferry") + .4, .2, .3), RED, 44)
    if T_1973a - .2 <= t <= en("ferry"): stamp_text(img, "1973 ÖNCESİ", (W / 2, 760 * SS), FA, 120, fill=WHITE, alpha=vis(t, T_1973a - .2, en("ferry"), .2, .3))
    # Darius
    if st("darius") <= t <= en("darius") + .4:
        da = vis(t, st("darius"), en("darius"), .3, .4)
        pontoon(d, v, clamp01((t - T_GEM + .3) / 1.4))
        if t > T_GEM + .8:
            for k in range(12):
                x = 620 - ((t - T_GEM - .8) * 140 + k * 110) % 1300
                kisi(d, v, x, -12, 1.1, (90, 40, 30), spear=True)
        if t > T_DAR - .2: stamp_text(img, "DARİUS · 2.500 YIL ÖNCE", (W / 2, 760 * SS), FA, 80, fill=YEL, alpha=vis(t, T_DAR - .2, T_TEK - .3, .2, .3))
        sign(img, "TEK ŞERİT · ÜCRETSİZ · SADECE ASKER", 540, 760, vis(t, T_TEK, en("darius") + .2, .2, .3), YEL, 40)
        d = ImageDraw.Draw(img)
    # inşaat yazıları + gemi
    if st("build") <= t <= en("build") + .3:
        if t < T_UC + .5: stamp_text(img, "1973", (W / 2, 760 * SS), FA, 160, fill=YEL, alpha=vis(t, st("build"), T_UC + .2, .2, .3))
        ga = vis(t, T_GEMI - .3, en("build") + .2, .3, .3)
        if ga > 0:
            gx = lerp(-900, 900, clamp01((t - T_GEMI + .3) / 4.5))
            d.polygon([v.P(gx - 140, -24), v.P(gx + 140, -24), v.P(gx + 120, 10), v.P(gx - 120, 10)], fill=(70, 70, 80))
            d.rectangle((*v.P(gx - 50, -80), *v.P(gx + 60, -24)), fill=(230, 230, 230)); d.rectangle((*v.P(gx + 20, -104), *v.P(gx + 40, -80)), fill=(200, 60, 40))
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.line([v.P(300, 0), v.P(300, DECK)], fill=A(YEL, ga), width=int(v.S(4)))
            for yy in (0, DECK): dl.line([v.P(285, yy), v.P(315, yy)], fill=A(YEL, ga), width=int(v.S(4)))
            img.alpha_composite(lay); p = v.P(400, DECK / 2); stamp_text(img, "64 m", p, FA, 70, fill=YEL, alpha=ga)
            d = ImageDraw.Draw(img)
        ka = vis(t, T_KUL, T_GEMI - .4, .3, .3)
        if ka > 0:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.line([v.P(-TW, TH - 50), v.P(TW, TH - 50)], fill=A(YEL, ka), width=int(v.S(4)))
            img.alpha_composite(lay); p = v.P(0, TH - 90); stamp_text(img, "1.074 m", p, FA, 70, fill=YEL, alpha=ka)
    # yaya
    if st("walk") <= t <= en("walk") + .4:
        wa = vis(t, st("walk"), T_1978 + .4, .3, .6)
        if wa > 0:
            for k in range(8):
                x = -400 + ((t * 30 + k * 90) % 760)
                kisi(d, v, x, DECK - 10, .7, (50, 50, 60))
        no_walk_sign(img, 540, 760, vis(t, T_1978 - .1, en("walk") + .2, .2, .3))
        d = ImageDraw.Draw(img)
    # trafik
    if st("traffic") <= t < T_OLM + .3:
        dens = 8 if t < T_200 - .2 else 8 + 40 * clamp01((t - T_200 + .2) / 1.2)
        for k in range(int(dens)):
            x = -ANCH + ((t * 160 + k * (2 * ANCH / dens)) % (2 * ANCH))
            car(d, v, x, DECK - 10, CAR_COLS[k % 6], 2.6)
        if t >= T_32 - .1:
            n = 32000 if t < T_200 - .2 else int(lerp(32000, 200000, smooth((t - T_200 + .2) / 1.0)))
            stamp_text(img, f"{n:,}".replace(",", ".") + " ARAÇ/GÜN", (W / 2, 760 * SS), FA, 90, fill=YEL, alpha=vis(t, T_32 - .1, en("traffic"), .2, .3))
        if t >= T_ALTI - .1: stamp_text(img, "×6", (W / 2, 900 * SS), FA, 150, fill=RED, alpha=vis(t, T_ALTI - .1, en("traffic"), .2, .3), scale=.7 + .3 * back((t - T_ALTI) / .3))
    # varsayım
    if whatif > 0:
        lay = Image.new("RGBA", img.size, (120, 60, 200, int(50 * whatif))); img.alpha_composite(lay)
        sign(img, "VARSAYIM", 540, 640, whatif, (200, 150, 255), 44, bg=(40, 20, 70))
        if t > T_HER - .1: stamp_text(img, "200.000 ARAÇ", (W / 2, 780 * SS), FA, 110, fill=YEL, alpha=vis(t, T_HER - .1, en("whatif"), .2, .3))
        for k, (txt, tt, ang) in enumerate((("FSM KÖPRÜSÜ", T_DIG, -60), ("YAVUZ SULTAN SELİM", T_DIG + .5, -30), ("TÜNELLER", T_TUN, 20), ("VAPUR", T_VKUY, 60))):
            a = vis(t, tt, en("whatif"), .25, .3)
            if a <= 0: continue
            ox, oy = 700 * SS, 1100 * SS; ex, ey = ox + math.cos(math.radians(ang - 90)) * 330 * SS - 300 * SS, oy + math.sin(math.radians(ang - 90)) * 330 * SS
            ex = 160 * SS + k * 0 + (k * 250 * SS); ey = 960 * SS + (k % 2) * 120 * SS
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.line([(ox, oy), (ex, ey + 40 * SS)], fill=A((200, 150, 255), a), width=int(6 * SS))
            img.alpha_composite(lay); sign(img, txt, ex / SS, ey / SS, a, (200, 150, 255), 30, bg=(40, 20, 70))
    # kanca başlığı
    a = vis(t, 0, T_YOK - .3, .01, .3)
    if a > 0:
        stamp_text(img, "BOĞAZ KÖPRÜSÜ", (W / 2, 720 * SS), FA, 110, fill=WHITE, alpha=a)
        stamp_text(img, "OLMASAYDI?", (W / 2, 870 * SS), FA, 150, fill=YEL, alpha=a)
    return finish(img, t, cap_y=1580)

if __name__ == "__main__": main(frame)
