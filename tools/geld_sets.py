# ====================================================================== POV: Du hast 24 Stunden unbegrenztes Geld
VOICE = "/home/user/Www/audio/pov_geld/%s.mp3"
VO = {"01": 0.5, "02": 4.8, "03": 11.0, "04": 14.1, "05": 18.2, "06": 21.2, "07": 24.4, "08": 26.2, "09": 30.2}
DUR = {"01": 3.97, "02": 5.88, "03": 2.85, "04": 3.79, "05": 2.77, "06": 2.77, "07": 1.49, "08": 3.55, "09": 2.69}
BLK = mat((0.08, 0.07, 0.08))
GOLD = mat((1.0, 0.78, 0.2), emit=0.6)
GOLDB = mat((1.0, 0.8, 0.25), emit=0.9)
TRIM = mat((0.98, 0.97, 0.94))
PJ, SLEEVE = mat((0.35, 0.5, 0.85)), mat((0.3, 0.3, 0.38))

def piggy(loc, rot_z=0.0):
    R = empty(loc, (0, 0, rot_z))
    P = {"R": R}
    sphere(0.32, (0, 0, 0), GOLDB, R, scale=(0.9, 1.15, 0.85), seg=32)
    cyl(0.1, 0.08, (0, 0.37, -0.02), mat((1.0, 0.7, 0.3), emit=0.9), R, rot=(math.pi / 2, 0, 0))
    for sx in (-1, 1):
        sphere(0.022, (sx * 0.04, 0.41, -0.02), mat((0.6, 0.35, 0.1)), R, seg=8)
        cone(0.07, 0.0, 0.14, (sx * 0.15, 0.12, 0.27), GOLDB, R, rot=(0.3, sx * 0.3, 0))
        for sy in (-1, 1):
            cyl(0.05, 0.16, (sx * 0.15, sy * 0.18, -0.3), GOLDB, R)
    box((0.03, 0.16, 0.02), (0, -0.05, 0.27), BLK, R)                             # coin slot
    P["eyes"] = []
    for sx in (-1, 1):
        e = empty((sx * 0.1, 0.27, 0.11), parent=R)
        sphere(0.05, (0, 0, 0), mat((0.97, 0.97, 0.97), emit=1.0), e, scale=(1, 0.45, 1.2), seg=16)
        sphere(0.025, (0, 0.021, -0.004), BLK, e, scale=(1, 0.5, 1.1), seg=12)
        P["eyes"].append(e)
        sphere(0.03, (sx * 0.17, 0.27, -0.02), mat((1.0, 0.55, 0.5)), R, scale=(1, 0.3, 0.65), seg=10)
    M = empty((0, 0.33, -0.13), parent=R)
    sphere(0.05, (0, 0, 0), mat((0.35, 0.1, 0.08)), M, scale=(1, 0.4, 0.55), seg=14)
    M.scale = (0.7, 1, 0.1); P["mouth"] = M
    P["wings"] = []
    for sx in (-1, 1):
        wg = empty((sx * 0.25, -0.05, 0.15), parent=R)
        for k in range(3):
            sphere(0.09 - 0.015 * k, (sx * (0.1 + 0.09 * k), -0.03 * k, 0.03 * k), mat((0.99, 0.99, 0.99), emit=0.8), wg, scale=(1.2, 0.4, 0.7), seg=12)
        P["wings"].append(wg)
    for k in range(5):
        a = k / 5 * math.tau
        sphere(0.025, (math.cos(a) * 0.04, -0.38 - 0.02 * k, 0.05 + math.sin(a) * 0.04), GOLDB, R, seg=8)
    return P

def piggy_anim(P, base, t0, t1, seed=0):
    r = random.Random(seed)
    for k, t in enumerate(np.arange(t0, t1, 0.12)):
        for i, wg in enumerate(P["wings"]):
            sx = -1 if i == 0 else 1
            kf(wg, "rotation_euler", F(t), (0, sx * (0.6 if k % 2 else -0.3), 0))
    for k, t in enumerate(np.arange(t0, t1, 0.6)):
        kf(P["R"], "location", F(t), (base[0], base[1], base[2] + (0.06 if k % 2 else -0.04)))
    f = F(t0) + r.randint(8, 30)
    while f < F(t1) - 6:
        blink(P, f); f += r.randint(45, 80)

def phone_in_hands(cam, img, t_vis, tilt=-10):
    PH = empty((0.0, -0.06, -0.3), (math.radians(tilt), 0, 0), parent=cam)
    box((0.078, 0.162, 0.009), (0, 0, 0), mat((0.05, 0.05, 0.06)), PH, bevel=0.006)
    plane(0.071, 0.153, (0, 0, 0.0047), img_mat(os.path.join(UI, img), 1.3), PH)
    for sx in (-1, 1):
        box((0.034, 0.1, 0.034), (sx * 0.05, -0.075, -0.3), SKIN_A, cam, bevel=0.012, rot=(math.radians(tilt), 0, 0))
        box((0.065, 0.2, 0.065), (sx * 0.07, -0.2, -0.31), PJ if "0" in img else SLEEVE, cam, bevel=0.02, rot=(math.radians(-25), 0, sx * -0.15))
    visible([o for o in cam.children_recursive if o.type == "MESH"], [t_vis])

# ------------------------------------------------------------------ SET A: my small bedroom, morning (x=0)
FL = mat((0.7, 0.5, 0.34)); FL2 = mat((0.64, 0.45, 0.3))
for i in range(9):
    box((0.5, 7.2, 0.05), (-2.25 + i * 0.5 + 0.25, 0.6, -0.025), FL if i % 2 else FL2)
WALLB = mat((0.62, 0.74, 0.92))
box((4.8, 0.2, 3.0), (0, 4.05, 1.5), WALLB)
box((0.2, 7.2, 3.0), (-2.45, 0.6, 1.5), WALLB)
box((0.2, 7.2, 3.0), (2.45, 0.6, 1.5), WALLB)
box((4.8, 0.2, 3.0), (0, -2.85, 1.5), WALLB)
box((5.0, 7.4, 0.1), (0, 0.6, 3.05), mat((0.97, 0.97, 0.95), emit=1.0))
# window with city view (back wall)
plane(1.8, 1.4, (0.6, 3.94, 1.75), mat((0.6, 0.82, 1.0), emit=1.0), rot=(math.pi / 2, 0, 0)).name = "pl_sky"
for k, (x, h, c) in enumerate(((-0.1, 0.9, (0.85, 0.7, 0.55)), (0.35, 1.2, (0.7, 0.75, 0.85)), (0.8, 0.7, (0.9, 0.85, 0.7)), (1.2, 1.05, (0.75, 0.6, 0.55)))):
    box((0.35, 0.02, h), (x, 3.92, 1.05 + h / 2), mat(c, emit=0.8))
    for j in range(int(h / 0.2)):
        box((0.06, 0.01, 0.06), (x - 0.08, 3.91, 1.15 + j * 0.2), mat((1, 0.95, 0.7), emit=1.2))
        box((0.06, 0.01, 0.06), (x + 0.08, 3.91, 1.15 + j * 0.2), mat((1, 0.95, 0.7), emit=1.2))
for x in (-0.3, 0.6, 1.5):
    box((0.08, 0.12, 1.5), (x, 3.9, 1.75), TRIM)
for z in (1.0, 2.5):
    box((1.9, 0.12, 0.08), (0.6, 3.9, z), TRIM)
for x in (-0.55, 1.75):
    box((0.4, 0.1, 1.9), (x, 3.85, 1.75), mat((0.95, 0.75, 0.3)), bevel=0.05)
# bed (I sit on it), nightstand + lamp, wardrobe, desk with laptop, posters, plant, laundry
box((1.6, 2.2, 0.45), (-1.4, 0.3, 0.23), mat((0.45, 0.32, 0.22)), bevel=0.04)
box((1.5, 2.1, 0.2), (-1.4, 0.3, 0.55), TRIM, bevel=0.08)
box((1.55, 1.3, 0.22), (-1.4, 0.0, 0.58), mat((0.35, 0.65, 0.55)), bevel=0.08)
box((0.9, 0.35, 0.18), (-1.4, 1.2, 0.72), TRIM, bevel=0.08)
box((0.45, 0.45, 0.55), (-0.25, 1.4, 0.28), mat((0.45, 0.32, 0.22)), bevel=0.03)
cyl(0.05, 0.3, (-0.25, 1.4, 0.7), BLK); cone(0.17, 0.1, 0.2, (-0.25, 1.4, 0.93), mat((1.0, 0.85, 0.5), emit=1.0))
box((1.2, 0.6, 2.2), (1.7, 2.8, 1.1), mat((0.85, 0.85, 0.82)), bevel=0.03)
box((0.02, 0.02, 1.9), (1.7, 2.49, 1.1), mat((0.6, 0.6, 0.6)))
box((1.3, 0.6, 0.05), (1.75, -0.9, 0.75), mat((0.8, 0.6, 0.4)))
for dx in (-0.55, 0.55):
    box((0.05, 0.5, 0.72), (1.75 + dx, -0.9, 0.37), mat((0.8, 0.6, 0.4)))
box((0.45, 0.3, 0.02), (1.7, -0.95, 0.79), mat((0.3, 0.3, 0.33)))
box((0.45, 0.02, 0.3), (1.7, -1.1, 0.94), mat((0.4, 0.6, 0.9), emit=0.8), rot=(0.25, 0, 0))
for y, z, c1, c2 in ((-0.2, 1.9, (0.95, 0.4, 0.35), (0.98, 0.85, 0.3)), (1.6, 2.0, (0.3, 0.6, 0.95), (0.95, 0.95, 0.95))):
    box((0.03, 0.7, 0.95), (2.33, y, z), mat(c1))
    sphere(0.18, (2.31, y, z + 0.1), mat(c2), scale=(0.2, 1, 1))
plant(-2.0, 3.5, 1.0)
for k, c in enumerate(((0.9, 0.3, 0.3), (0.3, 0.5, 0.85), (0.95, 0.9, 0.85))):
    box((0.4, 0.3, 0.06), (0.4 + 0.2 * k, 0.3 - 0.15 * k, 0.03 + 0.02 * k), mat(c), bevel=0.02, rot=(0, 0, 0.5 * k))
cyl(0.8, 0.02, (0.3, 0.5, 0.01), mat((0.95, 0.85, 0.6)))
# magic piggy appears by the window
PGP = (0.3, 2.4, 1.6)
PG = piggy(PGP, face(PGP, (-0.9, -0.6)))
visible([o for o in PG["R"].children_recursive if o.type == "MESH"], [(F(T("s2")) + 2, F(T("s3")))])
piggy_anim(PG, PGP, T("s2"), T("s3"), 1)
lipsync(PG, envelope(VOICE % "02", VO["02"]), F(VO["02"]), F(VO["02"] + DUR["02"]) + 2)
kf(PG["R"], "scale", F(T("s2")) + 1, (0.01, 0.01, 0.01)); kf(PG["R"], "scale", F(T("s2")) + 8, (1.1, 1.1, 1.1)); kf(PG["R"], "scale", F(T("s2")) + 11, (1, 1, 1))
sparkles((0.3, 2.35, 1.6), T("s2") + 0.05, n=24, rad=0.6, seed=7)
CD1 = text("24:00:00", 0.22, (0.3, 2.3, 2.15), mat((1.0, 0.85, 0.3), emit=2.5), rot=(math.pi / 2, 0, face(PGP, (-0.9, -0.6)) + math.pi))
visible([CD1], [(F(6.6), F(T("s3")))])
c1 = yaw_cam([(F(0.0), (-0.9, -0.5, 1.15), (-0.9, 0.1, 0.55)), (F(T("s2")), (-0.9, -0.45, 1.15), (-0.9, 0.15, 0.6))], 24, "s1")
phone_in_hands(c1, "g_phone0.png", (0, F(T("s2"))), -8)
yaw_cam([(F(T("s2")), (-0.9, -0.6, 1.2), (0.3, 2.4, 1.65)), (F(T("s3")), (-0.6, 0.1, 1.25), (0.3, 2.4, 1.75))], 24, "s2")

# ------------------------------------------------------------------ SET B: breakfast mountain (x=60)
XB = 60
for i in range(8):
    for j in range(8):
        box((1.0, 1.0, 0.05), (XB - 3.5 + i, -1.5 + j, -0.025), mat((0.95, 0.93, 0.88)) if (i + j) % 2 else mat((0.85, 0.75, 0.6)))
box((8, 0.2, 3.2), (XB, 5.0, 1.6), mat((0.98, 0.88, 0.7)))
for x in np.arange(XB - 3.5, XB + 4, 1.4):
    box((0.9, 0.05, 1.6), (x, 4.88, 1.8), mat((0.6, 0.82, 1.0), emit=1.0))
box((1.4, 0.06, 0.1), (XB, 4.85, 2.85), GOLD)
cyl(0.03, 0.6, (XB, 2.0, 2.9), GOLD); cyl(0.35, 0.05, (XB, 2.0, 2.6), GOLD)
for k in range(8):
    a = k / 8 * math.tau
    sphere(0.06, (XB + math.cos(a) * 0.35, 2.0 + math.sin(a) * 0.35, 2.55), mat((1, 0.97, 0.85), emit=2.0), seg=10)
box((3.2, 1.4, 0.06), (XB, 2.0, 0.75), TRIM, bevel=0.02)                # long table with white cloth
box((3.25, 1.45, 0.3), (XB, 2.0, 0.6), TRIM)
for dx in (-1.4, 1.4):
    cyl(0.05, 0.6, (XB + dx, 2.0, 0.3), mat((0.6, 0.45, 0.3)))
PAN, SYR = mat((0.92, 0.7, 0.4)), mat((0.75, 0.42, 0.15))
for k in range(14):                                                       # pancake tower
    cyl(0.22 - 0.002 * k, 0.045, (XB - 0.2, 2.0, 0.81 + k * 0.05), PAN)
cyl(0.17, 0.05, (XB - 0.2, 2.0, 1.52), SYR); box((0.12, 0.12, 0.06), (XB - 0.2, 2.0, 1.57), mat((1.0, 0.95, 0.6)), bevel=0.02)
for k in range(6):
    a = k / 6 * math.tau
    sphere(0.04, (XB - 0.2 + math.cos(a) * 0.15, 2.0 + math.sin(a) * 0.15, 1.56), mat((0.85, 0.1, 0.2)), seg=10)
DON = [(0.95, 0.5, 0.65), (0.5, 0.3, 0.2), (0.98, 0.9, 0.6), (0.6, 0.8, 0.95)]
for k in range(9):                                                        # donut tower
    bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.05, location=(XB + 0.7, 2.1, 0.83 + k * 0.095))
    o = bpy.context.active_object; bpy.ops.object.shade_smooth(); o.data.materials.append(mat(DON[k % 4]))
sphere(0.06, (XB + 0.7, 2.1, 1.7), mat((0.85, 0.1, 0.2)))
for k in range(10):                                                       # croissant pile
    x, y = XB - 1.1 + 0.18 * (k % 4), 1.8 + 0.18 * (k // 4)
    sphere(0.09, (x, y, 0.84 + 0.08 * (k // 4)), mat((0.9, 0.62, 0.3)), scale=(1.6, 0.8, 0.7))
FRU = [(0.95, 0.2, 0.2), (1.0, 0.55, 0.1), (0.4, 0.8, 0.2), (0.6, 0.2, 0.6), (1.0, 0.85, 0.2)]
for lay in range(4):                                                      # fruit pyramid
    for i in range(4 - lay):
        for j in range(4 - lay):
            sphere(0.065, (XB + 1.25 + (i - (3 - lay) / 2) * 0.13, 1.75 + (j - (3 - lay) / 2) * 0.13, 0.85 + lay * 0.1), mat(FRU[(i + j + lay) % 5]), seg=12)
for k in range(5):                                                        # juice glasses
    cyl(0.05, 0.18, (XB - 1.3 + k * 0.6, 1.45, 0.87), mat((1.0, 0.6, 0.15)))
CAKE = [(0.98, 0.9, 0.85), (0.95, 0.6, 0.7), (0.98, 0.9, 0.85)]
for k, (r_, c) in enumerate(zip((0.3, 0.23, 0.16), CAKE)):
    cyl(r_, 0.16, (XB + 0.2, 2.55, 0.87 + k * 0.16), mat(c))
sphere(0.05, (XB + 0.2, 2.55, 1.33), mat((0.85, 0.1, 0.2)))
cyl(0.25, 0.02, (XB - 0.9, 2.5, 0.79), mat((0.85, 0.85, 0.88)))
sphere(0.22, (XB - 0.9, 2.5, 0.8), mat((0.85, 0.85, 0.88)), scale=(1, 1, 0.8))   # silver cloche
sphere(0.03, (XB - 0.9, 2.5, 0.99), mat((0.85, 0.85, 0.88)))
for dx in (-1.2, 0.0, 1.2):
    box((0.45, 0.45, 0.05), (XB + dx, 3.0, 0.48), mat((0.85, 0.3, 0.3)), bevel=0.02)
    box((0.45, 0.05, 0.6), (XB + dx, 3.22, 0.8), mat((0.85, 0.3, 0.3)), bevel=0.02)
yaw_cam([(F(T("s3")), (XB - 1.3, -1.4, 1.75), (XB - 0.1, 2.0, 1.0)), (F(T("s4")), (XB + 1.4, -1.3, 1.75), (XB + 0.3, 2.0, 1.0))], 22, "s3")

# ------------------------------------------------------------------ SET C: car showroom (x=120)
XC = 120
for i in range(12):
    for j in range(10):
        box((1.0, 1.0, 0.05), (XC - 5.5 + i, -2.5 + j, -0.025), mat((0.55, 0.56, 0.6)) if (i + j) % 2 else mat((0.48, 0.49, 0.53)))
box((12, 0.2, 4.0), (XC, 7.05, 2.0), mat((0.14, 0.18, 0.32)))
for x in np.arange(XC - 5, XC + 6, 2.5):
    box((1.6, 0.05, 1.0), (x, 6.93, 1.6), mat((0.3, 0.5, 0.85), emit=0.9))
box((12, 0.06, 0.12), (XC, 6.92, 2.6), GOLD)
box((0.2, 10, 4.0), (XC + 6.05, 2.5, 2.0), mat((0.14, 0.18, 0.32)))
box((0.06, 10, 0.12), (XC + 5.93, 2.5, 2.6), GOLD)
box((12, 10, 0.1), (XC, 2.5, 4.05), mat((0.95, 0.95, 0.96), emit=1.0))
box((12, 0.2, 4.0), (XC, -2.6, 2.0), mat((0.96, 0.96, 0.97)))
text("AUTOHAUS DELUXE", 0.45, (XC, 6.93, 3.3), GOLDB, rot=(math.pi / 2, 0, 0))
for x in np.arange(XC - 5, XC + 6, 2.0):
    box((0.6, 0.6, 0.05), (x, 2.5, 3.98), mat((1, 1, 0.95), emit=2.0))
# glass front (left wall x=-6) with street view: billboard + shelter
box((0.15, 10, 0.15), (XC - 6.0, 2.5, 3.95), mat((0.3, 0.3, 0.33)))
for y in np.arange(-2.5, 7.6, 2.0):
    box((0.12, 0.12, 4.0), (XC - 6.0, y, 2.0), mat((0.3, 0.3, 0.33)))
box((20, 30, 0.1), (XC - 14, 2.5, -0.06), mat((0.45, 0.45, 0.5)))
box((0.1, 40, 25), (XC - 14.9, 2.5, 10), mat((0.6, 0.82, 1.0), emit=1.0))
for k, (y, h, c) in enumerate(((-6, 7, (0.9, 0.75, 0.55)), (-1, 9, (0.75, 0.8, 0.9)), (4.5, 6, (0.95, 0.85, 0.7)), (9, 10, (0.8, 0.65, 0.6)))):
    box((1.6, 4.2, h), (XC - 13.8, y, h / 2), mat(c))
    for zz in np.arange(1.2, h - 0.5, 1.2):
        for dy in (-1.2, 0, 1.2):
            box((0.05, 0.6, 0.6), (XC - 12.98, y + dy, zz), mat((0.6, 0.8, 0.95)))
BB = empty((XC - 9.5, -1.5, 0))                                           # billboard: island for sale
for dy in (-1.0, 1.0):
    cyl(0.08, 2.4, (0, dy, 1.2), mat((0.4, 0.4, 0.42)), BB)
box((0.15, 3.4, 1.9), (0, 0, 3.2), mat((0.97, 0.97, 0.97)), BB)
box((0.1, 3.2, 1.3), (0.06, 0, 3.05), mat((0.35, 0.7, 0.95)), BB)
sphere(0.55, (0.1, 0.2, 2.6), mat((0.95, 0.85, 0.55)), BB, scale=(0.2, 1.6, 0.5))
cyl(0.04, 0.7, (0.12, 0.3, 2.95), mat((0.5, 0.35, 0.2)), BB); sphere(0.25, (0.13, 0.3, 3.35), mat((0.3, 0.65, 0.3)), BB, scale=(0.2, 1.2, 0.5))
text("INSEL ZU VERKAUFEN", 0.24, (0.1, 0, 3.92), mat((0.85, 0.15, 0.15)), BB, rot=(math.pi / 2, 0, math.pi / 2))
SH = empty((XC - 9.0, 4.8, 0))                                             # animal shelter + playground
box((3.0, 3.6, 2.6), (-1.5, 0, 1.3), mat((0.98, 0.85, 0.55)), SH)
box((3.2, 3.8, 0.3), (-1.5, 0, 2.7), mat((0.85, 0.35, 0.3)), SH)
text("TIERHEIM", 0.35, (0.03, 0, 2.15), mat((0.2, 0.35, 0.6)), SH, rot=(math.pi / 2, 0, math.pi / 2))
box((0.05, 0.9, 1.4), (0.03, 0.7, 0.7), mat((0.5, 0.35, 0.25)), SH)
box((0.05, 0.8, 0.6), (0.03, -0.9, 1.3), mat((0.6, 0.82, 1.0), emit=0.6), SH)
sphere(0.12, (0.06, -0.95, 1.15), DOGC if "DOGC" in globals() else mat((0.86, 0.6, 0.32)), SH, scale=(0.3, 1, 1))
for k in range(3):
    cone(0.5, 0.0, 1.3, (XC - 8.0 - k * 1.5, -4.5 + k * 3.0, 0.65), mat((0.2, 0.55, 0.3)))
    cyl(0.1, 0.5, (XC - 8.0 - k * 1.5, -4.5 + k * 3.0, 0.25), mat((0.45, 0.3, 0.2)))
# turntables + three sports cars
def car(loc, rz, col):
    Cr = empty(loc, (0, 0, rz))
    CM = mat(col)
    box((1.9, 4.2, 0.55), (0, 0, 0.5), CM, Cr, bevel=0.22)
    box((1.6, 2.0, 0.5), (0, -0.2, 0.95), CM, Cr, bevel=0.22)
    box((1.62, 1.3, 0.38), (0, -0.15, 1.0), mat((0.15, 0.25, 0.4)), Cr, bevel=0.15)
    box((1.4, 0.06, 0.32), (0, 0.66, 0.98), mat((0.25, 0.4, 0.6)), Cr, rot=(0.6, 0, 0))
    box((1.8, 0.3, 0.06), (0, -2.0, 1.05), CM, Cr, bevel=0.02)
    for sx in (-0.75, 0.75):
        box((0.06, 0.1, 0.25), (sx, -2.0, 0.9), BLK, Cr)
        box((0.4, 0.05, 0.12), (sx * 0.85, 2.09, 0.62), mat((1, 1, 0.9), emit=2.0), Cr, bevel=0.03)
        box((0.4, 0.05, 0.1), (sx * 0.85, -2.09, 0.62), mat((1, 0.2, 0.2), emit=1.5), Cr, bevel=0.03)
        for sy in (-1.35, 1.35):
            cyl(0.36, 0.28, (sx * 1.2, sy, 0.36), BLK, Cr, rot=(0, math.pi / 2, 0))
            cyl(0.22, 0.3, (sx * 1.2, sy, 0.36), mat((0.8, 0.8, 0.85)), Cr, rot=(0, math.pi / 2, 0))
    box((0.6, 0.05, 0.2), (0, 2.1, 0.45), BLK, Cr, bevel=0.02)
    return Cr
CARS = []
SPOTS = []
for k, (x, y, col) in enumerate(((0.0, 3.5, (0.9, 0.12, 0.12)), (-3.5, 2.0, (1.0, 0.8, 0.1)), (3.5, 2.0, (0.15, 0.4, 0.9)))):
    cyl(2.6, 0.12, (XC + x, y, 0.06), mat((0.3, 0.3, 0.34)))
    cyl(2.4, 0.13, (XC + x, y, 0.065), mat((0.75, 0.75, 0.8)))
    Cr = car((XC + x, y, 0.12), 0.0, col)
    for kk, t in enumerate(np.arange(0, 35, 4.0)):
        kf(Cr, "rotation_euler", F(t), (0, 0, -0.4 + 0.25 * kk + k))
    linear([Cr])
    CARS.append(Cr)
    bpy.ops.mesh.primitive_torus_add(major_radius=2.5, minor_radius=0.06, location=(XC + x, y, 0.13))
    sp = bpy.context.active_object; sp.data.materials.append(mat((1.0, 0.9, 0.4), emit=3.0)); sp.name = "pl_spot"
    SPOTS.append(sp)
visible([SPOTS[0]], [(F(T("s4")), END)])
visible([SPOTS[1]], [(F(16.95), END)]); visible([SPOTS[2]], [(F(17.1), END)])
box((1.4, 0.7, 0.75), (XC + 4.4, -1.2, 0.38), mat((0.25, 0.25, 0.3)), bevel=0.03)    # sales desk
box((1.5, 0.8, 0.05), (XC + 4.4, -1.2, 0.77), mat((0.95, 0.95, 0.97)))
box((0.4, 0.02, 0.28), (XC + 4.3, -1.0, 0.95), mat((0.3, 0.5, 0.8), emit=0.8), rot=(-0.2, 0, 0))
for k in range(3):
    box((0.3, 0.4, 0.01), (XC + 4.8, -1.3 + 0.03 * k, 0.8 + 0.01 * k), TRIM)
plant(XC + 5.5, 6.4, 1.3); plant(XC - 5.4, 6.4, 1.1)
for k, (x, y) in enumerate(((-5.0, -1.8), (-4.2, -1.8))):
    box((0.6, 0.6, 0.45), (XC + x, y, 0.25), mat((0.2, 0.2, 0.25)), bevel=0.08)
# salesman Rupert
SP_POS = (XC + 1.5, 0.6, 0)
RU = toon_char(SP_POS, face(SP_POS, (XC + 0.3, -1.6)), SKIN_C, (0.08, 0.06, 0.05), (0.25, 0.27, 0.35), (0.25, 0.27, 0.35), hair="bald", shoe_col=(0.15, 0.1, 0.08))
styled_hair(RU, (0.08, 0.06, 0.05))
box((0.08, 0.02, 0.32), (0, 0.155, 0.36), mat((0.8, 0.15, 0.2)), RU["spine"], bevel=0.01)
box((0.2, 0.03, 0.2), (0, 0.15, 0.48), TRIM, RU["spine"], bevel=0.02)
for sx in (-1, 1):
    sphere(0.04, (sx * 0.05, 0.18, 0.13), mat((0.08, 0.06, 0.05)), RU["head"], scale=(1.6, 0.6, 0.6), seg=12)  # moustache
blob(RU["R"])
blinks(RU, F(T("s4")), F(T("end")), seed=4)
lipsync(RU, envelope(VOICE % "05", VO["05"]), F(VO["05"]), F(VO["05"] + DUR["05"]) + 2)
arm(RU, "L", F(18.0), (0.5, 0.2, 0), (1.6, 0, 0)); arm(RU, "R", F(18.0), (0.5, -0.2, 0), (1.6, 0, 0))   # hands folded, smug
eyes_scale(RU, F(18.0), 0.6, 1.05); brows(RU, F(18.0), 0.0, -0.05, 0.04)
kf(RU["head"], "rotation_euler", F(18.0), (-0.1, 0, 0.1)); kf(RU["head"], "rotation_euler", F(20.0), (-0.08, 0, -0.05))
kf(RU["spine"], "rotation_euler", F(19.0), (0.0, 0, 0)); kf(RU["spine"], "rotation_euler", F(19.6), (0.12, 0, 0))   # slight bow "der Herr?"
kf(RU["spine"], "rotation_euler", F(20.6), (0.0, 0, 0))
# s6: sees the golden card – jaw drops, arms up
eyes_scale(RU, F(22.6), 0.6, 1.05); eyes_scale(RU, F(23.1), 1.4, 1.15); brows(RU, F(22.6), 0.0); brows(RU, F(23.1), 0.06, 0.1)
kf(RU["mouth"], "scale", F(22.6), (0.7, 1, 0.1)); kf(RU["mouth"], "scale", F(23.1), (0.9, 1, 0.9)); kf(RU["mouth"], "scale", F(24.2), (0.9, 1, 0.9))
arm(RU, "L", F(22.6), (0.5, 0.2, 0), (1.6, 0, 0)); arm(RU, "R", F(22.6), (0.5, -0.2, 0), (1.6, 0, 0))
arm(RU, "L", F(23.1), (2.7, 0.4, 0), (0.4, 0, 0)); arm(RU, "R", F(23.1), (2.7, -0.4, 0), (0.4, 0, 0))
kf(RU["spine"], "rotation_euler", F(23.1), (-0.12, 0, 0))
CONF = []
random.seed(12)
for k in range(70):                                                       # money confetti
    x, y = XC + 1.5 + random.uniform(-1.6, 1.6), 0.6 + random.uniform(-1.6, 1.2)
    o = box((0.14, 0.07, 0.005), (x, y, 3.6), mat((0.45, 0.75, 0.4)), rot=(random.uniform(0, 3), random.uniform(0, 3), 0))
    o.name = "pl_conf"
    t0 = 23.1 + random.uniform(0, 0.6)
    kf(o, "location", F(t0), (x, y, 3.6)); kf(o, "location", F(t0 + 2.4), (x + random.uniform(-0.3, 0.3), y, 0.05))
    kf(o, "rotation_euler", F(t0), tuple(o.rotation_euler)); kf(o, "rotation_euler", F(t0 + 2.4), (o.rotation_euler.x + 6, o.rotation_euler.y + 4, 1))
    CONF.append(o)
linear(CONF)
visible(CONF, [(F(23.1), F(T("s7")))])
# piggy returns: "Noch eine Stunde."
PG2 = piggy((XC + 0.4, 1.0, 2.2), face((XC + 0.4, 1.0), (XC - 0.6, -1.8)))
visible([o for o in PG2["R"].children_recursive if o.type == "MESH"], [(F(T("s7")), F(T("s8"))), (F(T("s9")), END)])
piggy_anim(PG2, (XC + 0.4, 1.0, 2.2), T("s7"), T("end"), 2)
lipsync(PG2, envelope(VOICE % "07", VO["07"]), F(VO["07"]), F(VO["07"] + DUR["07"]) + 2)
sparkles((XC + 0.4, 1.0, 2.2), T("s7"), n=18, rad=0.5, seed=8)
CD2 = text("00:59:59", 0.26, (XC + 0.4, 0.95, 2.8), mat((1.0, 0.2, 0.15), emit=2.5), rot=(math.pi / 2, 0, math.pi + face((XC + 0.4, 1.0), (XC - 0.6, -1.8))))
visible([CD2], [(F(T("s7")) + 4, F(T("s8")))])
brows(RU, F(24.3), 0.0, 0.1)
# camera rigs (showroom)
yaw_cam([(F(T("s4")), (XC - 4.5, -1.8, 1.6), (XC - 3.5, 2.0, 0.7)), (F(16.9), (XC - 1.5, -2.0, 1.7), (XC, 3.5, 0.8)),
         (F(T("s5")), (XC + 1.0, -2.1, 1.8), (XC + 1.5, 2.5, 0.8))], 22, "s4")
yaw_cam([(F(T("s5")), (XC + 0.9, -0.9, 1.6), (XC + 1.5, 0.6, 1.45)), (F(T("s6")), (XC + 0.95, -0.75, 1.6), (XC + 1.5, 0.6, 1.45))], 26, "s5")
c6 = yaw_cam([(F(T("s6")), (XC + 0.6, -1.4, 1.62), (XC + 1.5, 0.6, 1.3)), (F(T("s7")), (XC + 0.65, -1.3, 1.62), (XC + 1.5, 0.6, 1.35))], 24, "s6")
CARD = empty((0.03, -0.1, -0.6), (math.radians(70), 0, 0.15), parent=c6)
box((0.17, 0.006, 0.105), (0, 0, 0), GOLDB, CARD, bevel=0.004)
box((0.035, 0.008, 0.028), (-0.045, 0.0, 0.015), mat((0.8, 0.8, 0.82)), CARD)
text("GOLD", 0.03, (0.04, -0.005, -0.025), mat((0.45, 0.3, 0.05)), CARD, rot=(math.pi / 2, 0, 0))
box((0.05, 0.03, 0.075), (-0.075, 0.012, -0.035), SKIN_A, CARD, bevel=0.012)
box((0.075, 0.075, 0.25), (-0.1, 0.03, -0.18), SLEEVE, CARD, bevel=0.02, rot=(0, 0.25, 0))
kf(CARD, "location", F(21.1), (0.03, -0.35, -0.6)); kf(CARD, "location", F(22.4), (0.03, -0.35, -0.6)); kf(CARD, "location", F(22.8), (0.05, -0.13, -0.6))
visible([o for o in c6.children_recursive if o.type == "MESH"], [(F(T("s6")), F(T("s7")))])
yaw_cam([(F(T("s7")), (XC - 0.6, -1.8, 1.7), (XC + 0.4, 1.0, 2.3)), (F(T("s8")), (XC - 0.45, -1.4, 1.75), (XC + 0.4, 1.0, 2.35))], 24, "s7")
c8 = yaw_cam([(F(T("s8")), (XC - 1.5, -1.9, 1.55), (XC - 1.5, -1.3, 1.0)), (F(T("s9")), (XC - 1.5, -1.85, 1.55), (XC - 1.5, -1.25, 1.0))], 24, "s8")
phone_in_hands(c8, "g_phone1.png", (F(T("s8")), F(T("s9"))), -10)
yaw_cam([(F(T("s9")), (XC - 2.5, -0.6, 1.65), (XC - 6.0, 0.6, 1.9)), (F(31.6), (XC - 3.0, -1.5, 1.65), (XC - 12.0, -1.5, 2.5)),
         (F(T("end")), (XC - 3.6, 0.6, 1.65), (XC - 9.0, 4.6, 1.9))], 24, "s9")
