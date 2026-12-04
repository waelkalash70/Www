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


# ====================================================================== TEST: lebendige Figur + volle Villa
import numpy as np, subprocess
FPS = 24
F = lambda t: int(round(t * FPS))
NF = F(9.0)
RNG = random.Random(7)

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

ENV_A = envelope("/home/user/Www/audio/pov_ronaldo/06.mp3", 0.6)   # assistant
ENV_ME = envelope("/home/user/Www/audio/pov_ronaldo/07.mp3", 5.7)  # me (thoughts)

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
        sphere(0.055, (0, 0, 0), WHITE, e, scale=(1, 0.45, 1.2))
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

# ------------------------------------------------------------------ villa living room (full of detail)
WOOD1, WOOD2 = mat((0.62, 0.42, 0.25)), mat((0.55, 0.36, 0.21))
for i in range(34):
    x = -4.1 + i * 0.25
    box((0.245, 10.4, 0.04), (x, 4.0, -0.02), WOOD1 if i % 2 else WOOD2)
CREAM, SAGE, TRIM = mat((0.95, 0.9, 0.78)), mat((0.62, 0.74, 0.62)), mat((0.97, 0.97, 0.95))
# back wall y=9 with big window x -2.6..0.6, z 0.9..2.6
box((1.5, 0.2, 3.3), (-3.35, 9.1, 1.65), CREAM)
box((3.4, 0.2, 3.3), (2.3, 9.1, 1.65), CREAM)
box((3.2, 0.2, 0.9), (-1.0, 9.1, 0.45), CREAM)
box((3.2, 0.2, 0.7), (-1.0, 9.1, 2.95), CREAM)
for x in (-2.6, -1.0, 0.6):
    box((0.08, 0.26, 1.72), (x, 9.0, 1.75), TRIM)
for z in (0.9, 2.6):
    box((3.28, 0.26, 0.08), (-1.0, 9.0, z), TRIM)
box((3.4, 0.4, 0.06), (-1.0, 8.85, 0.86), TRIM)  # sill
# curtains
CUR = mat((0.85, 0.3, 0.3))
for x in (-2.95, 0.95):
    box((0.4, 0.12, 2.3), (x, 8.85, 1.65), CUR, bevel=0.05)
box((4.4, 0.1, 0.08), (-1.0, 8.82, 2.86), mat((0.3, 0.25, 0.2)))
# outside: sky, sun, clouds, hills, trees
SKY = mat((0.55, 0.78, 1.0), emit=1.0)
box((40, 0.1, 20), (0, 28, 6), SKY)
sphere(1.2, (6, 27, 9), mat((1.0, 0.9, 0.4), emit=1.0))
for cx, cz in ((-6, 8), (2, 10), (-1, 6.5)):
    for k in range(4):
        sphere(0.9 + 0.3 * (k % 2), (cx + k * 0.9, 26, cz + (k % 2) * 0.4), mat((1, 1, 1), emit=1.0), scale=(1.3, 0.5, 0.8))
HILL = mat((0.45, 0.72, 0.38))
for hx, hr in ((-8, 9), (5, 11), (-1, 7)):
    sphere(hr, (hx, 24, -hr * 0.55), HILL, scale=(1.6, 0.4, 1))
TRUNK, LEAF, LEAF2 = mat((0.45, 0.3, 0.18)), mat((0.3, 0.62, 0.3)), mat((0.38, 0.7, 0.32))
TREES = []
for tx, ty in ((-5, 14), (-2.2, 12.5), (0.4, 15), (2.5, 13), (-3.5, 18), (4.5, 17)):
    t = empty((tx, ty, 0))
    cyl(0.18, 2.4, (0, 0, 1.2), TRUNK, t)
    for k in range(3):
        sphere(1.0 - 0.2 * k, (0.3 * (k - 1), 0, 2.6 + 0.7 * k), LEAF if k % 2 else LEAF2, t)
    TREES.append(t)
box((40, 30, 0.1), (0, 22, -0.06), mat((0.4, 0.68, 0.35)))
# side walls
box((0.2, 10.4, 3.3), (-4.1, 4.0, 1.65), SAGE)
box((0.2, 10.4, 3.3), (4.1, 4.0, 1.65), CREAM)
box((8.4, 10.4, 0.1), (0, 4.0, 3.3), mat((0.9, 0.88, 0.84), emit=1.0))
for x in (-2.0, 0.0, 2.0):
    for y in (3.0, 6.5):
        cyl(0.16, 0.02, (x, y, 3.245), mat((1, 0.97, 0.85), emit=1.5))
# wainscot bands
box((0.06, 10.4, 0.12), (-3.98, 4.0, 1.0), TRIM)
box((8.0, 0.06, 0.12), (0, 8.98, 0.12), TRIM)
box((0.06, 10.4, 0.12), (3.98, 4.0, 0.12), TRIM)
# rug
box((3.2, 2.4, 0.02), (-1.0, 4.8, 0.01), mat((0.75, 0.25, 0.28)))
box((2.8, 2.0, 0.025), (-1.0, 4.8, 0.012), mat((0.95, 0.82, 0.55)))
box((2.4, 1.6, 0.03), (-1.0, 4.8, 0.014), mat((0.75, 0.25, 0.28)))
# sofa (along left wall, facing +X)
SOF = mat((0.25, 0.42, 0.7))
box((0.95, 2.6, 0.45), (-3.3, 5.0, 0.25), SOF, bevel=0.08)
box((0.3, 2.6, 0.6), (-3.65, 5.0, 0.7), SOF, bevel=0.1)
for y in (3.8, 6.2):
    box((0.95, 0.25, 0.65), (-3.3, y, 0.35), SOF, bevel=0.08)
for y, c in ((4.4, (0.98, 0.8, 0.3)), (5.3, (0.95, 0.5, 0.4)), (5.9, (0.98, 0.95, 0.9))):
    box((0.18, 0.45, 0.42), (-3.42, y, 0.72), mat(c), bevel=0.08, rot=(0, -0.25, 0))
# cat on sofa
CAT = mat((0.95, 0.6, 0.25))
cat = empty((-3.15, 4.6, 0.5))
sphere(0.2, (0, 0, 0.1), CAT, cat, scale=(0.8, 1.2, 0.7))
sphere(0.13, (0, -0.23, 0.22), CAT, cat)
for sx in (-1, 1):
    sphere(0.05, (sx * 0.07, -0.25, 0.33), CAT, cat, scale=(0.7, 0.5, 1.2))
    sphere(0.025, (sx * 0.05, -0.34, 0.24), BLACK, cat, scale=(1, 0.5, 1.2))
tail = empty((0, 0.22, 0.1), parent=cat)
box((0.05, 0.05, 0.35), (0, 0, 0.16), CAT, tail, bevel=0.02)
# coffee table + stuff
box((1.0, 1.4, 0.06), (-1.9, 5.0, 0.42), mat((0.4, 0.27, 0.17)), bevel=0.02)
for sx in (-1, 1):
    for sy in (-1, 1):
        box((0.06, 0.06, 0.4), (-1.9 + sx * 0.42, 5.0 + sy * 0.62, 0.2), mat((0.3, 0.2, 0.12)))
cyl(0.18, 0.08, (-1.9, 4.7, 0.49), mat((0.9, 0.9, 0.92)))
for k, c in enumerate([(0.95, 0.2, 0.2), (1.0, 0.8, 0.1), (0.4, 0.8, 0.2), (1.0, 0.55, 0.1)]):
    sphere(0.06, (-1.95 + 0.07 * (k % 2), 4.65 + 0.07 * (k // 2), 0.57), mat(c))
for k, c in enumerate([(0.2, 0.4, 0.8), (0.9, 0.3, 0.3), (0.2, 0.7, 0.5)]):
    box((0.28, 0.2, 0.04), (-1.85, 5.35, 0.47 + 0.04 * k), mat(c), rot=(0, 0, 0.2 * k))
cyl(0.045, 0.1, (-1.7, 5.0, 0.5), mat((0.95, 0.95, 0.95)))
# floor lamp
cyl(0.02, 1.6, (-3.6, 6.8, 0.8), mat((0.2, 0.2, 0.22)))
cyl(0.18, 0.04, (-3.6, 6.8, 0.02), mat((0.2, 0.2, 0.22)))
cyl(0.22, 0.3, (-3.6, 6.8, 1.7), mat((1.0, 0.92, 0.7), emit=1.2))
# paintings on left wall
for y, z, w, h, cols in ((4.2, 1.9, 0.9, 0.7, [(0.95, 0.6, 0.2), (0.2, 0.5, 0.8)]),
                         (5.6, 2.0, 1.1, 0.8, [(0.3, 0.7, 0.5), (0.95, 0.9, 0.4)]),
                         (7.4, 1.7, 0.6, 0.8, [(0.85, 0.3, 0.4), (0.98, 0.98, 0.95)])):
    box((0.05, w, h), (-3.97, y, z), mat((0.25, 0.18, 0.1)))
    box((0.05, w - 0.12, h - 0.12), (-3.95, y, z), mat(cols[1]))
    sphere(min(w, h) * 0.25, (-3.93, y - w * 0.15, z + 0.05), mat(cols[0]), scale=(0.2, 1, 1))
    box((0.04, w * 0.5, h * 0.18), (-3.92, y + w * 0.12, z - h * 0.2), mat((0.2, 0.2, 0.25)))
# bookshelf on back wall left of window (x -3.9..-2.85)
SHELF = mat((0.45, 0.3, 0.18))
box((1.0, 0.35, 2.4), (-3.35, 8.8, 1.2), SHELF)
BOOKC = [(0.85, 0.2, 0.2), (0.2, 0.4, 0.8), (0.95, 0.75, 0.2), (0.3, 0.65, 0.35), (0.6, 0.3, 0.7), (0.95, 0.95, 0.9), (0.2, 0.2, 0.25)]
r = random.Random(3)
for z in (0.35, 0.9, 1.45, 2.0):
    box((0.94, 0.3, 0.03), (-3.35, 8.6, z - 0.02), mat((0.55, 0.38, 0.22)))
    x = -3.8
    while x < -2.95:
        bw, bh = r.uniform(0.05, 0.09), r.uniform(0.3, 0.45)
        box((bw, 0.22, bh), (x + bw / 2, 8.58, z + bh / 2), mat(r.choice(BOOKC)), rot=(0, r.choice([0, 0, 0, 0.25]), 0))
        x += bw + 0.008
# trophy cabinet right of window
box((1.4, 0.4, 0.05), (1.6, 8.8, 1.3), SHELF)
box((1.4, 0.4, 0.05), (1.6, 8.8, 1.9), SHELF)
GOLD2 = mat((1.0, 0.8, 0.2), emit=0.5)
for k, x in enumerate((1.1, 1.6, 2.1)):
    for zz in (1.33, 1.93):
        cyl(0.05, 0.08, (x, 8.75, zz + 0.04), mat((0.3, 0.2, 0.15)))
        cyl(0.025, 0.12, (x, 8.75, zz + 0.14), GOLD2)
        sphere(0.09 if (k + int(zz)) % 2 else 0.07, (x, 8.75, zz + 0.28), GOLD2, scale=(1, 1, 1.2))
# framed "7" jersey
box((0.9, 0.05, 1.0), (1.6, 8.97, 2.6) if False else (3.0, 8.97, 2.2), mat((0.25, 0.18, 0.1)))
box((0.78, 0.05, 0.88), (3.0, 8.94, 2.2), mat((0.96, 0.96, 0.96)))
text("7", 0.5, (3.0, 8.9, 2.15), mat((0.85, 0.12, 0.12)), rot=(math.pi / 2, 0, 0))
# clock
cyl(0.22, 0.04, (0.0, 8.97, 2.95 - 0.1), mat((0.98, 0.98, 0.98)), rot=(math.pi / 2, 0, 0))
# kitchen on right side: counter along x=3.3
box((0.7, 3.2, 0.9), (3.6, 6.8, 0.45), mat((0.95, 0.95, 0.95)), bevel=0.02)
box((0.8, 3.3, 0.06), (3.55, 6.8, 0.93), mat((0.35, 0.35, 0.4)), bevel=0.01)
box((0.45, 3.2, 0.7), (3.85, 6.8, 2.3), mat((0.5, 0.7, 0.75)), bevel=0.02)
for y in (5.6, 6.4, 7.2, 8.0):
    sphere(0.025, (3.6, y, 2.0), mat((0.7, 0.7, 0.72)))
box((0.7, 0.8, 2.0), (3.7, 8.55, 1.0), mat((0.85, 0.87, 0.9)), bevel=0.03)  # fridge
cyl(0.16, 0.18, (3.5, 7.6, 1.05), mat((0.2, 0.2, 0.22)))  # pot
box((0.25, 0.4, 0.03), (3.35, 6.2, 0.97), mat((0.7, 0.5, 0.3)))  # cutting board
for k in range(4):
    sphere(0.04, (3.33, 6.08 + k * 0.07, 1.01), mat((0.95, 0.5, 0.1)))
# plants
def plant(x, y, s=1.0):
    cyl(0.18 * s, 0.4 * s, (x, y, 0.2 * s), mat((0.85, 0.45, 0.3)))
    for k in range(6):
        a = k / 6 * math.tau
        sphere(0.2 * s, (x + math.cos(a) * 0.15 * s, y + math.sin(a) * 0.15 * s, (0.55 + 0.2 * (k % 2)) * s), LEAF2 if k % 2 else LEAF)
    sphere(0.22 * s, (x, y, 0.85 * s), LEAF)
plant(-2.5, 8.5, 1.2)
plant(0.9, 8.5, 1.0)
plant(2.9, 3.0, 1.3)
# ceiling fan
fan = empty((-0.8, 5.5, 3.0))
cyl(0.03, 0.3, (0, 0, 0.12), mat((0.3, 0.3, 0.3)), fan)
cyl(0.12, 0.08, (0, 0, -0.02), mat((0.4, 0.3, 0.2)), fan)
for k in range(4):
    box((0.65, 0.16, 0.02), (math.cos(k * math.pi / 2) * 0.4, math.sin(k * math.pi / 2) * 0.4, -0.04),
        mat((0.55, 0.38, 0.22)), fan, rot=(0, 0, k * math.pi / 2))
# blob shadows (no hull: name starts with "pl")
SHD = mat((0.32, 0.22, 0.14))
def blob(parent, r=0.32):
    o = sphere(r, (0, 0, 0.005), SHD, parent, scale=(1, 1, 0.01), seg=24)
    o.name = "pl_shadow"
    return o

# ------------------------------------------------------------------ characters
ASS = toon_char((1.7, 4.4, 0), math.pi * 0.85, SKIN_A, (0.35, 0.2, 0.08), (0.2, 0.35, 0.75), (0.15, 0.15, 0.2), hair="spiky")
blob(ASS["R"])
COOK = toon_char((3.15, 6.3, 0), math.pi * 0.5 + 0.35, SKIN_B, (0.05, 0.05, 0.05), (0.97, 0.97, 0.97), (0.2, 0.2, 0.25), hair="bald", hat="chef")
blob(COOK["R"])
CLN = toon_char((-2.6, 6.9, 0), -math.pi / 2, SKIN_C, (0.25, 0.12, 0.05), (0.95, 0.55, 0.65), (0.25, 0.25, 0.4), hair="bun")
blob(CLN["R"])
broom = empty((0, 0.05, -0.32), (0.25, 0, 0), parent=CLN["elR"])
cyl(0.018, 1.3, (0, 0, -0.35), mat((0.6, 0.4, 0.2)), broom)
box((0.3, 0.1, 0.12), (0, 0, -1.02), mat((0.9, 0.75, 0.3)), broom, bevel=0.02)

# ---- assistant performance
walk(ASS, 0, F(0.9), (1.7, 4.4, 0), (0.15, 2.0, 0), math.pi * 0.85)
kf(ASS["R"], "rotation_euler", 0, (0, 0, math.pi * 0.85))
kf(ASS["R"], "rotation_euler", F(0.9), (0, 0, math.pi))
brows(ASS, 0, 0.03); eyes_scale(ASS, 0, 1.1)
lipsync(ASS, ENV_A, F(0.6), F(5.4))
# "Chef! In einer Stunde ist das Spiel." -> taps on watch
arm(ASS, "L", F(1.0), (0, 0, 0), (0, 0, 0))
arm(ASS, "L", F(1.3), (0.7, 0, -0.3), (1.5, 0, 0))     # left forearm up, watch towards camera
arm(ASS, "R", F(1.0), (0, 0, 0), (0, 0, 0))
for k, t in enumerate((1.35, 1.6, 1.85, 2.1)):
    arm(ASS, "R", F(t), (0.75, 0, 0.35), (1.35 if k % 2 else 1.1, 0, 0))
arm(ASS, "L", F(2.5), (0.7, 0, -0.3), (1.5, 0, 0))
brows(ASS, F(1.2), 0.04, 0.0); brows(ASS, F(2.4), 0.0, -0.12)    # serious "in einer Stunde!"
kf(ASS["head"], "rotation_euler", F(1.6), (0.08, 0, 0)); kf(ASS["head"], "rotation_euler", F(2.0), (-0.04, 0, 0))
kf(ASS["head"], "rotation_euler", F(2.4), (0.06, 0, 0))
# "Achtzigtausend Leute warten auf dich!" -> arms wide, excited bounce
arm(ASS, "L", F(2.8), (0.3, -0.2, 0), (0.4, 0, 0)); arm(ASS, "R", F(2.8), (0.3, 0.2, 0), (0.4, 0, 0))
arm(ASS, "L", F(3.2), (0.5, 1.15, 0), (0.6, 0, 0)); arm(ASS, "R", F(3.2), (0.5, -1.15, 0), (0.6, 0, 0))
arm(ASS, "L", F(4.9), (0.55, 1.25, 0), (0.7, 0, 0)); arm(ASS, "R", F(4.9), (0.55, -1.25, 0), (0.7, 0, 0))
brows(ASS, F(3.0), 0.05, 0.05); eyes_scale(ASS, F(3.0), 1.2, 1.08)
for k, t in enumerate(np.arange(3.2, 5.0, 0.3)):
    kf(ASS["R"], "location", F(t), (0.15, 2.0, 0.04 if k % 2 else 0.0))
    kf(ASS["head"], "rotation_euler", F(t), (0.05 if k % 2 else -0.03, 0, 0.06 if k % 2 else -0.06))
kf(ASS["R"], "location", F(5.1), (0.15, 2.0, 0.0))
# arms down, blink
arm(ASS, "L", F(5.5), (0.05, 0.1, 0), (0.15, 0, 0)); arm(ASS, "R", F(5.5), (0.05, -0.1, 0), (0.15, 0, 0))
eyes_scale(ASS, F(5.3), 1.0, 1.0); blink(ASS, F(5.5))
kf(ASS["mouth"], "scale", F(5.5), (0.7, 1, 0.1))
# my line "Ich kann doch gar nicht Fußball spielen..." -> confused, head tilt, then laughs
brows(ASS, F(5.8), 0.0, 0.0)
brows(ASS, F(6.4), 0.02, 0.0, asym=0.05)                             # skeptic: one brow up
kf(ASS["head"], "rotation_euler", F(6.0), (0, 0, 0)); kf(ASS["head"], "rotation_euler", F(6.6), (0, 0.22, 0.05))
kf(ASS["spine"], "rotation_euler", F(6.0), (0, 0, 0)); kf(ASS["spine"], "rotation_euler", F(6.8), (-0.08, 0, 0))
brows(ASS, F(7.4), 0.05, 0.14)                                       # inner brows up: "wait, what?"
kf(ASS["mouth"], "scale", F(7.3), (0.7, 1, 0.1)); kf(ASS["mouth"], "scale", F(7.7), (0.9, 1, 0.55))
kf(ASS["head"], "rotation_euler", F(7.6), (0, 0.1, 0))
# laugh
eyes_scale(ASS, F(7.9), 1.0); eyes_scale(ASS, F(8.1), 0.9, 1.05)
brows(ASS, F(8.0), 0.05, 0.1)
kf(ASS["head"], "rotation_euler", F(8.0), (-0.08, 0.05, 0))
for k, t in enumerate(np.arange(8.0, 9.0, 0.12)):
    kf(ASS["mouth"], "scale", F(t), (1.15, 1, 0.75 if k % 2 else 0.45))
    kf(ASS["spine"], "rotation_euler", F(t), (-0.12 if k % 2 else -0.06, 0, 0))
    arm(ASS, "R", F(t), (0.6, -0.2, 0), (1.6 if k % 2 else 1.45, 0, 0))   # hand to belly
idle(ASS, F(0.9), F(1.2), blinks=False)

# ---- cook: chops, hums, looks up once
idle(COOK, 0, NF, 0.02, seed=4)
arm(COOK, "L", 0, (0.6, 0, 0), (0.9, 0, 0))
for k, t in enumerate(np.arange(0.0, 9.0, 0.25)):
    arm(COOK, "R", F(t), (0.7, 0, 0.1), (0.5 if k % 2 else 1.1, 0, 0))
kf(COOK["head"], "rotation_euler", F(3.4), (0.25, 0, 0)); kf(COOK["head"], "rotation_euler", F(3.8), (0.0, 0, -0.5))
kf(COOK["head"], "rotation_euler", F(5.4), (0.0, 0, -0.5)); kf(COOK["head"], "rotation_euler", F(5.9), (0.25, 0, 0))
kf(COOK["mouth"], "scale", F(3.8), (0.7, 1, 0.1)); kf(COOK["mouth"], "scale", F(4.0), (1, 1, 0.5)); kf(COOK["mouth"], "scale", F(5.2), (1, 1, 0.5)); kf(COOK["mouth"], "scale", F(5.5), (0.7, 1, 0.1))
brows(COOK, F(3.8), 0.0); brows(COOK, F(4.0), 0.05)

# ---- cleaner sweeps across the room
walk(CLN, 0, NF, (-2.6, 6.9, 0), (0.9, 6.7, 0), -math.pi / 2, step=9)
arm(CLN, "L", 0, (0.7, 0, -0.2), (0.6, 0, 0))
for k, t in enumerate(np.arange(0.0, 9.0, 0.4)):
    kf(CLN["shR"], "rotation_euler", F(t), (0.7 if k % 2 else 0.35, 0, 0.2))
    kf(CLN["shL"], "rotation_euler", F(t), (0.8 if k % 2 else 0.5, 0, -0.2))
idle(CLN, 0, NF, 0.02, seed=9)

# ---- cat tail, fan, trees
for k, t in enumerate(np.arange(0.0, 9.2, 0.5)):
    kf(tail, "rotation_euler", F(t), (-0.4, 0.5 if k % 2 else -0.5, 0))
kf(fan, "rotation_euler", 0, (0, 0, 0)); kf(fan, "rotation_euler", NF, (0, 0, 9 * 2.2))
for i, t in enumerate(TREES):
    for k, tt in enumerate(np.arange(0, 9.5, 1.5)):
        kf(t, "rotation_euler", F(tt), (0, 0.03 if (k + i) % 2 else -0.03, 0))
for o in (fan,):
    for fc in fcurves(o):
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"

# ------------------------------------------------------------------ camera (my POV)
EYE = (0.0, 0.0, 1.62)
shot(0, [(0, EYE, (1.2, 4.0, 1.4)), (F(0.9), EYE, (0.15, 2.0, 1.38)), (F(5.6), EYE, (0.15, 2.0, 1.38)),
         (F(6.3), (0.0, 0.0, 1.6), (0.05, 2.0, 1.25)), (F(7.2), EYE, (0.15, 2.0, 1.36)), (NF, EYE, (0.15, 2.0, 1.38))],
     lens=20, sway=0.008, seed=2)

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
            cr.elements[1].position = 0.12; cr.elements[1].color = (1, 1, 1, 1)
            nt.links.new(dot.outputs["Value"], ramp.inputs["Fac"])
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
