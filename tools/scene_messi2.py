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
TL = json.load(open(os.path.join(HERE, "messi_timeline.json")))
T = lambda k: TL[k]
NF = F(36.0)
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


# ====================================================================== POV: Du wachst als Ronaldo auf – v2 (lebendig + Details)
TAN = mat((0.72, 0.5, 0.36))
JERSEY = mat((0.55, 0.76, 0.96))
STRIPE = mat((0.97, 0.97, 0.97))
NAVY = mat((0.08, 0.12, 0.3))
BEARD = mat((0.2, 0.12, 0.07))
RED7 = mat((0.85, 0.12, 0.12))
GOLD = mat((1.0, 0.78, 0.2), emit=0.6)
KEEPER_C = (0.15, 0.75, 0.35)
VOICE = "/home/user/Www/audio/pov_messi/%s.mp3"
VO = {"01": 0.5, "02": 4.0, "03": 7.1, "04": 9.8, "05": 12.9, "06": 18.7, "07": 23.5, "08": 27.2, "09": 31.0}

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

# ------------------------------------------------------------------ SET A: luxury bedroom with sea view (x=0)
M1, M2 = mat((0.93, 0.91, 0.87)), mat((0.82, 0.8, 0.76))
for i in range(10):
    for j in range(9):
        box((1.0, 1.0, 0.05), (-4.5 + i, -3.5 + j, -0.025), M1 if (i + j) % 2 else M2)
WALLW = mat((0.95, 0.92, 0.85)); TRIM = mat((0.99, 0.98, 0.95))
# back wall y=5 with big opening x -1.5..4.5, z 0.7..3.7
box((5.5, 0.2, 4.5), (-4.25 + 0.0, 5.05, 2.25), WALLW)
box((0.6, 0.2, 4.5), (4.8, 5.05, 2.25), WALLW)
box((6.0, 0.2, 0.7), (1.5, 5.05, 0.35), WALLW)
box((6.0, 0.2, 0.8), (1.5, 5.05, 4.1), WALLW)
for x in (-1.5, 1.5, 4.5):
    box((0.1, 0.3, 3.0), (x, 5.0, 2.2), GOLD)
for z in (0.7, 3.7):
    box((6.1, 0.3, 0.1), (1.5, 5.0, z), GOLD)
CUR = mat((0.85, 0.82, 0.75))
for x in (-2.0, 4.9 - 0.05):
    box((0.55, 0.15, 3.9), (x if x < 0 else 4.65, 4.85, 2.2), CUR, bevel=0.07)
box((0.1, 14, 4.5), (-5.05, 0, 2.25), WALLW)
box((0.1, 14, 4.5), (5.05, 0, 2.25), WALLW)
box((14, 0.1, 4.5), (0, -4.05, 2.25), WALLW)
box((10.2, 9.2, 0.1), (0, 0.5, 4.55), mat((0.97, 0.96, 0.93), emit=1.0))
# coffered ceiling trim
for x in np.arange(-4, 5, 2.0):
    box((0.12, 9, 0.12), (x, 0.5, 4.45), TRIM)
for y in np.arange(-3, 5, 2.0):
    box((10, 0.12, 0.12), (0, y, 4.45), TRIM)
# baseboards + wall panel mouldings
for (lx, ly, sx, sy) in ((0, 4.93, 10, 0.04), (0, -3.93, 10, 0.04), (-4.93, 0.5, 0.04, 9), (4.93, 0.5, 0.04, 9)):
    box((sx, sy, 0.15), (lx, ly, 0.075), TRIM)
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
panel(-4.98, -2.4, 1.6, 2.2, 2.0, "x")
panel(-4.98, 3.6, 1.4, 2.2, 2.0, "x")
panel(-1.0, -3.98, 1.4, 2.4, 2.0, "y")
panel(-3.2, -3.98, 1.4, 2.4, 2.0, "y")
# outside: terrace, glass railing, sea, islands, yacht, palms, sky
box((10, 4, 0.1), (1.5, 7.0, 0.6), mat((0.85, 0.75, 0.6)))
for x in np.arange(-1.4, 4.6, 0.6):
    cyl(0.03, 1.0, (x, 8.8, 1.1), GOLD)
box((6.2, 0.06, 0.06), (1.5, 8.8, 1.6), GOLD)
box((6.2, 0.03, 0.9), (1.5, 8.82, 1.12), mat((0.7, 0.88, 0.95), emit=0.8))
box((40, 60, 0.1), (0, 40, -0.4), mat((0.15, 0.55, 0.85), emit=1.0))                 # sea
for k in range(14):
    box((random.uniform(0.6, 1.6), 0.05, 0.02), (random.uniform(-10, 12), random.uniform(12, 35), -0.33), mat((0.85, 0.95, 1.0), emit=1.0))
box((60, 0.1, 30), (0, 70, 10), mat((0.55, 0.8, 1.0), emit=1.0))                      # sky
sphere(2.0, (9, 68, 12), mat((1.0, 0.92, 0.5), emit=1.0))
for cx, cz in ((-8, 13), (3, 16), (12, 9)):
    for k in range(4):
        sphere(1.4 + 0.4 * (k % 2), (cx + k * 1.4, 66, cz + (k % 2) * 0.6), mat((1, 1, 1), emit=1.0), scale=(1.3, 0.4, 0.8))
for ix, iz in ((-9, 1.5), (7, 2.2)):
    sphere(5, (ix, 60, -2.5), mat((0.4, 0.62, 0.4)), scale=(1.8, 0.5, 0.9 * iz / 2))
YACHT = empty((-2.5, 26, -0.3))
box((3.0, 0.9, 0.5), (0, 0, 0.25), mat((0.98, 0.98, 0.98)), YACHT, bevel=0.15)
box((1.6, 0.7, 0.4), (-0.2, 0, 0.7), mat((0.98, 0.98, 0.98)), YACHT, bevel=0.1)
box((1.2, 0.72, 0.15), (-0.2, 0, 0.75), mat((0.2, 0.35, 0.5)), YACHT)
key(YACHT, "location", 0, (-3.5, 26, -0.3)); key(YACHT, "location", F(18), (1.5, 26, -0.3))
PALMS = [palm(-1.0, 9.6, 4.6), palm(4.0, 10.0, 4.0), palm(-4.5, 11.5, 5.0), palm(8.0, 12.0, 4.6)]
for i, p in enumerate(PALMS):
    for k, tt in enumerate(np.arange(0, 18, 1.6)):
        key(p, "rotation_euler", F(tt), (0, 0.025 if (k + i) % 2 else -0.025, 0))
# giant bed with tufted headboard
box((3.6, 3.4, 0.55), (0, -1.0, 0.28), mat((0.3, 0.24, 0.2)), bevel=0.05)
box((3.4, 3.2, 0.35), (0, -1.0, 0.72), mat((0.98, 0.98, 0.98)), bevel=0.12)
box((3.45, 1.4, 0.38), (0, 0.0, 0.74), mat((0.2, 0.3, 0.5)), bevel=0.12)                 # blanket
box((3.47, 0.25, 0.39), (0, -0.55, 0.745), mat((0.95, 0.8, 0.4)), bevel=0.08)            # blanket stripe
HB = mat((0.92, 0.85, 0.7))
box((3.8, 0.3, 2.0), (0, -2.8, 1.0), HB, bevel=0.1)
for i in range(7):
    for j in range(3):
        sphere(0.04, (-1.5 + i * 0.5, -2.64, 1.0 + j * 0.45), GOLD, scale=(1, 0.5, 1), seg=12)
box((3.9, 0.35, 0.15), (0, -2.8, 2.05), GOLD, bevel=0.05)
for sx, c in ((-0.85, (1, 1, 1)), (0.85, (1, 1, 1)), (-0.45, (0.95, 0.8, 0.4)), (0.45, (0.2, 0.3, 0.5))):
    box((1.0 if abs(sx) > 0.6 else 0.6, 0.35 if abs(sx) > 0.6 else 0.25, 0.55 if abs(sx) > 0.6 else 0.4),
        (sx, -2.45 if abs(sx) > 0.6 else -2.2, 1.12 if abs(sx) > 0.6 else 1.02), mat(c), bevel=0.14, rot=(0.25, 0, 0))
# nightstands with lamps, clock, glass
for sx in (-1, 1):
    x = sx * 2.4
    box((0.7, 0.55, 0.6), (x, -2.4, 0.3), mat((0.3, 0.24, 0.2)), bevel=0.03)
    box((0.5, 0.04, 0.15), (x, -2.12, 0.42), GOLD)
    cyl(0.09, 0.4, (x, -2.5, 0.8), GOLD)
    cyl(0.25, 0.32, (x, -2.5, 1.12), mat((1.0, 0.95, 0.8), emit=1.4))
box((0.22, 0.1, 0.13), (-2.2, -2.25, 0.67), mat((0.15, 0.15, 0.17)), bevel=0.02)
text("07:12", 0.055, (-2.2, -2.194, 0.67), mat((1, 0.3, 0.2), emit=2.0), rot=(math.pi / 2, 0, math.pi))
cyl(0.045, 0.14, (2.25, -2.25, 0.67), mat((0.75, 0.9, 1.0)))
box((0.2, 0.03, 0.25), (2.55, -2.35, 0.73), mat((0.25, 0.18, 0.1)), rot=(-0.2, 0, 0))
# rug, ball, sneakers, gym bag, dumbbells
cyl(1.7, 0.02, (0.5, 2.0, 0.01), mat((0.85, 0.8, 0.72)))
cyl(1.4, 0.025, (0.5, 2.0, 0.012), mat((0.75, 0.6, 0.45)))
cyl(1.1, 0.03, (0.5, 2.0, 0.014), mat((0.85, 0.8, 0.72)))
BALL_M = bpy.data.materials.new("ball"); BALL_M.use_nodes = True
nt = BALL_M.node_tree; bsdf = nt.nodes["Principled BSDF"]
vor = nt.nodes.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 2.6
ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation = "CONSTANT"
ramp.color_ramp.elements[0].position = 0.18; ramp.color_ramp.elements[0].color = (0.02, 0.02, 0.02, 1)
ramp.color_ramp.elements[1].position = 0.2; ramp.color_ramp.elements[1].color = (0.95, 0.95, 0.95, 1)
tc = nt.nodes.new("ShaderNodeTexCoord")
nt.links.new(tc.outputs["Object"], vor.inputs["Vector"]); nt.links.new(vor.outputs["Distance"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
sphere(0.11, (-0.9, 2.6, 0.11), BALL_M, seg=32)
for k, (x, y, rz, c) in enumerate(((1.6, 1.0, 0.3, (0.95, 0.3, 0.2)), (1.9, 0.9, 0.5, (0.95, 0.3, 0.2)),
                                    (-1.9, 3.2, -0.4, (0.2, 0.8, 0.6)), (-1.6, 3.3, -0.2, (0.2, 0.8, 0.6)))):
    box((0.11, 0.3, 0.1), (x, y, 0.05), mat(c), bevel=0.04, rot=(0, 0, rz))
    box((0.1, 0.12, 0.04), (x, y, 0.1), WHITE, bevel=0.015, rot=(0, 0, rz))
box((0.8, 0.4, 0.4), (3.3, -1.0 + 0.0, 0.2) if False else (-3.6, -0.6, 0.2), mat((0.15, 0.15, 0.18)), bevel=0.12)
box((0.82, 0.06, 0.06), (-3.6, -0.6, 0.42), mat((0.85, 0.12, 0.12)), bevel=0.02)
for dy in (0.0, 0.5):
    cyl(0.035, 0.35, (-3.0, 0.6 + dy, 0.09), mat((0.6, 0.6, 0.62)), rot=(0, math.pi / 2, 0))
    for sx in (-1, 1):
        cyl(0.09, 0.07, (-3.0 + sx * 0.15, 0.6 + dy, 0.09), mat((0.15, 0.15, 0.17)), rot=(0, math.pi / 2, 0))
# armchair + side table with fruit by the window
box((0.9, 0.9, 0.45), (-3.6, 3.6, 0.25), mat((0.95, 0.8, 0.4)), bevel=0.1)
box((0.9, 0.25, 0.8), (-3.6, 4.0, 0.7), mat((0.95, 0.8, 0.4)), bevel=0.1)
cyl(0.3, 0.04, (-2.7, 3.9, 0.55), mat((0.97, 0.97, 0.97)))
cyl(0.04, 0.55, (-2.7, 3.9, 0.27), GOLD)
for k, c in enumerate([(0.95, 0.2, 0.2), (1.0, 0.8, 0.1), (0.4, 0.8, 0.2)]):
    sphere(0.06, (-2.75 + 0.07 * k, 3.9, 0.63), mat(c))
plant(-4.4, 4.4, 1.3)
plant(4.2, 4.3, 1.1)
plant(4.4, -3.4, 1.2)
# paintings on left wall
for y, z, w, h, c1, c2 in ((-2.4, 2.0, 1.2, 1.6, (0.95, 0.6, 0.2), (0.2, 0.5, 0.8)), (3.6, 2.0, 1.0, 1.6, (0.3, 0.7, 0.5), (0.95, 0.9, 0.4))):
    box((0.05, w, h), (-4.96, y, z), GOLD)
    box((0.05, w - 0.14, h - 0.14), (-4.94, y, z), mat(c2))
    sphere(min(w, h) * 0.25, (-4.92, y - w * 0.12, z + 0.15), mat(c1), scale=(0.2, 1, 1))
    box((0.04, w * 0.6, h * 0.12), (-4.91, y + w * 0.05, z - h * 0.25), mat((0.2, 0.2, 0.25)))
# chandelier
cyl(0.03, 0.8, (0, 0, 4.1), GOLD)
cyl(0.55, 0.06, (0, 0, 3.7), GOLD)
for k in range(10):
    a = k / 10 * math.tau
    sphere(0.08, (math.cos(a) * 0.55, math.sin(a) * 0.55, 3.62), mat((1, 0.97, 0.85), emit=2.0), seg=12)
    sphere(0.05, (math.cos(a) * 0.45, math.sin(a) * 0.45, 3.45), mat((0.85, 0.95, 1.0), emit=1.2), seg=10, scale=(1, 1, 1.6))
# mirror on the left wall
box((0.08, 1.8, 2.8), (-4.95, 1.2, 1.6), GOLD, bevel=0.03)
box((0.05, 1.6, 2.6), (-4.92, 1.2, 1.6), mat((0.72, 0.84, 0.9), emit=1.0))
for k in range(3):
    box((0.03, 0.1, 0.9), (-4.89, 0.7 + k * 0.18, 2.3 - k * 0.1), mat((0.9, 0.96, 1.0), emit=1.0), rot=(0.6, 0, 0))
# closet wall (right side): jerseys, gold balls, trophies, boots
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
    box((0.2, 0.25, 0.06), (4.7, y, 1.06), mat((0.2, 0.15, 0.1)))
box((0.5, 5, 0.06), (4.7, 0.3, 0.35), mat((0.3, 0.2, 0.12)))
BOOTC = [(0.95, 0.3, 0.2), (0.2, 0.8, 0.6), (0.98, 0.85, 0.2), (0.3, 0.5, 0.95), (0.95, 0.95, 0.95)]
for i in range(9):
    y = -1.8 + i * 0.55
    for dy in (-0.07, 0.07):
        box((0.28, 0.1, 0.09), (4.65, y + dy, 0.43), mat(BOOTC[i % 5]), bevel=0.035)
for k in range(5):
    box((0.4, 0.06, 0.06), (4.75, -2.05 + k * 1.1, 3.6), GOLD)   # spot lights strip
# door wall: door with frame, handle, framed jersey, light switch
box((1.1, 0.06, 2.3), (3.6, -3.97, 1.15), mat((0.45, 0.3, 0.2)), bevel=0.02)
for dz in (0.55, 1.6):
    panel(3.6, -3.93, 0.7, 0.7, dz, "y")
box((1.3, 0.1, 0.12), (3.6, -3.97, 2.35), TRIM)
for dx in (-0.6, 0.6):
    box((0.1, 0.1, 2.4), (3.6 + dx, -3.97, 1.2), TRIM)
sphere(0.045, (3.25, -3.9, 1.05), GOLD)
box((0.08, 0.02, 0.12), (2.75, -3.98, 1.25), WHITE)
box((0.9, 0.05, 1.1), (0.6, -3.97, 1.9), GOLD)
box((0.78, 0.05, 0.98), (0.6, -3.95, 1.9), JERSEY)
for dx in (-0.2, 0.2):
    box((0.1, 0.05, 0.98), (0.6 + dx, -3.94, 1.9), STRIPE)
text("10", 0.42, (0.6, -3.91, 1.85), NAVY, rot=(math.pi / 2, 0, math.pi))

# ---- mirror image (that's ME now) – lively
STAR = toon_char((-4.35, 1.2, 0), -math.pi / 2, SKIN_A, (0.2, 0.12, 0.07), (0.55, 0.76, 0.96), (0.08, 0.1, 0.25), hair="bald")
STAR["R"].scale = (0.92, 0.92, 0.92)
styled_hair(STAR, (0.2, 0.12, 0.07))
for sx in (-0.14, 0.0, 0.14):
    box((0.065, 0.02, 0.5), (sx, 0.152, 0.3), STRIPE, STAR["spine"])
text("10", 0.16, (0, 0.165, 0.36), NAVY, STAR["spine"], rot=(math.pi / 2, 0, math.pi))
for k in range(11):                                   # beard along the jaw
    a = -1.25 + k * 0.25
    sphere(0.045, (math.sin(a) * 0.165, math.cos(a) * 0.15 + 0.005, 0.0 + abs(math.sin(a)) * 0.14), BEARD, STAR["head"], scale=(1, 0.6, 1), seg=14)
box((0.11, 0.03, 0.025), (0, 0.168, 0.125), BEARD, STAR["head"], bevel=0.012)   # moustache
blob(STAR["R"])
s3, s4 = F(T("s3")), F(T("s4"))
ENV3 = envelope(VOICE % "03", VO["03"])
lipsync(STAR, ENV3, s3, s4)
idle(STAR, s3, s4, 0.02, seed=5, blinks=False)
brows(STAR, s3, -0.013); eyes_scale(STAR, s3, 1.0)
blink(STAR, s3 + 6)
brows(STAR, F(7.3), -0.023, -0.1)                                     # "Moment." – inspecting, frown
kf(STAR["spine"], "rotation_euler", F(7.5), (0.08, 0, 0))
kf(STAR["head"], "rotation_euler", F(7.7), (0, 0.15, 0)); kf(STAR["head"], "rotation_euler", F(8.0), (0, -0.12, 0))
eyes_scale(STAR, F(8.0), 0.8)
eyes_scale(STAR, F(8.22), 1.25, 1.1); brows(STAR, F(8.22), 0.045, 0.08)   # "DAS bin ich?!" – shock
kf(STAR["head"], "rotation_euler", F(8.22), (-0.08, 0, 0))
kf(STAR["spine"], "rotation_euler", F(8.22), (-0.06, 0, 0))
arm(STAR, "L", F(8.1), (0.1, 0.1, 0), (0.2, 0, 0)); arm(STAR, "R", F(8.1), (0.1, -0.1, 0), (0.2, 0, 0))
arm(STAR, "L", F(8.5), (0.55, -0.35, 0), (2.15, 0, 0)); arm(STAR, "R", F(8.5), (0.55, 0.35, 0), (2.15, 0, 0))  # hands to cheeks
arm(STAR, "L", s4, (0.55, -0.35, 0), (2.2, 0, 0)); arm(STAR, "R", s4, (0.55, 0.35, 0), (2.2, 0, 0))
visible(STAR["R"].children_recursive + [STAR["R"]], [(s3 - 2, s4 + 1)]) if False else None

# ---- assistant at the door – lively
s6, s7 = F(T("s6")), F(T("s7"))
ASS = toon_char((3.6, -3.2, 0), 0.35, SKIN_A, (0.35, 0.2, 0.08), (0.2, 0.35, 0.75), (0.15, 0.15, 0.2), hair="spiky")
blob(ASS["R"])
TAB = empty((0, 0.06, -0.3), (1.2, 0, 0), parent=ASS["elL"])
box((0.26, 0.02, 0.34), (0, 0.03, 0), mat((0.1, 0.1, 0.12)), TAB, bevel=0.01)
box((0.22, 0.02, 0.29), (0, 0.042, 0), mat((0.4, 0.7, 0.95), emit=1.2), TAB)
ENV6 = envelope(VOICE % "06", VO["06"])
walk(ASS, s6, s6 + 12, (3.6, -3.2, 0), (3.5, -2.85, 0), 0.35)
arm(ASS, "L", s6 + 14, (0.5, 0, -0.2), (1.2, 0, 0))
lipsync(ASS, ENV6, s6, s7)
idle(ASS, s6 + 14, s7, 0.02, seed=3, blinks=False)
brows(ASS, s6, 0.04); eyes_scale(ASS, s6, 1.1)
arm(ASS, "R", F(19.0), (0.05, 0, 0), (0.1, 0, 0))
for k, t in enumerate((19.3, 19.55, 19.8, 20.05)):                    # taps the tablet: "in einer Stunde"
    arm(ASS, "R", F(t), (0.6, 0, 0.45), (1.3 if k % 2 else 1.05, 0, 0))
brows(ASS, F(19.9), 0.0, -0.12)
kf(ASS["head"], "rotation_euler", F(20.3), (0.08, 0, 0)); kf(ASS["head"], "rotation_euler", F(21.1), (-0.03, 0, 0))
arm(ASS, "L", F(20.75), (0.5, 0, -0.2), (1.2, 0, 0)); arm(ASS, "R", F(20.75), (0.3, 0.2, 0), (0.4, 0, 0))
arm(ASS, "L", F(21.1), (0.5, 1.05, 0), (0.7, 0, 0)); arm(ASS, "R", F(21.1), (0.5, -1.15, 0), (0.6, 0, 0))  # arms wide
arm(ASS, "L", F(22.8), (0.55, 1.15, 0), (0.7, 0, 0)); arm(ASS, "R", F(22.8), (0.55, -1.25, 0), (0.7, 0, 0))
brows(ASS, F(21.0), 0.05, 0.05); eyes_scale(ASS, F(21.0), 1.2, 1.08)
for k, t in enumerate(np.arange(21.1, 22.9, 0.3)):
    kf(ASS["R"], "location", F(t), (3.5, -2.85, 0.04 if k % 2 else 0.0))
    kf(ASS["head"], "rotation_euler", F(t), (0.05 if k % 2 else -0.03, 0, 0.06 if k % 2 else -0.06))
kf(ASS["R"], "location", F(23.0), (3.5, -2.85, 0.0))
eyes_scale(ASS, F(22.8), 1.0)
blink(ASS, F(23.0))

# camera rigs ---------------------------------------------------------------
yaw_cam([(F(0.0), (0, -1.6, 1.15), (0, -1.2, 4.5)), (F(1.6), (0, -1.6, 1.15), (0.2, 0.5, 4.2)),
         (F(2.8), (0, -1.4, 1.6), (0.5, 4.9, 1.8)), (F(T("s2")), (0.1, -1.3, 1.65), (1.0, 4.9, 1.7))], 20, "s1")
# S2: my hand touches my new beard (beard visible at the bottom of the view)
c2 = yaw_cam([(F(T("s2")), (0.3, -0.8, 1.7), (0.3, 0.2, 0.9)), (F(T("s3")), (0.3, -0.8, 1.7), (0.35, 0.25, 0.9))], 22, "s2")
A = empty((0.1, -0.17, -0.36), (math.radians(-60), 0, 0.5), parent=c2)
box((0.09, 0.36, 0.09), (0, 0, 0), SKIN_A, A, bevel=0.035)
box((0.1, 0.2, 0.1), (0, 0.14, 0), JERSEY, A, bevel=0.035)
Hd = empty((0, -0.2, 0), parent=A)
box((0.1, 0.09, 0.04), (0, -0.03, 0), SKIN_A, Hd, bevel=0.02)
FINGERS = []
for k in range(4):
    fg = empty((-0.036 + k * 0.024, -0.07, 0), parent=Hd)
    box((0.02, 0.065, 0.022), (0, -0.03, 0), SKIN_A, fg, bevel=0.009)
    FINGERS.append(fg)
for k in range(9):
    sphere(0.032, (-0.12 + k * 0.03, -0.12 - (k % 2) * 0.012, -0.235 + (k % 3) * 0.006), BEARD, c2, seg=12)
for k, t in enumerate(np.arange(T("s2"), T("s3"), 0.3)):
    for fg in FINGERS:
        key(fg, "rotation_euler", F(t), (0.9 if k % 2 else 0.2, 0, 0))
    key(Hd, "rotation_euler", F(t), (0, 0.25 if k % 2 else -0.15, 0))
yaw_cam([(F(T("s3")), (-2.0, 1.2, 1.65), (-4.9, 1.2, 1.5)), (F(T("s4")), (-3.0, 1.2, 1.62), (-4.9, 1.2, 1.55))], 30, "s3")
c4 = yaw_cam([(F(T("s4")), (-1.0, 0.0, 1.6), (-1.0, 2.0, 0.9)), (F(T("s5")), (-1.0, 0.05, 1.6), (-1.0, 2.0, 0.92))], 24, "s4")
PH = empty((0.0, -0.045, -0.29), (math.radians(-8), 0, 0), parent=c4)
box((0.078, 0.162, 0.009), (0, 0, 0), mat((0.05, 0.05, 0.06)), PH, bevel=0.006)
plane(0.071, 0.153, (0, 0, 0.0047), img_mat(os.path.join(UI, "m_phone.png"), 1.3), PH)
for sx in (-1, 1):
    box((0.034, 0.1, 0.034), (sx * 0.05, -0.06, -0.29), TAN, c4, bevel=0.012, rot=(math.radians(-8), 0, 0))
    box((0.065, 0.2, 0.065), (sx * 0.07, -0.2, -0.3), JERSEY, c4, bevel=0.02, rot=(math.radians(-25), 0, sx * -0.15))
yaw_cam([(F(T("s5")), (2.6, -1.8, 1.7), (4.7, -1.4, 1.8)), (F(T("s6")), (2.6, 1.6, 1.8), (4.7, 2.0, 2.4))], 26, "s5")
yaw_cam([(F(T("s6")), (2.3, -0.5, 1.65), (3.5, -2.85, 1.35)), (F(T("s7")), (2.45, -0.9, 1.65), (3.5, -2.85, 1.38))], 24, "s6")
visible([o for o in c2.children_recursive if o.type == "MESH"], [(F(T("s2")), F(T("s3")))])
visible([o for o in c4.children_recursive if o.type == "MESH"], [(F(T("s4")), F(T("s5")))])

# ------------------------------------------------------------------ SET B: stadium tunnel (x=60)
XT = 60
TILE1, TILE2 = mat((0.55, 0.57, 0.62)), mat((0.5, 0.52, 0.57))
box((3.2, 22, 0.1), (XT, 8, -0.05), mat((0.25, 0.4, 0.3)))
box((1.0, 22, 0.02), (XT, 8, 0.005), mat((0.2, 0.32, 0.24)))
for side in (-1, 1):
    for k in range(11):
        box((0.1, 2.0, 3), (XT + side * 1.6, -2 + k * 2, 1.5), TILE1 if k % 2 else TILE2)
    box((0.06, 22, 0.25), (XT + side * 1.54, 8, 1.1), mat((0.85, 0.15, 0.15)))      # red stripe
    for k, c in enumerate([(0.95, 0.8, 0.2), (0.3, 0.6, 0.95), (0.95, 0.4, 0.3)]):
        y = 2 + k * 4.5 + (1.5 if side > 0 else 0)
        box((0.05, 1.0, 1.4), (XT + side * 1.53, y, 1.9), mat((0.97, 0.97, 0.97)))
        box((0.05, 0.8, 0.9), (XT + side * 1.51, y, 2.0), mat(c))
        sphere(0.18, (XT + side * 1.49, y, 2.05), mat((0.97, 0.97, 0.97)), scale=(0.2, 1, 1))
box((3.2, 22, 0.1), (XT, 8, 3.0), mat((0.45, 0.46, 0.5)))
for dx in (-0.9, -0.6, 0.8):
    cyl(0.06, 22, (XT + dx, 8, 2.85), mat((0.6, 0.6, 0.62)), rot=(math.pi / 2, 0, 0))
box((3.2, 0.1, 3), (XT, 19, 1.5), mat((1, 1, 1), emit=6))
for y in range(0, 18, 3):
    box((0.4, 1.2, 0.05), (XT, y, 2.94), mat((1, 1, 0.95), emit=2.5))
box((0.5, 2.5, 0.08), (XT - 1.3, 4.0, 0.45), mat((0.45, 0.3, 0.2)))                      # bench
for dy in (-1.0, 1.0):
    box((0.4, 0.08, 0.45), (XT - 1.3, 4.0 + dy, 0.22), mat((0.3, 0.3, 0.32)))
box((0.12, 0.3, 0.2), (XT - 1.3, 3.5, 0.55), mat((0.2, 0.2, 0.25)), bevel=0.04)          # bottle
NET = empty((XT + 1.2, 6.5, 0))
for k in range(6):
    sphere(0.11, (0.1 * (k % 2), 0.12 * (k % 3), 0.15 + 0.2 * (k // 2)), BALL_M, NET, seg=20)
cyl(0.25, 0.75, (0, 0.1, 0.35), mat((0.15, 0.15, 0.17)), NET) if False else None
for k in range(3):
    cyl(0.1, 0.25, (XT + 1.25, 9.5 + k * 0.35, 0.125), mat((1.0, 0.5, 0.1)))               # cones
# teammates walking ahead towards the light + referee
s7, s8 = F(T("s7")), F(T("s8"))
MATES = []
for k, (x0, y0, c, num) in enumerate(((-0.55, 3.4, (0.55, 0.76, 0.96), "7"), (0.6, 4.6, (0.55, 0.76, 0.96), "4"),
                                      (-0.2, 6.0, (0.1, 0.1, 0.12), ""))):
    M = toon_char((XT + x0, y0, 0), 0.0, [SKIN_A, SKIN_B, SKIN_C][k], (0.1, 0.06, 0.03), c, (0.1, 0.1, 0.12) if k < 2 else (0.1, 0.1, 0.12), hair=["spiky", "bun", "bald"][k])
    if num:
        chest_number(M, num, NAVY)
    blob(M["R"])
    walk(M, s7, s8, (XT + x0, y0, 0), (XT + x0, y0 + 6.5, 0), 0.0, step=7 + k)
    MATES.append(M)

yaw_cam([(F(T("s7")), (XT, 0.0, 1.65), (XT, 18, 1.5)), (F(T("s8")), (XT, 5.0, 1.65), (XT, 18, 1.5))], 24, "s7")

# ------------------------------------------------------------------ SET C: stadium + penalty (x=120)
XS = 120
for i in range(16):
    box((40, 2.5, 0.1), (XS, -10 + i * 2.5, -0.05), mat((0.18, 0.55, 0.2) if i % 2 else (0.22, 0.62, 0.24)))
LINE = mat((1, 1, 1), emit=0.5)
box((16.5, 0.08, 0.02), (XS, 12, 0.01), LINE)
box((16.5, 0.08, 0.02), (XS, 1.0 - 0.0 - 0.0, 0.01), LINE)
box((0.08, 11, 0.02), (XS - 8.25, 6.5, 0.01), LINE)
box((0.08, 11, 0.02), (XS + 8.25, 6.5, 0.01), LINE)
box((7.32 + 3.66, 0.08, 0.02), (XS, 6.5, 0.01), LINE)
for dx in (-5.5, 5.5):
    box((0.08, 5.5, 0.02), (XS + dx, 9.25, 0.01), LINE)
for k in range(15):                                            # penalty arc
    a = math.radians(-50 + k * 100 / 14)
    box((0.28, 0.08, 0.02), (XS + math.sin(a) * 2.6, 1.0 - math.cos(a) * 2.6 + 0.0 + 5.0 * 0 , 0.012), LINE, rot=(0, 0, -a))
pass
for fx in (-16, 16):                                          # corner flags
    cyl(0.03, 1.5, (XS + fx, 12, 0.75), mat((0.97, 0.97, 0.97)))
    box((0.4, 0.02, 0.3), (XS + fx + 0.2, 12, 1.35), mat((0.98, 0.85, 0.15)))
GW = mat((0.97, 0.97, 0.97))
for gx in (-3.66, 3.66):
    cyl(0.07, 2.44, (XS + gx, 12, 1.22), GW)
cyl(0.07, 7.4, (XS, 12, 2.44), GW, rot=(0, math.pi / 2, 0))
bpy.ops.mesh.primitive_grid_add(x_subdivisions=30, y_subdivisions=12, size=1, location=(XS, 13.2, 1.22), rotation=(math.pi / 2, 0, 0))
net = bpy.context.active_object
net.scale = (7.4, 2.44, 1)
net.modifiers.new("wf", "WIREFRAME").thickness = 0.012
net.data.materials.append(GW)
sphere(0.11, (XS, -6.0, 0.11), BALL_M, seg=32)
WALLP = []
for k, wx in enumerate((-0.9, -0.3, 0.3, 0.9)):
    Wp = toon_char((XS + wx, 3.2, 0), math.pi, [SKIN_A, SKIN_B, SKIN_C][k % 3], (0.05, 0.03, 0.02), (0.85, 0.15, 0.15), (0.1, 0.1, 0.12), hair=["spiky", "bald", "spiky", "bun"][k])
    chest_number(Wp, str(4 + k), STRIPE, back=False)
    blob(Wp["R"], m=mat((0.12, 0.38, 0.14)))
    WALLP.append(Wp)
# ad boards (no brands)
ADS = [("TOR!", (0.9, 0.15, 0.15)), ("FUSSBALL", (0.15, 0.35, 0.85)), ("10", (0.95, 0.75, 0.1)), ("FINALE", (0.15, 0.6, 0.3))]
for k in range(9):
    txt, c = ADS[k % 4]
    x = XS - 18 + k * 4.5
    box((4.4, 0.15, 0.9), (x, 15.5, 0.45), mat(c, emit=1.0))
    text(txt, 0.5, (x, 15.41, 0.45), mat((1, 1, 1), emit=1.5), rot=(math.pi / 2, 0, 0))
# stands with a real crowd (bodies + heads, some jumping)
random.seed(3)
CROWD_COLS = [(0.9, 0.15, 0.15), (0.95, 0.95, 0.95), (0.2, 0.4, 0.9), (0.95, 0.8, 0.2), (0.15, 0.6, 0.3)]
crowd_mats = [mat(c) for c in CROWD_COLS]
heads = [SKIN_A, SKIN_B, SKIN_C]
s8, s9, se = F(T("s8")), F(T("s9")), F(T("end"))
for row in range(9):
    y = 17 + row * 1.0; z = 0.8 + row * 0.75
    box((44, 1.0, 0.75), (XS, y, z - 0.37), mat((0.3, 0.3, 0.34)))
    for k in range(40):
        P = empty((XS - 20 + k * 1.02 + random.uniform(-0.15, 0.15), y - 0.1, z))
        box((0.42, 0.3, 0.42), (0, 0, 0.21), random.choice(crowd_mats), P, bevel=0.1)
        sphere(0.15, (0, 0, 0.55), random.choice(heads), P, seg=10)
        if random.random() < 0.35:
            arm_o = box((0.08, 0.08, 0.35), (random.choice((-0.25, 0.25)), 0, 0.6), P.children[0].data.materials[0], P, bevel=0.03)
            ph = random.uniform(0, 0.4)
            for kk, t in enumerate(np.arange(T("s8") + ph, T("end"), 0.4)):
                key(P, "location", F(t), (P.location.x, P.location.y, z + (0.18 if kk % 2 else 0.0)))
# flags in the crowd
for k in range(6):
    fl = empty((XS - 15 + k * 6, 18 + (k % 3) * 2.5, 1.8 + (k % 3) * 1.9))
    cyl(0.03, 1.6, (0, 0, 0.8), mat((0.3, 0.3, 0.3)), fl)
    box((0.9, 0.03, 0.6), (0.45, 0, 1.3), crowd_mats[k % 5], fl)
    for kk, t in enumerate(np.arange(T("s8"), T("end"), 0.5)):
        key(fl, "rotation_euler", F(t), (0, 0.25 if (kk + k) % 2 else -0.25, 0))
# big screen + floodlights
box((8, 0.3, 4.5), (XS, 28, 10), mat((0.1, 0.1, 0.12)))
box((7.5, 0.1, 4.0), (XS, 27.8, 10), mat((0.12, 0.3, 0.7), emit=1.2))
text("FREISTOSS", 1.0, (XS, 27.7, 10), mat((1, 0.9, 0.2), emit=2), rot=(math.pi / 2, 0, 0))
for fx in (-16, 16):
    box((0.4, 0.4, 14), (XS + fx, 30, 7), mat((0.4, 0.4, 0.42)))
    box((3, 0.3, 1.2), (XS + fx, 29.7, 14), mat((1, 1, 0.95), emit=8))
# goalkeeper – lively, bouncing, focused
KP = toon_char((XS, 11.6, 0), math.pi, SKIN_B, (0.02, 0.02, 0.02), KEEPER_C, (0.1, 0.1, 0.12), hair="spiky")
chest_number(KP, "1", mat((0.05, 0.05, 0.05)), back=False)
blob(KP["R"], m=mat((0.12, 0.38, 0.14)))
for side in ("L", "R"):
    for k in range(0, 1):
        pass
brows(KP, s8, -0.01, -0.13)
idle(KP, s8, se, 0.02, seed=11)
for k, t in enumerate(np.arange(T("s8"), T("end"), 0.42)):
    kf(KP["R"], "location", F(t), (XS + (0.3 if k % 2 else -0.3), 11.6, 0.05 if k % 4 == 1 else 0.0))
    arm(KP, "L", F(t), (0.3, 1.0 if k % 2 else 0.8, 0), (0.5, 0, 0))
    arm(KP, "R", F(t), (0.3, -1.0 if k % 2 else -0.8, 0), (0.5, 0, 0))
kf(KP["mouth"], "scale", s8, (0.7, 1, 0.1))
kf(KP["mouth"], "scale", F(28.0), (0.9, 1, 0.45)); kf(KP["mouth"], "scale", F(28.6), (0.9, 1, 0.45)); kf(KP["mouth"], "scale", F(28.8), (0.7, 1, 0.1))
# referee + players outside the box
REF = toon_char((XS + 3.4, -2.0, 0), math.pi * 0.85, SKIN_C, (0.05, 0.05, 0.05), (0.1, 0.1, 0.12), (0.1, 0.1, 0.12), hair="bald")
blob(REF["R"], m=mat((0.12, 0.38, 0.14)))
cyl(0.015, 0.05, (0, 0.2, 0.06), mat((0.75, 0.75, 0.78)), REF["head"], rot=(math.pi / 2, 0, 0))
idle(REF, s8, se, 0.02, seed=12)
arm(REF, "R", s8, (0.2, 0, 0), (0.2, 0, 0)); arm(REF, "R", F(T("s9")), (2.6, 0, 0), (0.2, 0, 0))
for k, (px, py, c) in enumerate(((-6.5, 0.2, (0.96, 0.96, 0.96)), (-7.8, 1.5, (0.9, 0.15, 0.15)), (6.8, 0.6, (0.9, 0.15, 0.15)), (8.2, -0.4, (0.96, 0.96, 0.96)))):
    Pl = toon_char((XS + px, py, 0), math.pi * (0.9 if px < 0 else 1.1), [SKIN_A, SKIN_B, SKIN_C, SKIN_A][k], (0.1, 0.06, 0.03), c, (0.1, 0.1, 0.12), hair=["spiky", "bald", "bun", "spiky"][k])
    blob(Pl["R"], m=mat((0.12, 0.38, 0.14)))
    idle(Pl, s8, se, 0.03, seed=20 + k)
    arm(Pl, "L", s8, (0, 0.2, 0), (0.6, 0, 0)); arm(Pl, "R", s8, (0, -0.2, 0), (0.6, 0, 0))
for k, Wp in enumerate(WALLP):
    brows(Wp, s8, -0.01, -0.12)
    idle(Wp, s8, se, 0.02, seed=40 + k)
    arm(Wp, "L", s8, (0.45, -0.35, 0), (1.3, 0, 0)); arm(Wp, "R", s8, (0.45, 0.35, 0), (1.3, 0, 0))   # hands protecting
    for kk, t in enumerate(np.arange(T("s8") + 0.1 * k, T("end"), 0.5)):
        kf(Wp["R"], "location", F(t), (XS + (-0.9, -0.3, 0.3, 0.9)[k], 3.2, 0.03 if kk % 2 else 0.0))
W.node_tree.nodes["Background"].inputs["Color"].default_value = (0.02, 0.03, 0.08, 1)
yaw_cam([(F(T("s8")), (XS + 1.0, -10.0, 1.9), (XS, 12, 1.2)), (F(T("s9")), (XS + 0.6, -9.2, 1.9), (XS, 12, 1.2))], 20, "s8")
c9 = yaw_cam([(F(T("s9")), (XS, -7.0, 1.55), (XS, -6.05, 0.0)), (F(T("s9") + 2.0), (XS, -6.95, 1.55), (XS, -3.5, 0.4)),
              (F(T("end")), (XS, -6.6, 1.45), (XS, 12, 1.4))], 24, "s9")
for sx in (-1, 1):
    box((0.12, 0.3, 0.1), (sx * 0.14, -0.55, -1.0), mat((0.08, 0.08, 0.08)), c9, bevel=0.03, rot=(math.radians(-55), 0, 0))
    box((0.06, 0.2, 0.02), (sx * 0.14, -0.55, -0.94), mat((0.95, 0.75, 0.1)), c9, rot=(math.radians(-55), 0, 0))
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
