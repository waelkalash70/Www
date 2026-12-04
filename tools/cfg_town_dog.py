FRAMES = "frames_tb"
VOICE = "/home/user/Www/audio/town/%s.mp3"
VO = {"dog_intro": 0.3, "kickz": 5.4, "dog_end": 9.4}
WH, YE, GR, BL = (255, 255, 255), (255, 214, 40), (120, 235, 140), (130, 205, 255)
CAPS = [("IN THIS TOWN…", 0.38, 1.85, WH, 104), ("EVERYONE IS", 1.9, 2.38, WH, 108), ("SCARED", 2.38, 2.66, WH, 128),
        ("OF THE DOG…", 2.66, 3.95, WH, 118), ("EXCEPT", 4.02, 4.3, WH, 118), ("ME.", 4.3, 5.3, YE, 150),
        ("KICKZ!", 5.48, 6.34, YE, 150), ("KICKZ!", 6.36, 7.14, YE, 168), ("KICKZ!!", 7.16, 8.3, YE, 186),
        ("HAHA!", 9.42, 10.3, BL, 120), ("NOW", 10.36, 10.68, WH, 124), ("HE'S ON", 10.68, 11.08, WH, 118),
        ("MY", 11.08, 11.4, WH, 124), ("TEAM.", 11.4, 12.9, GR, 150)]
T_END = 13.5
SHAKE = [(2.3, 2.55)]
MUSIC_GAIN = 0.16
SFX_GAIN = 0.5

def sfx(A):
    import numpy as np
    A.beat(0.0, 13.6, drop=[(2.3, 4.1)])
    A.wuff(2.3, 0.9, 0.8)                                          # big friendly WUFF
    for k, t in enumerate(np.arange(2.45, 3.0, 0.11)):             # everyone flees (slide whistles)
        x = np.arange(int(0.35 * A.sr)) / A.sr
        f = 900 + 1300 * x / 0.35 + 80 * k
        A.add(A.sfx, np.sin(2 * np.pi * np.cumsum(f) / A.sr) * np.sin(np.pi * x / 0.35), t, 0.18)
    x = np.arange(int(0.7 * A.sr)) / A.sr                          # sad whimper
    f = 950 - 300 * x / 0.7 + 30 * np.sin(2 * np.pi * 7 * x)
    A.add(A.sfx, np.sin(2 * np.pi * np.cumsum(f) / A.sr) * np.sin(np.pi * x / 0.7), 3.2, 0.25)
    A.ping(4.6, 1568, 0.25)                                        # dog perks up
    for t in (5.48, 7.16, 7.95):
        A.thump(t, 0.9)
    A.boing(6.36, 260, 640, 0.4, 0.4); A.thump(6.36, 0.6)          # dog header
    A.wuff(6.62, 0.5, 1.25)                                        # happy little bark
    for t in np.arange(5.6, 6.25, 0.12):                           # paws galloping
        A.add(A.sfx, A.tone(160, 0.06, 0.002, 0.02), t, 0.35)
    A.add(A.sfx, A.noise(0.12, 2) * np.exp(-np.arange(int(0.12 * A.sr)) / A.sr / 0.02), 11.42, 0.7)   # high five clap
    for k, f in enumerate((1318.5, 1568, 2093, 2637)):
        A.add(A.sfx, A.bell(f, 0.6), 11.45 + k * 0.07, 0.3)
    for t in (1.85, 2.85, 3.95, 5.3, 8.4):
        A.whoosh(t - 0.15, 0.3, 0.18)
CAP_Y = lambda t: 0.15 if 5.4 <= t < 8.4 else 0.70
