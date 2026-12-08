"""Video 22: Mona Lisa nasıl çalındı (konsept 2) – Louvre salonu yandan + Avrupa haritası. ib.py kullanır."""
import ib, json
from ib import *
from shapely.geometry import shape

T = lambda sc, *n: cue(sc, *n)
T_HIR = T("hook", "hırsızlıktı"); T_PER = T("intro", "peruggia"); T_CAM = T("intro", "camını", "koruma")
T_GECE = T("night", "geceyi"); T_KAP = T("night", "kapalıyken"); T_ONL = T("night", "önlüğü", "beyaz")
T_IND = T("steal", "indiriyor"); T_SAK = T("steal", "saklıyor"); T_KAPI = T("steal", "kapıdan"); T_KIM = T("steal", "kimse")
T_RES = T("police", "ressam"); T_POL = T("police", "polis"); T_APO = T("police", "apollinaire"); T_PIC = T("police", "picasso")
T_GAZ = T("press", "gazeteler"); T_BOS = T("press", "boş", "duvarı")
T_28 = T("caught", "28", "yirmi"); T_FLO = T("caught", "floransa"); T_TUC = T("caught", "tüccar"); T_YAK = T("caught", "yakalanıyor"); T_ITA = T("caught", "italya")
T_DON = T("back", "dönüyor"); T_UNL = T("back", "ünlü"); T_BOR = T("end", "borçlusun")

ib.K = [(0, 0, -260, 2.6), (T_HIR + .3, 0, -260, 2.4), (st("intro") + .8, 130, -180, 1.75), (en("intro"), 130, -180, 1.75), (st("night") + .5, -230, -170, 1.7),
        (en("night"), -200, -170, 1.7), (st("steal") + .4, 120, -170, 1.6), (en("steal"), 420, -170, 1.6), (st("police") + .4, 110, -170, 1.15), (en("police"), 110, -170, 1.15),
        (st("press") + .3, 30, -190, 1.3), (en("press"), 30, -190, 1.3), (T_TUC - .2, 30, -170, 1.6), (st("back"), 0, -200, 1.3), (en("back"), 0, -220, 1.4), (T_BOR - .2, 0, -260, 2.4), (TOTAL + 1, 0, -260, 2.6)]
ib.BADGES = [(0, "Mona Lisa", RED), (st("intro"), "1911 · Paris", BLUE), (st("night"), "Plan", ORANGE), (st("steal"), "Soygun", RED), (st("police"), "Şüpheliler", BLUE),
             (st("press"), "Boş duvar", ORANGE), (st("caught"), "28 ay sonra", BLUE), (st("back"), "Dönüş", GREEN), (st("end"), "Mona Lisa", RED)]
ib.ENT.update({"hırsızlıktı": RED, "hırsıza": RED, "peruggia": ORANGE, "picasso": (120, 180, 255), "apollinaire": (120, 180, 255), "boş": YEL, "floransada": (120, 220, 140),
               "ünlü": YEL, "mona": (230, 200, 120), "lisanın": (230, 200, 120), "lisa": (230, 200, 120), "önlüğü": WHITE, "önlüğünün": WHITE})
FR = (0, -260, 150, 210)     # tablo merkez + boyut

def painting(d, v, cx, cy, s=1., a=255):
    w, h = 150 * s, 210 * s
    d.rectangle((*v.P(cx - w / 2 - 14 * s, cy - h / 2 - 14 * s), *v.P(cx + w / 2 + 14 * s, cy + h / 2 + 14 * s)), fill=(170, 130, 50, a))
    d.rectangle((*v.P(cx - w / 2, cy - h / 2), *v.P(cx + w / 2, cy + h / 2)), fill=(90, 100, 70, a))
    for k, c in enumerate(((120, 130, 100), (100, 115, 90), (80, 95, 75))):
        y = cy - h / 2 + h * (.15 + k * .12); d.rectangle((*v.P(cx - w / 2, y), *v.P(cx + w / 2, y + h * .1)), fill=c + (a,))
    d.polygon([v.P(cx - w * .42, cy + h / 2), v.P(cx - w * .25, cy + h * .02), v.P(cx + w * .25, cy + h * .02), v.P(cx + w * .42, cy + h / 2)], fill=(40, 32, 26, a))
    d.ellipse((*v.P(cx - w * .2, cy - h * .32), *v.P(cx + w * .2, cy + h * .02)), fill=(45, 34, 26, a))
    d.ellipse((*v.P(cx - w * .14, cy - h * .28), *v.P(cx + w * .14, cy - h * .02)), fill=(214, 176, 120, a))
    d.ellipse((*v.P(cx - w * .16, cy + h * .25), *v.P(cx + w * .16, cy + h * .36)), fill=(214, 176, 120, a))
    for sx in (-1, 1): e = v.P(cx + sx * w * .055, cy - h * .17); r = v.S(2.2 * s); d.ellipse((e[0] - r, e[1] - r, e[0] + r, e[1] + r), fill=(50, 36, 26, a))
    d.arc((*v.P(cx - w * .05, cy - h * .11), *v.P(cx + w * .05, cy - h * .07)), 20, 160, fill=(120, 70, 50, a), width=max(1, int(v.S(1.5 * s))))

def gallery(d, v, night=0.):
    wall = tuple(int(lerp(c, c * .35, night)) for c in (176, 140, 110)); floor = tuple(int(lerp(c, c * .35, night)) for c in (120, 84, 60))
    d.rectangle((*v.P(-1400, -2200), *v.P(1400, 0)), fill=wall)
    d.rectangle((*v.P(-1400, -2200), *v.P(1400, -620)), fill=tuple(int(c * .85) for c in wall))
    d.rectangle((*v.P(-1400, 0), *v.P(1400, 2200)), fill=floor)
    for x in range(-1400, 1400, 80): d.line([v.P(x, 0), v.P(x + 40, 900)], fill=tuple(int(c * .9) for c in floor), width=int(max(1, v.S(2))))
    for px in (-380, 380, -760, 760):
        d.rectangle((*v.P(px - 70, -330), *v.P(px + 70, -180)), fill=(150, 110, 40)); d.rectangle((*v.P(px - 58, -318), *v.P(px + 58, -192)), fill=(80 + px % 50, 90, 110))
    d.rectangle((*v.P(-470, -620), *v.P(-430, 0)), fill=tuple(int(c * .8) for c in wall))           # sütun
    d.rectangle((*v.P(600, -300), *v.P(720, 0)), fill=(90, 60, 40)); d.ellipse((*v.P(605, -160), *v.P(620, -145)), fill=(220, 190, 80))   # kapı

def newspaper(img, x, y, ang, txt, a, s=1.):
    if a <= .01: return
    w, h = int(420 * SS * s), int(300 * SS * s)
    lay = Image.new("RGBA", (w, h), (238, 232, 214, int(255 * a))); d = ImageDraw.Draw(lay)
    d.text((w / 2, 60 * SS * s), txt, font=font(FA, 46 * SS * s), fill=(20, 20, 20, int(255 * a)), anchor="mm")
    for k in range(6): d.rectangle((24 * SS * s, (110 + k * 28) * SS * s, w - 24 * SS * s, (122 + k * 28) * SS * s), fill=(150, 150, 150, int(255 * a)))
    lay = lay.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(lay, (int(x * SS - lay.width / 2), int(y * SS - lay.height / 2)))

G = json.load(open("countries50.json"))
EU = [shape(f["geometry"]) for f in G["features"] if f.get("geometry") and shape(f["geometry"]).intersects(shape({"type": "Polygon", "coordinates": [[(-6, 36), (20, 36), (20, 54), (-6, 54), (-6, 36)]]}))]
def map_scene(t):
    img = Image.new("RGBA", (W, H), (30, 70, 110, 255)); d = ImageDraw.Draw(img)
    def P(lon, lat): return ((540 + (lon - 7) * 70) * SS, (900 - (lat - 45) * 95) * SS)
    for g in EU:
        for poly in getattr(g, "geoms", [g]):
            d.polygon([P(*c[:2]) for c in poly.exterior.coords], fill=(214, 200, 168), outline=(150, 130, 100))
    par, flo = (2.35, 48.86), (11.25, 43.77)
    pts = [(P(*par)[0] / SS, P(*par)[1] / SS), (P(6.5, 47)[0] / SS, P(6.5, 47)[1] / SS), (P(*flo)[0] / SS, P(*flo)[1] / SS)]
    glow_path(img, pts, smooth((t - T_FLO + .6) / 1.4), (255, 170, 60), 6)
    for (lon, lat), nm in ((par, "PARİS"), (flo, "FLORANSA")):
        x, y = P(lon, lat); glow(img, (x, y), 30 * SS, YEL, .8); sign(img, nm, x / SS, y / SS - 50, 1, YEL, 32, bg=(14, 16, 24))
    return img

def frame(t):
    if st("caught") <= t < T_TUC - .2:
        img = map_scene(t)
        n = int(1 + 27 * clamp01((t - st("caught")) / max(.5, T_28 + .6 - st("caught"))))
        telemetry(img, "Kayıp süre", f"{n} AY", 1)
        return finish(img, t, cap_y=1600)
    v = V(t)
    night = vis(t, T_GECE - .3, T_KAPI + .6, .6, .6)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(img)
    gallery(d, v, night)
    # tablo durumu
    on_wall = t < T_IND or t >= T_DON
    carry = T_IND <= t < T_SAK
    if on_wall:
        yoff = 0 if t < T_DON else -200 * (1 - back(clamp01((t - T_DON) / .6)))
        painting(d, v, FR[0], FR[1] + yoff)
        if t >= T_DON: glow(img, v.P(FR[0], FR[1]), v.S(240), (255, 220, 120), .35 * vis(t, T_DON, TOTAL, .4, .2)); d = ImageDraw.Draw(img)
    else:
        for hx in (-40, 40): d.ellipse((*v.P(hx - 4, -372), *v.P(hx + 4, -364)), fill=(60, 50, 40))
    # koruma camı
    ca = vis(t, T_CAM - .1, en("intro"), .3, .3)
    if ca > 0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rectangle((*v.P(-95, -380), *v.P(95, -140)), fill=(200, 230, 255, int(60 * ca)), outline=(220, 240, 255, int(220 * ca)), width=int(v.S(3)))
        dl.line([v.P(-60, -360), v.P(-20, -320)], fill=(255, 255, 255, int(220 * ca)), width=int(v.S(4))); img.alpha_composite(lay)
        p = v.P(0, -120); sign(img, "KORUMA CAMINI O YAPTI", p[0] / SS, p[1] / SS + 40, ca, (150, 210, 255), 30)
    d = ImageDraw.Draw(img)
    # Peruggia
    px, py, kol, yur, ifd = 260, 0, 0., 0., "normal"
    show_p = st("intro") <= t < st("police")
    if st("night") <= t < T_IND: px = -450 + 30 * math.sin(t * .8) * (t > T_KAP); py = 0
    if T_IND - .2 <= t < T_SAK: px, kol = 60, 1.
    if T_SAK <= t < st("police"): px = lerp(60, 680, clamp01((t - T_SAK) / max(1., T_KIM + 1 - T_SAK))); yur = 1.
    white = t > T_ONL - .2
    if show_p:
        karakter(d, v, px, py, 1.6, govde=(240, 240, 236) if white else (110, 80, 60), pantolon=(60, 50, 44), tip="amca" if not white else "", ifade="mutlu" if t > T_SAK else "normal", kol=kol, yurume=yur, t=t)
        if T_SAK <= t: d.rounded_rectangle((*v.P(px - 20, -150), *v.P(px + 22, -70)), radius=int(v.S(8)), fill=(240, 240, 236))   # önlük altında tablo şişkinliği
        p = v.P(px, -260); sign(img, "PERUGGIA", p[0] / SS, p[1] / SS, vis(t, T_PER - .2, en("intro"), .2, .3) + vis(t, st("steal"), en("steal"), .2, .3), ORANGE, 30)
        if T_ONL - .2 <= t < en("night") + .2: p = v.P(px, -260); sign(img, "BEYAZ ÖNLÜK", p[0] / SS, p[1] / SS, vis(t, T_ONL, en("night"), .2, .3), WHITE, 30)
        if carry: painting(d, v, px + 40, -140, .55)
    if st("night") <= t < en("steal"):
        if night > .2: glow(img, v.P(-900, -700), v.S(120), (220, 230, 255), .5 * night)
        d = ImageDraw.Draw(img)
        if st("steal") <= t:     # uyuyan bekçi
            karakter(d, v, -700, 0, 1.6, govde=(40, 50, 90), tip="polis", ifade="uzgun", t=t)
            for k in range(3):
                u = ((t * .7 + k / 3) % 1.0); stamp_text(img, "z", v.P(-680 + u * 40, -280 - u * 80), FA, 40 + 30 * u, fill=WHITE, alpha=1 - u)
            if t > T_KIM: stamp_text(img, "KİMSE DURDURMUYOR", (W / 2, 640 * SS), FA, 90, fill=YEL, alpha=vis(t, T_KIM, en("steal"), .2, .3))
    if night > 0: img.alpha_composite(Image.new("RGBA", img.size, (10, 20, 60, int(110 * night))))
    d = ImageDraw.Draw(img)
    # şüpheliler
    if st("police") <= t < st("press") + .2:
        karakter(d, v, -260, 0, 1.6, govde=(150, 60, 50), tip="", ifade="saskin", t=t)
        d.polygon([v.P(-282, -186), v.P(-238, -186), v.P(-250, -200)], fill=(40, 30, 30))
        emote(img, v, -260, -310, "?", vis(t, T_RES, en("police"), .2, .3)); p = v.P(-260, -330); sign(img, "RESSAM", p[0] / SS, p[1] / SS - 40, vis(t, T_RES, T_POL, .2, .3), WHITE, 28)
        if t > T_POL - .2:
            karakter(d, v, 250, 0, 1.6, govde=(30, 50, 110), tip="polis", ifade="kizgin", kol=.5, t=t)
        if t > T_APO - .2:
            karakter(d, v, 380, 0, 1.6, govde=(70, 70, 80), tip="", ifade="uzgun", t=t); p = v.P(380, -270); sign(img, "APOLLINAIRE", p[0] / SS, p[1] / SS, vis(t, T_APO, en("police"), .2, .3), (120, 180, 255), 28)
        if t > T_PIC - .2:
            karakter(d, v, 520, 0, 1.6, govde=(240, 240, 240), tip="", ifade="saskin", t=t)
            for k in range(4): d.line([v.P(500, -140 + k * 14), v.P(540, -140 + k * 14)], fill=(30, 40, 100), width=int(v.S(4)))
            p = v.P(520, -270); sign(img, "PICASSO", p[0] / SS, p[1] / SS, vis(t, T_PIC, en("police"), .2, .3), (120, 180, 255), 28); emote(img, v, 520, -320, "!", vis(t, T_PIC, en("police"), .2, .3), RED)
    # basın + kalabalık
    if st("press") <= t < st("caught") + .2:
        n = int(10 * clamp01((t - T_BOS + .3) / 1.5))
        for k in range(n):
            x = -330 + k * 72 + 6 * math.sin(k * 3.1); col = [(200, 60, 60), (60, 120, 200), (80, 160, 90), (200, 160, 60), (140, 80, 160)][k % 5]
            karakter(d, v, x, 40 + (k % 2) * 30, 1.4, govde=col, tip=["", "teyze", "amca", "", "cocuk"][k % 5], ifade="saskin", t=t)
        for k, (txt, ang, x, y) in enumerate((("MONA LISA ÇALINDI!", -8, 330, 820), ("LOUVRE'DA SKANDAL", 6, 720, 980), ("TABLO NEREDE?", -4, 420, 1140))):
            a = clamp01((t - T_GAZ - k * .35) / .3) * (1 - clamp01((t - T_BOS - .2) / .4))
            newspaper(img, x, y, ang + 10 * (1 - a), txt, a, .8 + .2 * a)
        if t > T_BOS: p = v.P(0, -400); sign(img, "BOŞ DUVAR", p[0] / SS, p[1] / SS, vis(t, T_BOS, en("press"), .2, .3), YEL, 40)
    # yakalanma
    if T_TUC - .2 <= t < st("back"):
        karakter(d, v, -200, 0, 1.6, govde=(120, 90, 160), tip="", ifade="saskin", kol=.8, t=t); p = v.P(-200, -270); sign(img, "SANAT TÜCCARI", p[0] / SS, p[1] / SS, 1, (120, 220, 140), 28)
        karakter(d, v, 120, 0, 1.6, govde=(240, 240, 236), tip="", ifade="uzgun" if t > T_YAK else "mutlu", kol=1 if t > T_YAK else 0, t=t)
        if t <= T_YAK: painting(d, v, 120, -150, .5)
        if t > T_YAK - .2: karakter(d, v, 260, 0, 1.6, govde=(30, 50, 110), tip="polis", ifade="kizgin", kol=.6, t=t); stamp_text(img, "YAKALANDI", (W / 2, 640 * SS), FA, 110, fill=RED, alpha=vis(t, T_YAK, T_ITA - .2, .2, .3))
        if t > T_ITA - .1: hand(img, "\"Tablo İtalya'nın!\"", 540, 650, 100, vis(t, T_ITA - .1, en("caught"), .2, .3), YEL, -4)
        telemetry(img, "Kayıp süre", "28 AY", 1)
    if st("back") <= t < st("end") + .5:
        n = int(14 * clamp01((t - T_UNL + .5) / 1.0))
        for k in range(n):
            x = -420 + k * 62; col = [(200, 60, 60), (60, 120, 200), (80, 160, 90), (200, 160, 60), (140, 80, 160)][k % 5]
            karakter(d, v, x, 40 + (k % 3) * 25, 1.3, govde=col, tip=["", "teyze", "amca", "cocuk", ""][k % 5], ifade="mutlu", kol=.8 if k % 3 == 0 else 0, t=t)
        if t > T_UNL - .2: stamp_text(img, "DÜNYANIN EN ÜNLÜ TABLOSU", (W / 2, 620 * SS), FA, 80, fill=YEL, alpha=vis(t, T_UNL - .2, en("back"), .2, .3))
    a = vis(t, 0, T_HIR + .6, .01, .3)
    if a > 0:
        stamp_text(img, "ONU ÜNLÜ YAPAN", (W / 2, 1180 * SS), FA, 100, fill=WHITE, alpha=a)
        stamp_text(img, "BİR HIRSIZLIK!", (W / 2, 1320 * SS), FA, 130, fill=RED, alpha=a)
    return finish(img, t, cap_y=1600)

if __name__ == "__main__": main(frame)
