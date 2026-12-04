CAT1, CAT2, CATW = mat((0.62, 0.64, 0.72)), mat((0.42, 0.44, 0.52)), mat((0.99, 0.97, 0.95))
PINK = mat((1.0, 0.6, 0.65))
SC = 1.7
CP = (0.5, 3.0, 0.0)

def cat(loc, rot_z):
    R = empty(loc, (0, 0, rot_z))
    D = {"R": R}
    BODY = empty((0, 0, 0), parent=R); D["body"] = BODY
    sphere(0.3, (0, -0.06, 0.38), CAT1, BODY, scale=(0.88, 1.0, 1.12))
    sphere(0.2, (0, 0.12, 0.46), CATW, BODY, scale=(0.95, 0.65, 1.15))                   # fluffy white chest
    for j, (x, y, z, r) in enumerate(((-0.2, -0.02, 0.6, 0.12), (0.2, -0.02, 0.6, 0.12), (0, -0.16, 0.64, 0.15), (0, 0.17, 0.62, 0.13))):
        sphere(r, (x, y, z), CATW if j == 3 else CAT1, BODY, seg=16)
    for k in range(3):                                                                    # back stripes
        box((0.42 - k * 0.06, 0.05, 0.03), (0, -0.33 + k * 0.02, 0.32 + k * 0.14), CAT2, BODY, bevel=0.015, rot=(0.5, 0, 0)).name = "pl_stripe"
    for sx in (-1, 1):
        sphere(0.17, (sx * 0.19, -0.1, 0.17), CAT1, BODY, scale=(0.9, 1.25, 1.0))
        sphere(0.07, (sx * 0.2, 0.1, 0.04), CATW, BODY, scale=(1, 1.4, 0.6))
    for side, sx in (("L", -1), ("R", 1)):
        lg = empty((sx * 0.11, 0.12, 0.5), parent=BODY)
        cyl(0.055, 0.46, (0, 0, -0.23), CAT1, lg)
        sphere(0.07, (0, 0.03, -0.47), CATW, lg, scale=(1, 1.25, 0.75))
        D["leg" + side] = lg
    tl = empty((0, -0.3, 0.1), parent=BODY); D["tail"] = tl
    for k in range(8):                                                                    # tail curling up behind
        a = k / 7 * 2.2
        sphere(0.065 - 0.002 * k, (0.18 * math.sin(a * 0.6), -0.12 - 0.16 * math.sin(a * 0.7), 0.04 + 0.11 * k), CAT2 if k % 2 else CAT1, tl, seg=14)
    Hd = empty((0, 0.06, 0.84), parent=BODY); D["head"] = Hd
    sphere(0.23, (0, 0, 0.05), CAT1, Hd, scale=(1.12, 0.95, 0.92), seg=32)
    for sx in (-1, 1):
        sphere(0.11, (sx * 0.17, 0.05, -0.03), CATW, Hd, scale=(0.9, 0.9, 0.8), seg=16)      # cheek fluff
        sphere(0.06, (sx * 0.045, 0.19, -0.04), CATW, Hd, seg=14)                          # muzzle
        for k, rz in enumerate((0.12, -0.08)):
            box((0.22, 0.006, 0.006), (sx * 0.18, 0.2, -0.03 - 0.03 * k), mat((0.25, 0.25, 0.3)), Hd, rot=(0, 0, sx * rz)).name = "pl_whisker"
    sphere(0.028, (0, 0.235, 0.0), PINK, Hd, scale=(1.3, 0.8, 0.8), seg=12)                  # nose
    for k in range(3):
        box((0.035, 0.08, 0.02), (-0.06 + 0.06 * k, 0.12, 0.25), CAT2, Hd, bevel=0.01, rot=(0.6, 0, 0)).name = "pl_stripe"
    D["eyes"] = []
    for sx in (-1, 1):
        e = empty((sx * 0.095, 0.17, 0.08), parent=Hd)
        sphere(0.068, (0, 0, 0), mat((0.97, 0.97, 0.97), emit=1.0), e, scale=(1, 0.45, 1.15), seg=16)
        sphere(0.05, (0, 0.016, -0.004), mat((0.45, 0.82, 0.4), emit=0.6), e, scale=(1, 0.5, 1.1), seg=14)
        sphere(0.024, (0, 0.03, -0.004), BLK, e, scale=(0.6, 0.5, 1.4), seg=12)
        sphere(0.011, (0.014, 0.04, 0.02), mat((1, 1, 1), emit=2.0), e, seg=8)
        D["eyes"].append(e)
    D["brows"] = []
    for sx in (-1, 1):
        b = empty((sx * 0.085, 0.175, 0.17), parent=Hd)
        box((0.07, 0.03, 0.02), (0, 0, 0), CAT2, b, bevel=0.01)
        D["brows"].append(b)
    M = empty((0, 0.215, -0.085), parent=Hd)
    sphere(0.05, (0, 0, 0), mat((0.3, 0.06, 0.08)), M, scale=(1, 0.5, 0.6))
    sphere(0.025, (0, 0.006, -0.015), PINK, M, scale=(1.1, 0.4, 0.4))
    M.scale = (0.7, 1, 0.1); D["mouth"] = M
    D["ears"] = []
    for sx in (-1, 1):
        ea = empty((sx * 0.14, 0.0, 0.2), (0, -sx * 0.25, 0), parent=Hd)
        cone(0.09, 0.0, 0.2, (0, 0, 0.08), CAT1, ea, verts=4)
        cone(0.05, 0.0, 0.12, (0, 0.035, 0.06), PINK, ea, verts=4)
        D["ears"].append(ea)
    return D

