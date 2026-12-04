s = open('ronaldo2_sets.py').read()
def r(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)
r('VOICE = "/home/user/Www/audio/pov_ronaldo/%s.mp3"', 'VOICE = "/home/user/Www/audio/pov_messi/%s.mp3"')
r('VO = {"01": 0.5, "02": 4.3, "03": 7.8, "04": 10.7, "05": 13.8, "06": 17.9, "07": 23.3, "08": 26.5, "09": 30.5}',
  'VO = {"01": 0.5, "02": 4.0, "03": 7.1, "04": 9.8, "05": 12.9, "06": 18.7, "07": 23.5, "08": 27.2, "09": 31.0}')
r('JERSEY = mat((0.96, 0.96, 0.96))', 'JERSEY = mat((0.55, 0.76, 0.96))\nSTRIPE = mat((0.97, 0.97, 0.97))\nNAVY = mat((0.08, 0.12, 0.3))\nBEARD = mat((0.2, 0.12, 0.07))')
# closet jerseys: stripes + 10, eight golden balls
r('    text("7", 0.3, (4.6, y, 1.85), RED7, rot=(math.pi / 2, 0, -math.pi / 2))',
  '    for st_y in (-0.15, 0.15):\n        box((0.02, 0.07, 0.68), (4.615, y + st_y, 1.8), STRIPE)\n    text("10", 0.26, (4.6, y, 1.85), NAVY, rot=(math.pi / 2, 0, -math.pi / 2))')
r('''for i in range(5):
    y = -1.4 + i * 1.0
    sphere(0.16, (4.7, y, 3.12), GOLD, seg=20)
    cyl(0.06, 0.14, (4.7, y, 2.98), GOLD)''', '''for i in range(8):
    y = -1.8 + i * 0.6
    sphere(0.15, (4.7, y, 3.11), GOLD, seg=20)
    cyl(0.06, 0.14, (4.7, y, 2.98), GOLD)''')
r('box((0.78, 0.05, 0.98), (0.6, -3.95, 1.9), JERSEY)\ntext("7", 0.5, (0.6, -3.92, 1.85), RED7, rot=(math.pi / 2, 0, math.pi))',
  'box((0.78, 0.05, 0.98), (0.6, -3.95, 1.9), JERSEY)\nfor dx in (-0.2, 0.2):\n    box((0.1, 0.05, 0.98), (0.6 + dx, -3.94, 1.9), STRIPE)\ntext("10", 0.42, (0.6, -3.91, 1.85), NAVY, rot=(math.pi / 2, 0, math.pi))')
# mirror: Messi – smaller, striped jersey, 10, beard
r('''STAR = toon_char((-4.35, 1.2, 0), -math.pi / 2, TAN, (0.03, 0.02, 0.015), (0.96, 0.96, 0.96), (0.12, 0.12, 0.14), hair="bald")
styled_hair(STAR, (0.04, 0.03, 0.02))
chest_number(STAR, "7", RED7, back=False)''', '''STAR = toon_char((-4.35, 1.2, 0), -math.pi / 2, SKIN_A, (0.2, 0.12, 0.07), (0.55, 0.76, 0.96), (0.08, 0.1, 0.25), hair="bald")
STAR["R"].scale = (0.92, 0.92, 0.92)
styled_hair(STAR, (0.2, 0.12, 0.07))
for sx in (-0.14, 0.0, 0.14):
    box((0.065, 0.02, 0.5), (sx, 0.152, 0.3), STRIPE, STAR["spine"])
text("10", 0.16, (0, 0.165, 0.36), NAVY, STAR["spine"], rot=(math.pi / 2, 0, math.pi))
for k in range(11):                                   # beard along the jaw
    a = -1.25 + k * 0.25
    sphere(0.045, (math.sin(a) * 0.165, math.cos(a) * 0.15 + 0.005, 0.0 + abs(math.sin(a)) * 0.14), BEARD, STAR["head"], scale=(1, 0.6, 1), seg=14)
box((0.11, 0.03, 0.025), (0, 0.168, 0.125), BEARD, STAR["head"], bevel=0.012)   # moustache''')
for a, b in (('F(8.0), -0.023', 'F(7.3), -0.023'), ('F(8.2), (0.08', 'F(7.5), (0.08'), ('F(8.4), (0, 0.15', 'F(7.7), (0, 0.15'),
             ('F(8.9), (0, -0.12', 'F(8.0), (0, -0.12'), ('eyes_scale(STAR, F(8.8), 0.8)', 'eyes_scale(STAR, F(8.0), 0.8)')):
    r(a, b)
s = s.replace('F(9.05)', 'F(8.22)')
s = s.replace('arm(STAR, "L", F(8.9)', 'arm(STAR, "L", F(8.1)').replace('arm(STAR, "R", F(8.9)', 'arm(STAR, "R", F(8.1)')
s = s.replace('arm(STAR, "L", F(9.3)', 'arm(STAR, "L", F(8.5)').replace('arm(STAR, "R", F(9.3)', 'arm(STAR, "R", F(8.5)')
# assistant retimed (+0.8 s; "Chef! Das Finale fängt gleich an." / "Das ganze Land schaut zu!")
r('arm(ASS, "R", F(18.2)', 'arm(ASS, "R", F(19.0)')
r('(18.5, 18.75, 19.0, 19.25)', '(19.3, 19.55, 19.8, 20.05)')
r('brows(ASS, F(19.1)', 'brows(ASS, F(19.9)')
r('F(19.6), (0.08, 0, 0)); kf(ASS["head"], "rotation_euler", F(19.9)', 'F(20.3), (0.08, 0, 0)); kf(ASS["head"], "rotation_euler", F(20.6)')
s = s.replace('F(20.1)', 'F(20.75)').replace('F(20.6)', 'F(21.1)').replace('F(22.3)', 'F(22.8)').replace('F(20.5)', 'F(21.0)')
r('np.arange(20.6, 22.4, 0.3)', 'np.arange(21.1, 22.9, 0.3)')
r('F(22.5), (3.5', 'F(23.0), (3.5'); r('blink(ASS, F(22.5))', 'blink(ASS, F(23.0))')
# S2: one hand scratching the new beard
old = s[s.index('# S2: own muscular arms'):s.index('yaw_cam([(F(T("s3"))')]
r(old, '''# S2: my hand touches my new beard (beard visible at the bottom of the view)
c2 = yaw_cam([(F(T("s2")), (0.3, -0.8, 1.7), (0.3, 0.2, 0.9)), (F(T("s3")), (0.3, -0.8, 1.7), (0.35, 0.25, 0.9))], 22, "s2")
A = empty((0.1, -0.17, -0.36), (math.radians(-60), 0, 0.5), parent=c2)
box((0.09, 0.36, 0.09), (0, 0, 0), SKIN_A, A, bevel=0.035)
box((0.1, 0.2, 0.1), (0, 0.14, 0), JERSEY, A, bevel=0.035)
Hd = empty((0, -0.2, 0), parent=A)
box((0.1, 0.09, 0.04), (0, -0.03, 0), SKIN_A, Hd, bevel=0.02)
FINGERS = []
for k in range(4):
    fg = empty((-0.036 + k * 0.024, -0.07, 0), parent=Hd)
    box((0.02, 0.065, 0.022), (0, -0.03, 0), SKIN_A, fg, bevel=0.009)
    FINGERS.append(fg)
for k in range(9):
    sphere(0.032, (-0.12 + k * 0.03, -0.12 - (k % 2) * 0.012, -0.235 + (k % 3) * 0.006), BEARD, c2, seg=12)
for k, t in enumerate(np.arange(T("s2"), T("s3"), 0.3)):
    for fg in FINGERS:
        key(fg, "rotation_euler", F(t), (0.9 if k % 2 else 0.2, 0, 0))
    key(Hd, "rotation_euler", F(t), (0, 0.25 if k % 2 else -0.15, 0))
''')
r('img_mat(os.path.join(UI, "r_phone.png"), 1.3)', 'img_mat(os.path.join(UI, "m_phone.png"), 1.3)')
# tunnel mates in light blue
r('(-0.55, 3.4, (0.96, 0.96, 0.96), "10"), (0.6, 4.6, (0.96, 0.96, 0.96), "4")', '(-0.55, 3.4, (0.55, 0.76, 0.96), "7"), (0.6, 4.6, (0.55, 0.76, 0.96), "4")')
r('chest_number(M, num, RED7)', 'chest_number(M, num, NAVY)')
# stadium: free kick, no penalty spot
r('sphere(0.11, (XS, 1.0, 0.11), BALL_M, seg=32)', '''sphere(0.11, (XS, -6.0, 0.11), BALL_M, seg=32)
WALLP = []
for k, wx in enumerate((-0.9, -0.3, 0.3, 0.9)):
    Wp = toon_char((XS + wx, 3.2, 0), math.pi, [SKIN_A, SKIN_B, SKIN_C][k % 3], (0.05, 0.03, 0.02), (0.85, 0.15, 0.15), (0.1, 0.1, 0.12), hair=["spiky", "bald", "spiky", "bun"][k])
    chest_number(Wp, str(4 + k), STRIPE, back=False)
    blob(Wp["R"], m=mat((0.12, 0.38, 0.14)))
    WALLP.append(Wp)''')
r('cyl(0.12, 0.01, (XS, 1.0, 0.01), LINE)', 'pass')
r('ADS = [("TOR!", (0.9, 0.15, 0.15)), ("FUSSBALL", (0.15, 0.35, 0.85)), ("7",', 'ADS = [("TOR!", (0.9, 0.15, 0.15)), ("FUSSBALL", (0.15, 0.35, 0.85)), ("10",')
r('text("ELFMETER", 1.1,', 'text("FREISTOSS", 1.0,')
r('REF = toon_char((XS + 2.6, 2.2, 0)', 'REF = toon_char((XS + 3.4, -2.0, 0)')
r('W.node_tree.nodes["Background"]', '''for k, Wp in enumerate(WALLP):
    brows(Wp, s8, -0.01, -0.12)
    idle(Wp, s8, se, 0.02, seed=40 + k)
    arm(Wp, "L", s8, (0.45, -0.35, 0), (1.3, 0, 0)); arm(Wp, "R", s8, (0.45, 0.35, 0), (1.3, 0, 0))   # hands protecting
    for kk, t in enumerate(np.arange(T("s8") + 0.1 * k, T("end"), 0.5)):
        kf(Wp["R"], "location", F(t), (XS + (-0.9, -0.3, 0.3, 0.9)[k], 3.2, 0.03 if kk % 2 else 0.0))
W.node_tree.nodes["Background"]''')
old = s[s.index('yaw_cam([(F(T("s8")), (XS, -3.0, 1.8)'):s.index('for sx in (-1, 1):\n    box((0.12, 0.3, 0.1)')]
r(old, '''yaw_cam([(F(T("s8")), (XS + 1.0, -10.0, 1.9), (XS, 12, 1.2)), (F(T("s9")), (XS + 0.6, -9.2, 1.9), (XS, 12, 1.2))], 20, "s8")
c9 = yaw_cam([(F(T("s9")), (XS, -7.0, 1.55), (XS, -6.05, 0.0)), (F(T("s9") + 2.0), (XS, -6.95, 1.55), (XS, -3.5, 0.4)),
              (F(T("end")), (XS, -6.6, 1.45), (XS, 12, 1.4))], 24, "s9")
''')
open('messi2_sets.py', 'w').write(s)
lv = open('lively_body.py').read().split('\n')
a = [k for k, l in enumerate(lv) if l.startswith('def envelope')][0]
b = [k for k, l in enumerate(lv) if 'villa living room' in l][0]
helpers = '\n'.join(l for l in lv[a:b] if not l.startswith('ENV_'))
hdr = '''
import json, numpy as np, subprocess
FPS = 24
F = lambda t: int(round(t * FPS))
END = 99999
TL = json.load(open(os.path.join(HERE, "messi_timeline.json")))
T = lambda k: TL[k]
NF = F(36.0)
'''
src = open('scene_messi_toon.py').read().split('\n')
i = [k for k, l in enumerate(src) if l.startswith('# ====') and 'POV' in l][0]
j = [k for k, l in enumerate(src) if l.startswith('if "--set" in sys.argv')][0]
open('scene_messi2.py', 'w').write('\n'.join(src[:i]) + hdr + helpers + '\n' + s + '\n' + '\n'.join(src[j:]))
open('compose_m2.py', 'w').write(open('compose_m_hd.py').read().replace('../frames_m_hd/f_', '../frames_m2/f_'))
print('ok')
