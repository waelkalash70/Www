DOGC, DOGL = mat((0.95, 0.72, 0.4)), mat((1.0, 0.94, 0.82))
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

