FRAMES = "frames_tcat"
VOICE = "/home/user/Www/audio/town/%s.mp3"
VO = {"cat_intro": 0.3, "kickz": 5.2, "cat_end": 9.6}
WH, YE, GR, BL, PU = (255, 255, 255), (255, 214, 40), (120, 235, 140), (130, 205, 255), (215, 160, 255)
CAPS = [("IN THIS TOWN…", 0.38, 1.7, WH, 104), ("NOBODY", 1.74, 2.2, WH, 124), ("CAN PET", 2.2, 2.66, WH, 118),
        ("THE CAT…", 2.66, 3.55, PU, 128), ("EXCEPT", 3.58, 3.96, WH, 118), ("ME.", 3.98, 5.0, YE, 150),
        ("KICKZ!", 5.28, 6.14, YE, 150), ("KICKZ!", 6.16, 6.94, YE, 168), ("KICKZ!!", 6.96, 8.3, YE, 186),
        ("HAHA!", 9.62, 10.5, BL, 120), ("NOW", 10.56, 10.86, WH, 124), ("SHE'S", 10.88, 11.26, WH, 124),
        ("MY", 11.28, 11.58, WH, 124), ("GOALKEEPER.", 11.6, 13.3, GR, 120)]
T_END = 13.8
SHAKE = [(7.6, 7.8)]
MUSIC_GAIN = 0.16
SFX_GAIN = 0.5
CAP_Y = lambda t: 0.15 if (5.2 <= t < 8.4 or t >= 11.4) else 0.70

def sfx(A):
    import numpy as np
    sr = A.sr
    A.beat(0.0, 13.9, drop=[(2.3, 3.6)])
    def meow(t, g=0.35, p=1.0):
        x = np.arange(int(0.45 * sr)) / sr
        f = p * (520 + 260 * np.sin(np.pi * x / 0.45))
        sig = np.sin(2 * np.pi * np.cumsum(f) / sr) + 0.4 * np.sin(2 * np.pi * np.cumsum(f * 2) / sr)
        A.add(A.sfx, sig * np.sin(np.pi * x / 0.45) ** 0.7, t, g)
    def hmpf(t, g=0.5):                                         # snooty little puff
        n = A.noise(0.22, 4)
        x = np.arange(len(n)) / sr
        A.add(A.sfx, n * np.exp(-x / 0.06), t, g)
    hmpf(2.42); hmpf(2.97, 0.45)
    for k in range(2):                                          # disappointed "aww" glide
        x = np.arange(int(0.4 * sr)) / sr
        f = 420 - 120 * x / 0.4
        A.add(A.sfx, np.sin(2 * np.pi * np.cumsum(f) / sr) * np.sin(np.pi * x / 0.4), 2.6 + 0.55 * k, 0.15)
    A.ping(4.45, 1568, 0.25); meow(4.5, 0.3, 1.1)               # curious
    for t in (5.28, 6.96):
        A.thump(t, 0.9)
    for t in (6.1, 7.6):                                        # glove saves
        A.thump(t, 0.6); A.add(A.sfx, A.noise(0.1, 2) * np.exp(-np.arange(int(0.1 * sr)) / sr / 0.02), t, 0.5)
        for k, f in enumerate((1568, 2093)):
            A.add(A.sfx, A.bell(f, 0.5), t + 0.05 + k * 0.07, 0.3)
    A.thump(6.16, 0.5)
    x = np.arange(int(1.2 * sr)) / sr                           # crowd "wow"
    A.add(A.sfx, A.noise(1.2, 12)[: len(x)] * np.sin(np.pi * x / 1.2) ** 1.5, 7.65, 0.3)
    meow(11.75, 0.35, 1.2)
    for k, f in enumerate((1318.5, 1568, 2093, 2637)):
        A.add(A.sfx, A.bell(f, 0.6), 11.75 + k * 0.07, 0.3)
    for t in np.arange(11.75, 13.6, 0.18):                      # clapping
        A.add(A.sfx, A.noise(0.05, 2) * np.exp(-np.arange(int(0.05 * sr)) / sr / 0.012), t, 0.25)
    for t in (1.7, 3.4, 4.7, 8.4, 11.4):
        A.whoosh(t - 0.15, 0.3, 0.18)
