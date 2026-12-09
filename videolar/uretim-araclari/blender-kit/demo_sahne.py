"""Kit demosu: 5 sn (150 kare). Kıyı, deniz, evler (biri kesit + iç ışık), taştan yükselen kule, yelkenli, yürüyen karakter,
röntgen gövdeli tekne, altın saat ışığı, alan derinliği, kamera kayması.
PC'de:  blender -b -P demo_sahne.py -- eevee      (render/ klasörüne PNG kareler)
Bulut:  python demo_sahne.py -- cycles onizleme   (3 kare)"""
import sys, os, random, math
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from kit3d import *
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["eevee"]
motor = arg[0]; onizleme = "onizleme" in arg
reset(); random.seed(4)
render_ayar(motor, yuzde=50 if onizleme else 100, f1=150, cikti=os.path.join(os.path.dirname(os.path.abspath(__file__)), "render", "kare_"))
isik_altin_saat(yukseklik=20, yon=-40)
zemin(400); deniz(-215, 0, 400)
# kıyı evleri
for i in range(26):
    x, y = random.uniform(-25, 60), random.uniform(-40, 60)
    if abs(x) < 12 and abs(y) < 12: continue
    ev(x, y, random.uniform(6, 9), random.uniform(5, 7), random.uniform(6, 12), random.uniform(-.3, .3))
ev(-8, -30, 8, 7, 9, 0, kesit=True, ic_isik=True)
for i in range(14): agac(random.uniform(-15, 50), random.uniform(-45, -20), random.uniform(.8, 1.2))
# kule: gövde yükselir, külah düşer
tas = mat_tas(yaricap=6)
gov = silindir(0, 0, 13, 6, 26, tas); orijin_taban(gov); yuksel(gov, 10, 70)
kul = koni(0, 0, 32, 6.4, 10, mat_duz((.2, .25, .32), "kulah", .35)); dus(kul, 70, 90, 40)
# yelkenli ve röntgen tekne
g = gemi(-60, 10, 1.4); anahtar(g, 1, loc=(-80, 30, 0)); anahtar(g, 150, loc=(-55, -20, 0))
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(-30, -42, .5)); r = bpy.context.object; r.scale = (6, 2, 1.2); ata(r, mat_rontgen())
motor_parca = kutu(-30, -42, .6, 2, 1, 1, mat_isik((1, .45, .1), 4.))
# karakter
k = karakter(-12, -44, s=1.8); yuru(k, 1, 150, (-12, -44, 0), (-2, -36, 0)); k.rotation_euler = (0, 0, math.radians(130))
# kamera
kamera([(1, (-30, -72, 8)), (150, (20, -66, 22))], [(1, (-18, -34, 4)), (150, (0, 0, 18))], lens=35, fstop=4)
if onizleme:
    for kr in (20, 80, 150): render_kare(kr, f"/tmp/claude-0/b3d/demo_{kr:03d}.png")
else:
    if "video" in arg: video_cikti(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render", "demo.mp4"))
    render_anim()
