"""Video 23: Soyadı Kanunu – sürekli değişen sahneler (her 2–3 sn yeni olay). ib.py kullanır."""
import ib, json
from ib import *
from shapely.geometry import shape

T = lambda sc, *n: cue(sc, *n)
T_MEH = T("hook", "mehmet"); T_BES = T("hook", "beş"); T_KALK = T("hook", "kalkıyor")
T_1934 = T("past", "1934", "otuz"); T_HAS = T("names", "hasan"); T_LAK = T("names", "lakaplarla")
T_ZADE = T("city", "zade"); T_OGLU = T("city", "oğlu")
T_KAN = T("law", "kanunu", "soyadı"); T_KAB = T("law", "kabul")
T_ZOR = T("office", "zorunda"); T_REIS = T("office", "reisi")
T_SER = T("ban", "serbest"); T_RUT = T("ban", "rütbe"); T_MEM = T("ban", "memuriyet"); T_ASI = T("ban", "aşiret"); T_YAB = T("ban", "yabancı"); T_AHL = T("ban", "ahlaka"); T_GUL = T("ban", "gülünç"); T_PASA = T("ban", "paşa")
T_ATA = T("ataturk", "atatürk"); T_MEC = T("ataturk", "meclis"); T_AYR = T("ataturk", "ayrı")
T_YAK = T("inonu", "yakın"); T_ISM = T("inonu", "ismet"); T_INO = T("inonu", "inönü"); T_SAV = T("inonu", "savaşlarından", "savaş")
T_HIK = T("end", "hikâyesi", "hikayesi"); T_YOR = T("end", "yorumlara")
ib.ENT.update({"soyadın": YEL, "soyadı": YEL, "soyadını": YEL, "soyadının": YEL, "yasak": RED, "paşa": RED, "mehmet": ORANGE, "atatürk": (240, 200, 80), "inönü": (120, 200, 255), "zade": (200, 160, 255), "oğlu": (200, 160, 255)})
COLS = [(200, 60, 60), (60, 120, 200), (80, 160, 90), (200, 160, 60), (140, 80, 160), (230, 120, 40)]

class SV:
    """sahne kamerası: merkez (cx, cy), yakınlık z – her sahnede hafif kayma için"""
    def __init__(s, cx=0, cy=0, z=1.): s.cx, s.cy, s.z = cx, cy, z
    def P(s, x, y): return ((540 + (x - s.cx) * s.z) * SS, (1000 + (y - s.cy) * s.z) * SS)
    def S(s, l): return l * s.z * SS
def scene_v(t, sc, z0=1.0, z1=1.12, cx0=0, cx1=0, cy=0):
    p = smooth((t - st(sc)) / max(.5, en(sc) - st(sc))); return SV(lerp(cx0, cx1, p), cy, lerp(z0, z1, p))
def bgfill(img, top, bot):
    d = ImageDraw.Draw(img)
    for y in range(0, H, 8):
        c = tuple(int(lerp(top[i], bot[i], y / H)) for i in range(3)); d.rectangle((0, y, W, y + 8), fill=c)
def stamp(img, txt, y, t0, t, col=RED, size=120, rot=-8):
    if t < t0: return
    a = clamp01((t - t0) / .12); sc = 1.6 - .6 * back(clamp01((t - t0) / .35))
    stamp_text(img, txt, (W / 2, y * SS), FA, size, fill=col, alpha=a, scale=sc, rot=rot)
def xmark(img, x, y, r, a):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); X, Y, R = x * SS, y * SS, r * SS
    d.line([(X - R, Y - R), (X + R, Y + R)], fill=A(RED, a), width=int(18 * SS)); d.line([(X - R, Y + R), (X + R, Y - R)], fill=A(RED, a), width=int(18 * SS))
    img.alpha_composite(lay)

def s_hook(t):
    img = Image.new("RGBA", (W, H)); bgfill(img, (200, 190, 160), (170, 150, 120)); v = scene_v(t, "hook", 1.05, 1.15, 0, 60, -120)
    d = ImageDraw.Draw(img)
    d.rectangle((*v.P(-420, -620), *v.P(420, -330)), fill=(40, 80, 60), outline=(120, 90, 50), width=int(v.S(10)))
    d.text(v.P(-380, -580), "YOKLAMA", font=font(FA, v.S(50)), fill=(230, 230, 220))
    d.rectangle((*v.P(-600, 0), *v.P(700, 900)), fill=(150, 110, 80))
    karakter(d, v, -360, 40, 1.9, govde=(70, 70, 90), tip="teyze", ifade="saskin" if t > T_BES + .6 else "normal", kol=.8 if t < T_BES else 0, t=t)
    for k in range(5):
        x = -150 + k * 115; up = clamp01((t - T_BES - k * .18) / .25)
        d.rectangle((*v.P(x - 50, -40), *v.P(x + 50, 10)), fill=(120, 80, 50))
        karakter(d, v, x, 40 - 40 * up + 10 * math.sin(clamp01((t - T_BES - k * .18) / .3) * math.pi), 1.5, govde=COLS[k], tip="cocuk", ifade="saskin" if up > .5 else "normal", kol=up, t=t)
        if up > .5: emote(img, v, x, -170, "?", up)
    if t > T_MEH - .1: p = v.P(-300, -320); sign(img, "MEHMET!", p[0] / SS + 60, p[1] / SS, vis(t, T_MEH - .1, en("hook"), .15, .2), ORANGE, 56)
    if t > T_KALK + .05: yakin_yuz(img, "saskin", t, vis(t, T_KALK + .05, en("hook") + .3, .08, .15))
    a = vis(t, 0, T_MEH - .2, .01, .2)
    if a > 0: stamp_text(img, "SOYADIN YOK!", (W / 2, 700 * SS), FA, 140, fill=YEL, alpha=a)
    return img

def s_past(t):
    img = Image.new("RGBA", (W, H)); bgfill(img, (60, 50, 40), (30, 24, 20)); d = ImageDraw.Draw(img)
    p = clamp01((t - st("past")) / max(.5, T_1934 + .3 - st("past"))); year = int(lerp(2026, 1934, smooth(p)))
    for k in range(6):
        u = ((t * 2.2 + k / 6) % 1.0); x = 540 + 300 * math.sin(k * 2.1) * u; y = 900 - 700 * u
        lay = Image.new("RGBA", (int(260 * SS), int(300 * SS)), (240, 232, 210, int(255 * (1 - u)))); dl = ImageDraw.Draw(lay)
        dl.rectangle((0, 0, lay.width, 60 * SS), fill=(200, 50, 50, int(255 * (1 - u)))); dl.text((lay.width / 2, 180 * SS), str(year + k * 7), font=font(FA, 90 * SS), fill=(30, 30, 30, int(255 * (1 - u))), anchor="mm")
        lay = lay.rotate(u * 200 - 60, expand=True); img.alpha_composite(lay, (int(x * SS - lay.width / 2), int(y * SS - lay.height / 2)))
    stamp_text(img, str(year), (W / 2, 1000 * SS), FA, 260, fill=(240, 220, 170))
    stamp(img, "RESMÎ SOYADI YOK", 1250, T_1934 + .2, t, RED, 90)
    return img

def s_names(t):
    img = Image.new("RGBA", (W, H)); bgfill(img, (170, 200, 220), (210, 190, 150)); v = scene_v(t, "names", 1.1, 1.2, -60, 80, -100); d = ImageDraw.Draw(img)
    d.rectangle((*v.P(-900, 40), *v.P(900, 900)), fill=(190, 160, 110))
    for x in (-600, 560):
        d.rectangle((*v.P(x - 120, -300), *v.P(x + 120, 40)), fill=(230, 220, 200)); d.polygon([v.P(x - 140, -300), v.P(x, -400), v.P(x + 140, -300)], fill=(170, 80, 60))
    karakter(d, v, -260, 40, 1.9, tip="amca", ifade="mutlu", t=t); karakter(d, v, -80, 40, 1.6, govde=(60, 120, 200), tip="", ifade="mutlu", t=t)
    la = clamp01((t - T_HAS + .2) / .6)
    if la > 0: glow_path(img, [(v.P(-260, -260)[0] / SS, v.P(-260, -260)[1] / SS), (v.P(-170, -330)[0] / SS, v.P(-170, -330)[1] / SS), (v.P(-80, -230)[0] / SS, v.P(-80, -230)[1] / SS)], la, YEL, 5)
    p = v.P(-170, -380); sign(img, "HASAN OĞLU MEHMET", p[0] / SS, p[1] / SS, vis(t, T_HAS, T_LAK - .1, .2, .2), YEL, 40)
    for k, (nm, x) in enumerate((("UZUN", 120), ("KÖSE", 260), ("DEMİRCİ", 400))):
        a = clamp01((t - T_LAK - k * .25) / .3)
        karakter(d, v, x, 40, 1.6 + (.3 if nm == "UZUN" else 0), govde=COLS[k + 2], tip="amca" if k == 2 else "", ifade="mutlu", t=t)
        if a > 0: p = v.P(x, -300 - 120 * (1 - back(a))); sign(img, nm, p[0] / SS, p[1] / SS, a, ORANGE, 34)
    if t > T_LAK: p = v.P(260, -420); sign(img, "LAKAPLAR (TEMSİLÎ)", p[0] / SS, p[1] / SS, vis(t, T_LAK + .8, en("names"), .2, .2), WHITE, 24)
    return img

def s_city(t):
    img = Image.new("RGBA", (W, H)); bgfill(img, (120, 160, 200), (60, 70, 90)); v = scene_v(t, "city", 1.0, 1.25, 0, 0, -150); d = ImageDraw.Draw(img)
    d.rectangle((*v.P(-380, -650), *v.P(380, 100)), fill=(200, 150, 100)); d.rectangle((*v.P(-420, -380), *v.P(420, -120)), fill=(180, 120, 80))   # cumba
    for x in (-280, -140, 0, 140, 280):
        d.rectangle((*v.P(x - 45, -560), *v.P(x + 45, -440)), fill=(60, 50, 50)); d.rectangle((*v.P(x - 45, -340), *v.P(x + 45, -180)), fill=(60, 50, 50))
    d.polygon([v.P(-440, -650), v.P(0, -780), v.P(440, -650)], fill=(140, 60, 50)); d.rectangle((*v.P(-80, -80), *v.P(80, 100)), fill=(90, 60, 40))
    for k, (txt, tt) in enumerate((("…ZADE", T_ZADE), ("…OĞLU", T_OGLU))):
        a = clamp01((t - tt + .1) / .3)
        if a > 0:
            p = v.P(-200 + k * 400, -30); sign(img, txt, p[0] / SS, p[1] / SS - 40 * (1 - back(a)), a, (200, 160, 255), 50, bg=(40, 30, 50))
    p = v.P(0, -820); sign(img, "ŞEHİRDE AİLE ADLARI", p[0] / SS, p[1] / SS, vis(t, st("city") + .2, en("city"), .2, .2), WHITE, 32)
    return img

def meclis(d, v, t, hands=0.):
    d.rectangle((*v.P(-1500, -2500), *v.P(1500, 2500)), fill=(110, 60, 50))
    for r in range(4):
        y = -40 + r * 140; n = 5 + r
        for k in range(n):
            x = (k - (n - 1) / 2) * 150
            karakter(d, v, x, y, 1.1 + r * .12, govde=COLS[(k + r) % 6], tip="amca" if (k + r) % 3 == 0 else "", ifade="mutlu", kol=hands * (1 if (k + r) % 2 else .7), t=t)
            d.rectangle((*v.P(x - 60, y - 40), *v.P(x + 60, y + 30)), fill=(150, 90, 60))
def s_law(t):
    img = Image.new("RGBA", (W, H)); v = scene_v(t, "law", 1.0, 1.15, 0, 0, -80); d = ImageDraw.Draw(img)
    meclis(d, v, t, clamp01((t - T_KAB + .3) / .4))
    pa = clamp01((t - T_KAN + .2) / .5)
    if pa > 0:
        lay = Image.new("RGBA", (int(520 * SS), int(680 * SS)), (245, 238, 220, 255)); dl = ImageDraw.Draw(lay)
        dl.text((lay.width / 2, 90 * SS), "SOYADI KANUNU", font=font(FA, 64 * SS), fill=(30, 30, 30), anchor="mm"); dl.text((lay.width / 2, 160 * SS), "No. 2525", font=font(F9, 34 * SS), fill=(80, 80, 80), anchor="mm")
        for k in range(10): dl.rectangle((50 * SS, (220 + k * 38) * SS, lay.width - 50 * SS, (234 + k * 38) * SS), fill=(160, 160, 160))
        lay = lay.rotate(-4 + 6 * (1 - pa), expand=True)
        img.alpha_composite(lay, (int(W / 2 - lay.width / 2), int((740 - 300 * (1 - pa)) * SS - lay.height / 2)))
    stamp(img, "21 HAZİRAN 1934", 1000, T_KAB, t, RED, 100)
    return img

def s_office(t):
    img = Image.new("RGBA", (W, H)); bgfill(img, (200, 210, 200), (150, 160, 150)); v = scene_v(t, "office", 1.0, 1.15, 0, 120, -100); d = ImageDraw.Draw(img)
    d.rectangle((*v.P(-900, -700), *v.P(900, 900)), fill=(180, 190, 180)); d.rectangle((*v.P(80, -500), *v.P(500, -40)), fill=(120, 90, 60)); d.rectangle((*v.P(130, -460), *v.P(450, -200)), fill=(170, 210, 230))
    d.text(v.P(290, -560), "NÜFUS", font=font(FA, v.S(70)), fill=(40, 40, 40), anchor="mm")
    karakter(d, v, 290, -200, 1.4, govde=(60, 70, 90), tip="", ifade="normal", t=t)
    for k in range(5): karakter(d, v, -100 - k * 130, 40, 1.6, govde=COLS[k], tip=["amca", "teyze", "", "amca", "cocuk"][k], ifade="normal", t=t)
    karakter(d, v, 60, 40, 1.8, govde=(120, 80, 60), tip="amca", ifade="mutlu", kol=.9 if t > T_REIS else 0, t=t)
    p = v.P(60, -330); sign(img, "AİLE REİSİ", p[0] / SS, p[1] / SS, vis(t, T_REIS - .2, en("office"), .2, .2), YEL, 32)
    if t > T_REIS:
        word = "DEMİR"; n = int(clamp01((t - T_REIS) / 1.0) * len(word) + .99)
        sign(img, "SOYADI: " + word[:n] + ("|" if int(t * 4) % 2 else ""), 540, 620, 1, YEL, 56, bg=(20, 20, 26))
    for k in range(8):
        u = ((t * .9 + k / 8) % 1.0); x = (120 + k * 120) * SS; y = (lerp(-100, 1500, u)) * SS
        if t > T_ZOR: d.rectangle((x - 40 * SS, y - 50 * SS, x + 40 * SS, y + 50 * SS), fill=(240, 236, 220), outline=(150, 150, 150))
    if t > T_ZOR: telemetry(img, "Her aileye", "1 SOYADI", vis(t, T_ZOR, en("office"), .2, .2))
    return img

BAN = [("RÜTBE", "rutbe"), ("MEMURİYET", "memur"), ("AŞİRET", "asiret"), ("YABANCI IRK / MİLLET", "yab"), ("AHLAKA AYKIRI · GÜLÜNÇ", "gul")]
def ban_icon(d, kind, cx, cy, s):
    if kind == "rutbe":
        d.rectangle((cx - 120 * s, cy - 30 * s, cx + 120 * s, cy + 30 * s), fill=(200, 170, 60)); [d.ellipse((cx + k * 60 * s - 16 * s, cy - 16 * s, cx + k * 60 * s + 16 * s, cy + 16 * s), fill=(250, 230, 120)) for k in (-1, 0, 1)]
    elif kind == "memur":
        d.ellipse((cx - 90 * s, cy - 90 * s, cx + 90 * s, cy + 90 * s), outline=(180, 40, 40), width=int(14 * s)); d.text((cx, cy), "MÜHÜR", font=font(FA, 40 * s), fill=(180, 40, 40), anchor="mm")
    elif kind == "asiret":
        d.polygon([(cx - 140 * s, cy + 80 * s), (cx, cy - 100 * s), (cx + 140 * s, cy + 80 * s)], fill=(140, 100, 60)); d.polygon([(cx - 30 * s, cy + 80 * s), (cx, cy + 10 * s), (cx + 30 * s, cy + 80 * s)], fill=(60, 40, 30))
    elif kind == "yab":
        d.ellipse((cx - 100 * s, cy - 100 * s, cx + 100 * s, cy + 100 * s), fill=(60, 130, 200)); d.arc((cx - 50 * s, cy - 100 * s, cx + 50 * s, cy + 100 * s), 0, 360, fill=(220, 240, 255), width=int(6 * s)); d.line([(cx - 100 * s, cy), (cx + 100 * s, cy)], fill=(220, 240, 255), width=int(6 * s))
    else:
        d.ellipse((cx - 70 * s, cy - 70 * s, cx + 70 * s, cy + 70 * s), fill=(230, 40, 40)); d.ellipse((cx - 30 * s, cy - 40 * s, cx - 5 * s, cy - 15 * s), fill=(255, 150, 150))
def s_ban(t):
    img = Image.new("RGBA", (W, H)); bgfill(img, (40, 30, 40), (20, 16, 24)); d = ImageDraw.Draw(img)
    ts = [T_RUT, T_MEM, T_ASI, T_YAB, T_AHL]
    cur = -1
    for k, tt in enumerate(ts):
        if t >= tt - .1: cur = k
    if t < T_RUT - .1:
        stamp_text(img, "HER SOYADI SERBEST DEĞİL", (W / 2, 900 * SS), FA, 80, fill=YEL, alpha=vis(t, T_SER - .1, T_RUT, .2, .2))
    elif t < T_PASA - .2:
        nm, kind = BAN[cur]; t0 = ts[cur]; a = clamp01((t - t0 + .1) / .25)
        sc = SS * (.7 + .3 * back(a)); ban_icon(d, kind, W / 2, 880 * SS, sc)
        sign(img, nm, 540, 1160, a, WHITE, 48, bg=(30, 20, 30)); xmark(img, 540, 880, 170, clamp01((t - t0 - .4) / .2))
        for k in range(cur): sign(img, BAN[k][0], 540, 420 + k * 60, .8, (255, 120, 120), 26, bg=(30, 20, 30))
    else:
        karakter(d, SV(0, -300, 1), 0, 380, 3.0, govde=(120, 80, 60), tip="amca", ifade="uzgun", t=t)
        stamp_text(img, "PAŞA", (W / 2, 640 * SS), FA, 220, fill=(240, 200, 80)); stamp(img, "YASAK", 660, T_PASA + .3, t, RED, 160, -12)
    return img

def s_ataturk(t):
    img = Image.new("RGBA", (W, H)); v = scene_v(t, "ataturk", 1.0, 1.1, 0, 0, -60); d = ImageDraw.Draw(img)
    meclis(d, v, t, (math.sin(t * 10) * .5 + .5) * clamp01((t - T_MEC) / .3))
    word = "ATATÜRK"; n = int(clamp01((t - T_ATA + .1) / 1.2) * len(word) + .99) if t > T_ATA - .1 else 0
    if n:
        glow(img, (W / 2, 700 * SS), 320 * SS, (255, 210, 100), .5)
        stamp_text(img, word[:n], (W / 2, 700 * SS), FA, 190, fill=(255, 215, 90))
    if t > T_AYR - .2: sign(img, "AYRI BİR KANUNLA · 24 KASIM 1934", 540, 860, vis(t, T_AYR - .2, en("ataturk"), .2, .2), WHITE, 34)
    return img

TR = None
G = json.load(open("countries50.json"))
for f in G["features"]:
    if f["properties"].get("name") in ("Turkey", "Türkiye") and f.get("geometry"): TR = shape(f["geometry"])
def s_inonu(t):
    img = Image.new("RGBA", (W, H)); bgfill(img, (30, 70, 110), (20, 40, 70)); d = ImageDraw.Draw(img)
    def P(lon, lat): return ((540 + (lon - 35.5) * 52) * SS, (900 - (lat - 39) * 68) * SS)
    if TR is not None:
        for poly in getattr(TR, "geoms", [TR]): d.polygon([P(*c[:2]) for c in poly.exterior.coords], fill=(214, 200, 168), outline=(150, 130, 100))
    ino = P(30.15, 39.82)
    if t > T_YAK:
        karakter(d, SV(0, 0, 1), -260, 1450 - 1000, 2.0, govde=(230, 200, 120), tip="", ifade="mutlu", kol=.8, t=t)
    if t > T_INO - .3:
        k = clamp01((t - T_INO + .3) / .8)
        for sx in (-1, 1):
            a0 = (ino[0] + sx * 160 * SS, ino[1] - 60 * SS); d.line([a0, (lerp(a0[0], ino[0], k), lerp(a0[1], ino[1], k))], fill=(255, 80, 60) if sx < 0 else (80, 160, 255), width=int(10 * SS))
        glow(img, ino, 60 * SS, YEL, k * .9)
        sign(img, "İNÖNÜ", ino[0] / SS, ino[1] / SS - 70, k, YEL, 44)
    # İsmet Paşa kartı
    ca = clamp01((t - T_ISM + .1) / .4)
    if ca > 0:
        lay = Image.new("RGBA", (int(420 * SS), int(520 * SS)), (240, 232, 214, 255)); dl = ImageDraw.Draw(lay)
        sv = SV(0, 0, 1); karakter(dl, SV(-210 + 540, -380 + 1000, 1), 0, 0, 2.4, govde=(90, 100, 80), tip="", ifade="normal", t=t)
        dl.text((lay.width / 2, 440 * SS), "İSMET PAŞA", font=font(FA, 48 * SS), fill=(30, 30, 30), anchor="mm")
        img.alpha_composite(lay, (int(700 * SS - lay.width / 2), int((1320 - 80 * (1 - back(ca))) * SS - lay.height / 2)))
        if t > T_SAV - .2:
            u = clamp01((t - T_SAV + .2) / .7); x = lerp(ino[0] / SS, 700, u); y = lerp(ino[1] / SS, 1520, u)
            sign(img, "İNÖNÜ", x, y, 1, (120, 200, 255), 50)
    return img

def s_end(t):
    img = Image.new("RGBA", (W, H)); bgfill(img, (30, 40, 70), (15, 18, 30)); d = ImageDraw.Draw(img)
    lay = Image.new("RGBA", (int(820 * SS), int(500 * SS)), (220, 235, 245, 255)); dl = ImageDraw.Draw(lay)
    dl.rectangle((0, 0, lay.width, 70 * SS), fill=(200, 40, 50)); dl.text((30 * SS, 35 * SS), "KİMLİK KARTI", font=font(F9, 34 * SS), fill=WHITE, anchor="lm")
    dl.rectangle((40 * SS, 110 * SS, 260 * SS, 400 * SS), fill=(170, 180, 190))
    dl.text((300 * SS, 140 * SS), "ADI: ………", font=font(F9, 40 * SS), fill=(40, 40, 50)); dl.text((300 * SS, 230 * SS), "SOYADI: ???", font=font(F9, 48 * SS), fill=(200, 40, 50))
    img.alpha_composite(lay, (int(W / 2 - lay.width / 2), int(560 * SS)))
    glow(img, (W / 2 + 100 * SS, 815 * SS), 160 * SS, YEL, .4 + .3 * math.sin(t * 6))
    msgs = ["Benim dedem demirciymiş!", "Bizimki köyün adından", "Dedemin lakabı soyadı oldu", "Bizim soyadı nereden?"]
    for k, m in enumerate(msgs):
        u = clamp01((t - T_YOR + .4 - k * .35) / .4)
        if u > 0: sign(img, m, 540 + (k % 2 * 2 - 1) * 120, 1380 - k * 0 + (k * 80) - 40 * (1 - u), u, WHITE, 30, bg=(40, 50, 80))
    stamp_text(img, "SENİN SOYADININ", (W / 2, 330 * SS), FA, 100, fill=WHITE, alpha=vis(t, T_HIK - .2, TOTAL, .2, .2))
    stamp_text(img, "HİKÂYESİ NE?", (W / 2, 460 * SS), FA, 130, fill=YEL, alpha=vis(t, T_HIK - .2, TOTAL, .2, .2))
    return img

SCENES = [("hook", s_hook), ("past", s_past), ("names", s_names), ("city", s_city), ("law", s_law), ("office", s_office), ("ban", s_ban), ("ataturk", s_ataturk), ("inonu", s_inonu), ("end", s_end)]
def frame(t):
    fn = SCENES[0][1]
    for sc, f in SCENES:
        if t >= st(sc) - .25: fn = f
    img = fn(t)
    # sahne geçişi: hızlı beyaz flaş
    for sc, f in SCENES[1:]:
        dt = t - (st(sc) - .25)
        if 0 <= dt < .18: img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(160 * (1 - dt / .18)))))
    if st("past") <= t < st("city"): img.alpha_composite(Image.new("RGBA", img.size, (120, 90, 40, 50)))   # sepya
    return finish(img, t, cap_y=1640)

if __name__ == "__main__": main(frame)
