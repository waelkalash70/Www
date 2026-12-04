FRAMES = "frames_x"
VOICE = "/home/user/Www/audio/pov_weihnachtsmann/%s.mp3"
VO = {"01": 0.5, "02": 4.4, "03": 8.7, "04": 13.7, "05": 17.9, "06": 24.4, "07": 27.5, "08": 33.4, "09": 37.2}
WHITE, BLUE = (255, 255, 255), (130, 205, 255)
CAPS = [("Drei Uhr nachts…", 0.66, 2.25, WHITE), ("…warum brennt unten\nnoch Licht?", 2.3, 4.2, WHITE),
        ("Opa?!", 4.56, 5.45, WHITE), ("Was machst du…\nin einem roten Anzug?", 5.5, 8.5, WHITE),
        ("Ho ho… äh…", 8.85, 10.9, BLUE), ("Das ist…\nmein Schlafanzug!", 10.94, 13.55, BLUE),
        ("Und warum stehen da…", 13.86, 15.6, WHITE), ("…Rentiere im Garten?!", 15.62, 17.75, WHITE),
        ("Na gut.", 18.86, 20.5, BLUE), ("Du hast mich erwischt.", 20.54, 22.1, BLUE), ("Ich bin der\nWeihnachtsmann.", 22.14, 24.3, BLUE),
        ("Deshalb hast du jedes Jahr\nRückenschmerzen!", 24.5, 27.4, WHITE),
        ("Acht Milliarden Geschenke,\nmein Kind.", 28.46, 31.38, BLUE), ("Das geht aufs Kreuz.", 31.42, 33.2, BLUE),
        ("Aber dieses Jahr…", 33.5, 35.2, BLUE), ("…brauche ich\neinen Helfer.", 35.24, 37.0, BLUE),
        ("Moment…", 37.36, 38.5, WHITE), ("…ich soll mitfliegen?!", 38.56, 40.5, WHITE)]
T_BLACK = 40.6
T_END = 45.9
BANNER = ("POV:", "Dein Opa ist der Weihnachtsmann.")
VOTE = ("Fliegst du\nmit Opa?", "Ja, ich fliege!", "Oma petzen!")
MUSIC_GAIN = 0.13
SFX_GAIN = 0.42

def sfx(A):
    import numpy as np
    sr = A.sr
    for k in range(9):                                     # hallway clock tick
        A.add(A.sfx, A.tone(2400, 0.03, 0.001, 0.006) + 0.3 * A.noise(0.03) * np.exp(-np.arange(int(0.03 * sr)) / sr / 0.004), 0.1 + k * 0.5, 0.35)
    for k, t in enumerate((0.3, 0.85, 1.4, 1.95, 2.5)):     # soft footsteps + creaky floor
        A.add(A.sfx, A.tone(85, 0.12, 0.002, 0.04) + 0.3 * A.noise(0.12, 8) * np.exp(-np.arange(int(0.12 * sr)) / sr / 0.03), t, 0.5)
    x = np.arange(int(0.5 * sr)) / sr
    A.add(A.sfx, np.sin(2 * np.pi * (210 + 60 * x / 0.5) * x) * np.exp(-((x - 0.25) / 0.12) ** 2) * (1 + 0.5 * np.sin(2 * np.pi * 23 * x)), 1.9, 0.35)
    rr = np.random.default_rng(7)                          # fire crackle in the living room
    t = 4.3
    while t < 40.6:
        A.add(A.sfx, A.noise(0.02) * np.exp(-np.arange(int(0.02 * sr)) / sr / 0.003), t, rr.uniform(0.08, 0.3))
        t += rr.uniform(0.05, 0.35)
    A.add(A.sfx, 0.2 * A.noise(36.3, 60)[: int(36.3 * sr)], 4.3, 0.6)
    A.add(A.sfx, A.tone(98, 0.5, 0.002, 0.18) + A.tone(147, 0.5, 0.002, 0.15), 4.5, 1.0)   # "Opa?!" hit
    A.jingle(14.0, 3.6, 0.22); A.jingle(37.6, 3.0, 0.3)
    for k, f in enumerate((1046.5, 1318.5, 1568, 2093, 2637)):                           # magic chime (hat on)
        A.add(A.sfx, A.bell(f, 0.9), 21.95 + k * 0.07, 0.5)
    for k, f in enumerate((1568, 1318.5)):                                               # wink "pling"
        A.add(A.sfx, A.bell(f, 0.5), 36.15 + k * 0.08, 0.35)
    for t in (4.3, 13.6, 37.0):
        A.whoosh(t - 0.15, 0.4, 0.25)
    # original music-box melody (C major), cozy, from the living room on
    C5, D5, E5, F5, G5, A5, B5, C6 = 523.25, 587.33, 659.25, 698.46, 783.99, 880.0, 987.77, 1046.5
    mel = [E5, G5, C6, G5, A5, G5, E5, 0, F5, A5, D5, F5, E5, D5, C5, 0, E5, G5, C6, B5, A5, B5, C6, 0, A5, F5, G5, E5, D5, E5, C5, 0]
    bass = [C5 / 4, C5 / 4, F5 / 4, G5 / 4]
    t, i = 4.3, 0
    while t < 40.6:
        if mel[i % len(mel)]:
            A.add(A.music, A.bell(mel[i % len(mel)], 0.7), t, 0.6)
        if i % 8 == 0:
            A.add(A.music, A.tone(bass[(i // 8) % 4], 2.0, 0.01, 0.8), t, 0.5)
        t += 0.3; i += 1
