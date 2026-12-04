FRAMES = "frames_g"
VOICE = "/home/user/Www/audio/pov_geld/%s.mp3"
VO = {"01": 0.5, "02": 4.8, "03": 11.0, "04": 14.1, "05": 18.2, "06": 21.2, "07": 24.4, "08": 26.2, "09": 30.2}
WHITE, YELLOW, BLUE = (255, 255, 255), (255, 214, 40), (130, 205, 255)
CAPS = [("Kontostand:", 0.58, 1.6, WHITE), ("UNENDLICH?!", 1.62, 2.95, WHITE), ("Das muss ein\nFehler sein.", 2.98, 4.55, WHITE),
        ("Du hast vierundzwanzig\nStunden.", 4.96, 7.85, YELLOW), ("Was du nicht ausgibst…", 7.92, 9.75, YELLOW), ("…verschwindet.", 9.8, 10.85, YELLOW),
        ("Okay.", 11.08, 11.85, WHITE), ("Erstmal… Frühstück.", 11.88, 13.95, WHITE),
        ("Dann… ein Sportwagen.", 14.18, 16.2, WHITE), ("Nein… drei!", 16.26, 18.05, WHITE),
        ("Bar oder mit Karte,\nder Herr?", 18.44, 21.0, BLUE),
        ("Ähm… ja.", 22.24, 24.15, WHITE),
        ("Noch eine Stunde.", 24.4, 25.95, YELLOW),
        ("Eine Stunde?!", 26.28, 27.5, WHITE), ("Ich hab noch nicht mal\ndie Hälfte ausgegeben!", 27.56, 29.9, WHITE),
        ("Oder…", 30.36, 31.1, WHITE), ("…ich mach was\nganz anderes.", 31.16, 33.4, WHITE)]
T_BLACK = 33.5
T_END = 38.8
BANNER = ("POV:", "Du hast 24 Std. unendlich Geld.")
VOTE = ("Was machst du\nmit dem Rest?", "Alles verschenken", "Insel kaufen")
SHAKE = [(1.62, 2.0), (26.25, 26.7)]
CAP_Y = lambda t: 0.3 if (t < 4.6 or 26.0 <= t < 30.0) else 0.64
MUSIC_GAIN = 0.12
SFX_GAIN = 0.45

def sfx(A):
    import numpy as np
    sr = A.sr
    A.add(A.sfx, A.tone(880, 0.08, 0.002, 0.03), 0.2, 0.3); A.add(A.sfx, A.tone(1320, 0.12, 0.002, 0.05), 0.3, 0.3)   # banking notification
    for k in range(18):                                                                  # "cha-ching" coins
        A.add(A.sfx, A.bell(2200 + 90 * (k % 5), 0.25), 1.6 + k * 0.05, 0.25)
    for k, f in enumerate((1046.5, 1318.5, 1568, 2093, 2637, 3136)):                     # piggy appears
        A.add(A.sfx, A.bell(f, 0.9), 4.65 + k * 0.06, 0.45)
    rr = np.random.default_rng(5)
    for t in np.arange(4.7, 10.9, 0.12):                                                 # tiny wing flaps
        A.add(A.sfx, A.noise(0.05, 10)[: int(0.05 * sr)] * np.hanning(int(0.05 * sr)), t, 0.06)
    for k in range(6):                                                                   # cutlery clinks at breakfast
        A.add(A.sfx, A.bell(rr.uniform(2500, 4000), 0.3), 11.1 + k * 0.4 + rr.uniform(0, 0.1), 0.15)
    x = np.arange(int(1.6 * sr)) / sr                                                     # sports car engine rev
    rev = np.sin(2 * np.pi * np.cumsum(60 + 140 * np.sin(np.pi * x / 1.6)) / sr)
    A.add(A.sfx, (np.sign(rev) * 0.4 + rev * 0.6) * np.minimum(1, x / 0.1) * np.minimum(1, (1.6 - x) / 0.4), 14.2, 0.35)
    A.add(A.sfx, (np.sign(rev) * 0.4 + rev * 0.6) * np.minimum(1, x / 0.1) * np.minimum(1, (1.6 - x) / 0.4), 16.9, 0.45)
    for t in (16.95, 17.1):                                                              # spotlight "clack"
        A.add(A.sfx, A.tone(180, 0.15, 0.001, 0.03) + 0.4 * A.noise(0.15, 3) * np.exp(-np.arange(int(0.15 * sr)) / sr / 0.02), t, 0.7)
    for k, f in enumerate((523.3, 659.3, 784, 1046.5)):                                  # card shine + jackpot
        A.add(A.sfx, A.bell(f * 2, 0.8), 22.8 + k * 0.08, 0.4)
    A.whoosh(23.0, 0.6, 0.3)
    for k in range(20):
        A.add(A.sfx, A.noise(0.04, 6)[: int(0.04 * sr)] * np.hanning(int(0.04 * sr)), 23.1 + k * 0.1 + rr.uniform(0, 0.05), 0.1)
    for k, f in enumerate((1046.5, 1318.5, 1568)):                                       # piggy back
        A.add(A.sfx, A.bell(f, 0.8), 24.2 + k * 0.06, 0.4)
    for t in np.arange(26.0, 30.0, 0.5):                                                 # clock ticking (panic)
        A.add(A.sfx, A.tone(2400, 0.03, 0.001, 0.006), t, 0.4)
        A.add(A.sfx, A.tone(1800, 0.03, 0.001, 0.006), t + 0.25, 0.3)
    A.add(A.sfx, A.tone(98, 0.6, 0.002, 0.2) + A.tone(147, 0.6, 0.002, 0.18), 26.2, 0.9)
    for t in (10.9, 14.0, 30.0):
        A.whoosh(t - 0.15, 0.35, 0.2)
    # original upbeat "money" groove
    C4, D4, E4, F4, G4, A4, B4, C5, D5, E5, G5 = 261.6, 293.7, 329.6, 349.2, 392.0, 440.0, 493.9, 523.3, 587.3, 659.3, 784.0
    mel = [G4, 0, C5, 0, E5, 0, D5, C5, 0, A4, 0, C5, D5, 0, 0, 0, G4, 0, C5, 0, E5, 0, G5, E5, 0, D5, 0, C5, D5, 0, C5, 0]
    bass = [C4 / 2, A4 / 4, F4 / 4, G4 / 4]
    t, i = 0.0, 0
    while t < 33.5:
        if 24.2 <= t < 30.0:   # tense part: only bass pulse
            if i % 2 == 0:
                A.add(A.music, A.tone(55, 0.2, 0.003, 0.08), t, 0.9)
        else:
            if mel[i % len(mel)]:
                A.add(A.music, A.tone(mel[i % len(mel)], 0.22, 0.002, 0.08) + 0.4 * A.tone(mel[i % len(mel)] * 2, 0.22, 0.002, 0.04), t, 0.55)
            if i % 4 == 0:
                A.add(A.music, A.tone(bass[(i // 8) % 4], 0.35, 0.003, 0.14), t, 0.75)
            if i % 4 == 2:
                A.add(A.music, A.noise(0.04)[: int(0.04 * sr)] * np.hanning(int(0.04 * sr)), t, 0.15)
        t += 0.18; i += 1
