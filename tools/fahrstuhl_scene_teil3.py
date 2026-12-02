"""'Der Fahrstuhl-Deal' Teil 1 – POV comic-style short. Blender (bpy) + Cycles + Freestyle outlines.
usage: python3 scene.py OUTPREFIX FSTART FEND RESX RESY SAMPLES [--still f1,f2,...]"""
import bpy, math, sys, os, random
from mathutils import Vector, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
FSTART, FEND = int(sys.argv[2]), int(sys.argv[3])
RES = (int(sys.argv[4]), int(sys.argv[5]))
SAMPLES = int(sys.argv[6])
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
def person(loc, rot_z=0.0, skin=SKIN_A, hair=(0.08, 0.05, 0.03), number="000", face="neutral", hair_style="short"):
    R = empty(loc, (0, 0, rot_z))
    # torso (hoodie) – slightly tapered via bevel
    box((0.44, 0.26, 0.56), (0, 0, 0.78), HOOD, R, bevel=0.08)
    box((0.12, 0.22, 0.5), (-0.27, 0.02, 0.8), HOOD, R, bevel=0.05, rot=(0.25, 0, -0.08))
    box((0.12, 0.22, 0.5), (0.27, 0.02, 0.8), HOOD, R, bevel=0.05, rot=(0.25, 0, 0.08))
    box((0.3, 0.1, 0.08), (0, -0.06, 1.08), HOOD, R, bevel=0.03)  # hood
    # legs (seated, forward)
    _legs = []
    for sx in (-1, 1):
        _legs.append(box((0.16, 0.48, 0.16), (sx * 0.11, 0.2, 0.52), mat((0.15, 0.16, 0.2)), R, bevel=0.04))
        _legs.append(box((0.15, 0.16, 0.5), (sx * 0.11, 0.42, 0.25), mat((0.15, 0.16, 0.2)), R, bevel=0.04))
    text(number, 0.12, (0, -0.137, 0.95), HOOD_NUM, R, rot=(math.pi / 2, 0, 0))
    text(number, 0.07, (-0.12, 0.137, 0.96), HOOD_NUM, R, rot=(math.pi / 2, 0, math.pi))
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

FPS = 24
F = lambda t: int(round(t * FPS))
END = 99999
# ================================================================== SET 3: classroom (x=80)
X3 = 80
WALL3 = mat((0.55, 0.62, 0.55))
box((10, 12, 0.1), (X3, 2, -0.05), mat((0.42, 0.4, 0.38)))
box((10, 0.1, 3.4), (X3, 6.2, 1.7), WALL3)
# back wall with a door opening (Teil 2)
box((4.5, 0.1, 3.4), (X3 - 2.75, -2.8, 1.7), WALL3)
box((4.5, 0.1, 3.4), (X3 + 2.75, -2.8, 1.7), WALL3)
box((1.0, 0.1, 1.3), (X3, -2.8, 2.75), WALL3)
box((0.1, 12, 3.4), (X3 - 4.2, 2, 1.7), WALL3)
box((0.1, 12, 3.4), (X3 + 4.2, 2, 1.7), WALL3)
box((10, 12, 0.1), (X3, 2, 3.4), mat((0.85, 0.85, 0.82)))
for lx in (-1.6, 1.6):
    for ly in (0, 3.0):
        box((0.25, 1.4, 0.04), (X3 + lx, ly, 3.33), mat((1, 1, 0.95), emit=1.5))
area((X3, 1.5, 3.2), (0, 0, 0), 160, (0.95, 1, 0.95), 6)
# windows (blacked out) on right wall
for wy in (0.5, 2.5, 4.5):
    box((0.05, 1.3, 1.3), (X3 + 4.14, wy, 1.8), mat((0.05, 0.05, 0.05)))
# front screen
box((3.0, 0.08, 1.5), (X3, 6.12, 2.5), BLACK)
s_title = text("SPIEL 1", 0.42, (X3, 6.07, 2.78), mat((1, 0.15, 0.1), emit=3), rot=(math.pi / 2, 0, 0))
s_rule = text("Wer zuerst spricht,\nverliert.", 0.2, (X3, 6.07, 2.25), mat((1, 1, 1), emit=2.5), rot=(math.pi / 2, 0, 0))
visible(s_title, [(0, F(3.8)), (F(17.4), END)])
visible(s_rule, [(0, F(3.8))])
# camera on wall corner (creepy)
box((0.15, 0.25, 0.12), (X3 + 3.9, 5.9, 3.1), BLACK, rot=(0.4, 0, 0.6))
sphere(0.025, (X3 + 3.85, 5.78, 3.06), mat((1, 0, 0), emit=8))

# desks: 4 rows x 5 cols; our desk at back row centre (x=X3, y=-0.8)
random.seed(7)
skins = [SKIN_A, SKIN_B, SKIN_C]
hairs = [(0.08, 0.05, 0.03), (0.35, 0.2, 0.08), (0.02, 0.02, 0.02), (0.6, 0.45, 0.2)]
styles = ["short", "bun", "short", "cap"]
nums = iter(["014", "022", "007", "019", "003", "026", "011", "030", "002", "017", "009", "024", "005", "028",
             "016", "021", "001", "013", "025", "008"])
cols = [-2.4, -1.2, 0.0, 1.2, 2.4]
rows = [-0.8, 0.6, 2.0, 3.4]
for ry in rows:
    for cx in cols:
        x, y = X3 + cx, ry
        me = (cx == 0.0 and ry == -0.8)
        neighbour = (cx == 1.2 and ry == -0.8)
        desk(x, y, card="031" if me else None)
        if me or neighbour or (cx == 0.0 and ry == 0.6):
            continue
        _a = (random.choice(skins), random.choice(hairs), next(nums))
        _st = random.choice(styles)
        _p = person((x, y - 0.6, 0), 0, _a[0], _a[1], _a[2], "neutral", _st)
        if _a[2] == "017":
            P017 = _p
            A017 = (_a, _st)
DESK_HANDS = []
# our own hands on desk (POV)
for sx in (-1, 1):
    DESK_HANDS.append(box((0.09, 0.2, 0.06), (X3 + sx * 0.16, -0.98, 0.8), SKIN_A, bevel=0.025, rot=(0, 0, sx * 0.3)))
    DESK_HANDS.append(box((0.13, 0.35, 0.12), (X3 + sx * 0.24, -1.22, 0.82), HOOD, bevel=0.04, rot=(0.2, 0, sx * 0.3)))



# ================================================================== TEIL 3
NBX, NBY = X3 + 1.2, -1.4
box((0.5, 0.1, 0.42), (NBX, NBY - 0.2, 0.78), HOOD, bevel=0.05, rot=(0.15, 0, 0))
box((0.46, 0.08, 0.3), (NBX, NBY - 0.12, 0.62), HOOD, bevel=0.04, rot=(-0.4, 0, 0))
text("029", 0.11, (NBX, NBY - 0.145, 0.8), HOOD_NUM, rot=(math.pi / 2 - 0.15, 0, math.pi))
RED_E = mat((1, 0.15, 0.1), emit=3)
WHT_E = mat((1, 1, 1), emit=2.5)
visible(s_title, [(0, END)])
cd = [("08:41", 0.0, 7.4)] + [("00:%02d" % (10 - k), 7.4 + k * 0.8, 7.4 + (k + 1) * 0.8) for k in range(10)]
cd[-3] = ("00:03", 15.4, 17.0); cd[-2] = ("00:02", 17.0, 17.8); cd = cd[:-1]
for i, (lbl, a, b) in enumerate(cd):
    if i >= 8:
        break
    t = text(lbl, 0.42, (X3, 6.07, 2.2), RED_E if a >= 7.4 else WHT_E, rot=(math.pi / 2, 0, 0))
    visible(t, [(F(a), F(b if i < 7 else 15.4))])
for lbl, a, b in [("00:03", 15.4, 17.0), ("00:02", 17.0, 99)]:
    t = text(lbl, 0.42, (X3, 6.07, 2.2), RED_E, rot=(math.pi / 2, 0, 0))
    visible(t, [(F(a), F(b))])
# 017: seated (turned back to the front at start), then a standing runner
visible([o for o in P017["root"].children_recursive] + [P017["root"]], [(0, F(13.6))])
(sk, ha, nu), st = A017
RUN = person((X3, 1.4, 0.4), math.pi, sk, ha, nu, "open", st)
for o in RUN["legs"]:
    o.hide_render = True
for sx in (-1, 1):
    lg = box((0.16, 0.16, 0.92), (sx * 0.11, 0, 0.06), mat((0.15, 0.16, 0.2)), RUN["root"], bevel=0.04)
    key(lg, "rotation_euler", F(13.6), (0, 0, 0))
    for k in range(6):
        key(lg, "rotation_euler", F(13.8 + k * 0.25), (sx * (0.6 if k % 2 else -0.6), 0, 0))
run_objs = [RUN["root"]] + list(RUN["root"].children_recursive)
visible(run_objs, [(F(13.6), F(15.3))])
R_ = RUN["root"]
for t, p in [(13.6, (X3, 1.4, 0.4)), (14.4, (X3 + 0.7, -0.4, 0.45)), (15.3, (X3 + 0.75, -2.7, 0.45))]:
    key(R_, "location", F(t), p)
# door wide open; red room behind already exists? build it here
HINGE = empty((X3 - 0.5, -2.8, 0.0))
box((1.0, 0.05, 2.1), (0.5, 0, 1.05), mat((0.45, 0.32, 0.22)), HINGE, bevel=0.01)
sphere(0.04, (0.88, 0.05, 1.0), mat((0.8, 0.7, 0.3)), HINGE)
key(HINGE, "rotation_euler", F(0), (0, 0, -1.1))
box((3, 3, 0.1), (X3, -4.3, -0.05), mat((0.2, 0.05, 0.05)))
box((3, 0.1, 3), (X3, -5.8, 1.5), mat((0.35, 0.05, 0.05)))
box((0.1, 3, 3), (X3 - 1.5, -4.3, 1.5), mat((0.3, 0.05, 0.05)))
box((0.1, 3, 3), (X3 + 1.5, -4.3, 1.5), mat((0.3, 0.05, 0.05)))
point((X3, -4.3, 2.2), 120, (1, 0.1, 0.05), r=0.4)
# red alarm light in classroom from 7.4 s
AL = point((X3, 2, 3.0), 0, (1, 0.05, 0.02), r=1.0)
for t, e in [(0, 0), (7.39, 0), (7.4, 900), (19.4, 900)]:
    AL.data.energy = e
    AL.data.keyframe_insert("energy", frame=F(t))

EYE = (X3, -1.4, 1.22)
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
# S1: door + phone in hand
c1 = yaw_cam([(F(0.0), (X3, -0.95, 1.28), (X3, -2.8, 1.0)), (F(3.0), (X3, -1.05, 1.27), (X3, -2.8, 1.0))], 22, "s1")
PH = empty((0.0, -0.06, -0.29), (math.radians(-8), 0, 0), parent=c1)
box((0.078, 0.162, 0.009), (0, 0, 0), mat((0.05, 0.05, 0.06)), PH, bevel=0.006)
scr = plane(0.071, 0.153, (0, 0, 0.0047), img_mat(os.path.join(UI, "t3_mine.png"), 1.3), PH)
visible(scr, [(F(0.6), END)])
for sx in (-1, 1):
    box((0.03, 0.1, 0.03), (sx * 0.05, -0.075, -0.29), SKIN_A, c1, bevel=0.012, rot=(math.radians(-8), 0, 0))
    box((0.06, 0.2, 0.06), (sx * 0.07, -0.215, -0.3), HOOD, c1, bevel=0.02, rot=(math.radians(-25), 0, sx * -0.15))
point((0, -0.12, -0.12), 1.2, (1.0, 0.85, 0.75)).parent = c1
visible([o for o in c1.children_recursive if o.type == "MESH"], [(0, F(3.0))])
# S2/S3 countdown screen (turn back to front)
yaw_cam([(F(3.0), (X3, -1.0, 1.28), (X3, -2.8, 1.1)), (F(3.8), (X3, -1.35, 1.3), (X3 + 2, 1, 1.6)),
         (F(4.6), (X3, -1.35, 1.3), (X3, 6, 2.4)), (F(9.9), (X3, -1.15, 1.3), (X3, 6, 2.45))], 30, "s2")
# S4 look around the frozen class
yaw_cam([(F(9.9), EYE, (X3 - 2.0, 3, 1.1)), (F(11.6), EYE, (X3 + 0.2, 4, 1.1)), (F(13.4), EYE, (X3 + 2.0, 3, 1.1))], 22, "s4")
# S5 017 runs at you
yaw_cam([(F(13.4), EYE, (X3, 1.4, 1.2)), (F(14.6), EYE, (X3 + 0.5, 0, 1.2)), (F(15.2), EYE, (X3 + 1.2, -1.6, 1.2))], 22, "s5")
# S6 screen 00:03 / 00:02
yaw_cam([(F(15.2), (X3, -1.3, 1.3), (X3, 6, 2.3)), (F(17.8), (X3, -1.1, 1.3), (X3, 6, 2.3))], 38, "s6")
# S7 sprint through the door
yaw_cam([(F(17.8), EYE, (X3, 6, 1.3)), (F(18.3), (X3, -1.5, 1.25), (X3 + 2, -1.5, 1.2)),
         (F(18.8), (X3, -1.9, 1.3), (X3, -2.8, 1.2)), (F(19.4), (X3, -3.6, 1.3), (X3, -5.8, 1.2))], 20, "s7")

# ================================================================== CORRIDOR SET (x=120)
XC = 120
RW = mat((0.42, 0.12, 0.12)); RF = mat((0.18, 0.06, 0.06)); RC = mat((0.25, 0.08, 0.08))
box((3, 16, 0.1), (XC, 6, -0.05), RF)
box((0.1, 16, 3), (XC - 1.5, 6, 1.5), RW)
box((0.1, 16, 3), (XC + 1.5, 6, 1.5), RW)
box((3, 16, 0.1), (XC, 6, 3.0), RC)
for yy in range(0, 14, 3):
    box((0.6, 0.3, 0.05), (XC, yy, 2.94), mat((1, 0.2, 0.1), emit=4))
    point((XC, yy, 2.6), 40, (1, 0.15, 0.08), r=0.5)
# back door (we came through), light gap at the bottom that goes dark
box((3, 0.1, 3), (XC, -2.0, 1.5), RW)
box((1.0, 0.06, 2.1), (XC, -1.94, 1.05), mat((0.45, 0.32, 0.22)), bevel=0.01)
gap = box((1.0, 0.05, 0.04), (XC, -1.9, 0.02), mat((1, 1, 0.9), emit=6))
visible(gap, [(0, F(22.0))])
# elevator at the far end (y = 14)
STEEL = mat((0.55, 0.58, 0.62)); STEEL_D = mat((0.35, 0.37, 0.4))
box((0.95, 0.12, 3), (XC - 1.0, 14, 1.5), STEEL)
box((0.95, 0.12, 3), (XC + 1.0, 14, 1.5), STEEL)
box((1.1, 0.12, 0.9), (XC, 14, 2.55), STEEL)
eL = box((0.55, 0.04, 2.1), (XC - 0.27, 13.93, 1.05), STEEL_D)
eR = box((0.55, 0.04, 2.1), (XC + 0.27, 13.93, 1.05), STEEL_D)
for o, sx in ((eL, -1), (eR, 1)):
    key(o, "location", F(34.0), (XC + sx * 0.27, 13.93, 1.05))
    key(o, "location", F(35.5), (XC + sx * 0.8, 13.93, 1.05))
box((1.1, 1.1, 2.4), (XC, 14.7, 1.2), mat((1, 0.97, 0.88), emit=2.5))
box((0.5, 0.04, 0.2), (XC, 13.92, 2.35), BLACK)
text("-28", 0.13, (XC, 13.89, 2.35), mat((1.0, 0.1, 0.05), emit=6), rot=(math.pi / 2, 0, 0))
# 017 sitting on the floor against the right wall, facing -X
G17 = person((XC + 1.15, 3.0, -0.45), math.pi / 2, sk, ha, nu, "neutral", st)
G17["root"].rotation_euler = (0, 0.12, math.pi / 2)
for t, m in [(0, "neutral"), (24.3, "open"), (26.2, "neutral")]:
    pass
visible(G17["mouth"]["neutral"], [(0, F(24.3)), (F(26.2), F(28.8)), (F(33.0), END)])
visible(G17["mouth"]["talk"], [(F(24.3), F(24.6)), (F(24.9), F(25.3)), (F(25.6), F(26.2)), (F(28.8), F(29.3)),
                               (F(29.6), F(30.1)), (F(30.6), F(31.2)), (F(31.5), F(32.2)), (F(32.5), F(33.0))])
visible(G17["mouth"]["open"], [(F(24.6), F(24.9)), (F(25.3), F(25.6)), (F(29.3), F(29.6)), (F(31.2), F(31.5)), (F(32.2), F(32.5))])
# breathing
for k in range(14):
    key(G17["root"], "location", F(20.0 + k * 0.9), (XC + 1.15, 3.0, -0.45 + (0.02 if k % 2 else 0)))
# her phone (held up towards us)
HP = empty((XC + 0.75, 3.0, 1.0), (math.pi / 2, 0, math.pi / 2 + math.pi))
box((0.078, 0.162, 0.009), (0, 0, 0), mat((0.05, 0.05, 0.06)), HP, bevel=0.006)
plane(0.071, 0.153, (0, 0, 0.0047), img_mat(os.path.join(UI, "t3_hers.png"), 1.6), HP)
sphere(0.028, (-0.045, -0.07, -0.012), sk, HP)
sphere(0.028, (0.045, -0.07, -0.012), sk, HP)
visible([HP] + list(HP.children), [(F(30.4), F(33.2))])
point((XC + 0.3, 3.0, 1.6), 25, (1, 0.9, 0.8), r=0.3)

CE = (XC, 1.8, 1.25)
yaw_cam([(F(20.2), (XC, 1.0, 1.25), (XC, -2.0, 0.9)), (F(24.0), (XC, 0.6, 1.25), (XC, -2.0, 0.8))], 24, "s8")
yaw_cam([(F(24.0), CE, (XC + 1.15, 3.0, 0.9)), (F(26.3), (XC + 0.1, 2.1, 1.2), (XC + 1.15, 3.0, 0.85))], 28, "s9")
yaw_cam([(F(26.3), (XC + 0.25, 2.6, 1.05), (XC + 1.15, 3.0, 0.85)), (F(28.6), (XC + 0.35, 2.7, 1.0), (XC + 1.15, 3.0, 0.85))], 35, "s10")
yaw_cam([(F(28.6), (XC + 0.2, 2.7, 1.05), (XC + 1.1, 3.0, 0.85)), (F(30.4), (XC + 0.2, 2.75, 1.05), (XC + 0.9, 3.0, 0.95)),
         (F(31.0), (XC + 0.35, 2.95, 1.02), (XC + 0.75, 3.0, 1.0)), (F(33.2), (XC + 0.4, 2.98, 1.01), (XC + 0.75, 3.0, 1.0))], 30, "s11")
yaw_cam([(F(33.2), (XC + 0.2, 2.6, 1.3), (XC + 1.15, 3.0, 0.9)), (F(34.0), (XC, 2.4, 1.3), (XC, 14, 1.3)),
         (F(39.5), (XC, 4.5, 1.3), (XC, 14, 1.4))], 26, "s12")
yaw_cam([(F(39.5), (XC + 0.0, 2.35, 1.1), (XC + 1.15, 3.0, 0.98)), (F(41.0), (XC + 0.1, 2.45, 1.08), (XC + 1.15, 3.0, 0.98))], 32, "s13")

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
        thick = min(0.011, 0.07 * max(min(dims.x, dims.y, dims.z), 0.01) + 0.002)
        h = o.copy()
        COL.objects.link(h)
        for slot in h.material_slots:
            slot.link = "OBJECT"
            slot.material = om
        dm = h.modifiers.new("hull", "DISPLACE")
        dm.strength = thick / max(sc, 1e-3)
        dm.mid_level = 0.0
        dm.direction = "NORMAL"
S.render.engine = "CYCLES"
S.cycles.device = "CPU"
S.cycles.samples = SAMPLES
S.cycles.use_denoising = True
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
