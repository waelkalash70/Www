FRAMES = "frames_h"
VOICE = "/home/user/Www/audio/pov_hund/%s.mp3"
VO = {"01": 0.5, "02": 4.1, "03": 7.8, "04": 10.4, "05": 14.4, "06": 19.1, "07": 21.5, "08": 25.8, "09": 30.5}
WHITE, BLUE = (255, 255, 255), (130, 205, 255)
CAPS = [("Morgen, Bello.", 0.66, 2.1, WHITE), ("Hier… dein Futter.", 2.18, 3.95, WHITE),
        ("Schon wieder das\nbraune Zeug?", 4.26, 6.45, BLUE), ("Ernsthaft?", 6.5, 7.65, BLUE),
        ("Du… du kannst REDEN?!", 7.88, 10.25, WHITE),
        ("Seit sieben Jahren.", 10.56, 12.35, BLUE), ("Du hast nur nie gefragt.", 12.4, 14.25, BLUE),
        ("Und übrigens:", 14.4, 15.8, BLUE), ("Das auf dem Teppich…\nwar die Katze.", 15.84, 18.95, BLUE),
        ("Wir haben gar\nkeine Katze.", 19.26, 21.35, WHITE),
        ("Äh… dann war's…", 22.14, 24.0, BLUE), ("…der Staubsauger.", 24.06, 25.65, BLUE),
        ("Egal! Ich hab\ndrei Wünsche.", 25.88, 28.3, BLUE), ("Erstens: Pizza!", 28.36, 30.35, BLUE),
        ("Mein Hund bestellt\ngerade…", 30.66, 32.45, WHITE), ("…mit meinem Handy\nPizza.", 32.5, 34.7, WHITE)]
T_BLACK = 34.8
T_END = 40.1
BANNER = ("POV:", "Dein Hund kann plötzlich reden.")
VOTE = ("Was kriegt\nBello?", "Pizza für alle!", "Trockenfutter!")
SHAKE = [(7.8, 8.35)]
CAP_Y = lambda t: 0.72 if 28.2 <= t < 30.4 else 0.64
MUSIC_GAIN = 0.12
SFX_GAIN = 0.45

def sfx(A):
    import numpy as np
    sr = A.sr
    rr = np.random.default_rng(11)
    t = 0.2                                                 # birds outside
    while t < 34.8:
        f0 = rr.uniform(2800, 4200)
        for k in range(rr.integers(2, 4)):
            x = np.arange(int(0.07 * sr)) / sr
            A.add(A.sfx, np.sin(2 * np.pi * (f0 + 1800 * x / 0.07) * x) * np.sin(np.pi * x / 0.07), t + k * 0.1, 0.06)
        t += rr.uniform(1.5, 3.5)
    t = 1.6                                                  # kibble rattling into the bowl
    while t < 3.6:
        A.add(A.sfx, A.tone(rr.uniform(1800, 3500), 0.03, 0.001, 0.006), t, rr.uniform(0.15, 0.35)); t += rr.uniform(0.01, 0.04)
    A.add(A.sfx, A.tone(110, 0.3, 0.001, 0.08) + 0.5 * A.noise(0.3, 4) * np.exp(-np.arange(int(0.3 * sr)) / sr / 0.05), 7.85, 0.9)
    t = 7.9                                                  # bag drop: kibble everywhere
    while t < 8.6:
        A.add(A.sfx, A.tone(rr.uniform(1500, 3800), 0.03, 0.001, 0.007), t, rr.uniform(0.1, 0.4)); t += rr.uniform(0.005, 0.03)
    x = np.arange(int(0.6 * sr)) / sr                       # comedic slide-whistle on "REDEN?!"
    A.add(A.sfx, np.sin(2 * np.pi * np.cumsum(600 + 900 * x / 0.6) / sr) * np.sin(np.pi * x / 0.6), 9.3, 0.25)
    for k, f in enumerate((196, 185, 175)):                  # "dun dun duuun" – keine Katze
        A.add(A.sfx, A.tone(f, 0.5 if k < 2 else 1.1, 0.005, 0.3 if k < 2 else 0.6) + 0.5 * A.tone(f * 2, 0.5 if k < 2 else 1.1, 0.005, 0.2), 19.85 + k * 0.32, 0.6)
    x = np.arange(int(3.2 * sr)) / sr                       # robot vacuum hum
    A.add(A.sfx, (0.5 * np.sin(2 * np.pi * 180 * x) + 0.3 * A.noise(3.2, 20)[: len(x)]) * np.minimum(1, x / 0.3) * np.minimum(1, (3.2 - x) / 0.3), 22.4, 0.25)
    A.add(A.sfx, A.tone(140, 0.15, 0.001, 0.04), 24.45, 0.6)
    for k, f in enumerate((1318.5, 1568, 2093)):             # pizza dream "ding"
        A.add(A.sfx, A.bell(f, 0.8), 28.35 + k * 0.08, 0.45)
    for t in np.arange(31.0, 33.6, 0.3):                    # paw taps on the phone
        A.add(A.sfx, A.tone(2000, 0.02, 0.001, 0.004), t, 0.4)
    for k, f in enumerate((1046.5, 1568)):                   # order confirmed
        A.add(A.sfx, A.bell(f, 0.6), 33.6 + k * 0.12, 0.45)
    for t in (7.7, 14.3 + 1.6, 30.4):
        A.whoosh(t - 0.15, 0.35, 0.2)
    # light, bouncy original tune (pizzicato)
    C4, D4, E4, F4, G4, A4, B4, C5, D5, E5 = 261.6, 293.7, 329.6, 349.2, 392.0, 440.0, 493.9, 523.3, 587.3, 659.3
    mel = [C5, 0, G4, 0, A4, B4, C5, 0, E5, D5, C5, 0, G4, 0, 0, 0, F4, 0, A4, 0, C5, B4, A4, 0, G4, A4, B4, 0, C5, 0, 0, 0]
    bass = [C4 / 2, G4 / 4, F4 / 4, G4 / 4]
    t, i = 0.0, 0
    while t < 34.8:
        if mel[i % len(mel)]:
            A.add(A.music, A.tone(mel[i % len(mel)], 0.25, 0.002, 0.07) + 0.3 * A.tone(mel[i % len(mel)] * 2, 0.25, 0.002, 0.04), t, 0.6)
        if i % 4 == 0:
            A.add(A.music, A.tone(bass[(i // 8) % 4], 0.3, 0.003, 0.12), t, 0.7)
        t += 0.19; i += 1
