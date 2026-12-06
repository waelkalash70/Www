import numpy as np
def peep(S, f=2600, dur=0.14):
    SR = S['SR']; n = int(dur * SR); t = np.arange(n) / SR; fr = f * (1 + 0.25 * np.sin(np.pi * t / dur))
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * t / dur) ** 2 * 0.35
def honk(S, dur=0.35):
    SR = S['SR']; n = int(dur * SR); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(330 - 60 * t / dur) / SR
    return sum(np.sin(k * ph) / k for k in range(1, 10)) * np.sin(np.pi * t / dur) ** 0.5 * 0.3
def crack(S):
    SR = S['SR']; n = int(0.08 * SR); return S['rng'].standard_normal(n) * np.exp(-np.arange(n) / (0.006 * SR)) * 0.7
def splash(S):
    SR = S['SR']; n = int(0.8 * SR); t = np.arange(n) / SR; x = S['rng'].standard_normal(n)
    return np.convolve(x, np.ones(20) / 20, 'same') * np.exp(-t / 0.25) * 1.2
def events(A, S):
    w, p, th, sc, b = S['whoosh'], S['pop'], S['thud'], S['scratch'], S['boing']
    ev = []
    for k in range(6): ev.append((peep(S, 2500 + 300 * (k % 2)), 0.5 + k * 0.62, 0.5, -0.2))
    ev.append((p(), 1.3, 0.4, 0))
    ev += [(w(0.8, False), A['oest'] - 0.3, 0.5, 0), (p(700), A['oest'] + 0.25, 0.5, 0), (w(0.4), A['forscher'] - 0.2, 0.4, 0)]
    for k in range(5): ev.append((crack(S), A['forscher'] + 1.6 + k * (A['kueken'] - A['forscher'] - 1.6) / 5, 0.7, 0.2))
    ev += [(crack(S), A['kueken'] - 0.05, 1.0, 0.2), (peep(S, 2900, 0.2), A['kueken'] + 0.95, 0.6, 0.2), (w(0.6), A['erste'] - 0.2, 0.4, 0)]
    for k in range(6): ev.append((p(900 + 120 * k), A['ihn'] + k * 0.06, 0.3, 0))
    ev += [(w(0.4), A['ab'] - 0.2, 0.4, 0), (p(1100), A['ab'] + 0.8, 0.6, 0), (peep(S), A['ab'] + 1.2, 0.5, 0)]
    for k in range(10): ev.append((peep(S, 2400 + 200 * (k % 3), 0.1), A['es'] + 0.2 + k * 0.45, 0.35, -0.2))
    ev += [(w(0.4), A['durchs'] - 0.2, 0.4, 0), (w(0.4), A['sogar'] - 0.2, 0.4, 0), (splash(S), A['sogar'] + 0.05, 0.8, 0)]
    ev += [(w(0.4), A['spaeter'] - 0.2, 0.4, 0), (honk(S), A['spaeter'] + 0.9, 0.7, -0.3), (honk(S), A['spaeter'] + 1.5, 0.5, -0.3)]
    for k, d in enumerate((0, 0.75, 1.6)): ev.append((p(800 + 200 * k), A['gross'] + d, 0.5, 0))
    ev += [(peep(S, 2200, 0.25), A['schaut'] + 0.3, 0.5, 0), (peep(S, 3000), A['laeuft2'] + 0.2, 0.5, 0), (peep(S, 3100), A['laeuft2'] + 0.5, 0.5, 0)]
    ev += [(w(0.4), A['praegung'] - 0.2, 0.4, 0), (th(), A['praegung'] + 0.55, 1.0, 0), (p(), A['was'], 0.4, 0)]
    ev += [(sc(), A['suess'] - 0.1, 0.7, 0)]
    ev += [(w(0.4), A['wenn1'] - 0.2, 0.4, 0), (th(), A['wenn1'] + 0.3, 0.5, -0.4), (th(), A['wenn1'] + 0.9, 0.5, 0.4), (w(0.4), A['wenn2'] - 0.2, 0.4, 0)]
    ev += [(p(500), A['nicht'], 0.6, 0), (p(1000), A['sondern'], 0.6, 0), (p(1000), A['wem'] - 0.1, 0.6, 0), (w(0.6), A['denn'] - 0.3, 0.4, 0)]
    ev += [(w(0.6), A['du'] - 0.1, 0.4, 0), (b(0.7, 200, 500), A['du'] + 0.3, 0.3, 0)]
    return ev
DROPS = lambda A: [(A['dumm'] - 0.05, A['e1'] - 0.3)]
