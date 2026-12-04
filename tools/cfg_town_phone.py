FRAMES = "frames_ta"
VOICE = "/home/user/Www/audio/town/%s.mp3"
VO = {"phone_intro": 0.3, "kickz": 4.9, "phone_end": 10.2}
WH, YE, GR = (255, 255, 255), (255, 214, 40), (120, 235, 140)
CAPS = [("IN THIS TOWN…", 0.38, 1.55, WH, 104), ("EVERYONE", 1.58, 2.06, WH, 118), ("IS ON THEIR", 2.06, 2.54, WH, 104),
        ("PHONE…", 2.54, 3.38, WH, 130), ("EXCEPT", 3.42, 3.82, WH, 118), ("ME.", 3.82, 4.7, YE, 150),
        ("KICKZ!", 4.98, 5.84, YE, 150), ("KICKZ!", 5.86, 6.64, YE, 168), ("KICKZ!!", 6.66, 7.9, YE, 186),
        ("NOW…", 10.36, 11.2, WH, 130), ("NOBODY", 11.24, 11.8, WH, 124), ("IS ON THEIR", 11.8, 12.48, WH, 104),
        ("PHONE.", 12.48, 13.6, GR, 140)]
T_END = 14.6
SHAKE = [(6.66, 6.9)]
MUSIC_GAIN = 0.16
SFX_GAIN = 0.5

def sfx(A):
    import numpy as np
    rr = np.random.default_rng(5)
    A.beat(0.0, 14.7, drop=[(3.38, 4.9)])
    for t in (0.5, 0.95, 1.4, 1.9, 2.25, 3.0):                    # notification pings everywhere
        A.ping(t, rr.choice([1318.5, 1568.0, 1760.0]), 0.2)
    A.thump(2.78, 0.9); A.boing(2.8, 220, 140, 0.6, 0.45)          # bonk into the lamp post
    for k in range(5):
        A.add(A.sfx, A.bell(2400 + 300 * k, 0.25), 2.9 + 0.12 * k, 0.12)
    for t in (4.98, 5.86, 6.66, 8.15, 9.25, 9.85):
        A.thump(t, 0.9)
    A.boing(7.45, 300, 700, 0.35, 0.35)                            # header
    t = 10.1
    while t < 14.4:
        A.thump(t, 0.55); t += 0.62
    x = np.arange(int(1.2 * A.sr)) / A.sr                          # crowd "yay" swell
    A.add(A.sfx, A.noise(1.2, 12)[: len(x)] * np.sin(np.pi * x / 1.2) ** 1.5, 9.8, 0.35)
    for k, f in enumerate((1568, 2093, 2637)):                     # wink sparkle
        A.add(A.sfx, A.bell(f, 0.5), 13.8 + k * 0.07, 0.35)
    for t in (1.5, 3.35, 4.7, 8.3, 10.1, 13.3):
        A.whoosh(t - 0.15, 0.3, 0.18)
CAP_Y = lambda t: 0.15 if 4.9 <= t < 8.3 else 0.70
