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
