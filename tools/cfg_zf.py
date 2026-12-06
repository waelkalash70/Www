FRAMES = "frames_zf2"
VOICE = "/home/user/Www/audio/pov_ziegenfuss/%s.mp3"
VO = {"01": 0.4, "02": 4.9, "03": 10.6, "04": 17.5, "05": 21.8, "06": 27.2, "06b": 32.4, "07": 40.0, "08": 46.6}
WHITE, RED, YEL = (255, 255, 255), (255, 70, 70), (255, 214, 40)
CAPS = [("Es ist zwei Uhr nachts.", 0.48, 2.3, WHITE), ("Ich warte auf den letzten\nBus nach Hause.", 2.4, 4.7, WHITE),
        ("Kein Netz.", 5.06, 6.25, WHITE), ("Kein Mensch.", 6.3, 7.45, WHITE), ("Nur ich…", 7.5, 8.5, WHITE),
        ("…und diese flackernde\nLaterne.", 8.55, 10.4, WHITE),
        ("Plötzlich steht da eine\nalte Frau neben mir.", 10.76, 13.4, WHITE), ("Ganz in Schwarz.", 13.5, 14.9, WHITE),
        ("Ihr Gesicht…", 15.0, 15.9, WHITE), ("…kann ich kaum sehen.", 15.95, 17.4, WHITE),
        ("Ich schau sie mir an.", 17.58, 19.25, WHITE), ("Von oben…", 19.34, 20.55, WHITE), ("…bis unten…", 20.6, 21.75, WHITE),
        ("Das… das sind\nkeine Füße.", 22.5, 24.6, WHITE), ("Das sind…", 24.68, 25.6, WHITE), ("ZIEGENHUFE!", 25.64, 27.1, RED),
        ("Ich renne.", 27.76, 28.65, WHITE), ("Ich renne, so schnell\nich kann…", 28.72, 30.4, WHITE),
        ("…bis zur nächsten\nHaltestelle!", 30.48, 32.3, WHITE),
        ("Hah… hah…", 34.0, 35.1, WHITE), ("Okay… okay…", 35.28, 36.7, WHITE),
        ("Ich hab's geschafft…", 36.88, 38.2, WHITE), ("Sie ist weg.", 38.88, 39.9, WHITE),
        ("Endlich, der Bus!", 40.08, 41.6, YEL), ("Ich spring rein und\nerzähl dem Fahrer alles…", 41.68, 43.8, WHITE),
        ("…die Frau, die Füße…", 43.84, 45.5, WHITE),
        ("Meinst du…", 46.92, 48.35, RED), ("…solche Füße?", 48.44, 50.55, RED)]
T_BLACK = 50.6
T_END = 56.0
BANNER = ("POV:", "2 Uhr nachts. Letzter Bus.")
BANNER_COL = (255, 70, 70)
VOTE = ("Was machst\ndu jetzt?", "Rausspringen!", "Sitzen bleiben…")
SHAKE = [(10.6, 10.95), (25.62, 26.3), (27.1, 30.3)]
CAP_Y = lambda t: 0.8 if 4.8 <= t < 7.6 else (0.3 if 48.2 <= t < 50.6 else 0.64)
FLICKER = [(a, b, 0.55) for a, b in [(1.6, 1.72), (1.85, 2.0), (5.5, 5.6), (8.4, 8.55), (8.7, 9.0), (9.15, 9.25), (9.5, 9.9), (10.1, 10.2),
           (13.9, 14.0), (16.2, 16.35), (20.0, 20.12), (25.6, 25.75), (25.85, 26.0)]] + \
          [(49.9, 50.0, 0.3), (50.1, 50.15, 0.25), (50.25, 50.4, 0.2), (50.45, 50.6, 0.12)]
MUSIC_GAIN = 0.16
SFX_GAIN = 0.5

def sfx(A):
    import numpy as np
    sr = A.sr
    rr = np.random.default_rng(21)
    def lp(x, k):
        return np.convolve(x, np.ones(k) / k, "same")
    A.add(A.sfx, lp(A.noise(30.0), 400) * 6, 0.0, 0.5)                      # night wind / distant city hum
    t = 0.5
    while t < 27:                                                            # crickets
        for k in range(3):
            A.add(A.sfx, A.tone(4300, 0.035, 0.002, 0.01), t + k * 0.06, 0.05)
        t += rr.uniform(0.7, 1.6)
    for a, b, _ in FLICKER[:13]:                                                # lamp buzz/click
        A.add(A.sfx, A.tone(120, b - a, 0.002, 0.2) * np.sign(np.sin(2 * np.pi * 120 * np.arange(int((b - a) * sr)) / sr)) * 0.5, a, 0.25)
        A.add(A.sfx, A.noise(0.02) * 0.5, a, 0.2); A.add(A.sfx, A.noise(0.02) * 0.5, b, 0.2)
    x = np.arange(int(2.5 * sr)) / sr                                         # sting when she appears
    st = sum(np.sin(2 * np.pi * f * x) for f in (311, 329.6, 466, 493.9)) * np.exp(-x / 0.9)
    A.add(A.sfx, st * 0.4, 10.72, 0.7)
    A.add(A.sfx, A.tone(45, 1.5, 0.003, 0.6), 10.72, 1.0)
    t, per = 17.4, 0.95                                                      # heartbeat, faster and faster
    while t < 27.0:
        A.add(A.sfx, A.tone(55, 0.18, 0.004, 0.06), t, 0.9); A.add(A.sfx, A.tone(50, 0.18, 0.004, 0.06), t + 0.2, 0.7)
        t += per; per = max(0.5, per * 0.96)
    for t in (23.0, 24.2, 49.5, 49.95):                                      # hoof clacks
        A.add(A.sfx, A.tone(950, 0.06, 0.0005, 0.015) + 0.6 * A.tone(1400, 0.06, 0.0005, 0.01), t, 0.9)
    x = np.arange(int(1.2 * sr)) / sr                                         # hit on "Ziegenhufe!"
    A.add(A.sfx, (A.tone(38, 1.2, 0.002, 0.5) + 0.4 * A.noise(1.2, 3) * np.exp(-x / 0.1)), 25.64, 1.0)
    A.add(A.sfx, sum(np.sin(2 * np.pi * f * x) for f in (622, 659, 698)) * np.exp(-x / 0.5) * 0.3, 25.64, 0.6)
    for t in np.arange(27.15, 30.3, 0.19):                                   # running steps
        A.add(A.sfx, A.tone(90, 0.08, 0.001, 0.03) + 0.4 * A.noise(0.08, 5) * np.exp(-np.arange(int(0.08 * sr)) / sr / 0.02), t, 0.6)
    x = np.arange(int(4.0 * sr)) / sr                                         # bus engine approaching
    eng = (np.sin(2 * np.pi * 48 * x) + 0.5 * np.sin(2 * np.pi * 96 * x)) * np.minimum(1, x / 2.5) + 0.3 * lp(A.noise(4.0), 30)
    A.add(A.sfx, eng, 36.9, 0.5)
    A.add(A.sfx, lp(A.noise(0.9), 3) * np.exp(-np.arange(int(0.9 * sr)) / sr / 0.4), 40.4, 0.35)   # brakes hiss
    A.add(A.sfx, lp(A.noise(0.5), 2) * np.sin(np.pi * np.arange(int(0.5 * sr)) / sr / 0.5), 40.7, 0.35)  # door pssh
    x = np.arange(int(4.0 * sr)) / sr                                         # idle inside the bus
    A.add(A.sfx, (np.sin(2 * np.pi * 44 * x) + 0.3 * lp(A.noise(4.0), 40)) * 0.5, 41.2, 0.35)
    x = np.arange(int(1.2 * sr)) / sr                                         # creak while he turns
    A.add(A.sfx, np.sin(2 * np.pi * np.cumsum(180 + 60 * np.sin(x * 23)) / sr) * np.sin(np.pi * x / 1.2) * 0.3, 45.5, 0.4)
    for a, b, g in FLICKER[13:]:
        A.add(A.sfx, A.noise(b - a, 2) * 0.4, a, 0.35)
    # eerie original drone + slow music-box lullaby (A minor, own melody)
    x = np.arange(int(45.4 * sr)) / sr
    dr = (np.sin(2 * np.pi * 55 * x) + 0.7 * np.sin(2 * np.pi * 58.3 * x) + 0.4 * np.sin(2 * np.pi * 110 * x)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * x))
    dr *= np.minimum(1, x / 3) * np.minimum(1, (45.4 - x) / 0.3)
    A.add(A.music, dr, 0.0, 0.35)
    mel = [659.3, 523.3, 493.9, 440.0, 0, 523.3, 493.9, 415.3, 440.0, 0, 0, 0]
    t, i = 1.0, 0
    while t < 26.5:
        if mel[i % len(mel)]:
            A.add(A.music, A.bell(mel[i % len(mel)] * 2, 1.4), t, 0.25)
        t += 0.62; i += 1
    x = np.arange(int(4.0 * sr)) / sr
    A.add(A.music, (np.sin(2 * np.pi * 41 * x) + 0.6 * np.sin(2 * np.pi * 43.5 * x)) * np.minimum(1, x / 1.0), 46.6, 0.5)
