# ====================================================================== POV: Deine Katze kann plötzlich reden
VOICE = "/home/user/Www/audio/pov_katze/%s.mp3"
VO = {"01": 0.5, "02": 3.7, "03": 8.7, "04": 11.2, "05": 16.6, "06": 21.5, "07": 23.5, "08": 29.5, "09": 34.2}
DUR = {"01": 2.69, "02": 4.75, "03": 2.19, "04": 4.99, "05": 4.6, "06": 1.65, "07": 5.64, "08": 4.28, "09": 4.99}
BLK = mat((0.08, 0.07, 0.08))
GOLD = mat((1.0, 0.78, 0.2), emit=0.6)
TRIM = mat((0.98, 0.97, 0.94))
KIB = mat((0.9, 0.62, 0.55))
def teleport(o, t, path, before, after):
    f = F(t)
    kf(o, path, f - 1, before); kf(o, path, f, after)
    for fc in fcurves(o):
        if fc.data_path != path:
            continue
        for k in fc.keyframe_points:
            if f - 1 <= k.co[0] < f:
                k.interpolation = "CONSTANT"
