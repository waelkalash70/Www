FRAMES = "frames_k"
VOICE = "/home/user/Www/audio/pov_katze/%s.mp3"
VO = {"01": 0.5, "02": 3.7, "03": 8.7, "04": 11.2, "05": 16.6, "06": 21.5, "07": 23.5, "08": 29.5, "09": 34.2}
WHITE, PURP = (255, 255, 255), (215, 165, 255)
CAPS = [("Morgen, Mimi!", 0.66, 1.65, WHITE), ("Hier… dein Frühstück.", 1.7, 3.5, WHITE),
        ("Thunfisch aus der Dose?", 3.85, 5.6, PURP), ("Ich bin eine Königin…", 5.62, 7.28, PURP), ("…kein Mülleimer.", 7.3, 8.6, PURP),
        ("Du… du kannst REDEN?!", 8.78, 11.0, WHITE),
        ("Natürlich.", 11.44, 12.6, PURP), ("Ich hab nur nie\nwas gesagt…", 12.64, 14.5, PURP), ("…weil du so\nlangweilig bist.", 14.56, 16.4, PURP),
        ("Ach, übrigens:", 16.68, 18.0, PURP), ("Deine Socken hab\nich versteckt.", 18.04, 19.7, PURP), ("Alle.", 19.72, 20.4, PURP), ("Einzeln.", 20.44, 21.35, PURP),
        ("Das warst DU?!", 21.66, 23.3, WHITE),
        ("Und das Glas vom Tisch?", 23.58, 25.4, PURP), ("Auch ich.", 25.42, 26.5, PURP), ("Es hat mich…\nkomisch angeguckt.", 26.54, 29.3, PURP),
        ("Ab heute gibt's Sushi!", 29.58, 31.15, PURP), ("Jeden Tag!", 31.18, 32.1, PURP), ("Und ein Kissen\naus Samt!", 32.14, 33.95, PURP),
        ("Meine Katze bestellt\ngerade…", 34.36, 36.4, WHITE), ("…mit meiner\nKreditkarte…", 36.44, 38.3, WHITE), ("…Sushi.", 38.36, 39.35, WHITE)]
T_BLACK = 39.4
T_END = 44.7
BANNER = ("POV:", "Deine Katze kann plötzlich reden.")
VOTE = ("Was kriegt\nMimi?", "Sushi für alle!", "Trockenfutter!")
SHAKE = [(8.7, 9.25)]
CAP_Y = lambda t: 0.72 if 30.3 <= t < 34.0 else 0.64
MUSIC_GAIN = 0.12
SFX_GAIN = 0.45

def sfx(A):
    import numpy as np
    sr = A.sr
    rr = np.random.default_rng(12)
    t = 0.2                                                 # birds outside
    while t < 39.4:
        f0 = rr.uniform(2800, 4200)
        for k in range(rr.integers(2, 4)):
            x = np.arange(int(0.07 * sr)) / sr
            A.add(A.sfx, np.sin(2 * np.pi * (f0 + 1800 * x / 0.07) * x) * np.sin(np.pi * x / 0.07), t + k * 0.1, 0.06)
        t += rr.uniform(1.5, 3.5)
    x = np.arange(int(1.4 * sr)) / sr                       # tuna plopping out of the can
    A.add(A.sfx, np.sin(2 * np.pi * (180 - 60 * x) * x) * np.exp(-x / 0.12), 1.8, 0.5)
    A.add(A.sfx, A.tone(90, 0.3, 0.001, 0.08) + 0.5 * A.noise(0.3, 4) * np.exp(-np.arange(int(0.3 * sr)) / sr / 0.05), 2.4, 0.5)
    A.add(A.sfx, A.tone(260, 0.25, 0.002, 0.08), 7.3, 0.5)   # bowl pushed away (scrape)
    A.add(A.sfx, A.noise(0.35, 8) * np.exp(-np.arange(int(0.35 * sr)) / sr / 0.1), 7.3, 0.25)
    A.add(A.sfx, A.tone(110, 0.3, 0.001, 0.08) + 0.5 * A.noise(0.3, 4) * np.exp(-np.arange(int(0.3 * sr)) / sr / 0.05), 8.75, 0.9)
    t = 8.8                                                  # can drops, tuna bits everywhere
    while t < 9.4:
        A.add(A.sfx, A.tone(rr.uniform(400, 900), 0.04, 0.001, 0.01), t, rr.uniform(0.1, 0.3)); t += rr.uniform(0.01, 0.04)
    x = np.arange(int(0.6 * sr)) / sr                        # slide whistle on "REDEN?!"
    A.add(A.sfx, np.sin(2 * np.pi * np.cumsum(600 + 900 * x / 0.6) / sr) * np.sin(np.pi * x / 0.6), 10.1, 0.25)
    for t in np.arange(13.0, 14.3, 0.22):                    # paw licking
        A.add(A.sfx, A.noise(0.06, 3) * np.sin(np.pi * np.arange(int(0.06 * sr)) / sr / 0.06), t, 0.12)
    for k, f in enumerate((523.3, 659.3, 784.0, 1046.5)):     # sock reveal "ta-daa" (playful)
        A.add(A.sfx, A.bell(f, 0.7), 18.4 + k * 0.08, 0.3)
    for k, f in enumerate((196, 185, 175)):                  # "dun dun duuun" on "Das warst DU?!"
        A.add(A.sfx, A.tone(f, 0.5 if k < 2 else 1.1, 0.005, 0.3 if k < 2 else 0.6) + 0.5 * A.tone(f * 2, 0.5 if k < 2 else 1.1, 0.005, 0.2), 22.0 + k * 0.32, 0.55)
    x = np.arange(int(0.45 * sr)) / sr                       # glass sliding, then KLIRR
    A.add(A.sfx, A.noise(0.45, 6)[: len(x)] * 0.3 * np.sin(np.pi * x / 0.45), 25.4, 0.3)
    for k in range(9):
        A.add(A.sfx, A.bell(rr.uniform(2500, 5200), 0.5), 26.1 + rr.uniform(0, 0.12), 0.25)
    A.add(A.sfx, A.noise(0.25, 1) * np.exp(-np.arange(int(0.25 * sr)) / sr / 0.05), 26.1, 0.35)
    for k, f in enumerate((1318.5, 1568, 2093)):             # sushi dream "ding"
        A.add(A.sfx, A.bell(f, 0.8), 30.45 + k * 0.08, 0.45)
    for t in np.arange(34.6, 38.3, 0.3):                    # paw taps on the phone
        A.add(A.sfx, A.tone(2000, 0.02, 0.001, 0.004), t, 0.4)
    for k, f in enumerate((1046.5, 1568)):                   # order confirmed
        A.add(A.sfx, A.bell(f, 0.6), 38.3 + k * 0.12, 0.45)
    x = np.arange(int(0.5 * sr)) / sr                        # little "meow" when she gets her way
    f = 560 + 240 * np.sin(np.pi * x / 0.5)
    A.add(A.sfx, (np.sin(2 * np.pi * np.cumsum(f) / sr) + 0.4 * np.sin(2 * np.pi * np.cumsum(2 * f) / sr)) * np.sin(np.pi * x / 0.5) ** 0.7, 38.75, 0.3)
    for t in (8.6, 18.3, 23.4, 34.1):
        A.whoosh(t - 0.15, 0.35, 0.2)
    # light, elegant original tune (pizzicato waltz-ish, "royal" cat)
    G4, A4, B4, C5, D5, E5, F5, G5 = 392.0, 440.0, 493.9, 523.3, 587.3, 659.3, 698.5, 784.0
    mel = [E5, 0, G5, 0, E5, D5, C5, 0, D5, 0, E5, 0, C5, 0, 0, 0, A4, 0, C5, 0, E5, D5, C5, 0, B4, C5, D5, 0, C5, 0, 0, 0]
    bass = [C5 / 4, G4 / 4, A4 / 4, G4 / 4]
    t, i = 0.0, 0
    while t < 39.4:
        if mel[i % len(mel)]:
            A.add(A.music, A.tone(mel[i % len(mel)], 0.25, 0.002, 0.07) + 0.3 * A.tone(mel[i % len(mel)] * 2, 0.25, 0.002, 0.04), t, 0.6)
        if i % 4 == 0:
            A.add(A.music, A.tone(bass[(i // 8) % 4], 0.3, 0.003, 0.12), t, 0.7)
        t += 0.2; i += 1
