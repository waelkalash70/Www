"""In-this-town test short: 'In this town everyone is sleeping except me' – hero KICKZ.
Builds a blocky 3D scene in Blender (bpy) and renders frames with Cycles."""
import bpy, math, sys, os
from mathutils import Vector

OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/frames/"
FSTART = int(sys.argv[2]) if len(sys.argv) > 2 else 0
FEND = int(sys.argv[3]) if len(sys.argv) > 3 else 310
RES = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (540, 960)
SAMPLES = int(sys.argv[6]) if len(sys.argv) > 6 else 24
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../fonts/Fredoka-Bold.ttf")

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
COL = S.collection

# ---------------------------------------------------------------- helpers
_mats = {}
def mat(rgb, rough=0.55, emit=0.0, name=None):
    key = (tuple(round(c, 3) for c in rgb), rough, emit)
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(name or "m%d" % len(_mats))
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    _mats[key] = m
    return m

def link(o, parent=None):
    COL.objects.link(o)
    if parent:
        o.parent = parent
    return o

def box(dims, loc=(0, 0, 0), m=None, parent=None, bevel=0.06, offset=(0, 0, 0), rot=(0, 0, 0), name="box"):
    """Box with dimensions dims, centred on loc+offset (offset shifts mesh relative to origin)."""
    x, y, z = (d / 2 for d in dims)
    ox, oy, oz = offset
    v = [(sx * x + ox, sy * y + oy, sz * z + oz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], f)
    me.update()
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.rotation_euler = rot
    if m:
        me.materials.append(m)
    link(o, parent)
    if bevel:
        md = o.modifiers.new("bev", "BEVEL")
        md.width = bevel
        md.segments = 3
        md.harden_normals = True
        for p in me.polygons:
            p.use_smooth = True
    return o

def sphere(r, loc=(0, 0, 0), m=None, parent=None, scale=(1, 1, 1), seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=seg, ring_count=seg // 2, location=loc)
    o = bpy.context.active_object
    o.scale = scale
    bpy.ops.object.shade_smooth()
    if m:
        o.data.materials.append(m)
    if parent:
        o.parent = parent
    return o

def cyl(r, depth, loc=(0, 0, 0), m=None, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=24)
    o = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    if m:
        o.data.materials.append(m)
    if parent:
        o.parent = parent
    return o

_font = None
def text(body, size, loc, m, parent=None, rot=(math.pi / 2, 0, 0), extrude=0.03):
    global _font
    if _font is None:
        _font = bpy.data.fonts.load(FONT)
    cu = bpy.data.curves.new("t", "FONT")
    cu.body = body
    cu.font = _font
    cu.size = size
    cu.extrude = extrude
    cu.bevel_depth = 0.006
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    o = bpy.data.objects.new("t", cu)
    o.location = loc
    o.rotation_euler = rot
    cu.materials.append(m)
    link(o, parent)
    return o

def empty(loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    o = bpy.data.objects.new("e", None)
    o.location = loc
    o.rotation_euler = rot
    return link(o, parent)

def visible(objs, ranges):
    """Show objects only within [a,b) frame ranges."""
    if not isinstance(objs, (list, tuple)):
        objs = [objs]
    for o in objs:
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=0)
        for a, b in ranges:
            o.hide_render = False
            o.keyframe_insert("hide_render", frame=a)
            o.hide_render = True
            o.keyframe_insert("hide_render", frame=b)
        for fc in o.animation_data.action.fcurves if hasattr(o.animation_data.action, "fcurves") else []:
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT"

def key(o, path, frame, value, interp="BEZIER"):
    setattr(o, path, value)
    o.keyframe_insert(path, frame=frame)

def const_interp(o):
    ad = o.animation_data
    if not ad or not ad.action:
        return
    act = ad.action
    curves = []
    if hasattr(act, "fcurves"):
        curves = act.fcurves
    else:  # slotted actions (Blender 4.4+/5.x)
        for layer in act.layers:
            for strip in layer.strips:
                for cb in strip.channelbags:
                    curves.extend(cb.fcurves)
    for fc in curves:
        if fc.data_path == "hide_render":
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT"

# ---------------------------------------------------------------- palette
SKIN = mat((1.0, 0.72, 0.5), 0.6)
BLACK = mat((0.02, 0.02, 0.03), 0.4)
WHITE = mat((0.95, 0.95, 0.95), 0.5)
HL = mat((1, 1, 1), 0.2, emit=1.5)
HOODIE = mat((0.08, 0.7, 0.28), 0.65)
PANTS = mat((0.1, 0.12, 0.3), 0.7)
CAP = mat((1.0, 0.33, 0.05), 0.5)
GOLD = mat((1.0, 0.78, 0.05), 0.35)

# ---------------------------------------------------------------- character
def character(loc=(0, 0, 0), rot_z=0.0, shirt=HOODIE, pants=PANTS, hat="cap", hat_mat=CAP,
              logo=None, faces=("smile",), brows=None, hair=None, glasses=False):
    """Blocky figure, origin at feet, facing -Y. Returns dict of parts."""
    R = empty(loc, (0, 0, rot_z))
    P = {"root": R}
    P["legL"] = box((0.46, 0.5, 1.0), (-0.25, 0, 1.0), pants, R, offset=(0, 0, -0.5), name="legL")
    P["legR"] = box((0.46, 0.5, 1.0), (0.25, 0, 1.0), pants, R, offset=(0, 0, -0.5), name="legR")
    P["torso"] = box((1.02, 0.56, 1.02), (0, 0, 1.5), shirt, R, name="torso")
    P["armL"] = box((0.44, 0.48, 1.0), (-0.74, 0, 1.98), shirt, R, offset=(0, 0, -0.46), name="armL")
    P["armR"] = box((0.44, 0.48, 1.0), (0.74, 0, 1.98), shirt, R, offset=(0, 0, -0.46), name="armR")
    box((0.42, 0.46, 0.2), (0, 0, -0.98), SKIN, P["armL"], bevel=0.05)
    box((0.42, 0.46, 0.2), (0, 0, -0.98), SKIN, P["armR"], bevel=0.05)
    H = empty((0, 0, 2.02), parent=R)
    P["head"] = H
    box((0.82, 0.78, 0.8), (0, 0, 0.42), SKIN, H, bevel=0.12, name="head")
    fy = -0.395  # front face of head
    # eyes
    P["eyes_open"] = [sphere(0.07, (sx * 0.17, fy, 0.5), BLACK, H, scale=(0.85, 0.35, 1.25)) for sx in (-1, 1)]
    P["eyes_open"] += [sphere(0.022, (sx * 0.17 + 0.025, fy - 0.025, 0.54), HL, H) for sx in (-1, 1)]
    P["eyes_closed"] = [box((0.16, 0.03, 0.03), (sx * 0.17, fy, 0.48), BLACK, H, bevel=0.01) for sx in (-1, 1)]
    # mouths
    m = {}
    m["smile"] = [box((0.07, 0.03, 0.035), (x, fy, 0.29 + (0.025 if abs(x) > 0.05 else 0)), BLACK, H, bevel=0.01,
                      rot=(0, -x * 2.0, 0)) for x in (-0.09, -0.03, 0.03, 0.09)]
    m["flat"] = [box((0.2, 0.03, 0.035), (0, fy, 0.3), BLACK, H, bevel=0.01)]
    m["o"] = [sphere(0.06, (0, fy, 0.28), BLACK, H, scale=(1, 0.3, 1.2))]
    m["grin"] = [box((0.28, 0.03, 0.1), (0, fy, 0.29), BLACK, H, bevel=0.03),
                 box((0.22, 0.02, 0.04), (0, fy - 0.012, 0.315), WHITE, H, bevel=0.01)]
    m["frown"] = [box((0.07, 0.03, 0.035), (x, fy, 0.3 - (0.025 if abs(x) > 0.05 else 0)), BLACK, H, bevel=0.01,
                      rot=(0, x * 2.0, 0)) for x in (-0.09, -0.03, 0.03, 0.09)]
    P["mouth"] = m
    # brows
    P["brows_angry"] = [box((0.2, 0.03, 0.05), (sx * 0.17, fy, 0.66), BLACK, H, bevel=0.01, rot=(0, -sx * 0.4, 0)) for sx in (-1, 1)]
    P["brows_up"] = [box((0.18, 0.03, 0.045), (sx * 0.17, fy, 0.71), BLACK, H, bevel=0.01, rot=(0, sx * 0.2, 0)) for sx in (-1, 1)]
    # hats / hair
    if hat == "cap":
        box((0.9, 0.86, 0.3), (0, 0.0, 0.88), hat_mat, H, bevel=0.12)
        box((0.8, 0.42, 0.06), (0, -0.55, 0.77), hat_mat, H, bevel=0.03)
        if logo:
            text(logo, 0.26, (0, -0.44, 0.89), GOLD, H)
    elif hat == "chef":
        box((0.84, 0.82, 0.22), (0, 0, 0.9), WHITE, H, bevel=0.06)
        sphere(0.36, (0, 0, 1.22), WHITE, H, scale=(1.25, 1.2, 1))
    elif hat == "mail":
        box((0.9, 0.86, 0.26), (0, 0, 0.88), hat_mat, H, bevel=0.1)
        box((0.84, 0.36, 0.05), (0, -0.52, 0.78), BLACK, H, bevel=0.02)
    if hair == "bun":
        hm = mat((0.88, 0.88, 0.9), 0.8)
        box((0.88, 0.84, 0.22), (0, 0.03, 0.86), hm, H, bevel=0.1)
        sphere(0.24, (0, 0.18, 1.06), hm, H)
    if glasses:
        gm = mat((0.15, 0.08, 0.05), 0.4)
        for sx in (-1, 1):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.1, minor_radius=0.018, location=(sx * 0.17, fy - 0.03, 0.5),
                                             rotation=(math.pi / 2, 0, 0))
            t = bpy.context.active_object
            t.data.materials.append(gm)
            t.parent = H
    if logo and shirt is HOODIE:
        text(logo, 0.3, (0, -0.29, 1.62), GOLD, R)
        # hoodie strings
        for sx in (-1, 1):
            box((0.035, 0.03, 0.3), (sx * 0.12, -0.29, 1.78), WHITE, R, bevel=0.01)
    # default visibility
    for name, objs in m.items():
        if name not in faces:
            for o in objs:
                o.hide_render = True
    if brows != "angry":
        for o in P["brows_angry"]:
            o.hide_render = True
    if brows != "up":
        for o in P["brows_up"]:
            o.hide_render = True
    return P

def soccer_ball(r, loc, parent=None):
    m = bpy.data.materials.new("ball")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.35
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 2.6
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.18
    ramp.color_ramp.elements[0].color = (0.02, 0.02, 0.02, 1)
    ramp.color_ramp.elements[1].position = 0.2
    ramp.color_ramp.elements[1].color = (0.95, 0.95, 0.95, 1)
    ramp.color_ramp.interpolation = "CONSTANT"
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tc.outputs["Object"], vor.inputs["Vector"])
    nt.links.new(vor.outputs["Distance"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    o = sphere(r, loc, m, parent, seg=32)
    return o

# ---------------------------------------------------------------- environment
W = bpy.data.worlds.new("w")
S.world = W
W.use_nodes = True
W.node_tree.nodes["Background"].inputs["Color"].default_value = (0.03, 0.05, 0.16, 1)
W.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0

GRASS = mat((0.1, 0.32, 0.12), 0.9)
ROAD = mat((0.18, 0.18, 0.2), 0.9)
WALK = mat((0.45, 0.45, 0.48), 0.9)
FENCE = mat((0.45, 0.28, 0.15), 0.8)
WIN_DARK = mat((0.05, 0.07, 0.15), 0.2)
WIN_LIT = mat((1.0, 0.75, 0.35), 0.3, emit=6.0)

def prism_roof(w, d, h, loc, m):
    x, y = w / 2, d / 2
    v = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (-x, 0, h), (x, 0, h)]
    f = [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)]
    me = bpy.data.meshes.new("roof")
    me.from_pydata(v, [], f)
    o = bpy.data.objects.new("roof", me)
    o.location = loc
    me.materials.append(m)
    return link(o)

def house(x, y, wall, roof, w=6, d=5, h=4, lit=()):
    box((w, d, h), (x, y, h / 2), mat(wall, 0.85), bevel=0.05)
    prism_roof(w + 0.6, d + 0.6, 2.2, (x, y, h), mat(roof, 0.7))
    wins = []
    for i, wx in enumerate((-w / 4, w / 4)):
        wm = WIN_LIT if i in lit else WIN_DARK
        box((1.2, 0.1, 1.2), (x + wx, y - d / 2 - 0.03, h * 0.62), wm, bevel=0.02)
        box((1.4, 0.12, 0.12), (x + wx, y - d / 2 - 0.06, h * 0.62 - 0.66), WHITE, bevel=0.02)
    box((1.1, 0.1, 2.0), (x, y - d / 2 - 0.03, 1.0), mat((0.35, 0.18, 0.1), 0.6), bevel=0.02)

def street_lamp(x, y):
    cyl(0.08, 4.0, (x, y, 2.0), mat((0.15, 0.15, 0.18), 0.4))
    sphere(0.3, (x, y, 4.1), mat((1, 0.85, 0.55), 0.2, emit=12))
    L = bpy.data.lights.new("pl", "POINT")
    L.energy = 450
    L.color = (1, 0.8, 0.55)
    L.shadow_soft_size = 0.5
    o = bpy.data.objects.new("pl", L)
    o.location = (x, y, 3.8)
    link(o)

def area(loc, rot, energy, color=(1, 1, 1), size=4):
    L = bpy.data.lights.new("a", "AREA")
    L.energy = energy
    L.color = color
    L.size = size
    o = bpy.data.objects.new("a", L)
    o.location = loc
    o.rotation_euler = rot
    return link(o)

def aim(o, target):
    d = Vector(target) - o.location
    o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

CAMS = []
def cam(frames, p0, t0, p1=None, t1=None, lens=35):
    c = bpy.data.cameras.new("c")
    c.lens = lens
    c.sensor_width = 24
    o = link(bpy.data.objects.new("c", c))
    a, b = frames
    for f, p, t in ((a, p0, t0), (b, p1 or p0, t1 or t0)):
        o.location = p
        aim(o, t)
        o.keyframe_insert("location", frame=f)
        o.keyframe_insert("rotation_euler", frame=f)
    m = S.timeline_markers.new("m%d" % a, frame=a)
    m.camera = o
    CAMS.append(o)
    return o

# ================================================================ SET A: street (x=0)
box((80, 60, 0.2), (0, 10, -0.1), GRASS, bevel=0)
box((80, 5, 0.22), (0, -9, -0.09), ROAD, bevel=0)
box((80, 1.6, 0.3), (0, -5.8, -0.05), WALK, bevel=0)
house(0, 7, (0.95, 0.88, 0.7), (0.65, 0.2, 0.15))
house(-9, 8, (0.6, 0.75, 0.9), (0.25, 0.25, 0.35))
house(9, 8, (0.9, 0.6, 0.6), (0.3, 0.2, 0.2))
house(-18, 9, (0.75, 0.9, 0.7), (0.35, 0.2, 0.15))
house(18, 9, (0.95, 0.82, 0.5), (0.2, 0.3, 0.4))
for fx in range(-24, 25):
    if abs(fx) > 1:
        box((0.25, 0.15, 1.2), (fx * 0.8, -4.6, 0.6), FENCE, bevel=0.03)
box((38, 0.12, 0.18), (0, -4.6, 0.95), FENCE, bevel=0.02)
box((38, 0.12, 0.18), (0, -4.6, 0.45), FENCE, bevel=0.02)
street_lamp(-5, -6.2)
street_lamp(6, -6.2)
moon = sphere(2.2, (-14, 45, 20), mat((1, 0.97, 0.85), 0.5, emit=4))
for i in range(40):  # stars
    import random
    random.seed(i)
    sphere(0.12, (random.uniform(-40, 40), 55, random.uniform(10, 35)), mat((1, 1, 1), 0.5, emit=8), seg=8)
sun = bpy.data.lights.new("moon", "SUN")
sun.energy = 1.2
sun.color = (0.6, 0.7, 1.0)
so = link(bpy.data.objects.new("moon", sun))
so.rotation_euler = (math.radians(50), math.radians(-25), math.radians(-30))

heroA = character((0, -1.5, 0), logo="KICKZ", faces=("smile",))
ballA = soccer_ball(0.33, (0.75, -2.2, 0.33))
area((0, -7, 5), (math.radians(60), 0, 0), 300, (1, 0.9, 0.8), 5)

# ================================================================ bedrooms
def bedroom(X, wall, blanket, who):
    box((10, 10, 0.2), (X, 0, -0.1), mat((0.55, 0.36, 0.2), 0.6), bevel=0)        # floor
    box((10, 0.3, 6), (X, 4, 3), mat(wall, 0.9), bevel=0)                          # back wall
    box((0.3, 10, 6), (X - 4, 0, 3), mat(wall, 0.9), bevel=0)                      # side wall
    # window on back wall with moon light
    box((1.8, 0.1, 1.8), (X + 2.6, 3.84, 3.6), mat((0.1, 0.18, 0.45), 0.2, emit=1.5), bevel=0.02)
    box((2.0, 0.14, 0.14), (X + 2.6, 3.8, 3.6), WHITE, bevel=0.02)
    box((0.14, 0.14, 2.0), (X + 2.6, 3.8, 3.6), WHITE, bevel=0.02)
    # bed along Y, pillow at +Y
    box((2.6, 4.4, 0.6), (X, 1.5, 0.3), mat((0.45, 0.25, 0.12), 0.6), bevel=0.05)
    box((2.7, 0.3, 1.6), (X, 3.75, 0.8), mat((0.45, 0.25, 0.12), 0.6), bevel=0.05)
    box((2.4, 4.1, 0.35), (X, 1.5, 0.78), WHITE, bevel=0.1)
    box((1.7, 0.9, 0.35), (X, 3.05, 1.1), WHITE, bevel=0.15)
    # nightstand + lamp
    box((0.9, 0.9, 1.0), (X - 2.1, 3.2, 0.5), mat((0.5, 0.3, 0.15), 0.6), bevel=0.04)
    cyl(0.08, 0.5, (X - 2.1, 3.2, 1.25), BLACK)
    cyl(0.32, 0.4, (X - 2.1, 3.2, 1.65), mat((1, 0.85, 0.5), 0.5, emit=3))
    L = bpy.data.lights.new("lamp", "POINT")
    L.energy = 120
    L.color = (1, 0.7, 0.4)
    lo = link(bpy.data.objects.new("lamp", L))
    lo.location = (X - 2.1, 3.0, 1.7)
    area((X + 1, -4, 6), (math.radians(45), 0, 0), 350, (0.65, 0.75, 1.0), 6)
    # sleeper lying on back, head on pillow
    P = character((X, 0.5, 0.82), faces=("smile",), **who)
    P["root"].rotation_euler = (-math.pi / 2, 0, 0)
    P["root"].location = (X, 0.52, 1.25)
    for o in P["eyes_open"]:
        o.hide_render = True
    box((2.5, 2.4, 0.75), (X, 1.25, 1.3), mat(blanket, 0.8), bevel=0.2)  # blanket
    # Zzz
    zs = []
    for i in range(3):
        z = text("Z", 0.45 - i * 0.1, (X + 0.6 + i * 0.35, 3.2, 2.3 + i * 0.4), mat((1, 1, 1), 0.4, emit=2),
                 rot=(math.radians(40), 0, 0))
        zs.append(z)
    return P, zs

bedB, zB = bedroom(60, (0.95, 0.8, 0.55), (0.9, 0.35, 0.3), dict(shirt=WHITE, hat="chef"))
bedC, zC = bedroom(80, (0.6, 0.75, 0.85), (0.3, 0.45, 0.85),
                   dict(shirt=mat((0.25, 0.45, 0.85), 0.6), hat="mail", hat_mat=mat((0.12, 0.2, 0.45), 0.5)))
bedD, zD = bedroom(100, (0.9, 0.7, 0.8), (0.75, 0.45, 0.85),
                   dict(shirt=mat((0.95, 0.65, 0.75), 0.6), hat=None, hair="bun", glasses=True))

# ================================================================ SET E: kick (x=140), hero faces +X
box((40, 30, 0.2), (150, 0, -0.1), GRASS, bevel=0)
for fx in range(-20, 21):
    box((0.25, 0.15, 1.2), (150 + fx * 0.8, 6, 0.6), FENCE, bevel=0.03)
box((33, 0.12, 0.18), (150, 6, 0.95), FENCE, bevel=0.02)
house(146, 13, (0.95, 0.88, 0.7), (0.65, 0.2, 0.15))
sphere(2.2, (130, 60, 18), mat((1, 0.97, 0.85), 0.5, emit=4))
heroB = character((140, 0, 0), rot_z=-math.pi / 2, logo="KICKZ", faces=("grin",), brows="angry")
ballB = soccer_ball(0.33, (140.75, 0, 0.33))
# goal at x=150
GW = mat((0.97, 0.97, 0.97), 0.3)
for gy in (-2.2, 2.2):
    cyl(0.1, 2.4, (150, gy, 1.2), GW)
    cyl(0.07, 1.6, (150.8, gy, 1.2), GW, rot=(0, math.radians(-30), 0))
cyl(0.1, 4.5, (150, 0, 2.4), GW, rot=(math.pi / 2, 0, 0))
bpy.ops.mesh.primitive_grid_add(x_subdivisions=18, y_subdivisions=10, size=1, location=(151.6, 0, 1.2),
                                rotation=(0, math.pi / 2, 0))
net = bpy.context.active_object
net.scale = (2.4, 4.4, 1)
wf = net.modifiers.new("wf", "WIREFRAME")
wf.thickness = 0.012
net.data.materials.append(GW)
area((144, -8, 6), (math.radians(60), 0, 0), 600, (1, 0.9, 0.8), 6)
street_lamp(146, -3)

# ================================================================ SET F: granny at window (x=200)
WALL_F = mat((0.9, 0.6, 0.6), 0.85)
box((8, 0.4, 2.5), (200, 0, 1.25), WALL_F, bevel=0)      # below window
box((8, 0.4, 2.5), (200, 0, 5.15), WALL_F, bevel=0)      # above
box((3, 0.4, 1.4), (197.5, 0, 3.2), WALL_F, bevel=0)  # left
box((3, 0.4, 1.4), (202.5, 0, 3.2), WALL_F, bevel=0)  # right
box((2.6, 0.2, 0.18), (200, -0.25, 2.42), WHITE, bevel=0.03)
box((10, 6, 0.2), (200, 3, 1.4), mat((0.55, 0.36, 0.2), 0.6), bevel=0)
box((10, 0.3, 5), (200, 4.5, 3), mat((1.0, 0.85, 0.6), 0.9), bevel=0)
granny = character((200, 1.2, 0.0), shirt=mat((0.95, 0.65, 0.75), 0.6), hat=None, hair="bun", glasses=True,
                   faces=("frown",), brows="angry")
Lw = bpy.data.lights.new("in", "POINT")
Lw.energy = 500
Lw.color = (1, 0.75, 0.45)
link(bpy.data.objects.new("in", Lw)).location = (199, 2.5, 4)
area((200, -6, 4), (math.radians(80), 0, 0), 200, (0.6, 0.7, 1.0), 6)

# ================================================================ timeline
# shots (start,end) — 30 fps
cam((0, 20), (2, -11, 2.2), (0, 0, 2.3), (1.2, -8.5, 2.3), (0, 0, 2.3), lens=28)                  # In this
cam((20, 38), (-11, -3.5, 0.8), (-4, 6, 3.5), (-10.4, -3.0, 1.0), (-4, 6, 3.7), lens=24)               # town
cam((38, 58), (61.2, 0.9, 4.6), (60, 2.7, 1.3), (61.0, 1.3, 4.2), (60, 2.7, 1.3), lens=30)      # everyone
cam((58, 68), (78.9, 1.4, 4.0), (80, 2.9, 1.3), (79.0, 1.6, 3.8), (80, 2.9, 1.3), lens=32)         # is
cam((68, 95), (100.2, 1.6, 2.6), (100, 3.1, 1.3), (100.15, 2.0, 2.35), (100, 3.15, 1.3), lens=35)  # sleeping
cam((95, 112), (0.8, -6.0, 2.0), (0, -1.5, 2.2), (0.6, -5.5, 2.1), (0, -1.5, 2.3), lens=35)       # except
cam((112, 135), (0.2, -4.1, 2.6), (0, -1.5, 2.45), (0.1, -3.3, 2.5), (0, -1.5, 2.45), lens=40)    # me
cam((135, 158), (137.6, -4.6, 0.7), (140.4, 0, 1.5), (138.0, -4.2, 0.75), (140.4, 0, 1.5), lens=22)  # KICKZ 1
cam((158, 180), (141.0, -7.5, 1.5), (141.5, 0, 1.1), (143.5, -7.5, 1.6), (145.5, 0, 1.1), lens=24)          # KICKZ 2
cam((180, 215), (147.0, -4.8, 1.0), (151, 0, 1.0), (147.6, -4.2, 1.0), (151.2, 0, 0.9), lens=26)  # KICKZ 3
cam((215, 262), (200, -4.5, 3.3), (200, 1.2, 3.2), (200, -3.4, 3.3), (200, 1.2, 3.3), lens=38)    # SHHH
cam((262, 310), (0.1, -3.6, 2.45), (0, -1.5, 2.45), (0.15, -3.9, 2.45), (0, -1.5, 2.45), lens=40) # oops

# hero A expressions
mA = heroA["mouth"]
visible(mA["smile"], [(0, 95)])
visible(mA["flat"], [(95, 135)])
visible(heroA["brows_angry"], [(95, 135)])
visible(mA["o"], [(262, 400)])
visible(heroA["brows_up"], [(262, 400)])
for objs in list(mA.values()) + [heroA["brows_angry"], heroA["brows_up"]]:
    for o in objs:
        const_interp(o)
# hero A head tilt on "me" + oops
h = heroA["head"]
key(h, "rotation_euler", 112, (0, 0, 0))
key(h, "rotation_euler", 120, (0, 0.12, 0))
key(h, "rotation_euler", 262, (0, 0, 0))
key(h, "rotation_euler", 275, (0.0, -0.15, 0.2))
key(heroA["armR"], "rotation_euler", 262, (0, 0, 0))
key(heroA["armR"], "rotation_euler", 275, (0, 0, 2.6))  # scratch head-ish
key(heroA["armR"], "rotation_euler", 275, (math.radians(-160), 0, math.radians(-20)))

# hero A idle bounce
for f in range(0, 140, 12):
    key(heroA["root"], "location", f, (0, -1.5, 0.0))
    key(heroA["root"], "location", f + 6, (0, -1.5, 0.05))

# kick animation (hero B faces +X; leg rotation about local X since root is rotated -90° about Z)
legR, legL = heroB["legR"], heroB["legL"]
# after rot_z=-90°, local -Y (front) points to +X; swinging forward = rotation about local X (negative)
key(legR, "rotation_euler", 135, (0, 0, 0))
key(legR, "rotation_euler", 155, (math.radians(55), 0, 0))
key(legR, "rotation_euler", 162, (math.radians(-80), 0, 0))
key(legR, "rotation_euler", 175, (math.radians(-30), 0, 0))
key(heroB["armL"], "rotation_euler", 135, (0, 0, 0))
key(heroB["armL"], "rotation_euler", 155, (math.radians(-45), 0, 0))
key(heroB["armL"], "rotation_euler", 162, (math.radians(50), 0, 0))
key(heroB["armR"], "rotation_euler", 155, (math.radians(30), 0, 0))
key(heroB["armR"], "rotation_euler", 162, (math.radians(-50), 0, 0))
key(heroB["root"], "location", 155, (140, 0, 0))
key(heroB["root"], "location", 162, (140.2, 0, 0.15))
key(heroB["root"], "location", 172, (140.3, 0, 0))
# ball flight
key(ballB, "location", 161, (140.75, 0, 0.33))
key(ballB, "location", 172, (145.5, 0, 1.6))
key(ballB, "location", 184, (151.3, 0, 1.3))
key(ballB, "location", 196, (151.2, 0, 0.33))
key(ballB, "rotation_euler", 161, (0, 0, 0))
key(ballB, "rotation_euler", 196, (0, 14, 3))
# net bulge
key(net, "location", 183, (151.6, 0, 1.2))
key(net, "location", 187, (152.1, 0, 1.2))
key(net, "location", 195, (151.6, 0, 1.2))
key(net, "scale", 183, (2.4, 4.4, 1))
key(net, "scale", 187, (2.4, 4.0, 1))
key(net, "scale", 195, (2.4, 4.4, 1))

# granny leans in angrily
gr = granny["root"]
key(gr, "location", 215, (200, 2.2, 0.85))
key(gr, "location", 222, (200, 0.9, 0.85))
key(granny["armR"], "rotation_euler", 215, (0, 0, 0))
key(granny["armR"], "rotation_euler", 224, (math.radians(-150), 0, math.radians(15)))
key(granny["head"], "rotation_euler", 226, (0, 0, 0))
key(granny["head"], "rotation_euler", 232, (0, 0.12, 0))
key(granny["head"], "rotation_euler", 238, (0, -0.12, 0))
key(granny["head"], "rotation_euler", 244, (0, 0.12, 0))
key(granny["head"], "rotation_euler", 250, (0, 0, 0))

# Zzz float
for zs, (a, b) in ((zB, (38, 58)), (zC, (58, 68)), (zD, (68, 95))):
    for i, z in enumerate(zs):
        base = Vector(z.location)
        key(z, "location", a, base)
        key(z, "location", b, base + Vector((0.15, 0, 0.5)))
        key(z, "rotation_euler", a, (math.radians(40), 0, -0.1))
        key(z, "rotation_euler", b, (math.radians(40), 0, 0.15))

# ---------------------------------------------------------------- render settings
S.render.engine = "CYCLES"
S.cycles.device = "CPU"
S.cycles.samples = SAMPLES
S.cycles.use_denoising = True
S.cycles.max_bounces = 4
S.render.use_persistent_data = True
S.render.resolution_x, S.render.resolution_y = RES
S.render.fps = 30
S.frame_start, S.frame_end = FSTART, FEND
S.view_settings.view_transform = "AgX"
S.view_settings.exposure = 0.35
try:
    S.view_settings.look = "AgX - Punchy"
except Exception:
    pass
S.render.image_settings.file_format = "PNG"
S.render.filepath = OUT
S.camera = CAMS[0]
if "--still" in sys.argv:
    for f in [int(x) for x in sys.argv[sys.argv.index("--still") + 1].split(",")]:
        S.frame_set(f)
        S.render.filepath = OUT + "still_%04d.png" % f
        bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
