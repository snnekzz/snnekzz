"""Video 24: Galata Kulesi – Sıfırdan Sen Yap (sen dili). Sürekli değişen sahneler, ib.py kullanır."""
import ib
from ib import *

T = lambda sc, *n: cue(sc, *n)
# --- kelime tetikleri ---
T_SEN = T("hook", "sen"); T_TUC = T("hook", "tüccar"); T_HAL = T("hook", "haliç", "haric"); T_GAL = T("hook", "galata")
T_MAH = T("hook", "mahallen"); T_DUS = T("hook", "düşman"); T_GOR = T("hook", "göremiyorsun")
T_DIY = T("sur", "diyorsun"); T_SUR = T("sur", "sur"); T_ORU = T("sur", "örüyorsun"); T_ARK = T("sur", "arkasını"); T_OLM = T("sur", "olmuyor")
T_SON = T("kule", "sonra"); T_SRL = T("kule", "surların"); T_YUK = T("kule", "yüksek"); T_KUL = T("kule", "kule"); T_TAS = T("kule", "taştan"); T_YUV = T("kule", "yuvarlak")
T_DUV = T("olcu", "duvarlarını"); T_375 = T("olcu", "metre"); T_KAL = T("olcu", "kalınlığında"); T_TAB = T("olcu", "tabanının"); T_16 = T("olcu", "16", "metreyi")
T_ART = T("olcu", "artık"); T_HAL2 = T("olcu", "haric", "haliç"); T_BOG = T("olcu", "boğaz")
T_YIL = T("gozcu", "yıllar"); T_OSM = T("gozcu", "osmanlı"); T_YEN = T("gozcu", "yeni"); T_ASI = T("gozcu", "asıl"); T_YAN = T("gozcu", "yangın")
T_AHS = T("gozcu", "ahşap"); T_GOZ = T("gozcu", "gözlüler", "gözcüler"); T_GEC = T("gozcu", "gece"); T_GUN = T("gozcu", "gündüz"); T_GZT = T("gozcu", "gözetleniyor")
T_SOR = T("yangin", "sorun"); T_YNY = T("yangin", "yanıyor"); T_1794 = T("yangin", "1794"); T_HAS = T("yangin", "hasara"); T_ON1 = T("yangin", "onarıyorsun")
T_1831 = T("yangin", "1831"); T_YN2 = T("yangin", "yine"); T_SIV = T("yangin", "sivri"); T_KLH = T("yangin", "kulağ", "külah", "takıyorsun")
T_ON2 = T_KLH - 2.3
T_1875 = T("firtina", "1875"); T_FRT = T("firtina", "fırtına"); T_YIK = T("firtina", "yıkıyor"); T_KS = T("firtina", "külahsız"); T_SNA = T("firtina", "sonuna")
T_1965 = T("beton", "1965"); T_KOL = T("beton", "kolları"); T_AHB = T("beton", "ahşabı"); T_BET = T("beton", "beton"); T_GKL = T("beton", "külahı"); T_1967 = T("beton", "1967"); T_KAP = T("beton", "kapılar")
T_TEB = T("tebrik", "tebrikler"); T_SUS = T("tebrik", "süsle"); T_66 = T("tebrik", "66"); T_GLT = T("tebrik", "galata"); T_SIF = T("tebrik", "sıfırdan"); T_670 = T("tebrik", "670")
T_SRD = T("end", "sıradaki"); T_SEC = T("end", "seç"); T_YOR = T("end", "yorumlara")

ib.ENT.update({"galata": YEL, "galatada": YEL, "kule": YEL, "kulesini": YEL, "kuleyi": YEL, "olmuyor": RED, "yangın": RED, "yanıyor": RED,
               "fırtına": (140, 180, 255), "beton": (190, 190, 200), "külah": ORANGE, "külahı": ORANGE, "külahsız": ORANGE, "tebrikler": GREEN,
               "haliçin": (90, 180, 255), "boğazı": (90, 180, 255), "sur": ORANGE, "düşman": RED, "sen": YEL})
ib.HUD_ITEMS = [(T_DUV, T_KAL + .6, "Duvar kalınlığı", "3,75 m"), (T_TAB, T_16 + .8, "Taban çapı", "16,45 m"),
                (T_SUS, T_66 + 1.2, "Yükseklik", "66,9 m")]
GEN = (200, 50, 50)          # Ceneviz kırmızısı
STONE = (196, 178, 150); STONE_D = (150, 132, 108); ROOF = (70, 82, 96)

class SV:
    def __init__(s, cx=0, cy=0, z=1.): s.cx, s.cy, s.z = cx, cy, z
    def P(s, x, y): return ((540 + (x - s.cx) * s.z) * SS, (1000 + (y - s.cy) * s.z) * SS)
    def S(s, l): return l * s.z * SS
def kv(t, keys):
    """[(t, cx, cy, z)] arası yumuşak kamera"""
    if t <= keys[0][0]: return SV(*keys[0][1:])
    for a, b in zip(keys[:-1], keys[1:]):
        if a[0] <= t <= b[0]:
            p = smooth((t - a[0]) / max(.01, b[0] - a[0]))
            return SV(lerp(a[1], b[1], p), lerp(a[2], b[2], p), math.exp(lerp(math.log(a[3]), math.log(b[3]), p)))
    return SV(*keys[-1][1:])

_BG = {}
def bgfill(img, top, bot):
    k = (top, bot)
    if k not in _BG:
        g = Image.new("RGBA", (1, 64));
        for y in range(64): g.putpixel((0, y), tuple(int(lerp(top[i], bot[i], y / 63)) for i in range(3)) + (255,))
        _BG[k] = g.resize((W, H), Image.BILINEAR)
    img.alpha_composite(_BG[k])
def mix(c1, c2, p): return tuple(int(lerp(c1[i], c2[i], clamp01(p))) for i in range(3))
def stamp(img, txt, y, t0, t, col=YEL, size=120, rot=-6, t1=1e9, x=540):
    if t < t0 or t > t1 + .25: return
    a = clamp01((t - t0) / .12) * (1 - clamp01((t - t1) / .25)); sc = 1.6 - .6 * back(clamp01((t - t0) / .35))
    stamp_text(img, txt, (x * SS, y * SS), FA, size, fill=col, alpha=a, scale=sc, rot=rot)
def xmark(img, x, y, r, a):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); X, Y, R = x * SS, y * SS, r * SS
    d.line([(X - R, Y - R), (X + R, Y + R)], fill=A(RED, a), width=int(20 * SS)); d.line([(X - R, Y + R), (X + R, Y - R)], fill=A(RED, a), width=int(20 * SS))
    img.alpha_composite(lay)
def tag(img, v, txt, x, y, a=1., col=ORANGE, size=34):
    if a <= .01: return
    p = v.P(x, y); sign(img, txt, p[0] / SS, p[1] / SS, a, col, size, bg=(20, 16, 12))
def sen_ok(img, v, x, y, t, a=1.):
    """karakterin üstünde zıplayan 'SEN' oku"""
    if a <= .01: return
    b = 8 * math.sin(t * 7); p = v.P(x, y - 30 + b)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); s = v.S(1)
    d.polygon([(p[0] - 22 * s, p[1] - 30 * s), (p[0] + 22 * s, p[1] - 30 * s), (p[0], p[1])], fill=A(YEL, a))
    img.alpha_composite(lay)
    stamp_text(img, "SEN", (p[0], p[1] - 62 * s), FA, 46 * min(v.z, 1.4), fill=YEL, alpha=a)
def balon(img, v, x, y, txt, a, col=WHITE):
    """konuşma balonu"""
    if a <= .01: return
    p = v.P(x, y); f = font(F9, 40 * SS); w = f.getlength(txt) + 60 * SS; h = 90 * SS
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    sc = .5 + .5 * back(a); w *= sc; h *= sc
    x0 = min(max(p[0] - w / 2, 40 * SS), W - 40 * SS - w); y0 = p[1] - h
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=int(30 * SS * sc), fill=A(col, a), outline=A(BLACK, a), width=int(4 * SS))
    d.polygon([(p[0] - 20 * SS, y0 + h - 2), (p[0] + 10 * SS, y0 + h - 2), (p[0] - 30 * SS, y0 + h + 40 * SS * sc)], fill=A(col, a))
    d.text((x0 + w / 2, y0 + h / 2), txt, font=font(F9, 40 * SS * sc), fill=A(BLACK, a), anchor="mm")
    img.alpha_composite(lay)
def flames(d, v, x, y, w, h, t, a=1., seed=0):
    """titreşen alevler: (x,y) taban ortası"""
    if a <= .01: return
    q = random.Random(seed)
    for k in range(9):
        ox = q.uniform(-.5, .5) * w; hh = h * (.5 + .5 * q.random()) * (.75 + .25 * math.sin(t * 13 + k * 1.7)) * a
        ww = w * .22
        for col, sc in (((255, 90, 20), 1.), ((255, 190, 40), .62), ((255, 245, 180), .3)):
            d.polygon([v.P(x + ox - ww * sc, y), v.P(x + ox + math.sin(t * 9 + k) * 10, y - hh * sc), v.P(x + ox + ww * sc, y)], fill=col)
def smoke(img, v, x, y, t, a=1., n=7):
    if a <= .01: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(n):
        u = ((t * .5 + k / n) % 1); r = v.S(30 + 70 * u)
        p = v.P(x + 40 * math.sin(k * 2.1 + t) + 120 * u, y - 380 * u)
        d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=(60, 60, 64, int(150 * a * (1 - u))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6 * SS)))

# ---------- dünya: Galata tepesi yan görünüş ----------
TW = 116          # kule gövde genişliği (16,45 m ≈ 7 birim/m)
def hill(d, v, sea=(40, 110, 170)):
    d.rectangle((*v.P(-3000, 230), *v.P(-380, 1600)), fill=sea)
    d.polygon([v.P(-520, 240), v.P(-300, 170), v.P(-120, 60), v.P(0, 20), v.P(160, 50), v.P(500, 150), v.P(1400, 210), v.P(1400, 1600), v.P(-520, 1600)], fill=(120, 140, 80))
    d.polygon([v.P(-520, 240), v.P(-300, 170), v.P(-120, 60), v.P(0, 20), v.P(160, 50), v.P(500, 150), v.P(1400, 210), v.P(1400, 260), v.P(-520, 300)], fill=(140, 160, 92))
HOUSES = [(-330, 175), (-250, 140), (-180, 110), (-90, 70), (110, 55), (200, 85), (290, 110), (380, 135), (470, 155), (-410, 205)]
def houses(d, v, t, t0=-1, wood=False, burn=0.):
    for i, (x, y) in enumerate(HOUSES):
        p = clamp01((t - t0 - i * .07) / .25) if t0 >= 0 else 1
        if p <= 0: continue
        h = 60 * back(p); wall = (150, 100, 60) if wood else (225, 205, 170)
        d.rectangle((*v.P(x - 32, y - h), *v.P(x + 32, y)), fill=wall, outline=(90, 60, 40), width=max(1, int(v.S(2))))
        d.polygon([v.P(x - 40, y - h), v.P(x, y - h - 34 * p), v.P(x + 40, y - h)], fill=(170, 70, 50))
        d.rectangle((*v.P(x - 10, y - 30 * p), *v.P(x + 6, y)), fill=(80, 50, 30))
        if wood:
            for yy in range(int(y - h + 12), int(y), 12): d.line([v.P(x - 32, yy), v.P(x + 32, yy)], fill=(120, 76, 44), width=max(1, int(v.S(2))))
def wall_line(d, v, p, h=70, col=(170, 150, 120)):
    """surlar: tepeden aşağı iki yana uzanan duvar (p 0..1 örülme)"""
    pts = [(-500, 250), (-300, 190), (-140, 80), (0, 34), (170, 70), (500, 170), (800, 210)]
    hh = h * p
    for a, b in zip(pts[:-1], pts[1:]):
        d.polygon([v.P(a[0], a[1]), v.P(b[0], b[1]), v.P(b[0], b[1] - hh), v.P(a[0], a[1] - hh)], fill=col, outline=(110, 95, 75))
        n = int(abs(b[0] - a[0]) // 30)
        for k in range(n):                      # mazgallar
            x = a[0] + (b[0] - a[0]) * (k + .5) / n; y = a[1] + (b[1] - a[1]) * (k + .5) / n - hh
            if k % 2 == 0 and p > .9: d.rectangle((*v.P(x - 8, y - 14), *v.P(x + 8, y)), fill=col)
def tower(d, v, x=0, yb=30, build=1., cone=1., cone_dy=0., cone_rot=0., stone=1., broken=0., cut=0., floors="ahsap", flag=None, t=0., door=0.):
    """Galata Kulesi yan görünüş. build: gövde yükselmesi, cone: külah görünürlüğü"""
    H_BODY = 330; hb = H_BODY * build; w = TW / 2
    if hb > 1:
        top = yb - hb
        d.rectangle((*v.P(x - w, top), *v.P(x + w, yb)), fill=STONE)
        d.rectangle((*v.P(x - w, top), *v.P(x - w + 22, yb)), fill=STONE_D)     # gölge (silindir hissi)
        d.rectangle((*v.P(x + w - 14, top), *v.P(x + w, yb)), fill=(214, 198, 172))
        if stone > 0:
            for k, yy in enumerate(range(int(yb), int(top), -16)):
                d.line([v.P(x - w, yy), v.P(x + w, yy)], fill=STONE_D, width=max(1, int(v.S(1.5))))
                for xx in range(-int(w) + (12 if k % 2 else 0), int(w), 26): d.line([v.P(x + xx, yy), v.P(x + xx, yy - 16)], fill=STONE_D, width=max(1, int(v.S(1.2))))
        for wy in (yb - 90, yb - 170, yb - 250):                     # pencereler
            if wy - 30 > top: d.rounded_rectangle((*v.P(x - 8, wy - 30), *v.P(x + 8, wy)), radius=int(v.S(8)), fill=(40, 34, 30))
        if door > 0: d.rectangle((*v.P(x - 16, yb - 44), *v.P(x + 16, yb)), fill=(60, 40, 26))
        if door < 1: d.rectangle((*v.P(x - 16, yb - 44), *v.P(x - 16 + 32 * (1 - door), yb)), fill=(120, 80, 46))
        if cut > 0:                                                   # kesit: iç katlar
            cw = (w - 14) * smooth(cut)
            d.rectangle((*v.P(x - cw, top + 10), *v.P(x + cw, yb - 2)), fill=(50, 44, 40))
            for fy in range(int(yb - 60), int(top + 20), -58):
                if floors == "ahsap": c = (150, 100, 56)
                elif floors == "bos": continue
                else: c = (175, 175, 182)
                d.rectangle((*v.P(x - cw, fy - 8), *v.P(x + cw, fy)), fill=c)
                if floors == "ahsap":
                    for xx in range(int(x - cw), int(x + cw), 18): d.line([v.P(xx, fy - 8), v.P(xx, fy)], fill=(110, 70, 40), width=1)
        if build >= .999:
            bt = yb - H_BODY
            if broken < 1:   # balkon + üst kat
                d.rectangle((*v.P(x - w - 12, bt), *v.P(x + w + 12, bt + 14)), fill=(170, 150, 122))
                for xx in range(-int(w) - 8, int(w) + 10, 14): d.line([v.P(x + xx, bt - 22), v.P(x + xx, bt)], fill=(90, 80, 70), width=max(1, int(v.S(2))))
                d.line([v.P(x - w - 12, bt - 22), v.P(x + w + 12, bt - 22)], fill=(90, 80, 70), width=max(1, int(v.S(3))))
                d.rectangle((*v.P(x - w + 6, bt - 70), *v.P(x + w - 6, bt)), fill=STONE)
                for xx in (-34, -12, 12, 34):
                    d.rounded_rectangle((*v.P(x + xx - 7, bt - 60), *v.P(x + xx + 7, bt - 30)), radius=int(v.S(7)), fill=(40, 34, 30))
            if broken > 0:   # yangın hasarı: tepe yıkık
                q = random.Random(3)
                pts = [v.P(x - w, bt + 14)] + [v.P(x - w + k * TW / 8, bt - 40 * (1 - broken) + q.uniform(0, 40) * broken) for k in range(9)] + [v.P(x + w, bt + 14)]
                d.polygon(pts, fill=(80, 70, 62))
            ct = bt - 70
            if cone > 0 and broken < .5:
                cy0 = ct - cone_dy; ch = 110
                pts = [(-w + 2, 0), (0, -ch), (w - 2, 0)]
                ca, sa = math.cos(cone_rot), math.sin(cone_rot)
                P2 = [v.P(x + px * ca - py * sa, cy0 + px * sa + py * ca) for px, py in pts]
                d.polygon(P2, fill=ROOF)
                d.polygon([P2[0], P2[1], v.P(x + (-w * .4) * ca, cy0 + (-w * .4) * sa)], fill=(56, 66, 78))
                tip = v.P(x + ch * sa, cy0 - ch * ca)
                d.line([tip, (tip[0] + v.S(18) * sa, tip[1] - v.S(18) * ca)], fill=(220, 190, 80), width=max(1, int(v.S(4))))
                d.ellipse((tip[0] - v.S(5), tip[1] - v.S(5), tip[0] + v.S(5), tip[1] + v.S(5)), fill=(240, 200, 80))
            if flag:
                fx, fy = x, (ct - 130 if cone > 0 and broken < .5 else ct - 10)
                d.line([v.P(fx, fy), v.P(fx, fy - 70)], fill=(60, 50, 40), width=max(1, int(v.S(4))))
                wv = math.sin(t * 6) * 6
                d.polygon([v.P(fx, fy - 70), v.P(fx + 60, fy - 60 + wv), v.P(fx, fy - 40)], fill=WHITE if flag == "ceneviz" else (200, 30, 40))
                if flag == "ceneviz":
                    d.line([v.P(fx + 20, fy - 66), v.P(fx + 20, fy - 46)], fill=GEN, width=max(1, int(v.S(5))))
                    d.line([v.P(fx + 6, fy - 57), v.P(fx + 36, fy - 57 + wv * .5)], fill=GEN, width=max(1, int(v.S(5))))
    return yb - 330 - 70
def ship(d, v, x, y, s=1., sail=(240, 235, 220), hull=(110, 70, 40), t=0.):
    bob = 4 * math.sin(t * 2 + x)
    d.polygon([v.P(x - 70 * s, y + bob), v.P(x + 70 * s, y + bob), v.P(x + 50 * s, y + 26 * s + bob), v.P(x - 50 * s, y + 26 * s + bob)], fill=hull)
    d.line([v.P(x, y + bob), v.P(x, y - 110 * s + bob)], fill=(70, 50, 30), width=max(1, int(v.S(4 * s))))
    d.polygon([v.P(x + 4 * s, y - 104 * s + bob), v.P(x + 60 * s, y - 20 * s + bob), v.P(x + 4 * s, y - 14 * s + bob)], fill=sail)
    d.polygon([v.P(x - 4 * s, y - 90 * s + bob), v.P(x - 44 * s, y - 20 * s + bob), v.P(x - 4 * s, y - 20 * s + bob)], fill=sail)

def sky_day(img): bgfill(img, (110, 170, 225), (200, 225, 240))
# ---------- sahneler ----------
def s_hook(t):
    img = Image.new("RGBA", (W, H))
    if t < T_SEN - .15:     # kuşbakışı harita: Haliç + Galata
        bgfill(img, (40, 100, 160), (30, 80, 140)); d = ImageDraw.Draw(img)
        z = 1. + .8 * smooth(t / max(.5, T_SEN)); v = SV(80 * smooth(t / T_SEN), -40, z)
        d.polygon([v.P(-900, -900), v.P(-60, -900), v.P(-40, -300), v.P(-160, 100), v.P(-700, 300), v.P(-900, 300)], fill=(200, 185, 150))   # tarihî yarımada
        d.polygon([v.P(60, -900), v.P(900, -900), v.P(900, 300), v.P(300, 120), v.P(120, -100)], fill=(214, 198, 160))                      # Galata yakası
        d.polygon([v.P(-60, -900), v.P(60, -900), v.P(120, -100), v.P(300, 120), v.P(900, 300), v.P(900, 400), v.P(-160, 100), v.P(-40, -300)], fill=(50, 120, 190))
        tag(img, v, "HALİÇ", 0, -500, vis(t, .1, 9), (120, 200, 255)); tag(img, v, "GALATA", 330, -150, vis(t, .4, 9), YEL)
        glow(img, v.P(200, -60), v.S(70), YEL, .7 + .3 * math.sin(t * 8))
        stamp(img, "1348", 520, 0, t, YEL, 200, -4)
        return img
    v = kv(t, [(T_SEN, -40, -50, 2.4), (T_HAL - .2, -40, -40, 2.2), (T_GAL, -420, 80, 1.5), (T_MAH, 20, -10, 1.6), (T_DUS, -330, 40, 1.15), (en("hook"), -350, 30, 1.25)])
    sky_day(img); d = ImageDraw.Draw(img)
    hill(d, v)
    houses(d, v, t, T_MAH - .3)
    for i, sx in enumerate((-700, -900, -1150)): ship(d, v, sx, 230, .8, t=t)
    if t > T_DUS - .2:
        ex = lerp(-1700, -1300, smooth((t - T_DUS) / 2.))
        ship(d, v, ex, 225, 1.1, sail=(40, 30, 30), hull=(40, 30, 28), t=t)
        tag(img, v, "DÜŞMAN", ex, 40, vis(t, T_DUS, 99), RED)
    # tüccar = SEN
    kx = -40; ky = 22
    d.rectangle((*v.P(kx + 40, ky - 46), *v.P(kx + 120, ky)), fill=(150, 100, 60))   # tezgâh/sandık
    d.rectangle((*v.P(kx + 52, ky - 70), *v.P(kx + 92, ky - 46)), fill=(200, 150, 70))
    sas = t > T_GOR - .2
    karakter(d, v, kx, ky, 1.15, govde=GEN, tip="amca", ifade="saskin" if sas else "mutlu", kol=.6 if T_TUC < t < T_TUC + 1 else 0, t=t)
    sen_ok(img, v, kx, ky - 130, t, vis(t, T_SEN, en("hook"), .15, .2))
    if t > T_TUC: tag(img, v, "CENEVİZLİ TÜCCAR", kx + 40, ky + 70, vis(t, T_TUC, T_HAL + .6), GEN)
    if t > T_HAL: tag(img, v, "HALİÇ", -800, 300, vis(t, T_HAL, T_MAH), (120, 200, 255))
    if t > T_MAH: tag(img, v, "MAHALLEN", 250, -90, vis(t, T_MAH, T_DUS + .4), YEL)
    if sas: emote(img, v, kx, ky - 130, "?", clamp01((t - T_GOR) / .3), YEL, 90)
    return img

def s_sur(t):
    img = Image.new("RGBA", (W, H)); sky_day(img); d = ImageDraw.Draw(img)
    v = kv(t, [(st("sur") - .3, -40, -40, 1.9), (T_SUR, -120, 30, 1.3), (T_ARK, -110, 20, 1.3), (T_OLM, -60, -10, 1.7), (en("sur"), -60, -10, 1.8)])
    hill(d, v); houses(d, v, t)
    ship(d, v, -1300, 225, 1.1, sail=(40, 30, 30), hull=(40, 30, 28), t=t)
    p = smooth((t - T_SUR) / max(.5, T_ARK - T_SUR - .2))
    if p > 0: wall_line(d, v, p, 90)
    kx, ky = -40, 22
    karakter(d, v, kx, ky, 1.15, govde=GEN, tip="amca", ifade="kizgin" if t > T_OLM else ("mutlu" if t < T_ARK else "saskin"),
             kol=(.8 * abs(math.sin(t * 8)) if T_SUR < t < T_ARK else 0), t=t)
    sen_ok(img, v, kx, ky - 130, t, vis(t, st("sur"), T_SUR, .1, .2))
    balon(img, v, kx + 60, ky - 150, "SUR ÖREYİM!", vis(t, T_DIY, T_SUR + .5, .12, .2))
    if T_ORU < t < T_ARK:   # uçuşan tuğlalar
        for k in range(6):
            u = ((t - T_ORU) * 1.8 + k / 6) % 1
            bx = lerp(kx + 20, -300 + k * 90, u); by = lerp(ky - 80, 140 - 60 * k / 6, u) - 120 * math.sin(u * math.pi)
            d.rectangle((*v.P(bx - 14, by - 8), *v.P(bx + 14, by + 8)), fill=(180, 100, 70), outline=(120, 60, 40))
        tag(img, v, "SUR", -300, 60, 1., ORANGE)
    if t > T_ARK:   # görüş çizgisi duvara çarpıyor
        a = vis(t, T_ARK, 99)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        e0 = v.P(kx - 6, ky - 105); e1 = v.P(-150, 0)
        for k in range(12):
            if k % 2 == 0: dl.line([(lerp(e0[0], e1[0], k / 12), lerp(e0[1], e1[1], k / 12)), (lerp(e0[0], e1[0], (k + 1) / 12), lerp(e0[1], e1[1], (k + 1) / 12))], fill=A(YEL, a), width=int(6 * SS))
        img.alpha_composite(lay)
        emote(img, v, -150, -10, "!", a, RED, 70)
    if t > T_OLM: xmark(img, 540, 760, 150, vis(t, T_OLM, 99, .1)); stamp(img, "OLMUYOR!", 980, T_OLM + .05, t, RED, 130, -8)
    return img

def s_kule(t):
    img = Image.new("RGBA", (W, H)); sky_day(img); d = ImageDraw.Draw(img)
    v = kv(t, [(st("kule") - .3, -200, 30, 1.8), (T_SRL, -80, -10, 1.2), (T_KUL, 0, -170, 1.35), (T_YUV, 0, -190, 1.45), (en("kule"), 0, -200, 1.5)])
    hill(d, v); houses(d, v, t); wall_line(d, v, 1, 90)
    bp = smooth((t - T_KUL) / 1.6)
    if bp > 0: tower(d, v, 0, 34, bp, cone=0, stone=1 if t > T_TAS else 0, flag=None, t=t)
    if T_YUK - .2 < t < T_KUL + .3:
        glow(img, v.P(0, 0), v.S(110), YEL, .9 * vis(t, T_YUK - .2, T_KUL + .3)); tag(img, v, "EN YÜKSEK NOKTA", 0, -150, vis(t, T_YUK, T_KUL + .2), YEL)
    kx, ky = -230, 125
    karakter(d, v, kx, ky, 1.15, govde=GEN, tip="amca", ifade="mutlu", kol=.9 if t < T_SRL else 0, t=t)
    if t < T_SRL + .3: emote(img, v, kx, ky - 130, "!", vis(t, st("kule"), T_SRL + .3), YEL, 100)
    balon(img, v, kx + 70, ky - 150, "KULE DİKEYİM!", vis(t, T_SRL, T_KUL, .12, .2))
    if t > T_TAS: tag(img, v, "TAŞTAN", 120, -120, vis(t, T_TAS, 99), ORANGE)
    if t > T_YUV:   # üstten bakış: yuvarlak plan
        a = vis(t, T_YUV, 99); cx, cy, r = 820, 520, 130
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle(((cx - 190) * SS, (cy - 190) * SS, (cx + 190) * SS, (cy + 210) * SS), radius=24 * SS, fill=(14, 18, 26, int(220 * a)))
        dl.ellipse(((cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS), fill=A(STONE, a))
        dl.ellipse(((cx - r * .55) * SS, (cy - r * .55) * SS, (cx + r * .55) * SS, (cy + r * .55) * SS), fill=(50, 44, 40, int(255 * a)))
        img.alpha_composite(lay)
        pts = [(cx + (r + 16) * math.cos(-math.pi / 2 + k / 60 * 2 * math.pi), cy + (r + 16) * math.sin(-math.pi / 2 + k / 60 * 2 * math.pi)) for k in range(61)]
        glow_path(img, pts, clamp01((t - T_YUV) / .8), YEL, 5)
        stamp_text(img, "YUVARLAK", (cx * SS, (cy + 175) * SS), F9, 34, fill=YEL, alpha=a)
    return img

def s_olcu(t):
    img = Image.new("RGBA", (W, H))
    if t < T_ART - .15:     # üstten kesit: duvar kalınlığı + çap
        bgfill(img, (30, 40, 56), (16, 20, 30)); d = ImageDraw.Draw(img)
        z = lerp(1.0, 1.15, smooth((t - st("olcu")) / 6)); v = SV(0, 0, z)
        R1, R0 = 290, 158                 # 16,45 m dış çap; 3,75 m duvar (ölçekli)
        d.ellipse((*v.P(-R1, -R1), *v.P(R1, R1)), fill=STONE, outline=STONE_D, width=int(v.S(4)))
        for k in range(36):
            an = k / 36 * 2 * math.pi
            d.line([v.P(R0 * math.cos(an), R0 * math.sin(an)), v.P(R1 * math.cos(an), R1 * math.sin(an))], fill=STONE_D, width=max(1, int(v.S(2))))
        d.ellipse((*v.P(-R0, -R0), *v.P(R0, R0)), fill=(46, 40, 36))
        stamp_text(img, "ÜSTTEN KESİT", (540 * SS, 330 * SS), F9, 40, fill=(200, 210, 230), alpha=vis(t, st("olcu"), T_TAB))
        if t > T_375 - .3:   # duvar kalınlığı oku + iki kişi
            a = vis(t, T_375 - .3, T_TAB + .2)
            p0, p1 = v.P(R0, -40), v.P(R1, -40)
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.line([p0, p1], fill=A(YEL, a), width=int(7 * SS))
            for p in (p0, p1): dl.line([(p[0], p[1] - 22 * SS), (p[0], p[1] + 22 * SS)], fill=A(YEL, a), width=int(7 * SS))
            img.alpha_composite(lay)
            stamp_text(img, "3,75 m", ((p0[0] + p1[0]) / 2, p0[1] - 60 * SS), FA, 70, fill=YEL, alpha=a, scale=.7 + .3 * back(a))
            if t > T_KAL:   # yan yana uzanan iki insan ölçeği (yatay karakter = 1,75 m)
                aa = vis(t, T_KAL, T_TAB + .2)
                lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
                for k in range(2):
                    x0 = R0 + 4 + k * 64; yy = 30
                    dl.rounded_rectangle((*v.P(x0 + 14, yy - 11), *v.P(x0 + 50, yy + 11)), radius=int(v.S(8)), fill=A((70, 90, 140), aa))
                    dl.rectangle((*v.P(x0 + 48, yy - 8), *v.P(x0 + 60, yy + 8)), fill=A((50, 50, 60), aa))
                    dl.ellipse((*v.P(x0, yy - 9), *v.P(x0 + 16, yy + 9)), fill=A(SKIN, aa))
                img.alpha_composite(lay)
                tag(img, v, "2 İNSAN BOYUNDAN KALIN", 0, 150, aa, YEL, 30)
        if t > T_TAB - .2:   # çap
            a = vis(t, T_TAB - .2, 99); pp = smooth((t - T_TAB) / .7)
            p0, p1 = v.P(-R1, 0), v.P(lerp(-R1, R1, pp), 0)
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.line([p0, p1], fill=A(ORANGE, a), width=int(8 * SS))
            img.alpha_composite(lay)
            if t > T_16 - .2: stamp_text(img, "16,45 m", (540 * SS, (v.P(0, 0)[1] / SS - 70) * SS), FA, 90, fill=ORANGE, alpha=vis(t, T_16 - .2, 99), scale=.7 + .3 * back(clamp01((t - T_16) / .3)))
            karakter(d, v, 0, 120, .9, govde=GEN, tip="amca", ifade="saskin", t=t)
        return img
    # görüş: kuleden Haliç ve Boğaz
    bgfill(img, (40, 100, 160), (30, 80, 140)); d = ImageDraw.Draw(img)
    v = kv(t, [(T_ART - .15, 180, -50, 1.8), (T_HAL2, 80, -60, 1.1), (en("olcu"), 150, 40, .95)])
    d.polygon([v.P(-900, -900), v.P(-60, -900), v.P(-40, -300), v.P(-160, 100), v.P(-700, 300), v.P(-900, 300)], fill=(200, 185, 150))
    d.polygon([v.P(60, -900), v.P(900, -900), v.P(900, 300), v.P(300, 120), v.P(120, -100)], fill=(214, 198, 160))
    d.polygon([v.P(-400, 330), v.P(900, 360), v.P(900, 900), v.P(-400, 900)], fill=(205, 190, 155))   # Asya yakası (alt)
    # görüş konisi dönüyor
    tx, ty = 200, -60
    ang = lerp(-2.4, .9, smooth((t - T_ART) / max(.5, en("olcu") - T_ART)))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    R = 900
    dl.polygon([v.P(tx, ty), v.P(tx + R * math.cos(ang - .35), ty + R * math.sin(ang - .35)), v.P(tx + R * math.cos(ang + .35), ty + R * math.sin(ang + .35))], fill=(255, 230, 120, 90))
    img.alpha_composite(lay)
    d.ellipse((*v.P(tx - 16, ty - 16), *v.P(tx + 16, ty + 16)), fill=STONE, outline=(80, 60, 40), width=int(v.S(4)))
    tag(img, v, "KULE", tx + 90, ty - 50, vis(t, T_ART - .1, 99), YEL)
    if t > T_HAL2 - .2: tag(img, v, "HALİÇ ✓".replace(" ✓", ""), -40, -520, vis(t, T_HAL2 - .2, 99), (120, 200, 255))
    if t > T_BOG - .2: tag(img, v, "BOĞAZ", 520, 240, vis(t, T_BOG - .2, 99), (120, 200, 255))
    return img

def s_gozcu(t):
    img = Image.new("RGBA", (W, H))
    if t < T_YEN - .1:   # yıllar geçiyor: takvim + bayrak değişimi
        sky_day(img); d = ImageDraw.Draw(img)
        v = kv(t, [(st("gozcu") - .3, 0, -240, 1.7), (T_YEN, 0, -280, 1.6)])
        hill(d, v); wall_line(d, v, 1, 90); houses(d, v, t)
        tower(d, v, 0, 34, 1, cone=0, flag="ceneviz" if t < T_OSM + .3 else "osmanli", t=t)
        u = clamp01((t - T_YIL) / max(.5, T_OSM - T_YIL)); yr = int(lerp(1348, 1453, smooth(u)))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle((380 * SS, 330 * SS, 700 * SS, 560 * SS), radius=20 * SS, fill=(250, 248, 240, 240), outline=(40, 40, 40, 255), width=4 * SS)
        dl.rectangle((380 * SS, 330 * SS, 700 * SS, 390 * SS), fill=(200, 50, 50, 255))
        img.alpha_composite(lay)
        stamp_text(img, str(yr), (540 * SS, 480 * SS), FA, 110, fill=(30, 30, 30), sw=0)
        if u < 1:   # uçuşan yapraklar
            for k in range(3):
                q = ((t * 3 + k / 3) % 1)
                lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
                dl.rectangle(((400 + 300 * q) * SS, (400 - 300 * q) * SS, (520 + 300 * q) * SS, (500 - 300 * q) * SS), fill=(250, 248, 240, int(220 * (1 - q))))
                img.alpha_composite(lay)
        if t > T_OSM: tag(img, v, "OSMANLI", 0, -560, vis(t, T_OSM, 99), (230, 70, 70))
        return img
    night = 0.
    if t > T_GEC - .1: night = 1 - clamp01((t - T_GUN) / .3) if t < T_GZT else 0
    if t > T_GEC - .1 and t < T_GUN: night = clamp01((t - T_GEC + .1) / .3)
    bgfill(img, mix((110, 170, 225), (12, 18, 40), night), mix((200, 225, 240), (30, 36, 70), night)); d = ImageDraw.Draw(img)
    v = kv(t, [(T_YEN - .1, -40, -60, 1.45), (T_ASI, -200, 40, 1.15), (T_AHS, 120, 20, 1.3), (T_GOZ - .2, 0, -290, 2.3), (en("gozcu"), 20, -320, 2.5)])
    if night > 0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(40):
            q = random.Random(k); x, y = q.uniform(0, W), q.uniform(0, H * .45); dl.ellipse((x - 3 * SS, y - 3 * SS, x + 3 * SS, y + 3 * SS), fill=(255, 255, 230, int(220 * night)))
        dl.ellipse((820 * SS, 260 * SS, 920 * SS, 360 * SS), fill=(250, 245, 210, int(255 * night)))
        img.alpha_composite(lay)
    hill(d, v); wall_line(d, v, 1, 90)
    houses(d, v, t, wood=t > T_AHS)
    tower(d, v, 0, 34, 1, cone=0, flag="osmanli", t=t)
    if T_YEN < t < T_ASI + .3:
        for k, xx in enumerate((-200, 150)): karakter(d, v, xx, 100 - 40 * k, 1.1, govde=(40, 80, 140), tip="amca", ifade="normal", t=t)
        balon(img, v, -150, -60, "ASIL TEHLİKE...", vis(t, T_YEN + .2, T_ASI + .3, .12, .15))
    if T_ASI < t < T_AHS:
        ship(d, v, -800, 225, 1.1, sail=(40, 30, 30), hull=(40, 30, 28), t=t)
        if t > T_ASI + .4: p = v.P(-800, 170); xmark(img, p[0] / SS, p[1] / SS, 70, vis(t, T_ASI + .4, T_AHS))
    if t > T_YAN - .1 and t < T_GOZ:
        stamp(img, "YANGIN!", 520, T_YAN - .1, t, RED, 170, -5, T_GOZ - .3)
        flames(d, v, 290, 110, 70, 90 * vis(t, T_YAN, T_GOZ), t, 1., 2)
    if t > T_AHS: tag(img, v, "AHŞAP EVLER", 300, -40, vis(t, T_AHS, T_GOZ), ORANGE)
    if t > T_GOZ - .2:   # gözcü balkonda
        gy = 34 - 330 - 22
        karakter(d, v, 40, gy, .55, govde=(40, 80, 140), tip="amca", ifade="saskin" if night > .5 else "normal", kol=1., t=t)
        d.line([v.P(56, gy - 52), v.P(86, gy - 58)], fill=(60, 50, 40), width=max(1, int(v.S(6))))
        tag(img, v, "GÖZCÜ", 140, gy - 90, vis(t, T_GOZ - .2, 99), YEL)
        if t > T_GZT - .2:
            ang = math.sin((t - T_GZT) * 3) * .8
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            o = v.P(86, gy - 58); R = 900
            dl.polygon([o, v.P(86 + R * math.cos(ang - .15), gy - 58 + R * math.sin(ang - .15) * .3 + 200), v.P(86 + R * math.cos(ang + .15), gy - 58 + R * math.sin(ang + .15) * .3 + 260)], fill=(255, 240, 160, 90))
            img.alpha_composite(lay)
    if T_GEC - .1 < t < T_GZT: stamp_text(img, "GECE" if t < T_GUN else "GÜNDÜZ", (540 * SS, 420 * SS), FA, 110, fill=YEL if t < T_GUN else ORANGE, alpha=1.)
    return img

def s_yangin(t):
    img = Image.new("RGBA", (W, H))
    fire1 = vis(t, T_YNY - .2, T_ON1, .3, .4); fire2 = vis(t, T_1831 + .3, T_YN2 + .6, .3, .4)
    fire = max(fire1, fire2)
    bgfill(img, mix((110, 170, 225), (90, 50, 40), fire), mix((200, 225, 240), (200, 120, 70), fire)); d = ImageDraw.Draw(img)
    v = kv(t, [(st("yangin") - .3, 0, -300, 1.6), (T_YNY, 0, -320, 1.45), (T_HAS, 0, -360, 1.9), (T_ON1, 30, -330, 1.4), (T_1831, 0, -330, 1.5), (T_SIV, 0, -380, 1.7), (en("yangin"), 0, -380, 1.6)])
    hill(d, v); houses(d, v, t, wood=True)
    broken = clamp01((t - T_HAS) / .6) * (1 - clamp01((t - T_ON1 - .2) / .8))
    cone_dy = 0; cone = 0
    if t > T_SIV - .3: cone = 1; cone_dy = 260 * (1 - smooth((t - T_SIV + .3) / 1.2))
    top = tower(d, v, 0, 34, 1, cone=cone, cone_dy=cone_dy, broken=broken, flag="osmanli" if cone == 0 or cone_dy > 120 else None, t=t)
    if fire > 0:
        flames(d, v, 0, 34 - 330 + 10, TW + 30, 180, t, fire, 7)
        smoke(img, v, 0, 34 - 400, t, fire)
    if T_ON1 - .1 < t < T_1831 + .2 or T_ON2 - .1 < t < T_SIV - .2:   # iskele + işçi
        a = 1.
        for yy in range(34 - 400, 34, 40): d.line([v.P(-TW / 2 - 40, yy), v.P(TW / 2 + 40, yy)], fill=(150, 110, 60), width=max(1, int(v.S(4))))
        for xx in (-TW / 2 - 40, TW / 2 + 40): d.line([v.P(xx, 34 - 410), v.P(xx, 34)], fill=(150, 110, 60), width=max(1, int(v.S(5))))
        karakter(d, v, TW / 2 + 70, 34 - 330 - 20, .5, govde=(70, 90, 140), tip="isci", ifade="mutlu", kol=abs(math.sin(t * 8)), t=t)
        tag(img, v, "ONARIYORSUN", -150, -500, vis(t, max(T_ON1, T_ON2) if t > T_ON2 - .1 else T_ON1, 99, .15), GREEN)
    if cone > 0 and cone_dy > 1:   # vinç halatı
        d.line([v.P(0, 34 - 400 - 110 - cone_dy - 18), v.P(0, -1400)], fill=(40, 40, 40), width=max(1, int(v.S(3))))
    if t > T_SIV: tag(img, v, "SİVRİ KÜLAH", 150, -540, vis(t, T_SIV, 99), ORANGE)
    stamp(img, "AMA BİR SORUN VAR", 420, T_SOR - .2, t, RED, 80, -4, T_1794 - .3)
    stamp(img, "1794", 420, T_1794, t, YEL, 170, -5, T_ON1 - .1)
    stamp(img, "1831", 420, T_1831, t, YEL, 170, 5, T_ON2 - .2)
    if T_1831 + .2 < t < T_1831 + .9: yakin_yuz(img, "saskin", t, vis(t, T_1831 + .2, T_1831 + .9, .08, .12))
    if fire > .1 and t < T_ON1: stamp_text(img, "HASAR", (540 * SS, 1430 * SS), FA, 90, fill=RED, alpha=vis(t, T_HAS, T_ON1, .1, .15))
    return img

def s_firtina(t):
    img = Image.new("RGBA", (W, H))
    bgfill(img, (40, 46, 60), (90, 96, 110)); d = ImageDraw.Draw(img)
    v = kv(t, [(st("firtina") - .3, 0, -380, 1.5), (T_FRT, 0, -360, 1.25), (T_YIK + .5, 40, -520, 1.0), (T_KS, 0, -330, 1.3), (en("firtina"), 0, -330, 1.25)])
    hill(d, v, sea=(40, 70, 100)); houses(d, v, t, wood=True)
    fly = clamp01((t - T_YIK + .4) / 1.5)
    cone = 1 if fly < 1 else 0
    tower(d, v, 0, 34, 1, cone=cone, cone_dy=fly * 500, cone_rot=fly * 4.5, t=t)
    if fly > 0 and fly < 1:   # külah yana da kayar: ayrı çizim yerine kule fonksiyonunda dikey+dönme; yatay kayma için ek gölge
        pass
    kx, ky = -230, 125
    karakter(d, v, kx, ky, 1.1, govde=GEN, tip="amca", ifade="saskin" if t > T_YIK else "normal", kol=1. if t > T_FRT else 0, t=t)
    if t > T_YIK:   # şapkası da uçuyor (gag)
        u = clamp01((t - T_YIK) / 1.4); hx = kx + 500 * u; hy = ky - 120 - 300 * u + 200 * u * u
        d.ellipse((*v.P(hx - 22, hy - 10), *v.P(hx + 22, hy + 6)), fill=(60, 60, 64))
    # yağmur
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for k in range(90):
        q = random.Random(k); x = q.uniform(0, W); y = (q.uniform(0, H) + t * 2600 * SS) % H
        dl.line([(x, y), (x - 18 * SS, y + 50 * SS)], fill=(200, 210, 230, 120), width=2 * SS)
    img.alpha_composite(lay)
    fl = max(0, 1 - abs(t - T_FRT - .1) / .12) + max(0, 1 - abs(t - T_FRT - .5) / .08) * .6
    if fl > 0:
        p0 = v.P(300, -1200); pts = [p0]
        q = random.Random(5)
        for k in range(1, 8): pts.append((p0[0] + q.uniform(-60, 60) * SS - k * 20 * SS, p0[1] + k * 120 * SS))
        d.line(pts, fill=(255, 255, 220), width=int(6 * SS))
        img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(150 * min(1, fl)))))
    stamp(img, "1875", 420, T_1875, t, YEL, 170, -5, T_YIK - .2)
    if t > T_FRT: tag(img, v, "FIRTINA", -250, -450, vis(t, T_FRT, T_YIK + .3), (140, 180, 255))
    if t > T_KS - .3:
        tag(img, v, "KÜLAHSIZ", 0, -560, vis(t, T_KS - .3, 99), ORANGE)
        emote(img, v, kx, ky - 130, "...", vis(t, T_KS, 99), WHITE, 60)
    if t > T_SNA - .2:   # yıllar akıyor
        yr = int(lerp(1875, 1922, smooth(clamp01((t - T_SNA) / 1.0))))
        telemetry(img, "yıl", str(yr), vis(t, T_SNA - .2, 99), 1020, 260, YEL, 100)
    return img

def s_beton(t):
    img = Image.new("RGBA", (W, H)); sky_day(img); d = ImageDraw.Draw(img)
    v = kv(t, [(st("beton") - .3, -120, -120, 1.4), (T_AHB - .3, 0, -230, 1.35), (T_GKL - .2, 0, -330, 1.25), (T_KAP - .3, 0, -60, 1.3), (en("beton"), 0, -80, 1.35)])
    hill(d, v); houses(d, v, t)
    cut = vis(t, T_AHB - .5, T_GKL, .4, .4)
    floors = "ahsap" if t < T_AHB + .3 else ("bos" if t < T_BET else "beton")
    cone_dy = 0; cone = 0
    if t > T_GKL - .4: cone = 1; cone_dy = 300 * (1 - smooth((t - T_GKL + .4) / 1.3))
    door = clamp01((t - T_KAP) / .6)
    tower(d, v, 0, 34, 1, cone=cone, cone_dy=cone_dy, cut=cut, floors=floors, t=t, door=door)
    if cone and cone_dy > 1: d.line([v.P(0, 34 - 400 - 110 - cone_dy - 18), v.P(0, -1400)], fill=(40, 40, 40), width=max(1, int(v.S(3))))
    if T_AHB < t < T_BET + .2:    # sökülen ahşaplar uçuyor
        for k in range(6):
            u = clamp01((t - T_AHB - k * .08) / .9)
            if 0 < u < 1:
                bx = lerp(0, -300 + k * 130, u); by = lerp(-100 - k * 50, 120, u) - 200 * math.sin(u * math.pi)
                d.rectangle((*v.P(bx - 30, by - 6), *v.P(bx + 30, by + 6)), fill=(150, 100, 56))
    if T_BET - .1 < t < T_GKL:    # beton mikseri
        d.rounded_rectangle((*v.P(140, -10), *v.P(300, 40)), radius=int(v.S(10)), fill=(230, 120, 40))
        an = t * 6; d.ellipse((*v.P(150, -80), *v.P(270, -6)), fill=(180, 180, 186))
        d.line([v.P(210, -43), v.P(210 + 40 * math.cos(an), -43 + 20 * math.sin(an))], fill=(120, 120, 126), width=max(1, int(v.S(5))))
        d.line([v.P(150, -50), v.P(40, -120)], fill=(170, 170, 176), width=max(1, int(v.S(14))))
        tag(img, v, "BETON", 220, -140, 1., (190, 190, 200))
    if t > T_AHB - .2 and t < T_BET: tag(img, v, "AHŞAP", -170, -200, vis(t, T_AHB - .2, T_BET), ORANGE)
    if t < T_AHB:   # kolları sıvıyorsun
        karakter(d, v, -200, 125, 1.2, govde=(70, 90, 140), tip="isci", ifade="mutlu", kol=abs(math.sin(t * 5)) if t > T_KOL else 0, t=t)
        sen_ok(img, v, -200, 125 - 140, t, vis(t, st("beton"), T_AHB))
    if t > T_KAP:   # ziyaretçiler
        for k in range(5):
            u = clamp01((t - T_KAP - k * .3) / 1.6)
            if u < 1: karakter(d, v, lerp(380 + k * 60, 10, u), lerp(140, 34, u), .7, govde=[(200, 60, 60), (60, 120, 200), (80, 160, 90), (200, 160, 60), (140, 80, 160)][k], ifade="mutlu", yurume=1, t=t + k)
        tag(img, v, "ZİYARETÇİLER", 300, -120, vis(t, T_KAP, 99), GREEN)
    stamp(img, "1965", 420, T_1965, t, YEL, 170, -5, T_AHB - .2)
    stamp(img, "1967", 420, T_1967, t, GREEN, 170, 5)
    return img

def s_tebrik(t):
    img = Image.new("RGBA", (W, H)); bgfill(img, (255, 170, 110), (120, 170, 220)); d = ImageDraw.Draw(img)
    v = kv(t, [(st("tebrik") - .3, 0, -200, 1.1), (T_SUS, 0, -440, 1.9), (T_66, 0, -220, 1.05), (T_SIF, 0, -230, 1.0), (en("tebrik"), 0, -250, .95)])
    hill(d, v); houses(d, v, t)
    tower(d, v, 0, 34, 1, cone=1, t=t, door=1)
    if T_SUS - .2 < t < T_66 + .3: glow(img, v.P(0, 34 - 400 - 120), v.S(40), (255, 240, 150), vis(t, T_SUS - .2, T_66 + .3)); tag(img, v, "TEPESİNDEKİ SÜS", 140, -540, vis(t, T_SUS, T_66 + .3), YEL)
    if t > T_66 - .1:   # yükseklik çizgisi
        p = smooth((t - T_66 + .1) / 1.2); yb, yt = 34, 34 - 400 - 128
        d.line([v.P(-120, yb), v.P(-120, lerp(yb, yt, p))], fill=YEL, width=max(1, int(v.S(6))))
        d.line([v.P(-140, yb), v.P(-100, yb)], fill=YEL, width=max(1, int(v.S(6))))
        if p >= 1: d.line([v.P(-140, yt), v.P(-100, yt)], fill=YEL, width=max(1, int(v.S(6))))
        telemetry(img, "yükseklik", f"{lerp(0, 66.9, p):.1f} m".replace(".", ","), vis(t, T_66 - .1, T_670 - .4), 1020, 260, YEL, 100)
    confetti(img, t, T_TEB, vis(t, T_TEB, T_TEB + 2.2))
    stamp(img, "TEBRİKLER!", 560, T_TEB, t, GREEN, 150, -6, T_SUS - .2)
    stamp(img, "GALATA KULESİ", 540, T_GLT - .1, t, YEL, 110, -3, T_670 - .2)
    if t > T_670 - .3:   # zaman çizgisi
        a = vis(t, T_670 - .3, 99); p = smooth((t - T_670 + .3) / 1.2)
        pts = [(140 + 800 * k / 60, 540) for k in range(61)]
        glow_path(img, pts, p, ORANGE, 7)
        for yr, x in (("1348", 140), ("2026", 940)): stamp_text(img, yr, (x * SS, 480 * SS), FA, 50, fill=WHITE, alpha=a)
        for k, (ic, col) in enumerate((("SUR", ORANGE), ("YANGIN", RED), ("FIRTINA", (140, 180, 255)), ("BETON", (200, 200, 210)))):
            x = 260 + k * 180
            if p * 800 + 140 > x: stamp_text(img, ic, (x * SS, 600 * SS), F9, 26, fill=col, alpha=a)
        stamp(img, "670+ YIL", 420, T_670, t, YEL, 130, -4)
    return img

def s_end(t):
    img = Image.new("RGBA", (W, H)); bgfill(img, (24, 30, 48), (12, 14, 24)); d = ImageDraw.Draw(img)
    v = SV(0, -100, lerp(1., 1.1, smooth((t - st("end")) / 3.5)))
    sil = [("kopru", -320), ("kubbe", 0), ("fener", 320)]
    for k, (kind, x) in enumerate(sil):
        p = back(clamp01((t - T_SRD - k * .2) / .4)); col = (70, 80, 110)
        if p <= 0: continue
        if kind == "kopru":
            d.rectangle((*v.P(x - 130, -60), *v.P(x + 130, -45)), fill=col)
            for px in (x - 80, x + 80): d.rectangle((*v.P(px - 8, -60 - 140 * p), *v.P(px + 8, 40)), fill=col)
            d.line([v.P(x - 130, -60), v.P(x - 80, -200 * p), v.P(x, -70), v.P(x + 80, -200 * p), v.P(x + 130, -60)], fill=col, width=max(1, int(v.S(4))))
        elif kind == "kubbe":
            d.rectangle((*v.P(x - 100, -100), *v.P(x + 100, 40)), fill=col); d.pieslice((*v.P(x - 100, -100 - 200 * p), *v.P(x + 100, -100 + 200 * p)), 180, 360, fill=col)
        else:
            d.polygon([v.P(x - 40, 40), v.P(x - 25, 40 - 240 * p), v.P(x + 25, 40 - 240 * p), v.P(x + 40, 40)], fill=col)
            glow(img, v.P(x, 40 - 255 * p), v.S(40), YEL, .6 * p)
        stamp_text(img, "?", (v.P(x, -330)[0], v.P(x, -330)[1]), FA, 110, fill=YEL, alpha=clamp01((t - T_SRD - k * .2) / .3))
    stamp(img, "SIRADAKİ YAPI?", 500, T_SRD, t, YEL, 110, -4)
    if t > T_SEC - .1:
        karakter(d, v, 0, 260, 1.4, govde=GEN, tip="amca", ifade="mutlu", kol=1., t=t)
        sen_ok(img, v, 0, 260 - 160, t, vis(t, T_SEC - .1, 99))
    if t > T_YOR - .2:
        a = vis(t, T_YOR - .2, 99)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle((180 * SS, 1340 * SS, 900 * SS, 1470 * SS), radius=30 * SS, fill=(255, 255, 255, int(240 * a)))
        dl.polygon([(260 * SS, 1468 * SS), (320 * SS, 1468 * SS), (230 * SS, 1530 * SS)], fill=(255, 255, 255, int(240 * a)))
        img.alpha_composite(lay)
        stamp_text(img, "YORUMLARA YAZ", (540 * SS, 1405 * SS), F9, 56, fill=(20, 20, 30), sw=0, alpha=a)
    return img

SCENES = [("hook", s_hook), ("sur", s_sur), ("kule", s_kule), ("olcu", s_olcu), ("gozcu", s_gozcu), ("yangin", s_yangin),
          ("firtina", s_firtina), ("beton", s_beton), ("tebrik", s_tebrik), ("end", s_end)]
HUD_ALL = list(ib.HUD_ITEMS)
def frame(t):
    ib.HUD_ITEMS = HUD_ALL if (T_DUV - .1 <= t < T_ART + .6 or T_SUS - .1 <= t < T_670 - .3) else []
    fn = SCENES[0][1]
    for sc, f in SCENES:
        if t >= st(sc) - .25: fn = f
    img = fn(t)
    for sc, f in SCENES[1:]:
        dt = t - (st(sc) - .25)
        if 0 <= dt < .18: img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(160 * (1 - dt / .18)))))
    if t < st("gozcu") + 2.6: img.alpha_composite(Image.new("RGBA", img.size, (120, 90, 40, 36)))    # Ceneviz dönemi: sıcak sepya
    return finish(img, t, cap_y=1640)

if __name__ == "__main__": main(frame)
