import numpy as np, wave, json
# Papagei – Mix: Stimmen + ElevenLabs-SFX + Musik
TM = json.load(open('timing.json')); ST = {int(k): v for k, v in TM['ST'].items()}; OFF = {int(k): v for k, v in TM['OFF'].items()}
SPKL = TM['SPK']; END = TM['END']; DUR = TM['TOTAL']
SR = 48000; N = int(SR * DUR); t = np.arange(N) / SR
L = np.zeros(N); R = np.zeros(N)
def fftconv(x, h):
    n = len(x) + len(h) - 1; f = 1 << (n - 1).bit_length(); return np.fft.irfft(np.fft.rfft(x, f) * np.fft.rfft(h, f), f)[:n]
def lp_fir(fc, taps=1025):
    k = np.arange(taps) - taps // 2; h = np.sinc(2 * fc / SR * k) * np.hamming(taps); return h / h.sum()
def lp(x, fc): return fftconv(x, lp_fir(fc))[512:512 + len(x)]
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def ramp(a, b): return sm((t - a) / (b - a))
def load(name):
    w = wave.open('sfx/%s.wav' % name); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2) / 32768.0
    return a[:, 0].copy(), a[:, 1].copy()
S = {k: load(k) for k in ['music', 'squawk', 'seeds', 'scratch', 'pop', 'whoosh', 'sting', 'room', 'gulp']}
for k in S:
    l, r = S[k]; rms = np.sqrt(np.mean((l ** 2 + r ** 2) / 2)) + 1e-9; S[k] = (l / rms * 0.1, r / rms * 0.1)
def fit(x, n, xf=0.5):
    if len(x) >= n: return x[:n].copy()
    c = int(xf * SR); out = x.copy()
    while len(out) < n:
        fade = np.linspace(0, 1, c); out[-c:] = out[-c:] * (1 - fade) + x[:c] * fade; out = np.concatenate([out, x[c:]])
    return out[:n]
def place(name, start, dur=None, gain=1.0, fin=0.01, fout=0.08, pan=0.0, offset=0.0):
    l, r = S[name]; o = int(offset * SR); l, r = l[o:], r[o:]
    n = int((dur if dur else len(l) / SR) * SR); l, r = fit(l, n), fit(r, n)
    e = np.ones(n); a = min(n // 2, max(1, int(fin * SR))); b = min(n // 2, max(1, int(fout * SR))); e[:a] *= np.linspace(0, 1, a); e[-b:] *= np.linspace(1, 0, b)
    i = int(start * SR); j = min(N, i + n)
    if j <= i: return
    gl, gr = gain * np.sqrt(1 - pan), gain * np.sqrt(1 + pan)
    L[i:j] += l[:j - i] * e[:j - i] * gl; R[i:j] += r[:j - i] * e[:j - i] * gr
Lw = lambda n: ST[n]
# Raum-Atmo durchgehend
place('room', 0, END + 0.3, 0.35, fin=0.3, fout=0.4)
# Musik: läuft, Stopp per Scratch bei „REDEN?!“, kommt zurück; am Ende Stopp vor „Ups“
ml, mr = S['music']; mm = fit(ml, N); mr2 = fit(mr, N)
mg = 0.42 * (ramp(0, 0.6) * (1 - ramp(Lw(3) + 0.3, Lw(3) + 0.45)) + ramp(Lw(4) + 0.3, Lw(4) + 1.5) * (1 - ramp(Lw(12) - 0.4, Lw(12) - 0.2)) + ramp(END + 0.1, END + 0.6))
L += mm * mg; R += mr2 * mg
# SFX
place('squawk', 0.15, None, 0.9, pan=0.15)
place('squawk', Lw(4) - 0.4, None, 0.6, pan=0.15)
place('seeds', Lw(3) + 0.05, None, 1.1)
place('scratch', Lw(3) + 0.3, None, 1.0)
for a in [Lw(5) + 1.3, Lw(7) + 0.9, Lw(9) + 2.9]: place('pop', a, None, 0.9)
place('whoosh', Lw(12) - 0.4, None, 1.0)
place('whoosh', Lw(13) - 0.35, None, 0.9)
place('sting', Lw(9) + 2.6, None, 0.55)
place('gulp', Lw(10) + 0.05, None, 0.7)
place('sting', Lw(13) + OFF[13] + 0.75, None, 1.0)
# Stimmen
def rd(n):
    w = wave.open('vo/%02d.wav' % n); return np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0
rng = np.random.default_rng(3); ir = rng.standard_normal(int(0.3 * SR)) * np.exp(-np.arange(int(0.3 * SR)) / (0.04 * SR)); ir[0] = 0
VL = np.zeros(N); VR = np.zeros(N)
for n, st in ST.items():
    x = rd(n)[int(OFF[n] * SR):]; x = x / (np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2)) + 1e-9) * 0.16; k = SPKL[n - 1]
    g = {'I': 1.0, 'K': 1.0, 'P': 0.8}[k]; pan = {'I': 0, 'K': 0.12, 'P': 0.35}[k]; wet = {'I': 0.03, 'K': 0.05, 'P': 0.25}[k]
    if k == 'P': x = lp(x, 5000)
    y = (x + fftconv(x, ir)[:len(x)] * wet) * g; a = int(st * SR); b = min(N, a + len(y))
    VL[a:b] += y[:b - a] * np.sqrt((1 - pan) / 2) * 1.41; VR[a:b] += y[:b - a] * np.sqrt((1 + pan) / 2) * 1.41
venv = lp(np.abs(VL + VR), 6); venv = np.clip(venv / (np.percentile(venv[venv > 1e-4], 60) + 1e-9), 0, 1)
duck = 1 - 0.45 * venv; L = L * 0.8 * duck; R = R * 0.8 * duck
L += VL; R += VR
tail = 1 - ramp(DUR - 0.4, DUR); L *= tail; R *= tail
vp = np.percentile(np.abs(np.concatenate([VL, VR])), 99.9); gg = 0.8 / vp; L = np.tanh(L * gg) * 0.95; R = np.tanh(R * gg) * 0.95
with wave.open('pgsound.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([L, R], 1) * 32767).astype(np.int16).tobytes())
print('ok', DUR)
