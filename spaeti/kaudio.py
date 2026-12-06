import numpy as np, wave
SR = 48000; DUR = 61.0; N = int(SR * DUR)
rng = np.random.default_rng(5)
t = np.arange(N) / SR

def fftconv(x, h):
    n = 1 << int(np.ceil(np.log2(len(x) + len(h))))
    return np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(h, n), n)[:len(x)]
def lp_fir(fc, taps=1025):
    n = np.arange(taps) - taps // 2; h = np.sinc(2 * fc / SR * n) * np.hamming(taps); return h / h.sum()
def lp(x, fc): return fftconv(x, lp_fir(fc))
def bp(x, f1, f2): return lp(x, f2) - lp(x, f1)
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def ramp(a, b): return sm((t - a) / (b - a))
def env(n, a, r):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na); return e * np.exp(-np.arange(n) / (r * SR))
L = np.zeros(N); Rr = np.zeros(N)
def put(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i < 0: sig = sig[-i:]; i = 0
    j = min(N, i + len(sig))
    if i >= N: return
    L[i:j] += sig[:j - i] * gain * np.sqrt((1 - pan) / 2); Rr[i:j] += sig[:j - i] * gain * np.sqrt((1 + pan) / 2)
def tone(f, dur, decay, harm=((1, 1),)):
    n = int(dur * SR); tt = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * h * tt) for h, a in harm) * np.exp(-tt / decay)

# ---------- Raumklang ----------
hum = 0.5 * np.sin(2 * np.pi * 50 * t) + 0.35 * np.sin(2 * np.pi * 100 * t) + 0.12 * np.sin(2 * np.pi * 150 * t)
hum *= 1 + 0.1 * np.sin(2 * np.pi * 0.3 * t)
buzz = bp(rng.standard_normal(N), 110, 130) * 3 + 0.05 * np.sign(np.sin(2 * np.pi * 120 * t)) * 0.3
street = lp(np.cumsum(rng.standard_normal(N)) * 0.002, 400); street -= lp(street, 3)
roomGain = 1 - 0.5 * ramp(46.8, 47.0) + 0.5 * ramp(48.6, 49.0)
put(hum * roomGain, 0, 0.035); put(lp(buzz, 3000) * roomGain, 0, 0.02, 0.2); put(street / (np.abs(street).max() + 1e-9) * roomGain, 0, 0.05, -0.3)
for tc in [6.0, 24.5, 37.0, 44.5]:
    n = int(4 * SR); x = bp(rng.standard_normal(n), 60, 900); e = np.exp(-((np.arange(n) / SR - 2) / 0.8) ** 2)
    put(x * e, tc - 2, 0.05, -0.4)

# ---------- Handy ----------
def vibrate(n_bursts=2):
    out = np.zeros(int(1.0 * SR))
    for k in range(n_bursts):
        n = int(0.3 * SR); tt = np.arange(n) / SR
        b = (np.sign(np.sin(2 * np.pi * 172 * tt)) * 0.5 + bp(rng.standard_normal(n), 150, 900) * 0.8) * np.minimum(1, np.minimum(tt / 0.01, (tt[-1] - tt) / 0.02))
        i = int(k * 0.42 * SR); out[i:i + n] += b
    return lp(out, 2500)
def stinger():
    n = int(2.2 * SR); tt = np.arange(n) / SR
    f = 55 * (1 + 1.2 * np.exp(-tt * 14)); hit = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 1.8)
    hit += lp(rng.standard_normal(n), 2500) * np.exp(-tt * 10) * 0.4
    return hit
def whoosh(dur=0.7, up=True):
    n = int(dur * SR); tt = np.arange(n) / SR; x = rng.standard_normal(n)
    e = np.sin(np.pi * tt / dur) ** 2
    return bp(x, 400, 4000) * e
for st in [0.15, 22.4, 42.4]:
    put(vibrate(), st, 0.35, 0.1); put(stinger(), st, 0.55); put(whoosh(0.5), st - 0.35, 0.15)
put(vibrate(), 50.8, 0.18, 0.6)

# ---------- Türglocke ----------
def bell():
    out = np.zeros(int(1.6 * SR))
    for k, d in enumerate([0, 0.09, 0.2]):
        b = tone(1318, 1.3, 0.35, ((1, 1), (2.76, 0.4), (5.4, 0.15))) + tone(1975, 1.3, 0.25, ((1, 0.6),))
        i = int(d * SR); out[i:i + len(b)] += b * (1 - 0.25 * k)
    return out
for st in [8.75, 15.45, 28.65]: put(bell(), st, 0.12, 0.35)

# ---------- Schritte ----------
def step(heavy=False):
    n = int(0.14 * SR); x = bp(rng.standard_normal(n), 200 if heavy else 500, 3500 if heavy else 6000) * env(n, 0.002, 0.02 if heavy else 0.012)
    th = np.sin(2 * np.pi * (70 if heavy else 110) * np.arange(n) / SR) * env(n, 0.001, 0.03)
    return x * 0.8 + th * (0.8 if heavy else 0.3)
for a, b, dt, pan in [(9.0, 11.4, 0.48, 0.3), (14.3, 16.2, 0.48, 0.3)]:
    for st in np.arange(a, b, dt): put(step(), st, 0.09, pan)
for st in np.arange(28.8, 33.2, 0.68): put(step(True), st, 0.16 * (0.5 + 0.5 * (st - 28.8) / 4.4), 0.1)

# ---------- Kleinkram ----------
put(lp(rng.standard_normal(int(0.08 * SR)), 1500) * env(int(0.08 * SR), 0.001, 0.02), 11.45, 0.25, 0.1)   # Dose auf Theke
put(np.concatenate([tone(1050, 0.12, 0.2), np.zeros(int(0.06 * SR)), tone(1050, 0.12, 0.2)]), 14.95, 0.07, 0.05)  # Kartenterminal
for st in [5.2, 6.6, 8.0]:  # Chips
    n = int(0.35 * SR); x = bp(rng.standard_normal(n), 1500, 9000) * (rng.random(n) < 0.08) * np.exp(-np.arange(n) / (0.12 * SR))
    put(x, st, 0.25, 0.5)
for st in [26.9, 27.4, 27.9, 28.3]: put(bp(rng.standard_normal(int(0.04 * SR)), 800, 5000) * env(int(0.04 * SR), 0.001, 0.01), st, 0.12)
put(whoosh(0.6), 41.25, 0.2); put(whoosh(0.5), 42.15, 0.15)
put(whoosh(1.0), 19.9, 0.12)

# ---------- Musik ----------
mus = np.zeros(N)
def saw(f, n, vib=0.0, vr=5.0):
    tt = np.arange(n) / SR; ph = np.cumsum(f * (1 + vib * np.sin(2 * np.pi * vr * tt))) / SR; return 2 * (ph % 1) - 1
# ruhiges Pad (Anfang)
pad = sum(np.sin(2 * np.pi * f * t) * g for f, g in [(110, 0.4), (164.8, 0.25), (220, 0.15), (261.6, 0.12)])
pad = lp(pad, 900) * ramp(1.0, 4.0) * (1 - ramp(16.5, 18.0))
mus += pad * 0.35
# Spannungs-Drone ab 16.8
dr = lp(saw(55, N) * 0.5 + saw(58.27, N) * 0.35 + saw(82.4, N) * 0.2, 420)
drg = ramp(16.8, 22) * 0.6 + ramp(28.6, 34) * 0.4
drg *= (1 - ramp(46.85, 46.9)) + ramp(48.8, 49.2)
mus += dr * drg * 0.5
# Herzschlag
for st in np.arange(28.6, 46.8, 60 / 74):
    g = 0.35 + 0.65 * (st - 28.6) / 18
    put(stinger()[:int(0.35 * SR)] * env(int(0.35 * SR), 0.002, 0.08), st, 0.25 * g)
    put(stinger()[:int(0.3 * SR)] * env(int(0.3 * SR), 0.002, 0.07), st + 0.22, 0.17 * g)
# Streicher-Tremolo
n = int(8.2 * SR); trem = lp(saw(659.3, n, 0.004, 6) + saw(698.5, n, 0.004, 5.3), 2500)
trem *= (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 9 * np.arange(n) / SR))) * np.linspace(0.2, 1, n)
mus[int(33.5 * SR):int(33.5 * SR) + n] += lp(trem, 3000) * 0.06
# „Ali“ – Schlag und kurze Stille
put(stinger(), 46.9, 1.0); put(whoosh(1.2), 45.8, 0.2)
# Schluss: intensiv
n = int(8.3 * SR); pulse = np.zeros(n)
for st in np.arange(0, 8.3, 60 / 140 / 2):
    k = int(st * SR); m = int(0.12 * SR); seg = saw(110 if int(st * 4.66) % 4 else 116.5, m) * env(m, 0.003, 0.05)
    pulse[k:k + m] += seg[:max(0, min(m, n - k))]
mus[int(49.0 * SR):int(49.0 * SR) + n] += lp(pulse, 1600) * 0.28
put(stinger(), 54.1, 0.8)
# Abstimmung: Tick-Tack
put(stinger(), 57.3, 0.9)
for k, st in enumerate(np.arange(57.7, 61.0, 0.5)):
    put(tone(2400 if k % 2 else 1800, 0.05, 0.012), st, 0.12)
mus[int(57.3 * SR):] += lp(saw(55, N - int(57.3 * SR)), 300) * 0.15
L += mus; Rr += mus
# ---------- Regen ----------
rain = bp(rng.standard_normal(N), 900, 7000) * 0.5 + bp(rng.standard_normal(N), 150, 900) * 0.6
drops = bp(rng.standard_normal(N) * (rng.random(N) < 0.002), 2000, 8000) * 3
def bmp(a, b, c): return ramp(a, b) * (1 - ramp(c, c + 0.6))
doorOpen = np.maximum.reduce([bmp(8.7, 9.4, 10.0), bmp(15.4, 16.0, 16.7), bmp(28.6, 29.3, 30.0)])
rg = (0.35 + 0.65 * doorOpen) * roomGain
put((rain + drops) * rg, 0, 0.05, -0.25); put((rain[::-1] + drops) * rg, 0, 0.04, 0.25)
# ---------- Stimmen (ElevenLabs) ----------
import json, wave as _w
ST = json.load(open('vo_timing.json'))['starts']
SPK = 'MAMWAMMMMMXAXXMMM'
V = np.zeros(N); VL = np.zeros(N); VR = np.zeros(N)
def rd(p):
    with _w.open(p) as f: return np.frombuffer(f.readframes(f.getnframes()), np.int16) / 32768.0
ir = rng.standard_normal(int(0.35 * SR)) * np.exp(-np.arange(int(0.35 * SR)) / (0.07 * SR)); ir[0] = 0
for i, (st, k) in enumerate(zip(ST, SPK)):
    x = rd('vo/%02d.wav' % (i + 1)); x = x / (np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2)) + 1e-9) * 0.16
    g = {'A': 1.1, 'M': 1.0, 'W': 0.9, 'X': 0.95}[k] * (1.25 if i == 14 else 1.0) * (0.85 if i == 9 else 1.0)
    pan = {'A': 0.0, 'M': 0.25, 'W': -0.05, 'X': -0.05}[k]
    wet = fftconv(x, ir) * (0.05 if k == 'A' else 0.09)
    y = (x + wet) * g; a = int(st * SR); b = min(N, a + len(y))
    VL[a:b] += y[:b - a] * np.sqrt((1 - pan) / 2) * 1.41; VR[a:b] += y[:b - a] * np.sqrt((1 + pan) / 2) * 1.41
venv = lp(np.abs(VL + VR), 6); venv = np.clip(venv / (np.percentile(venv[venv > 1e-4], 60) + 1e-9), 0, 1)
duck = 1 - 0.5 * venv
mx0 = max(np.abs(L).max(), np.abs(Rr).max()); L = L / mx0 * 0.85 * duck; Rr = Rr / mx0 * 0.85 * duck
L += VL; Rr += VR

tail = 1 - ramp(60.85, 61.0); L *= tail; Rr *= tail
mx = max(np.abs(L).max(), np.abs(Rr).max()); L = np.tanh(L / mx * 1.6) * 0.92; Rr = np.tanh(Rr / mx * 1.6) * 0.92
with wave.open('ksound.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([L, Rr], 1) * 32767).astype(np.int16).tobytes())
print('ok')
