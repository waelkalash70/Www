import numpy as np
def trumpet(S, dur=1.1, f=330):
    SR = S['SR']; n = int(dur * SR); t = np.arange(n) / SR
    fm = f * (1 + 0.25 * np.sin(2 * np.pi * 5 * t)) * (1 + 0.3 * t / dur)
    ph = 2 * np.pi * np.cumsum(fm) / SR
    x = sum(np.sin(k * ph) / k for k in range(1, 9)) * np.minimum(1, t / 0.08) * np.minimum(1, (dur - t) / 0.2)
    return x * 0.35
def creak(S, dur=0.8):
    SR = S['SR']; n = int(dur * SR); t = np.arange(n) / SR
    imp = (np.sin(2 * np.pi * 38 * t) > 0.97).astype(float) * S['rng'].random(n)
    return np.convolve(imp, np.exp(-np.arange(400) / 60) * np.sin(np.arange(400) * 0.3), 'same') * 0.6
def events(A, S):
    b, w, p, th, sc, tk = S['boing'], S['whoosh'], S['pop'], S['thud'], S['scratch'], S['tick']
    ev = []
    ev += [(th(), 0.2, 0.8, 0), (th(), 0.75, 0.6, 0), (p(), 1.0, 0.6, 0)]
    ev += [(w(0.4), A['baum'] - 0.2, 0.4, 0), (creak(S, 1.2), A['baum'] + 0.6, 0.5, 0.2), (th(), A['baum'] + 0.4 + 0.55 * (A['seil'] - A['baum'] - 0.6), 1.0, 0.2), (trumpet(S), A['baum'] + 1.4, 0.6, 0.1)]
    ev += [(w(0.6), A['seil'], 0.4, 0), (p(1300), A['seil'] + 1.4, 0.5, 0)]
    ev += [(w(0.9, False), A['klein'] - 0.3, 0.5, 0)]
    for k in range(8): ev.append((creak(S, 0.5), A['gezogen'] + k * 0.55, 0.35, 0.2))
    ev += [(p(500), A['pflock'] + 0.6, 0.6, 0), (trumpet(S, 0.8, 520), A['bis'] + 0.1, 0.35, 0)]
    ev += [(w(0.6), A['jahre'] - 0.2, 0.5, 0)]
    ev += [(th(), A['ruck'] + 0.2, 1.0, 0), (w(0.7), A['ruck'] + 0.25, 0.5, 0.3), (sc(), A['aber2'] - 0.05, 0.6, 0)]
    ev += [(p(800), A['nicht'], 0.6, 0), (w(0.5), A['erinnerung'] - 0.1, 0.35, 0)]
    ev += [(sc(), A['dumm'] - 0.1, 0.7, 0)]
    ev += [(w(0.4), A['mit12'] - 0.2, 0.4, 0), (th(), A['mit12'] + 0.8, 0.8, 0), (w(0.4), A['mit16'] - 0.2, 0.4, 0)]
    ev += [(w(0.4), A['heute'] - 0.2, 0.4, 0), (p(700), A['heute'] + 1.5, 0.5, 0), (p(900), A['heute'] + 2.1, 0.5, 0), (p(1100), A['dasselbe'], 0.5, 0), (b(0.6, 200, 600), A['nur'], 0.5, 0)]
    ev += [(p(1000), A['welches'] - 0.1, 0.6, 0), (w(0.6), A['denn'] - 0.3, 0.4, 0), (trumpet(S, 1.4, 260), A['denn'] + 2.0, 0.25, 0)]
    return ev
DROPS = lambda A: [(A['dumm'] - 0.05, A['e1'] - 0.3)]
