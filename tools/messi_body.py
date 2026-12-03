
# ====================================================================== POV: Du wachst als Ronaldo auf
import json
FPS = 24
F = lambda t: int(round(t * FPS))
END = 99999
TL = json.load(open(os.path.join(HERE, "messi_timeline.json")))   # shot start times (s)
T = lambda k: TL[k]

TAN = mat((0.72, 0.5, 0.36))
JERSEY = mat((0.55, 0.76, 0.96))
STRIPE = mat((0.97, 0.97, 0.97))
NAVY = mat((0.08, 0.12, 0.3))
BEARD = mat((0.16, 0.1, 0.06))
RED7 = mat((0.85, 0.12, 0.12))
GOLD = mat((1.0, 0.78, 0.2), emit=0.6)
BLUE_SH = mat((0.2, 0.35, 0.75))
KEEPER = mat((0.15, 0.75, 0.35))

def stand(p):
    """person() is seated – swap in straight standing legs."""
    for o in p["legs"]:
        o.hide_render = True
    for sx in (-1, 1):
        box((0.16, 0.16, 0.92), (sx * 0.11, 0, 0.06), mat((0.12, 0.12, 0.14)), p["root"], bevel=0.04)
    return p

def yaw_cam(keys, lens=24, name="c"):
    c = bpy.data.cameras.new(name); c.lens, c.sensor_width, c.clip_start = lens, 24, 0.02
    o = link(bpy.data.objects.new(name, c))
    prev = None
    for f, p, t in keys:
        e = look(p, t)
        if prev is not None:
            e.make_compatible(prev)
        prev = e
        o.location, o.rotation_euler = p, e
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
    S.timeline_markers.new(name, frame=keys[0][0]).camera = o
    CAMS.append(o)
    return o

# ------------------------------------------------------------------ SET A: luxury villa (x=0)
FLOOR = mat((0.85, 0.82, 0.76)); WALLW = mat((0.92, 0.9, 0.86)); DARKW = mat((0.25, 0.22, 0.2))
box((14, 14, 0.1), (0, 0, -0.05), FLOOR)
box((14, 0.1, 4.5), (0, 5, 2.25), WALLW)
box((0.1, 14, 4.5), (-5, 0, 2.25), WALLW)
box((0.1, 14, 4.5), (5, 0, 2.25), WALLW)
box((14, 0.1, 4.5), (0, -4, 2.25), WALLW)
box((14, 14, 0.1), (0, 0, 4.5), mat((0.95, 0.94, 0.9)))
# huge panorama window with sky + skyline
box((6, 0.05, 3), (1.5, 4.94, 2.2), mat((0.45, 0.7, 1.0), emit=0.9))
for i in range(9):
    h = 0.6 + (i * 37 % 10) / 10 * 1.4
    box((0.45, 0.04, h), (-1.0 + i * 0.6, 4.9, 0.7 + h / 2), mat((0.35, 0.45, 0.6), emit=0.8))
for x in (-1.5, 1.5, 4.5):
    box((0.08, 0.08, 3.1), (x, 4.9, 2.2), GOLD)
area((1.5, 3.5, 3.5), (math.radians(60), 0, 0), 90, (1, 0.95, 0.85), 6)
area((-2, -2, 4.2), (0, 0, 0), 70, (1, 0.95, 0.9), 5)
# giant bed (camera starts in it)
box((3.6, 3.4, 0.55), (0, -1.0, 0.28), mat((0.18, 0.16, 0.15)), bevel=0.05)
box((3.4, 3.2, 0.35), (0, -1.0, 0.72), mat((0.97, 0.97, 0.97)), bevel=0.12)
box((3.6, 0.25, 1.8), (0, -2.75, 1.0), GOLD, bevel=0.06)
for sx in (-0.8, 0.8):
    box((1.2, 0.6, 0.3), (sx, -2.2, 1.0), mat((1, 1, 1)), bevel=0.12)
# chandelier
cyl(0.03, 0.8, (0, 0, 4.1), GOLD)
for k in range(8):
    a = k / 8 * math.tau
    sphere(0.09, (math.cos(a) * 0.5, math.sin(a) * 0.5, 3.6), mat((1, 0.95, 0.8), emit=3), seg=12)
# mirror on the left wall (reflection = the star)
box((0.08, 1.6, 2.6), (-4.93, 1.2, 1.6), GOLD, bevel=0.02)
box((0.05, 1.4, 2.4), (-4.9, 1.2, 1.6), mat((0.75, 0.82, 0.88)))
STAR = stand(person((-4.4, 1.2, 0.3), -math.pi / 2, SKIN_A, (0.16, 0.1, 0.06), "", "open", "short",
                    shirt=JERSEY, num_mat=NAVY))
STAR["root"].scale = (0.9, 0.9, 0.9)
for sx in (-0.13, 0.0, 0.13):
    box((0.06, 0.02, 0.52), (sx, 0.135, 0.78), STRIPE, STAR["root"])
text("10", 0.2, (0, 0.15, 0.85), NAVY, STAR["root"], rot=(math.pi / 2, 0, math.pi))
box((0.2, 0.03, 0.05), (0, 0.138, -0.13), BEARD, STAR["head"], bevel=0.015)
box((0.05, 0.03, 0.09), (-0.09, 0.13, -0.08), BEARD, STAR["head"], bevel=0.015)
box((0.05, 0.03, 0.09), (0.09, 0.13, -0.08), BEARD, STAR["head"], bevel=0.015)
# styled hair spike on top

area((-3.2, 1.2, 2.2), (0, math.radians(-90), 0), 40, (1, 1, 1), 1.5)
# closet wall (right side): jerseys + gold balls + trophies
for i in range(6):
    y = -1.6 + i * 0.75
    box((0.08, 0.06, 0.06), (4.6, y, 2.25), GOLD)
    box((0.06, 0.55, 0.7), (4.65, y, 1.8), JERSEY, bevel=0.05)
    for st_y in (-0.15, 0.15):
        box((0.02, 0.07, 0.68), (4.615, y + st_y, 1.8), STRIPE)
    text("10", 0.26, (4.6, y, 1.85), NAVY, rot=(math.pi / 2, 0, -math.pi / 2))
box((0.5, 5, 0.06), (4.7, 0.3, 2.9), mat((0.3, 0.2, 0.12)))
for i in range(8):
    y = -1.8 + i * 0.6
    sphere(0.15, (4.7, y, 3.11), GOLD, seg=20)
    cyl(0.06, 0.14, (4.7, y, 2.98), GOLD)
box((0.5, 5, 0.06), (4.7, 0.3, 1.0), mat((0.3, 0.2, 0.12)))
for i in range(4):
    y = -1.2 + i * 1.2
    cyl(0.12, 0.35, (4.7, y, 1.2), GOLD)
    sphere(0.14, (4.7, y, 1.45), GOLD, scale=(1, 1, 0.6))
point((3.8, 0.3, 2.5), 30, (1, 0.9, 0.7), r=0.5)
# door + assistant
box((1.1, 0.06, 2.3), (2.5, -3.94, 1.15), mat((0.35, 0.22, 0.14)), bevel=0.02)
ASSI = stand(person((2.5, -3.3, 0.4), 0, SKIN_A, (0.35, 0.2, 0.08), "", "talk", "short", shirt=BLUE_SH))
box((0.3, 0.02, 0.22), (0.25, 0.25, 0.95), mat((0.1, 0.1, 0.12)), ASSI["root"], rot=(0.6, 0, 0))  # tablet
visible(ASSI["mouth"]["talk"], [(F(T("s6")) + k * 6, F(T("s6")) + k * 6 + 3) for k in range(25)])
visible(ASSI["mouth"]["neutral"], [(0, F(T("s6")))] + [(F(T("s6")) + k * 6 + 3, F(T("s6")) + k * 6 + 6) for k in range(25)])

# camera rigs ---------------------------------------------------------------
# S1 wake up in bed: look at ceiling, then sit up
yaw_cam([(F(0.0), (0, -1.6, 1.15), (0, -1.2, 4.5)), (F(1.6), (0, -1.6, 1.15), (0.2, 0.5, 4.2)),
         (F(2.8), (0, -1.4, 1.6), (0.5, 4.9, 1.8)), (F(T("s2")), (0.1, -1.3, 1.65), (1.0, 4.9, 1.7))], 20, "s1")
# S2 arms (big tanned forearms in front of camera)
c2 = yaw_cam([(F(T("s2")), (0.3, -0.8, 1.7), (0.3, 0.2, 0.9)), (F(T("s3")), (0.3, -0.8, 1.7), (0.35, 0.25, 0.9))], 22, "s2")
box((0.09, 0.36, 0.09), (0.1, -0.17, -0.36), SKIN_A, c2, bevel=0.035, rot=(math.radians(-60), 0, 0.5))
sphere(0.06, (0.03, -0.12, -0.24), SKIN_A, c2, scale=(1, 0.8, 1.1))
for k in range(7):
    sphere(0.03, (-0.09 + k * 0.03, -0.115 - (k % 2) * 0.01, -0.22), BEARD, c2)
# S3 mirror
yaw_cam([(F(T("s3")), (-2.0, 1.2, 1.65), (-4.9, 1.2, 1.5)), (F(T("s4")), (-3.0, 1.2, 1.62), (-4.9, 1.2, 1.55))], 30, "s3")
# S4 phone
c4 = yaw_cam([(F(T("s4")), (-1.0, 0.0, 1.6), (-1.0, 2.0, 0.9)), (F(T("s5")), (-1.0, 0.05, 1.6), (-1.0, 2.0, 0.92))], 24, "s4")
PH = empty((0.0, -0.045, -0.29), (math.radians(-8), 0, 0), parent=c4)
box((0.078, 0.162, 0.009), (0, 0, 0), mat((0.05, 0.05, 0.06)), PH, bevel=0.006)
plane(0.071, 0.153, (0, 0, 0.0047), img_mat(os.path.join(UI, "m_phone.png"), 1.3), PH)
for sx in (-1, 1):
    box((0.034, 0.1, 0.034), (sx * 0.05, -0.06, -0.29), TAN, c4, bevel=0.012, rot=(math.radians(-8), 0, 0))
    box((0.065, 0.2, 0.065), (sx * 0.07, -0.2, -0.3), JERSEY, c4, bevel=0.02, rot=(math.radians(-25), 0, sx * -0.15))
point((0, -0.12, -0.12), 1.2, (1.0, 0.85, 0.75)).parent = c4
# S5 closet pan
yaw_cam([(F(T("s5")), (2.6, -1.8, 1.7), (4.7, -1.4, 1.8)), (F(T("s6")), (2.6, 1.6, 1.8), (4.7, 2.0, 2.4))], 26, "s5")
# S6 assistant at the door
yaw_cam([(F(T("s6")), (1.6, -0.8, 1.65), (2.5, -3.3, 1.5)), (F(T("s7")), (1.9, -1.4, 1.65), (2.5, -3.3, 1.55))], 30, "s6")
# hide camera props outside their shots
visible([o for o in c2.children_recursive if o.type == "MESH"], [(F(T("s2")), F(T("s3")))])
visible([o for o in c4.children_recursive if o.type == "MESH"], [(F(T("s4")), F(T("s5")))])

# ------------------------------------------------------------------ SET B: stadium tunnel (x=60)
XT = 60
CON = mat((0.45, 0.46, 0.5))
box((3, 20, 0.1), (XT, 8, -0.05), mat((0.3, 0.3, 0.32)))
box((0.1, 20, 3), (XT - 1.5, 8, 1.5), CON)
box((0.1, 20, 3), (XT + 1.5, 8, 1.5), CON)
box((3, 20, 0.1), (XT, 8, 3.0), CON)
box((3, 0.1, 3), (XT, 18, 1.5), mat((1, 1, 1), emit=12))       # blinding stadium light at the end
for y in range(0, 16, 3):
    box((0.4, 1.2, 0.05), (XT, y, 2.94), mat((1, 1, 0.95), emit=3))
area((XT, 6, 2.8), (0, 0, 0), 300, (1, 1, 1), 3)
yaw_cam([(F(T("s7")), (XT, 0.0, 1.65), (XT, 18, 1.5)), (F(T("s8")), (XT, 6.0, 1.65), (XT, 18, 1.5))], 24, "s7")

# ------------------------------------------------------------------ SET C: stadium + penalty (x=120)
XS = 120
for i in range(16):
    box((40, 2.5, 0.1), (XS, -10 + i * 2.5, -0.05), mat((0.18, 0.55, 0.2) if i % 2 else (0.22, 0.62, 0.24)))
LINE = mat((1, 1, 1), emit=0.5)
box((16.5, 0.08, 0.02), (XS, 12, 0.01), LINE)
box((16.5, 0.08, 0.02), (XS, 1.0, 0.01), LINE)
box((0.08, 11, 0.02), (XS - 8.25, 6.5, 0.01), LINE)
box((0.08, 11, 0.02), (XS + 8.25, 6.5, 0.01), LINE)
cyl(0.12, 0.01, (XS, 1.0 + 0.0, 0.01), LINE)          # penalty spot
# goal at y=12
GW = mat((0.97, 0.97, 0.97))
for gx in (-3.66, 3.66):
    cyl(0.07, 2.44, (XS + gx, 12, 1.22), GW)
cyl(0.07, 7.4, (XS, 12, 2.44), GW, rot=(0, math.pi / 2, 0))
bpy.ops.mesh.primitive_grid_add(x_subdivisions=30, y_subdivisions=12, size=1, location=(XS, 13.2, 1.22),
                                rotation=(math.pi / 2, 0, 0))
net = bpy.context.active_object
net.scale = (7.4, 2.44, 1)
net.modifiers.new("wf", "WIREFRAME").thickness = 0.012
net.data.materials.append(GW)
KP = stand(person((XS, 12.0, 0.4), math.pi, SKIN_B, (0.02, 0.02, 0.02), "1", "neutral", "short", shirt=KEEPER))
for k in range(12):
    key(KP["root"], "location", F(T("s8")) + k * 10, (XS + (0.25 if k % 2 else -0.25), 12.0, 0.4))
# ball on the spot
BALL_M = bpy.data.materials.new("ball"); BALL_M.use_nodes = True
nt = BALL_M.node_tree; bsdf = nt.nodes["Principled BSDF"]
vor = nt.nodes.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 2.6
ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation = "CONSTANT"
ramp.color_ramp.elements[0].position = 0.18; ramp.color_ramp.elements[0].color = (0.02, 0.02, 0.02, 1)
ramp.color_ramp.elements[1].position = 0.2; ramp.color_ramp.elements[1].color = (0.95, 0.95, 0.95, 1)
tc = nt.nodes.new("ShaderNodeTexCoord")
nt.links.new(tc.outputs["Object"], vor.inputs["Vector"]); nt.links.new(vor.outputs["Distance"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
sphere(0.11, (XS, -6.0, 0.11), BALL_M, seg=32)
WALLSH = mat((0.85, 0.15, 0.15))
for k, wx in enumerate((-0.9, -0.3, 0.3, 0.9)):
    stand(person((XS + wx, 3.2, 0.4), math.pi, [SKIN_A, SKIN_B, SKIN_C][k % 3], (0.05, 0.03, 0.02), str(4 + k), "neutral",
                 "short", shirt=WALLSH, num_mat=STRIPE))
# stands with crowd
random.seed(3)
CROWD_COLS = [(0.9, 0.15, 0.15), (0.95, 0.95, 0.95), (0.2, 0.4, 0.9), (0.95, 0.8, 0.2), (0.15, 0.15, 0.18)]
crowd_mats = [mat(c) for c in CROWD_COLS]
for row in range(9):
    y = 17 + row * 1.0; z = 0.8 + row * 0.75
    box((44, 1.0, 0.75), (XS, y, z - 0.37), mat((0.3, 0.3, 0.34)))
    for k in range(44):
        sphere(0.22, (XS - 21.5 + k + random.uniform(-0.2, 0.2), y - 0.1, z + 0.25), random.choice(crowd_mats), seg=8)
# floodlights + light
for fx in (-16, 16):
    box((3, 0.3, 1.2), (XS + fx, 28, 12), mat((1, 1, 0.95), emit=15))
area((XS, 4, 14), (0, 0, 0), 4000, (1, 1, 0.97), 20)
W.node_tree.nodes["Background"].inputs["Color"].default_value = (0.02, 0.03, 0.08, 1)
# own boots (POV look-down)
yaw_cam([(F(T("s8")), (XS + 1.0, -10.0, 1.9), (XS, 12, 1.2)), (F(T("s9")), (XS + 0.6, -9.2, 1.9), (XS, 12, 1.2))], 20, "s8")
c9 = yaw_cam([(F(T("s9")), (XS, -7.0, 1.55), (XS, -6.05, 0.0)), (F(T("s9") + 2.0), (XS, -6.95, 1.55), (XS, -3.5, 0.4)),
              (F(T("end")), (XS, -6.6, 1.45), (XS, 12, 1.4))], 24, "s9")
for sx in (-1, 1):
    box((0.12, 0.3, 0.1), (sx * 0.14, -0.55, -1.0), mat((0.08, 0.08, 0.08)), c9, bevel=0.03, rot=(math.radians(-55), 0, 0))
visible([o for o in c9.children_recursive if o.type == "MESH"], [(F(T("s9")), END)])
