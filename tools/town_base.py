# ====================================================================== IN THIS TOWN – shared sunny town square + KICKZ + ball
BLK = mat((0.08, 0.07, 0.08))
GOLD = mat((1.0, 0.78, 0.2), emit=0.6)
TRIM = mat((0.98, 0.97, 0.94))
WBALL = mat((0.97, 0.97, 0.95))
SCR = mat((0.45, 0.85, 1.0), emit=2.2)
G = 9.81

# ---------------------------------------------------------------- ground: plaza, road, far sidewalk
box((40, 13, 0.1), (0, -0.5, -0.05), mat((0.93, 0.86, 0.74)))
LN = mat((0.82, 0.74, 0.62))
for x in range(-14, 15):
    box((0.03, 13, 0.012), (x, -0.5, 0.003), LN).name = "pl_line"
for y in range(-6, 7):
    box((28, 0.03, 0.012), (0, y, 0.003), LN).name = "pl_line"
cyl(2.6, 0.02, (0, 2.0, 0.006), mat((0.88, 0.78, 0.66))).name = "pl_rose"
cyl(2.3, 0.022, (0, 2.0, 0.007), mat((0.95, 0.9, 0.8))).name = "pl_rose"
box((40, 0.3, 0.16), (0, 6.15, 0.08), mat((0.85, 0.85, 0.85)))                   # curb
box((40, 3.0, 0.05), (0, 7.8, 0.0), mat((0.42, 0.44, 0.48)))                      # road
for x in np.arange(-15, 16, 2.2):
    box((1.1, 0.12, 0.012), (x, 7.8, 0.03), TRIM).name = "pl_line"
for k, x in enumerate(np.arange(-3.0, 3.1, 0.6)):                                 # zebra crossing
    box((0.35, 2.8, 0.012), (x + 9.0, 7.8, 0.031), TRIM).name = "pl_line"
box((40, 1.2, 0.12), (0, 9.9, 0.06), mat((0.9, 0.86, 0.8)))

# ---------------------------------------------------------------- house row (front at y = 10.5, facing -y)
HC = [(0.98, 0.72, 0.55), (0.6, 0.82, 0.95), (0.98, 0.9, 0.55), (0.7, 0.9, 0.7), (0.95, 0.65, 0.7), (0.85, 0.78, 0.98), (0.98, 0.82, 0.6)]
RC = [(0.8, 0.3, 0.25), (0.35, 0.4, 0.55), (0.75, 0.35, 0.3), (0.3, 0.45, 0.4)]
WIN = mat((0.6, 0.82, 0.98), emit=0.4)
def house(x, w, h, k, front_y=10.5, sign=None, awning=None):
    HM = mat(HC[k % len(HC)])
    box((w, 3.0, h), (x, front_y + 1.5, h / 2), HM, bevel=0.03)
    roof = cone(w * 0.62, w * 0.62, w + 0.3, (x, front_y + 1.5, h + 0.55), mat(RC[k % len(RC)]), rot=(0, -math.pi / 2, 0), verts=3)
    roof.scale = (0.8, 1.0, 1.0)
    for fl in range(1, int(h / 1.6)):
        for wx in np.arange(-w / 2 + 0.75, w / 2 - 0.5, 1.15):
            box((0.7, 0.08, 0.9), (x + wx, front_y - 0.02, 0.9 + fl * 1.5), WIN)
            box((0.84, 0.1, 0.08), (x + wx, front_y - 0.04, 0.42 + fl * 1.5), TRIM)
            box((0.06, 0.1, 0.9), (x + wx, front_y - 0.05, 0.9 + fl * 1.5), TRIM)
            if (fl + int(wx * 3) + k) % 3 == 0:                                       # flower box
                box((0.75, 0.2, 0.15), (x + wx, front_y - 0.12, 0.38 + fl * 1.5), mat((0.65, 0.4, 0.25)))
                for j in range(4):
                    sphere(0.07, (x + wx - 0.27 + j * 0.18, front_y - 0.12, 0.5 + fl * 1.5),
                           mat([(0.95, 0.3, 0.4), (1.0, 0.85, 0.2), (0.95, 0.5, 0.8)][(j + k) % 3]), seg=10)
    box((0.9, 0.1, 1.6), (x - w / 4, front_y - 0.03, 0.8), mat((0.55, 0.32, 0.2)))  # door
    sphere(0.04, (x - w / 4 + 0.3, front_y - 0.1, 0.8), GOLD, seg=8)
    box((1.4, 0.08, 1.1), (x + w / 5, front_y - 0.03, 1.0), WIN)                   # shop window
    box((1.55, 0.1, 0.08), (x + w / 5, front_y - 0.05, 0.42), TRIM)
    if awning:
        for j in range(6):
            box((0.3, 0.9, 0.06), (x + w / 5 - 0.75 + j * 0.3 + 0.15, front_y - 0.45, 1.85), mat(awning if j % 2 else (0.98, 0.98, 0.96)), rot=(0.4, 0, 0))
    if sign:
        box((len(sign) * 0.28 + 0.4, 0.08, 0.45), (x + w / 5, front_y - 0.06, 2.3), mat((0.2, 0.25, 0.35)), bevel=0.03)
        text(sign, 0.3, (x + w / 5, front_y - 0.12, 2.3), mat((1.0, 0.92, 0.6), emit=1.0), rot=(math.pi / 2, 0, 0))

xs = -16.0
for k, (w, h, sg, aw) in enumerate(((3.6, 4.8, None, None), (3.2, 6.2, "BÄCKEREI", (0.9, 0.3, 0.25)), (3.8, 5.0, None, None),
                                     (3.4, 6.6, "CAFÉ", (0.25, 0.55, 0.35)), (3.6, 5.4, None, None), (3.0, 6.0, "KIOSK", (0.25, 0.4, 0.8)),
                                     (3.8, 5.2, None, None), (3.4, 6.4, "EIS", (0.95, 0.5, 0.7)), (3.6, 5.0, None, None), (3.3, 5.8, None, None))):
    house(xs + w / 2, w, h, k, sign=sg, awning=aw)
    xs += w + 0.05
# side rows (closing the square left + right)
for sx in (-1, 1):
    for k, y in enumerate((-4.0, 0.2, 4.3)):
        HM = mat(HC[(k + 3 + (sx > 0)) % len(HC)])
        box((3.0, 4.0, 5.2 + k * 0.4), (sx * 13.5, y, 2.6 + k * 0.2), HM, bevel=0.03)
        for wy in (-1.0, 0.2, 1.4):
            for z in (1.2, 2.9, 4.4):
                box((0.08, 0.7, 0.9), (sx * 11.98, y + wy - 0.2, z), WIN)
# sky + clouds + sun (emissive backdrop)
plane(70, 34, (0, 24, 9), mat((0.52, 0.8, 1.0), emit=1.0), rot=(math.pi / 2, 0, 0)).name = "pl_sky"
for sx in (-1, 1):
    plane(60, 34, (sx * 16, 0, 9), mat((0.52, 0.8, 1.0), emit=1.0), rot=(math.pi / 2, 0, sx * math.pi / 2)).name = "pl_sky"
CL = mat((0.99, 0.99, 1.0), emit=1.0)
for k, (x, z) in enumerate(((-9, 12.5), (-2, 14), (6, 12), (12, 15), (-14, 15.5))):
    for j in range(4):
        sphere(1.1 + 0.4 * (j % 2), (x + j * 1.1, 23.5, z + 0.3 * (j % 2)), CL, scale=(1, 0.2, 0.7)).name = "pl_cloud"
sphere(1.6, (9.0, 23.3, 17.0), mat((1.0, 0.95, 0.6), emit=2.0), scale=(1, 0.2, 1)).name = "pl_sun"

# ---------------------------------------------------------------- street furniture
def tree(x, y, s=1.0):
    cyl(0.12 * s, 1.6 * s, (x, y, 0.8 * s), mat((0.55, 0.38, 0.25)))
    cyl(0.5, 0.06, (x, y, 0.03), mat((0.5, 0.38, 0.28)))
    for j, (dx, dy, dz, r) in enumerate(((0, 0, 2.2, 0.85), (-0.45, 0.1, 1.85, 0.6), (0.5, -0.1, 1.9, 0.62), (0.1, 0.3, 2.7, 0.55))):
        sphere(r * s, (x + dx * s, y + dy * s, dz * s), mat((0.35, 0.68, 0.32) if j % 2 else (0.42, 0.75, 0.35)))
def lamp(x, y):
    LP = mat((0.18, 0.32, 0.28))
    cyl(0.1, 0.12, (x, y, 0.06), LP); cyl(0.05, 3.0, (x, y, 1.5), LP)
    box((0.3, 0.3, 0.4), (x, y, 3.15), mat((1.0, 0.95, 0.75), emit=0.8), bevel=0.05)
    cone(0.26, 0.05, 0.22, (x, y, 3.45), LP)
def bench(x, y, rz=0.0):
    Bn = empty((x, y, 0), (0, 0, rz))
    WD = mat((0.75, 0.5, 0.3))
    for j in range(3):
        box((1.6, 0.12, 0.04), (0, -0.15 + j * 0.14, 0.45), WD, Bn, bevel=0.01)
    for j in range(2):
        box((1.6, 0.04, 0.11), (0, 0.24, 0.62 + j * 0.15), WD, Bn, bevel=0.01)
    for dx in (-0.7, 0.7):
        box((0.06, 0.45, 0.45), (dx, 0.02, 0.22), mat((0.2, 0.2, 0.22)), Bn)
        box((0.06, 0.05, 0.4), (dx, 0.25, 0.65), mat((0.2, 0.2, 0.22)), Bn)
    return Bn
def planter(x, y):
    box((1.0, 1.0, 0.5), (x, y, 0.25), mat((0.72, 0.62, 0.55)), bevel=0.04)
    for j in range(7):
        a = j / 7 * math.tau
        sphere(0.14, (x + math.cos(a) * 0.3, y + math.sin(a) * 0.3, 0.6), mat([(0.95, 0.3, 0.4), (1.0, 0.85, 0.2), (0.95, 0.55, 0.85)][j % 3]), seg=12)
    sphere(0.3, (x, y, 0.62), mat((0.35, 0.65, 0.3)), scale=(1, 1, 0.6))
def bunting(x0, x1, y, z):
    n = int(abs(x1 - x0) / 0.45)
    for j in range(n):
        u = j / max(1, n - 1)
        x = x0 + (x1 - x0) * u
        zz = z - 0.6 * math.sin(math.pi * u)
        cone(0.14, 0.0, 0.3, (x, y, zz - 0.15), mat([(0.95, 0.3, 0.3), (1.0, 0.85, 0.2), (0.3, 0.6, 0.95), (0.35, 0.8, 0.4)][j % 4]),
             rot=(math.pi, 0, 0), verts=3).name = "pl_flag"
for x in (-9.0, -4.5, 4.5, 9.0):
    tree(x, 5.2)
for x in (-6.8, 6.8):
    lamp(x, 5.4)
lamp(-10.5, 0.0); lamp(10.5, 0.0)
bunting(-9.5, 9.5, 5.6, 4.6)
planter(-10.0, -3.0); planter(10.0, -3.0)
# fountain off to the left
cyl(1.4, 0.45, (-7.5, 1.0, 0.22), mat((0.82, 0.8, 0.78))); cyl(1.2, 0.46, (-7.5, 1.0, 0.24), mat((0.4, 0.7, 0.95), emit=0.3))
cyl(0.25, 1.1, (-7.5, 1.0, 0.7), mat((0.82, 0.8, 0.78))); cyl(0.6, 0.12, (-7.5, 1.0, 1.25), mat((0.82, 0.8, 0.78)))
sphere(0.3, (-7.5, 1.0, 1.45), mat((0.55, 0.82, 1.0), emit=0.6), scale=(1, 1, 0.6))
# café terrace right
for k, (x, y) in enumerate(((6.5, 3.2), (8.6, 3.0))):
    cyl(0.4, 0.04, (x, y, 0.74), TRIM); cyl(0.04, 0.72, (x, y, 0.36), BLK)
    cyl(0.03, 2.2, (x, y, 1.1), TRIM)
    cone(1.3, 0.05, 0.45, (x, y, 2.25), mat((0.25, 0.55, 0.35) if k else (0.95, 0.4, 0.35)), verts=8)
    cyl(0.04, 0.12, (x + 0.12, y, 0.82), mat((0.98, 0.98, 0.98)))
# parked scooter + bike rack flavour
box((0.4, 1.2, 0.5), (-12.0, 7.2, 0.45), mat((0.95, 0.75, 0.2)), bevel=0.15)
for dy in (-0.5, 0.5):
    cyl(0.2, 0.1, (-12.0, 7.2 + dy, 0.2), BLK, rot=(0, math.pi / 2, 0))

# ---------------------------------------------------------------- characters
HAIRS = [(0.08, 0.05, 0.03), (0.35, 0.2, 0.08), (0.85, 0.65, 0.3), (0.15, 0.1, 0.08), (0.6, 0.3, 0.15)]
SHIRTS = [(0.9, 0.35, 0.35), (0.35, 0.55, 0.9), (0.95, 0.75, 0.25), (0.75, 0.45, 0.85), (0.3, 0.7, 0.7), (0.95, 0.55, 0.3), (0.55, 0.55, 0.6), (0.95, 0.5, 0.65)]
PANTS = [(0.25, 0.3, 0.45), (0.3, 0.3, 0.32), (0.55, 0.45, 0.35), (0.2, 0.22, 0.3)]
SKINS = [SKIN_A, SKIN_B, SKIN_C]
def townie(k, loc, rz):
    C = toon_char(loc, rz, SKINS[k % 3], HAIRS[k % len(HAIRS)], SHIRTS[k % len(SHIRTS)], PANTS[k % len(PANTS)],
                  hair="bun" if k % 3 == 1 else "spiky", shoe_col=[(0.1, 0.1, 0.12), (0.95, 0.95, 0.95), (0.55, 0.3, 0.2)][k % 3])
    if k % 3 == 2:
        styled_hair(C, HAIRS[k % len(HAIRS)])
    blob(C["R"], 0.34)
    return C

def kickz(loc, rz):
    C = toon_char(loc, rz, SKIN_A, (0.3, 0.18, 0.08), (0.2, 0.68, 0.32), (0.18, 0.2, 0.28), hair="bald", shoe_col=(0.97, 0.97, 0.97))
    H, SP = C["head"], C["spine"]
    ORG, HG = mat((1.0, 0.5, 0.08)), mat((0.15, 0.55, 0.25))
    sphere(0.185, (0, -0.07, 0.22), mat((0.3, 0.18, 0.08)), H, scale=(1.06, 0.9, 0.95))       # hair at the back
    sphere(0.2, (0, -0.03, 0.335), ORG, H, scale=(1.03, 1.0, 0.52))                         # cap dome
    sphere(0.15, (0, 0.17, 0.375), ORG, H, scale=(0.95, 0.85, 0.13))                        # rounded brim
    sphere(0.03, (0, -0.03, 0.44), ORG, H, seg=10)
    sphere(0.17, (0, -0.17, 0.56), HG, SP, scale=(1.3, 0.6, 0.55))                          # hood
    box((0.3, 0.02, 0.13), (0, 0.152, 0.12), HG, SP, bevel=0.01)                              # pocket
    for sx in (-1, 1):
        cyl(0.012, 0.16, (sx * 0.05, 0.158, 0.44), TRIM, SP)
    text("K", 0.15, (0, 0.153, 0.32), TRIM, SP, rot=(math.pi / 2, 0, math.pi))
    blob(C["R"], 0.36)
    return C

def football(loc):
    B = empty(loc)
    sphere(0.11, (0, 0, 0), WBALL, B, seg=24)
    for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (0.58, 0.58, 0.58), (-0.58, -0.58, 0.58), (0.58, -0.58, -0.58), (-0.58, 0.58, -0.58)):
        sphere(0.035, tuple(0.094 * c for c in d), BLK, B, seg=10)
    return B

def ball_path(Bo, legs, spin=12.0):
    """legs: list of (t0, p0, t1, p1); ballistic flight between contacts, keyed every frame."""
    ang = 0.0
    for t0, p0, t1, p1 in legs:
        T_ = max(1e-3, t1 - t0)
        vz = (p1[2] - p0[2] + 0.5 * G * T_ * T_) / T_
        for f in range(F(t0), F(t1) + 1):
            u = (f / FPS - t0)
            u = min(max(u, 0), T_)
            a = u / T_
            z = p0[2] + vz * u - 0.5 * G * u * u
            kf(Bo, "location", f, (p0[0] + (p1[0] - p0[0]) * a, p0[1] + (p1[1] - p0[1]) * a, max(0.11, z)))
            kf(Bo, "rotation_euler", f, (ang + spin * f / FPS, 0.3 * ang, 0))
    linear([Bo])

def roll(Bo, t0, p0, t1, p1):
    for f in range(F(t0), F(t1) + 1, 2):
        a = (f / FPS - t0) / max(1e-3, t1 - t0)
        a = 1 - (1 - a) ** 2
        kf(Bo, "location", f, (p0[0] + (p1[0] - p0[0]) * a, p0[1] + (p1[1] - p0[1]) * a, 0.11))
        kf(Bo, "rotation_euler", f, (-9 * a * (t1 - t0), 0, 0))

def foot_world(C, side, hip_rx=0.9, p=None, rz=None):
    """world position just above the foot when the leg swings forward by hip_rx"""
    R = C["R"]
    sx = -1 if side == "L" else 1
    lx, ly, lz = sx * 0.11, 0.78 * math.sin(hip_rx) + 0.05, 0.82 - 0.78 * math.cos(hip_rx) + 0.15
    rz = R.rotation_euler.z if rz is None else rz
    c, s = math.cos(rz), math.sin(rz)
    from mathutils import Vector as _V
    p = R.location if p is None else _V((p[0], p[1], 0))
    return (p.x + c * lx - s * ly, p.y + s * lx + c * ly, lz)

def kick(C, side, t, amp=0.9, wind=0.2, back=0.3):
    h = C["hip" + side]
    kf(h, "rotation_euler", F(t - wind - 0.05), (0, 0, 0))
    kf(h, "rotation_euler", F(t - wind * 0.4), (-0.25, 0, 0))
    kf(h, "rotation_euler", F(t), (amp, 0, 0))
    kf(h, "rotation_euler", F(t + back), (0, 0, 0))

def stroll(C, t0, t1, p0, p1, step=7, phone_arm=True):
    """slow phone-zombie walk: no shoulder keys, so the phone arm stays up"""
    R = C["R"]
    f0, f1 = F(t0), F(t1)
    for f in range(f0, f1 + 1, 2):
        u = (f - f0) / max(1, f1 - f0)
        ph = math.sin((f - f0) / step * math.pi)
        kf(R, "location", f, (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u, abs(ph) * 0.025))
        kf(C["hipL"], "rotation_euler", f, (0.35 * ph, 0, 0))
        kf(C["hipR"], "rotation_euler", f, (-0.35 * ph, 0, 0))
        if not phone_arm:
            kf(C["shR"], "rotation_euler", f, (0.35 * ph, 0, 0))
        kf(C["shL"], "rotation_euler", f, (-0.3 * ph, 0, 0))
    for h in ("hipL", "hipR"):
        kf(C[h], "rotation_euler", f1 + 2, (0, 0, 0))
    kf(R, "location", f1 + 2, (p1[0], p1[1], 0))

def phone(C):
    ph = empty((0, 0.03, -0.33), (0, 0, 0), parent=C["elR"])
    box((0.1, 0.02, 0.17), (0, 0, 0), BLK, ph, bevel=0.012)
    box((0.084, 0.026, 0.145), (0, 0, 0.004), SCR, ph).name = "pl_screen"
    return ph

def hold_phone(C, f):
    arm(C, "R", f, (0.6, 0.35, 0), (1.6, 0, 0))
    kf(C["head"], "rotation_euler", f, (-0.45, 0, 0))

def drop_phone(C, f, look=(0.15, 0, 0)):
    arm(C, "R", f, (0.0, 0, 0), (0.15, 0, 0))
    kf(C["head"], "rotation_euler", f, look)

def teleport(o, t, path, before, after):
    """hard cut of a property at time t (hidden by a camera cut)"""
    f = F(t)
    kf(o, path, f - 1, before); kf(o, path, f, after)
    for fc in fcurves(o):
        if fc.data_path != path:
            continue
        for k in fc.keyframe_points:
            if f - 1 <= k.co[0] < f:
                k.interpolation = "CONSTANT"
