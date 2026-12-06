import numpy as np, wave, os, subprocess, sys
SR = 48000; DUR = 20.0; N = int(SR * DUR)
rng = np.random.default_rng(3)
t = np.arange(N) / SR

def fftconv(x, h):
    n = 1 << int(np.ceil(np.log2(len(x) + len(h))))
    y = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(h, n), n)
    return y[:len(x)]
def lp_fir(fc, taps=1025):
    n = np.arange(taps) - taps // 2
    h = np.sinc(2 * fc / SR * n) * np.hamming(taps); return h / h.sum()
def bp(x, f1, f2): return fftconv(x, lp_fir(f2)) - fftconv(x, lp_fir(f1))
def lp(x, fc): return fftconv(x, lp_fir(fc))
def env_ar(n, a, r):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    e *= np.exp(-np.arange(n) / (r * SR)); return e
def place(dst, sig, start, gain=1.0):
    i = int(start * SR)
    if i < 0: sig = sig[-i:]; i = 0
    j = min(len(dst), i + len(sig))
    if i < len(dst): dst[i:j] += sig[:j - i] * gain
smooth = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))
def ramp(a, b): return smooth((t - a) / (b - a))

L = np.zeros(N); R = np.zeros(N)
def addst(sig, pan=0.0, gain=1.0):
    global L, R
    L += sig * gain * np.sqrt((1 - pan) / 2); R += sig * gain * np.sqrt((1 + pan) / 2)

# ---------- Stadt-Atmo ----------
brown = np.cumsum(rng.standard_normal(N)); brown -= lp(brown, 2); brown /= np.abs(brown).max()
amb = lp(brown, 900) * 0.5 + bp(rng.standard_normal(N), 200, 3000) * 0.03
amb /= np.abs(amb).max()
duck = (1 - 0.65 * ramp(9.5, 11.0) + 0.45 * ramp(16.55, 16.75)) * ramp(1.28, 1.36)
addst(amb * duck, -0.2, 0.11); addst(np.roll(amb, 9000) * duck, 0.2, 0.11)
# vorbeifahrende Autos
for (tc, pan, g) in [(3.0, -0.6, 0.12), (6.2, 0.5, 0.08), (18.2, -0.5, 0.06)]:
    n = int(3.5 * SR); x = bp(rng.standard_normal(n), 80, 1800)
    e = np.exp(-((np.arange(n) / SR - 1.75) / 0.6) ** 2); place(L, x * e, tc - 1.75, g * 0.7); place(R, x * e, tc - 1.75, g * 0.7)
# Vögel
for k in range(9):
    st = [1.6, 2.4, 3.3, 4.1, 5.6, 7.2, 16.9, 17.25, 18.1][k] + rng.random() * 0.1
    n = int(0.09 * SR); tt = np.arange(n) / SR; f = 3800 + 1400 * np.sin(tt * 60)
    ch = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / tt[-1]) ** 2
    place(L if k % 2 else R, ch, st, 0.025)

# ---------- Schritte ----------
def walk_dist(T, stop, v=1.25):
    a = stop - 0.45
    if T < a: return v * T
    if T < stop: u = T - a; return v * (a + u - u * u / (2 * 0.45))
    return v * (a + 0.225)
def steps(stop, off):
    out = []; last = -1
    for T in np.arange(0, stop + 0.2, 0.002):
        k = int((walk_dist(T, stop) + off) / 0.675)
        if k != last and T > 0.05: out.append(T)
        last = k
    return out
for st, pan, off in [(8.95, -0.15, 0.0), (9.25, 0.2, 0.3)]:
    for T in [x for x in steps(st, off) if x > 1.32] + [19.3 + off * 0.5 + 0.54 * j for j in range(2)]:
        n = int(0.12 * SR); x = bp(rng.standard_normal(n), 300, 4000) * env_ar(n, 0.002, 0.025)
        th = np.sin(2 * np.pi * 90 * np.arange(n) / SR) * env_ar(n, 0.001, 0.03)
        place(L, (x * 0.8 + th * 0.5) * np.sqrt((1 - pan) / 2), T, 0.2); place(R, (x * 0.8 + th * 0.5) * np.sqrt((1 + pan) / 2), T, 0.2)

# ---------- Hintergrund-Gemurmel ----------
def babble(seconds, seed):
    r = np.random.default_rng(seed); n = int(seconds * SR); out = np.zeros(n)
    src = rng.standard_normal(n)
    pos = 0
    while pos < n:
        ln = int(SR * (0.08 + r.random() * 0.17)); f0 = 110 + r.random() * 120
        tt = np.arange(ln) / SR
        voiced = sum(np.sin(2 * np.pi * f0 * h * tt) / h for h in range(1, 12))
        e = np.abs(np.sin(np.pi * tt / tt[-1])) ** 1.5
        if pos + ln < n: out[pos:pos + ln] += voiced * e * (0.4 + r.random() * 0.6)
        pos += ln + int(SR * r.random() * 0.12) + (int(SR * 0.5) if r.random() < 0.12 else 0)
    return bp(out + src * 0.02, 250, 2600)
bab = babble(DUR, 11) + 0.8 * np.roll(babble(DUR, 12), 5000) + 0.6 * np.roll(babble(DUR, 13), 13000)
bab /= np.abs(bab).max()
babg = ramp(1.3, 1.4) * (1 - ramp(8.8, 9.6)) * 0.05 + ramp(10.7, 11.2) * (1 - ramp(15.0, 16.55)) * 0.07   # verstummt, dann aufgeregtes Rufen
addst(lp(bab, 2200) * babg, 0.3)
# Passanten-Reaktionen: kurze aufgeregte Ausrufe (stimmhafte Silben)
for (st, f0, pan) in [(10.3, 260, -0.5), (10.75, 190, 0.6), (11.2, 230, -0.2), (11.9, 300, 0.4), (12.9, 210, -0.6)]:
    n = int(0.45 * SR); tt = np.arange(n) / SR
    f = f0 * (1 + 0.35 * np.sin(np.pi * tt / tt[-1]))
    ph = 2 * np.pi * np.cumsum(f) / SR
    v = sum(np.sin(ph * h) / h ** 1.2 for h in range(1, 14)) * np.abs(np.sin(np.pi * tt / tt[-1])) ** 0.8
    v = bp(v, 300, 3200)
    place(L, v * np.sqrt((1 - pan) / 2), st, 0.05); place(R, v * np.sqrt((1 + pan) / 2), st, 0.05)

# ---------- Kampfjets (physikalisch: Laufzeit + Doppler) ----------
c = 343.0; TC = 11.0; VJ = 125.0
FORM = [(0, 0, 0), (-16, -1.5, -13), (16, 1.0, -15)]
LIS = np.array([6.45, 1.7, -10.9])
def jet_pos(Te, f):
    dt = Te - TC; climb = np.maximum(0, dt - 0.3)
    x = -12 + dt * 0.8 + f[0]; y = 82 + climb * climb * 1.3 + f[1]; z = -7.3 - VJ * dt - f[2] - 3.6
    return np.stack([x, y + 0 * dt, z], -1)
# Quellsignal in Emissionszeit
TE0, TE1 = -6.0, 21.0
ne = int((TE1 - TE0) * SR); te_grid = TE0 + np.arange(ne) / SR
wn = rng.standard_normal(ne)
roar = lp(wn, 6000) * 0.6 + bp(wn, 30, 400) * 2.2
crackle = bp(rng.standard_normal(ne), 800, 5000) * (rng.random(ne) < 0.002) * 6
whine_f = 2400 * (1 + 0.01 * np.sin(te_grid * 3))
whine = (np.sin(2 * np.pi * np.cumsum(whine_f) / SR) * 0.10 + np.sin(4 * np.pi * np.cumsum(whine_f) / SR) * 0.04)
src = roar + whine + lp(crackle, 6000) * 0.4
jetL = np.zeros(N); jetR = np.zeros(N)
for i, f in enumerate(FORM):
    # Emissionszeit für jede Empfangszeit lösen (Fixpunkt-Iteration)
    te = t.copy() - 0.5
    for _ in range(8):
        d = np.linalg.norm(jet_pos(te, f) - LIS, axis=1); te = t - d / c
    d = np.linalg.norm(jet_pos(te, f) - LIS, axis=1)
    sig = np.interp(te, te_grid, np.roll(src, i * 7919))
    g = 85.0 / d
    # Luftdämpfung: Höhen fallen mit der Entfernung ab
    far = np.clip((d - 120) / 600, 0, 1)
    sig = sig * (1 - far) + lp(sig, 900) * far
    p = jet_pos(te, f)
    pan = np.clip((p[:, 0] - LIS[0]) / (np.abs(p[:, 0] - LIS[0]) + 40), -0.8, 0.8)
    jetL += sig * g * np.sqrt((1 - pan) / 2); jetR += sig * g * np.sqrt((1 + pan) / 2)
h0 = int(10.75 * SR); hn = int(1.3 * SR); hf = np.ones(hn); hf[-int(0.03 * SR):] = np.linspace(1, 0, int(0.03 * SR)); hf[:int(0.04*SR)] = np.linspace(0, 1, int(0.04*SR))
hookL = jetL[h0:h0 + hn] * hf; hookR = jetR[h0:h0 + hn] * hf
onset = ramp(8.6, 9.4)
jetL *= onset; jetR *= onset
jetL[:hn] += hookL; jetR[:hn] += hookR
# Echo zwischen den Häuserwänden
for dly, gg in [(0.031, 0.35), (0.057, 0.28), (0.093, 0.2), (0.15, 0.12)]:
    k = int(dly * SR); jetL[k:] += jetR[:-k] * gg * 0.5; jetR[k:] += jetL[:-k] * gg * 0.5
jm = max(np.abs(jetL).max(), np.abs(jetR).max())
L += jetL / jm * 0.95; R += jetR / jm * 0.95

# ---------- Musik ab Sekunde 5 ----------
mus = np.zeros(N)
def saw(f, n): ph = np.cumsum(np.full(n, f)) / SR; return 2 * (ph % 1) - 1
# Drone (D)
dr = np.zeros(N)
for fr, gg in [(36.71, 0.5), (73.42, 0.35), (110.0, 0.15), (77.78, 0.12)]:
    dr += saw(fr, N) * gg
dr = lp(dr, 380) * ramp(8.6, 9.8) * (1 - ramp(16.5, 16.56))
mus += dr * 0.5
# Ostinato 16tel, 130 BPM
bpm = 130; s16 = 60 / bpm / 4
notes = [146.83, 146.83, 155.56, 146.83, 174.61, 146.83, 155.56, 130.81]
T0 = 8.75; k = 0
while T0 + k * s16 < 16.5:
    st = T0 + k * s16; f = notes[k % 8] * (2 if st > 13.2 else 1)
    n = int(s16 * SR * 0.9); x = lp(saw(f, n) + 0.5 * saw(f * 1.005, n), 1800 + 1200 * (st > 9)) * env_ar(n, 0.004, 0.07)
    gain = 0.05 + 0.1 * smooth((st - 8.75) / 2.5) + 0.06 * (st > 13.2)
    place(mus, x, st, gain); k += 1
# Riser vor den Jets
n = int(2.0 * SR); tt = np.arange(n) / SR
rs = bp(rng.standard_normal(n), 1500, 7000) * (tt / tt[-1]) ** 2
place(mus, rs, 8.9, 0.25)
# Hits / Toms
def boom(f0=48, dur=1.6):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = f0 * (1 + 1.5 * np.exp(-tt * 18))
    b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.2)
    b += lp(rng.standard_normal(n), 3000) * np.exp(-tt * 9) * 0.35
    return b
hb = boom(dur=1.3); hb[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR)); place(mus, hb, 0.0, 1.0)
for st, g in [(10.9, 0.95), (13.2, 1.0)]: place(mus, boom(dur=1.6), st, g)
for st in np.arange(10.9, 13.2, 60 / bpm): place(mus, boom(70, 0.5), st, 0.25)
for st in np.arange(13.2, 16.5, 60 / bpm / 2): place(mus, boom(80, 0.35), st, 0.22)
mus[int(16.55 * SR):] = 0   # harte Stille
# komischer Abgang: zwei Pizzicato-Töne
def pluck(f, dur=0.5):
    n = int(dur * SR); tt = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * h * tt) * np.exp(-tt * (6 + 3 * h)) / h for h in range(1, 6))
place(mus, pluck(98.0), 19.0, 0.9); place(mus, pluck(73.4, 0.7), 19.38, 1.0)
addst(mus, 0.0, 0.55)

# Ende: harter Schnitt nach dem letzten Hit
tail = 1 - ramp(19.84, 19.87)
L *= tail; R *= tail
mx = max(np.abs(L).max(), np.abs(R).max()); L = np.tanh(L / mx * 1.25) * 0.92; R = np.tanh(R / mx * 1.25) * 0.92
with wave.open('soundtrack.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.stack([L, R], 1) * 32767).astype(np.int16).tobytes())
print('ok')
