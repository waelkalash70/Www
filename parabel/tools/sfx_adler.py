import numpy as np
def cluck(S, f=520):
    SR = S['SR']; n = int(0.16 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (f + 300 * np.exp(-t / 0.03)) * t) * np.exp(-t / 0.05) * 0.5 + S['rng'].standard_normal(n) * np.exp(-t / 0.02) * 0.2
def flap(S, dur=1.0, rate=7):
    SR = S['SR']; n = int(dur * SR); t = np.arange(n) / SR
    x = np.convolve(S['rng'].standard_normal(n), np.ones(30) / 30, 'same') * (np.sin(2 * np.pi * rate * t) > 0.4)
    return x * 2.5 * np.minimum(1, (dur - t) / 0.15)
def cry(S):
    SR = S['SR']; n = int(1.1 * SR); t = np.arange(n) / SR
    f = 2600 - 900 * t
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.7 + 0.3 * np.sin(2 * np.pi * 30 * t)) * np.exp(-t / 0.5) * 0.25
def crack(S):
    SR = S['SR']; n = int(0.2 * SR); t = np.arange(n) / SR
    return S['rng'].standard_normal(n) * np.exp(-t / 0.01) * 0.7
def chime(S, f=880):
    SR = S['SR']; n = int(1.5 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t / (0.8 / r)) / r for r in (1, 2.01, 3.03)) * 0.35
def events(A, S):
    w, p, th, sc, tk = S['whoosh'], S['pop'], S['thud'], S['scratch'], S['tick']
    ev = [(cluck(S), 0.4, 0.5, -0.3), (cluck(S, 600), 0.8, 0.4, 0.3), (th(), 1.3, 0.6, 0)]
    ev += [(w(0.4), A['nicht1'] - 0.2, 0.4, 0), (w(0.5, False), A['sondern'] - 0.2, 0.4, 0)]
    ev += [(w(0.4), A['ein1'] - 0.2, 0.4, 0), (p(500), A['ein1'] + 1.0, 0.5, 0), (w(0.4), A['legt'] - 0.2, 0.4, 0), (cluck(S), A['legt'] + 0.6, 0.4, 0)]
    ev += [(crack(S), A['der1'] + 0.1, 0.6, 0), (crack(S), A['der1'] + 0.35, 0.6, 0), (p(1300), A['der1'] + 0.6, 0.5, 0)]
    for k in range(4): ev.append((tk(), A['pickt'] + 0.15 + k * 0.18, 0.4, 0))
    ev += [(cluck(S, 700), A['gackert'], 0.7, 0), (cluck(S, 650), A['gackert'] + 0.2, 0.6, 0)]
    ev += [(flap(S, 1.4), A['flattert'] + 0.1, 0.7, 0), (th(), A['dreck'] - 0.1, 0.9, 0)]
    ev += [(w(1.0), A['eines'] - 0.4, 0.5, 0), (cry(S), A['eines'] + 0.8, 0.6, 0.2)]
    ev += [(p(900), A['wer1'], 0.5, 0), (chime(S, 660), A['koenig'], 0.5, 0), (cry(S), A['koenig'] + 0.6, 0.35, -0.2)]
    ev += [(sc(), A['aber'] + 0.2, 0.4, 0), (cluck(S), A['uns'] - 0.4, 0.5, 0)]
    ev += [(w(0.6, False), A['schaut'] - 0.2, 0.5, 0), (th(), A['huhn2'], 0.7, 0)]
    ev += [(sc(), A['dumm'], 0.7, 0)]
    for k in ('fuer', 'das2', 'bleib', 'wirst'): ev.append((w(0.4), A[k] - 0.2, 0.4, 0))
    ev += [(chime(S, 880), A['zutrauen'], 0.5, 0)]
    ev += [(p(1000), A['wer2'] - 0.1, 0.6, 0), (w(0.6), A['denn'] - 0.3, 0.4, 0), (flap(S, 1.2, 4), A['fluegel'] - 0.3, 0.5, 0), (cry(S), A['oben2'], 0.5, 0)]
    return ev
DROPS = lambda A: [(A['dumm'] - 0.05, A['fuer'] - 0.3)]
