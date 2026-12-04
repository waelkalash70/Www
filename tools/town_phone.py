# ---------------------------------------------------------------- VIDEO A: everyone is on their phone … except me
VOICE = "/home/user/Www/audio/town/%s.mp3"
VO = {"phone_intro": 0.3, "kickz": 4.9, "phone_end": 10.2}
DUR = {"phone_intro": 3.97, "kickz": 2.69, "phone_end": 2.77}
lamp(-2.6, 1.0)
PB = bench(-1.7, -1.7, 0.0)
bench(4.2, -0.2, 0.0)

# ---- KICKZ
KP = (0.0, -0.6, 0.0)
K = kickz(KP, math.pi)
for n, t0 in VO.items():
    lipsync(K, envelope(VOICE % n, t0), F(t0), F(t0 + DUR[n]) + 2, base=0.12, gain=1.0)
blinks(K, 0, F(13.6), seed=3)
idle(K, 0, F(4.6), amp=0.02, seed=4, blinks=False)
brows(K, F(3.5), 0.0); brows(K, F(3.9), 0.03, 0.0, 0.02)
eyes_scale(K, F(3.5), 1.0); eyes_scale(K, F(3.9), 0.75, 1.05)
arm(K, "R", 0, (0, 0, 0), (0.1, 0, 0)); arm(K, "R", F(4.5), (0, 0, 0), (0.1, 0, 0)); arm(K, "L", 0, (0, 0, 0), (0.1, 0, 0))
arm(K, "L", F(3.6), (0, 0, 0), (0, 0, 0)); arm(K, "L", F(3.95), (0.9, 0, -0.6), (1.9, 0, 0)); arm(K, "L", F(4.5), (0.9, 0, -0.6), (1.9, 0, 0))   # thumb to himself
kf(K["head"], "rotation_euler", F(3.6), (0, 0, 0)); kf(K["head"], "rotation_euler", F(3.95), (0.05, 0, 0.15)); kf(K["head"], "rotation_euler", F(4.6), (0.05, 0, 0.12))
# juggling (faces the camera)
BAL = football((-0.35, -0.95, 0.11))
c1 = foot_world(K, "R", 0.9); c2 = foot_world(K, "L", 0.9); c3 = foot_world(K, "R", 0.9)
hd = (0.0, -0.7, 2.06)
trap = foot_world(K, "R", 0.45)
ball_path(BAL, [(0.0, (-0.35, -0.95, 0.11), 4.75, (-0.35, -0.95, 0.11)), (4.75, (-0.35, -0.95, 0.11), 4.98, c1),
                (4.98, c1, 5.86, c2), (5.86, c2, 6.66, c3), (6.66, c3, 7.45, hd), (7.45, hd, 8.15, trap)])
kick(K, "R", 4.98); kick(K, "L", 5.86); kick(K, "R", 6.66); kick(K, "R", 8.15, amp=0.45, back=0.5)
for f in (F(4.7), F(8.0)):
    arm(K, "L", f, (0.2, 0.9, 0), (0.4, 0, 0)); arm(K, "R", f, (0.2, -0.9, 0), (0.4, 0, 0))
kf(K["head"], "rotation_euler", F(4.7), (-0.25, 0, 0)); kf(K["head"], "rotation_euler", F(6.9), (-0.1, 0, 0))
kf(K["head"], "rotation_euler", F(7.2), (0.35, 0, 0)); kf(K["head"], "rotation_euler", F(7.45), (-0.1, 0, 0)); kf(K["head"], "rotation_euler", F(7.9), (-0.3, 0, 0))
kf(K["spine"], "rotation_euler", F(7.25), (0.0, 0, 0)); kf(K["spine"], "rotation_euler", F(7.45), (0.18, 0, 0)); kf(K["spine"], "rotation_euler", F(7.8), (0, 0, 0))
brows(K, F(4.8), 0.04, 0.0); eyes_scale(K, F(4.8), 1.15, 1.0)
# a5: turns to the crowd (cut), passes the ball to P3
teleport(K["R"], 8.3, "rotation_euler", (0, 0, math.pi), (0, 0, 0.0))
teleport(BAL, 8.3, "location", trap, (0.15, -0.05, 0.11))
arm(K, "L", F(8.3), (0, 0.15, 0), (0.2, 0, 0)); arm(K, "R", F(8.3), (0, -0.15, 0), (0.2, 0, 0))
kf(K["head"], "rotation_euler", F(8.3), (0.0, 0, 0))

# ---- townspeople (phone zombies)
PEOPLE = []
paths = [((-3.2, 2.0), (-1.6, 2.2), 5.1), ((3.4, 3.4), (1.4, 3.0), 5.1), ((-2.4, 4.8), (-0.6, 4.1), 6.0),
         ((2.8, 1.4), (1.5, 1.0), 6.0), ((-4.4, 3.8), (-3.4, 3.3), 6.0), ((4.2, 2.3), (3.0, 2.5), 6.8),
         ((-4.6, 1.0), (-2.85, 1.0), 2.7), None]
for k, pth in enumerate(paths):
    if pth is None:                                             # P7 sits on the bench, scrolling
        C = townie(k, (4.2, -0.35, 0.0), math.pi)
        for h in ("hipL", "hipR"):
            kf(C[h], "rotation_euler", 0, (1.45, 0, 0))
        kf(C["R"], "location", 0, (4.2, -0.3, 0.02))
        kf(C["spine"], "location", 0, (0, 0, 0.82 - 0.38)); kf(C["hipL"], "location", 0, (-0.11, 0, 0.44)); kf(C["hipR"], "location", 0, (0.11, 0, 0.44))
        hold_phone(C, 0)
        PEOPLE.append((C, (4.2, -0.3), 5.1))
        continue
    p0, p1, tstop = pth
    C = townie(k, (p0[0], p0[1], 0), face(p0, p1))
    hold_phone(C, 0)
    stroll(C, 0.0, tstop if k != 6 else 2.7, p0, p1, step=8 + k % 3)
    PEOPLE.append((C, p1, tstop))
    blinks(C, 0, F(14.6), seed=20 + k)
for C, _, _ in PEOPLE:
    phone(C)
PH = [C["elR"].children[-1] for C, _, _ in PEOPLE]
# P6 walks into the lamp post
P6 = PEOPLE[6][0]
kf(P6["head"], "rotation_euler", F(2.7), (-0.45, 0, 0)); kf(P6["head"], "rotation_euler", F(2.8), (0.35, 0, 0.1))
kf(P6["R"], "location", F(2.8), (-3.05, 1.0, 0.03)); kf(P6["R"], "location", F(3.1), (-3.1, 1.0, 0.0))
eyes_scale(P6, F(2.7), 1.0); eyes_scale(P6, F(2.8), 0.15, 1.2); eyes_scale(P6, F(3.3), 0.15, 1.2); eyes_scale(P6, F(3.5), 1.0)
arm(P6, "L", F(2.8), (0, 0, 0), (0, 0, 0)); arm(P6, "L", F(3.05), (2.6, 0.5, 0), (1.2, 0, 0))
STARS = empty((0, 0, 0.5), parent=P6["head"])
for j in range(5):
    a = j / 5 * math.tau
    sphere(0.035, (math.cos(a) * 0.2, math.sin(a) * 0.2, 0), mat((1.0, 0.85, 0.2), emit=2.0), STARS, seg=8).name = "pl_star"
kf(STARS, "rotation_euler", F(2.8), (0, 0, 0)); kf(STARS, "rotation_euler", F(4.0), (0, 0, 9.0)); linear([STARS])
visible([o for o in STARS.children], [(F(2.8), F(4.2))])
# heads pop up at each "KICKZ!" – they turn to him, stunned
for k, (C, p1, tstop) in enumerate(PEOPLE):
    t_up = {5.1: 5.15, 6.0: 6.0, 6.8: 6.8, 2.7: 6.8}[tstop]
    p = (p1[0], p1[1]) if k != 6 else (-3.1, 1.0)
    kf(C["head"], "rotation_euler", F(t_up - 0.05), (-0.45, 0, 0))
    kf(C["head"], "rotation_euler", F(t_up + 0.12), (0.12, 0, 0))
    eyes_scale(C, F(t_up), 1.0); eyes_scale(C, F(t_up + 0.12), 1.35, 1.1)
    brows(C, F(t_up), 0.0); brows(C, F(t_up + 0.12), 0.05, 0.1)
    if k != 7:
        kf(C["R"], "rotation_euler", F(t_up + 0.1), (0, 0, C["R"].rotation_euler.z))
        kf(C["R"], "rotation_euler", F(t_up + 0.45), (0, 0, face(p, KP)))
    kf(C["mouth"], "scale", F(t_up + 0.15), (0.5, 1, 0.45))
    # a5: phones go down + away, big smiles
    drop_phone(C, F(8.7 + 0.08 * k))
    eyes_scale(C, F(9.0), 1.0)
    kf(C["mouth"], "scale", F(9.0), (0.9, 1, 0.35))
visible(PH, [(0, F(8.95))])
# ---- a6: everyone in a circle playing football, phones forgotten on the bench
CEN, RAD = (0.4, 2.3), 2.1
slots = []
for j in range(9):
    a = -math.pi / 2 + j / 9 * math.tau
    slots.append((CEN[0] + math.cos(a) * RAD, CEN[1] + math.sin(a) * RAD))
order = [K] + [C for C, _, _ in PEOPLE]
for j, C in enumerate(order):
    p = slots[j]
    rz = face(p, CEN)
    prev = (KP[0], KP[1], 0.0) if j == 0 else ((PEOPLE[j - 1][1][0], PEOPLE[j - 1][1][1], 0.0) if j != 7 else (-3.1, 1.0, 0.0))
    if j == 8:
        prev = (4.2, -0.3, 0.02)
    teleport(C["R"], 10.1, "location", prev, (p[0], p[1], 0.0))
    teleport(C["R"], 10.1, "rotation_euler", (0, 0, 0.0 if j == 0 else (math.pi if j == 8 else face(prev, KP))), (0, 0, rz))
    if j == 8:
        for h in ("hipL", "hipR"):
            teleport(C[h], 10.1, "rotation_euler", (1.45, 0, 0), (0, 0, 0))
        teleport(C["spine"], 10.1, "location", (0, 0, 0.44), (0, 0, 0.82))
        teleport(C["hipL"], 10.1, "location", (-0.11, 0, 0.44), (-0.11, 0, 0.82)); teleport(C["hipR"], 10.1, "location", (0.11, 0, 0.82 - 0.38), (0.11, 0, 0.82))
    arm(C, "L", F(10.1), (0.15, 0.35, 0), (0.3, 0, 0)); arm(C, "R", F(10.1), (0.15, -0.35, 0), (0.3, 0, 0))
    kf(C["head"], "rotation_euler", F(10.1), (-0.15, 0, 0))
    kf(C["mouth"], "scale", F(10.1), (0.9, 1, 0.3))
    for f in range(F(10.1), F(13.25 if j == 0 else 14.7), 6):                       # little bounce on the spot
        kf(C["R"], "location", f, (p[0], p[1], 0.04 if (f // 6 + j) % 2 else 0.0))
# passes around the circle
seq = [0, 3, 6, 1, 4, 7, 2, 5, 8, 3, 6]
t, prevp = 10.1, None
legs = []
FOOT = {}
for j, C in enumerate(order):
    FOOT[j] = foot_world(C, "R", 0.6)
# a5 pass first: KICKZ -> P3 (still at its stop spot)
P3 = PEOPLE[3][0]
p3_foot = foot_world(P3, "R", 0.5, p=(1.5, 1.0), rz=face((1.5, 1.0), KP))
kick(K, "R", 9.25, amp=0.8)
ball_path(BAL, [(8.3, (0.15, -0.05, 0.11), 9.25, (0.15, -0.05, 0.11)), (9.25, (0.15, -0.05, 0.13), 9.85, p3_foot)])
kick(P3, "R", 9.85, amp=0.5, back=0.4)
for C, _, _ in PEOPLE:
    if C is not P3:
        arm(C, "L", F(9.75), (0, 0, 0), (0, 0, 0)); arm(C, "R", F(9.75), (0, 0, 0), (0, 0, 0))
        arm(C, "L", F(9.95), (2.9, 0.4, 0), (0.3, 0, 0)); arm(C, "R", F(9.95), (2.9, -0.4, 0), (0.3, 0, 0))
teleport(BAL, 10.1, "location", p3_foot, FOOT[0])
pass_legs = []
tt = 10.1
for a_, b_ in zip(seq[:-1], seq[1:]):
    pass_legs.append((tt, FOOT[a_], tt + 0.62, FOOT[b_]))
    kick(order[a_], "R", tt, amp=0.6, wind=0.18, back=0.28)
    tt += 0.62
kick(order[seq[-1]], "R", tt, amp=0.6)
ball_path(BAL, pass_legs)
# a7: KICKZ close-up, wink + thumbs up (he steps out of the circle -> cut)
teleport(K["R"], 13.3, "location", (slots[0][0], slots[0][1], 0.0), (0.0, -0.6, 0.0))
teleport(K["R"], 13.3, "rotation_euler", (0, 0, face(slots[0], CEN)), (0, 0, math.pi))
for f in range(F(13.3), F(14.7), 6):
    kf(K["R"], "location", f, (0.0, -0.6, 0.0))
arm(K, "R", F(13.3), (0.15, -0.35, 0), (0.3, 0, 0)); arm(K, "R", F(13.6), (1.4, 0, 0), (1.5, 0, 0))
kf(K["head"], "rotation_euler", F(13.3), (0, 0, 0)); kf(K["head"], "rotation_euler", F(13.7), (0, 0.12, 0))
e0 = K["eyes"][0]
kf(e0, "scale", F(13.75), (1, 1, 1)); kf(e0, "scale", F(13.9), (1.1, 1, 0.08)); kf(e0, "scale", F(14.35), (1.1, 1, 0.08)); kf(e0, "scale", F(14.5), (1, 1, 1))
brows(K, F(13.75), 0.02, 0.0, 0.03)
kf(K["mouth"], "scale", F(13.4), (0.95, 1, 0.3))
sparkles((-0.5, -0.9, 1.95), 13.8, n=8, rad=0.2, seed=4)
# phones pile on the bench (foreground of the circle shot)
for j in range(7):
    ph = empty((-2.3 + j * 0.2, -1.72 + 0.05 * (j % 2), 0.48 + 0.02 * (j % 3)), (math.pi / 2, 0, 0.3 * (j % 3) - 0.3))
    box((0.1, 0.02, 0.17), (0, 0, 0), BLK, ph, bevel=0.012)
    box((0.084, 0.026, 0.145), (0, 0, 0.004), SCR, ph).name = "pl_screen"
    visible([o for o in ph.children], [(F(10.1), END)])

# ---- cameras
yaw_cam([(F(0.0), (1.2, -8.4, 4.8), (0.0, 2.2, 0.6)), (F(1.5), (1.0, -7.4, 4.0), (0.0, 2.2, 0.8))], 20, "a1")
yaw_cam([(F(1.5), (-1.6, -1.6, 1.55), (-3.2, 1.0, 1.35)), (F(3.35), (-1.8, -1.4, 1.5), (-3.2, 1.0, 1.3))], 26, "a2")
yaw_cam([(F(3.35), (0.0, -2.45, 1.6), (0.0, -0.6, 1.4)), (F(4.7), (0.0, -2.2, 1.55), (0.0, -0.6, 1.42))], 28, "a3")
yaw_cam([(F(4.7), (0.4, -4.4, 1.3), (0.0, 0.2, 1.15)), (F(8.3), (0.3, -3.6, 1.3), (0.0, 0.2, 1.2))], 22, "a4")
yaw_cam([(F(8.3), (1.2, -5.0, 2.5), (0.3, 2.2, 0.8)), (F(10.1), (1.1, -4.6, 2.4), (0.4, 2.0, 0.8))], 20, "a5")
yaw_cam([(F(10.1), (-1.5, -3.0, 0.95), (-1.8, -1.7, 0.45)), (F(10.8), (-1.5, -3.0, 0.95), (-1.8, -1.7, 0.45)),
         (F(11.7), (-0.6, -4.3, 2.1), (0.4, 2.2, 0.8)), (F(13.3), (-0.4, -4.0, 2.0), (0.4, 2.2, 0.8))], 22, "a6")
yaw_cam([(F(13.3), (0.0, -2.25, 1.62), (0.0, -0.6, 1.5)), (F(14.7), (0.0, -2.05, 1.6), (0.0, -0.6, 1.5))], 28, "a7")
