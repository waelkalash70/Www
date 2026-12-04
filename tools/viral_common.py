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
