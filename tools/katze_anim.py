# ---------------------------------------------------------------- cat corner + socks + talking glass
# cat tree (living area)
CTP = mat((0.85, 0.75, 0.6)); CTC = mat((0.6, 0.45, 0.75))
for (x, y, h) in ((-7.9, 2.6, 1.6), (-7.3, 3.2, 1.0)):
    cyl(0.07, h, (x, y, h / 2), CTP)
cyl(0.45, 0.08, (-7.9, 2.6, 1.62), CTC); cyl(0.38, 0.08, (-7.3, 3.2, 1.02), CTC)
box((0.9, 0.9, 0.08), (-7.6, 2.9, 0.04), CTC, bevel=0.02)
box((0.6, 0.6, 0.5), (-7.3, 2.3, 0.33), CTC, bevel=0.05)
cyl(0.16, 0.05, (-7.3, 1.99, 0.35), BLK, rot=(math.pi / 2, 0, 0))
sphere(0.06, (-7.65, 2.25, 1.35), mat((0.95, 0.3, 0.4)), seg=10)
cyl(0.004, 0.25, (-7.65, 2.25, 1.5), TRIM)
# socks hidden everywhere (they are always there – nobody noticed)
SOCKC = [(0.95, 0.35, 0.35), (0.3, 0.55, 0.95), (1.0, 0.85, 0.25), (0.4, 0.8, 0.45), (0.85, 0.5, 0.9), (0.98, 0.98, 0.98)]
def sock(x, y, z, rz=0.0, k=0, rx=0.0):
    S_ = empty((x, y, z), (rx, 0, rz))
    m_ = mat(SOCKC[k % len(SOCKC)])
    box((0.09, 0.26, 0.05), (0, 0, 0), m_, S_, bevel=0.025)
    box((0.09, 0.12, 0.05), (0, 0.15, -0.05), m_, S_, bevel=0.025, rot=(0.9, 0, 0))
    box((0.092, 0.05, 0.052), (0, -0.1, 0), TRIM, S_, bevel=0.02)
    return S_
random.seed(12)
for k in range(14):                                            # pile in the cat-tree box
    sock(-7.3 + random.uniform(-0.25, 0.25), 2.0 + random.uniform(-0.25, 0.0), 0.08 + 0.05 * (k % 4), random.uniform(0, 6), k, random.uniform(-0.3, 0.3))
sock(-8.85, 1.2, 1.98, 0.3, 1); sock(-6.4, 4.4, 0.6, 1.2, 2); sock(-8.4, 4.3, 1.25, 0.6, 3, 0.4)    # TV, couch, plant
sock(-2.6, 4.55, 1.12, 0.8, 4); sock(-5.2, 1.2, 0.04, 2.0, 0)                                      # fruit bowl, rug
# ---------------------------------------------------------------- MIMI
DP = (0.3, 0.85, 0)
CA = cat(DP, math.pi)
blob(CA["R"], 0.42)
for n in ("02", "04", "05", "07", "08"):
    lipsync(CA, envelope(VOICE % n, VO[n]), F(VO[n]), F(VO[n] + DUR[n]) + 2, base=0.1, gain=1.1)
blinks(CA, 0, F(39.4), seed=9)
BD, HD = CA["body"], CA["head"]
# s1: waiting, tail swish
wag(CA, 0.0, 39.4, 0.4, 0.22); ears(CA, 0, 0.1)
kf(HD, "rotation_euler", F(1.0), (0, 0.2, 0)); kf(HD, "rotation_euler", F(2.4), (-0.25, 0.0, 0))
# s2: sniffs the tuna, then the snooty look
kf(HD, "rotation_euler", F(3.7), (-0.35, 0, 0)); kf(HD, "rotation_euler", F(4.4), (-0.35, 0, 0)); kf(HD, "rotation_euler", F(5.0), (0.25, 0, 0.25))
eyes_scale(CA, F(4.6), 1.0); eyes_scale(CA, F(5.0), 0.45, 1.05); dbrows(CA, F(4.6), 0.0); dbrows(CA, F(5.0), -0.01, -0.12, 0.03)
ears(CA, F(5.6), -0.2)
paw(CA, "R", F(6.9), 0.0); paw(CA, "R", F(7.25), 1.1, -0.3); paw(CA, "R", F(7.9), 1.1, -0.3); paw(CA, "R", F(8.3), 0.0)   # pushes the bowl away
# s3: I freak out – she just blinks slowly
kf(HD, "rotation_euler", F(8.6), (0.1, 0, 0)); eyes_scale(CA, F(8.6), 0.5); dbrows(CA, F(8.6), 0.0, -0.05)
for t in (9.4, 10.3):
    kf(CA["eyes"][0], "scale", F(t) - 1, (1, 1, 0.5)); kf(CA["eyes"][1], "scale", F(t) - 1, (1, 1, 0.5))
    eyes_scale(CA, F(t) + 3, 0.06); eyes_scale(CA, F(t) + 9, 0.5)
# s4: bored, licks paw, looks away
kf(HD, "rotation_euler", F(11.3), (0.15, 0, 0.0)); kf(HD, "rotation_euler", F(12.5), (0.2, 0.15, 0.35))
paw(CA, "L", F(12.6), 0.0); paw(CA, "L", F(13.0), 1.9, 0.5); paw(CA, "L", F(14.3), 1.9, 0.5); paw(CA, "L", F(14.6), 0.0, 0.0)
kf(HD, "rotation_euler", F(13.0), (-0.1, 0, -0.3)); kf(HD, "rotation_euler", F(14.3), (-0.1, 0, -0.3)); kf(HD, "rotation_euler", F(14.7), (0.2, 0.1, 0.0))
eyes_scale(CA, F(14.7), 0.4, 1.05); dbrows(CA, F(14.7), -0.01, -0.1)
# s5: "Ach, übrigens" – casual, ear flick
kf(HD, "rotation_euler", F(16.6), (0.1, 0.25, 0)); eyes_scale(CA, F(16.7), 0.7)
ears(CA, F(17.0), 0.3); ears(CA, F(17.3), 0.0)
# s6: "Das warst DU?!" – smug grin, eyes half closed
kf(HD, "rotation_euler", F(21.5), (0.2, 0.0, 0.0)); eyes_scale(CA, F(21.6), 0.35, 1.1); dbrows(CA, F(21.6), 0.02, -0.1, 0.03)
kf(CA["mouth"], "scale", F(21.7), (0.95, 1, 0.25)); kf(CA["mouth"], "scale", F(23.1), (0.95, 1, 0.25))
# s7: on the kitchen table next to THE glass
CT = (2.5, -0.95, 0.78)
teleport(CA["R"], 23.4, "location", DP, CT)
kf(HD, "rotation_euler", F(23.4), (0, 0, 0.5)); kf(HD, "rotation_euler", F(24.6), (0, 0, 0.5)); kf(HD, "rotation_euler", F(25.0), (0.05, 0, 0))
eyes_scale(CA, F(23.4), 0.6); eyes_scale(CA, F(24.4), 0.6); eyes_scale(CA, F(24.6), 0.3, 1.1)
paw(CA, "L", F(25.1), 0.0, 0.0); paw(CA, "L", F(25.45), 1.2, 0.9); paw(CA, "L", F(25.9), 1.2, 1.0); paw(CA, "L", F(26.3), 0.0, 0.0)
eyes_scale(CA, F(26.3), 0.35, 1.1); kf(CA["mouth"], "scale", F(26.3), (0.95, 1, 0.22))
GL = empty((2.86, -1.2, 0.78))
GLM = mat((0.75, 0.9, 1.0), emit=0.35)
cyl(0.07, 0.2, (0, 0, 0.1), GLM, GL)
cyl(0.062, 0.12, (0, 0, 0.07), mat((0.95, 0.6, 0.2), emit=0.3), GL)                   # orange juice
for sx in (-1, 1):                                                                       # googly eyes looking at the cat
    sphere(0.022, (sx * 0.03, -0.065, 0.15), mat((1, 1, 1), emit=1.0), GL, scale=(1, 0.5, 1), seg=12)
    sphere(0.011, (sx * 0.03 - 0.008, -0.078, 0.148), BLK, GL, scale=(1, 0.5, 1), seg=10)
kf(GL, "location", F(25.4), (2.86, -1.2, 0.78)); kf(GL, "location", F(25.85), (3.2, -1.2, 0.78))
kf(GL, "rotation_euler", F(25.85), (0, 0, 0)); kf(GL, "rotation_euler", F(26.1), (0, 1.4, 0))
kf(GL, "location", F(26.1), (3.42, -1.2, 0.05))
visible([o for o in GL.children], [(0, F(26.12))])
sparkles((3.45, -1.2, 0.15), 26.12, n=12, rad=0.3, seed=7, col=(0.75, 0.9, 1.0))
# s8: demanding, bouncing, sushi dream
teleport(CA["R"], 29.4, "location", CT, DP)
kf(HD, "rotation_euler", F(29.4), (0.1, 0, 0)); eyes_scale(CA, F(29.5), 1.25, 1.05); dbrows(CA, F(29.5), 0.04, 0.0); ears(CA, F(29.5), 0.4)
for k, t in enumerate(np.arange(29.6, 34.0, 0.22)):
    kf(CA["R"], "location", F(t), (DP[0], DP[1], 0.1 if k % 2 else 0.0))
paw(CA, "R", F(31.1), 0.3); paw(CA, "R", F(31.3), 2.4, -0.2); paw(CA, "L", F(31.3), 2.4, 0.2)
paw(CA, "R", F(33.8), 2.4, -0.2); paw(CA, "L", F(33.8), 2.4, 0.2)
BUB = empty((0.3, 0.85, 1.7))
for k, (x, z, rr) in enumerate(((-0.25, 0.0, 0.25), (0.0, 0.1, 0.3), (0.25, 0.0, 0.25), (0.0, -0.12, 0.25), (-0.12, 0.18, 0.2), (0.14, 0.18, 0.2))):
    sphere(rr, (x, 0.05, z), mat((0.99, 0.99, 0.99), emit=1.0), BUB, scale=(1, 0.3, 1))
for k, (x, z, rr) in enumerate(((0.05, -0.45, 0.06), (0.03, -0.6, 0.04))):
    sphere(rr, (x, 0.05, z), mat((0.99, 0.99, 0.99), emit=1.0), BUB, scale=(1, 0.3, 1), seg=10)
NORI, RICE, SAL = mat((0.12, 0.2, 0.15)), mat((0.98, 0.98, 0.95)), mat((1.0, 0.5, 0.3), emit=0.2)
cyl(0.1, 0.06, (-0.13, -0.06, 0.03), NORI, BUB, rot=(math.pi / 2, 0, 0))                 # maki
cyl(0.08, 0.065, (-0.13, -0.07, 0.03), RICE, BUB, rot=(math.pi / 2, 0, 0))
cyl(0.035, 0.07, (-0.13, -0.075, 0.03), SAL, BUB, rot=(math.pi / 2, 0, 0))
box((0.2, 0.06, 0.08), (0.14, -0.06, -0.0), RICE, BUB, bevel=0.03)                        # nigiri
box((0.22, 0.065, 0.06), (0.14, -0.07, 0.06), SAL, BUB, bevel=0.025)
kf(BUB, "scale", F(30.4), (0.01, 0.01, 0.01)); kf(BUB, "scale", F(30.7), (1.15, 1.15, 1.15)); kf(BUB, "scale", F(30.9), (1, 1, 1))
visible([o for o in BUB.children_recursive if o.type == "MESH"], [(F(30.4), F(34.0))])
sparkles((0.3, 0.6, 1.4), 30.5, n=14, rad=0.6, seed=5)
# s9/s10: Mimi on the chair, ordering sushi on MY phone
teleport(CA["R"], 34.1, "location", DP, (2.6, -0.25, 0.47))
paw(CA, "L", F(34.1), 1.25, 0.25); paw(CA, "R", F(34.1), 1.25, -0.25)
kf(HD, "rotation_euler", F(34.1), (-0.3, 0, 0)); eyes_scale(CA, F(34.1), 0.8); dbrows(CA, F(34.1), 0.0, -0.08)
for k, t in enumerate(np.arange(34.6, 39.4, 0.3)):
    paw(CA, "R", F(t), 1.25 if k % 2 else 1.05, -0.25)
eyes_scale(CA, F(38.3), 1.15); dbrows(CA, F(38.3), 0.05, 0.0); kf(CA["mouth"], "scale", F(38.3), (0.9, 1, 0.5))
PH = empty((0, 0.4, 0.52), (0.64, 0, 0), parent=CA["R"])
box((0.16, 0.32, 0.014), (0, 0, 0), mat((0.05, 0.05, 0.06)), PH, bevel=0.01)
S0 = plane(0.145, 0.305, (0, 0, 0.0075), img_mat(os.path.join(UI, "k_phone0.png"), 1.2), PH)
S1 = plane(0.145, 0.305, (0, 0, 0.0076), img_mat(os.path.join(UI, "k_phone1.png"), 1.2), PH)
visible([o for o in PH.children_recursive if o.type == "MESH" and o not in (S0, S1)], [(F(34.1), END)])
visible([S0], [(F(34.1), F(38.3))]); visible([S1], [(F(38.3), END)])

# ---------------------------------------------------------------- cameras
c1 = yaw_cam([(F(0.0), (0.25, -1.3, 1.65), (0.3, 0.6, 0.15)), (F(2.6), (0.25, -1.2, 1.65), (0.3, 0.7, 0.35)),
              (F(T("s2")), (0.25, -1.15, 1.65), (0.3, 0.85, 0.75))], 22, "s1")
CAN = empty((0.1, -0.2, -0.8), (0.3, 0.9, 0.2), parent=c1)
cyl(0.075, 0.09, (0, 0, 0), mat((0.8, 0.82, 0.85)), CAN)
cyl(0.077, 0.06, (0, 0, 0), mat((0.25, 0.55, 0.9)), CAN)
for sx in (-1, 1):
    A_ = empty((sx * 0.15, -0.33, -0.62), (math.radians(-55), 0, sx * 0.3), parent=c1)
    box((0.1, 0.36, 0.1), (0, 0.06, 0), mat((0.3, 0.45, 0.7)), A_, bevel=0.035)
    box((0.09, 0.1, 0.045), (0, -0.16, 0), SKIN_A, A_, bevel=0.02)
kf(CAN, "rotation_euler", F(0.5), (0.3, 0.2, 0.2)); kf(CAN, "rotation_euler", F(1.6), (0.3, 1.5, 0.2)); kf(CAN, "rotation_euler", F(3.6), (0.3, 1.6, 0.2))
visible([o for o in c1.children_recursive if o.type == "MESH"], [(0, F(T("s2")))])
yaw_cam([(F(T("s2")), (0.25, -0.45, 0.85), (0.3, 0.85, 0.75)), (F(T("s3")), (0.25, -0.3, 0.85), (0.3, 0.85, 0.76))], 26, "s2")
yaw_cam([(F(T("s3")), (0.25, -1.0, 1.6), (0.3, 0.85, 0.5)), (F(T("s3") + 0.25), (0.15, -2.0, 1.78), (0.3, 0.85, 0.55)),
         (F(T("s4")), (0.15, -2.1, 1.75), (0.3, 0.85, 0.55))], 24, "s3")
yaw_cam([(F(T("s4")), (-0.3, -0.35, 0.85), (0.3, 0.85, 0.75)), (F(T("s5")), (-0.25, -0.25, 0.85), (0.3, 0.85, 0.76))], 26, "s4")
yaw_cam([(F(T("s5")), (0.6, -1.0, 1.25), (0.3, 0.85, 0.65)), (F(T("s5b")), (0.55, -0.9, 1.25), (0.3, 0.85, 0.65))], 24, "s5")
yaw_cam([(F(T("s5b")), (-5.4, -0.6, 1.5), (-7.3, 2.1, 0.4)), (F(19.6), (-5.6, -0.5, 1.6), (-7.3, 2.1, 0.5)),
         (F(20.4), (-6.0, -0.4, 1.7), (-8.6, 2.5, 1.4)), (F(T("s6")), (-6.0, -0.4, 1.7), (-8.6, 3.0, 1.2))], 22, "s5b")
yaw_cam([(F(T("s6")), (0.25, -0.5, 0.95), (0.3, 0.85, 0.75)), (F(T("s7")), (0.25, -0.35, 0.92), (0.3, 0.85, 0.77))], 26, "s6")
yaw_cam([(F(T("s7")), (2.95, -1.75, 1.0), (2.86, -1.2, 0.9)), (F(24.4), (2.95, -1.8, 1.0), (2.86, -1.2, 0.9)),
         (F(24.9), (2.85, -2.8, 1.7), (2.75, -1.0, 1.3)), (F(T("s8")), (2.85, -2.7, 1.65), (2.75, -1.0, 1.3))], 22, "s7")
yaw_cam([(F(T("s8")), (0.3, -1.5, 1.2), (0.3, 0.85, 0.85)), (F(T("s9")), (0.3, -1.3, 1.25), (0.3, 0.85, 1.0))], 22, "s8")
yaw_cam([(F(T("s9")), (2.15, -2.0, 1.25), (2.6, -0.3, 0.95)), (F(T("s10")), (2.25, -1.85, 1.25), (2.6, -0.3, 0.95))], 26, "s9")
yaw_cam([(F(T("s10")), (3.55, -0.1, 1.85), (2.6, -0.65, 0.95)), (F(T("end")), (3.45, -0.2, 1.75), (2.6, -0.65, 0.95))], 30, "s10")
