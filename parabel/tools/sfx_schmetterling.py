import numpy as np
def snip(S):
    SR = S['SR']; n = int(0.12 * SR); t = np.arange(n) / SR
    return (S['rng'].standard_normal(n) * np.exp(-t / 0.015) * 0.8 + np.sin(2 * np.pi * 3200 * t) * np.exp(-t / 0.02) * 0.4)
def rustle(S, dur=0.6):
    SR = S['SR']; n = int(dur * SR); t = np.arange(n) / SR
    x = S['rng'].standard_normal(n) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 9 * t)))
    x = np.convolve(x, np.ones(6) / 6, 'same')
    return x * np.sin(np.pi * t / dur) * 0.5
def flutter(S, dur=1.2):
    SR = S['SR']; n = int(dur * SR); t = np.arange(n) / SR
    x = S['rng'].standard_normal(n) * (np.sin(2 * np.pi * 14 * t) > 0.3)
    x = np.convolve(x, np.ones(20) / 20, 'same')
    return x * np.minimum(1, t / 0.1) * np.minimum(1, (dur - t) / 0.3) * 0.7
def chime(S, f=880):
    SR = S['SR']; n = int(1.5 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t / (0.8 / r)) / r for r in (1, 2.01, 3.03)) * 0.35
def events(A, S):
    w, p, th, sc, tk = S['whoosh'], S['pop'], S['thud'], S['scratch'], S['tick']
    ev = []
    ev += [(flutter(S, 0.8), 0.3, 0.4, 0.2), (p(500), 1.2, 0.6, 0)]
    for k in range(4): ev.append((snip(S), A['und1'] + 0.2 + k * 0.5, 0.5, 0))
    ev += [(w(0.4), A['ein'] - 0.2, 0.4, 0), (rustle(S), A['ein'] + 0.4, 0.5, 0), (p(1200), A['ein'] + 0.8, 0.5, 0)]
    ev += [(w(0.4), A['nach'] - 0.2, 0.4, 0), (p(700), A['loch'], 0.6, 0)]
    for k in range(10): ev.append((rustle(S, 0.35), A['drueckt'] + k * 0.42, 0.45, (k % 2) * 0.4 - 0.2))
    ev += [(w(0.4), A['mitleid'] - 0.2, 0.4, 0), (tk(), A['schere'], 0.6, 0)]
    for k in range(3): ev.append((snip(S), A['schneidet'] + 0.25 + k * 0.3, 0.9, 0))
    ev += [(w(0.6, False), A['rutscht'] + 0.2, 0.5, 0), (th(), A['ganz'] + 0.2, 0.7, 0)]
    ev += [(p(400), A['dick'], 0.6, 0), (p(1100), A['zerk'], 0.5, 0), (tk(), A['wartet'] + 0.3, 0.5, 0), (tk(), A['wartet'] + 0.9, 0.5, 0), (th(), A['nie'] + 0.3, 0.8, 0)]
    ev += [(w(0.5), A['denn1'] - 0.2, 0.4, 0), (flutter(S, 1.5), A['denn1'] + 1.4, 0.6, 0), (chime(S, 660), A['ohne'], 0.6, 0)]
    ev += [(sc(), A['dumm'] - 0.1, 0.7, 0)]
    ev += [(w(0.4), A['e1'] - 0.2, 0.4, 0), (w(0.4), A['e2'] - 0.2, 0.4, 0), (p(800), A['e2'] + 0.4, 0.4, 0), (p(1000), A['e2'] + 0.6, 0.4, 0), (w(0.4), A['e3'] - 0.2, 0.4, 0)]
    ev += [(chime(S, 990), A['hilfe'], 0.4, 0), (w(0.8, False), A['aber2'], 0.5, 0)]
    ev += [(p(1000), A['welcher'] - 0.1, 0.6, 0), (w(0.6), A['denn'] - 0.3, 0.4, 0), (flutter(S, 2.0), A['haette'] - 0.3, 0.5, 0.2), (chime(S, 880), A['haette'], 0.5, 0)]
    return ev
DROPS = lambda A: [(A['dumm'] - 0.05, A['e1'] - 0.3)]
