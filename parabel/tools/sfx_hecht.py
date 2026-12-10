import numpy as np
def bubbles(S, dur=1.0, n=8):
    SR = S['SR']; N = int(dur * SR); x = np.zeros(N); rng = S['rng']
    for k in range(n):
        t0 = int(rng.uniform(0, dur - 0.1) * SR); m = int(0.07 * SR); t = np.arange(m) / SR
        f = rng.uniform(500, 1400) * (1 + 3 * t)
        x[t0:t0 + m] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.025) * 0.5
    return x
def glasshit(S):
    SR = S['SR']; n = int(0.9 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 70 * t) * np.exp(-t / 0.12) * 1.0
    ring = sum(np.sin(2 * np.pi * f * t) * np.exp(-t / 0.35) for f in (2300, 3170, 4410)) * 0.12
    noise = S['rng'].standard_normal(n) * np.exp(-t / 0.02) * 0.6
    return body + ring + noise
def slide(S, dur=1.0):
    SR = S['SR']; n = int(dur * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * (1800 + 900 * t / dur) * t) * 0.15 + S['rng'].standard_normal(n) * 0.15
    return x * np.sin(np.pi * t / dur)
def events(A, S):
    w, p, th, sc, tk = S['whoosh'], S['pop'], S['thud'], S['scratch'], S['tick']
    ev = [(bubbles(S, 3.5, 14), 0.2, 0.5, 0), (th(), A['und1'] + 0.05, 0.4, 0)]
    ev += [(w(0.4), A['forscher'] - 0.2, 0.4, 0), (bubbles(S, 1.0, 6), A['forscher'] + 0.8, 0.5, 0)]
    ev += [(w(0.4), A['dazu'] - 0.2, 0.4, 0), (p(1100), A['lieb'], 0.5, 0)]
    ev += [(w(0.4), A['aber'] - 0.2, 0.4, 0), (tk(), A['glas1'], 0.6, 0)]
    ev += [(w(0.5), A['greift'] - 0.1, 0.5, 0)]
    for h in (A['knallt'] + 0.2, A['wieder1'] + 0.05, A['wieder2'] + 0.05): ev += [(glasshit(S), h, 0.9, 0), (bubbles(S, 0.6, 5), h + 0.05, 0.4, 0)]
    for k in range(5): ev.append((tk(), A['tagelang'] + 0.15 + k * 0.25, 0.35, 0))
    ev += [(th(), A['irgend'] + 0.9, 0.6, 0)]
    ev += [(w(0.4), A['dann'] - 0.2, 0.4, 0), (slide(S, 1.1), A['dann'] + 0.4, 0.6, 0)]
    ev += [(w(0.4), A['klein2'] - 0.2, 0.4, 0), (bubbles(S, 2.0, 10), A['klein2'] + 0.2, 0.5, 0)]
    ev += [(w(0.5, False), A['hecht3'] - 0.1, 0.4, 0), (th(), A['nie'] + 0.2, 0.7, 0)]
    ev += [(w(0.4), A['nicht'] - 0.2, 0.4, 0), (p(700), A['sondern'] + 0.4, 0.5, 0)]
    ev += [(sc(), A['dumm'], 0.7, 0)]
    for k in ('nein', 'pruef', 'herz', 'scheibe'): ev.append((w(0.4), A[k] - 0.2, 0.4, 0))
    ev += [(glasshit(S), A['nur'] + 0.3, 0.5, 0)]
    ev += [(p(1000), A['gegen'] - 0.1, 0.6, 0), (w(0.6), A['denn'] - 0.3, 0.4, 0), (bubbles(S, 2.5, 14), A['denn'] + 0.2, 0.5, 0), (p(900), A['einmal'], 0.5, 0)]
    return ev
DROPS = lambda A: [(A['dumm'] - 0.05, A['nein'] - 0.3)]
