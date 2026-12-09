"""Bilinmeyenin Peşinde – Blender 3D sahne kiti (Blender 4.5 LTS ve 5.x uyumlu).
InfoBox kalitesine yaklaşmak için: PBR malzemeler, altın saat ışığı, alan derinliği, röntgen malzeme, kesit, karakter.
Kullanım (bir sahne dosyasının başında):
    import sys, os; sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from kit3d import *
    reset(); render_ayar(...); isik_altin_saat(); ...; kamera(...); render_anim(...)
"""
import bpy, math, random
from mathutils import Vector

# ---------------- sahne / render ----------------
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene

def render_ayar(motor="eevee", yuzde=100, fps=30, f0=1, f1=120, ornek=None, cikti="//render/kare_"):
    """motor: 'eevee' (PC, GPU) | 'cycles' (bulut önizleme, CPU)"""
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = yuzde
    sc.render.fps = fps; sc.frame_start, sc.frame_end = f0, f1
    sc.render.image_settings.file_format = "PNG"; sc.render.filepath = cikti
    # canlı, doygun renkler (InfoBox görünümü): Standard + hafif kontrast
    sc.view_settings.view_transform = "Standard"
    try: sc.view_settings.look = "Medium High Contrast"
    except TypeError: pass
    sc.view_settings.exposure = -1.3
    if motor == "cycles":
        sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
        sc.cycles.samples = ornek or 16; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4
    else:
        for e in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
            try: sc.render.engine = e; break
            except TypeError: continue
        ee = sc.eevee
        if hasattr(ee, "taa_render_samples"): ee.taa_render_samples = ornek or 32
        for a, v in (("use_shadows", True), ("use_raytracing", True), ("use_gtao", True)):
            if hasattr(ee, a): setattr(ee, a, v)
    return sc

def video_cikti(dosya):
    """kareler yerine doğrudan MP4 (H.264) yaz – PC'de pratik"""
    sc = bpy.context.scene; sc.render.filepath = dosya
    try:
        sc.render.image_settings.file_format = "FFMPEG"
        sc.render.ffmpeg.format = "MPEG4"; sc.render.ffmpeg.codec = "H264"; sc.render.ffmpeg.constant_rate_factor = "HIGH"
    except Exception as e:
        print("MP4 ayarlanamadı, PNG kare yazılacak:", e); sc.render.image_settings.file_format = "PNG"

def gpu_ac():
    """PC'de Cycles kullanılırsa GPU'yu (CUDA – GTX 1050 Ti) aç"""
    try:
        pr = bpy.context.preferences.addons["cycles"].preferences
        pr.compute_device_type = "CUDA"; pr.get_devices()
        for d in pr.devices: d.use = True
        bpy.context.scene.cycles.device = "GPU"
    except Exception as e: print("GPU açılamadı:", e)

# ---------------- malzemeler ----------------
def _bsdf(m): return m.node_tree.nodes["Principled BSDF"]
def _yeni(ad):
    m = bpy.data.materials.new(ad); m.use_nodes = True; return m
def _renk_gurultu(m, c1, c2, olcek=4., bump=.15):
    """iki renk arası gürültülü yüzey + hafif kabartma (sıva, çim, taş için)"""
    nt = m.node_tree; N = nt.nodes; L = nt.links; b = _bsdf(m)
    tc = N.new("ShaderNodeTexCoord"); nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = olcek
    nz.inputs["Detail"].default_value = 6
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*c1, 1); cr.color_ramp.elements[1].color = (*c2, 1)
    L.new(tc.outputs["Object"], nz.inputs["Vector"]); L.new(nz.outputs["Fac"], cr.inputs["Fac"]); L.new(cr.outputs["Color"], b.inputs["Base Color"])
    if bump > 0:
        bm = N.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = bump
        L.new(nz.outputs["Fac"], bm.inputs["Height"]); L.new(bm.outputs["Normal"], b.inputs["Normal"])
    return nz
def mat_siva(renk=(.92, .84, .68), ad="siva"):
    m = _yeni(ad); c2 = tuple(min(1, x * 1.08) for x in renk); c1 = tuple(x * .85 for x in renk)
    _renk_gurultu(m, c1, c2, 6, .08); _bsdf(m).inputs["Roughness"].default_value = .9; return m
def mat_tas(renk=(.72, .63, .5), ad="tas", blok=1., yaricap=None):
    """kesme taş duvar. yaricap verilirse silindir (kule) için açısal eşleme, yoksa düz duvar."""
    m = _yeni(ad); nt = m.node_tree; N = nt.nodes; L = nt.links; b = _bsdf(m)
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (blok, blok, blok)
    if yaricap:
        sp = N.new("ShaderNodeSeparateXYZ"); at = N.new("ShaderNodeMath"); at.operation = "ARCTAN2"
        mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = yaricap
        cb = N.new("ShaderNodeCombineXYZ")
        L.new(tc.outputs["Object"], sp.inputs[0]); L.new(sp.outputs["Y"], at.inputs[0]); L.new(sp.outputs["X"], at.inputs[1])
        L.new(at.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], cb.inputs["X"]); L.new(sp.outputs["Z"], cb.inputs["Y"])
        L.new(cb.outputs[0], mp.inputs["Vector"])
    br = N.new("ShaderNodeTexBrick"); br.inputs["Scale"].default_value = 1.; br.inputs["Brick Width"].default_value = 1.2; br.inputs["Row Height"].default_value = .5
    br.inputs["Color1"].default_value = (*renk, 1); br.inputs["Color2"].default_value = (*(x * .82 for x in renk), 1)
    br.inputs["Mortar"].default_value = (*(x * .6 for x in renk), 1); br.inputs["Mortar Size"].default_value = .015
    if not yaricap: L.new(tc.outputs["Object"], mp.inputs["Vector"])
    L.new(mp.outputs["Vector"], br.inputs["Vector"]); L.new(br.outputs["Color"], b.inputs["Base Color"])
    bm = N.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = .4; bm.invert = True
    L.new(br.outputs["Fac"], bm.inputs["Height"]); L.new(bm.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = .85; return m
def mat_kiremit(renk=(.68, .25, .14), ad="kiremit"):
    m = _yeni(ad); nt = m.node_tree; N = nt.nodes; L = nt.links; b = _bsdf(m)
    tc = N.new("ShaderNodeTexCoord"); wv = N.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = 6
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*(x * .7 for x in renk), 1); cr.color_ramp.elements[1].color = (*renk, 1)
    L.new(tc.outputs["Object"], wv.inputs["Vector"]); L.new(wv.outputs["Fac"], cr.inputs["Fac"]); L.new(cr.outputs["Color"], b.inputs["Base Color"])
    bm = N.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = .5
    L.new(wv.outputs["Fac"], bm.inputs["Height"]); L.new(bm.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = .7; return m
def mat_cim(ad="cim"):
    m = _yeni(ad); _renk_gurultu(m, (.12, .3, .07), (.3, .5, .14), 1.5, .2); _bsdf(m).inputs["Roughness"].default_value = .95; return m
def mat_kar(ad="kar"):
    """karla kaplı yüzey: hafif mavimsi beyaz, kabartmalı"""
    m = _yeni(ad); _renk_gurultu(m, (.78, .82, .9), (.97, .98, 1.), 2.5, .25); _bsdf(m).inputs["Roughness"].default_value = .75; return m
def mat_buz(ad="buz"):
    """deniz buzu: beyaz-açık mavi, hafif parlak"""
    m = _yeni(ad); _renk_gurultu(m, (.62, .78, .9), (.95, .97, 1.), 1.2, .35); _bsdf(m).inputs["Roughness"].default_value = .35; return m
def mat_duz(renk, ad="duz", puruz=.6, metal=0.):
    m = _yeni(ad); b = _bsdf(m); b.inputs["Base Color"].default_value = (*renk, 1)
    b.inputs["Roughness"].default_value = puruz; b.inputs["Metallic"].default_value = metal; return m
def mat_su(renk=(.02, .2, .32), ad="su"):
    """parlak deniz suyu + hareketli dalga kabartması (kare numarasıyla akar)"""
    m = _yeni(ad); nt = m.node_tree; N = nt.nodes; L = nt.links; b = _bsdf(m)
    b.inputs["Base Color"].default_value = (*renk, 1); b.inputs["Roughness"].default_value = .06
    tc = N.new("ShaderNodeTexCoord"); nz = N.new("ShaderNodeTexNoise"); nz.noise_dimensions = "4D"
    nz.inputs["Scale"].default_value = .35; nz.inputs["Detail"].default_value = 4
    fc = nz.inputs["W"].driver_add("default_value"); fc.driver.expression = "frame/40"
    bm = N.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = .25
    L.new(tc.outputs["Object"], nz.inputs["Vector"]); L.new(nz.outputs["Fac"], bm.inputs["Height"]); L.new(bm.outputs["Normal"], b.inputs["Normal"])
    return m
def mat_isik(renk=(1, .75, .4), guc=6., ad="isik"):
    """pencereden gelen sıcak ışık / akkor parça"""
    m = _yeni(ad); b = _bsdf(m); b.inputs["Base Color"].default_value = (*renk, 1)
    b.inputs["Emission Color"].default_value = (*renk, 1); b.inputs["Emission Strength"].default_value = guc; return m
def mat_rontgen(renk=(.2, 1., .55), ad="rontgen", guc=1.5):
    """InfoBox'taki yarı saydam yeşil 'röntgen' gövde: kenarları parlayan saydam malzeme"""
    m = _yeni(ad); nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N):
        if n.type != "OUTPUT_MATERIAL": N.remove(n)
    out = [n for n in N if n.type == "OUTPUT_MATERIAL"][0]
    fr = N.new("ShaderNodeLayerWeight"); fr.inputs["Blend"].default_value = .35
    em = N.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*renk, 1); em.inputs["Strength"].default_value = guc
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
    L.new(fr.outputs["Facing"], mx.inputs["Fac"]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs["Surface"])
    if hasattr(m, "surface_render_method"): m.surface_render_method = "BLENDED"
    elif hasattr(m, "blend_method"): m.blend_method = "BLEND"
    return m
def ata(o, m):
    o.data.materials.clear(); o.data.materials.append(m); return o

# ---------------- ışık / dünya ----------------
def isik_altin_saat(yukseklik=22, yon=-35, guc=3.2, gok=.35, renk=(1, .86, .68)):
    """alçak güneş: uzun yumuşak gölgeler, sıcak ton (InfoBox'un altın saat görünümü)"""
    bpy.ops.object.light_add(type="SUN", rotation=(math.radians(90 - yukseklik), 0, math.radians(yon)))
    s = bpy.context.object; s.data.energy = guc; s.data.angle = math.radians(2.5); s.data.color = renk
    w = bpy.data.worlds.new("dunya"); bpy.context.scene.world = w; w.use_nodes = True
    N = w.node_tree.nodes; bg = N["Background"]
    sky = N.new("ShaderNodeTexSky")
    try: sky.sun_elevation = math.radians(yukseklik); sky.sun_rotation = math.radians(yon); sky.sun_disc = False
    except Exception: pass
    w.node_tree.links.new(sky.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = gok
    return s
def isik_gece(ay=.6):
    bpy.ops.object.light_add(type="SUN", rotation=(math.radians(60), 0, math.radians(120)))
    s = bpy.context.object; s.data.energy = ay; s.data.color = (.55, .65, 1.)
    w = bpy.data.worlds.new("gece"); bpy.context.scene.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.01, .015, .04, 1); return s

# ---------------- nesneler ----------------
def kutu(x, y, z, sx, sy, sz, m=None, rot=0.):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z), rotation=(0, 0, rot)); o = bpy.context.object; o.scale = (sx, sy, sz)
    bpy.ops.object.transform_apply(scale=True)
    if m: ata(o, m)
    return o
def silindir(x, y, z, r, h, m=None, n=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=n, radius=r, depth=h, location=(x, y, z)); o = bpy.context.object
    if m: ata(o, m)
    return o
def koni(x, y, z, r, h, m=None, n=48, rot=0.):
    bpy.ops.mesh.primitive_cone_add(vertices=n, radius1=r, depth=h, location=(x, y, z), rotation=(0, 0, rot)); o = bpy.context.object
    if m: ata(o, m)
    return o
def pahla(o, w=.15, seg=2):
    md = o.modifiers.new("pah", "BEVEL"); md.width = w; md.segments = seg; return o
def grupla(ad, objs, x=0, y=0, z=0):
    bpy.ops.object.empty_add(location=(x, y, z)); e = bpy.context.object; e.name = ad
    for o in objs: o.parent = e; o.matrix_parent_inverse.identity()
    return e

_M = {}
def _m(ad, f):
    if ad not in _M: _M[ad] = f()
    return _M[ad]
def ev(x, y, w=7, d=6, h=8, rot=0., renk=None, kesit=False, ic_isik=False, cati_m=None, z=0.):
    """pencereli, kiremit çatılı ev. kesit=True: ön duvar yok, içi görünür (InfoBox kesit evleri)"""
    renk = renk or random.choice([(.93, .85, .68), (.88, .62, .45), (.95, .92, .84), (.8, .7, .55)])
    duvar = mat_siva(renk, f"siva{int(renk[0]*100)}{int(renk[1]*100)}")
    parca = []
    if kesit:
        t = .3
        parca += [kutu(0, d / 2 - t / 2, h / 2, w, t, h, duvar), kutu(-w / 2 + t / 2, 0, h / 2, t, d, h, duvar), kutu(w / 2 - t / 2, 0, h / 2, t, d, h, duvar),
                  kutu(0, 0, t / 2, w, d, t, _m("dosm", lambda: mat_duz((.45, .3, .18), "dosme", .7))),
                  kutu(0, 0, h * .5, w - .6, d - .6, .25, _m("kat", lambda: mat_duz((.5, .34, .2), "kat", .7)))]
        if ic_isik:
            bpy.ops.object.light_add(type="POINT", location=(0, 0, h * .3)); L = bpy.context.object; L.data.energy = 120; L.data.color = (1, .7, .4); parca.append(L)
            bpy.ops.object.light_add(type="POINT", location=(0, 0, h * .8)); L = bpy.context.object; L.data.energy = 120; L.data.color = (1, .7, .4); parca.append(L)
    else:
        parca.append(pahla(kutu(0, 0, h / 2, w, d, h, duvar), .08))
        cam_m = _m("cam_isik", lambda: mat_isik((1, .78, .45), 3.)) if ic_isik else _m("cam", lambda: mat_duz((.05, .06, .08), "pencere", .15))
        for kat in range(int(h // 3.2)):
            z = 2. + kat * 3.2
            for k in range(max(1, int(w // 2.6))):
                xx = -w / 2 + (k + .5) * w / max(1, int(w // 2.6))
                parca.append(kutu(xx, -d / 2 - .02, z, .9, .1, 1.3, cam_m))
        parca.append(kutu(0, -d / 2 - .03, 1.1, 1.1, .1, 2.2, _m("kapi", lambda: mat_duz((.35, .2, .1), "kapi", .6))))
    cati = koni(0, 0, h + 1.6, max(w, d) * .78, 3.2, cati_m or _m("kiremit", mat_kiremit), n=4, rot=math.pi / 4)
    cati.scale = (w / max(w, d), d / max(w, d), 1); parca.append(cati)
    e = grupla("ev", parca, x, y, z); e.rotation_euler = (0, 0, rot); return e
def agac(x, y, s=1.):
    g = _m("yaprak", lambda: _yaprak_mat()); k = _m("govde", lambda: mat_duz((.3, .2, .12), "govde", .9))
    p = [silindir(0, 0, 1.5 * s, .25 * s, 3 * s, k, 8)]
    for i in range(3):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=(1.8 - i * .4) * s, location=(random.uniform(-.4, .4) * s, random.uniform(-.4, .4) * s, (3.2 + i * 1.1) * s))
        p.append(ata(bpy.context.object, g))
    return grupla("agac", p, x, y, 0)
def _yaprak_mat():
    m = _yeni("yaprak"); _renk_gurultu(m, (.08, .25, .05), (.2, .42, .1), 3, .3); return m
def gemi(x, y, s=1., yelken=(.95, .93, .86)):
    gv = _m("gemigov", lambda: mat_duz((.35, .2, .1), "gemi", .6)); yl = _m("yelken", lambda: mat_duz(yelken, "yelken", .9))
    p = [pahla(kutu(0, 0, .6 * s, 10 * s, 3 * s, 1.6 * s, gv), .4 * s), silindir(0, 0, 5 * s, .15 * s, 8 * s, gv, 8),
         kutu(.2 * s, 0, 5.5 * s, .1 * s, 4.5 * s, 4.5 * s, yl)]
    return grupla("gemi", p, x, y, 0)
def karakter(x, y, govde=(.75, .2, .15), ten=(.85, .62, .48), pantolon=(.15, .15, .2), s=1.):
    """stilize 3D insan (kapsül gövde, küre baş, bacak/kol). Döndürülen boş nesne ile hareket ettirilir."""
    G = mat_duz(govde, "giysi", .7); T = _m(f"ten{ten}", lambda: mat_duz(ten, "ten", .5)); P = _m(f"pnt{pantolon}", lambda: mat_duz(pantolon, "pantolon", .8))
    p = []
    for sx in (-.13, .13): p.append(silindir(sx * s, 0, .45 * s, .09 * s, .9 * s, P, 12))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.28 * s, location=(0, 0, 1.25 * s)); o = bpy.context.object; o.scale = (1, .75, 1.45); ata(o, G); p.append(o)
    for sx in (-.36, .36): p.append(silindir(sx * s, 0, 1.2 * s, .07 * s, .7 * s, G, 10))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.2 * s, location=(0, 0, 1.85 * s)); p.append(ata(bpy.context.object, T))
    for o in p: bpy.context.view_layer.objects.active = o; bpy.ops.object.shade_smooth()
    return grupla("karakter", p, x, y, 0)
def zemin(boyut=400, m=None):
    bpy.ops.mesh.primitive_plane_add(size=boyut, location=(0, 0, 0)); return ata(bpy.context.object, m or mat_cim())
def deniz(x, y, boyut=600, z=-.4):
    bpy.ops.mesh.primitive_plane_add(size=boyut, location=(x, y, z)); return ata(bpy.context.object, mat_su())

# ---------------- animasyon ----------------
def anahtar(o, kare, **kw):
    """anahtar(o, 30, loc=(x,y,z), rot=(..), scale=(..))"""
    if "loc" in kw: o.location = kw["loc"]; o.keyframe_insert("location", frame=kare)
    if "rot" in kw: o.rotation_euler = kw["rot"]; o.keyframe_insert("rotation_euler", frame=kare)
    if "scale" in kw: o.scale = kw["scale"]; o.keyframe_insert("scale", frame=kare)
def yuksel(o, k0, k1):
    """yerden büyüyerek çıkma (inşa efekti): z ölçeği 0→1. Nesnenin orijini tabanda olmalı."""
    anahtar(o, k0, scale=(1, 1, .001)); anahtar(o, k1, scale=(1, 1, 1))
def dus(o, k0, k1, yukseklik=30):
    z = o.location.z; anahtar(o, k0, loc=(o.location.x, o.location.y, z + yukseklik)); anahtar(o, k1, loc=(o.location.x, o.location.y, z))
def yuru(o, k0, k1, p0, p1):
    anahtar(o, k0, loc=p0); anahtar(o, k1, loc=p1)
    for k in range(k0, k1, 6):          # adım zıplaması
        o.location.z = p0[2] + (.06 if (k // 6) % 2 else 0); o.keyframe_insert("location", index=2, frame=k)
def orijin_taban(o):
    """inşa efekti için orijini nesnenin tabanına taşı"""
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    zmin = min((o.matrix_world @ Vector(c)).z for c in o.bound_box)
    bpy.context.scene.cursor.location = (o.location.x, o.location.y, zmin)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR"); o.select_set(False)

# ---------------- kamera ----------------
def kamera(yol, hedef_yol=None, lens=45, fstop=2.8):
    """yol: [(kare, (x,y,z))], hedef_yol: [(kare, (x,y,z))] – kamera hedefe kilitli, odak hedefte (alan derinliği)"""
    bpy.ops.object.camera_add(location=yol[0][1]); cam = bpy.context.object; bpy.context.scene.camera = cam
    cam.data.lens = lens
    bpy.ops.object.empty_add(location=(hedef_yol or [(1, (0, 0, 0))])[0][1]); h = bpy.context.object; h.name = "kamera_hedef"
    c = cam.constraints.new("TRACK_TO"); c.target = h; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    for k, p in yol: anahtar(cam, k, loc=p)
    for k, p in (hedef_yol or []): anahtar(h, k, loc=p)
    cam.data.dof.use_dof = True; cam.data.dof.focus_object = h; cam.data.dof.aperture_fstop = fstop
    return cam
def kamera_kes(cam, kare):
    """kare'den itibaren bu kameraya kes (zaman çizelgesi işareti)"""
    mk = bpy.context.scene.timeline_markers.new(f"kes{kare}", frame=kare); mk.camera = cam
def render_kare(kare, dosya):
    sc = bpy.context.scene; sc.frame_set(kare); sc.render.filepath = dosya; bpy.ops.render.render(write_still=True)
def render_anim():
    bpy.ops.render.render(animation=True)
