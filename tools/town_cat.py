# ---------------------------------------------------------------- VIDEO C: nobody can pet the cat … except me (she becomes my goalkeeper)
VOICE = "/home/user/Www/audio/town/%s.mp3"
VO = {"cat_intro": 0.3, "kickz": 5.2, "cat_end": 9.6}
DUR = {"cat_intro": 4.21, "kickz": 2.69, "cat_end": 2.93}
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

# ---- goal (she lives in it)
GW = mat((0.98, 0.98, 0.98))
for x in (-1.6, 2.6):
    cyl(0.06, 2.3, (x, 3.9, 1.15), GW)
    cyl(0.03, 2.3, (x, 4.9, 1.15), GW)
    box((0.04, 1.0, 0.04), (x, 4.4, 2.28), GW)
cyl(0.06, 4.32, (0.5, 3.9, 2.3), GW, rot=(0, math.pi / 2, 0))
cyl(0.03, 4.32, (0.5, 4.9, 2.3), GW, rot=(0, math.pi / 2, 0))
NET = mat((0.85, 0.86, 0.9))
for x in np.arange(-1.6, 2.7, 0.25):
    box((0.012, 0.012, 2.3), (x, 4.9, 1.15), NET).name = "pl_net"
for z in np.arange(0.0, 2.35, 0.25):
    box((4.2, 0.012, 0.012), (0.5, 4.9, z), NET).name = "pl_net"
    for x in (-1.6, 2.6):
        box((0.012, 1.0, 0.012), (x, 4.4, z), NET).name = "pl_net"
box((4.3, 0.06, 0.012), (0.5, 3.9, 0.006), GW).name = "pl_line"                      # goal line
cyl(0.75, 0.12, (0.5, 3.05, 0.06), mat((0.95, 0.45, 0.5)))                            # her cushion
cyl(0.62, 0.13, (0.5, 3.05, 0.07), mat((1.0, 0.75, 0.8)))

C_ = cat((CP[0], CP[1], 0.12), math.pi)
C_["R"].scale = (SC, SC, SC)
BD, HD = C_["body"], C_["head"]
blob(C_["R"], 0.45)
blinks(C_, 0, F(13.8), seed=11)
GLOVES = []
for s_ in ("L", "R"):
    GLOVES.append(sphere(0.085, (0, 0.035, -0.47), mat((1.0, 0.55, 0.1)), C_["leg" + s_], scale=(1.05, 1.2, 0.9), seg=16))
visible(GLOVES, [(F(8.4), END)])
# s1/s2: proud, nose up; two people try to pet her -> "Hmpf!" head turns
wag(C_, 0.0, 13.8, 0.35, 0.18)
kf(HD, "rotation_euler", 0, (0.15, 0, 0)); kf(HD, "rotation_euler", F(2.2), (0.15, 0, 0))
eyes_scale(C_, 0, 0.55, 1.05); dbrows(C_, 0, 0.0, -0.05)
kf(C_["mouth"], "scale", 0, (0.6, 1, 0.1))
kf(HD, "rotation_euler", F(2.4), (0.35, 0, 0.9)); kf(HD, "rotation_euler", F(2.8), (0.35, 0, 0.9))
eyes_scale(C_, F(2.3), 0.55, 1.05); eyes_scale(C_, F(2.42), 0.08, 1.1); eyes_scale(C_, F(3.3), 0.08, 1.1)
kf(HD, "rotation_euler", F(2.95), (0.35, 0, -0.9)); kf(HD, "rotation_euler", F(3.4), (0.35, 0, -0.9))
ears(C_, F(2.3), 0.0); ears(C_, F(2.45), -0.4); ears(C_, F(3.4), -0.4)
HMPF = empty((0.5, 2.3, 2.85), (0, 0, 0.0))
text("HMPF!", 0.5, (0, 0, 0), mat((0.75, 0.45, 0.95), emit=1.2), HMPF, rot=(math.pi / 2, 0, 0), extrude=0.04)
kf(HMPF, "scale", F(2.4), (0.01, 0.01, 0.01)); kf(HMPF, "scale", F(2.55), (1.25, 1.25, 1.25)); kf(HMPF, "scale", F(2.7), (1, 1, 1))
visible(HMPF.children, [(F(2.4), F(3.4))])
# s3: KICKZ arrives with a ball -> one eye opens, ears up, curious
kf(HD, "rotation_euler", F(3.6), (0.1, 0, -0.5)); kf(HD, "rotation_euler", F(4.3), (0, 0.2, -0.35))
e1 = C_["eyes"][1]
kf(e1, "scale", F(3.75), (1.1, 1, 0.08)); kf(e1, "scale", F(3.9), (1.1, 1, 1.0))
eyes_scale(C_, F(4.3), 0.08, 1.1); eyes_scale(C_, F(4.45), 1.3, 1.1); ears(C_, F(4.45), 0.4)
dbrows(C_, F(4.45), 0.02, 0.1)
KP0, KP1 = (-3.2, -1.6), (-0.6, -0.6)
K = kickz((KP0[0], KP0[1], 0), face(KP0, KP1))
for n, t0 in VO.items():
    lipsync(K, envelope(VOICE % n, t0), F(t0), F(t0 + DUR[n]) + 2, base=0.12, gain=1.0)
blinks(K, 0, F(13.8), seed=12)
walk(K, F(3.4), F(4.7), (KP0[0], KP0[1], 0), (KP1[0], KP1[1], 0), face(KP0, KP1), step=6)
kf(K["mouth"], "scale", F(3.4), (0.9, 1, 0.3))
BAL = football((KP0[0] + 0.4, KP0[1] + 0.3, 0.11))
roll(BAL, 3.4, (KP0[0] + 0.45, KP0[1] + 0.4, 0), 4.7, (KP1[0] + 0.25, KP1[1] + 0.45, 0))
# s4: KICKZ! shot -> save #1 -> she throws it back -> KICKZ! volley -> flying save #2
krz = face(KP1, CP)
kf(K["R"], "rotation_euler", F(4.75), (0, 0, face(KP0, KP1))); kf(K["R"], "rotation_euler", F(4.95), (0, 0, krz))
cK = foot_world(K, "R", 0.9, p=KP1, rz=krz)
c0 = (KP1[0] + 0.25, KP1[1] + 0.45, 0.11)
def held_world(lp, jump):
    return (CP[0] - lp[0] * SC, CP[1] - lp[1] * SC, 0.12 + jump + lp[2] * SC)
H1, H2 = (0, 0.6, 0.45), (0, 0.38, 1.05)
s1 = held_world(H1, 0.35); s2 = held_world(H2, 0.75)
ball_path(BAL, [(4.7, c0, 5.28, cK), (5.28, cK, 6.1, s1), (6.1, s1, 6.16, s1), (6.16, s1, 6.96, cK), (6.96, cK, 7.6, s2)])
visible([o for o in BAL.children_recursive if o.type == "MESH"], [(0, F(7.6))])
kick(K, "R", 5.28, amp=1.0); kick(K, "R", 6.96, amp=1.1)
arm(K, "L", F(5.1), (0, 0, 0), (0.2, 0, 0)); arm(K, "R", F(5.1), (0, 0, 0), (0.2, 0, 0))
arm(K, "L", F(5.28), (0.3, 0.9, 0), (0.4, 0, 0)); arm(K, "R", F(5.28), (-0.4, -0.6, 0), (0.3, 0, 0))
arm(K, "L", F(6.2), (2.6, -0.4, 0), (0.3, 0, 0)); arm(K, "R", F(6.2), (2.6, 0.4, 0), (0.3, 0, 0))     # "wow!"
arm(K, "L", F(6.8), (0.3, 0.9, 0), (0.4, 0, 0)); arm(K, "R", F(6.8), (-0.4, -0.6, 0), (0.3, 0, 0))
eyes_scale(K, F(6.1), 1.0); eyes_scale(K, F(6.2), 1.35, 1.1); brows(K, F(6.2), 0.05, 0.0)
CR = C_["R"]
for t, z in ((0, 0.12), (5.9, 0.12), (6.1, 0.47), (6.35, 0.12), (7.35, 0.12), (7.6, 0.87), (7.9, 0.12)):
    kf(CR, "location", F(t), (CP[0], CP[1], z))
for t, rx in ((5.8, 0.0), (6.05, 1.4), (6.12, 1.4), (6.2, 1.9), (6.45, 0.0), (7.3, 0.0), (7.55, 2.6), (7.75, 2.6), (8.1, 1.4)):
    paw(C_, "L", F(t), rx); paw(C_, "R", F(t), rx)
kf(HD, "rotation_euler", F(5.3), (0, 0, 0)); kf(HD, "rotation_euler", F(7.4), (0.3, 0, 0)); kf(HD, "rotation_euler", F(7.9), (0, 0, 0))
eyes_scale(C_, F(5.3), 1.3, 1.1); dbrows(C_, F(5.3), 0.0, -0.08)                      # focused keeper face
kf(C_["mouth"], "scale", F(6.15), (0.85, 1, 0.45)); kf(C_["mouth"], "scale", F(6.6), (0.6, 1, 0.12))
sparkles(s1, 6.1, n=8, rad=0.3, seed=2); sparkles(s2, 7.6, n=14, rad=0.45, seed=3)
HELD = football((0, 0, 0))
HELD.parent = BD
HELD.scale = (1 / SC, 1 / SC, 1 / SC)
for t, lp in ((7.6, H2), (7.75, H2), (8.1, H1), (13.8, H1)):
    kf(HELD, "location", F(t), lp)
visible([o for o in HELD.children_recursive if o.type == "MESH"], [(F(7.6), END)])
# s5: team – keeper gloves on, KICKZ laughs, she lifts the ball like a trophy
KP2 = (-1.0, 1.5)
teleport(K["R"], 8.4, "location", (KP1[0], KP1[1], 0), (KP2[0], KP2[1], 0))
teleport(K["R"], 8.4, "rotation_euler", (0, 0, krz), (0, 0, math.pi - 0.3))
arm(K, "L", F(8.4), (0.0, 0.15, 0), (0.2, 0, 0)); arm(K, "R", F(8.4), (0.0, -0.15, 0), (0.2, 0, 0))
kf(K["head"], "rotation_euler", F(8.4), (0, 0, 0)); kf(K["mouth"], "scale", F(8.4), (0.9, 1, 0.35))
for f, v in ((F(9.6), 0.0), (F(9.75), 0.06), (F(9.9), -0.03), (F(10.05), 0.05), (F(10.2), 0.0)):
    kf(K["spine"], "rotation_euler", f, (v, 0, 0))
eyes_scale(K, F(9.55), 1.0); eyes_scale(K, F(9.65), 0.35, 1.1); eyes_scale(K, F(10.3), 0.35, 1.1); eyes_scale(K, F(10.45), 1.0)
kf(K["head"], "rotation_euler", F(10.5), (0, 0, 0)); kf(K["head"], "rotation_euler", F(10.9), (0, 0, -0.55))
arm(K, "R", F(11.2), (0.0, -0.15, 0), (0.2, 0, 0)); arm(K, "R", F(11.6), (1.4, 0, 0), (1.5, 0, 0)); arm(K, "R", F(13.8), (1.4, 0, 0), (1.5, 0, 0))
kf(HD, "rotation_euler", F(8.4), (0.15, 0, 0)); eyes_scale(C_, F(8.4), 0.55, 1.05); dbrows(C_, F(8.4), 0.0, -0.05)
kf(C_["mouth"], "scale", F(8.4), (0.7, 1, 0.2))
kf(HD, "rotation_euler", F(11.4), (0.15, 0, 0)); kf(HD, "rotation_euler", F(11.7), (0.3, 0, 0.15))
eyes_scale(C_, F(11.5), 0.55, 1.05); eyes_scale(C_, F(11.7), 0.12, 1.15)
kf(C_["mouth"], "scale", F(11.7), (0.95, 1, 0.45)); ears(C_, F(11.7), 0.3)
for t, z in ((11.5, 0.12), (11.7, 0.3), (11.9, 0.12), (12.1, 0.25), (12.3, 0.12)):
    kf(CR, "location", F(t), (CP[0], CP[1], z))
sparkles((CP[0], CP[1] - 0.9, 2.3), 11.75, n=14, rad=0.6, seed=9)

# ---- townspeople: try to pet her, get snubbed, later cheer
specs = [(-0.55, 1.75), (1.65, 1.75), (-2.6, 2.6), (3.6, 2.4)]
PEOPLE = []
for k, p in enumerate(specs):
    C = townie(k + 2, (p[0], p[1], 0), face(p, (CP[0], CP[1])))
    PEOPLE.append(C)
    blinks(C, 0, F(13.8), seed=40 + k)
    eyes_scale(C, 0, 1.1); kf(C["mouth"], "scale", 0, (0.9, 1, 0.3))
for k, t in ((0, 2.25), (1, 2.8)):
    C = PEOPLE[k]
    arm(C, "R", F(t - 0.4), (0, 0, 0), (0.1, 0, 0)); arm(C, "R", F(t), (1.3, 0, 0), (0.2, 0, 0)); arm(C, "R", F(t + 0.25), (1.3, 0, 0), (0.2, 0, 0))
    arm(C, "R", F(t + 0.5), (0.1, 0, 0), (0.3, 0, 0))
    kf(C["spine"], "rotation_euler", F(t - 0.4), (0, 0, 0)); kf(C["spine"], "rotation_euler", F(t), (0.15, 0, 0)); kf(C["spine"], "rotation_euler", F(t + 0.5), (0, 0, 0))
    kf(C["mouth"], "scale", F(t + 0.2), (0.9, 1, 0.3)); kf(C["mouth"], "scale", F(t + 0.35), (0.6, 1, 0.12))
    eyes_scale(C, F(t + 0.2), 1.1); eyes_scale(C, F(t + 0.35), 0.7, 1.0); brows(C, F(t + 0.35), 0.02, 0.2)   # sad
    kf(C["head"], "rotation_euler", F(t + 0.35), (0, 0, 0)); kf(C["head"], "rotation_euler", F(t + 0.6), (-0.3, 0, 0))
# end: they come back to the side and clap
for k, (C, a) in enumerate(zip(PEOPLE, ((-2.4, 1.0), (2.9, 1.3), (-3.0, 2.4), (3.6, 2.2)))):
    old = specs[k]
    teleport(C["R"], 8.4, "location", (old[0], old[1], 0), (a[0], a[1], 0))
    teleport(C["R"], 8.4, "rotation_euler", (0, 0, face(old, (CP[0], CP[1]))), (0, 0, face(a, (0.0, -2.0))))
    kf(C["head"], "rotation_euler", F(8.4), (0, 0, 0)); brows(C, F(8.4), 0.03, 0.0); eyes_scale(C, F(8.4), 0.9, 1.05)
    kf(C["mouth"], "scale", F(8.4), (0.95, 1, 0.4))
    for j, t in enumerate(np.arange(11.7 + 0.05 * k, 13.8, 0.18)):                    # clapping
        arm(C, "L", F(t), (1.2, 0, -0.5 if j % 2 else -0.25), (0.5, 0, 0))
        arm(C, "R", F(t), (1.2, 0, 0.5 if j % 2 else 0.25), (0.5, 0, 0))

# ---- cameras
yaw_cam([(F(0.0), (1.2, -7.6, 4.1), (0.4, 2.8, 0.9)), (F(1.7), (1.0, -6.6, 3.5), (0.4, 2.8, 1.0))], 20, "c1")
yaw_cam([(F(1.7), (0.5, -2.3, 1.8), (0.5, 2.6, 1.5)), (F(3.4), (0.5, -2.0, 1.8), (0.5, 2.6, 1.5))], 18, "c2")
yaw_cam([(F(3.4), (-0.6, -5.4, 1.9), (-0.5, 1.2, 1.0)), (F(4.7), (-0.5, -5.0, 1.9), (-0.3, 1.2, 1.0))], 20, "c3")
yaw_cam([(F(4.7), (-3.1, -3.2, 2.0), (0.4, 2.6, 1.4)), (F(8.4), (-2.9, -2.9, 2.0), (0.4, 2.6, 1.5))], 18, "c4")
yaw_cam([(F(8.4), (0.1, -3.4, 1.6), (0.0, 2.2, 1.35)), (F(11.4), (0.1, -2.9, 1.6), (0.0, 2.2, 1.35))], 20, "c5")
yaw_cam([(F(11.4), (0.5, -0.9, 1.9), (0.5, 2.8, 1.6)), (F(13.8), (0.5, -0.6, 1.9), (0.5, 2.8, 1.65))], 22, "c6")
