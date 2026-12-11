import numpy as np
def creak(S, dur=1.2):
    SR = S['SR']; n = int(dur * SR); t = np.arange(n) / SR
    f = 90 + 400 * (t / dur) ** 1.5
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 23 * t)))
    return x * np.minimum(1, t / 0.05) * np.minimum(1, (dur - t) / 0.2) * 0.35
def rise(S, dur=2.0):
    SR = S['SR']; n = int(dur * SR); t = np.arange(n) / SR
    f = 120 * 2 ** (3 * t / dur)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + S['rng'].standard_normal(n) * 0.08 * (t / dur)
    return x * np.minimum(1, (dur - t) / 0.1)
def water(S, dur=1.2):
    SR = S['SR']; n = int(dur * SR); t = np.arange(n) / SR
    x = np.convolve(S['rng'].standard_normal(n), np.ones(4) / 4, 'same')
    return x * np.sin(np.pi * t / dur) * 0.35
def chime(S, f=880):
    SR = S['SR']; n = int(1.5 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t / (0.8 / r)) / r for r in (1, 2.01, 3.03)) * 0.35
def laugh(S):
    SR = S['SR']; n = int(0.9 * SR); t = np.arange(n) / SR
    return S['rng'].standard_normal(n) * (np.sin(2 * np.pi * 6 * t) > 0.2) * np.exp(-t / 0.5) * 0.3
def events(A, S):
    w, p, th, sc, tk = S['whoosh'], S['pop'], S['thud'], S['scratch'], S['tick']
    ev = [(p(500), 1.25, 0.5, 0), (th(), 2.5, 0.6, 0), (w(0.4), A['und1'] - 0.2, 0.4, 0), (rise(S, 3.0), A['und1'], 0.5, 0)]
    ev += [(w(0.4), A['ein1'] - 0.2, 0.4, 0), (p(300), A['ein1'] + 0.9, 0.5, 0)]
    ev += [(water(S, 1.5), A['er1'] + 0.2, 0.6, 0)]
    for k in ('erstes', 'zweites', 'drittes', 'viertes'): ev += [(w(0.4), A[k] - 0.2, 0.4, 0), (tk(), A[k] + 0.05, 0.6, 0)]
    for k in ('nichts1', 'nichts2', 'halm', 'nichts3'): ev.append((th(), A[k], 0.6, 0))
    ev += [(w(0.4), A['nachbarn'] - 0.2, 0.4, 0), (laugh(S), A['lachen'], 0.6, -0.3), (laugh(S), A['lachen'] + 0.2, 0.5, 0.3)]
    ev += [(water(S, 1.0), A['er2'] + 0.2, 0.6, 0)]
    ev += [(w(0.4), A['dann'] - 0.2, 0.4, 0), (creak(S, 0.8), A['spross'] - 0.2, 0.6, 0), (chime(S, 660), A['spross'] + 0.2, 0.6, 0)]
    ev += [(rise(S, 3.8), A['und2'], 0.6, 0), (creak(S, 2.0), A['und2'] + 0.5, 0.4, 0.2), (p(1200), A['dreissig'], 0.5, 0)]
    ev += [(w(0.4), A['sechs2'] - 0.2, 0.4, 0), (th(), A['nein'], 0.8, 0)]
    ev += [(w(0.8, False), A['fuenf'] - 0.3, 0.5, 0), (creak(S, 2.5), A['fuenf'] + 0.3, 0.35, -0.2), (chime(S, 440), A['ohne'], 0.5, 0), (th(), A['riese'], 0.7, 0)]
    ev += [(sc(), A['dumm'], 0.7, 0)]
    for k in ('train', 'lernst', 'spar', 'bist'): ev.append((w(0.4), A[k] - 0.2, 0.4, 0))
    ev += [(chime(S, 880), A['baust'], 0.5, 0)]
    ev += [(p(1000), A['woran'] - 0.1, 0.6, 0), (w(0.6), A['denn'] - 0.3, 0.4, 0), (chime(S, 990), A['einjahr'], 0.5, 0)]
    return ev
DROPS = lambda A: [(A['dumm'] - 0.05, A['train'] - 0.3)]
