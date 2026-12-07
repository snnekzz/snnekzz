import bpy, math, time, sys, random
from mathutils import Vector
eng = sys.argv[sys.argv.index("--")+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mat(name, col, rough=.8, emit=None, alpha=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    return m
def add(obj, m): obj.data.materials.append(m); return obj
# zemin + deniz
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, 0)); add(bpy.context.object, mat("cim", (.25, .45, .15)))
bpy.ops.mesh.primitive_plane_add(size=200, location=(-110, 0, -.3)); add(bpy.context.object, mat("deniz", (.05, .25, .45), .1))
# kule
stone = mat("tas", (.75, .66, .52))
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=8.2, depth=52, location=(0, 0, 26)); t = add(bpy.context.object, stone)
bpy.ops.object.modifier_add(type='BEVEL'); t.modifiers[0].width = .3
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=9.4, depth=1.2, location=(0, 0, 52)); add(bpy.context.object, stone)
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=7.6, depth=8, location=(0, 0, 56.5)); add(bpy.context.object, stone)
bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=8, depth=14, location=(0, 0, 67.5)); add(bpy.context.object, mat("kulah", (.2, .25, .32), .4))
win = mat("pencere", (.05, .04, .04))
for z in (14, 26, 38, 56):
    for k in range(8):
        a = k / 8 * 2 * math.pi; r = 8.25 if z < 52 else 7.65
        bpy.ops.mesh.primitive_cube_add(size=1, location=(r * math.cos(a), r * math.sin(a), z), rotation=(0, 0, a)); o = bpy.context.object; o.scale = (.4, 1.2, 3); add(o, win)
# evler
random.seed(2)
wall = [mat(f"duvar{i}", c) for i, c in enumerate([(.9, .82, .65), (.85, .6, .45), (.95, .9, .8)])]; roof = mat("cati", (.65, .22, .15))
for i in range(40):
    x, y = random.uniform(-60, 60), random.uniform(-60, 60)
    if abs(x) < 14 and abs(y) < 14: continue
    h = random.uniform(6, 12); w = random.uniform(6, 9)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, h / 2), rotation=(0, 0, random.uniform(0, 1))); o = bpy.context.object; o.scale = (w, w * .8, h); add(o, random.choice(wall))
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=w * .75, depth=3, location=(x, y, h + 1.5), rotation=(0, 0, o.rotation_euler.z + math.pi / 4)); add(bpy.context.object, roof)
# ışık + gökyüzü
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(55), 0, math.radians(35))); s = bpy.context.object.data; s.energy = 3; s.angle = math.radians(3); s.color = (1, .92, .8)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
sky = w.node_tree.nodes.new("ShaderNodeTexSky"); w.node_tree.links.new(sky.outputs[0], w.node_tree.nodes["Background"].inputs[0]); w.node_tree.nodes["Background"].inputs[1].default_value = .35
# kamera
bpy.ops.object.camera_add(location=(-90, -130, 45)); cam = bpy.context.object; sc.camera = cam
d = Vector((0, 0, 32)) - cam.location; cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = 50
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = d.length; cam.data.dof.aperture_fstop = 2.8
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = 50; sc.view_settings.exposure = -1.2
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
if eng == "cycles":
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 16; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'; sc.cycles.max_bounces = 4
else:
    sc.render.engine = 'BLENDER_EEVEE'
sc.render.filepath = f"/tmp/claude-0/b3d/test_{eng}.png"
t0 = time.time(); bpy.ops.render.render(write_still=True); print("SURE", eng, round(time.time() - t0, 1))
