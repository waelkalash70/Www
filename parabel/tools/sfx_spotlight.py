import numpy as np
def clunk(S):
    SR = S['SR']; n = int(0.5 * SR); t = np.arange(n) / SR
    return (S['rng'].standard_normal(n) * np.exp(-t / 0.015) * 0.8 + np.sin(2 * np.pi * 70 * t) * np.exp(-t / 0.12) * 0.9)
def ding(S, f=1320):
    SR = S['SR']; n = int(1.2 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t / (0.6 / r)) / r for r in (1, 2.01, 3.03)) * 0.35
def buzz(S):
    SR = S['SR']; n = int(0.4 * SR); t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * 110 * t)) * np.exp(-t / 0.2) * 0.25
def events(A, S):
    w, p, th = S['whoosh'], S['pop'], S['thud']
    ev = [(clunk(S), 0.0, 0.9, 0), (th(), 0.05, 0.6, 0)]
    ev += [(ding(S), A['bewiesen'], 0.6, 0), (w(0.4), A['forscher'] - 0.2, 0.4, 0), (p(700), A['peinl'], 0.5, 0)]
    ev += [(w(0.5, False), A['sie'] - 0.2, 0.4, 0), (buzz(S), A['haelfte'], 0.7, 0)]
    ev += [(w(0.4), A['in1'] - 0.2, 0.4, 0), (ding(S, 990), A['jeder'], 0.6, 0)]
    ev += [(clunk(S), A['spot'] - 0.05, 0.8, 0), (w(0.5, False), A['dein'] - 0.25, 0.4, 0), (p(500), A['moment'], 0.5, 0)]
    ev += [(w(0.6), A['die2'] - 0.25, 0.4, 0), (ding(S, 1100), A['vergessen'], 0.5, 0), (p(1000), A['was'] - 0.05, 0.6, 0)]
    return ev
DROPS = lambda A: [(A['spot'] - 0.05, A['dein'] - 0.1)]
