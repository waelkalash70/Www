import numpy as np, wave, json
TM = json.load(open('timing.json')); EV = TM['ev']; ST = {int(k): v for k, v in TM['start'].items()}; SPK = {int(k): v for k, v in TM['spk'].items()}
SR = 48000; DUR = EV['END']; N = int(SR * DUR); t = np.arange(N) / SR
rng = np.random.default_rng(11)
def fftconv(x, h):
    n = 1 << int(np.ceil(np.log2(len(x) + len(h)))); return np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(h, n), n)[:len(x)]
def lp_fir(fc, taps=1025):
    n = np.arange(taps) - taps // 2; h = np.sinc(2 * fc / SR * n) * np.hamming(taps); return h / h.sum()
def lp(x, fc): return fftconv(x, lp_fir(fc))
def bp(x, f1, f2): return lp(x, f2) - lp(x, f1)
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def ramp(a, b): return sm((t - a) / (b - a))
def env(n, a, r): e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na); return e * np.exp(-np.arange(n) / (r * SR))
L = np.zeros(N); R = np.zeros(N)
def put(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i < 0: sig = sig[-i:]; i = 0
    if i >= N: return
    j = min(N, i + len(sig)); L[i:j] += sig[:j - i] * gain * np.sqrt((1 - pan) / 2); R[i:j] += sig[:j - i] * gain * np.sqrt((1 + pan) / 2)
def tone(f, dur, decay, harm=((1, 1),)):
    n = int(dur * SR); tt = np.arange(n) / SR; return sum(a * np.sin(2 * np.pi * f * h * tt) for h, a in harm) * np.exp(-tt / decay)
def LSs(n): return ST[n]
# Geschwindigkeit wie im JS
SPEED = [[0, 1.15], [EV['ALERT'] - 0.4, 0], [EV['WALK2'], 1.25], [EV['TURNBUS'], 0], [EV['RUN'], 5.0], [EV['RUNEND'] - 0.3, 0], [EV['WALK3'], 2.1], [EV['SIREN2'], 0.9], [EV['RUN2'], 4.6], [EV['ARRIVE'] - 0.2, 0]]
def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def vAt(T):
    v = 0
    for i, (t0, v1) in enumerate(SPEED):
        v0 = SPEED[i - 1][1] if i else 0
        if T >= t0: v = v0 + (v1 - v0) * ease((T - t0) / 0.6)
    return v
# ---------- Stadt-Atmo ----------
amb = lp(np.cumsum(rng.standard_normal(N)) * 0.003, 500); amb -= lp(amb, 4); amb /= np.abs(amb).max()
put(amb, 0, 0.09, -0.2); put(amb[::-1], 0, 0.09, 0.2)
for k in range(10):  # vorbeifahrende Autos
    c = 3 + k * 12.5 + rng.random() * 5; n = int(4 * SR); x = bp(rng.standard_normal(n), 80, 1500) * np.exp(-((np.arange(n) / SR - 2) / 0.9) ** 2)
    put(x, c - 2, 0.06, -0.6 + 1.2 * rng.random())
for k in range(18):  # Vögel
    c = rng.random() * 22; n = int(0.25 * SR); tt = np.arange(n) / SR; f = 3200 + 900 * np.sin(2 * np.pi * 14 * tt)
    put(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / 0.25) ** 2, c, 0.012, rng.random() * 2 - 1)
# ---------- Sirene ----------
def siren(dur, period=8.0, base=330, top=470, start_up=True):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = base + (top - base) * (0.5 - 0.5 * np.cos(2 * np.pi * tt / period))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sign(np.sin(ph)) * 0.35 + np.sin(ph) * 0.6 + 0.25 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
    s = lp(s, 2500) * np.minimum(1, tt / 2.0)
    rev = fftconv(s, rng.standard_normal(int(1.2 * SR)) * np.exp(-np.arange(int(1.2 * SR)) / (0.35 * SR))) * 0.02
    return s + rev
s1 = siren(EV['SIRENSTOP'] - EV['SIREN1'] + 0.05); s1[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))
put(s1, EV['SIREN1'], 0.22, -0.35)
put(np.sin(np.linspace(0, 1, int(1.0 * SR)) * 0) + bp(rng.standard_normal(int(1.0 * SR)), 200, 900) * np.exp(-np.arange(int(1.0 * SR)) / (0.3 * SR)), EV['SIRENSTOP'], 0.05, -0.35)  # Nachhall-Ende
s2 = siren(EV['ARRIVE'] - EV['SIREN2'] + 0.05, period=2.2, base=360, top=520); s2[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))
put(s2, EV['SIREN2'], 0.24, -0.3)
# ---------- Handys ----------
def vibrate(n_b=2):
    out = np.zeros(int((n_b * 0.42 + 0.4) * SR))
    for k in range(n_b):
        n = int(0.3 * SR); tt = np.arange(n) / SR
        b = (np.sign(np.sin(2 * np.pi * 172 * tt)) * 0.5 + bp(rng.standard_normal(n), 150, 900) * 0.8) * np.minimum(1, np.minimum(tt / 0.01, (tt[-1] - tt) / 0.02))
        i = int(k * 0.42 * SR); out[i:i + n] += b
    return lp(out, 2500)
def alarmtone(dur=3.0):  # schriller Warnton
    n = int(dur * SR); tt = np.arange(n) / SR; f = np.where((tt * 4) % 1 < 0.5, 853, 960)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5; return lp(s, 5000) * np.minimum(1, tt / 0.02) * np.minimum(1, (dur - tt) / 0.1)
for k in range(9):  # alle Handys gleichzeitig
    d = EV['SIREN1'] + 0.6 + rng.random() * 0.35; pan = rng.random() * 2 - 1
    put(alarmtone(2.4), d, 0.035, pan); put(vibrate(), d, 0.05, pan)
put(alarmtone(2.6), EV['ALERT'] - 0.1, 0.09, 0.1); put(vibrate(3), EV['ALERT'] - 0.1, 0.25, 0.1)
for k in range(8):
    d = EV['SIREN2'] + 0.5 + rng.random() * 0.4; pan = rng.random() * 2 - 1; put(alarmtone(2.0), d, 0.04, pan); put(vibrate(), d, 0.06, pan)
def stinger():
    n = int(2.2 * SR); tt = np.arange(n) / SR; f = 55 * (1 + 1.2 * np.exp(-tt * 14))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 1.8) + lp(rng.standard_normal(n), 2500) * np.exp(-tt * 10) * 0.4
def whoosh(dur=0.6):
    n = int(dur * SR); tt = np.arange(n) / SR; return bp(rng.standard_normal(n), 400, 4000) * np.sin(np.pi * tt / dur) ** 2
for k in ['R1', 'R2', 'R3', 'R4', 'R5']:
    put(vibrate(), EV[k], 0.3, 0.1); put(stinger(), EV[k], 0.5); put(whoosh(0.5), EV[k] - 0.35, 0.14)
put(stinger(), EV['ALERT'], 0.7)
# Klingelton + Anruf
ring = np.zeros(int(1.6 * SR))
for k, f in enumerate([1318, 1568, 1760, 1568]): tn = tone(f, 0.2, 0.15, ((1, 1), (2, 0.3))); i = int(k * 0.14 * SR); ring[i:i + len(tn)] += tn
put(ring, EV['RING'], 0.12, 0.1); put(vibrate(), EV['RING'], 0.25, 0.1)
for k in range(3): put(tone(425, 0.18, 1.0), EV['DROP'] + 0.15 + k * 0.3, 0.06, 0.1)  # besetzt-Tuten
# ---------- Schritte + Atem ----------
dt = 1 / 200; d = 0.0; last = 0.0; T = 0.0
while T < DUR:
    v = vAt(T); d += v * dt; T += dt
    step = 0.72 if v < 2.5 else 1.5
    if d - last >= step:
        last = d; run = v > 2.5; n = int(0.14 * SR)
        x = bp(rng.standard_normal(n), 250 if run else 400, 4500) * env(n, 0.002, 0.03 if run else 0.016) + np.sin(2 * np.pi * 75 * np.arange(n) / SR) * env(n, 0.001, 0.03) * (0.9 if run else 0.3)
        put(x, T, 0.1 if run else 0.05, 0.15 * (1 if int(d / step) % 2 else -1))
        put(x, T + 0.09, 0.07 if run else 0.035, -0.4)  # Mohamed
for a, b in [(EV['RUN'] + 0.5, EV['CALL'] + 1.0), (EV['RUN2'] + 0.4, EV['ARRIVE'] + 3.0)]:
    for k, s in enumerate(np.arange(a, b, 0.62)):
        n = int(0.38 * SR); tt = np.arange(n) / SR; x = bp(rng.standard_normal(n), 500, 3000) * np.sin(np.pi * tt / 0.38) ** 2
        g = 0.07 * (1 - 0.6 * (s - a) / (b - a)); put(x, s, g, 0)
# ---------- Musik ----------
mus = np.zeros(N)
def saw(f, n): tt = np.arange(n) / SR; ph = np.cumsum(np.full(n, f)) / SR; return 2 * (ph % 1) - 1
dr = lp(saw(55, N) * 0.5 + saw(58.27, N) * 0.35 + saw(82.4, N) * 0.2, 400)
drg = ramp(EV['SIRENSTOP'] + 0.5, EV['SIRENSTOP'] + 6) * 0.5 + ramp(EV['TURNBUS'], EV['RUN']) * 0.3 - ramp(EV['RUNEND'], EV['RUNEND'] + 1) * 0.3 + ramp(EV['DROP'], EV['R3']) * 0.4
drg *= 1 - 0.7 * (ramp(EV['ARRIVE'] - 0.2, EV['ARRIVE']) - ramp(EV['ARRIVE'] + 1.5, EV['ARRIVE'] + 4))
mus += dr * np.clip(drg, 0, 1) * 0.5
def pulse_track(a, b, bpm):
    n = int((b - a) * SR); out = np.zeros(n)
    for k, st in enumerate(np.arange(0, b - a, 60 / bpm / 2)):
        i = int(st * SR); m = int(0.12 * SR); seg = saw(110 if k % 8 < 6 else 116.5, m) * env(m, 0.003, 0.05); out[i:i + m] += seg[:max(0, min(m, n - i))]
    return lp(out, 1600)
p = pulse_track(EV['RUN'] - 0.3, EV['RUNEND'] + 0.5, 150); mus[int((EV['RUN'] - 0.3) * SR):int((EV['RUN'] - 0.3) * SR) + len(p)] += p * 0.3
p = pulse_track(EV['WALK3'], EV['ARRIVE'], 140); mus[int(EV['WALK3'] * SR):int(EV['WALK3'] * SR) + len(p)] += p * 0.3
for st in np.arange(EV['ARRIVE'] + 1.0, EV['R5'], 60 / 72):  # Herzschlag
    g = 0.4 + 0.6 * (st - EV['ARRIVE']) / (EV['R5'] - EV['ARRIVE'])
    put(stinger()[:int(0.35 * SR)] * env(int(0.35 * SR), 0.002, 0.08), st, 0.25 * g); put(stinger()[:int(0.3 * SR)] * env(int(0.3 * SR), 0.002, 0.07), st + 0.22, 0.17 * g)
put(stinger(), EV['ARRIVE'] - 0.4, 0.9); put(whoosh(1.0), EV['ARRIVE'] - 1.2, 0.2)
put(stinger(), ST[31] + 3.0, 1.0)   # „…Papa.“
put(stinger(), EV['VOTE'], 0.9)
for k, st in enumerate(np.arange(EV['VOTE'] + 0.4, DUR, 0.5)): put(tone(2400 if k % 2 else 1800, 0.05, 0.012), st, 0.12)
mus[int(EV['VOTE'] * SR):] += lp(saw(55, N - int(EV['VOTE'] * SR)), 300) * 0.15
L += mus; R += mus
# ---------- Stimmen ----------
def rd(n):
    w = wave.open('vo/%02d.wav' % n); return np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0
ir = rng.standard_normal(int(0.4 * SR)) * np.exp(-np.arange(int(0.4 * SR)) / (0.06 * SR)); ir[0] = 0
VL = np.zeros(N); VR = np.zeros(N)
for n, st in ST.items():
    x = rd(n); x = x / (np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2)) + 1e-9) * 0.16; k = SPK[n]
    g = {'A': 1.1, 'M': 1.0, 'X': 0.95, 'W': 0.85, 'P': 0.9}[k]; pan = {'A': 0, 'M': -0.25, 'X': 0.05, 'W': 0.3, 'P': 0.1}[k]
    wet = 0.05 if k == 'A' else 0.08
    if k == 'P': x = bp(x, 320, 3400) * 1.6; wet = 0.0
    if n == 13: x = lp(x, 3500); wet = 0.3; g = 0.75
    if n == 22: wet = 0.18
    y = (x + fftconv(x, ir) * wet) * g; a = int(st * SR); b = min(N, a + len(y))
    VL[a:b] += y[:b - a] * np.sqrt((1 - pan) / 2) * 1.41; VR[a:b] += y[:b - a] * np.sqrt((1 + pan) / 2) * 1.41
venv = lp(np.abs(VL + VR), 6); venv = np.clip(venv / (np.percentile(venv[venv > 1e-4], 60) + 1e-9), 0, 1)
duck = 1 - 0.45 * venv
mx0 = max(np.abs(L).max(), np.abs(R).max()); L = L / mx0 * 0.8 * duck; R = R / mx0 * 0.8 * duck
L += VL; R += VR
tail = 1 - ramp(DUR - 0.15, DUR); L *= tail; R *= tail
mx = max(np.abs(L).max(), np.abs(R).max()); L = np.tanh(L / mx * 1.6) * 0.92; R = np.tanh(R / mx * 1.6) * 0.92
with wave.open('wsound.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([L, R], 1) * 32767).astype(np.int16).tobytes())
print('ok', DUR)
