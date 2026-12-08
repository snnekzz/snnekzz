import ib
from ib import *
import globe3d as G
def frame(t):
    cam = G.GlobeCam(35, 30, 2.6, fov=34, cy=150)
    img = G.render(cam, rot=0, sun=(-0.9, 0.2, -0.3), night=.05).resize((W, H), Image.BICUBIC).convert("RGBA")
    cities = [(41, 29), (39.9, 32.8), (36.9, 30.7), (38.4, 27.1), (37, 35.3), (40.2, 29.1), (48.8, 2.3), (52.5, 13.4), (55.7, 37.6), (30, 31.2)]
    d = ImageDraw.Draw(img)
    for la, lo in cities:
        x, y, v = cam.project(la, lo, 0)
        if v: glow(img, (x * SS, y * SS), 14 * SS, (255, 200, 120), .9)
    pts = []
    for k in range(40):
        u = k / 39; la = lerp(41, 52.5, u) + 4 * math.sin(math.pi * u); lo = lerp(29, 13.4, u)
        x, y, v = cam.project(la, lo, 0, 1.0 + .05 * math.sin(math.pi * u)); pts.append((x, y))
    glow_path(img, pts, clamp01(t / 4))
    telemetry(img, "İstanbul – Berlin", f"{int(1736 * clamp01(t / 4)):,}".replace(",", ".") + " km")
    countdown(img, "Paketin varmasına", 4 - t)
    return finish(img, t, caption="karaoke", cap_y=1640, glow_fx=.7)
if __name__ == "__main__": main(frame)
