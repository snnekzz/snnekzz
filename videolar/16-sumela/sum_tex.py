"""Sümela dünyası: statik doku (gökyüzü, uçurum, orman). Dünya: x -1500..1500, y -1400..1000, 2 px/birim."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import random
X0, Y0, X1, Y1, PX = -1500, -2000, 1500, 1700, 2
Wt, Ht = (X1 - X0) * PX, (Y1 - Y0) * PX
rng = np.random.default_rng(4)
def noise(scale, seed):
    r = np.random.default_rng(seed).random((Ht // scale + 2, Wt // scale + 2)).astype(np.float32)
    return np.array(Image.fromarray((r * 255).astype(np.uint8)).resize((Wt, Ht), Image.BICUBIC), np.float32) / 255
def cliff_edge_x(y):            # uçurumun sol kenarı (vadi tarafı) – yukarı doğru içe kaçar
    return -1150 + 0.0 * y
def cliff_top(x): return -1050 + 60 * np.sin(x / 210) + 30 * np.sin(x / 70)
if __name__ == "__main__":
    ys = (np.arange(Ht) / PX + Y0)[:, None]; xs = (np.arange(Wt) / PX + X0)[None, :]
    sky = np.clip((ys + 1500) / 600, 0, 1)
    img = np.zeros((Ht, Wt, 3), np.float32)
    top = np.array((96, 140, 190.)); bot = np.array((190, 214, 228.))
    img[:] = top + (bot - top) * sky[..., None]
    n = .55 * noise(60, 1) + .3 * noise(16, 2) + .15 * noise(4, 3)
    strata = .5 + .5 * np.sin(xs / 9 + 3 * noise(120, 5) * 6)
    base = np.array((128, 116, 102.))
    rock = base[None, None, :] * (0.72 + .45 * n[..., None]) * (0.93 + .07 * strata[..., None])
    rock += np.array((10, 8, -4.)) * (noise(200, 9)[..., None] - .5) * 2
    cliff = (ys > cliff_top(xs))
    img = np.where(cliff[..., None], rock, img)
    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(out)
    random.seed(5)
    def P(x, y): return ((x - X0) * PX, (y - Y0) * PX)
    for _ in range(260):                         # çatlaklar / dikey yarıklar
        x = random.uniform(X0, X1); y = random.uniform(-1000, 600); l = random.uniform(40, 220)
        pts = [P(x, y)]
        for k in range(6): x += random.uniform(-8, 8); y += l / 6; pts.append(P(x, y))
        d.line(pts, fill=(70, 62, 54), width=random.randint(2, 5))
    for _ in range(90):                          # yamaçtaki yosun/ağaç lekeleri
        x = random.uniform(X0, X1); y = random.uniform(-900, 500); r = random.uniform(10, 40)
        d.ellipse((*P(x - r, y - r * .6), *P(x + r, y + r * .6)), fill=(62, 92, 52))
    # vadi tabanında orman (y > 450)
    for _ in range(4400):
        x = random.uniform(X0, X1); y = random.uniform(430, 1700); h = random.uniform(60, 130) * (0.7 + min(y - 430, 600) / 900)
        g = random.randint(-14, 14); c = (34 + g, 78 + g, 46 + g)
        d.polygon([P(x, y - h), P(x - h * .32, y), P(x + h * .32, y)], fill=c)
    out = out.filter(ImageFilter.GaussianBlur(.6))
    out.save("sum_tex.png"); print(out.size)
