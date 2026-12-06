import numpy as np, wave, json, subprocess
# Warntag – Mix mit echten ElevenLabs-Soundeffekten + Musik
TM = json.load(open('timing.json')); EV = TM['ev']; ST = {int(k): v for k, v in TM['start'].items()}; SPK = {int(k): v for k, v in TM['spk'].items()}
SR = 48000; DUR = EV['END']; N = int(SR * DUR); t = np.arange(N) / SR
L = np.zeros(N); R = np.zeros(N)

def fftconv(x, h):
    n = len(x) + len(h) - 1; f = 1 << (n - 1).bit_length(); return np.fft.irfft(np.fft.rfft(x, f) * np.fft.rfft(h, f), f)[:n]
def lp_fir(fc, taps=1025):
    k = np.arange(taps) - taps // 2; h = np.sinc(2 * fc / SR * k) * np.hamming(taps); return h / h.sum()
def lp(x, fc): return fftconv(x, lp_fir(fc))[512:512 + len(x)]
def bp(x, f1, f2): return lp(x, f2) - lp(x, f1)
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def ramp(a, b): return sm((t - a) / (b - a))

def load(name):
    w = wave.open('sfx/%s.wav' % name); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2) / 32768.0
    return a[:, 0].copy(), a[:, 1].copy()
S = {k: load(k) for k in ['siren', 'city', 'alert', 'notif', 'walk', 'run', 'ring', 'drop', 'hit', 'ubahn', 'crowd', 'music']}

def fit(x, n, xf=0.5):
    """Sample auf Länge n bringen (bei Bedarf mit Crossfade loopen)."""
    if len(x) >= n: return x[:n].copy()
    c = int(xf * SR); out = x.copy()
    while len(out) < n:
        fade = np.linspace(0, 1, c); out[-c:] = out[-c:] * (1 - fade) + x[:c] * fade; out = np.concatenate([out, x[c:]])
    return out[:n]
def place(name, start, dur=None, gain=1.0, fin=0.02, fout=0.1, pan=0.0, offset=0.0):
    l, r = S[name]; o = int(offset * SR); l, r = l[o:], r[o:]
    n = int((dur if dur else len(l) / SR) * SR)
    l, r = fit(l, n), fit(r, n)
    e = np.ones(n); a = min(n // 2, max(1, int(fin * SR))); b = min(n // 2, max(1, int(fout * SR))); e[:a] *= np.linspace(0, 1, a); e[-b:] *= np.linspace(1, 0, b)
    i = int(start * SR); j = min(N, i + n)
    if j <= i: return
    gl, gr = gain * np.sqrt(1 - pan), gain * np.sqrt(1 + pan)
    L[i:j] += l[:j - i] * e[:j - i] * gl; R[i:j] += r[:j - i] * e[:j - i] * gr

def norm(name, target=0.1):
    l, r = S[name]; rms = np.sqrt(np.mean((l ** 2 + r ** 2) / 2)) + 1e-9; S[name] = (l / rms * target, r / rms * target)
for k in S: norm(k)

# --- Stadt-Atmo (durchgehend, leiser bei Sirenen / am Ende in der U-Bahn-Nähe) ---
cg = 0.55 - 0.2 * ramp(EV['ARRIVE'] - 1, EV['ARRIVE'] + 2)
l, r = S['city']; cl, cr = fit(l, N, 2.0), fit(r, N, 2.0); L += cl * cg; R += cr * cg

# --- Sirenen ---
place('siren', EV['SIREN1'], EV['SIRENSTOP'] - EV['SIREN1'], 0.95, fin=1.2, fout=0.5)
place('siren', EV['SIREN2'], EV['ARRIVE'] + 1.5 - EV['SIREN2'], 0.7, fin=0.6, fout=1.2, offset=3.0)

# --- Handy-Warnung: alle Handys, dann Alis Handy ---
place('alert', EV['SIREN1'] + 0.6, 4.2, 0.55, fout=0.6)
place('alert', EV['ALERT'] - 0.1, 3.2, 0.9, fout=0.5)
place('alert', EV['SIREN2'] + 0.5, 3.8, 0.4, fout=0.6)

# --- Regeln: Vibration + Ping ---
for k in ['R1', 'R2', 'R3', 'R4', 'R5']: place('notif', EV[k] - 0.05, None, 1.1)

# --- Schritte / Rennen (aus dem Geschwindigkeitsprofil) ---
SPEED = [[0, 1.15], [EV['ALERT'] - 0.4, 0], [EV['WALK2'], 1.25], [EV['TURNBUS'], 0], [EV['RUN'], 5.0], [EV['RUNEND'] - 0.3, 0], [EV['WALK3'], 2.1], [EV['SIREN2'], 0.9], [EV['RUN2'], 4.6], [EV['ARRIVE'] - 0.2, 0]]
def e1(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def vAt(T):
    v = 0
    for i, (t0, v1) in enumerate(SPEED):
        v0 = SPEED[i - 1][1] if i else 0
        if T >= t0: v = v0 + (v1 - v0) * e1((T - t0) / 0.6)
    return v
def spans(cond):
    out = []; a = None
    for T in np.arange(0, DUR, 0.05):
        c = cond(vAt(T))
        if c and a is None: a = T
        if not c and a is not None: out.append((a, T)); a = None
    if a is not None: out.append((a, DUR))
    return out
woff = 0.0
for a, b in spans(lambda v: 0.35 < v <= 2.6):
    place('walk', a, b - a, 0.75 * (1.0 if b - a > 1 else 0.6), fin=0.15, fout=0.25, offset=woff % 9); woff += b - a
for a, b in spans(lambda v: v > 2.6):
    place('run', a, b - a + 0.6, 0.5, fin=0.1, fout=0.6)

# --- Anruf ---
place('ring', EV['RING'], EV['CALL'] - EV['RING'] + 0.1, 0.9, fout=0.08)
place('drop', EV['DROP'] - 0.1, None, 0.9)

# --- Leute ---
place('crowd', EV['SIREN1'] + 2.5, 6.0, 0.35, fin=1.0, fout=1.5, pan=-0.4)
place('crowd', ST[22] - 1.2, 5.0, 0.45, fin=0.5, fout=1.5, pan=-0.3)

# --- U-Bahn-Eingang ---
place('ubahn', EV['ARRIVE'] - 3.5, DUR - EV['ARRIVE'] + 3.5, 0.55, fin=2.5, fout=0.3)

# --- Impacts an den Wendepunkten ---
for T0, g in [(EV['ALERT'], 0.9), (EV['R3'], 0.6), (EV['ARRIVE'] - 0.35, 1.0), (EV['R4'], 0.6), (EV['R5'], 0.8), (ST[31] + 3.0, 1.0), (EV['VOTE'], 0.9)]:
    place('hit', T0, None, g)

# --- Musik: setzt nach der Sirene ein, steigt mit der Story ---
ml, mr = S['music']; o = int(2.0 * SR); n0 = int(EV['SIRENSTOP'] * SR); m = N - n0
mlv = fit(ml[o:], m); mrv = fit(mr[o:], m)
mg = (0.18 + 0.12 * ramp(EV['TURNBUS'], EV['RUN']) + 0.1 * ramp(EV['DROP'], EV['R3']) + 0.1 * ramp(EV['ARRIVE'], EV['R5']))[n0:]
mg *= np.clip((t[n0:] - EV['SIRENSTOP']) / 3.0, 0, 1)
L[n0:] += mlv * mg; R[n0:] += mrv * mg

# --- Stimmen ---
def rd(n):
    w = wave.open('vo/%02d.wav' % n); return np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0
rng = np.random.default_rng(3)
ir = rng.standard_normal(int(0.4 * SR)) * np.exp(-np.arange(int(0.4 * SR)) / (0.06 * SR)); ir[0] = 0
VL = np.zeros(N); VR = np.zeros(N)
for n, st in ST.items():
    x = rd(n); x = x / (np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2)) + 1e-9) * 0.16; k = SPK[n]
    g = {'A': 1.1, 'M': 1.0, 'X': 0.95, 'W': 0.85, 'P': 0.9}[k]; pan = {'A': 0, 'M': -0.25, 'X': 0.05, 'W': 0.3, 'P': 0.1}[k]
    wet = 0.04 if k == 'A' else 0.07
    if k == 'P': x = bp(x, 320, 3400) * 1.6; wet = 0.0
    if n == 13: x = lp(x, 3500); wet = 0.3; g = 0.75
    if n == 22: wet = 0.18
    y = (x + fftconv(x, ir)[:len(x)] * wet) * g; a = int(st * SR); b = min(N, a + len(y))
    VL[a:b] += y[:b - a] * np.sqrt((1 - pan) / 2) * 1.41; VR[a:b] += y[:b - a] * np.sqrt((1 + pan) / 2) * 1.41
venv = lp(np.abs(VL + VR), 6); venv = np.clip(venv / (np.percentile(venv[venv > 1e-4], 60) + 1e-9), 0, 1)
duck = 1 - 0.5 * venv
L = L * 0.8 * duck; R = R * 0.8 * duck
L += VL; R += VR
tail = 1 - ramp(DUR - 0.15, DUR); L *= tail; R *= tail
vp = np.percentile(np.abs(np.concatenate([VL, VR])), 99.9); gg = 0.8 / vp; L = np.tanh(L * gg) * 0.95; R = np.tanh(R * gg) * 0.95
with wave.open('wsound2.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([L, R], 1) * 32767).astype(np.int16).tobytes())
print('ok', DUR)
