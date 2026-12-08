"""Basit 3D Dünya küresi motoru (numpy ışın izleme): dokulu küre, güneş ışığı, gece tarafı, okyanus parlaması,
atmosfer halesi, bulutlar, elipsoid (şişkinlik), kamera yörüngesi, enlem/boylam -> ekran izdüşümü."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from shapely.geometry import shape

TW, TH = 2048, 1024
def _land_mask():
    if os.path.exists("land_mask.png"): return np.array(Image.open("land_mask.png")) > 127
    G = json.load(open("countries50.json")); im = Image.new("L", (TW, TH), 0); d = ImageDraw.Draw(im)
    def P(lon, lat): return ((lon + 180) / 360 * TW, (90 - lat) / 180 * TH)
    for f in G["features"]:
        g = f.get("geometry")
        if not g: continue
        geo = shape(g)
        for poly in getattr(geo, "geoms", [geo]):
            cs = [c[:2] for c in poly.exterior.coords]
            lons = [c[0] for c in cs]
            if max(lons) - min(lons) > 180:            # tarih çizgisini kesen poligon: kaydırıp iki kez çiz
                cs = [((x + 360) if x < 0 else x, y) for x, y in cs]
                d.polygon([P(x, y) for x, y in cs], fill=255); d.polygon([P(x - 360, y) for x, y in cs], fill=255)
            else:
                d.polygon([P(x, y) for x, y in cs], fill=255)
    d.rectangle((0, TH * .93, TW, TH), fill=255)          # Antarktika (veride eksikse)
    im.save("land_mask.png"); return np.array(im) > 127

def _noise(sh, scale, seed):
    r = np.random.default_rng(seed).random((sh[0] // scale + 2, sh[1] // scale + 2)).astype(np.float32)
    return np.array(Image.fromarray((r * 255).astype(np.uint8)).resize((sh[1], sh[0]), Image.BICUBIC), np.float32) / 255

LAND = _land_mask()
_lat = (90 - (np.arange(TH) + .5) / TH * 180)[:, None]
def make_textures():
    n = .6 * _noise((TH, TW), 40, 1) + .4 * _noise((TH, TW), 8, 2)
    a = np.abs(_lat)
    green = np.array((70, 120, 60.)); desert = np.array((196, 170, 118.)); tundra = np.array((140, 140, 110.)); ice = np.array((240, 244, 248.))
    dz = np.clip(1 - np.abs(a - 24) / 10, 0, 1) * np.clip((n - .35) * 4, 0, 1)                     # çöl kuşağı
    land = green * (1 - dz[..., None]) + desert * dz[..., None]
    land = land * (1 - np.clip((a - 55) / 15, 0, 1)[..., None]) + tundra * np.clip((a - 55) / 15, 0, 1)[..., None]
    land = land * (1 - np.clip((a - 72) / 6, 0, 1)[..., None]) + ice * np.clip((a - 72) / 6, 0, 1)[..., None]
    land *= (.82 + .3 * n[..., None])
    ocean = np.array((18, 62, 120.)) * (.9 + .15 * n[..., None])
    day = np.where(LAND[..., None], land, np.broadcast_to(ocean, (TH, TW, 3)))
    # "durmuş Dünya" (Esri modeli temsilî): kutuplarda okyanus, ekvatorda kıta
    olat = np.broadcast_to(_lat, (TH, TW))
    stopped_ocean = (olat > 48 + 6 * (n - .5)) | (olat < -52 + 6 * (n - .5))
    seabed = np.array((150, 128, 96.)) * (.85 + .25 * n[..., None])
    st_land = np.where(LAND[..., None], land, seabed)
    stopped = np.where(stopped_ocean[..., None], np.broadcast_to(ocean, (TH, TW, 3)), st_land)
    clouds = np.clip((.5 * _noise((TH, TW), 48, 7) + .3 * _noise((TH, TW), 12, 8) + .2 * _noise((TH, TW), 4, 9) - .62) * 4, 0, 1) * .8
    return day.astype(np.float32), stopped.astype(np.float32), clouds.astype(np.float32), stopped_ocean
DAY, STOPPED, CLOUDS, ST_OCEAN = make_textures()

def _norm(v): return v / np.linalg.norm(v, axis=-1, keepdims=True)

class GlobeCam:
    """Kamera: bakılan nokta (lat0, lon0) yönünden, uzaklık dist (yarıçap=1), görüş açısı fov; ekranda merkez (cx, cy) kaydırma."""
    def __init__(s, lat0, lon0, dist, fov=30, w=1080, h=1920, cx=0., cy=0., roll=0.):
        s.w, s.h, s.dist, s.fov, s.cx, s.cy = w, h, dist, fov, cx, cy
        la, lo = math.radians(lat0), math.radians(lon0)
        s.pos = np.array([math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)]) * dist
        f = -s.pos / dist; up0 = np.array([0, 1., 0])
        r = np.cross(f, up0); r /= np.linalg.norm(r); u = np.cross(r, f)
        cr, sr = math.cos(math.radians(roll)), math.sin(math.radians(roll))
        s.f, s.r, s.u = f, r * cr + u * sr, u * cr - r * sr
        s.k = math.tan(math.radians(fov) / 2) / (h / 2)
    def project(s, lat, lon, rot=0., rr=1.0):
        """dünya çerçevesinde (dönüş rot derece) enlem/boylam -> ekran (x, y, görünür)"""
        la, lo = np.radians(lat), np.radians(np.asarray(lon) + rot)
        p = np.stack([np.cos(la) * np.sin(lo), np.sin(la), np.cos(la) * np.cos(lo)], -1) * rr
        d = p - s.pos; z = d @ s.f
        x = (d @ s.r) / (z * s.k) + s.w / 2 + s.cx; y = -(d @ s.u) / (z * s.k) + s.h / 2 + s.cy
        vis = (p @ (s.pos - p).T if p.ndim == 1 else np.einsum("...i,...i->...", p, s.pos - p)) > 0
        return x, y, vis

def render(cam, rot=0., sun=(0.5, 0.3, 0.8), bulge=0., morph=0., wave=None, night=0.25, scale=1, stars=True):
    """RGBA görüntü (cam.w × cam.h). rot: Dünya'nın dönüş açısı (derece, doğuya +). bulge: ekvator şişkinliği oranı.
    morph: 0 normal doku → 1 'durmuş Dünya' dokusu. wave: (faz_derece, güç) okyanusta doğuya ilerleyen dalga cepheleri."""
    w, h = cam.w // scale, cam.h // scale
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    px = (xs * scale - cam.w / 2 - cam.cx) * cam.k; py = -(ys * scale - cam.h / 2 - cam.cy) * cam.k
    D = _norm(cam.f[None, None, :] + px[..., None] * cam.r + py[..., None] * cam.u)
    O = cam.pos
    sy = 1. / (1 + bulge)                                    # elipsoid: y ekseninde basık (ekvator şişkin)
    Ds = D * np.array([1 + 0 * bulge, 1 / sy if False else 1., 1.])
    Dq = D.copy(); Dq[..., 1] /= sy; Oq = O.copy(); Oq[1] /= sy; ex = 1 + bulge * 0  # ekvator yarıçapı=1, kutup=sy
    a = (Dq ** 2).sum(-1); b = 2 * (Dq @ Oq); c = (Oq ** 2).sum() - 1
    disc = b * b - 4 * a * c; hit = disc > 0
    t = np.where(hit, (-b - np.sqrt(np.maximum(disc, 0))) / (2 * a), 0)
    P = O + D * t[..., None]
    N = P.copy(); N[..., 1] /= sy * sy; N = _norm(N)
    # doku koordinatı (dönüş çıkarılır)
    lat = np.degrees(np.arcsin(np.clip(P[..., 1] / sy, -1, 1)))
    lon = np.degrees(np.arctan2(P[..., 0], P[..., 2])) - rot
    u = ((lon + 180) % 360) / 360 * (TW - 1); v = (90 - lat) / 180 * (TH - 1)
    ui, vi = u.astype(np.int32) % TW, np.clip(v.astype(np.int32), 0, TH - 1)
    col = DAY[vi, ui]
    oc = ~LAND[vi, ui]
    if morph > 0:
        col = col * (1 - morph) + STOPPED[vi, ui] * morph
        oc = np.where(morph > .5, ST_OCEAN[vi, ui], oc)
    if wave is not None:
        ph, g = wave
        band = np.exp(-(((lon - ph) % 24) - 2) ** 2 / 1.5) * oc * g
        col = col + band[..., None] * np.array((150, 190, 220.))
    cl = CLOUDS[vi, (ui + int(rot * 0.0)) % TW][..., None]
    col = col * (1 - .7 * cl) + 245 * .7 * cl
    L = _norm(np.array(sun, np.float32))
    lam = np.clip(N @ L, 0, 1)[..., None]
    lit = col * (night + (1 - night) * lam)
    # gece şehir ışıkları yerine hafif mavi
    lit += (1 - lam) * np.array((4, 8, 20.)) * (1 - oc[..., None])
    # okyanus parlaması
    R = D - 2 * (D * N).sum(-1, keepdims=True) * N
    spec = np.clip((R @ L), 0, 1) ** 40 * oc * (lam[..., 0] > 0)
    lit += spec[..., None] * 200
    img = np.zeros((h, w, 4), np.float32)
    img[..., :3] = np.where(hit[..., None], lit, 0); img[..., 3] = hit * 255
    # atmosfer halesi (ışının merkeze en yakın uzaklığı)
    tc = -(D @ O); dmin = np.sqrt(np.maximum((O ** 2).sum() - tc ** 2, 0))
    halo = np.clip(1 - (dmin - 1) / .07, 0, 1) * (dmin > .995) * (tc > 0)
    halo = halo ** 1.5 * (1 - min(1, bulge * 4))
    side = np.clip(((O + D * tc[..., None]) @ L) * .5 + .7, .2, 1)
    hc = np.array((110, 170, 255.))
    img[..., :3] = np.where(hit[..., None], img[..., :3] + (1 - np.abs(N @ (-D.mean((0, 1)))))[..., None] ** 3 * hc * .5, hc * (halo * side)[..., None])
    img[..., 3] = np.where(hit, 255, halo * side * 255)
    if stars:
        bg = np.zeros((h, w, 3), np.float32) + np.array((4, 6, 14.))
        rng = np.random.default_rng(5); n = w * h // 900
        sy_, sx_ = rng.integers(0, h, n), rng.integers(0, w, n); bg[sy_, sx_] = rng.integers(120, 255, (n, 1))
        a_ = img[..., 3:4] / 255
        out = img[..., :3] * a_ + bg * (1 - a_) if True else None
        im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    else:
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGBA")
    if scale > 1: im = im.resize((cam.w, cam.h), Image.BICUBIC)
    return im
