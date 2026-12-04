"""'Der Fahrstuhl-Deal' Teil 1 – POV comic-style short. Blender (bpy) + Cycles + Freestyle outlines.
usage: python3 scene.py OUTPREFIX FSTART FEND RESX RESY SAMPLES [--still f1,f2,...]"""
import bpy, math, sys, os, random
from mathutils import Vector, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
FSTART, FEND = int(sys.argv[2]), int(sys.argv[3])
RES = (int(sys.argv[4]), int(sys.argv[5]))
SAMPLES = int(sys.argv[6])
TOON = "--toon" in sys.argv
FONT = os.path.join(HERE, "../fonts/Fredoka-Bold.ttf")
UI = os.path.join(HERE, "ui")

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
COL = S.collection

# ------------------------------------------------------------------ helpers
_mats = {}
def mat(rgb, emit=0.0, name=None):
    key = (tuple(round(c, 3) for c in rgb), emit)
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(name or "m%d" % len(_mats))
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = 1.0
    b.inputs["Specular IOR Level"].default_value = 0.0
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    _mats[key] = m
    return m

def img_mat(path, strength=1.0):
    m = bpy.data.materials.new(os.path.basename(path))
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(path)
    em.inputs["Strength"].default_value = strength
    nt.links.new(tex.outputs["Color"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return m

def link(o, parent=None):
    COL.objects.link(o)
    if parent:
        o.parent = parent
    return o

def box(dims, loc=(0, 0, 0), m=None, parent=None, bevel=0.0, rot=(0, 0, 0), name="box"):
    x, y, z = (d / 2 for d in dims)
    v = [(sx * x, sy * y, sz * z) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], f)
    o = bpy.data.objects.new(name, me)
    o.location, o.rotation_euler = loc, rot
    if m:
        me.materials.append(m)
    link(o, parent)
    if bevel:
        md = o.modifiers.new("bev", "BEVEL")
        md.width, md.segments, md.harden_normals = bevel, 3, True
        for p in me.polygons:
            p.use_smooth = True
    return o

def plane(w, h, loc, m, parent=None, rot=(0, 0, 0)):
    """Plane in local XY (normal +Z), UV 0..1."""
    me = bpy.data.meshes.new("pl")
    me.from_pydata([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[i].uv = c
    me.materials.append(m)
    o = bpy.data.objects.new("pl", me)
    o.location, o.rotation_euler = loc, rot
    return link(o, parent)

def sphere(r, loc=(0, 0, 0), m=None, parent=None, scale=(1, 1, 1), seg=28):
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
def text(body, size, loc, m, parent=None, rot=(math.pi / 2, 0, 0), extrude=0.0):
    global _font
    if _font is None:
        _font = bpy.data.fonts.load(FONT)
    cu = bpy.data.curves.new("t", "FONT")
    cu.body, cu.font, cu.size, cu.extrude = body, _font, size, extrude
    cu.align_x, cu.align_y = "CENTER", "CENTER"
    o = bpy.data.objects.new("t", cu)
    o.location, o.rotation_euler = loc, rot
    cu.materials.append(m)
    return link(o, parent)

def empty(loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    o = bpy.data.objects.new("e", None)
    o.location, o.rotation_euler = loc, rot
    return link(o, parent)

def fcurves(o):
    ad = o.animation_data
    if not ad or not ad.action:
        return []
    act = ad.action
    if hasattr(act, "fcurves"):
        return list(act.fcurves)
    out = []
    for layer in act.layers:
        for strip in layer.strips:
            for cb in strip.channelbags:
                out.extend(cb.fcurves)
    return out

def visible(objs, ranges):
    if not isinstance(objs, (list, tuple)):
        objs = [objs]
    for o in objs:
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=-1)
        for a, b in ranges:
            o.hide_render = False
            o.keyframe_insert("hide_render", frame=a)
            o.hide_render = True
            o.keyframe_insert("hide_render", frame=b)
        for fc in fcurves(o):
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT"

def key(o, path, frame, value):
    setattr(o, path, value)
    o.keyframe_insert(path, frame=frame)

def area(loc, rot, energy, color=(1, 1, 1), size=3):
    L = bpy.data.lights.new("a", "AREA")
    L.energy, L.color, L.size = energy, color, size
    o = bpy.data.objects.new("a", L)
    o.location, o.rotation_euler = loc, rot
    return link(o)

def point(loc, energy, color=(1, 1, 1), r=0.2):
    L = bpy.data.lights.new("p", "POINT")
    L.energy, L.color, L.shadow_soft_size = energy, color, r
    o = bpy.data.objects.new("p", L)
    o.location = loc
    return link(o)

def look(p, t):
    return (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler()

CAMS = []
def shot(start, keys, lens=24, sway=0.012, seed=0):
    """keys: list of (frame, pos, target). Adds a handheld sway."""
    c = bpy.data.cameras.new("c")
    c.lens, c.sensor_width = lens, 24
    c.clip_start = 0.02
    o = link(bpy.data.objects.new("c", c))
    rnd = random.Random(seed)
    keys = sorted(keys)
    for f, p, t in keys:
        o.location = p
        o.rotation_euler = look(p, t)
        o.keyframe_insert("location", frame=f)
        o.keyframe_insert("rotation_euler", frame=f)
    # sway: add small offsets between keys
    f0, f1 = keys[0][0], keys[-1][0]
    for f in range(f0 + 7, f1 - 3, 9):
        S.frame_set(f)
        e = o.matrix_world.to_euler()
        # evaluate interpolated pose then nudge
        loc = o.matrix_world.translation.copy()
        o.location = loc
        o.rotation_euler = Euler((e.x + rnd.uniform(-sway, sway), e.y + rnd.uniform(-sway, sway) * 0.5,
                                  e.z + rnd.uniform(-sway, sway)))
        o.keyframe_insert("location", frame=f)
        o.keyframe_insert("rotation_euler", frame=f)
    m = S.timeline_markers.new("m%d" % start, frame=start)
    m.camera = o
    CAMS.append(o)
    return o

# ------------------------------------------------------------------ palette
SKIN_A = mat((0.93, 0.7, 0.55))
SKIN_B = mat((0.45, 0.28, 0.18))
SKIN_C = mat((0.78, 0.55, 0.38))
BLACK = mat((0.015, 0.015, 0.02))
WHITE = mat((0.95, 0.95, 0.92))
HOOD = mat((0.42, 0.44, 0.46))
HOOD_NUM = mat((0.95, 0.95, 0.95))

# ------------------------------------------------------------------ person (seated, faces +Y)
def person(loc, rot_z=0.0, skin=SKIN_A, hair=(0.08, 0.05, 0.03), number="000", face="neutral", hair_style="short", shirt=None, num_mat=None):
    SH = shirt or HOOD
    NM = num_mat or HOOD_NUM
    R = empty(loc, (0, 0, rot_z))
    # torso (hoodie) – slightly tapered via bevel
    box((0.44, 0.26, 0.56), (0, 0, 0.78), SH, R, bevel=0.08)
    box((0.12, 0.22, 0.5), (-0.27, 0.02, 0.8), SH, R, bevel=0.05, rot=(0.25, 0, -0.08))
    box((0.12, 0.22, 0.5), (0.27, 0.02, 0.8), SH, R, bevel=0.05, rot=(0.25, 0, 0.08))
    box((0.3, 0.1, 0.08), (0, -0.06, 1.08), SH, R, bevel=0.03)  # hood
    # legs (seated, forward)
    _legs = []
    for sx in (-1, 1):
        _legs.append(box((0.16, 0.48, 0.16), (sx * 0.11, 0.2, 0.52), mat((0.15, 0.16, 0.2)), R, bevel=0.04))
        _legs.append(box((0.15, 0.16, 0.5), (sx * 0.11, 0.42, 0.25), mat((0.15, 0.16, 0.2)), R, bevel=0.04))
    text(number, 0.12, (0, -0.137, 0.95), NM, R, rot=(math.pi / 2, 0, 0))
    text(number, 0.07, (-0.12, 0.137, 0.96), NM, R, rot=(math.pi / 2, 0, math.pi))
    H = empty((0, 0, 1.24), parent=R)
    cyl(0.05, 0.12, (0, 0, -0.12), skin, H)
    sphere(0.15, (0, 0, 0.02), skin, H, scale=(0.95, 0.95, 1.12))
    # ears
    for sx in (-1, 1):
        sphere(0.035, (sx * 0.145, 0, 0.0), skin, H, scale=(0.6, 1, 1.2))
    # hair
    hm = mat(hair)
    if hair_style == "short":
        sphere(0.155, (0, -0.012, 0.05), hm, H, scale=(1.0, 1.0, 1.0)).scale = (0.98, 1.0, 0.95)
    elif hair_style == "bun":
        sphere(0.157, (0, -0.012, 0.045), hm, H)
        sphere(0.07, (0, -0.11, 0.12), hm, H)
    elif hair_style == "cap":
        sphere(0.158, (0, 0, 0.06), mat((0.2, 0.3, 0.6)), H)
    # face on +Y side
    P = {"root": R, "head": H, "legs": _legs}
    fy = 0.145
    eyes = []
    for sx in (-1, 1):
        eyes.append(sphere(0.042, (sx * 0.055, fy - 0.01, 0.04), WHITE, H, scale=(1, 0.5, 1.15)))
        eyes.append(sphere(0.016, (sx * 0.05, fy + 0.008, 0.035), BLACK, H, scale=(1, 0.5, 1.2)))
    P["eyes"] = eyes
    mouths = {
        "neutral": [box((0.05, 0.01, 0.008), (0, fy - 0.004, -0.07), BLACK, H)],
        "open": [sphere(0.022, (0, fy - 0.012, -0.075), BLACK, H, scale=(1, 0.4, 1.3))],
        "talk": [sphere(0.02, (0, fy - 0.012, -0.072), BLACK, H, scale=(1.3, 0.4, 0.7))],
    }
    P["mouth"] = mouths
    for k, objs in mouths.items():
        if k != face:
            for o in objs:
                o.hide_render = True
    # pointing head forward is +Y because sphere objects placed at +Y
    return P

def desk(x, y, card=None):
    wood = mat((0.62, 0.45, 0.28))
    metal = mat((0.25, 0.27, 0.3))
    box((0.8, 0.55, 0.04), (x, y, 0.74), wood, bevel=0.01)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.035, 0.035, 0.72), (x + sx * 0.36, y + sy * 0.23, 0.36), metal)
    # chair behind desk (towards -Y)
    cy = y - 0.6
    box((0.44, 0.42, 0.04), (x, cy, 0.45), mat((0.25, 0.32, 0.55)), bevel=0.01)
    box((0.44, 0.04, 0.26), (x, cy - 0.21, 0.62), mat((0.25, 0.32, 0.55)), bevel=0.01)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.03, 0.03, 0.45), (x + sx * 0.19, cy + sy * 0.18, 0.22), metal)
    if card:
        box((0.2, 0.12, 0.005), (x, y + 0.08, 0.765), WHITE)
        text(card, 0.07, (x, y + 0.08, 0.769), BLACK, rot=(0, 0, 0))

W = bpy.data.worlds.new("w")
S.world = W
W.use_nodes = True
W.node_tree.nodes["Background"].inputs["Color"].default_value = (0.01, 0.012, 0.02, 1)
W.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0


# ====================================================================== POV: Du wachst als Ronaldo auf
import json
FPS = 24
F = lambda t: int(round(t * FPS))
END = 99999
TL = json.load(open(os.path.join(HERE, "messi_timeline.json")))   # shot start times (s)
T = lambda k: TL[k]

TAN = mat((0.72, 0.5, 0.36))
JERSEY = mat((0.55, 0.76, 0.96))
STRIPE = mat((0.97, 0.97, 0.97))
NAVY = mat((0.08, 0.12, 0.3))
BEARD = mat((0.16, 0.1, 0.06))
RED7 = mat((0.85, 0.12, 0.12))
GOLD = mat((1.0, 0.78, 0.2), emit=0.6)
BLUE_SH = mat((0.2, 0.35, 0.75))
KEEPER = mat((0.15, 0.75, 0.35))

def stand(p):
    """person() is seated – swap in straight standing legs."""
    for o in p["legs"]:
        o.hide_render = True
    for sx in (-1, 1):
        box((0.16, 0.16, 0.92), (sx * 0.11, 0, 0.06), mat((0.12, 0.12, 0.14)), p["root"], bevel=0.04)
    return p

def yaw_cam(keys, lens=24, name="c"):
    c = bpy.data.cameras.new(name); c.lens, c.sensor_width, c.clip_start = lens, 24, 0.02
    o = link(bpy.data.objects.new(name, c))
    prev = None
    for f, p, t in keys:
        e = look(p, t)
        if prev is not None:
            e.make_compatible(prev)
        prev = e
        o.location, o.rotation_euler = p, e
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
    S.timeline_markers.new(name, frame=keys[0][0]).camera = o
    CAMS.append(o)
    return o

# ------------------------------------------------------------------ SET A: luxury villa (x=0)
FLOOR = mat((0.85, 0.82, 0.76)); WALLW = mat((0.92, 0.9, 0.86)); DARKW = mat((0.25, 0.22, 0.2))
box((14, 14, 0.1), (0, 0, -0.05), FLOOR)
box((14, 0.1, 4.5), (0, 5, 2.25), WALLW)
box((0.1, 14, 4.5), (-5, 0, 2.25), WALLW)
box((0.1, 14, 4.5), (5, 0, 2.25), WALLW)
box((14, 0.1, 4.5), (0, -4, 2.25), WALLW)
box((14, 14, 0.1), (0, 0, 4.5), mat((0.95, 0.94, 0.9)))
# huge panorama window with sky + skyline
box((6, 0.05, 3), (1.5, 4.94, 2.2), mat((0.45, 0.7, 1.0), emit=0.9))
for i in range(9):
    h = 0.6 + (i * 37 % 10) / 10 * 1.4
    box((0.45, 0.04, h), (-1.0 + i * 0.6, 4.9, 0.7 + h / 2), mat((0.35, 0.45, 0.6), emit=0.8))
for x in (-1.5, 1.5, 4.5):
    box((0.08, 0.08, 3.1), (x, 4.9, 2.2), GOLD)
area((1.5, 3.5, 3.5), (math.radians(60), 0, 0), 90, (1, 0.95, 0.85), 6)
area((-2, -2, 4.2), (0, 0, 0), 70, (1, 0.95, 0.9), 5)
# giant bed (camera starts in it)
box((3.6, 3.4, 0.55), (0, -1.0, 0.28), mat((0.18, 0.16, 0.15)), bevel=0.05)
box((3.4, 3.2, 0.35), (0, -1.0, 0.72), mat((0.97, 0.97, 0.97)), bevel=0.12)
box((3.6, 0.25, 1.8), (0, -2.75, 1.0), GOLD, bevel=0.06)
for sx in (-0.8, 0.8):
    box((1.2, 0.6, 0.3), (sx, -2.2, 1.0), mat((1, 1, 1)), bevel=0.12)
# chandelier
cyl(0.03, 0.8, (0, 0, 4.1), GOLD)
for k in range(8):
    a = k / 8 * math.tau
    sphere(0.09, (math.cos(a) * 0.5, math.sin(a) * 0.5, 3.6), mat((1, 0.95, 0.8), emit=3), seg=12)
# mirror on the left wall (reflection = the star)
box((0.08, 1.6, 2.6), (-4.93, 1.2, 1.6), GOLD, bevel=0.02)
box((0.05, 1.4, 2.4), (-4.9, 1.2, 1.6), mat((0.75, 0.82, 0.88)))
STAR = stand(person((-4.4, 1.2, 0.3), -math.pi / 2, SKIN_A, (0.16, 0.1, 0.06), "", "open", "short",
                    shirt=JERSEY, num_mat=NAVY))
STAR["root"].scale = (0.9, 0.9, 0.9)
for sx in (-0.13, 0.0, 0.13):
    box((0.06, 0.02, 0.52), (sx, 0.135, 0.78), STRIPE, STAR["root"])
text("10", 0.2, (0, 0.15, 0.85), NAVY, STAR["root"], rot=(math.pi / 2, 0, math.pi))
box((0.2, 0.03, 0.05), (0, 0.138, -0.13), BEARD, STAR["head"], bevel=0.015)
box((0.05, 0.03, 0.09), (-0.09, 0.13, -0.08), BEARD, STAR["head"], bevel=0.015)
box((0.05, 0.03, 0.09), (0.09, 0.13, -0.08), BEARD, STAR["head"], bevel=0.015)
# styled hair spike on top

area((-3.2, 1.2, 2.2), (0, math.radians(-90), 0), 40, (1, 1, 1), 1.5)
# closet wall (right side): jerseys + gold balls + trophies
for i in range(6):
    y = -1.6 + i * 0.75
    box((0.08, 0.06, 0.06), (4.6, y, 2.25), GOLD)
    box((0.06, 0.55, 0.7), (4.65, y, 1.8), JERSEY, bevel=0.05)
    for st_y in (-0.15, 0.15):
        box((0.02, 0.07, 0.68), (4.615, y + st_y, 1.8), STRIPE)
    text("10", 0.26, (4.6, y, 1.85), NAVY, rot=(math.pi / 2, 0, -math.pi / 2))
box((0.5, 5, 0.06), (4.7, 0.3, 2.9), mat((0.3, 0.2, 0.12)))
for i in range(8):
    y = -1.8 + i * 0.6
    sphere(0.15, (4.7, y, 3.11), GOLD, seg=20)
    cyl(0.06, 0.14, (4.7, y, 2.98), GOLD)
box((0.5, 5, 0.06), (4.7, 0.3, 1.0), mat((0.3, 0.2, 0.12)))
for i in range(4):
    y = -1.2 + i * 1.2
    cyl(0.12, 0.35, (4.7, y, 1.2), GOLD)
    sphere(0.14, (4.7, y, 1.45), GOLD, scale=(1, 1, 0.6))
point((3.8, 0.3, 2.5), 30, (1, 0.9, 0.7), r=0.5)
# door + assistant
box((1.1, 0.06, 2.3), (2.5, -3.94, 1.15), mat((0.35, 0.22, 0.14)), bevel=0.02)
ASSI = stand(person((2.5, -3.3, 0.4), 0, SKIN_A, (0.35, 0.2, 0.08), "", "talk", "short", shirt=BLUE_SH))
box((0.3, 0.02, 0.22), (0.25, 0.25, 0.95), mat((0.1, 0.1, 0.12)), ASSI["root"], rot=(0.6, 0, 0))  # tablet
visible(ASSI["mouth"]["talk"], [(F(T("s6")) + k * 6, F(T("s6")) + k * 6 + 3) for k in range(25)])
visible(ASSI["mouth"]["neutral"], [(0, F(T("s6")))] + [(F(T("s6")) + k * 6 + 3, F(T("s6")) + k * 6 + 6) for k in range(25)])

# camera rigs ---------------------------------------------------------------
# S1 wake up in bed: look at ceiling, then sit up
yaw_cam([(F(0.0), (0, -1.6, 1.15), (0, -1.2, 4.5)), (F(1.6), (0, -1.6, 1.15), (0.2, 0.5, 4.2)),
         (F(2.8), (0, -1.4, 1.6), (0.5, 4.9, 1.8)), (F(T("s2")), (0.1, -1.3, 1.65), (1.0, 4.9, 1.7))], 20, "s1")
# S2 arms (big tanned forearms in front of camera)
c2 = yaw_cam([(F(T("s2")), (0.3, -0.8, 1.7), (0.3, 0.2, 0.9)), (F(T("s3")), (0.3, -0.8, 1.7), (0.35, 0.25, 0.9))], 22, "s2")
box((0.09, 0.36, 0.09), (0.1, -0.17, -0.36), SKIN_A, c2, bevel=0.035, rot=(math.radians(-60), 0, 0.5))
sphere(0.06, (0.03, -0.12, -0.24), SKIN_A, c2, scale=(1, 0.8, 1.1))
for k in range(7):
    sphere(0.03, (-0.09 + k * 0.03, -0.115 - (k % 2) * 0.01, -0.22), BEARD, c2)
# S3 mirror
yaw_cam([(F(T("s3")), (-2.0, 1.2, 1.65), (-4.9, 1.2, 1.5)), (F(T("s4")), (-3.0, 1.2, 1.62), (-4.9, 1.2, 1.55))], 30, "s3")
# S4 phone
c4 = yaw_cam([(F(T("s4")), (-1.0, 0.0, 1.6), (-1.0, 2.0, 0.9)), (F(T("s5")), (-1.0, 0.05, 1.6), (-1.0, 2.0, 0.92))], 24, "s4")
PH = empty((0.0, -0.045, -0.29), (math.radians(-8), 0, 0), parent=c4)
box((0.078, 0.162, 0.009), (0, 0, 0), mat((0.05, 0.05, 0.06)), PH, bevel=0.006)
plane(0.071, 0.153, (0, 0, 0.0047), img_mat(os.path.join(UI, "m_phone.png"), 1.3), PH)
for sx in (-1, 1):
    box((0.034, 0.1, 0.034), (sx * 0.05, -0.06, -0.29), TAN, c4, bevel=0.012, rot=(math.radians(-8), 0, 0))
    box((0.065, 0.2, 0.065), (sx * 0.07, -0.2, -0.3), JERSEY, c4, bevel=0.02, rot=(math.radians(-25), 0, sx * -0.15))
point((0, -0.12, -0.12), 1.2, (1.0, 0.85, 0.75)).parent = c4
# S5 closet pan
yaw_cam([(F(T("s5")), (2.6, -1.8, 1.7), (4.7, -1.4, 1.8)), (F(T("s6")), (2.6, 1.6, 1.8), (4.7, 2.0, 2.4))], 26, "s5")
# S6 assistant at the door
yaw_cam([(F(T("s6")), (1.6, -0.8, 1.65), (2.5, -3.3, 1.5)), (F(T("s7")), (1.9, -1.4, 1.65), (2.5, -3.3, 1.55))], 30, "s6")
# hide camera props outside their shots
visible([o for o in c2.children_recursive if o.type == "MESH"], [(F(T("s2")), F(T("s3")))])
visible([o for o in c4.children_recursive if o.type == "MESH"], [(F(T("s4")), F(T("s5")))])

# ------------------------------------------------------------------ SET B: stadium tunnel (x=60)
XT = 60
CON = mat((0.45, 0.46, 0.5))
box((3, 20, 0.1), (XT, 8, -0.05), mat((0.3, 0.3, 0.32)))
box((0.1, 20, 3), (XT - 1.5, 8, 1.5), CON)
box((0.1, 20, 3), (XT + 1.5, 8, 1.5), CON)
box((3, 20, 0.1), (XT, 8, 3.0), CON)
box((3, 0.1, 3), (XT, 18, 1.5), mat((1, 1, 1), emit=12))       # blinding stadium light at the end
for y in range(0, 16, 3):
    box((0.4, 1.2, 0.05), (XT, y, 2.94), mat((1, 1, 0.95), emit=3))
area((XT, 6, 2.8), (0, 0, 0), 300, (1, 1, 1), 3)
yaw_cam([(F(T("s7")), (XT, 0.0, 1.65), (XT, 18, 1.5)), (F(T("s8")), (XT, 6.0, 1.65), (XT, 18, 1.5))], 24, "s7")

# ------------------------------------------------------------------ SET C: stadium + penalty (x=120)
XS = 120
for i in range(16):
    box((40, 2.5, 0.1), (XS, -10 + i * 2.5, -0.05), mat((0.18, 0.55, 0.2) if i % 2 else (0.22, 0.62, 0.24)))
LINE = mat((1, 1, 1), emit=0.5)
box((16.5, 0.08, 0.02), (XS, 12, 0.01), LINE)
box((16.5, 0.08, 0.02), (XS, 1.0, 0.01), LINE)
box((0.08, 11, 0.02), (XS - 8.25, 6.5, 0.01), LINE)
box((0.08, 11, 0.02), (XS + 8.25, 6.5, 0.01), LINE)
cyl(0.12, 0.01, (XS, 1.0 + 0.0, 0.01), LINE)          # penalty spot
# goal at y=12
GW = mat((0.97, 0.97, 0.97))
for gx in (-3.66, 3.66):
    cyl(0.07, 2.44, (XS + gx, 12, 1.22), GW)
cyl(0.07, 7.4, (XS, 12, 2.44), GW, rot=(0, math.pi / 2, 0))
bpy.ops.mesh.primitive_grid_add(x_subdivisions=30, y_subdivisions=12, size=1, location=(XS, 13.2, 1.22),
                                rotation=(math.pi / 2, 0, 0))
net = bpy.context.active_object
net.scale = (7.4, 2.44, 1)
net.modifiers.new("wf", "WIREFRAME").thickness = 0.012
net.data.materials.append(GW)
KP = stand(person((XS, 12.0, 0.4), math.pi, SKIN_B, (0.02, 0.02, 0.02), "1", "neutral", "short", shirt=KEEPER))
for k in range(12):
    key(KP["root"], "location", F(T("s8")) + k * 10, (XS + (0.25 if k % 2 else -0.25), 12.0, 0.4))
# ball on the spot
BALL_M = bpy.data.materials.new("ball"); BALL_M.use_nodes = True
nt = BALL_M.node_tree; bsdf = nt.nodes["Principled BSDF"]
vor = nt.nodes.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 2.6
ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation = "CONSTANT"
ramp.color_ramp.elements[0].position = 0.18; ramp.color_ramp.elements[0].color = (0.02, 0.02, 0.02, 1)
ramp.color_ramp.elements[1].position = 0.2; ramp.color_ramp.elements[1].color = (0.95, 0.95, 0.95, 1)
tc = nt.nodes.new("ShaderNodeTexCoord")
nt.links.new(tc.outputs["Object"], vor.inputs["Vector"]); nt.links.new(vor.outputs["Distance"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
sphere(0.11, (XS, -6.0, 0.11), BALL_M, seg=32)
WALLSH = mat((0.85, 0.15, 0.15))
for k, wx in enumerate((-0.9, -0.3, 0.3, 0.9)):
    stand(person((XS + wx, 3.2, 0.4), math.pi, [SKIN_A, SKIN_B, SKIN_C][k % 3], (0.05, 0.03, 0.02), str(4 + k), "neutral",
                 "short", shirt=WALLSH, num_mat=STRIPE))
# stands with crowd
random.seed(3)
CROWD_COLS = [(0.9, 0.15, 0.15), (0.95, 0.95, 0.95), (0.2, 0.4, 0.9), (0.95, 0.8, 0.2), (0.15, 0.15, 0.18)]
crowd_mats = [mat(c) for c in CROWD_COLS]
for row in range(9):
    y = 17 + row * 1.0; z = 0.8 + row * 0.75
    box((44, 1.0, 0.75), (XS, y, z - 0.37), mat((0.3, 0.3, 0.34)))
    for k in range(44):
        sphere(0.22, (XS - 21.5 + k + random.uniform(-0.2, 0.2), y - 0.1, z + 0.25), random.choice(crowd_mats), seg=8)
# floodlights + light
for fx in (-16, 16):
    box((3, 0.3, 1.2), (XS + fx, 28, 12), mat((1, 1, 0.95), emit=15))
area((XS, 4, 14), (0, 0, 0), 4000, (1, 1, 0.97), 20)
W.node_tree.nodes["Background"].inputs["Color"].default_value = (0.02, 0.03, 0.08, 1)
# own boots (POV look-down)
yaw_cam([(F(T("s8")), (XS + 1.0, -10.0, 1.9), (XS, 12, 1.2)), (F(T("s9")), (XS + 0.6, -9.2, 1.9), (XS, 12, 1.2))], 20, "s8")
c9 = yaw_cam([(F(T("s9")), (XS, -7.0, 1.55), (XS, -6.05, 0.0)), (F(T("s9") + 2.0), (XS, -6.95, 1.55), (XS, -3.5, 0.4)),
              (F(T("end")), (XS, -6.6, 1.45), (XS, 12, 1.4))], 24, "s9")
for sx in (-1, 1):
    box((0.12, 0.3, 0.1), (sx * 0.14, -0.55, -1.0), mat((0.08, 0.08, 0.08)), c9, bevel=0.03, rot=(math.radians(-55), 0, 0))
visible([o for o in c9.children_recursive if o.type == "MESH"], [(F(T("s9")), END)])

if "--set" in sys.argv:
    cx = float(sys.argv[sys.argv.index("--set") + 1])
    bpy.context.view_layer.update()
    for o in list(S.objects):
        top = o
        while top.parent:
            top = top.parent
        if top.type == "CAMERA":
            continue
        if abs(o.matrix_world.translation.x - cx) > 15:
            bpy.data.objects.remove(o, do_unlink=True)
HULL = "--hull" in sys.argv
if HULL:
    om = bpy.data.materials.new("outline")
    om.use_nodes = True
    nt = om.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    o_out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (0.01, 0.01, 0.015, 1)
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    lp = nt.nodes.new("ShaderNodeLightPath")
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    nt.links.new(geo.outputs["Backfacing"], mul.inputs[0])
    nt.links.new(lp.outputs["Is Camera Ray"], mul.inputs[1])
    nt.links.new(mul.outputs[0], mix.inputs["Fac"])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], o_out.inputs["Surface"])
    for o in list(S.objects):
        if o.type != "MESH" or not o.data.materials or o.name.startswith("pl"):
            continue
        sc = max(o.matrix_world.to_scale())
        dims = o.dimensions
        thick = (1.5 if TOON else 1.0) * min(0.011, 0.07 * max(min(dims.x, dims.y, dims.z), 0.01) + 0.002)
        h = o.copy()
        COL.objects.link(h)
        for slot in h.material_slots:
            slot.link = "OBJECT"
            slot.material = om
        dm = h.modifiers.new("hull", "DISPLACE")
        dm.strength = thick / max(sc, 1e-3)
        dm.mid_level = 0.0
        dm.direction = "NORMAL"
# ---- TOON / cel shading (clean look like the references): flat colors, 2 tones, no light noise
TOON = "--toon" in sys.argv
if TOON:
    LDIR = Vector((-0.35, -0.55, 0.76)).normalized()
    for m in list(bpy.data.materials):
        if not m.use_nodes or "Principled BSDF" not in m.node_tree.nodes:
            continue
        nt = m.node_tree
        b = nt.nodes["Principled BSDF"]
        bc = b.inputs["Base Color"]
        src = bc.links[0].from_socket if bc.is_linked else None
        col = tuple(bc.default_value)
        estr = b.inputs["Emission Strength"].default_value
        out = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
        em = nt.nodes.new("ShaderNodeEmission")
        if estr > 0:
            em.inputs["Strength"].default_value = max(1.0, estr * 0.5)
            if src: nt.links.new(src, em.inputs["Color"])
            else: em.inputs["Color"].default_value = col
        else:
            geo = nt.nodes.new("ShaderNodeNewGeometry")
            dot = nt.nodes.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"
            dot.inputs[1].default_value = LDIR
            nt.links.new(geo.outputs["Normal"], dot.inputs[0])
            ramp = nt.nodes.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
            cr.interpolation = "CONSTANT"
            cr.elements[0].position = 0.0; cr.elements[0].color = (0.5, 0.5, 0.58, 1)
            cr.elements[1].position = 0.32; cr.elements[1].color = (1, 1, 1, 1)
            madd = nt.nodes.new("ShaderNodeMath"); madd.operation = "MULTIPLY_ADD"
            madd.inputs[1].default_value = 0.5; madd.inputs[2].default_value = 0.5
            nt.links.new(dot.outputs["Value"], madd.inputs[0])
            nt.links.new(madd.outputs[0], ramp.inputs["Fac"])
            mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
            mix.inputs["Factor"].default_value = 1.0
            if src: nt.links.new(src, mix.inputs[6])
            else: mix.inputs[6].default_value = col
            nt.links.new(ramp.outputs["Color"], mix.inputs[7])
            gam = nt.nodes.new("ShaderNodeGamma"); gam.inputs["Gamma"].default_value = 1.45
            nt.links.new(mix.outputs[2], gam.inputs["Color"])
            nt.links.new(gam.outputs[0], em.inputs["Color"])
        nt.links.new(em.outputs[0], out.inputs["Surface"])
    S.world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.035, 0.05, 0.16, 1)
    S.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
S.render.engine = "CYCLES"
S.cycles.device = "CPU"
S.cycles.samples = SAMPLES
S.cycles.use_denoising = not TOON
S.cycles.max_bounces = 2
S.cycles.diffuse_bounces = 1
S.cycles.glossy_bounces = 0
S.cycles.caustics_reflective = False
S.cycles.caustics_refractive = False
S.cycles.transparent_max_bounces = 8
S.render.use_persistent_data = True
S.render.resolution_x, S.render.resolution_y = RES
S.render.fps = 24
S.frame_start, S.frame_end = FSTART, FEND
if "--step" in sys.argv:
    S.frame_step = int(sys.argv[sys.argv.index("--step") + 1])
S.view_settings.view_transform = "Standard"
S.render.use_freestyle = not HULL
S.render.line_thickness_mode = "ABSOLUTE"
S.render.line_thickness = 1.4 * RES[0] / 540
ls = S.view_layers[0].freestyle_settings.linesets[0]
ls.select_by_visibility = True
ls.select_silhouette = True
ls.select_border = True
ls.select_crease = True
S.view_layers[0].freestyle_settings.crease_angle = math.radians(140)
if ls.linestyle is None:
    ls.linestyle = bpy.data.linestyles.new("ink")
ls.linestyle.color = (0.02, 0.02, 0.03)
S.render.image_settings.file_format = "PNG"
S.camera = CAMS[0]
if "--still" in sys.argv:
    for f in [int(x) for x in sys.argv[sys.argv.index("--still") + 1].split(",")]:
        S.frame_set(f)
        S.render.filepath = OUT + "still_%04d.png" % f
        bpy.ops.render.render(write_still=True)
else:
    S.render.filepath = OUT
    bpy.ops.render.render(animation=True)
