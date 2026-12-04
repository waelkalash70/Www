# ---------------------------------------------------------------- VIDEO B: everyone is scared of the dog … except me
VOICE = "/home/user/Www/audio/town/%s.mp3"
VO = {"dog_intro": 0.3, "kickz": 5.4, "dog_end": 9.4}
DUR = {"dog_intro": 4.6, "kickz": 2.69, "dog_end": 2.85}
SD = 1.8                                                    # big fluffy boy
DP0 = (0.5, 2.5, 0.0)
DG = dog(DP0, math.pi)
DG["R"].scale = (SD, SD, SD)
BD, HD = DG["body"], DG["head"]
for j, (x, y, z, r) in enumerate(((0, 0.16, 0.5, 0.2), (-0.2, 0.0, 0.62, 0.13), (0.2, 0.0, 0.62, 0.13), (0, -0.15, 0.66, 0.16),
                                  (-0.24, -0.1, 0.38, 0.12), (0.24, -0.1, 0.38, 0.12))):
    sphere(r, (x, y, z), DOGL if j == 0 else DOGC, BD, seg=18)                       # fluff
for sx in (-1, 1):
    sphere(0.1, (sx * 0.17, 0.04, -0.03), DOGL, HD, scale=(0.8, 1, 1), seg=16)         # fluffy cheeks
sphere(0.08, (0, -0.02, 0.26), DOGC, HD, seg=14); sphere(0.06, (0.06, -0.06, 0.25), DOGC, HD, seg=12)
sphere(0.1, (0, -0.2, 0.36), DOGL, DG["tail"], seg=14)
blob(DG["R"], 0.45)
BAND = []                                                     # team bandana (appears at the end)
GRN = mat((0.2, 0.68, 0.32))
BAND.append(box((0.24, 0.03, 0.24), (0, 0.205, 0.53), GRN, BD, rot=(0.3, math.pi / 4, 0)))
BAND.append(cyl(0.165, 0.065, (0, 0.07, 0.695), GRN, BD, rot=(0.3, 0, 0)))
t_ = text("K", 0.08, (0, 0.235, 0.5), TRIM, BD, rot=(math.pi / 2 + 0.3, 0, math.pi)); BAND.append(t_)
visible(BAND, [(F(8.4), END)])
blinks(DG, 0, F(13.4), seed=7)
kf(DG["R"], "rotation_euler", 0, (0, 0, math.pi)); kf(DG["R"], "rotation_euler", F(5.5), (0, 0, math.pi))

def dog_run(t0, t1, p0, p1, hop=0.12):
    rz = face(p0, p1)
    f0, f1 = F(t0), F(t1)
    kf(DG["R"], "rotation_euler", f0, (0, 0, rz))
    for f in range(f0, f1 + 1, 2):
        u = (f - f0) / max(1, f1 - f0)
        ph = math.sin((f - f0) / 3.0 * math.pi)
        kf(DG["R"], "location", f, (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u, abs(ph) * hop))
        paw(DG, "L", f, 0.7 * ph); paw(DG, "R", f, 0.7 * ph)
        kf(BD, "rotation_euler", f, (0.25 + 0.1 * ph, 0, 0))
        ears(DG, f, 0.5 + 0.4 * ph)
    kf(DG["R"], "location", f1 + 2, (p1[0], p1[1], 0)); kf(BD, "rotation_euler", f1 + 2, (0, 0, 0))
    paw(DG, "L", f1 + 2, 0); paw(DG, "R", f1 + 2, 0)

# ---- s1: dog sits wagging, people sneak around it
wag(DG, 0.0, 2.3, 0.18, 0.6); ears(DG, 0, 0.15)
kf(HD, "rotation_euler", F(0.2), (0, 0, 0.1)); kf(HD, "rotation_euler", F(1.4), (0, 0.15, -0.1))
kf(DG["mouth"], "scale", 0, (0.8, 1, 0.35))                                          # happy pant
eyes_scale(DG, 0, 1.1)
# ---- s2: happy WUFF -> everyone runs
kf(HD, "rotation_euler", F(2.15), (0.1, 0, 0)); kf(HD, "rotation_euler", F(2.35), (-0.15, 0, 0)); kf(HD, "rotation_euler", F(2.8), (0, 0, 0))
kf(DG["mouth"], "scale", F(2.2), (0.8, 1, 0.3)); kf(DG["mouth"], "scale", F(2.35), (0.9, 1, 1.2)); kf(DG["mouth"], "scale", F(2.6), (0.8, 1, 0.35))
kf(DG["R"], "location", F(2.2), DP0); kf(DG["R"], "location", F(2.35), (DP0[0], DP0[1], 0.12)); kf(DG["R"], "location", F(2.55), DP0)
ears(DG, F(2.3), 0.7); ears(DG, F(2.7), 0.15)
WUFF = empty((0.2, 1.7, 2.95), (0, 0, 0.2))
for j, ch in enumerate(("WUFF!",)):
    text(ch, 0.55, (0, 0, 0), mat((1.0, 0.42, 0.15), emit=1.2), WUFF, rot=(math.pi / 2, 0, 0), extrude=0.04)
kf(WUFF, "scale", F(2.3), (0.01, 0.01, 0.01)); kf(WUFF, "scale", F(2.45), (1.25, 1.25, 1.25)); kf(WUFF, "scale", F(2.6), (1, 1, 1))
visible(WUFF.children, [(F(2.3), F(2.85))])
# ---- s3: sad puppy eyes (everyone left)
kf(HD, "rotation_euler", F(2.9), (0, 0, 0)); kf(HD, "rotation_euler", F(3.4), (-0.12, 0.22, 0)); kf(HD, "rotation_euler", F(3.9), (-0.12, 0.25, 0))
dbrows(DG, F(2.9), 0.0, 0.0); dbrows(DG, F(3.2), 0.025, 0.35)
eyes_scale(DG, F(2.9), 1.1); eyes_scale(DG, F(3.2), 1.3, 1.1)
ears(DG, F(2.9), 0.1); ears(DG, F(3.3), -0.35)
kf(DG["mouth"], "scale", F(2.9), (0.6, 1, 0.12))
kf(DG["tail"], "rotation_euler", F(2.9), (0, 0, 0))
# ---- s4: KICKZ walks in with the ball -> dog perks up
KP0, KP1 = (-3.4, -0.6), (-1.3, 0.1)
K = kickz((KP0[0], KP0[1], 0), face(KP0, KP1))
for n, t0 in VO.items():
    lipsync(K, envelope(VOICE % n, t0), F(t0), F(t0 + DUR[n]) + 2, base=0.12, gain=1.0)
blinks(K, 0, F(13.4), seed=5)
walk(K, F(3.9), F(5.1), (KP0[0], KP0[1], 0), (KP1[0], KP1[1], 0), face(KP0, KP1), step=6)
kf(K["mouth"], "scale", F(3.9), (0.9, 1, 0.3))
BAL = football((KP0[0] + 0.4, KP0[1] + 0.25, 0.11))
roll(BAL, 3.9, (KP0[0] + 0.45, KP0[1] + 0.35, 0), 5.1, (KP1[0] + 0.3, KP1[1] + 0.45, 0))
dbrows(DG, F(4.3), 0.0, 0.0); eyes_scale(DG, F(4.3), 1.0); eyes_scale(DG, F(4.6), 1.35, 1.15); ears(DG, F(4.6), 0.6)
kf(HD, "rotation_euler", F(4.3), (0, 0, 0)); kf(HD, "rotation_euler", F(4.6), (0, 0, -0.45))
kf(DG["mouth"], "scale", F(4.6), (0.85, 1, 0.45))
wag(DG, 4.6, 5.6, 0.1, 0.8)
# ---- s5: KICKZ! long ball -> dog sprints -> header back -> KICKZ juggles
krz = face(KP1, (4.2, 3.4))
kf(K["R"], "rotation_euler", F(5.15), (0, 0, face(KP0, KP1))); kf(K["R"], "rotation_euler", F(5.35), (0, 0, krz))
c0 = (KP1[0] + 0.3, KP1[1] + 0.45, 0.11)
cK = foot_world(K, "R", 0.9, p=KP1, rz=krz)
DP1 = (4.2, 3.4)
drz = face(DP1, KP1)
hd = (DP1[0] + math.cos(drz + math.pi / 2) * 0.45, DP1[1] + math.sin(drz + math.pi / 2) * 0.45, SD * 0.98 + 0.4)
trap = foot_world(K, "R", 0.45, p=KP1, rz=krz)
ball_path(BAL, [(5.1, c0, 5.48, cK), (5.48, cK, 6.36, hd), (6.36, hd, 7.16, cK), (7.16, cK, 7.95, trap)])
kick(K, "R", 5.48, amp=1.1); kick(K, "R", 7.16, amp=0.9); kick(K, "R", 7.95, amp=0.45, back=0.4)
arm(K, "L", F(5.3), (0, 0, 0), (0.2, 0, 0)); arm(K, "R", F(5.3), (0, 0, 0), (0.2, 0, 0))
arm(K, "L", F(5.48), (0.3, 0.9, 0), (0.4, 0, 0)); arm(K, "R", F(5.48), (-0.4, -0.6, 0), (0.3, 0, 0))
arm(K, "L", F(6.0), (2.8, 0.4, 0), (0.3, 0, 0)); arm(K, "R", F(6.0), (2.8, -0.4, 0), (0.3, 0, 0))            # "go get it!"
arm(K, "L", F(6.9), (0.2, 0.9, 0), (0.4, 0, 0)); arm(K, "R", F(6.9), (0.2, -0.9, 0), (0.4, 0, 0))
dog_run(5.6, 6.2, (DP0[0], DP0[1]), DP1)
kf(DG["R"], "rotation_euler", F(6.22), (0, 0, face((DP0[0], DP0[1]), DP1))); kf(DG["R"], "rotation_euler", F(6.3), (0, 0, drz))
kf(DG["R"], "location", F(6.22), (DP1[0], DP1[1], 0)); kf(DG["R"], "location", F(6.36), (DP1[0], DP1[1], 0.4)); kf(DG["R"], "location", F(6.6), (DP1[0], DP1[1], 0))
kf(HD, "rotation_euler", F(6.25), (0.3, 0, 0)); kf(HD, "rotation_euler", F(6.36), (-0.35, 0, 0)); kf(HD, "rotation_euler", F(6.7), (0, 0, 0))
eyes_scale(DG, F(6.3), 1.2); eyes_scale(DG, F(6.36), 0.2, 1.2); eyes_scale(DG, F(6.6), 1.2, 1.1)
sparkles((hd[0], hd[1], hd[2]), 6.36, n=10, rad=0.4, seed=8)
wag(DG, 6.6, 7.4, 0.1, 0.8)
dog_run(7.4, 8.2, DP1, (KP1[0] + 2.0, KP1[1] + 0.6))
eyes_scale(K, F(6.3), 1.0); eyes_scale(K, F(6.5), 1.3, 1.1); brows(K, F(6.5), 0.05, 0.0)
kf(K["head"], "rotation_euler", F(7.1), (-0.2, 0, 0)); kf(K["head"], "rotation_euler", F(7.6), (0.2, 0, 0)); kf(K["head"], "rotation_euler", F(8.0), (-0.25, 0, 0))
# ---- s6: team photo – bandana on, high five, people come back
KP2, DP2 = (-0.55, 0.0), (0.75, 0.55)
teleport(K["R"], 8.4, "location", (KP1[0], KP1[1], 0), (KP2[0], KP2[1], 0))
teleport(K["R"], 8.4, "rotation_euler", (0, 0, krz), (0, 0, math.pi - 0.25))
teleport(DG["R"], 8.4, "location", (KP1[0] + 2.0, KP1[1] + 0.6, 0), (DP2[0], DP2[1], 0))
teleport(DG["R"], 8.4, "rotation_euler", (0, 0, face(DP1, (KP1[0] + 2.0, KP1[1] + 0.6))), (0, 0, math.pi + 0.2))
teleport(BAL, 8.4, "location", trap, (KP2[0] - 0.35, KP2[1] - 0.45, 0.11))
kf(BAL, "rotation_euler", F(8.4), (0, 0, 0))
arm(K, "L", F(8.4), (0.0, 0.15, 0), (0.2, 0, 0)); arm(K, "R", F(8.4), (0.0, -0.15, 0), (0.2, 0, 0))
kf(K["head"], "rotation_euler", F(8.4), (0, 0, 0))
kf(K["mouth"], "scale", F(8.4), (0.9, 1, 0.35))
for f, v in ((F(9.4), 0.0), (F(9.55), 0.06), (F(9.7), -0.03), (F(9.85), 0.05), (F(10.0), 0.0)):          # laugh bounce
    kf(K["spine"], "rotation_euler", f, (v, 0, 0))
eyes_scale(K, F(9.35), 1.0); eyes_scale(K, F(9.45), 0.35, 1.1); eyes_scale(K, F(10.2), 0.35, 1.1); eyes_scale(K, F(10.35), 1.0)
kf(K["head"], "rotation_euler", F(10.3), (0, 0, 0)); kf(K["head"], "rotation_euler", F(10.7), (0, 0, -0.5)); kf(K["head"], "rotation_euler", F(11.3), (0, 0, 0))
# high five on "team"
arm(K, "L", F(11.0), (0.0, 0.15, 0), (0.2, 0, 0)); arm(K, "L", F(11.4), (2.6, -0.5, 0), (0.3, 0, 0)); arm(K, "L", F(12.6), (2.6, -0.5, 0), (0.3, 0, 0))
paw(DG, "R", F(11.0), 0.0); paw(DG, "R", F(11.4), 2.4, -0.5); paw(DG, "R", F(12.6), 2.4, -0.5)
sparkles((0.15, 0.0, 2.15), 11.42, n=14, rad=0.45, seed=6)
kf(HD, "rotation_euler", F(8.4), (0, 0, 0)); kf(HD, "rotation_euler", F(10.6), (0, 0, -0.4)); kf(HD, "rotation_euler", F(11.4), (0.1, 0, -0.1))
eyes_scale(DG, F(8.4), 1.1, 1.0); kf(DG["mouth"], "scale", F(8.4), (0.85, 1, 0.5)); dbrows(DG, F(8.4), 0.02, 0.0)
ears(DG, F(8.4), 0.3)
wag(DG, 8.4, 13.4, 0.12, 0.75)
for f in range(F(8.4), F(13.4), 8):
    kf(DG["R"], "location", f, (DP2[0], DP2[1], 0.0 if (f // 8) % 2 else 0.05))

# ---- townspeople: tiptoe around the dog, then run screaming, then come back
PEOPLE = []
specs = [((-3.0, 0.4), (-1.9, 0.1), (-6.5, -1.2)), ((3.6, 0.8), (2.5, 0.4), (7.0, -0.4)),
         ((-2.2, 4.6), (-1.3, 4.9), (-5.0, 6.0)), ((2.8, 4.2), (3.4, 4.6), (6.5, 5.2))]
for k, (p0, p1, p2) in enumerate(specs):
    C = townie(k + 1, (p0[0], p0[1], 0), face(p0, p1))
    stroll(C, 0.0, 2.35, p0, p1, step=8, phone_arm=False)
    side = 1 if p0[0] > DP0[0] else -1
    kf(C["head"], "rotation_euler", 0, (0, 0, side * 0.7 * (1 if p0[1] < DP0[1] else -1)))
    eyes_scale(C, 0, 1.25, 1.1); brows(C, 0, 0.03, 0.18)
    kf(C["mouth"], "scale", 0, (0.6, 1, 0.12))
    # panic run
    rz = face(p1, p2)
    kf(C["R"], "rotation_euler", F(2.45), (0, 0, face(p0, p1))); kf(C["R"], "rotation_euler", F(2.6), (0, 0, rz))
    kf(C["R"], "location", F(2.45), (p1[0], p1[1], 0)); kf(C["R"], "location", F(2.55), (p1[0], p1[1], 0.25))
    kf(C["head"], "rotation_euler", F(2.45), (0.3, 0, 0))
    eyes_scale(C, F(2.45), 1.5, 1.2); kf(C["mouth"], "scale", F(2.45), (1.0, 1, 1.0))
    f0, f1 = F(2.6), F(3.9)
    for f in range(f0, f1 + 1, 2):
        u = (f - f0) / (f1 - f0)
        ph = math.sin((f - f0) / 3.0 * math.pi)
        kf(C["R"], "location", f, (p1[0] + (p2[0] - p1[0]) * u, p1[1] + (p2[1] - p1[1]) * u, abs(ph) * 0.12))
        kf(C["hipL"], "rotation_euler", f, (0.8 * ph, 0, 0)); kf(C["hipR"], "rotation_euler", f, (-0.8 * ph, 0, 0))
        arm(C, "L", f, (2.9, 0.3 * ph, 0), (0.3, 0, 0)); arm(C, "R", f, (2.9, -0.3 * ph, 0), (0.3, 0, 0))
    PEOPLE.append(C)
    blinks(C, F(4.0), F(13.4), seed=30 + k)
# two of them come back at the end, smiling + waving
for k, (C, a, b) in enumerate(((PEOPLE[1], (4.4, 1.6), (1.75, 1.6)), (PEOPLE[0], (-4.2, 1.5), (-1.65, 1.5)))):
    teleport(C["R"], 8.4, "location", (specs[1 - k][2][0], specs[1 - k][2][1], 0), (a[0], a[1], 0))
    teleport(C["R"], 8.4, "rotation_euler", (0, 0, face(specs[1 - k][1], specs[1 - k][2])), (0, 0, face(a, b)))
    for h in ("hipL", "hipR"):
        kf(C[h], "rotation_euler", F(8.4), (0, 0, 0))
    arm(C, "L", F(8.4), (0, 0, 0), (0.1, 0, 0)); arm(C, "R", F(8.4), (0, 0, 0), (0.1, 0, 0))
    eyes_scale(C, F(8.4), 1.0); brows(C, F(8.4), 0.0, 0.0); kf(C["mouth"], "scale", F(8.4), (0.6, 1, 0.12))
    kf(C["head"], "rotation_euler", F(8.4), (0, 0, 0))
    walk(C, F(10.8), F(12.3), (a[0], a[1], 0), (b[0], b[1], 0), face(a, b), step=6)
    kf(C["R"], "rotation_euler", F(12.4), (0, 0, face(a, b))); kf(C["R"], "rotation_euler", F(12.7), (0, 0, math.pi))
    kf(C["mouth"], "scale", F(12.3), (0.95, 1, 0.4)); eyes_scale(C, F(12.4), 0.8, 1.05); brows(C, F(12.4), 0.03, 0.0)
    for j, t in enumerate(np.arange(12.6, 13.4, 0.2)):
        arm(C, "R", F(t), (2.8, -0.5 if j % 2 else -0.1, 0), (0.4, 0, 0))

# ---- cameras
yaw_cam([(F(0.0), (1.2, -8.6, 4.6), (0.4, 2.4, 0.8)), (F(1.85), (1.0, -7.6, 3.9), (0.4, 2.4, 0.9))], 20, "b1")
yaw_cam([(F(1.85), (1.6, -3.6, 1.7), (0.3, 2.0, 1.4)), (F(2.85), (1.5, -3.9, 1.75), (0.2, 2.0, 1.4))], 18, "b2")
yaw_cam([(F(2.85), (0.5, 0.45, 1.72), (0.5, 2.3, 1.6)), (F(3.95), (0.5, 0.7, 1.7), (0.5, 2.3, 1.6))], 26, "b3")
yaw_cam([(F(3.95), (-0.6, -5.0, 1.9), (-0.9, 1.3, 1.0)), (F(5.3), (-0.4, -4.6, 1.9), (-0.6, 1.3, 1.0))], 20, "b4")
yaw_cam([(F(5.3), (1.4, -3.9, 1.9), (-0.5, 1.0, 1.1)), (F(5.6), (1.4, -3.9, 1.9), (-0.3, 1.1, 1.1)), (F(6.15), (1.5, -3.8, 1.95), (3.7, 3.1, 1.6)),
         (F(6.6), (1.5, -3.8, 1.95), (3.6, 3.0, 1.5)), (F(6.85), (1.4, -3.9, 1.9), (-0.4, 0.7, 1.0)), (F(8.4), (1.3, -3.7, 1.85), (-0.1, 0.9, 1.0))], 18, "b5")
yaw_cam([(F(8.4), (0.1, -4.8, 1.7), (0.15, 0.5, 1.15)), (F(13.4), (0.1, -4.2, 1.65), (0.15, 0.5, 1.2))], 22, "b6")
