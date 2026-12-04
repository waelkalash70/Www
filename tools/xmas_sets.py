# ====================================================================== POV: Dein Opa ist der Weihnachtsmann
VOICE = "/home/user/Www/audio/pov_weihnachtsmann/%s.mp3"
VO = {"01": 0.5, "02": 4.4, "03": 8.7, "04": 13.7, "05": 17.9, "06": 24.4, "07": 27.5, "08": 33.4, "09": 37.2}
DUR = {"01": 3.63, "02": 3.97, "03": 4.68, "04": 3.87, "05": 6.19, "06": 2.85, "07": 5.56, "08": 3.47, "09": 2.85}
SANTA = (0.85, 0.1, 0.12)
RED = mat(SANTA)
FUR = mat((0.98, 0.98, 0.97))
BLK = mat((0.08, 0.07, 0.08))
GOLD = mat((1.0, 0.78, 0.2), emit=0.6)
ELF = mat((0.15, 0.62, 0.3))
WOOD = mat((0.55, 0.35, 0.22)); WOOD2 = mat((0.5, 0.31, 0.19))
PRESENT_COLS = [(0.85, 0.15, 0.15), (0.15, 0.55, 0.3), (0.2, 0.4, 0.85), (0.95, 0.8, 0.2), (0.75, 0.3, 0.75), (0.98, 0.98, 0.97)]
RIBBON_COLS = [(0.98, 0.85, 0.2), (0.95, 0.95, 0.95), (0.85, 0.12, 0.15), (0.2, 0.55, 0.3)]

def present(loc, s=0.4, k=0, rz=0.0, parent=None):
    P = empty(loc, (0, 0, rz), parent=parent)
    box((s, s, s * 0.8), (0, 0, s * 0.4), mat(PRESENT_COLS[k % 6]), P, bevel=0.02)
    rb = mat(RIBBON_COLS[k % 4])
    box((s * 0.18, s + 0.01, s * 0.8 + 0.01), (0, 0, s * 0.4), rb, P)
    box((s + 0.01, s * 0.18, s * 0.8 + 0.01), (0, 0, s * 0.4), rb, P)
    for sx in (-1, 1):
        sphere(s * 0.13, (sx * s * 0.1, 0, s * 0.83), rb, P, scale=(1.3, 0.6, 0.8), seg=12)
    return P

def santa_hat(parent, loc, sc=1.0, col=None, rot=(0.6, 0, 0)):
    Hh = empty(loc, rot, parent=parent)
    cone(0.19 * sc, 0.02 * sc, 0.42 * sc, (0, 0, 0.21 * sc), col or RED, Hh)
    cyl(0.205 * sc, 0.08 * sc, (0, 0, 0.0), FUR, Hh)
    sphere(0.06 * sc, (0, 0, 0.44 * sc), FUR, Hh, seg=14)
    return Hh

# ------------------------------------------------------------------ SET A: cozy living room at night (x=0)
for i in range(11):
    box((0.5, 9.2, 0.05), (-4.75 + i * 1.0, 0.5, -0.025), WOOD)
    box((0.5, 9.2, 0.05), (-4.25 + i * 1.0, 0.5, -0.025), WOOD2)
PAPER, PAPER2 = mat((0.86, 0.74, 0.58)), mat((0.8, 0.66, 0.5))
WAINS = mat((0.45, 0.28, 0.18))
TRIM = mat((0.96, 0.92, 0.84))
# back wall y=5 with window opening x 0.6..3.0, z 0.9..2.9
box((5.6, 0.2, 4.0), (-2.2, 5.05, 2.0), PAPER)
box((2.0, 0.2, 4.0), (4.0, 5.05, 2.0), PAPER)
box((2.4, 0.2, 0.9), (1.8, 5.05, 0.45), PAPER)
box((2.4, 0.2, 1.1), (1.8, 5.05, 3.45), PAPER)
for x in np.arange(-4.8, 5, 0.6):                                   # wallpaper stripes
    if not 0.5 < x < 3.1:
        box((0.18, 0.02, 3.0), (x, 4.94, 2.4), PAPER2)
box((10, 0.2, 4.0), (0, -4.05, 2.0), PAPER)
box((0.2, 9.2, 4.0), (-5.05, 0.5, 2.0), PAPER)
box((0.2, 9.2, 4.0), (5.05, 0.5, 2.0), PAPER)
for y in np.arange(-3.8, 5, 0.6):
    box((0.02, 0.18, 3.0), (-4.94, y, 2.4), PAPER2)
    box((0.02, 0.18, 3.0), (4.94, y, 2.4), PAPER2)
box((10.2, 9.4, 0.1), (0, 0.5, 4.0), mat((0.55, 0.42, 0.32)))
for x in np.arange(-4, 5, 1.6):
    box((0.18, 9.2, 0.16), (x, 0.5, 3.9), WAINS)                     # ceiling beams
# wainscoting
box((4.6, 0.05, 0.9), (-2.7, 4.93, 0.45), WAINS); box((1.9, 0.05, 0.9), (4.0, 4.93, 0.45), WAINS)
box((0.05, 9.0, 0.9), (-4.93, 0.5, 0.45), WAINS); box((0.05, 9.0, 0.9), (4.93, 0.5, 0.45), WAINS)
for (lx, ly, sx, sy) in ((-2.7, 4.9, 4.6, 0.06), (4.0, 4.9, 1.9, 0.06), (-4.9, 0.5, 0.06, 9.0), (4.9, 0.5, 0.06, 9.0)):
    box((sx, sy, 0.06), (lx, ly, 0.92), TRIM)
# window frame + sill + garland
for x in (0.6, 1.8, 3.0):
    box((0.1, 0.16, 2.1), (x, 4.95, 1.9), TRIM)
for z in (0.9, 1.9, 2.9):
    box((2.5, 0.16, 0.1), (1.8, 4.95, z), TRIM)
box((2.8, 0.4, 0.08), (1.8, 4.8, 0.86), TRIM)
CURT = mat((0.72, 0.15, 0.18))
for x in (0.25, 3.35):
    box((0.5, 0.14, 2.9), (x, 4.82, 1.95), CURT, bevel=0.06)
LIGHT_COLS = [(1, 0.3, 0.25), (1, 0.85, 0.3), (0.3, 0.8, 1.0), (0.4, 1, 0.45)]
for k in range(14):
    u = k / 13
    x = 0.5 + 2.6 * u
    z = 3.05 - 0.18 * math.sin(u * math.pi * 3) ** 2
    sphere(0.06, (x, 4.85, z), mat((0.2, 0.5, 0.25)), seg=10)
    sphere(0.035, (x, 4.8, z - 0.06), mat(LIGHT_COLS[k % 4], emit=2.0), seg=10)
# fireplace (back wall, x=-2.6)
FX = -2.6
BRICK, BRICK2 = mat((0.7, 0.32, 0.22)), mat((0.62, 0.27, 0.19))
for i in range(6):
    for j in range(8):
        w = 0.36
        x = FX - 1.0 + (i + (0.5 if j % 2 else 0)) * w
        if FX - 1.1 < x < FX + 1.1 and not (FX - 0.55 < x < FX + 0.55 and j < 5):
            box((w - 0.03, 0.3, 0.17), (x, 4.75, 0.09 + j * 0.2), BRICK if (i + j) % 2 else BRICK2)
box((1.1, 0.3, 1.0), (FX, 4.78, 0.5), mat((0.08, 0.05, 0.05)))
box((2.5, 0.5, 0.12), (FX, 4.7, 1.66), WOOD, bevel=0.03)                   # mantel
LOGS = mat((0.4, 0.25, 0.15))
for dx in (-0.2, 0.2):
    cyl(0.07, 0.7, (FX + dx * 0.5, 4.6, 0.1), LOGS, rot=(0, math.pi / 2, dx * 2))
FLAMES = []
for k, (dx, h, c) in enumerate(((-0.22, 0.32, (1.0, 0.45, 0.1)), (0.0, 0.45, (1.0, 0.6, 0.15)), (0.22, 0.3, (1.0, 0.45, 0.1)),
                                 (-0.1, 0.22, (1.0, 0.85, 0.3)), (0.1, 0.24, (1.0, 0.85, 0.3)))):
    fl = sphere(0.13, (FX + dx, 4.55 - 0.03 * k, 0.15 + h * 0.5), mat(c, emit=2.5), scale=(0.9, 0.5, h / 0.13 * 0.5), seg=14)
    fl.name = "pl_flame"
    for kk, t in enumerate(np.arange(0, 41, 0.25 + 0.03 * k)):
        kf(fl, "scale", F(t), (0.9 + 0.12 * ((kk + k) % 2), 0.5, h / 0.13 * (0.42 + 0.14 * ((kk * 7 + k) % 3) / 2)))
GLOW = sphere(0.9, (FX, 4.3, 0.05), mat((1.0, 0.6, 0.3), emit=0.6), scale=(1.1, 0.6, 0.01), seg=20)
GLOW.name = "pl_glow"
for k in range(3):                                                    # stockings
    x = FX - 0.7 + k * 0.7
    box((0.2, 0.06, 0.38), (x, 4.48, 1.38), [RED, ELF, RED][k], bevel=0.04)
    box((0.26, 0.07, 0.16), (x + 0.06, 4.48, 1.2), [RED, ELF, RED][k], bevel=0.05)
    box((0.26, 0.08, 0.1), (x, 4.48, 1.57), FUR, bevel=0.03)
for k in range(10):                                                   # garland on the mantel
    x = FX - 1.15 + k * 0.255
    sphere(0.08, (x, 4.55, 1.76), mat((0.2, 0.5, 0.25)), seg=10)
    sphere(0.035, (x, 4.46, 1.74), mat(LIGHT_COLS[k % 4], emit=2.0), seg=10)
box((0.5, 0.06, 0.65), (FX, 4.88, 2.3), GOLD)                         # picture above the fireplace
box((0.42, 0.04, 0.57), (FX, 4.86, 2.3), mat((0.25, 0.4, 0.6)))
sphere(0.12, (FX, 4.83, 2.22), FUR, scale=(1, 0.2, 1.1))              # snowman painting
sphere(0.08, (FX, 4.83, 2.42), FUR, scale=(1, 0.2, 1))
cyl(0.1, 0.12, (FX - 0.9, 4.65, 1.78), GOLD); cyl(0.03, 0.15, (FX - 0.9, 4.65, 1.9), FUR)
sphere(0.025, (FX - 0.9, 4.65, 2.0), mat((1, 0.8, 0.3), emit=3), seg=8)
# Christmas tree (right back corner)
TX, TY = 3.9, 3.7
cyl(0.12, 0.4, (TX, TY, 0.2), mat((0.4, 0.25, 0.15)))
cyl(0.35, 0.25, (TX, TY, 0.12), RED)
FIR, FIR2 = mat((0.15, 0.48, 0.25)), mat((0.18, 0.55, 0.28))
ORN = [mat((0.9, 0.15, 0.15)), mat((1.0, 0.8, 0.2), emit=0.4), mat((0.25, 0.45, 0.9)), mat((0.85, 0.85, 0.9))]
for k, (r, d, z) in enumerate(((1.0, 1.0, 0.8), (0.82, 0.9, 1.45), (0.62, 0.8, 2.05), (0.42, 0.7, 2.6))):
    cone(r, 0.0, d, (TX, TY, z), FIR if k % 2 else FIR2)
    zb = z - d / 2
    n = int(5 + r * 6)
    for i in range(n):
        a = i / n * math.tau + k
        sphere(0.07, (TX + math.cos(a) * r * 0.86, TY + math.sin(a) * r * 0.86, zb + 0.14), ORN[(i + k) % 4], seg=12)
        sphere(0.03, (TX + math.cos(a + 0.3) * r * 0.62, TY + math.sin(a + 0.3) * r * 0.62, zb + d * 0.38),
               mat(LIGHT_COLS[(i + k) % 4], emit=2.5), seg=8)
STAR_T = sphere(0.14, (TX, TY, 3.07), mat((1.0, 0.85, 0.25), emit=2.5), scale=(1, 0.4, 1), seg=12)
for k in range(5):
    a = k / 5 * math.tau
    cone(0.06, 0.0, 0.18, (TX + math.sin(a) * 0.15, TY, 3.07 + math.cos(a) * 0.15), mat((1.0, 0.85, 0.25), emit=2.5), rot=(0, a, 0))
for k, (dx, dy, s, rz) in enumerate(((-0.6, -0.7, 0.45, 0.2), (0.2, -0.95, 0.35, -0.3), (-1.1, -0.2, 0.32, 0.5), (0.7, -0.55, 0.4, 0.1),
                                       (-0.15, -1.25, 0.28, 0.7), (-0.85, -1.05, 0.25, -0.2))):
    present((TX + dx, TY + dy, 0), s, k, rz)
# present mountain + big sack (for "Acht Milliarden Geschenke")
random.seed(8)
kk = 0
for lay, (n, s) in enumerate(((4, 0.42), (3, 0.38), (2, 0.36), (1, 0.34))):
    for i in range(n):
        for j in range(max(1, n - 1)):
            present((4.35 - i * 0.45 + lay * 0.2, 0.2 + j * 0.45 + lay * 0.2, lay * 0.34), s, kk, random.uniform(-0.3, 0.3)); kk += 1
SACK = mat((0.62, 0.45, 0.28))
sphere(0.5, (3.25, 1.05, 0.5), SACK, scale=(1.0, 0.9, 1.1))
cyl(0.2, 0.25, (3.25, 1.05, 1.08), SACK)
cyl(0.22, 0.05, (3.25, 1.05, 1.0), mat((0.85, 0.15, 0.15)))
for k in range(4):
    present((3.12 + 0.14 * (k % 2), 0.95 + 0.12 * (k // 2), 1.06 + 0.05 * k), 0.18, k + 2, 0.4 * k)
# rug, couch, armchair, side table with cookies & milk, floor lamp
cyl(1.8, 0.02, (1.2, 1.2, 0.01), mat((0.7, 0.18, 0.2)))
cyl(1.5, 0.025, (1.2, 1.2, 0.012), mat((0.95, 0.88, 0.7)))
cyl(1.2, 0.03, (1.2, 1.2, 0.014), mat((0.2, 0.45, 0.3)))
COUCH = mat((0.3, 0.42, 0.62))
box((1.0, 3.0, 0.45), (-4.3, 0.6, 0.3), COUCH, bevel=0.1)
box((0.3, 3.0, 0.9), (-4.75, 0.6, 0.65), COUCH, bevel=0.1)
for dy in (-1.6, 1.6):
    box((1.0, 0.25, 0.65), (-4.3, 0.6 + dy, 0.4), COUCH, bevel=0.1)
for k, (dy, c) in enumerate(((-0.8, (0.85, 0.15, 0.15)), (0.2, (0.95, 0.85, 0.6)), (1.1, (0.15, 0.55, 0.3)))):
    box((0.2, 0.6, 0.5), (-4.5, 0.6 + dy, 0.78), mat(c), bevel=0.12, rot=(0, -0.3, 0.1 * k))
box((0.9, 1.0, 0.04), (-4.0, 0.9, 0.53), mat((0.95, 0.8, 0.4)), rot=(0, 0, 0.2))     # blanket
ARM = mat((0.55, 0.2, 0.2))
box((0.9, 0.9, 0.45), (-1.2, 3.3, 0.28), ARM, bevel=0.12)
box((0.9, 0.25, 0.9), (-1.2, 3.72, 0.65), ARM, bevel=0.12)
for dx in (-0.45, 0.45):
    box((0.18, 0.9, 0.6), (-1.2 + dx, 3.3, 0.45), ARM, bevel=0.08)
cyl(0.32, 0.04, (-0.1, 4.2, 0.62), WOOD); cyl(0.04, 0.6, (-0.1, 4.2, 0.31), WOOD)
cyl(0.18, 0.02, (-0.15, 4.18, 0.65), FUR)
for k in range(3):
    c = cyl(0.06, 0.02, (-0.2 + 0.07 * k, 4.15 + 0.03 * k, 0.67 + 0.01 * k), mat((0.8, 0.55, 0.3)))
cyl(0.045, 0.16, (0.05, 4.27, 0.72), mat((0.97, 0.97, 0.95)))
cyl(0.2, 0.3, (-4.4, 2.6, 1.6), mat((1.0, 0.9, 0.7), emit=1.4)); cyl(0.03, 1.5, (-4.4, 2.6, 0.75), GOLD)
cyl(0.2, 0.03, (-4.4, 2.6, 0.02), GOLD)
# pictures on the left wall + wall clock 3:00 + wreath on the right wall
for y, z, c in ((-1.6, 2.3, (0.3, 0.55, 0.75)), (-0.6, 2.5, (0.85, 0.6, 0.3)), (0.4, 2.3, (0.4, 0.65, 0.4))):
    box((0.05, 0.7, 0.55), (-4.95, y, z), GOLD)
    box((0.05, 0.6, 0.45), (-4.93, y, z), mat(c))
    sphere(0.12, (-4.91, y, z - 0.03), SKIN_A, scale=(0.2, 1, 1))
cyl(0.26, 0.05, (-4.95, -2.8, 2.6), WOOD, rot=(0, math.pi / 2, 0))
cyl(0.22, 0.06, (-4.94, -2.8, 2.6), FUR, rot=(0, math.pi / 2, 0))
text("3:00", 0.14, (-4.9, -2.8, 2.6), BLK, rot=(math.pi / 2, 0, math.pi / 2))
for k in range(16):
    a = k / 16 * math.tau
    sphere(0.09, (4.93, -1.5 + math.cos(a) * 0.32, 2.4 + math.sin(a) * 0.32), mat((0.15, 0.48, 0.25)), seg=10)
box((0.04, 0.22, 0.14), (4.9, -1.5, 2.06), RED, bevel=0.03)
# doorway to the stairs (behind camera, left side)
box((1.1, 0.05, 2.3), (-3.0, -3.97, 1.15), mat((0.12, 0.1, 0.15)))

# ---- outside: snowy garden, reindeer + sleigh, falling snow
SNOW = mat((0.86, 0.9, 1.0))
box((40, 40, 0.1), (0, 25.2, -0.05), SNOW)
box((80, 0.1, 40), (0, 45, 12), mat((0.08, 0.12, 0.32), emit=1.0))
sphere(1.6, (-4, 44, 12), mat((0.98, 0.96, 0.85), emit=1.5), scale=(1, 0.2, 1))
random.seed(2)
STARM = mat((1, 1, 0.9), emit=3.0)
for k in range(60):
    sphere(0.06, (random.uniform(-20, 20), 44.5, random.uniform(3, 24)), STARM, seg=6)
for k, (x, y, s) in enumerate(((-3.2, 9, 1.4), (-1.0, 16, 2.2), (5.5, 12, 1.8), (7.5, 18, 2.4), (-6, 20, 2.6), (3.2, 22, 2.8), (0.5, 26, 3.0))):
    cyl(0.12 * s, 0.4 * s, (x, y, 0.2 * s), mat((0.4, 0.25, 0.15)))
    for j, (r, z) in enumerate(((0.9, 0.7), (0.7, 1.25), (0.48, 1.75))):
        cone(r * s, 0.0, 0.8 * s, (x, y, z * s), FIR)
        cone(r * s * 0.7, 0.0, 0.35 * s, (x, y, (z + 0.27) * s), SNOW)
for k in range(24):                                                    # fence
    x = -8 + k * 0.7
    box((0.12, 0.08, 0.9), (x, 15.5, 0.45), mat((0.5, 0.33, 0.2)))
    box((0.16, 0.1, 0.08), (x, 15.5, 0.94), SNOW)
box((17, 0.06, 0.1), (0.05, 15.5, 0.65), mat((0.5, 0.33, 0.2)))
SM = empty((-0.3, 7.0, 0))                                             # snowman
sphere(0.42, (0, 0, 0.38), SNOW, SM); sphere(0.3, (0, 0, 0.95), SNOW, SM); sphere(0.21, (0, 0, 1.38), SNOW, SM)
cone(0.04, 0.0, 0.2, (0, -0.28, 1.38), mat((1.0, 0.5, 0.1)), SM, rot=(math.pi / 2, 0, 0))
for sx in (-0.07, 0.07):
    sphere(0.025, (sx, -0.19, 1.45), BLK, SM, seg=8)
cyl(0.16, 0.2, (0, 0, 1.6), BLK, SM); cyl(0.24, 0.03, (0, 0, 1.5), BLK, SM)
box((0.5, 0.1, 0.08), (0, -0.05, 1.2), RED, SM, bevel=0.03)
SNOWF = []
SF = mat((1, 1, 1), emit=1.5)
for k in range(110):
    x, y = random.uniform(-2.5, 6.5), random.uniform(5.6, 16)
    o = sphere(random.uniform(0.02, 0.035), (x, y, 5), SF, seg=6)
    o.name = "pl_snow"
    per = random.uniform(5, 8); ph = random.uniform(0, per)
    t = -ph
    while t < 42:
        kf(o, "location", max(-1, F(t)), (x, y, 4.2)); kf(o, "location", F(t + per) - 1, (x + random.uniform(-0.4, 0.4), y, -0.1))
        t += per
    SNOWF.append(o)
linear(SNOWF)
# snow patches in the hallway set's window later reuse SNOW

FUR_BR, FUR_LT, ANT = mat((0.55, 0.36, 0.22)), mat((0.82, 0.68, 0.5)), mat((0.75, 0.6, 0.4))
def reindeer(loc, rot_z, seed=0, nose=None):
    r = random.Random(seed)
    R = empty(loc, (0, 0, rot_z))
    sphere(0.45, (0, 0, 1.0), FUR_BR, R, scale=(0.7, 1.3, 0.75))
    sphere(0.3, (0, 0.05, 0.82), FUR_LT, R, scale=(0.85, 1.4, 0.55))
    sphere(0.1, (0, -0.6, 1.15), FUR_LT, R, scale=(1, 0.6, 1.2))
    LEGS = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            lg = empty((sx * 0.17, sy * 0.36, 0.85), parent=R)
            cyl(0.06, 0.78, (0, 0, -0.39), FUR_BR, lg)
            cyl(0.07, 0.08, (0, 0, -0.8), BLK, lg)
            LEGS.append(lg)
    cyl(0.13, 0.55, (0, 0.55, 1.32), FUR_BR, R, rot=(-0.6, 0, 0))
    cyl(0.16, 0.1, (0, 0.5, 1.28), RED, R, rot=(-0.6, 0, 0))
    sphere(0.06, (0, 0.62, 1.12), GOLD, R, seg=12)
    Hd = empty((0, 0.72, 1.62), parent=R)
    sphere(0.2, (0, 0.04, 0), FUR_BR, Hd, scale=(0.85, 1.15, 0.9))
    sphere(0.12, (0, 0.24, -0.06), FUR_LT, Hd, scale=(1, 1.1, 0.85))
    sphere(0.055, (0, 0.37, -0.03), nose or BLK, Hd, seg=14)
    EY = []
    for sx in (-1, 1):
        e = empty((sx * 0.1, 0.16, 0.06), parent=Hd)
        sphere(0.05, (0, 0, 0), mat((0.97, 0.97, 0.97), emit=1.0), e, scale=(1, 0.5, 1.15), seg=14)
        sphere(0.024, (0, 0.022, -0.005), BLK, e, scale=(1, 0.5, 1.1), seg=10)
        EY.append(e)
        box((0.14, 0.04, 0.07), (sx * 0.19, -0.02, 0.1), FUR_BR, Hd, bevel=0.02, rot=(0, sx * 0.5, 0))
        A = empty((sx * 0.08, -0.02, 0.15), (0, sx * 0.45, 0), parent=Hd)
        cyl(0.022, 0.34, (0, 0, 0.17), ANT, A)
        for k, z in enumerate((0.12, 0.24)):
            cyl(0.018, 0.14, (sx * 0.05, 0.03 * (1 - 2 * k), z + 0.05), ANT, A, rot=(0, sx * 0.8, 0))
    for k, t in enumerate(np.arange(r.uniform(0, 0.6), 41, r.uniform(0.9, 1.3))):
        kf(Hd, "rotation_euler", F(t), (0.12 if k % 2 else -0.05, 0, r.uniform(-0.25, 0.25)))
    f = F(r.uniform(1, 3))
    while f < F(41):
        for e in EY:
            kf(e, "scale", f - 1, (1, 1, 1)); kf(e, "scale", f + 2, (1, 1, 0.08)); kf(e, "scale", f + 4, (1, 1, 1))
        f += r.randint(50, 90)
    return {"R": R, "head": Hd, "legs": LEGS}

DEER = []
for k, (x, y) in enumerate(((1.15, 7.9), (2.55, 7.9), (1.15, 9.6), (2.55, 9.6))):
    DEER.append(reindeer((x, y, 0), math.pi + (0.15 if k % 2 == 0 else -0.15), seed=k))
# stomping one leg when they get noticed
for d_i, Dd in enumerate(DEER):
    for k, t in enumerate(np.arange(15.4 + 0.15 * d_i, 17.6, 0.35)):
        kf(Dd["legs"][d_i % 4], "rotation_euler", F(t), (0.5 if k % 2 else 0.0, 0, 0))
    for k, t in enumerate(np.arange(38.2 + 0.1 * d_i, 41, 0.3)):
        kf(Dd["R"], "location", F(t), (Dd["R"].location.x, Dd["R"].location.y, 0.06 if k % 2 else 0.0))
for x in (1.15, 2.55):                                                  # reins
    box((0.03, 3.6, 0.03), (x, 10.4, 1.05), mat((0.4, 0.2, 0.1)))
SL = empty((1.85, 12.3, 0))
box((1.5, 2.2, 0.6), (0, 0, 0.75), RED, SL, bevel=0.18)
box((1.5, 0.45, 0.8), (0, 0.9, 1.35), RED, SL, bevel=0.15)
box((1.55, 0.1, 0.12), (0, -1.05, 1.05), GOLD, SL)
for sx in (-1, 1):
    box((0.06, 2.6, 0.06), (sx * 0.6, 0, 0.12), GOLD, SL)
    cyl(0.2, 0.06, (sx * 0.6, -1.3, 0.3), GOLD, SL, rot=(0, math.pi / 2, 0))
    for dy in (-0.7, 0.7):
        box((0.05, 0.05, 0.35), (sx * 0.6, dy, 0.3), GOLD, SL)
    sphere(0.09, (sx * 0.8, -1.0, 1.35), mat((1, 0.85, 0.4), emit=3.0), SL, seg=12)
sphere(0.55, (0, 0.3, 1.3), SACK, SL, scale=(1.1, 1.0, 0.9))
for k in range(6):
    present((-0.45 + 0.3 * (k % 4), -0.4 + 0.3 * (k // 4), 1.05), 0.28, k, 0.3 * k, parent=SL)

# ---- OPA = Weihnachtsmann (lively)
OP = (2.4, 2.4, 0)
ROT_TREE = face(OP, (TX, TY))
ROT_CAM = face(OP, (1.6, 0.6)) - math.tau
OPA = toon_char(OP, ROT_TREE, SKIN_A, (0.97, 0.97, 0.97), SANTA, SANTA, hair="bald", shoe_col=(0.08, 0.06, 0.06))
OPA["R"].scale = (1.06, 1.06, 1.06)
SP_, H_ = OPA["spine"], OPA["head"]
sphere(0.3, (0, 0.06, 0.24), RED, SP_, scale=(0.95, 0.85, 0.92))                     # belly
o = cyl(0.3, 0.09, (0, 0.03, 0.1), BLK, SP_); o.scale = (1.0, 0.84, 1)               # belt
box((0.13, 0.04, 0.11), (0, 0.29, 0.1), GOLD, SP_, bevel=0.015)
box((0.07, 0.05, 0.05), (0, 0.3, 0.1), BLK, SP_)
o = cyl(0.31, 0.09, (0, 0.02, -0.02), FUR, SP_); o.scale = (1.0, 0.8, 1)             # fur hem
for side in ("L", "R"):
    sphere(0.085, (0, 0.0, -0.25), FUR, OPA["el" + side], scale=(1, 1, 0.55))         # cuffs
    box((0.2, 0.22, 0.26), (0, 0.0, -0.66), BLK, OPA["hip" + side], bevel=0.04)       # boots
for sx in (-1, 1):
    sphere(0.075, (sx * 0.17, -0.04, 0.24), FUR, H_, scale=(0.7, 1.1, 0.9))          # white side hair
sphere(0.13, (0, -0.1, 0.24), FUR, H_, scale=(1.2, 0.6, 0.9))
for k in range(11):                                                                   # big beard
    a = -1.3 + k * 0.26
    sphere(0.07, (math.sin(a) * 0.17, math.cos(a) * 0.14 + 0.01, 0.0 + abs(math.sin(a)) * 0.12), FUR, H_, scale=(1, 0.7, 1.1), seg=14)
sphere(0.13, (0, 0.1, -0.1), FUR, H_, scale=(1.15, 0.65, 1.2))
for sx in (-1, 1):
    sphere(0.05, (sx * 0.052, 0.185, 0.135), FUR, H_, scale=(1.35, 0.6, 0.6), seg=14)  # moustache
sphere(0.036, (0, 0.2, 0.17), mat((0.95, 0.55, 0.5)), H_, seg=14)                     # rosy nose
for b in OPA["brows"]:
    b.scale = (1.2, 1.2, 1.3)
HAT = santa_hat(H_, (0, -0.04, 0.33))
HAT_ON = F(21.95)
visible([o for o in HAT.children_recursive if o.type == "MESH"], [(HAT_ON, END)])
GIFT = present((0, 0.12, -0.33), 0.3, 1, 0.0, parent=OPA["elR"])
visible([o for o in GIFT.children_recursive if o.type == "MESH"], [(0, F(8.6))])
EH = santa_hat(OPA["elR"], (0, 0.07, -0.33), 0.8, ELF, rot=(-1.5, 0, 0))
visible([o for o in EH.children_recursive if o.type == "MESH"], [(F(34.2), F(37.0))])
blob(OPA["R"], 0.4)

R_ = OPA["R"]
def rotz(f, v):
    kf(R_, "rotation_euler", f, (0, 0, v))
def env_line(n):
    return envelope(VOICE % n, VO[n])
for n in ("03", "05", "07", "08"):
    lipsync(OPA, env_line(n), F(VO[n]), F(VO[n] + DUR[n]) + 2)
blinks(OPA, 0, F(41), seed=7)
# s2: placing a present at the tree, gets caught, slow turn
rotz(0, ROT_TREE); rotz(F(5.1), ROT_TREE); rotz(F(5.8), ROT_CAM)
kf(SP_, "rotation_euler", F(4.3), (0.35, 0, 0)); kf(SP_, "rotation_euler", F(4.9), (0.3, 0, 0)); kf(SP_, "rotation_euler", F(5.15), (-0.05, 0, 0))
arm(OPA, "L", F(4.3), (0.9, 0, 0), (0.6, 0, 0)); arm(OPA, "R", F(4.3), (0.9, 0, 0), (0.6, 0, 0))
arm(OPA, "L", F(5.2), (0.2, 0.1, 0), (0.3, 0, 0)); arm(OPA, "R", F(5.2), (0.6, 0, 0), (1.2, 0, 0))   # hiding the present
eyes_scale(OPA, F(5.0), 1.0); eyes_scale(OPA, F(5.3), 1.3, 1.1); brows(OPA, F(5.0), 0.0); brows(OPA, F(5.3), 0.05, 0.1)
kf(OPA["mouth"], "scale", F(5.3), (0.6, 1, 0.5)); kf(OPA["mouth"], "scale", F(8.5), (0.6, 1, 0.45))
for k, t in enumerate(np.arange(6.0, 8.6, 0.5)):                                      # nervous glance left/right
    kf(H_, "rotation_euler", F(t), (0, 0, 0.18 if k % 2 else -0.18))
# s3: nervous "ho ho… äh" laugh, scratches head, then "pyjama!"
eyes_scale(OPA, F(8.7), 0.55, 1.05); brows(OPA, F(8.7), 0.03, 0.12)
for k, t in enumerate(np.arange(8.8, 10.8, 0.22)):
    kf(R_, "location", F(t), (OP[0], OP[1], 0.03 if k % 2 else 0.0))
arm(OPA, "R", F(9.0), (2.7, -0.2, 0), (1.5, 0, 0))
for k, t in enumerate(np.arange(9.2, 10.8, 0.2)):
    kf(OPA["elR"], "rotation_euler", F(t), (1.9 if k % 2 else 1.4, 0, 0))
arm(OPA, "L", F(9.0), (0.1, 0.1, 0), (0.2, 0, 0))
eyes_scale(OPA, F(10.9), 1.1); brows(OPA, F(10.9), 0.05, 0.0, 0.03)
arm(OPA, "R", F(10.9), (0.4, -0.5, 0), (0.4, 0, 0)); arm(OPA, "L", F(10.9), (0.4, 0.5, 0), (0.4, 0, 0))   # "das ist…"
kf(H_, "rotation_euler", F(11.2), (0.1, 0, 0.0))
arm(OPA, "R", F(12.0), (0.55, -0.6, 0), (0.25, 0, 0)); arm(OPA, "L", F(12.0), (0.55, 0.6, 0), (0.25, 0, 0))
kf(H_, "rotation_euler", F(12.2), (-0.12, 0, 0.12)); kf(H_, "rotation_euler", F(13.3), (-0.08, 0, 0.1))
kf(SP_, "rotation_euler", F(12.1), (-0.08, 0, 0))
# s4 (background): idle, arms down
arm(OPA, "R", F(14.0), (0.1, -0.1, 0), (0.2, 0, 0)); arm(OPA, "L", F(14.0), (0.1, 0.1, 0), (0.2, 0, 0))
kf(SP_, "rotation_euler", F(14.0), (0.0, 0, 0))
eyes_scale(OPA, F(14.0), 1.0); brows(OPA, F(14.0), 0.0, 0.08)
# s5: "Na gut" sigh, "erwischt" hands up, hat on, "Ich bin der Weihnachtsmann" arms wide + sparkles
kf(SP_, "rotation_euler", F(18.6), (0.0, 0, 0)); kf(SP_, "rotation_euler", F(19.2), (0.14, 0, 0))
kf(H_, "rotation_euler", F(18.6), (0, 0, 0)); kf(H_, "rotation_euler", F(19.3), (0.2, 0, 0))
eyes_scale(OPA, F(18.9), 0.45); brows(OPA, F(18.9), -0.01, 0.12)
kf(SP_, "rotation_euler", F(20.4), (0.0, 0, 0)); kf(H_, "rotation_euler", F(20.4), (0.0, 0, 0.1))
eyes_scale(OPA, F(20.4), 0.85); brows(OPA, F(20.4), 0.03, 0.05)
arm(OPA, "R", F(20.4), (2.6, -0.4, 0), (0.4, 0, 0)); arm(OPA, "L", F(20.4), (2.6, 0.4, 0), (0.4, 0, 0))
arm(OPA, "R", F(21.2), (2.6, -0.4, 0), (0.4, 0, 0)); arm(OPA, "L", F(21.2), (0.2, 0.1, 0), (0.2, 0, 0))
arm(OPA, "R", F(21.6), (3.0, -0.1, 0), (1.3, 0, 0))                                   # pulls the hat on
arm(OPA, "R", F(22.1), (0.5, -1.15, 0), (0.6, 0, 0)); arm(OPA, "L", F(22.1), (0.5, 1.15, 0), (0.6, 0, 0))
kf(SP_, "rotation_euler", F(22.1), (-0.1, 0, 0)); kf(H_, "rotation_euler", F(22.1), (-0.12, 0, 0))
eyes_scale(OPA, F(22.1), 1.2, 1.05); brows(OPA, F(22.1), 0.05, 0.0)
sparkles((2.4, 2.1, 1.3), 21.95, n=22, rad=0.9, seed=3)
for k, t in enumerate(np.arange(22.3, 24.2, 0.25)):
    kf(R_, "location", F(t), (OP[0], OP[1], 0.035 if k % 2 else 0.0))
# s6: back pain – hands on the lower back, grimace
arm(OPA, "R", F(24.5), (-0.35, -0.6, 0), (1.9, 0, 0)); arm(OPA, "L", F(24.5), (-0.35, 0.6, 0), (1.9, 0, 0))
kf(SP_, "rotation_euler", F(24.5), (-0.14, 0, 0)); kf(H_, "rotation_euler", F(24.5), (0.05, 0, 0))
eyes_scale(OPA, F(24.5), 0.4, 1.1); brows(OPA, F(24.5), -0.005, 0.18)
kf(OPA["mouth"], "scale", F(24.5), (1.0, 1, 0.25)); kf(OPA["mouth"], "scale", F(27.3), (1.0, 1, 0.25))
for k, t in enumerate(np.arange(25.2, 27.3, 0.45)):
    kf(H_, "rotation_euler", F(t), (0.12 if k % 2 else 0.0, 0, 0))                    # knowing nod
# s7: points at the present mountain, then rubs his back
rotz(F(27.6), ROT_CAM); rotz(F(28.3), ROT_CAM + 0.5)
kf(SP_, "rotation_euler", F(28.3), (0.0, 0, 0))
eyes_scale(OPA, F(28.3), 1.15); brows(OPA, F(28.3), 0.04, 0.0)
arm(OPA, "R", F(28.4), (1.4, -0.9, 0), (0.1, 0, 0)); arm(OPA, "L", F(28.4), (0.1, 0.1, 0), (0.2, 0, 0))
arm(OPA, "R", F(30.2), (1.4, -0.9, 0), (0.1, 0, 0))
rotz(F(30.3), ROT_CAM + 0.5); rotz(F(30.8), ROT_CAM)
arm(OPA, "R", F(30.8), (0.6, 0.3, 0), (1.6, 0, 0))                                    # "mein Kind" hand on chest
arm(OPA, "R", F(31.4), (-0.35, -0.6, 0), (1.9, 0, 0)); kf(SP_, "rotation_euler", F(31.4), (-0.1, 0, 0))
for k, t in enumerate(np.arange(31.6, 33.2, 0.25)):
    kf(OPA["elR"], "rotation_euler", F(t), (2.1 if k % 2 else 1.7, 0, 0))
eyes_scale(OPA, F(31.4), 0.5); brows(OPA, F(31.4), 0.0, 0.15)
for k, t in enumerate(np.arange(31.6, 33.2, 0.4)):
    kf(H_, "rotation_euler", F(t), (0.05, 0, 0.12 if k % 2 else -0.12))
# s8: leans in, warm smile, offers a little green hat, wink
kf(SP_, "rotation_euler", F(33.4), (0.1, 0, 0)); kf(H_, "rotation_euler", F(33.4), (-0.05, 0, 0.1))
eyes_scale(OPA, F(33.4), 0.9); brows(OPA, F(33.4), 0.04, 0.12)
arm(OPA, "L", F(33.4), (0.1, 0.1, 0), (0.2, 0, 0)); arm(OPA, "R", F(33.4), (-0.5, -0.2, 0), (0.6, 0, 0))
arm(OPA, "R", F(34.1), (-0.5, -0.2, 0), (0.6, 0, 0)); arm(OPA, "R", F(34.6), (1.2, 0.5, 0), (0.35, 0, 0))
arm(OPA, "R", F(37.0), (1.25, 0.5, 0), (0.35, 0, 0))
ey = OPA["eyes"][1]
kf(ey, "scale", F(36.0), (0.9, 1, 0.9)); kf(ey, "scale", F(36.15), (0.9, 1, 0.08)); kf(ey, "scale", F(36.6), (0.9, 1, 0.08)); kf(ey, "scale", F(36.8), (0.9, 1, 0.9))
brows(OPA, F(36.0), 0.04, 0.12); brows(OPA, F(36.15), 0.04, 0.12, 0.03); brows(OPA, F(36.8), 0.04, 0.12)
kf(OPA["mouth"], "scale", F(36.9), (0.9, 1, 0.3)); kf(OPA["mouth"], "scale", F(41), (0.9, 1, 0.3))

# camera rigs (living room) --------------------------------------------------
yaw_cam([(F(T("s2")), (0.2, -3.0, 1.65), (2.3, 2.4, 1.25)), (F(T("s3")), (0.5, -2.0, 1.65), (2.4, 2.4, 1.3))], 24, "s2")
yaw_cam([(F(T("s3")), (1.5, 0.45, 1.66), (2.4, 2.4, 1.45)), (F(T("s4")), (1.6, 0.65, 1.66), (2.4, 2.4, 1.48))], 28, "s3")
yaw_cam([(F(T("s4")), (1.6, 0.8, 1.64), (2.4, 2.4, 1.5)), (F(T("s4") + 1.0), (1.45, 1.0, 1.64), (1.8, 9.0, 1.1)),
         (F(T("s5")), (1.55, 1.7, 1.64), (1.85, 9.0, 1.15))], 24, "s4")
yaw_cam([(F(T("s5")), (1.3, 0.0, 1.6), (2.4, 2.4, 1.35)), (F(T("s6")), (1.5, 0.4, 1.6), (2.4, 2.4, 1.4))], 26, "s5")
yaw_cam([(F(T("s6")), (1.65, 0.75, 1.62), (2.4, 2.4, 1.4)), (F(T("s7")), (1.72, 0.9, 1.62), (2.4, 2.4, 1.4))], 28, "s6")
yaw_cam([(F(T("s7")), (0.7, -2.7, 1.8), (2.95, 1.7, 0.95)), (F(T("s8")), (0.8, -2.2, 1.8), (2.95, 1.7, 1.0))], 22, "s7")
yaw_cam([(F(T("s8")), (1.5, 0.4, 1.62), (2.4, 2.4, 1.42)), (F(T("s9")), (1.62, 0.75, 1.6), (2.4, 2.4, 1.4))], 28, "s8")
c9 = yaw_cam([(F(T("s9")), (1.5, 0.9, 1.6), (1.6, 1.9, 0.95)), (F(T("s9") + 1.6), (1.5, 1.0, 1.62), (1.8, 9.0, 1.25)),
              (F(T("end")), (1.55, 1.6, 1.62), (1.85, 9.0, 1.35))], 24, "s9")
PJ, PJ2 = mat((0.35, 0.5, 0.85)), mat((0.9, 0.92, 0.98))
for sx in (-1, 1):
    A = empty((sx * 0.12, -0.2, -0.42), (math.radians(-62), 0, sx * 0.3), parent=c9)
    box((0.12, 0.42, 0.12), (0, 0.04, 0), PJ, A, bevel=0.04)
    for k in range(3):
        box((0.125, 0.04, 0.125), (0, -0.08 + k * 0.12, 0), PJ2, A, bevel=0.02)
    box((0.11, 0.12, 0.05), (0, -0.22, 0), SKIN_A, A, bevel=0.025)
EH2 = santa_hat(c9, (0, -0.2, -0.6), 0.45, ELF, rot=(-math.pi / 2 + 0.3, 0, 0))
visible([o for o in c9.children_recursive if o.type == "MESH"], [(F(T("s9")), END)])

# ------------------------------------------------------------------ SET B: dark upstairs hallway + stairs (x=60)
XH = 60
NIGHT, NIGHT2 = mat((0.27, 0.32, 0.55)), mat((0.23, 0.27, 0.48))
FLOOR_H = mat((0.42, 0.3, 0.3))
box((2.0, 7.0, 0.1), (XH, -1.5, -0.05), FLOOR_H)
box((0.8, 6.0, 0.02), (XH, -1.8, 0.005), mat((0.6, 0.2, 0.25)))      # runner rug
for k in range(13):
    y0 = 2.0 + k * 0.3
    box((2.0, 0.3, 0.22), (XH, y0 + 0.15, -0.11 - 0.22 * k), FLOOR_H)
    box((2.0, 0.04, 0.04), (XH, y0 + 0.02, -0.02 - 0.22 * k), mat((0.5, 0.36, 0.32)))
box((2.0, 4.0, 0.1), (XH, 7.9, -2.91), FLOOR_H)
for sx in (-1, 1):
    box((0.1, 16, 6.0), (XH + sx * 1.05, 1.9, -0.1), NIGHT)
    for y in np.arange(-4.8, 9.5, 0.6):
        box((0.02, 0.18, 6.0), (XH + sx * 0.99, y, -0.1), NIGHT2)
box((2.2, 0.1, 6.0), (XH, -5.0, -0.1), NIGHT)
box((2.2, 16, 0.1), (XH, 1.9, 2.65), mat((0.18, 0.2, 0.35)))
box((2.2, 0.1, 2.8), (XH, 9.85, -0.1 + 1.6), NIGHT)
# warm light from downstairs: open door at the bottom + light patch + moving shadow
box((0.75, 0.1, 2.25), (XH - 0.55, 9.8, -1.8), NIGHT)
box((0.75, 0.1, 2.25), (XH + 0.55, 9.8, -1.8), NIGHT)
door = plane(0.9, 2.2, (XH, 9.75, -1.81), mat((1.0, 0.68, 0.32), emit=2.0), rot=(math.pi / 2, 0, 0))
door.name = "pl_door"
patch = box((1.6, 2.2, 0.01), (XH, 8.4, -2.855), mat((0.95, 0.62, 0.32), emit=1.0))
patch.name = "pl_patch"
SH_O = empty((XH - 0.6, 8.2, -2.84))
for nm, (r, loc, sc) in enumerate(((0.28, (0, 0, 0), (1.0, 1.4, 0.01)), (0.16, (0, 0.55, 0), (1, 1, 0.01)), (0.1, (0.05, 0.85, 0), (0.8, 1.6, 0.01)))):
    o = sphere(r, loc, mat((0.35, 0.2, 0.12)), SH_O, scale=sc, seg=20)
    o.name = "pl_shad"
kf(SH_O, "location", 0, (XH - 0.65, 8.3, -2.84)); kf(SH_O, "location", F(2.6), (XH - 0.65, 8.3, -2.84)); kf(SH_O, "location", F(4.3), (XH + 0.55, 8.3, -2.84))
# banister
for k in range(14):
    cyl(0.025, 0.85, (XH + 0.85, 2.0 + k * 0.3, 0.42 - 0.22 * k), WOOD)
cyl(0.045, 4.84, (XH + 0.85, 3.95, -0.59), WOOD, rot=(0.94, 0, 0))
box((2.2, 0.1, 0.8), (XH, 9.8, -0.3), NIGHT)
cyl(0.06, 1.1, (XH + 0.85, 1.95, 0.55), WOOD); sphere(0.07, (XH + 0.85, 1.95, 1.12), WOOD)
# moonlit window (left wall), family photos, wall clock 3:00, night light
win = plane(0.9, 1.1, (XH - 0.98, -1.4, 1.6), mat((0.55, 0.7, 1.0), emit=1.2), rot=(math.pi / 2, 0, math.pi / 2))
win.name = "pl_win"
for dz, dy in ((0, 0), ):
    box((0.06, 0.06, 1.2), (XH - 0.96, -1.4, 1.6), TRIM); box((0.06, 1.0, 0.06), (XH - 0.96, -1.4, 1.6), TRIM)
    box((0.06, 1.1, 0.08), (XH - 0.96, -1.4, 2.17), TRIM); box((0.06, 1.1, 0.08), (XH - 0.96, -1.4, 1.03), TRIM)
sphere(0.12, (XH - 0.95, -1.15, 1.95), mat((1, 1, 0.9), emit=2.5), scale=(0.2, 1, 1), seg=12)
box((0.12, 1.0, 0.06), (XH - 0.93, -1.4, 1.08), SNOW)
for k, (y, z, c) in enumerate(((0.3, 1.7, (0.5, 0.7, 0.9)), (1.1, 1.5, (0.9, 0.7, 0.4)), (-3.2, 1.6, (0.45, 0.65, 0.45)))):
    box((0.05, 0.55, 0.7), (XH + 0.98, y, z), GOLD)
    box((0.05, 0.47, 0.62), (XH + 0.96, y, z), mat(c))
    sphere(0.1, (XH + 0.94, y, z + 0.05), SKIN_A, scale=(0.2, 1, 1))
    if k == 1:                                                         # funny family photo: Opa with a white beard
        sphere(0.11, (XH + 0.93, y, z - 0.08), FUR, scale=(0.2, 1, 0.9))
        cone(0.1, 0.0, 0.18, (XH + 0.93, y, z + 0.2), RED, rot=(0, 0, 0))
cyl(0.2, 0.05, (XH + 0.98, -2.2, 1.85), WOOD, rot=(0, math.pi / 2, 0))
cyl(0.17, 0.06, (XH + 0.97, -2.2, 1.85), FUR, rot=(0, math.pi / 2, 0))
text("3:00", 0.11, (XH + 0.93, -2.2, 1.85), BLK, rot=(math.pi / 2, 0, -math.pi / 2))
sphere(0.05, (XH + 0.98, -0.5, 0.35), mat((1, 0.85, 0.4), emit=2.0), scale=(0.4, 1, 1), seg=10)
box((0.05, 0.9, 2.1), (XH - 0.98, -3.8, 1.05), mat((0.35, 0.25, 0.25)))  # bedroom door (mine)
sphere(0.04, (XH - 0.94, -3.45, 1.0), GOLD)
TEDDY = empty((XH - 0.6, -0.4, 0))
sphere(0.15, (0, 0, 0.15), FUR_BR, TEDDY); sphere(0.11, (0, 0, 0.36), FUR_BR, TEDDY)
for sx in (-1, 1):
    sphere(0.045, (sx * 0.08, 0, 0.46), FUR_BR, TEDDY)
yaw_cam([(F(0.0), (XH, -3.2, 1.62), (XH, 3.0, 1.45)), (F(1.9), (XH, -0.9, 1.65), (XH, 4.0, 0.9)),
         (F(3.0), (XH - 0.05, 1.2, 1.62), (XH, 6.5, -1.6)), (F(T("s2")), (XH, 1.55, 1.6), (XH, 7.5, -2.3))], 22, "s1")
