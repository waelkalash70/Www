# ====================================================================== POV: Dein Hund kann plötzlich reden
VOICE = "/home/user/Www/audio/pov_hund/%s.mp3"
VO = {"01": 0.5, "02": 4.1, "03": 7.8, "04": 10.4, "05": 14.4, "06": 19.1, "07": 21.5, "08": 25.8, "09": 30.5}
DUR = {"01": 3.32, "02": 3.4, "03": 2.27, "04": 3.71, "05": 4.44, "06": 2.12, "07": 4.05, "08": 4.28, "09": 3.71}
BLK = mat((0.08, 0.07, 0.08))
GOLD = mat((1.0, 0.78, 0.2), emit=0.6)
TRIM = mat((0.98, 0.97, 0.94))
DOGC, DOGL = mat((0.86, 0.6, 0.32)), mat((0.98, 0.92, 0.8))
KIB = mat((0.5, 0.3, 0.15))

def dog(loc, rot_z):
    R = empty(loc, (0, 0, rot_z))
    D = {"R": R}
    BODY = empty((0, 0, 0), parent=R); D["body"] = BODY; D["spine"] = BODY
    sphere(0.3, (0, -0.06, 0.4), DOGC, BODY, scale=(0.85, 1.0, 1.15))
    sphere(0.2, (0, 0.12, 0.47), DOGL, BODY, scale=(0.9, 0.6, 1.2))                    # white chest
    for sx in (-1, 1):
        sphere(0.17, (sx * 0.19, -0.12, 0.18), DOGC, BODY, scale=(0.9, 1.25, 1.0))      # haunches
        box((0.12, 0.22, 0.08), (sx * 0.2, 0.08, 0.04), DOGL, BODY, bevel=0.04)        # back paws
    for side, sx in (("L", -1), ("R", 1)):
        lg = empty((sx * 0.12, 0.13, 0.52), parent=BODY)
        cyl(0.06, 0.46, (0, 0, -0.23), DOGC, lg)
        sphere(0.075, (0, 0.03, -0.47), DOGL, lg, scale=(1, 1.3, 0.75))
        D["leg" + side] = lg
    tl = empty((0, -0.32, 0.16), parent=BODY); D["tail"] = tl
    cyl(0.045, 0.38, (0, -0.06, 0.17), DOGC, tl, rot=(-0.4, 0, 0))
    sphere(0.06, (0, -0.13, 0.35), DOGL, tl)
    Hd = empty((0, 0.08, 0.86), parent=BODY); D["head"] = Hd
    sphere(0.22, (0, 0, 0.05), DOGC, Hd, scale=(1.0, 0.95, 0.95), seg=32)
    sphere(0.13, (0, 0.17, -0.04), DOGL, Hd, scale=(0.95, 1.15, 0.8))                  # snout
    sphere(0.04, (0, 0.32, 0.0), BLK, Hd, scale=(1.2, 0.9, 0.9), seg=14)               # nose
    sphere(0.09, (0, 0.1, 0.2), DOGL, Hd, scale=(0.6, 1.0, 0.6))                       # forehead blaze
    D["eyes"] = []
    for sx in (-1, 1):
        e = empty((sx * 0.085, 0.165, 0.09), parent=Hd)
        sphere(0.058, (0, 0, 0), mat((0.97, 0.97, 0.97), emit=1.0), e, scale=(1, 0.45, 1.2), seg=16)
        sphere(0.03, (0, 0.024, -0.005), BLK, e, scale=(1, 0.5, 1.1), seg=12)
        sphere(0.01, (0.01, 0.04, 0.012), mat((1, 1, 1), emit=2.0), e, seg=8)
        D["eyes"].append(e)
    D["brows"] = []
    for sx in (-1, 1):
        b = empty((sx * 0.085, 0.175, 0.17), parent=Hd)
        box((0.075, 0.03, 0.022), (0, 0, 0), mat((0.55, 0.35, 0.18)), b, bevel=0.01)
        D["brows"].append(b)
    M = empty((0, 0.29, -0.09), parent=Hd)
    sphere(0.07, (0, 0, 0), mat((0.25, 0.05, 0.06)), M, scale=(1, 0.5, 0.6))
    sphere(0.03, (0, 0.006, -0.02), mat((0.95, 0.45, 0.5)), M, scale=(1.1, 0.4, 0.4))
    M.scale = (0.7, 1, 0.1); D["mouth"] = M
    D["ears"] = []
    for sx in (-1, 1):
        ea = empty((sx * 0.18, -0.03, 0.17), (0, -sx * 0.25, 0), parent=Hd)
        box((0.1, 0.06, 0.26), (sx * 0.03, 0, -0.12), mat((0.6, 0.38, 0.18)), ea, bevel=0.04)
        D["ears"].append(ea)
    cyl(0.16, 0.06, (0, 0.07, 0.69), mat((0.85, 0.15, 0.2)), BODY, rot=(0.3, 0, 0))   # collar
    sphere(0.035, (0, 0.21, 0.63), GOLD, BODY, scale=(1, 0.4, 1), seg=12)
    return D

def dbrows(D, f, lift=0.0, tilt=0.0, asym=0.0):
    for i, b in enumerate(D["brows"]):
        sx = -1 if i == 0 else 1
        kf(b, "location", f, (sx * 0.085, 0.175, 0.17 + lift + (asym if sx > 0 else 0)))
        kf(b, "rotation_euler", f, (0, sx * tilt, 0))

def wag(D, t0, t1, speed=0.18, amp=0.6):
    for k, t in enumerate(np.arange(t0, t1, speed)):
        kf(D["tail"], "rotation_euler", F(t), (0, amp if k % 2 else -amp, 0))

def ears(D, f, up=0.0):
    for i, e in enumerate(D["ears"]):
        sx = -1 if i == 0 else 1
        kf(e, "rotation_euler", f, (-up * 0.5, -sx * (0.25 + up * 0.9), 0))

def paw(D, side, f, rx=0.0, rz=0.0):
    kf(D["leg" + side], "rotation_euler", f, (rx, 0, rz))

# ------------------------------------------------------------------ SET A: sunny kitchen + living area (x=0)
T1, T2 = mat((0.96, 0.94, 0.9)), mat((0.78, 0.86, 0.9))
for i in range(-9, 5):
    for j in range(-3, 5):
        box((1.0, 1.0, 0.05), (i + 0.5, j + 0.5, -0.025), T1 if (i + j) % 2 else T2)
WALL = mat((0.72, 0.88, 0.8)); WALL2 = mat((0.98, 0.9, 0.62))
box((8.2, 0.2, 3.4), (0, 5.05, 1.7), WALL)                                 # back wall (kitchen)
box((0.2, 8.2, 3.4), (4.05, 1.0, 1.7), WALL)
box((14, 0.2, 3.4), (-2.0, -3.05, 1.7), WALL)
box((5.2, 0.2, 3.4), (-6.5, 5.05, 1.7), WALL2)                             # living area walls
box((0.2, 8.2, 3.4), (-9.05, 1.0, 1.7), WALL2)
box((0.3, 1.6, 3.4), (-4.0, 4.2, 1.7), WALL)                               # partial divider
box((0.3, 1.4, 3.4), (-4.0, -2.3, 1.7), WALL)
box((0.3, 3.2, 0.6), (-4.0, 1.0, 3.1), WALL)
box((14, 8.4, 0.1), (-2.5, 1.0, 3.45), mat((0.98, 0.98, 0.96), emit=1.0))
for (lx, ly, sx, sy) in ((0, 4.93, 8, 0.05), (3.93, 1.0, 0.05, 8), (-6.5, 4.93, 5, 0.05), (-8.93, 1.0, 0.05, 8)):
    box((sx, sy, 0.12), (lx, ly, 0.06), TRIM)
# counters along the back wall, sink + window, upper cabinets, stove, coffee machine
CAB, TOP = mat((0.98, 0.98, 0.96)), mat((0.55, 0.42, 0.32))
box((7.6, 0.65, 0.9), (0.0, 4.6, 0.45), CAB, bevel=0.02)
box((7.7, 0.72, 0.06), (0.0, 4.58, 0.93), TOP)
for x in np.arange(-3.4, 3.8, 0.76):
    box((0.02, 0.02, 0.8), (x, 4.27, 0.45), mat((0.8, 0.8, 0.8)))
    box((0.16, 0.03, 0.03), (x + 0.38, 4.26, 0.75), mat((0.6, 0.6, 0.62)))
for x in (-3.0, -2.2, 2.2, 3.0):
    box((0.76, 0.4, 0.8), (x, 4.78, 2.4), CAB, bevel=0.02)
    box((0.03, 0.03, 0.18), (x + 0.3, 4.57, 2.15), mat((0.6, 0.6, 0.62)))
box((1.0, 0.5, 0.08), (0.0, 4.6, 0.92), mat((0.75, 0.78, 0.82)))           # sink
cyl(0.025, 0.35, (0.0, 4.82, 1.1), mat((0.75, 0.78, 0.82))); cyl(0.02, 0.25, (0, 4.7, 1.27), mat((0.75, 0.78, 0.82)), rot=(math.pi / 2, 0, 0))
plane(2.2, 1.4, (0.0, 4.94, 2.0), mat((0.55, 0.82, 1.0), emit=1.0), rot=(math.pi / 2, 0, 0)).name = "pl_sky"
sphere(0.3, (0.6, 4.93, 2.4), mat((1.0, 0.95, 0.6), emit=1.5), scale=(1, 0.1, 1))
for k in range(5):
    sphere(0.25 + 0.08 * (k % 2), (-0.9 + 0.42 * k, 4.93, 1.42 + 0.05 * (k % 3)), mat((0.35, 0.68, 0.35)), scale=(1, 0.1, 1))
for x in (-1.1, 0.0, 1.1):
    box((0.08, 0.12, 1.5), (x, 4.9, 2.0), TRIM)
for z in (1.25, 2.75):
    box((2.3, 0.12, 0.08), (0, 4.9, z), TRIM)
for k, c in enumerate(((0.95, 0.4, 0.35), (0.98, 0.8, 0.3), (0.5, 0.75, 0.4))):
    cyl(0.07, 0.13, (-0.7 + 0.25 * k, 4.75, 1.33), mat(c)); sphere(0.09, (-0.7 + 0.25 * k, 4.75, 1.47), mat((0.3, 0.65, 0.3)))
box((0.9, 0.62, 0.05), (2.0, 4.6, 0.97), mat((0.15, 0.15, 0.17)))          # stove
for dx in (-0.2, 0.2):
    for dy in (-0.15, 0.15):
        cyl(0.11, 0.01, (2.0 + dx, 4.6 + dy, 1.0), mat((0.3, 0.3, 0.32)))
cyl(0.18, 0.2, (1.8, 4.5, 1.1), mat((0.85, 0.2, 0.2))); cyl(0.19, 0.03, (1.8, 4.5, 1.21), mat((0.85, 0.2, 0.2)))
box((0.3, 0.3, 0.42), (-1.6, 4.65, 1.17), mat((0.2, 0.2, 0.22)), bevel=0.04)   # coffee machine
cyl(0.05, 0.08, (-1.6, 4.48, 1.0), mat((0.97, 0.97, 0.97)))
cyl(0.18, 0.08, (-2.6, 4.55, 1.0), mat((0.9, 0.85, 0.75)))                     # fruit bowl
for k, c in enumerate(((0.95, 0.2, 0.2), (1.0, 0.8, 0.1), (0.4, 0.8, 0.2), (1.0, 0.55, 0.1))):
    sphere(0.07, (-2.68 + 0.06 * k, 4.55 + 0.04 * (k % 2), 1.08), mat(c))
# fridge with magnets + drawing
box((0.9, 0.8, 2.1), (3.5, 3.4, 1.05), mat((0.92, 0.94, 0.96)), bevel=0.06)
box((0.04, 0.03, 0.5), (3.07, 3.1, 1.5), mat((0.6, 0.6, 0.62)))
for k, (y, z, c) in enumerate(((3.6, 1.6, (0.95, 0.3, 0.3)), (3.3, 1.2, (0.3, 0.6, 0.95)), (3.75, 1.0, (0.98, 0.8, 0.2)))):
    sphere(0.04, (3.05, y, z), mat(c), scale=(0.4, 1, 1), seg=10)
box((0.02, 0.35, 0.45), (3.05, 3.5, 1.35), mat((0.98, 0.98, 0.98)))
sphere(0.08, (3.04, 3.45, 1.32), DOGC, scale=(0.2, 1.2, 0.8)); sphere(0.05, (3.04, 3.56, 1.42), DOGC, scale=(0.2, 1, 1))
# wall clock 7:30 + calendar + plants
cyl(0.25, 0.05, (-2.0, 4.93, 2.9), mat((0.95, 0.4, 0.35)), rot=(math.pi / 2, 0, 0))
cyl(0.21, 0.06, (-2.0, 4.92, 2.9), TRIM, rot=(math.pi / 2, 0, 0))
text("7:30", 0.13, (-2.0, 4.88, 2.9), BLK, rot=(math.pi / 2, 0, math.pi))
box((0.02, 0.5, 0.6), (3.94, 0.0, 1.9), TRIM)
box((0.02, 0.5, 0.15), (3.93, 0.0, 2.12), mat((0.9, 0.3, 0.3)))
plant(3.6, -2.6, 1.0)
# kitchen table + chairs, phone on table later held by the dog
TB = mat((0.72, 0.52, 0.35))
box((1.3, 0.9, 0.06), (2.6, -1.1, 0.75), TB, bevel=0.02)
for dx in (-0.55, 0.55):
    for dy in (-0.35, 0.35):
        cyl(0.035, 0.72, (2.6 + dx, -1.1 + dy, 0.36), TB)
CH = mat((0.95, 0.55, 0.3))
def chair(x, y, rz):
    Cc = empty((x, y, 0), (0, 0, rz))
    box((0.48, 0.45, 0.05), (0, 0, 0.45), CH, Cc, bevel=0.02)
    box((0.48, 0.05, 0.5), (0, -0.21, 0.72), CH, Cc, bevel=0.02)
    for dx in (-0.2, 0.2):
        for dy in (-0.18, 0.18):
            cyl(0.025, 0.45, (dx, dy, 0.22), CH, Cc)
chair(2.6, -0.3, math.pi); chair(2.6, -1.9, 0.0); chair(1.6, -1.1, -math.pi / 2)
cyl(0.18, 0.02, (2.9, -1.3, 0.79), TRIM); cyl(0.05, 0.1, (2.3, -1.25, 0.83), mat((0.3, 0.6, 0.9)))
# dog corner: bed, toys, food bag
cyl(0.55, 0.15, (-2.5, 2.5, 0.08), mat((0.4, 0.55, 0.85))); cyl(0.45, 0.16, (-2.5, 2.5, 0.09), mat((0.85, 0.85, 0.95)))
sphere(0.09, (-1.8, 1.9, 0.09), mat((0.95, 0.3, 0.3))); box((0.3, 0.07, 0.07), (-2.2, 1.7, 0.04), TRIM, bevel=0.03, rot=(0, 0, 0.6))
for sx in (-1, 1):
    sphere(0.05, (-2.2 + sx * 0.14 * math.cos(0.6), 1.7 + sx * 0.14 * math.sin(0.6), 0.05), TRIM)
BAGM = mat((0.95, 0.75, 0.2))
box((0.4, 0.25, 0.6), (-1.2, 4.0, 0.3), BAGM, bevel=0.05)
text("WUFF", 0.12, (-1.2, 3.86, 0.35), mat((0.85, 0.2, 0.15)), rot=(math.pi / 2, 0, 0))
# bowl + mat + kibble mound, spill when I drop the bag
box((0.8, 0.55, 0.01), (0.3, 0.15, 0.005), mat((0.9, 0.3, 0.35)), bevel=0.005)
cone(0.2, 0.15, 0.1, (0.3, 0.15, 0.05), mat((0.25, 0.5, 0.85)), rot=(math.pi, 0, 0))
cyl(0.15, 0.02, (0.3, 0.15, 0.04), mat((0.15, 0.3, 0.55)))
text("BELLO", 0.05, (0.3, -0.035, 0.05), TRIM, rot=(math.pi / 2, 0, 0))
MOUND = empty((0.3, 0.15, 0.08))
for k in range(9):
    a = k / 9 * math.tau
    sphere(0.035, (math.cos(a) * 0.08, math.sin(a) * 0.08, 0.0), KIB, MOUND, seg=8)
sphere(0.11, (0, 0, -0.02), KIB, MOUND, scale=(1, 1, 0.45), seg=14)
kf(MOUND, "scale", F(1.6), (0.01, 0.01, 0.01)); kf(MOUND, "scale", F(3.6), (1, 1, 1))
random.seed(4)
SPILL = []
for k in range(26):
    o = sphere(0.025, (random.uniform(-0.5, 0.9), random.uniform(-0.6, -0.05), 0.02), KIB, seg=8)
    SPILL.append(o)
visible(SPILL, [(F(7.9), END)])
# living area: rug with the "stain", couch, plant, TV, robot vacuum
cyl(1.5, 0.02, (-6.3, 1.2, 0.01), mat((0.85, 0.65, 0.45))); cyl(1.2, 0.025, (-6.3, 1.2, 0.012), mat((0.92, 0.85, 0.72)))
STAIN = sphere(0.32, (-6.1, 1.0, 0.03), mat((0.55, 0.38, 0.2)), scale=(1.2, 0.8, 0.02), seg=20)
STAIN.name = "pl_stain"
sphere(0.12, (-5.75, 1.25, 0.03), mat((0.55, 0.38, 0.2)), scale=(1, 0.7, 0.02), seg=14).name = "pl_stain"
COUCH = mat((0.9, 0.45, 0.35))
box((2.8, 1.0, 0.45), (-6.4, 4.2, 0.3), COUCH, bevel=0.1)
box((2.8, 0.3, 0.9), (-6.4, 4.65, 0.6), COUCH, bevel=0.1)
for dx in (-1.35, 1.35):
    box((0.25, 1.0, 0.65), (-6.4 + dx, 4.2, 0.4), COUCH, bevel=0.08)
SHRED = box((0.5, 0.4, 0.25), (-6.6, 2.0, 0.13), mat((0.98, 0.85, 0.4)), bevel=0.1, rot=(0.2, 0.1, 0.5))  # chewed pillow
for k in range(7):
    sphere(0.06, (-6.9 + random.uniform(-0.4, 0.6), 1.7 + random.uniform(-0.4, 0.5), 0.04), TRIM, scale=(1, 1, 0.6), seg=10)
plant(-8.4, 4.3, 1.3)
box((0.1, 1.6, 0.9), (-8.95, 1.2, 1.5), BLK)
box((0.05, 1.45, 0.78), (-8.9, 1.2, 1.5), mat((0.3, 0.5, 0.8), emit=0.8))
VAC = empty((-3.2, 0.9, 0))
cyl(0.22, 0.08, (0, 0, 0.05), mat((0.25, 0.25, 0.28)), VAC)
cyl(0.16, 0.02, (0, 0, 0.095), mat((0.5, 0.5, 0.55)), VAC)
sphere(0.03, (0, 0.17, 0.1), mat((0.3, 1.0, 0.5), emit=3.0), VAC, seg=8)
kf(VAC, "location", 0, (-3.2, 0.9, 0)); kf(VAC, "location", F(22.4), (-3.2, 0.9, 0))
kf(VAC, "location", F(24.4), (-0.55, 0.5, 0)); kf(VAC, "location", F(24.7), (-0.62, 0.45, 0)); kf(VAC, "location", F(25.6), (-0.4, -0.2, 0))
kf(VAC, "rotation_euler", F(22.4), (0, 0, -1.4)); kf(VAC, "rotation_euler", F(24.4), (0, 0, -1.6)); kf(VAC, "rotation_euler", F(25.0), (0, 0, -0.4))

# ---- BELLO
DP = (0.3, 0.85, 0)
B = dog(DP, math.pi)
blob(B["R"], 0.42)
for n in ("02", "04", "05", "07", "08"):
    lipsync(B, envelope(VOICE % n, VO[n]), F(VO[n]), F(VO[n] + DUR[n]) + 2, base=0.1, gain=1.1)
blinks(B, 0, F(35), seed=9)
BD, HD = B["body"], B["head"]
# s1: waits, wagging, head tilt
wag(B, 0.0, 4.0, 0.2, 0.6); ears(B, 0, 0.1)
kf(HD, "rotation_euler", F(1.0), (0, 0.25, 0)); kf(HD, "rotation_euler", F(2.4), (-0.25, 0.0, 0))   # looks down at the bowl
# s2: looks at bowl, then up at me, unimpressed
kf(HD, "rotation_euler", F(4.0), (-0.35, 0, 0)); kf(HD, "rotation_euler", F(4.6), (-0.3, 0, 0.0)); kf(HD, "rotation_euler", F(5.1), (-0.12, 0, 0.12))
eyes_scale(B, F(4.6), 1.0); eyes_scale(B, F(5.0), 0.55); dbrows(B, F(4.6), 0.0); dbrows(B, F(5.0), -0.01, -0.1, 0.04)
kf(B["tail"], "rotation_euler", F(4.0), (0, 0.0, 0))
paw(B, "R", F(6.3), 0.0); paw(B, "R", F(6.6), 1.2, -0.2); paw(B, "R", F(7.5), 1.2, -0.2)                 # "Ernsthaft?" paw gesture
kf(HD, "rotation_euler", F(6.6), (-0.15, 0, -0.18))
# s3: I freak out – he stays calm, blinks
paw(B, "R", F(8.0), 0.0, 0.0); eyes_scale(B, F(8.0), 0.6); dbrows(B, F(8.0), 0.0, -0.05)
kf(HD, "rotation_euler", F(8.0), (0.0, 0, 0.1))
# s4: casual shrug "seit sieben Jahren"
eyes_scale(B, F(10.5), 0.5); dbrows(B, F(10.5), 0.01, 0.0, 0.04)
kf(HD, "rotation_euler", F(10.5), (0, 0.2, 0)); kf(HD, "rotation_euler", F(12.4), (0, -0.15, 0.15))
paw(B, "L", F(12.3), 0.0); paw(B, "L", F(12.6), 1.3, 0.4); paw(B, "L", F(14.0), 1.3, 0.4)
ears(B, F(12.4), 0.35); ears(B, F(14.0), 0.1)
# s5: points to the living room "Das auf dem Teppich…"
paw(B, "L", F(14.4), 0.0, 0.0); paw(B, "R", F(15.6), 1.5, -0.9); paw(B, "R", F(18.6), 1.5, -0.9)
kf(HD, "rotation_euler", F(15.4), (0, 0, -0.5)); kf(HD, "rotation_euler", F(18.0), (0, 0, -0.45))
eyes_scale(B, F(15.5), 0.8)
# s6: "Wir haben gar keine Katze." – frozen, eyes wide, ears up, sweat drop
paw(B, "R", F(19.2), 0.0, 0.0); kf(HD, "rotation_euler", F(19.2), (0, 0, 0))
eyes_scale(B, F(19.6), 1.0); eyes_scale(B, F(19.9), 1.35, 1.1); dbrows(B, F(19.6), 0.0); dbrows(B, F(19.9), 0.04, 0.12)
ears(B, F(19.9), 0.6); kf(B["mouth"], "scale", F(19.9), (0.5, 1, 0.1)); kf(B["mouth"], "scale", F(21.3), (0.5, 1, 0.1))
DROP = sphere(0.04, (0.17, 0.05, 0.2), mat((0.55, 0.8, 1.0), emit=0.8), HD, scale=(0.9, 0.6, 1.3), seg=12)
kf(DROP, "location", F(20.0), (0.17, 0.05, 0.2)); kf(DROP, "location", F(21.4), (0.2, 0.05, 0.02))
visible([DROP], [(F(20.0), F(21.5))])
# s7: nervous laugh, looks around, then points at the vacuum
eyes_scale(B, F(21.6), 0.45, 1.05); dbrows(B, F(21.6), 0.03, 0.15)
for k, t in enumerate(np.arange(21.7, 23.3, 0.2)):
    kf(BD, "location", F(t), (0, 0, 0.02 if k % 2 else 0.0))
kf(HD, "rotation_euler", F(22.6), (0, 0, 0.3)); kf(HD, "rotation_euler", F(23.2), (0, 0, -0.35))
eyes_scale(B, F(23.5), 1.1); dbrows(B, F(23.5), 0.04, 0.0)
paw(B, "L", F(23.6), 0.0); paw(B, "L", F(24.0), 1.4, 0.9); paw(B, "L", F(25.6), 1.4, 0.9)
wag(B, 24.1, 25.6, 0.15, 0.7)
# s8: excited, jumps, pizza dream
paw(B, "L", F(25.8), 0.0, 0.0); eyes_scale(B, F(25.9), 1.2, 1.05); dbrows(B, F(25.9), 0.05, 0.0)
ears(B, F(25.9), 0.5)
for k, t in enumerate(np.arange(25.9, 30.3, 0.22)):
    kf(B["R"], "location", F(t), (DP[0], DP[1], 0.12 if k % 2 else 0.0))
    ears(B, F(t), 0.8 if k % 2 else 0.2)
wag(B, 25.9, 30.4, 0.1, 0.8)
paw(B, "R", F(28.3), 0.3); paw(B, "R", F(28.6), 2.6, -0.2); paw(B, "L", F(28.6), 2.6, 0.2)
BUB = empty((0.3, 0.85, 1.75))
for k, (x, z, rr) in enumerate(((-0.25, 0.0, 0.25), (0.0, 0.1, 0.3), (0.25, 0.0, 0.25), (0.0, -0.12, 0.25), (-0.12, 0.18, 0.2), (0.14, 0.18, 0.2))):
    sphere(rr, (x, 0.05, z), mat((0.99, 0.99, 0.99), emit=1.0), BUB, scale=(1, 0.3, 1))
for k, (x, z, rr) in enumerate(((0.05, -0.45, 0.06), (0.03, -0.6, 0.04))):
    sphere(rr, (x, 0.05, z), mat((0.99, 0.99, 0.99), emit=1.0), BUB, scale=(1, 0.3, 1), seg=10)
PZ = mat((0.92, 0.65, 0.3)); PZS = mat((0.92, 0.3, 0.2)); PEP = mat((0.7, 0.1, 0.12))
cyl(0.24, 0.03, (0, -0.05, 0.03), PZ, BUB, rot=(math.pi / 2, 0, 0))
cyl(0.2, 0.03, (0, -0.07, 0.03), PZS, BUB, rot=(math.pi / 2, 0, 0))
for k in range(6):
    a = k / 6 * math.tau
    cyl(0.04, 0.02, (math.cos(a) * 0.11, -0.09, 0.03 + math.sin(a) * 0.11), PEP, BUB, rot=(math.pi / 2, 0, 0))
kf(BUB, "scale", F(28.3), (0.01, 0.01, 0.01)); kf(BUB, "scale", F(28.6), (1.15, 1.15, 1.15)); kf(BUB, "scale", F(28.8), (1, 1, 1))
visible([o for o in BUB.children_recursive if o.type == "MESH"], [(F(28.3), F(30.4))])
sparkles((0.3, 0.6, 1.4), 28.4, n=14, rad=0.6, seed=5)
# s9/s10: Bello sits on the chair, orders pizza on MY phone
kf(B["R"], "location", F(30.39), (DP[0], DP[1], 0.0)); kf(B["R"], "location", F(30.4), (2.6, -0.25, 0.47))
kf(B["R"], "rotation_euler", F(30.39), (0, 0, math.pi)); kf(B["R"], "rotation_euler", F(30.4), (0, 0, math.pi))
for fc in fcurves(B["R"]):
    for k in fc.keyframe_points:
        if k.co[0] >= F(30.38):
            k.interpolation = "CONSTANT"
kf(B["tail"], "rotation_euler", F(30.4), (0, 0, 0))
paw(B, "L", F(30.4), 1.25, 0.25); paw(B, "R", F(30.4), 1.25, -0.25)
kf(HD, "rotation_euler", F(30.4), (-0.3, 0, 0)); eyes_scale(B, F(30.4), 0.8); dbrows(B, F(30.4), 0.0, -0.08)
for k, t in enumerate(np.arange(31.0, 34.8, 0.3)):
    paw(B, "R", F(t), 1.25 if k % 2 else 1.05, -0.25)                     # tap tap tap
eyes_scale(B, F(33.6), 1.15); dbrows(B, F(33.6), 0.05, 0.0); kf(B["mouth"], "scale", F(33.6), (0.9, 1, 0.5))
wag(B, 33.6, 34.9, 0.12, 0.7)
PH = empty((0, 0.4, 0.52), (0.64, 0, 0), parent=B["R"])
box((0.16, 0.32, 0.014), (0, 0, 0), mat((0.05, 0.05, 0.06)), PH, bevel=0.01)
S0 = plane(0.145, 0.305, (0, 0, 0.0075), img_mat(os.path.join(UI, "h_phone0.png"), 1.2), PH)
S1 = plane(0.145, 0.305, (0, 0, 0.0076), img_mat(os.path.join(UI, "h_phone1.png"), 1.2), PH)
visible([o for o in PH.children_recursive if o.type == "MESH"], [(F(30.4), END)])
visible([S0], [(F(30.4), F(33.6))]); visible([S1], [(F(33.6), END)])

# camera rigs ---------------------------------------------------------------
c1 = yaw_cam([(F(0.0), (0.25, -1.3, 1.65), (0.3, 0.6, 0.15)), (F(2.6), (0.25, -1.2, 1.65), (0.3, 0.7, 0.35)),
              (F(T("s2")), (0.25, -1.15, 1.65), (0.3, 0.85, 0.75))], 22, "s1")
BAG = empty((0.1, -0.2, -0.8), (0.3, 0.9, 0.2), parent=c1)
box((0.16, 0.1, 0.24), (0, 0, 0), BAGM, BAG, bevel=0.03)
text("WUFF", 0.05, (0, -0.052, 0.02), mat((0.85, 0.2, 0.15)), BAG, rot=(math.pi / 2, 0, 0))
for sx in (-1, 1):
    A_ = empty((sx * 0.15, -0.33, -0.62), (math.radians(-55), 0, sx * 0.3), parent=c1)
    box((0.1, 0.36, 0.1), (0, 0.06, 0), mat((0.3, 0.45, 0.7)), A_, bevel=0.035)
    box((0.09, 0.1, 0.045), (0, -0.16, 0), SKIN_A, A_, bevel=0.02)
kf(BAG, "rotation_euler", F(0.5), (0.3, 0.2, 0.2)); kf(BAG, "rotation_euler", F(1.6), (0.3, 1.3, 0.2)); kf(BAG, "rotation_euler", F(3.6), (0.3, 1.4, 0.2))
visible([o for o in c1.children_recursive if o.type == "MESH"], [(0, F(T("s2")))])
yaw_cam([(F(T("s2")), (0.25, -0.45, 0.98), (0.3, 0.85, 0.85)), (F(T("s3")), (0.25, -0.3, 0.98), (0.3, 0.85, 0.86))], 26, "s2")
yaw_cam([(F(T("s3")), (0.25, -1.0, 1.6), (0.3, 0.85, 0.5)), (F(T("s3") + 0.25), (0.15, -2.0, 1.78), (0.3, 0.85, 0.55)),
         (F(T("s4")), (0.15, -2.1, 1.75), (0.3, 0.85, 0.55))], 24, "s3")
yaw_cam([(F(T("s4")), (-0.3, -0.35, 0.95), (0.3, 0.85, 0.85)), (F(T("s5")), (-0.25, -0.25, 0.95), (0.3, 0.85, 0.86))], 26, "s4")
yaw_cam([(F(T("s5")), (0.6, -1.1, 1.45), (0.3, 0.85, 0.75)), (F(15.9), (0.6, -1.1, 1.5), (0.3, 0.85, 0.75)),
         (F(16.9), (0.1, -0.6, 1.55), (-6.1, 1.0, 0.1)), (F(T("s6")), (-0.2, -0.4, 1.5), (-6.1, 1.1, 0.15))], 24, "s5")
yaw_cam([(F(T("s6")), (0.25, -0.55, 1.15), (0.3, 0.85, 0.85)), (F(T("s7")), (0.25, -0.4, 1.12), (0.3, 0.85, 0.88))], 26, "s6")
yaw_cam([(F(T("s7")), (0.5, -1.6, 1.25), (0.0, 0.7, 0.5)), (F(T("s8")), (0.4, -1.4, 1.2), (-0.2, 0.6, 0.4))], 22, "s7")
yaw_cam([(F(T("s8")), (0.3, -1.5, 1.2), (0.3, 0.85, 0.85)), (F(T("s9")), (0.3, -1.3, 1.25), (0.3, 0.85, 1.0))], 22, "s8")
yaw_cam([(F(T("s9")), (2.15, -2.0, 1.25), (2.6, -0.3, 0.95)), (F(T("s10")), (2.25, -1.85, 1.25), (2.6, -0.3, 0.95))], 26, "s9")
yaw_cam([(F(T("s10")), (3.55, -0.1, 1.85), (2.6, -0.65, 0.95)), (F(T("end")), (3.45, -0.2, 1.75), (2.6, -0.65, 0.95))], 30, "s10")
