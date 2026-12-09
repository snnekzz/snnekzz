"""25 – Boğaz Dondu: 3D sahne (kit3d). Yazılar/altyazı/harita bulutta eklenir; burada temiz görüntü.
PC:    render_al.bat   (blender -b -P sahne.py -- eevee video)  -> render/bogaz3d.mp4
Bulut: python sahne.py -- cycles onizleme 5 12 17 32 40 52      (verilen saniyelerde test kareleri)"""
import sys, os, math, random
BU = os.path.dirname(os.path.abspath(__file__))
for p in (BU, os.path.join(BU, "..", "..", "uretim-araclari", "blender-kit")): sys.path.append(os.path.abspath(p))
from kit3d import *
import kit3d as K
from zaman import T
import bpy

arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["eevee"]
motor = arg[0]; onizleme = "onizleme" in arg
FPS = 30
F = lambda s: max(1, int(round(s * FPS)) + 1)          # saniye -> kare
NF = F(T["TOTAL"])
reset(); random.seed(7)
render_ayar(motor, yuzde=50 if onizleme else 100, fps=FPS, f1=NF, ornek=12 if onizleme else None, cikti=os.path.join(BU, "render", "kare_"))
sc = bpy.context.scene

# ---------- ışık: kış sabahı (soğuk, alçak güneş, gri-mavi gök) ----------
sun = isik_altin_saat(yukseklik=14, yon=-60, guc=2.6, gok=.5, renk=(1., .9, .78))
sc.world.node_tree.nodes["Background"].inputs[1].default_value = .5
sc.view_settings.exposure = -1.8          # kar parlak: pozlamayı düşür

# ---------- arazi: Boğaz kanalı (y boyunca), iki yaka tepeleri ----------
KANAL = 90                     # kanal yarı genişliği
def yaka_z(x): return 0 if abs(x) < KANAL else min(38, (abs(x) - KANAL) * .32)
bpy.ops.mesh.primitive_grid_add(x_subdivisions=120, y_subdivisions=120, size=900)
ar = bpy.context.object
for v in ar.data.vertices:
    x, y = v.co.x, v.co.y
    v.co.z = yaka_z(x) + (math.sin(y * .02) * 3 + math.sin(x * .05 + y * .03) * 1.5 if abs(x) > KANAL + 8 else -6)
ata(ar, mat_kar()); bpy.ops.object.shade_smooth()
deniz(0, 0, 900, z=-.4)

# ---------- karlı evler (iki yaka) ----------
kar_cati = mat_kar("kar_cati")
for i in range(110):
    taraf = random.choice((-1, 1)); x = taraf * random.uniform(KANAL + 14, KANAL + 120); y = random.uniform(-380, 380)
    if taraf < 0 and ((abs(y) < 40 and x > -KANAL - 40) or (-125 < y < -65 and -KANAL - 80 < x)): continue   # iskele önü ve kar sahnesi boş
    ev(x, y, random.uniform(7, 10), random.uniform(6, 8), random.uniform(7, 13), random.uniform(-.3, .3) + (math.pi if taraf > 0 else 0),
       cati_m=kar_cati, ic_isik=random.random() < .25, z=yaka_z(x) - .5)
for i in range(40):
    taraf = random.choice((-1, 1)); x = taraf * random.uniform(KANAL + 10, KANAL + 140); y = random.uniform(-380, 380)
    a = agac(x, y, random.uniform(.9, 1.4)); a.location.z = yaka_z(x) - .3
yaprak = bpy.data.materials.get("yaprak")
if yaprak: K._renk_gurultu(yaprak, (.7, .78, .72), (.95, .97, 1.), 3, .3)   # karlı ağaç

# kar sahnesi için öndeki evler
for i, (x, y) in enumerate([(-KANAL - 30, -92), (-KANAL - 44, -104), (-KANAL - 56, -86), (-KANAL - 38, -76), (-KANAL - 62, -110)]):
    ev(x, y, 9, 7, 10 + i % 2 * 3, math.radians(70), renk=[(.85, .55, .4), (.92, .85, .65), (.7, .45, .35), (.9, .9, .82), (.8, .7, .5)][i], cati_m=kar_cati, ic_isik=True, z=yaka_z(x) - .5)
kk = karakter(-KANAL - 30, -100, govde=(.75, .18, .12), s=2.); kk.location.z = yaka_z(-KANAL - 30) - .2; kk.rotation_euler = (0, 0, math.radians(110))
gorun_kar = kk

# ---------- iskele + vapur ----------
tahta = mat_duz((.35, .24, .15), "tahta", .8)
iskele = [kutu(-KANAL + 12, 0, .8, 34, 14, 1.2, tahta)]
for yy in (-6, 6):
    for xx in range(int(-KANAL - 4), int(-KANAL + 28), 6): iskele.append(silindir(xx, yy, -1, .45, 4, tahta, 8))
iskele.append(kutu(-KANAL - 4, 0, 4.5, 8, 10, 7, mat_siva((.85, .78, .6), "iskele_bina")))
iskele.append(kutu(-KANAL - 4, 0, 8.5, 9, 11, .8, kar_cati))
tabela = kutu(-KANAL + 22, 6.5, 3.4, 5, .25, 2.2, mat_duz((.92, .9, .85), "tabela", .7))
silindir(-KANAL + 20, 6.6, 1.8, .15, 3.5, tahta, 6); silindir(-KANAL + 24, 6.6, 1.8, .15, 3.5, tahta, 6)
def vapur(x, y):
    beyaz = mat_duz((.93, .93, .9), "vapur_beyaz", .5); siyah = mat_duz((.08, .08, .1), "vapur_siyah", .5)
    p = [pahla(kutu(0, 0, .6, 34, 9, 3, siyah), .8), kutu(0, 0, 3.2, 26, 8, 2.4, beyaz), kutu(0, 0, 5.4, 18, 7, 2., beyaz),
         silindir(2, 0, 8.5, 1.3, 5, mat_duz((.9, .55, .12), "baca", .5), 16), kutu(0, 0, 6.6, 18.5, 7.5, .4, kar_cati)]
    for k in range(9): p.append(kutu(-12 + k * 3, -4.05, 3.4, 1.2, .1, 1., mat_isik((1, .8, .5), 2.5, "vapur_pencere")))
    return grupla("vapur", p, x, y, 0)
vp = vapur(-KANAL + 20, -26); vp.rotation_euler = (0, 0, math.radians(8))

# ---------- buz kütleleri: "Dondu" ile kuzeyden güneye dalga gibi belirir, akıntıyla güneye kayar ----------
buz = mat_buz(); random.seed(11)
grup = bpy.data.objects.new("buz_grubu", None); sc.collection.objects.link(grup)
f_dondu = F(T["DONDU"])
for i in range(320):
    x = random.uniform(-KANAL + 2, KANAL - 2); y = random.uniform(-420, 420)
    if x < -KANAL + 40 and -36 < y < 9: continue
    r = random.uniform(3, 11)
    bpy.ops.mesh.primitive_cylinder_add(vertices=random.choice((5, 6, 7)), radius=r, depth=random.uniform(.6, 1.6), location=(x, y, 0), rotation=(0, 0, random.uniform(0, 6.3)))
    o = bpy.context.object; o.scale = (random.uniform(.7, 1.3), random.uniform(.7, 1.3), 1); ata(o, buz); pahla(o, .25, 1)
    o.parent = grup
    k0 = f_dondu - 6 + int((420 - y) / 840 * 30)          # kuzeyden güneye
    sx, sy = o.scale.x, o.scale.y
    anahtar(o, 1, scale=(.001, .001, .001)); anahtar(o, k0, scale=(.001, .001, .001)); anahtar(o, k0 + 8, scale=(sx, sy, 1))
anahtar(grup, 1, loc=(0, 0, 0)); anahtar(grup, NF, loc=(0, -45, 0))
for fc in (grup.animation_data.action.fcurves if hasattr(grup.animation_data.action, "fcurves") else []):
    for kp in fc.keyframe_points: kp.interpolation = "LINEAR"

# ---------- 1621: tek parça buz tabakası + kalabalık (yalnız 1621 bölümünde) ----------
f21a, f21b = F(T["Y1621_0"]) - 3, F(T["GERCEK0"]) - 3
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, .45)); tab = bpy.context.object; tab.scale = (KANAL * 2, 900, 1); ata(tab, buz)
def gorun(o, k_ac, k_kapa):
    for k, h in ((1, True), (k_ac, False), (k_kapa, True)):
        o.hide_render = h; o.keyframe_insert("hide_render", frame=k); o.hide_viewport = h; o.keyframe_insert("hide_viewport", frame=k)
gorun(tab, f21a, f21b)
kalabalik = []
for i in range(26):
    y0 = random.uniform(-40, 40); x0 = KANAL - 6 - random.uniform(0, 25)
    k = karakter(x0, y0, govde=random.choice([(.45, .15, .1), (.2, .25, .4), (.35, .3, .2), (.15, .3, .2)]), s=random.uniform(1.7, 2.0))
    k.rotation_euler = (0, 0, math.radians(90)); kalabalik.append(k)
    yuru(k, f21a, f21b, (x0, y0, .5), (x0 - random.uniform(70, 100), y0 + random.uniform(-10, 10), .5))
    for o in [k] + list(k.children): gorun(o, f21a, f21b)

# ---------- "sen": iskelede karakter ----------
sen = karakter(-KANAL + 4, 2, govde=(.75, .18, .12), s=2.)
sen.rotation_euler = (0, 0, math.radians(-90))
f_diy, f_yas, f_olm = F(T["DIY"]), F(T["YASAK"]), F(T["OLM"])
anahtar(sen, 1, loc=(-KANAL + 4, 2, 1.4)); anahtar(sen, F(T["ISKELE"]), loc=(-KANAL + 4, 2, 1.4))
yuru(sen, F(T["ISKELE"]), F(T["VAPUR"]), (-KANAL + 4, 2, 1.4), (-KANAL + 22, 2, 1.4))
yuru(sen, f_diy, f_yas, (-KANAL + 22, 2, 1.4), (-KANAL + 29, 2, 1.4))         # buza doğru
yuru(sen, f_yas + 4, f_olm + 8, (-KANAL + 29, 2, 1.4), (-KANAL + 23, 2, 1.4))   # geri çekilir

# ---------- kameralar (kesmeli) ----------
X0 = -KANAL
c_hook = kamera([(1, (60, 380, 70)), (F(T["SUBAT"]), (20, 160, 45))], [(1, (0, 120, 0)), (F(T["SUBAT"]), (0, -40, 0))], lens=28, fstop=8)
c_kar = kamera([(F(T["SUBAT"]), (X0 + 2, -128, 22)), (F(T["ISKELE"]), (X0 - 6, -116, 19))], [(F(T["SUBAT"]), (X0 - 38, -92, 15)), (F(T["ISKELE"]), (X0 - 34, -88, 14))], lens=40, fstop=4)
c_isk = kamera([(F(T["ISKELE"]), (X0 - 2, 30, 9)), (F(T["BAK"]), (X0 + 6, 26, 8))], [(F(T["ISKELE"]), (X0 + 18, -6, 3)), (F(T["BAK"]), (X0 + 22, -14, 3))], lens=28, fstop=4)
c_buz = kamera([(F(T["BAK"]), (X0 + 20, -6, 6)), (F(T["TUNA0"]), (X0 + 30, 40, 80))], [(F(T["BAK"]), (X0 + 60, 30, 1)), (F(T["TUNA0"]), (0, 260, 0))], lens=26, fstop=11)
c_yas = kamera([(F(T["DIY"]), (X0 + 12, 24, 7)), (F(T["Y1621_0"]), (X0 + 16, 20, 6))], [(F(T["DIY"]), (X0 + 26, 2, 3)), (F(T["Y1621_0"]), (X0 + 26, 2, 3))], lens=35, fstop=3)
c_21 = kamera([(F(T["Y1621_0"]), (95, -70, 22)), (F(T["GERCEK0"]), (20, -75, 18))], [(F(T["Y1621_0"]), (55, 0, 1)), (F(T["GERCEK0"]), (-5, 0, 1))], lens=32, fstop=6)
c_ger = kamera([(F(T["GERCEK0"]), (0, -300, 120)), (F(T["END0"]), (0, -200, 90))], [(F(T["GERCEK0"]), (0, 100, 0)), (F(T["END0"]), (0, 120, 0))], lens=24, fstop=11)
c_end = kamera([(F(T["END0"]), (X0 + 12, 18, 5)), (NF, (X0 + 2, 60, 40))], [(F(T["END0"]), (X0 + 23, 2, 3)), (NF, (X0 + 23, 10, 2))], lens=30, fstop=4)
for cam, s in ((c_hook, 0), (c_kar, T["SUBAT"]), (c_isk, T["ISKELE"]), (c_buz, T["BAK"]), (c_buz, T["TUNA0"]), (c_yas, T["DIY"]),
               (c_21, T["Y1621_0"]), (c_ger, T["GERCEK0"]), (c_end, T["END0"])):
    kamera_kes(cam, F(s) if s else 1)
sc.camera = c_hook

if onizleme:
    os.makedirs("/tmp/claude-0/b3d/bogaz", exist_ok=True)
    for s in [float(a) for a in arg if a.replace(".", "").isdigit()]:
        kr = F(s); sc.frame_set(kr)
        for mk in sorted(sc.timeline_markers, key=lambda m: m.frame):
            if mk.frame <= kr: sc.camera = mk.camera
        render_kare(kr, f"/tmp/claude-0/b3d/bogaz/k_{s:05.1f}.png")
else:
    if "video" in arg: video_cikti(os.path.join(BU, "render", "bogaz3d.mp4"))
    render_anim()
