"""Video 21: Kombi nasıl çalışır (konsept 1) – banyo + kombinin içine dalan kesit. ib.py kullanır."""
import ib
from ib import *

BLUE_W = (80, 170, 255); RED_W = (255, 80, 60); ORANGE_W = (255, 160, 60); GAS = (255, 220, 60); BOARD = (30, 120, 70)
T = lambda sc, *n: cue(sc, *n)
T_AC = T("hook", "açtın", "açt", "sıcağa"); T_ZIN = T("hook", "zincirleme")
T_AKIS = T("sensor", "akış"); T_KART = T("sensor", "karta", "elektronik"); T_IST = T("sensor", "istendi")
T_FAN = T("fire", "fanı"); T_GAZ = T("fire", "gaz"); T_KIV = T("fire", "kıvılcımla"); T_GUV = T("fire", "güvenlik"); T_GOR = T("fire", "göremezse"); T_KES = T("fire", "kesiyor")
T_ANA = T("primary", "eşanjörün", "ana"); T_PET = T("primary", "peteklerin"); T_GIT = T("primary", "gitmiyor")
T_VAN = T("valve", "vana"); T_KAP = T("valve", "kapatıyor"); T_PLK = T("valve", "plakalı")
T_KAR = T("plate", "karışmıyor"); T_ISI = T("plate", "ısı"); T_EL = T("plate", "el", "sıkışıyorsun")
T_BUH = T("cond", "buharı", "buhar"); T_YOG = T("cond", "yoğuşmalı"); T_SOG = T("cond", "soğuk")
T_IKI = T("flue", "iki"); T_ATIK = T("flue", "atık"); T_TEM = T("flue", "temiz")
T_TES = T("end", "teşekkür")

# kombi kutusu: x -120..120, y -180..180 (dünya). Banyo: kombi duvarda (0,0)
PX_ = 1 / 1.0
PLATE = (-95, 95, -30, 150)            # plakalı eşanjör kutusu
V3 = (25, 125)
P_RED = [(-80, -60), (-60, -75), (-40, -45), (-20, -75), (0, -45), (20, -75), (40, -45), (60, -75), (80, -60)]  # ana eşanjör (zigzag)
P_RED_OUT = [(80, -60), (100, -60), (100, 90), (V3[0], 90), V3]
P_TO_PLATE = [V3, (-30, 125)]
P_TO_RAD = [V3, (V3[0], 200), (V3[0], 260)]
P_RET = [(-95, 120), (-108, 120), (-108, -60), (-80, -60)]
P_COLD = [(65, 270), (65, 150), (65, 140), (-30, 140)]
P_HOT = [(-95, 140), (-104, 140), (-104, 175), (-60, 175), (-60, 270), (-60, 330), (-330, 330), (-330, 175)]
P_GAS = [(-30, 270), (-30, 120), (-70, 110), (-70, 60), (-20, 45)]
SINK = (-330, 190)
SEN = (-430, 420)

ib.K = [(0, -190, 120, 1.45), (T_ZIN - .3, -190, 120, 1.45), (T_ZIN + 1.0, 0, 0, 3.9), (en("sensor"), 0, 40, 3.9), (st("fire") + .5, 0, 10, 4.2), (en("fire"), 0, 10, 4.2),
        (st("primary") + .4, 0, -20, 4.0), (en("valve"), 0, 30, 3.9), (st("plate") + .6, -62, 122, 9.0), (en("plate"), -62, 122, 9.0),
        (st("cond") + .6, 0, -40, 3.8), (en("cond"), 0, -60, 3.8), (st("flue") + .5, 0, -230, 7.5), (en("flue"), 0, -230, 7.5),
        (st("end") + .8, -190, 120, 1.45), (TOTAL + 1, -190, 120, 1.45)]
ib.ENT.update({"akış": BLUE_W, "sensörü": BLUE_W, "alev": ORANGE_W, "kıvılcımla": GAS, "gaz": GAS, "gazı": GAS, "valfini": GAS, "eşanjörün": RED_W, "peteklerin": RED_W,
               "vana": YEL, "plakalı": ORANGE_W, "karışmıyor": YEL, "yoğuşmalı": (150, 220, 255), "buharı": (200, 220, 240), "soğuk": BLUE_W, "sen": ORANGE, "teşekkür": YEL})

def scr(v, pts): return [(v.P(*p)[0] / SS, v.P(*p)[1] / SS) for p in pts]
def pipe(d, v, pts, col, w=6):
    d.line([v.P(*p) for p in pts], fill=col, width=int(max(2, v.S(w))), joint="curve")

def bathroom(d, v):
    d.rectangle((*v.P(-1400, -900), *v.P(900, 420)), fill=(120, 150, 170))
    for x in range(-1400, 900, 60):
        d.line([v.P(x, -900), v.P(x, 420)], fill=(108, 138, 158), width=int(max(1, v.S(2))))
    for y in range(-900, 420, 60):
        d.line([v.P(-1400, y), v.P(900, y)], fill=(108, 138, 158), width=int(max(1, v.S(2))))
    d.rectangle((*v.P(-1400, 420), *v.P(900, 1200)), fill=(170, 150, 120))
    d.rounded_rectangle((*v.P(-420, 190), *v.P(-240, 240)), radius=int(v.S(14)), fill=(240, 240, 245))              # lavabo
    d.rectangle((*v.P(-345, 240), *v.P(-315, 420)), fill=(230, 230, 236))
    d.rectangle((*v.P(-340, 150), *v.P(-325, 190)), fill=(190, 194, 200)); d.rectangle((*v.P(-340, 150), *v.P(-300, 160)), fill=(190, 194, 200))
    d.rounded_rectangle((*v.P(-420, -60), *v.P(-240, 120)), radius=int(v.S(10)), fill=(190, 215, 230), outline=(230, 230, 236), width=int(v.S(6)))   # ayna

def kombi_body(d, v, open_a):
    d.rounded_rectangle((*v.P(-120, -180), *v.P(120, 180)), radius=int(v.S(14)), fill=(28, 30, 38))
    d.rectangle((*v.P(-14, -260), *v.P(14, -180)), fill=(170, 176, 186))
    if open_a < 1:
        lay_a = int(255 * (1 - open_a))
        return lay_a
    return 0

def interior(img, v, t):
    d = ImageDraw.Draw(img)
    # borular (soluk temel)
    for pts, c in ((P_RED, (110, 60, 50)), (P_RED_OUT, (110, 60, 50)), (P_TO_PLATE, (110, 60, 50)), (P_TO_RAD, (110, 60, 50)), (P_RET, (90, 70, 60)),
                   (P_COLD, (60, 90, 130)), (P_GAS, (120, 110, 50))):
        pipe(d, v, pts, c, 7)
    pipe(d, v, P_HOT[:4], (130, 90, 60), 7)
    # fan
    fc = v.P(0, -130); fr = v.S(28); ang = t * (14 if t > T_FAN else 0)
    d.ellipse((fc[0] - fr, fc[1] - fr, fc[0] + fr, fc[1] + fr), fill=(60, 64, 76), outline=(150, 156, 170), width=int(v.S(2)))
    for k in range(5):
        a = ang + k * 2 * math.pi / 5
        d.polygon([fc, (fc[0] + fr * .9 * math.cos(a), fc[1] + fr * .9 * math.sin(a)), (fc[0] + fr * .9 * math.cos(a + .5), fc[1] + fr * .9 * math.sin(a + .5))], fill=(180, 186, 200))
    # brülör
    d.rounded_rectangle((*v.P(-70, 40), *v.P(70, 55)), radius=int(v.S(4)), fill=(120, 120, 130))
    # kart
    d.rectangle((*v.P(70, -10), *v.P(112, 70)), fill=BOARD, outline=(80, 200, 120), width=int(v.S(1.5)))
    for k in range(4):
        on = t > T_KART and (int(t * 6) + k) % 2 == 0
        c = v.P(80 + k * 9, 0); r = v.S(3); d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=(120, 255, 140) if on else (40, 70, 50))
    # akış sensörü (çark)
    sc = v.P(65, 175 - 20); sr = v.S(12); d.ellipse((sc[0] - sr, sc[1] - sr, sc[0] + sr, sc[1] + sr), fill=(40, 60, 90), outline=BLUE_W, width=int(v.S(2)))
    sa = t * 10 if t > T_AKIS - .3 else 0
    for k in range(3): a = sa + k * 2.09; d.line([sc, (sc[0] + sr * math.cos(a), sc[1] + sr * math.sin(a))], fill=BLUE_W, width=int(v.S(2)))
    # plakalı eşanjör
    x0, y0, x1, y1 = PLATE
    d.rectangle((*v.P(x0, y0), *v.P(x1, y1)), fill=(70, 72, 84), outline=(170, 176, 190), width=int(v.S(2)))
    for k in range(9):
        x = x0 + 4 + k * (x1 - x0 - 8) / 8; d.line([v.P(x, y0 + 4), v.P(x, y1 - 4)], fill=(150, 156, 170), width=int(max(1, v.S(1.2))))
    # üç yollu vana
    vc = v.P(*V3); vr = v.S(11); d.ellipse((vc[0] - vr, vc[1] - vr, vc[0] + vr, vc[1] + vr), fill=(200, 170, 50))
    rot = 0 if t < T_KAP else min(1, (t - T_KAP) / .6) * math.pi / 2
    d.line([vc, (vc[0] + vr * 1.6 * math.cos(-math.pi / 2 + rot), vc[1] + vr * 1.6 * math.sin(-math.pi / 2 + rot))], fill=(60, 50, 20), width=int(v.S(3)))
    # gaz valfi
    gv = v.P(-70, 100); d.rectangle((gv[0] - v.S(12), gv[1] - v.S(10), gv[0] + v.S(12), gv[1] + v.S(10)), fill=(180, 160, 40))

def flame(img, v, t, a):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(16):
        x = -60 + i * 8; h = (22 + 10 * math.sin(t * 13 + i * 1.7)) * a
        p0 = v.P(x - 4, 40); p1 = v.P(x, 40 - h); p2 = v.P(x + 4, 40)
        d.polygon([p0, p1, p2], fill=(80, 150, 255, int(230 * a))); d.polygon([v.P(x - 2, 40), v.P(x, 40 - h * .55), v.P(x + 2, 40)], fill=(200, 230, 255, int(255 * a)))
    img.alpha_composite(lay)
    glow(img, v.P(0, 25), v.S(90), (120, 170, 255), .45 * a)

def drop_char(d, v, x, y, col, s, flip=1, t=0.):
    pr = lambda a, b: v.P(x + a * s * flip, y + b * s)
    d.polygon([pr(0, -22), pr(-12, -2), pr(12, -2)], fill=col); d.ellipse((*v.P(x - 13 * s, y - 14 * s), *v.P(x + 13 * s, y + 12 * s)), fill=col)
    for sx in (-1, 1): e = v.P(x + sx * 4 * s, y - 3 * s); r = v.S(1.6 * s); d.ellipse((e[0] - r, e[1] - r, e[0] + r, e[1] + r), fill=(20, 20, 30))
    d.arc((*v.P(x - 4 * s, y), *v.P(x + 4 * s, y + 5 * s)), 0, 180, fill=(20, 20, 30), width=max(1, int(v.S(1 * s))))
    d.line([pr(12, 2), pr(22, 4 + 2 * math.sin(t * 12))], fill=col, width=max(1, int(v.S(3 * s))))

def tagw(img, v, txt, x, y, a, col=ORANGE, size=30):
    if a <= .01: return
    p = v.P(x, y); sign(img, txt, p[0] / SS, p[1] / SS, a, col, size, bg=(14, 16, 24))

STEPS = [(T_AKIS, 1), (st("fire"), 2), (st("primary"), 3), (st("valve"), 4), (st("plate"), 5), (T_ISI + 1.0, 6)]
def frame(t):
    v = V(t)
    img = Image.new("RGBA", (W, H), (8, 10, 16, 255)); d = ImageDraw.Draw(img)
    bathroom(d, v)
    # kombi kutusu ve kapak
    open_a = clamp01((t - T_ZIN + .2) / .8) * (1 - clamp01((t - st("end") - .2) / .8))
    d.rounded_rectangle((*v.P(-120, -180), *v.P(120, 180)), radius=int(v.S(14)), fill=(22, 24, 32))
    d.rectangle((*v.P(-14, -270), *v.P(14, -180)), fill=(170, 176, 186))
    if open_a > 0:
        interior(img, v, t); d = ImageDraw.Draw(img)
    if open_a < 1:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); ca = int(255 * (1 - open_a))
        dl.rounded_rectangle((*v.P(-120, -180), *v.P(120, 180)), radius=int(v.S(14)), fill=(242, 242, 246, ca), outline=(200, 200, 208, ca), width=int(v.S(3)))
        dl.rounded_rectangle((*v.P(-50, 60), *v.P(50, 110)), radius=int(v.S(6)), fill=(40, 60, 80, ca))
        dl.text(v.P(0, 85), "45°", font=font(F9, v.S(30)), fill=(120, 220, 255, ca), anchor="mm")
        for k in range(3): c = v.P(-30 + k * 30, 140); r = v.S(9); dl.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=(170, 170, 180, ca))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
    # su yolları (parlayan)
    cold_p = clamp01((t - T_AKIS + .4) / 1.2)
    if open_a > .3:
        glow_path(img, scr(v, P_COLD), cold_p, BLUE_W, 3 * v.z / 3.9 + .5)
        if t > T_KART - .2:   # sinyal
            p = clamp01((t - T_KART + .2) / .8); glow_path(img, scr(v, [(65, 150), (90, 100), (90, 70)]), p, (120, 255, 140), 2, True)
        if t > T_GAZ - .1 and not (T_GOR <= t <= T_KES + .6):
            glow_path(img, scr(v, P_GAS), clamp01((t - T_GAZ + .1) / 1.0), GAS, 2.5)
        if T_GOR <= t <= T_KES + .6: glow_path(img, scr(v, P_GAS), 1, RED, 2.5, False)
        if t > T_ANA - .2: glow_path(img, scr(v, P_RED), clamp01((t - T_ANA + .2) / 1.2), RED_W, 3)
        if t > T_VAN - .2: glow_path(img, scr(v, P_RED_OUT), clamp01((t - T_VAN + .2) / 1.0), RED_W, 3)
        if t > T_KAP: glow_path(img, scr(v, P_TO_PLATE), clamp01((t - T_KAP - .3) / .6), RED_W, 3)
        if t > T_KAP and t < st("plate") + .3:
            p0 = v.P(*P_TO_RAD[1]); tagw(img, v, "PETEK YOLU KAPALI", V3[0] + 40, 205, vis(t, T_KAP, st("plate"), .2, .3), (160, 160, 170), 24)
        if t > T_ISI - .2:
            glow_path(img, scr(v, P_RET), clamp01((t - T_ISI) / 1.0), (200, 90, 80), 2)
            glow_path(img, scr(v, P_HOT), clamp01((t - T_ISI - .4) / 2.0), ORANGE_W, 3)
    # alev
    fl = 0.
    if t > T_KIV - .1: fl = clamp01((t - T_KIV + .1) / .5)
    if T_GOR <= t <= T_KES + .6: fl *= max(0, 1 - (t - T_GOR) / .4)
    if t > T_KES + .6: fl = 1
    if st("end") + .8 < t: fl = 0
    if open_a > .3:
        flame(img, v, t, fl)
        if T_KIV - .1 <= t <= T_KIV + .3:
            p = v.P(-60, 30); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            pts = [p, (p[0] + v.S(8), p[1] - v.S(6)), (p[0] + v.S(4), p[1] - v.S(10)), (p[0] + v.S(14), p[1] - v.S(18))]
            dl.line(pts, fill=(255, 255, 200, 255), width=int(v.S(2))); img.alpha_composite(lay); glow(img, p, v.S(30), (255, 255, 200), .8)
        d = ImageDraw.Draw(img)
        if t > T_GUV - .1 and t < en("fire") + .3:
            sp = v.P(-75, 30); d.rectangle((sp[0] - v.S(2), sp[1] - v.S(18), sp[0] + v.S(2), sp[1]), fill=(220, 220, 230))
            tagw(img, v, "ALEV SENSÖRÜ", -75, -10, vis(t, T_GUV, en("fire"), .2, .3), (150, 220, 255), 24)
            if T_GOR <= t: tagw(img, v, "GAZ KESİLDİ!", -40, 85, vis(t, T_GOR + .3, T_KES + .8, .2, .3), RED, 26)
    # parça etiketleri
    if open_a > .3:
        tagw(img, v, "AKIŞ SENSÖRÜ", 65, 125, vis(t, T_AKIS, en("sensor"), .2, .3), BLUE_W, 24)
        tagw(img, v, "KART", 91, -22, vis(t, T_KART, en("sensor") + .5, .2, .3), (120, 255, 140), 24)
        tagw(img, v, "FAN", 0, -168, vis(t, T_FAN, T_GUV - .2, .2, .3), WHITE, 24)
        tagw(img, v, "GAZ VALFİ", -70, 125, vis(t, T_GAZ, T_GUV - .2, .2, .3), GAS, 24)
        tagw(img, v, "ANA EŞANJÖR · PETEK SUYU", 0, -95, vis(t, T_ANA, en("primary"), .2, .3), RED_W, 24)
        tagw(img, v, "ÜÇ YOLLU VANA", V3[0] + 30, 102, vis(t, T_VAN, en("valve"), .2, .3), YEL, 24)
        tagw(img, v, "PLAKALI EŞANJÖR", -62, 82, vis(t, T_PLK - .1, en("valve") + .3, .2, .3), ORANGE_W, 24)
        if T_GIT - .1 <= t <= en("primary") + .2:
            stamp_text(img, "MUSLUĞA GİTMİYOR", (W / 2, 700 * SS), FA, 90, fill=RED, alpha=vis(t, T_GIT - .1, en("primary"), .2, .3))
    # plaka yakın plan
    if st("plate") <= t <= en("plate") + .3:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(8):
            x = PLATE[0] + 6 + k * (PLATE[2] - PLATE[0] - 12) / 7
            col = (RED_W if k % 2 == 0 else (BLUE_W if t < T_ISI else (lerp(80, 255, clamp01((t - T_ISI) / 2)), lerp(170, 160, clamp01((t - T_ISI) / 2)), lerp(255, 60, clamp01((t - T_ISI) / 2)))))
            col = tuple(int(c) for c in col)
            for j in range(6):
                u = ((t * (.8 if k % 2 == 0 else -.8) + j / 6) % 1.0)
                y = lerp(PLATE[1] + 6, PLATE[3] - 6, u)
                p = v.P(x, y); r = v.S(1.6); dl.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col + (255,))
        img.alpha_composite(lay)
        tagw(img, v, "PETEK SUYU", -78, 90, vis(t, st("plate") + .3, T_EL - .3, .2, .3), RED_W, 22)
        tagw(img, v, "ŞEBEKE SUYU", -48, 154, vis(t, st("plate") + .3, T_EL - .3, .2, .3), BLUE_W, 22)
        if t > T_KAR - .1: stamp_text(img, "HİÇ KARIŞMIYOR", (W / 2, 640 * SS), FA, 100, fill=YEL, alpha=vis(t, T_KAR - .1, T_EL - .3, .2, .3))
        ea = vis(t, T_EL - .4, en("plate") + .2, .25, .3)
        if ea > 0:
            lay = Image.new("RGBA", img.size, (14, 16, 24, int(220 * ea))); dd = ImageDraw.Draw(lay)
            class _V:
                z = 1
                def P(s, a, b): return (a * SS, b * SS)
                def S(s, l): return l * SS
            drop_char(dd, _V(), 380, 900, RED_W + (255,), 7, 1, t); drop_char(dd, _V(), 700, 900, BLUE_W + (255,), 7, -1, t)
            img.alpha_composite(lay)
            hand(img, "El sıkışma!", 540, 1240, 110, ea, YEL, -5)
    # yoğuşma
    if st("cond") <= t <= en("cond") + .3:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(24):
            q = random.Random(i); u = ((t * .6 + q.random()) % 1.0); x = q.uniform(-70, 70)
            if t < T_YOG + .5 or i % 2:
                y = lerp(-10, -110, u); r = v.S(lerp(3, 7, u)); p = v.P(x + 6 * math.sin(u * 8 + i), y)
                dl.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=(220, 230, 240, int(170 * (1 - u))))
            else:
                y = lerp(-110, 40, u); p = v.P(x, y); r = v.S(3)
                dl.polygon([(p[0], p[1] - r * 2), (p[0] - r, p[1]), (p[0] + r, p[1])], fill=(120, 200, 255, 255)); dl.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=(120, 200, 255, 255))
        img.alpha_composite(lay)
        tagw(img, v, "SU BUHARI", 0, -125, vis(t, T_BUH, T_YOG - .1, .2, .3), (220, 230, 240), 26)
        tagw(img, v, "YOĞUŞMA → ISI GERİ KAZANILIR", 0, -125, vis(t, T_YOG, T_SOG - .2, .2, .3), (150, 220, 255), 26)
        gc = BLUE_W if t > T_SOG else RED_W
        if t > T_SOG - .3: tagw(img, v, "BACA GAZI: DAHA SOĞUK", 0, -205, vis(t, T_SOG - .2, en("cond") + .2, .2, .3), BLUE_W, 26)
        glow_path(img, scr(v, [(0, -150), (0, -270)]), 1, gc, 4)
    # baca
    if st("flue") <= t <= en("flue") + .3:
        d = ImageDraw.Draw(img)
        d.rectangle((*v.P(-28, -300), *v.P(28, -180)), fill=(170, 176, 186)); d.rectangle((*v.P(-14, -300), *v.P(14, -180)), fill=(110, 116, 126))
        for k in range(4):
            u = ((t * .9 + k / 4) % 1.0)
            a = v.P(0, lerp(-190, -295, u)); dd = ImageDraw.Draw(img); dd.polygon([(a[0], a[1] - v.S(6)), (a[0] - v.S(5), a[1] + v.S(3)), (a[0] + v.S(5), a[1] + v.S(3))], fill=(255, 160, 120))
            for sx in (-21, 21):
                b = v.P(sx, lerp(-295, -190, u)); dd.polygon([(b[0], b[1] + v.S(6)), (b[0] - v.S(5), b[1] - v.S(3)), (b[0] + v.S(5), b[1] - v.S(3))], fill=(140, 210, 255))
        tagw(img, v, "ATIK GAZ DIŞARI ↑", 0, -312, vis(t, T_ATIK, en("flue"), .2, .3), (255, 160, 120), 26)
        tagw(img, v, "TEMİZ HAVA İÇERİ ↓", 0, -165, vis(t, T_TEM, en("flue"), .2, .3), (140, 210, 255), 26)
    # banyodaki sen + musluk suyu
    d = ImageDraw.Draw(img)
    karakter(d, v, SEN[0], SEN[1], 2.0, govde=(230, 120, 30), ifade="mutlu" if t > T_TES - .5 or t < T_AC else "saskin", kol=1 if t > T_TES - .3 else (.6 if T_AC - .3 < t < T_ZIN else 0), t=t)
    if t > T_AC - .1 and v.z < 2:
        hot = t > st("end")
        for k in range(10):
            u = ((t * 3 + k / 10) % 1.0); p = v.P(-302, lerp(162, 205, u)); r = v.S(3)
            d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=ORANGE_W if hot else BLUE_W)
    if v.z < 2:
        p = v.P(SEN[0], SEN[1] - 270); sign(img, "SEN", p[0] / SS, p[1] / SS, 1, ORANGE, 30, bg=(14, 16, 24))
        if T_AC - .1 < t < T_ZIN + .5: emote(img, v, 0, -230, "?", vis(t, T_AC, T_ZIN + .5, .2, .2))
    if t > T_TES - .3: hand(img, "Teşekkürler kombi!", 540, 560, 110, vis(t, T_TES - .3, TOTAL, .3, .2), YEL, -5)
    # adım sayacı
    stp = 0
    for t0, n in STEPS:
        if t >= t0: stp = n
    if stp and st("sensor") <= t < st("end"): telemetry(img, "Damlanın yolu", f"{stp}/6", 1)
    a = vis(t, 0, T_AC - .2, .01, .3)
    if a > 0:
        stamp_text(img, "MUSLUĞU AÇTIN…", (W / 2, 560 * SS), FA, 100, fill=WHITE, alpha=a)
        stamp_text(img, "KOMBİDE NE OLUYOR?", (W / 2, 700 * SS), FA, 110, fill=YEL, alpha=a)
    return finish(img, t, cap_y=1600, glow_fx=.5 if open_a > .5 else 0)

if __name__ == "__main__": main(frame)
