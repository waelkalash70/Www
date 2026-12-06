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


import json, numpy as np, subprocess
FPS = 24
F = lambda t: int(round(t * FPS))
END = 99999
TL = json.load(open(os.path.join(HERE, "zf_timeline.json")))
T = lambda k: TL[k]
NF = F(50.6)
def envelope(path, t0):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", "24000", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 24000 // FPS
    rms = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
    rms = rms / max(1e-6, np.percentile(rms, 95))
    env = np.zeros(NF + 10)
    s = F(t0)
    n = min(len(rms), len(env) - s)
    env[s:s + n] = rms[:n]
    env = np.convolve(env, [0.25, 0.5, 0.25], "same")
    return np.clip(env, 0, 1.2)


# ------------------------------------------------------------------ expressive cartoon character
def toon_char(loc, rot_z, skin, hair_col, shirt_col, pants_col, hair="spiky", hat=None, shoe_col=(0.1, 0.1, 0.12)):
    SK, HR, SH, PA = skin, mat(hair_col), mat(shirt_col), mat(pants_col)
    SHOE = mat(shoe_col)
    R = empty(loc, (0, 0, rot_z))
    C = {"R": R}
    # legs
    for side, sx in (("L", -1), ("R", 1)):
        hp = empty((sx * 0.11, 0, 0.82), parent=R)
        box((0.17, 0.19, 0.78), (0, 0, -0.39), PA, hp, bevel=0.05)
        box((0.18, 0.3, 0.11), (0, 0.05, -0.79), SHOE, hp, bevel=0.04)
        C["hip" + side] = hp
    SP = empty((0, 0, 0.82), parent=R)
    C["spine"] = SP
    box((0.5, 0.3, 0.58), (0, 0, 0.3), SH, SP, bevel=0.11)
    box((0.26, 0.12, 0.06), (0, 0.11, 0.56), mat((0.96, 0.96, 0.96)), SP, bevel=0.02)  # collar
    cyl(0.06, 0.12, (0, 0, 0.62), SK, SP)
    # arms
    for side, sx in (("L", -1), ("R", 1)):
        sh = empty((sx * 0.3, 0, 0.5), parent=SP)
        box((0.14, 0.15, 0.32), (0, 0, -0.14), SH, sh, bevel=0.05)
        el = empty((0, 0, -0.29), parent=sh)
        box((0.12, 0.13, 0.27), (0, 0, -0.13), SH, el, bevel=0.045)
        sphere(0.068, (0, 0.01, -0.31), SK, el, scale=(0.9, 1, 1.05))
        C["sh" + side], C["el" + side] = sh, el
    # head
    H = empty((0, 0, 0.66), parent=SP)
    C["head"] = H
    sphere(0.19, (0, 0, 0.2), SK, H, scale=(1, 0.95, 1.08), seg=36)
    for sx in (-1, 1):
        sphere(0.045, (sx * 0.185, 0, 0.2), SK, H, scale=(0.5, 0.9, 1.2))
    sphere(0.03, (0, 0.19, 0.17), SK, H, scale=(1, 0.8, 1.0))                       # nose
    BL = mat((0.98, 0.55, 0.55))
    for sx in (-1, 1):
        sphere(0.03, (sx * 0.11, 0.128, 0.11), BL, H, scale=(1, 0.3, 0.65))          # cheeks
    # eyes (empties -> blink / widen by scaling)
    C["eyes"] = []
    for sx in (-1, 1):
        e = empty((sx * 0.07, 0.165, 0.23), parent=H)
        sphere(0.055, (0, 0, 0), mat((0.97, 0.97, 0.97), emit=1.0), e, scale=(1, 0.45, 1.2))
        sphere(0.024, (0, 0.023, -0.006), BLACK, e, scale=(1, 0.5, 1.1))
        C["eyes"].append(e)
    # brows
    C["brows"] = []
    for sx in (-1, 1):
        b = empty((sx * 0.072, 0.172, 0.298), parent=H)
        box((0.085, 0.03, 0.024), (0, 0, 0), HR, b, bevel=0.011)
        C["brows"].append(b)
    # mouth (scale z = open)
    M = empty((0, 0.15, 0.085), parent=H)
    sphere(0.05, (0, 0, 0), mat((0.1, 0.02, 0.03)), M, scale=(1, 0.35, 0.55))
    sphere(0.025, (0, 0.004, -0.02), mat((0.9, 0.4, 0.45)), M, scale=(1.1, 0.3, 0.35))  # tongue
    M.scale = (0.7, 1, 0.1)
    C["mouth"] = M
    # hair
    if hair == "spiky":
        sphere(0.19, (0, -0.06, 0.375), HR, H, scale=(1.04, 1.0, 0.55))
        for k, (x, y, z) in enumerate([(-0.1, 0.03, 0.44), (0, 0.05, 0.47), (0.1, 0.03, 0.44), (-0.05, -0.07, 0.47), (0.06, -0.08, 0.47)]):
            sphere(0.065, (x, y, z), HR, H, scale=(1, 1, 1.25))
    elif hair == "bun":
        sphere(0.195, (0, -0.035, 0.3), HR, H, scale=(1.05, 1.03, 0.66))
        sphere(0.08, (0, -0.12, 0.45), HR, H)
    elif hair == "bald":
        pass
    if hat == "chef":
        W2 = mat((0.98, 0.98, 0.98))
        cyl(0.17, 0.12, (0, -0.01, 0.42), W2, H)
        sphere(0.17, (0, -0.01, 0.56), W2, H, scale=(1.15, 1.15, 0.8))
    return C

def kf(o, path, f, v):
    key(o, path, f, v)

def blink(C, f, dur=4):
    for e in C["eyes"]:
        s = tuple(e.scale)
        kf(e, "scale", f - 1, s)
        kf(e, "scale", f + dur // 2, (s[0], s[1], 0.08))
        kf(e, "scale", f + dur, s)

def brows(C, f, lift=0.0, tilt=0.0, asym=0.0):
    """lift: +up; tilt: + = inner ends up (worried), - = angry; asym: raise right brow extra."""
    for i, b in enumerate(C["brows"]):
        sx = -1 if i == 0 else 1
        kf(b, "location", f, (sx * 0.072, 0.172, 0.298 + lift + (asym if sx > 0 else 0)))
        kf(b, "rotation_euler", f, (0, sx * tilt, 0))

def eyes_scale(C, f, z=1.0, x=1.0):
    for e in C["eyes"]:
        kf(e, "scale", f, (x, 1, z))

def lipsync(C, env, f0, f1, base=0.12, gain=0.95):
    for f in range(f0, f1):
        o = min(1.0, env[f] ** 0.75)
        kf(C["mouth"], "scale", f, (0.7 + 0.2 * min(1, o * 3), 1, base + gain * o))

def arm(C, side, f, sh=(0, 0, 0), el=(0, 0, 0)):
    kf(C["sh" + side], "rotation_euler", f, sh)
    kf(C["el" + side], "rotation_euler", f, el)

def walk(C, f0, f1, p0, p1, rot_z, step=6):
    R = C["R"]
    for f in range(f0, f1 + 1, 2):
        u = (f - f0) / max(1, f1 - f0)
        p = [p0[i] + (p1[i] - p0[i]) * u for i in range(3)]
        ph = math.sin((f - f0) / step * math.pi)
        p[2] = abs(ph) * 0.03
        kf(R, "location", f, tuple(p))
        kf(C["hipL"], "rotation_euler", f, (0.45 * ph, 0, 0))
        kf(C["hipR"], "rotation_euler", f, (-0.45 * ph, 0, 0))
        kf(C["shL"], "rotation_euler", f, (-0.4 * ph, 0, 0))
        kf(C["shR"], "rotation_euler", f, (0.4 * ph, 0, 0))
    for h in ("hipL", "hipR"):
        kf(C[h], "rotation_euler", f1 + 2, (0, 0, 0))

def idle(C, f0, f1, amp=0.025, seed=0, blinks=True):
    r = random.Random(seed)
    for f in range(f0, f1, 12):
        kf(C["spine"], "rotation_euler", f, (r.uniform(-amp, amp), r.uniform(-amp, amp), 0))
        kf(C["head"], "rotation_euler", f, (r.uniform(-amp, amp) * 2, r.uniform(-amp, amp) * 2, r.uniform(-amp, amp) * 2))
    if blinks:
        f = f0 + r.randint(10, 40)
        while f < f1 - 6:
            blink(C, f)
            f += r.randint(45, 90)

SHD = mat((0.3, 0.28, 0.26))
def blob(parent, r=0.32, m=None):
    o = sphere(r, (0, 0, 0.006), m or SHD, parent, scale=(1, 1, 0.01), seg=24)
    o.name = "pl_shadow"
    return o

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

def styled_hair(C, col):
    HR = mat(col)
    H = C["head"]
    sphere(0.195, (0, -0.1, 0.37), HR, H, scale=(1.04, 1.0, 0.45))
    sphere(0.08, (0, 0.05, 0.45), HR, H, scale=(1.4, 0.9, 0.5))           # small front quiff
    for b in C["brows"]:
        b.location.z = 0.285

def chest_number(C, num, m, back=True):
    text(num, 0.2, (0, 0.152, 0.32), m, C["spine"], rot=(math.pi / 2, 0, math.pi))
    if back:
        text(num, 0.26, (0, -0.152, 0.3), m, C["spine"], rot=(math.pi / 2, 0, 0))

def plant(x, y, s=1.0):
    LEAF, LEAF2 = mat((0.3, 0.62, 0.3)), mat((0.38, 0.7, 0.32))
    cyl(0.18 * s, 0.4 * s, (x, y, 0.2 * s), mat((0.85, 0.45, 0.3)))
    for k in range(6):
        a = k / 6 * math.tau
        sphere(0.2 * s, (x + math.cos(a) * 0.15 * s, y + math.sin(a) * 0.15 * s, (0.55 + 0.2 * (k % 2)) * s), LEAF2 if k % 2 else LEAF)
    sphere(0.22 * s, (x, y, 0.85 * s), LEAF)

def palm(x, y, h=4.0, parent=None):
    P = empty((x, y, 0), parent=parent)
    TR = mat((0.6, 0.45, 0.3)); FR = mat((0.25, 0.6, 0.3))
    for k in range(6):
        cyl(0.14 - k * 0.012, h / 6 + 0.05, (0.05 * k * k * 0.1, 0, h / 12 + k * h / 6), TR, P)
    for k in range(7):
        a = k / 7 * math.tau
        box((1.6, 0.35, 0.05), (math.cos(a) * 0.75, math.sin(a) * 0.75, h - 0.15), FR, P, bevel=0.1, rot=(0, 0.35, a))
    return P

def panel(cx, cy, w, h, zc, axis):
    t = 0.04
    if axis == "x":   # on wall facing x
        for dz in (-h / 2, h / 2):
            box((0.04, w, t), (cx, cy, zc + dz), TRIM)
        for dy in (-w / 2, w / 2):
            box((0.04, t, h), (cx, cy + dy, zc), TRIM)
    else:
        for dz in (-h / 2, h / 2):
            box((w, 0.04, t), (cx, cy, zc + dz), TRIM)
        for dx in (-w / 2, w / 2):
            box((t, 0.04, h), (cx + dx, cy, zc), TRIM)

def cone(r1, r2, depth, loc=(0, 0, 0), m=None, parent=None, rot=(0, 0, 0), verts=24):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    if m:
        o.data.materials.append(m)
    if parent:
        o.parent = parent
    return o

def linear(objs):
    for o in objs:
        for fc in fcurves(o):
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"

def face(p, t):
    """rot_z so that a toon_char at p faces point t"""
    return math.atan2(-(t[0] - p[0]), t[1] - p[1])

def sparkles(center, t0, n=14, rad=0.9, seed=1, col=(1.0, 0.85, 0.3)):
    r = random.Random(seed)
    SP = mat(col, emit=2.0)
    for k in range(n):
        o = sphere(0.035, (center[0] + r.uniform(-rad, rad), center[1] + r.uniform(-0.3, 0.3), center[2] + r.uniform(-rad, rad)), SP, seg=10)
        o.name = "pl_spark"
        d = r.uniform(0, 0.3)
        kf(o, "scale", F(t0 + d) - 1, (0, 0, 0)); kf(o, "scale", F(t0 + d + 0.25), (1.6, 1.6, 1.6)); kf(o, "scale", F(t0 + d + 0.9), (0, 0, 0))
        kf(o, "location", F(t0 + d), tuple(o.location)); kf(o, "location", F(t0 + d + 0.9), (o.location.x, o.location.y, o.location.z + 0.35))

def blinks(C, f0, f1, seed=0):
    r = random.Random(seed)
    f = f0 + r.randint(10, 40)
    while f < f1 - 6:
        blink(C, f)
        f += r.randint(45, 90)

# ====================================================================== POV: 2 Uhr nachts an der Bushaltestelle (Ziegenfüße)
VOICE = "/home/user/Www/audio/pov_ziegenfuss/%s.mp3"
TRIM = mat((0.98, 0.97, 0.94))
ROAD, SIDE, CURB = mat((0.17, 0.18, 0.26)), mat((0.33, 0.34, 0.44)), mat((0.5, 0.5, 0.58))
LINE = mat((0.8, 0.8, 0.75))
POLE = mat((0.28, 0.3, 0.36))
LAMP_ON = mat((1.0, 0.86, 0.5), emit=3.0)
LAMP_OFF = mat((0.3, 0.28, 0.24))
POOL = mat((0.62, 0.56, 0.4), emit=1.0)
POOL_R = mat((0.36, 0.33, 0.3), emit=1.0)
WIN_LIT = mat((1.0, 0.8, 0.42), emit=1.2)
WIN_DARK = mat((0.1, 0.12, 0.2))
GLASS = mat((0.3, 0.4, 0.55))
FUR, FUR2 = mat((0.36, 0.28, 0.22)), mat((0.5, 0.42, 0.34))
HOOF = mat((0.06, 0.05, 0.05))
HAIR = mat((0.04, 0.04, 0.05))
DRESS, SHAWL = mat((0.11, 0.1, 0.13)), mat((0.08, 0.075, 0.1))
PALE = mat((0.84, 0.82, 0.78))
NAVY = mat((0.12, 0.16, 0.32))
GOLD = mat((1.0, 0.78, 0.2), emit=0.6)
YEL = mat((0.98, 0.85, 0.2))
GREEN = mat((0.1, 0.55, 0.25))
BUSY = mat((0.95, 0.78, 0.18))
SEAT = mat((0.25, 0.35, 0.7))
CEIL = mat((1.0, 0.96, 0.85), emit=2.0)
rng_ = random.Random(11)

def torus(R, r, loc, m, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=32, minor_segments=10)
    o = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    if parent:
        o.parent = parent
    return o

def goat_leg(parent, loc, s=1.0):
    E = empty(loc, (0, 0, 0), parent)
    sphere(0.05 * s, (0, -0.01 * s, -0.04 * s), FUR, E, scale=(1, 1, 1.4))
    box((0.085 * s, 0.085 * s, 0.24 * s), (0, -0.035 * s, -0.12 * s), FUR, E, bevel=0.03 * s, rot=(-0.35, 0, 0))
    sphere(0.05 * s, (0, -0.075 * s, -0.23 * s), FUR, E)
    box((0.06 * s, 0.06 * s, 0.18 * s), (0, -0.035 * s, -0.33 * s), FUR, E, bevel=0.02 * s, rot=(0.3, 0, 0))
    sphere(0.048 * s, (0, -0.01 * s, -0.4 * s), FUR2, E, scale=(1, 1, 0.8))
    for sx in (-1, 1):
        box((0.042 * s, 0.09 * s, 0.065 * s), (sx * 0.024 * s, 0.022 * s, -0.418 * s), HOOF, E, bevel=0.014 * s, rot=(0, 0, sx * 0.12))
        sphere(0.016 * s, (sx * 0.022 * s, -0.045 * s, -0.385 * s), HOOF, E)
    return E

# ------------------------------------------------------------------ street at night
box((100, 12, 0.1), (15, -6, -0.05), ROAD)
for x in np.arange(-30, 60, 4.0):
    box((2.0, 0.14, 0.01), (x, -6.0, 0.005), LINE)
box((100, 0.18, 0.14), (15, 0.0, 0.07), CURB)
box((100, 4.6, 0.12), (15, 2.3, 0.06), SIDE)
box((100, 2.4, 0.12), (15, -13.2, 0.06), SIDE)
for x in np.arange(-30, 60, 1.6):
    box((0.03, 4.4, 0.005), (x, 2.3, 0.122), CURB)
BLD = [mat(c) for c in ((0.24, 0.24, 0.38), (0.3, 0.26, 0.36), (0.22, 0.28, 0.36), (0.28, 0.28, 0.42))]
def building(x, y, w, h, face):
    m = BLD[rng_.randrange(4)]
    box((w, 4, h), (x, y, h / 2), m)
    fy = y - face * 2.02
    box((w + 0.2, 4.2, 0.25), (x, y, h + 0.12), mat((0.16, 0.16, 0.24)))
    for cx in np.arange(x - w / 2 + 0.9, x + w / 2 - 0.5, 1.3):
        for cz in np.arange(3.2, h - 0.8, 2.4):
            lit = rng_.random() < 0.14
            box((0.75, 0.06, 1.0), (cx, fy, cz), WIN_LIT if lit else WIN_DARK)
    box((1.3, 0.06, 2.2), (x, fy, 1.1), WIN_DARK)                               # shop shutter / door
for k, x in enumerate(np.arange(-24, 56, 7.2)):
    building(x, 6.6, 6.9, 8 + 4 * rng_.random(), 1)
    building(x + 3.0, -16.6, 6.9, 8 + 4 * rng_.random(), -1)
MOON = sphere(3.2, (62, -62, 30), mat((1.0, 0.96, 0.8), emit=2.0), seg=32); MOON.name = "pl_moon"
STAR = mat((1, 1, 0.95), emit=2.0)
for k in range(90):
    a = rng_.uniform(-2.6, 0.9); e = rng_.uniform(0.18, 1.0)
    o = sphere(rng_.uniform(0.12, 0.28), (150 * math.cos(a) * math.cos(e), 150 * math.sin(a) * math.cos(e), 150 * math.sin(e)), STAR, seg=8)
    o.name = "pl_star"

def stop(x0):
    box((3.2, 0.05, 2.1), (x0, 2.95, 1.25), GLASS)
    for dx in (-1.6, 1.6):
        box((0.08, 0.08, 2.3), (x0 + dx, 2.95, 1.27), POLE); box((0.08, 0.08, 2.3), (x0 + dx, 1.75, 1.27), POLE)
    box((3.5, 1.4, 0.1), (x0, 2.35, 2.45), POLE)
    box((0.05, 1.1, 2.0), (x0 - 1.6, 2.35, 1.25), GLASS)
    box((0.06, 1.0, 1.6), (x0 + 1.6, 2.35, 1.3), mat((0.45, 0.6, 0.85), emit=0.9))   # lit ad panel
    box((2.2, 0.38, 0.07), (x0, 2.65, 0.6), mat((0.4, 0.3, 0.25)))
    for dx in (-0.9, 0.9):
        box((0.06, 0.3, 0.48), (x0 + dx, 2.65, 0.36), POLE)
    cyl(0.04, 2.9, (x0 + 2.3, 0.45, 1.55), POLE)
    cyl(0.3, 0.04, (x0 + 2.3, 0.45, 2.85), YEL, rot=(math.pi / 2, 0, 0))
    text("H", 0.42, (x0 + 2.3, 0.425, 2.83), GREEN)
    text("H", 0.42, (x0 + 2.3, 0.475, 2.83), GREEN, rot=(math.pi / 2, 0, math.pi))
    box((0.42, 0.03, 0.56), (x0 + 2.3, 0.42, 1.6), mat((0.92, 0.92, 0.88)))
    text("N7", 0.13, (x0 + 2.3, 0.403, 1.78), mat((0.1, 0.1, 0.12)))
    for k in range(4):
        box((0.3, 0.005, 0.02), (x0 + 2.3, 0.403, 1.62 - k * 0.07), mat((0.4, 0.4, 0.45)))
stop(0.0); stop(24.0)

def lamp(x, flick=None):
    cyl(0.07, 4.7, (x, 0.35, 2.47), POLE)
    box((0.08, 1.0, 0.08), (x, -0.1, 4.75), POLE)
    box((0.36, 0.52, 0.16), (x, -0.55, 4.7), POLE, bevel=0.03)
    on = box((0.28, 0.42, 0.04), (x, -0.55, 4.61), LAMP_ON)
    p1 = cyl(1.6, 0.004, (x, 1.75, 0.123), POOL); p1.name = "pl_pool"
    p2 = cyl(1.5, 0.004, (x, -1.2, 0.003), POOL_R); p2.name = "pl_pool"
    if flick:
        off = box((0.28, 0.42, 0.04), (x, -0.55, 4.61), LAMP_OFF)
        lit, t = [], 0.0
        for a, b in flick:
            lit.append((F(t), F(a))); t = b
        lit.append((F(t), END))
        visible([on, p1, p2], lit)
        visible([off], [(F(a), F(b)) for a, b in flick])
FLICK = [(1.6, 1.72), (1.85, 2.0), (5.5, 5.6), (8.4, 8.55), (8.7, 9.0), (9.15, 9.25), (9.5, 9.9), (10.1, 10.2),
         (13.9, 14.0), (16.2, 16.35), (20.0, 20.12), (25.6, 25.75), (25.85, 26.0)]
lamp(-2.4, FLICK)
for x in (8.0, 16.0, 26.5, 35.0, 44.0):
    lamp(x)
for x in (5.0, 12.0, 19.5, 31.0):                                             # sidewalk trees (bare, winter)
    cyl(0.1, 2.6, (x, 1.0, 1.4), mat((0.25, 0.2, 0.18)))
    for k in range(5):
        a = k / 5 * math.tau
        cyl(0.04, 1.2, (x + 0.35 * math.cos(a), 1.0 + 0.35 * math.sin(a), 2.9), mat((0.25, 0.2, 0.18)), rot=(0.5 * math.sin(a), -0.5 * math.cos(a), 0))
# ------------------------------------------------------------------ the old woman (goat legs)
WP = (-2.3, 1.3, 0.12)
WR = empty(WP, (0, 0, face(WP, (0.3, 1.2))))
LEGS = [goat_leg(WR, (sx * 0.1, 0.31, 0.56), 1.22) for sx in (-1, 1)]
cone(0.34, 0.19, 1.0, (0, 0, 1.06), DRESS, WR)
cyl(0.345, 0.05, (0, 0, 0.58), SHAWL, WR)
sphere(0.24, (0, 0.03, 1.5), SHAWL, WR, scale=(1.05, 0.85, 0.72))
sphere(0.17, (0, -0.05, 1.56), SHAWL, WR, scale=(1.0, 0.8, 0.7))
for sx in (-1, 1):
    sphere(0.07, (sx * 0.21, 0.08, 1.27), SHAWL, WR, scale=(0.85, 0.85, 3.2), seg=20)
    sphere(0.045, (sx * 0.15, 0.17, 1.06), PALE, WR, scale=(1, 0.8, 1.3))
    for k in range(3):
        box((0.012, 0.012, 0.1), (sx * 0.15 + (k - 1) * 0.016, 0.18, 0.98), PALE, WR, bevel=0.005)
HD = empty((0, 0.1, 1.72), (-0.18, 0, 0), WR)
FACE = mat((0.76, 0.74, 0.7)); SOCK = mat((0.2, 0.16, 0.2)); WRK = mat((0.5, 0.46, 0.45))
sphere(0.13, (0, 0, 0), FACE, HD, scale=(0.95, 1, 1.12))
sphere(0.145, (0, -0.025, 0.035), HAIR, HD, scale=(1.05, 1.0, 1.05))
for sx in (-1, 1):                                                             # sunken eye sockets
    sphere(0.034, (sx * 0.046, 0.108, 0.025), SOCK, HD, scale=(1.1, 0.45, 0.85))
sphere(0.011, (0.046, 0.123, 0.022), mat((1.0, 0.95, 0.75), emit=2.0), HD, seg=10)    # one pale glowing pupil
sphere(0.018, (0, 0.128, -0.02), FACE, HD, scale=(0.6, 1.4, 1.0))               # long pointy nose
box((0.055, 0.012, 0.007), (0.004, 0.118, -0.075), SOCK, HD, rot=(0, 0.12, 0))  # thin, slightly crooked mouth
for sx in (-1, 1):
    box((0.003, 0.006, 0.035), (sx * 0.05, 0.11, -0.04), WRK, HD, rot=(0, sx * 0.35, 0))     # wrinkles
    box((0.03, 0.006, 0.003), (sx * 0.046, 0.115, 0.058), WRK, HD)
    sphere(0.07, (sx * 0.1, 0.105, -0.13), HAIR, HD, scale=(0.65, 0.4, 3.9), seg=20)       # strands framing the face
    sphere(0.07, (sx * 0.135, -0.01, -0.2), HAIR, HD, scale=(0.6, 1.5, 4.3), seg=20)
sphere(0.07, (-0.035, 0.128, -0.05), HAIR, HD, scale=(0.32, 0.25, 3.0), seg=16).rotation_euler = (0, 0.28, 0)  # strand over left eye
sphere(0.06, (0.012, 0.128, 0.09), HAIR, HD, scale=(0.9, 0.3, 0.9), seg=16)    # bangs
sphere(0.16, (0, -0.1, -0.25), HAIR, HD, scale=(1.0, 0.55, 2.6), seg=24)
WOMAN = [o for o in WR.children_recursive if o.type == "MESH"]
visible(WOMAN, [(F(10.5), F(30.3))])
for t in (23.0, 24.2):                                                         # hoof taps
    kf(LEGS[1], "rotation_euler", F(t) - 4, (0, 0, 0)); kf(LEGS[1], "rotation_euler", F(t) - 1, (-0.25, 0, 0)); kf(LEGS[1], "rotation_euler", F(t), (0, 0, 0))
kf(HD, "rotation_euler", F(25.4), (-0.18, 0, 0)); kf(HD, "rotation_euler", F(26.4), (-0.05, 0, 0.25))

# ------------------------------------------------------------------ night bus N7 (drives -x, front at local x=0)
BUS = empty((110, -1.5, 0))
B = lambda d, l, m, **k: box(d, l, m, BUS, **k)
B((11, 2.4, 0.1), (5.5, 0, 0.4), mat((0.35, 0.33, 0.4)))
B((11, 2.5, 0.2), (5.5, 0, 0.25), mat((0.15, 0.15, 0.18)))
B((11, 2.5, 0.15), (5.5, 0, 3.22), BUSY)
B((0.08, 2.5, 2.9), (11, 0, 1.75), BUSY)
for sy in (-1, 1):
    segs = [(0, 11)] if sy < 0 else [(0, 0.9), (2.0, 11)]
    for a, b in segs:
        L, c = b - a, (a + b) / 2
        B((L, 0.06, 0.95), (c, sy * 1.22, 0.88), BUSY)
        B((L, 0.02, 1.2), (c, sy * 1.255, 1.95), WIN_LIT)
        B((L, 0.02, 1.2), (c, sy * 1.185, 1.95), WIN_DARK)
        B((L, 0.06, 0.55), (c, sy * 1.22, 2.87), BUSY)
        for x in np.arange(a + 0.06, b, 1.5):
            B((0.12, 0.1, 1.2), (x, sy * 1.22, 1.95), BUSY)
    for x in (2.0, 8.5):
        cyl(0.45, 0.3, (x, sy * 1.15, 0.45), mat((0.06, 0.06, 0.07)), BUS, rot=(math.pi / 2, 0, 0))
        cyl(0.22, 0.32, (x, sy * 1.15, 0.45), POLE, BUS, rot=(math.pi / 2, 0, 0))
B((11, 0.04, 0.12), (5.5, 1.28, 1.25), mat((0.2, 0.3, 0.7)))                  # blue stripe
B((11, 0.04, 0.12), (5.5, -1.28, 1.25), mat((0.2, 0.3, 0.7)))
B((0.08, 2.5, 1.1), (0, 0, 0.85), BUSY)
B((0.03, 2.3, 1.35), (-0.01, 0, 2.08), mat((0.12, 0.16, 0.28)))
B((0.05, 2.0, 0.34), (-0.03, 0, 2.95), mat((0.05, 0.05, 0.06)))
text("N7  Nachtlinie", 0.2, (-0.06, 0, 2.95), mat((1.0, 0.55, 0.1), emit=2.0), BUS, rot=(math.pi / 2, 0, -math.pi / 2))
for sy in (-1, 1):
    sphere(0.14, (-0.03, sy * 0.88, 0.75), mat((1, 1, 0.9), emit=4.0), BUS, scale=(0.35, 1, 1))
    B((0.04, 0.3, 0.1), (-0.03, sy * 0.88, 0.55), mat((0.95, 0.55, 0.1), emit=1.5))
DOOR = []
for k, xc in enumerate((1.175, 1.725)):
    D_ = empty((xc, 1.22, 1.5), parent=BUS)
    box((0.55, 0.05, 2.2), (0, 0, 0), BUSY, D_)
    box((0.42, 0.06, 1.5), (0, 0, 0.2), WIN_DARK, D_)
    kf(D_, "location", F(40.7), (xc, 1.22, 1.5)); kf(D_, "location", F(41.1), (0.98 if k == 0 else 1.92, 1.3, 1.5))
    kf(D_, "scale", F(40.7), (1, 1, 1)); kf(D_, "scale", F(41.1), (0.28, 1, 1))
# interior
for sy in (-0.6, 0.6):
    B((8.5, 0.16, 0.03), (6.2, sy, 3.13), CEIL)
for x, y in ((2.3, 0.7), (4.0, -0.55), (6.0, 0.55), (8.0, -0.55)):
    cyl(0.025, 2.8, (x, y, 1.85), YEL, BUS)
for x in np.arange(3.3, 10.5, 0.9):
    for sy in (-1, 1):
        B((0.45, 0.9, 0.12), (x, sy * 0.72, 0.9), SEAT, bevel=0.03)
        B((0.1, 0.9, 0.62), (x + 0.22, sy * 0.72, 1.22), SEAT, bevel=0.03)
B((0.35, 2.3, 0.85), (0.25, 0, 0.85), mat((0.2, 0.2, 0.24)))                     # dashboard
B((0.3, 0.6, 0.02), (0.3, -0.7, 1.29), mat((0.3, 0.75, 0.55), emit=0.8))         # little dash display
B((0.5, 0.5, 0.1), (1.12, -0.7, 0.92), mat((0.15, 0.15, 0.2)), bevel=0.03)       # driver seat
B((0.1, 0.5, 0.75), (1.4, -0.7, 1.32), mat((0.15, 0.15, 0.2)), bevel=0.03)
B((0.06, 1.0, 1.1), (1.7, -0.75, 1.0), mat((0.45, 0.55, 0.65)))                  # cab partition (low)
torus(0.2, 0.025, (0.6, -0.7, 1.42), mat((0.1, 0.1, 0.12)), BUS, rot=(0, 1.1, 0))
cyl(0.03, 0.4, (0.5, -0.7, 1.25), mat((0.1, 0.1, 0.12)), BUS, rot=(0, 1.1, 0))
for dy in (-0.11, 0.11):
    B((0.14, 0.09, 0.02), (0.56, -0.7 + dy, 0.5), POLE, rot=(0, -0.5, 0))
kf(BUS, "location", F(36.5), (110, -1.5, 0)); kf(BUS, "location", F(38.5), (60, -1.5, 0)); kf(BUS, "location", F(40.6), (20.5, -1.5, 0))
for fc in fcurves(BUS):
    fc.keyframe_points[0].interpolation = "LINEAR"

# ------------------------------------------------------------------ the driver
D = toon_char((1.12, -0.7, 0.15), math.pi / 2, SKIN_A, (0.3, 0.22, 0.16), (0.72, 0.8, 0.9), (0.12, 0.16, 0.32), hair="bald")
D["R"].parent = BUS
for side in ("L", "R"):
    for ch in list(D["hip" + side].children):
        bpy.data.objects.remove(ch, do_unlink=True)
DL = []
for sx in (-1, 1):
    box((0.17, 0.42, 0.16), (sx * 0.11, 0.2, 0.84), NAVY, D["R"], bevel=0.05)
    box((0.15, 0.15, 0.12), (sx * 0.11, 0.42, 0.77), NAVY, D["R"], bevel=0.04)
    DL.append(goat_leg(D["R"], (sx * 0.11, 0.42, 0.71), 0.9))
H_ = D["head"]
sphere(0.06, (0, -0.15, 0.25), mat((0.3, 0.22, 0.16)), H_, scale=(2.6, 0.8, 1.0))
cyl(0.2, 0.13, (0, -0.01, 0.37), NAVY, H_); cyl(0.215, 0.04, (0, -0.01, 0.445), NAVY, H_)
box((0.27, 0.14, 0.02), (0, 0.17, 0.335), mat((0.05, 0.05, 0.06)), H_, rot=(0.25, 0, 0))
sphere(0.025, (0, 0.2, 0.39), GOLD, H_, scale=(1, 0.3, 1))
box((0.06, 0.02, 0.2), (0, 0.152, 0.38), mat((0.15, 0.2, 0.45)), D["spine"])   # tie
G = empty((0, 0.158, 0.075), parent=H_)
sphere(0.07, (0, 0, 0), mat((0.25, 0.03, 0.05)), G, scale=(1.5, 0.35, 0.55))
box((0.17, 0.03, 0.03), (0, 0.012, 0.018), mat((0.98, 0.97, 0.9)), G, bevel=0.008)
box((0.13, 0.03, 0.022), (0, 0.012, -0.024), mat((0.98, 0.97, 0.9)), G, bevel=0.008)
for sx in (-1, 1):
    sphere(0.018, (sx * 0.105, 0.0, 0.03), mat((0.25, 0.03, 0.05)), G)
visible([o for o in G.children_recursive if o.type == "MESH"], [(F(45.8), END)])
visible([o for o in D["mouth"].children_recursive if o.type == "MESH"], [(0, F(45.8))])
kf(G, "scale", F(45.8), (0.45, 1, 0.3)); kf(G, "scale", F(46.6), (1.15, 1, 1.0))
ENV_D = envelope(VOICE % "08", 46.6)
for f in range(F(46.6), F(50.3)):
    kf(G, "scale", f, (1.15, 1, 0.85 + 0.45 * min(1.0, ENV_D[f] ** 0.75)))
for side in ("L", "R"):
    arm(D, side, F(29), (1.15, 0, 0.0), (0.35, 0, 0))
blinks(D, F(41.6), F(45.2), seed=3)
kf(D["spine"], "rotation_euler", F(45.5), (0, 0, 0)); kf(D["spine"], "rotation_euler", F(46.5), (0, 0, -0.5))
kf(H_, "rotation_euler", F(45.5), (0, 0, 0)); kf(H_, "rotation_euler", F(46.6), (0.05, 0, -1.1))
kf(H_, "rotation_euler", F(48.2), (0.12, 0, -1.15))
arm(D, "R", F(45.5), (1.15, 0, 0.0), (0.35, 0, 0)); arm(D, "R", F(46.5), (0.3, 0, 0.1), (0.2, 0, 0))
eyes_scale(D, F(45.7), 1.0); eyes_scale(D, F(46.4), 0.55, 1.1)
brows(D, F(45.7), 0, 0); brows(D, F(46.4), -0.01, -0.22)
for t in (49.5, 49.95):                                                        # hoof taps the pedal
    kf(DL[1], "rotation_euler", F(t) - 4, (0, 0, 0)); kf(DL[1], "rotation_euler", F(t) - 1, (-0.3, 0, 0)); kf(DL[1], "rotation_euler", F(t), (0, 0, 0))

# ------------------------------------------------------------------ cameras (POV)
P0 = (0.3, 1.2, 1.65)
yaw_cam([(F(0.0), P0, (6, -3, 2.3)), (F(2.5), P0, (7, -4, 2.1)), (F(4.8), P0, (8, -3.2, 1.7))], 22, "s1")
c2 = yaw_cam([(F(4.8), P0, (0.5, -0.4, 0.3)), (F(7.6), P0, (0.55, -0.45, 0.32))], 22, "s2")
PH = empty((0.0, -0.02, -0.42), (0.12, -0.08, 0.05), parent=c2)
box((0.1, 0.205, 0.012), (0, 0, -0.008), mat((0.05, 0.05, 0.06)), PH, bevel=0.01)
plane(0.092, 0.195, (0, 0, 0.0005), img_mat(os.path.join(UI, "z_phone.png"), 1.0), PH)
box((0.12, 0.09, 0.05), (0.01, -0.1, -0.035), SKIN_A, PH, bevel=0.02)
box((0.1, 0.12, 0.1), (0.02, -0.2, -0.06), mat((0.25, 0.25, 0.32)), PH, bevel=0.03)
visible([o for o in c2.children_recursive if o.type == "MESH"], [(F(4.8), F(7.6))])
yaw_cam([(F(7.6), P0, (-1.0, -0.2, 2.9)), (F(10.5), P0, (-2.0, -0.45, 4.1))], 22, "s2b")
yaw_cam([(F(10.5), P0, (-1.4, -0.4, 3.4)), (F(10.9), (0.25, 1.25, 1.62), (-2.3, 1.3, 1.35)),
         (F(14.8), (0.1, 1.28, 1.62), (-2.3, 1.3, 1.4))], 22, "s3")
yaw_cam([(F(14.8), (-0.95, 1.25, 1.62), (-2.3, 1.3, 1.66)), (F(17.4), (-1.05, 1.25, 1.62), (-2.3, 1.3, 1.67))], 30, "s3b")
yaw_cam([(F(17.4), (-0.85, 1.22, 1.62), (-2.3, 1.3, 1.72)), (F(19.0), (-0.85, 1.22, 1.62), (-2.3, 1.3, 1.55)),
         (F(21.7), (-0.85, 1.22, 1.62), (-2.08, 1.3, 0.22))], 26, "s4")
c5 = yaw_cam([(F(21.7), (-0.85, 1.22, 1.62), (-2.03, 1.31, 0.18)), (F(25.5), (-0.85, 1.22, 1.6), (-2.03, 1.31, 0.16)),
              (F(27.1), (-0.85, 1.22, 1.6), (-2.03, 1.31, 0.18))], 40, "s5")
kf(c5.data, "lens", F(21.7), 38); kf(c5.data, "lens", F(25.5), 44); kf(c5.data, "lens", F(25.75), 62)
keys = []
for k, t in enumerate(np.arange(27.1, 30.31, 1 / 6)):
    u = (t - 27.1) / 3.2
    x = 0.5 + 19.5 * (u * u * (3 - 2 * u) * 0.3 + u * 0.7)
    keys.append((F(t), (x, 1.65 + 0.05 * math.sin(k * 1.3), 1.6 + 0.07 * (k % 2)), (x + 8, 1.2 + 0.3 * math.sin(k * 0.7), 1.45 + 0.08 * ((k + 1) % 2))))
yaw_cam(keys, 20, "s6")
yaw_cam([(F(30.3), (21.5, 1.45, 1.6), (40, 0.5, 1.3)), (F(32.3), (21.9, 1.42, 1.5), (40, 0.6, 1.0))], 26, "s6b")
bk = []
for k, t in enumerate(np.arange(32.3, 37.61, 0.3)):
    up = k % 2
    bk.append((F(t), (22.6, 1.5, 1.1 + 0.05 * up), (23.35, 1.32 - 0.02 * up, 0.0)))
bk += [(F(38.3), (22.6, 1.5, 1.6), (17.0, 1.1, 1.45)), (F(39.9), (22.6, 1.5, 1.6), (12.0, 1.0, 1.4))]
cb = yaw_cam(bk, 22, "sb")
JEANS = mat((0.22, 0.3, 0.5)); JACK = mat((0.25, 0.25, 0.32))
for sx in (-1, 1):
    box((0.15, 0.13, 0.22), (sx * 0.15, -0.36, -0.82), JEANS, cb, bevel=0.04)
    box((0.11, 0.06, 0.09), (sx * 0.15, -0.29, -0.78), SKIN_A, cb, bevel=0.03)
    box((0.085, 0.085, 0.4), (sx * 0.2, -0.2, -0.56), JACK, cb, bevel=0.035, rot=(0.4, sx * 0.12, 0))
    box((0.13, 0.3, 0.1), (22.95, 1.5 + sx * 0.14, 0.17), mat((0.12, 0.12, 0.14)), bevel=0.03, rot=(0, 0, 0))
CBM = [o for o in cb.children_recursive if o.type == "MESH"]
visible(CBM, [(F(32.3), F(37.7))])

yaw_cam([(F(39.9), (22.8, 1.7, 1.65), (21.0, -1.0, 1.6)), (F(41.0), (22.6, 1.5, 1.65), (21.6, -0.6, 1.6)),
         (F(41.6), (22.1, 0.5, 1.72), (21.8, -1.2, 1.7))], 22, "s7")
yaw_cam([(F(41.6), (21.95, -1.0, 1.72), (21.3, -2.2, 1.55)), (F(45.4), (21.88, -1.04, 1.72), (21.35, -2.2, 1.6))], 24, "s7b")
yaw_cam([(F(45.4), (21.75, -1.1, 1.72), (21.62, -2.2, 1.75)), (F(48.2), (21.72, -1.2, 1.72), (21.62, -2.2, 1.8))], 30, "s8")
yaw_cam([(F(48.2), (21.72, -1.2, 1.72), (21.62, -2.2, 1.8)), (F(48.6), (21.4, -1.45, 1.2), (21.2, -2.2, 0.5)),
         (F(49.0), (21.05, -1.6, 0.98), (21.18, -2.2, 0.45)), (F(50.6), (21.02, -1.62, 0.96), (21.18, -2.2, 0.45))], 30, "s9")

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
