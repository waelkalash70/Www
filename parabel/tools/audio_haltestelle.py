# Ton für „In dieser Stadt – Haltestelle 7“: Regen, emotionales Klavier + Pad, Herzschlag, Bus, Vote-Ding
# python3 tools/audio_haltestelle.py <anchors.json> <out.wav> [--voice vo/haltestelle.mp3]
import numpy as np, json, sys, wave
anc, out = sys.argv[1:3]
VOICE = sys.argv[sys.argv.index('--voice') + 1] if '--voice' in sys.argv else None
A = json.load(open(anc)); END = A['end']
SR = 44100; N = int(SR * (END + 0.2)); L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(7)
tt_ = np.arange(N) / SR

def add(x, t0, g=1.0, pan=0.0):
    i = int(t0 * SR); j = min(N, i + len(x))
    if i >= N or j <= i: return
    L[i:j] += x[:j - i] * g * np.sqrt(1 - pan); R[i:j] += x[:j - i] * g * np.sqrt(1 + pan)
def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def lpf(x, c):  # schneller 1-Pol-Tiefpass via FFT-freier Rekursion (vektorisiert über scipy-freie Näherung)
    from numpy.fft import rfft, irfft, rfftfreq
    X = rfft(x); f = rfftfreq(len(x), 1 / SR); X *= 1 / np.sqrt(1 + (f / c) ** 2); return irfft(X, len(x))
def mid(m): return 440 * 2 ** ((m - 69) / 12)
def ramp(a, b, t0, t1):  # Hüllkurve über die Zeit
    return np.interp(tt_, [t0, t1], [a, b])

# ---------- Regen ----------
noise = rng.standard_normal(N)
rain = lpf(noise, 5000) * 0.09 + lpf(rng.standard_normal(N), 900) * 0.06
drops = np.zeros(N)
for i in rng.integers(0, N - 800, int(END * 90)): drops[i:i + 300] += rng.standard_normal(300) * env(300, 0.0003, 0.0015) * 0.5
rv = np.ones(N)
rv *= np.where((tt_ > A['regel2']) & (tt_ < A['jeden']), 0.25, 1.0)   # Klassenzimmer: Regen gedämpft
rv *= np.interp(tt_, [A['und2'] - 0.3, A['und2'] + 0.4, A['geraeusch'] - 0.3], [1, 0.4, 0.4])
rmix = (rain + drops * 0.3) * rv
L += rmix; R += np.roll(rmix, 400)

# ---------- Musik: Klavier (Am F C G), 72 bpm ----------
BPM = 72; B = 60 / BPM
def piano(f, dur=2.5, vel=1.0):
    k = int(dur * SR); t = np.arange(k) / SR
    x = sum(np.sin(2 * np.pi * f * h * t * (1 + 0.0004 * h * h)) * np.exp(-t * (1.2 + h * 0.9)) / h ** 1.1 for h in range(1, 8))
    return x * np.minimum(1, t / 0.004) * 0.3 * vel
def pad(fs, dur):
    k = int(dur * SR); t = np.arange(k) / SR
    x = sum(np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.2 * t)) + 0.5 * np.sin(2 * np.pi * f * 1.003 * t) for f in fs)
    return x * np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.8) * 0.05
CH = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
MEL = [76, 74, 72, 71, 72, 69, 67, 69, 72, 71, 69, 67, 69, 72, 74, 76]
music = np.zeros(N)
def m(x, t0, g=1.0):
    i = int(t0 * SR); j = min(N, i + len(x))
    if i < N and j > i: music[i:j] += x[:j - i] * g
t0 = 0.2; beat = 0
stop1 = (A['und2'] - 0.05, A['vote'])        # Stille vor dem Bus
while t0 < END - 1.0:
    if not (stop1[0] <= t0 < stop1[1]):
        bar = (beat // 4) % 4; c = CH[bar]
        hope = t0 >= A['und1']               # ab „diesmal“ Dur-Hoffnung, voller
        if beat % 4 == 0:
            m(piano(mid(c[0] - 12), 3.5, 0.9), t0); m(pad([mid(n) for n in c], B * 4.2), t0, 1.6 if hope else 1.0)
        for e, n in enumerate([c[0], c[1], c[2], c[1]] if beat % 2 == 0 else [c[2], c[1]]):
            pass
        m(piano(mid(c[beat % 3] ), 1.8, 0.45), t0 + B * 0.5)
        if t0 > A['jeden'] - 0.1 and beat % 2 == 0:
            m(piano(mid(MEL[(beat // 2) % 16]), 2.4, 0.75 if not hope else 0.95), t0)
        if hope and beat % 4 == 2: m(piano(mid(c[0] + 12), 2.0, 0.4), t0)
    t0 += B; beat += 1
music *= np.clip(tt_ / 1.0, 0, 1)
L += music * 0.55; R += np.roll(music, 220) * 0.55


# ---------- „In this town“-Elemente (aus Referenz-Spektrum: Sub-Boom + stehende Glockentöne + Stille-Pausen) ----------
def subdrop(dur=2.2):
    k = int(dur * SR); t = np.arange(k) / SR
    return np.sin(2 * np.pi * (28 + 55 * np.exp(-t / 0.35)) * t) * np.minimum(1, t / 0.01) * np.exp(-t / 0.9) * 1.1
def bells(notes=(1046.5, 1568.0, 2093.0), gap=0.18, dur=1.6):
    k = int((dur + gap * len(notes)) * SR); o = np.zeros(k)
    for j, f in enumerate(notes):
        s = int(j * gap * SR); kk = k - s; t = np.arange(kk) / SR
        o[s:] += (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.2)) * np.minimum(1, t / 0.003) * np.exp(-t / 0.9) * 0.16
    return o
def riser(dur=1.5):
    k = int(dur * SR); t = np.arange(k) / SR
    return lpf(rng.standard_normal(k), 2500) * (t / dur) ** 2.5 * 0.8
def duck(t0, t1, depth=0.08):   # Stille-Pause: alles außer Effekten kurz weg
    g = np.ones(N); a, b = int(t0 * SR), int(t1 * SR); g[a:b] = depth
    fadein = int(0.08 * SR); g[b:b + fadein] = np.linspace(depth, 1, len(g[b:b + fadein])); return g

# ---------- Effekte ----------
def boom():
    k = int(2.5 * SR); t = np.arange(k) / SR
    return (np.sin(2 * np.pi * (38 + 40 * np.exp(-t / 0.1)) * t) * env(k, 0.002, 0.8) + lpf(rng.standard_normal(k), 300) * env(k, 0.01, 0.9) * 2) * 0.8
def heart():
    k = int(0.5 * SR); t = np.arange(k) / SR
    one = np.sin(2 * np.pi * (45 + 30 * np.exp(-t / 0.03)) * t) * env(k, 0.002, 0.07)
    two = np.zeros(k); s = int(0.2 * SR); two[s:] = one[:k - s] * 0.7
    return (one + two) * 0.9
def steps(dur, rate=2.2, g=0.25):
    out_ = np.zeros(int(dur * SR))
    for j in range(int(dur * rate)):
        k = int(0.12 * SR); s = int(j / rate * SR)
        if s + k < len(out_): out_[s:s + k] += lpf(rng.standard_normal(k), 1500) * env(k, 0.001, 0.025) * g
    return out_
def umb_open():
    k = int(0.4 * SR); t = np.arange(k) / SR
    return lpf(rng.standard_normal(k), 3000) * np.minimum(1, t / 0.15) * np.exp(-np.maximum(0, t - 0.15) / 0.04) * 0.6
def engine(dur):
    k = int(dur * SR); t = np.arange(k) / SR
    f = 32 + 6 * (t / dur); ph = np.cumsum(f) / SR
    x = sum(np.sign(np.sin(2 * np.pi * ph * h)) / h ** 1.5 for h in (1, 2, 3)) * 0.15 + lpf(rng.standard_normal(k), 400) * 0.25
    return lpf(x, 600) * (t / dur) ** 2 * 1.4
def hiss():
    k = int(1.2 * SR); t = np.arange(k) / SR
    return lpf(rng.standard_normal(k), 6000) * np.minimum(1, t / 0.02) * np.exp(-t / 0.35) * 0.5
def ding():
    k = int(1.5 * SR); t = np.arange(k) / SR
    return sum(np.sin(2 * np.pi * f * t) * a for f, a in [(880, 1), (1320, 0.4), (1760, 0.2)]) * env(k, 0.002, 0.5) * 0.3
def whoosh(dur=0.6):
    k = int(dur * SR); t = np.arange(k) / SR; return lpf(rng.standard_normal(k), 1200) * np.sin(np.pi * t / dur) ** 2 * 1.2

for a_, b_ in [(A['regel2'] - 0.45, A['regel2']), (A['bus2'] - 0.4, A['bus2']), (A['diesmal'] - 0.5, A['diesmal']), (A['geraeusch'] - 0.5, A['geraeusch'] - 0.1)]:
    g_ = duck(a_, b_); L *= g_; R *= g_
add(subdrop(), 0.3, 0.9); add(bells(), 0.35, 1.0)                     # Einstieg „In dieser Stadt …“
add(riser(1.0), A['regel2'] - 1.0, 0.6); add(subdrop(), A['regel2'], 1.0); add(bells((880.0, 1318.5, 1760.0)), A['regel2'] + 0.05, 1.0)
add(subdrop(), A['bus2'], 0.9); add(bells((830.6, 1244.5, 1661.2), 0.22), A['bus2'] + 0.05, 0.9)
add(riser(1.4), A['diesmal'] - 1.4, 0.7); add(subdrop(), A['die'], 1.0); add(bells((1046.5, 1318.5, 1568.0, 2093.0), 0.12, 2.0), A['die'] + 0.05, 1.1)
add(riser(1.2), A['geraeusch'] - 1.3, 0.6); add(subdrop(2.8), A['vote'] - 0.3, 1.0)
add(whoosh(0.5), A['regel2'] - 0.35, 0.6)
add(boom(), A['regel2'] + 0.05, 0.45)                    # „Regel Nummer eins“
add(steps(3.0, 2.4, 0.2), A['alle'], 1.0, 0.3)
add(umb_open(), A['aber'] + 1.3 + 0.5, 0.9)
add(steps(2.2, 2.2, 0.25), A['sie1'], 1.0, -0.3)
add(boom(), A['bus2'] + 0.05, 0.5)                       # „Bus 7 fährt seit drei Jahren nicht mehr“
for i in range(6): add(heart(), A['diesmal'] - 0.2 + i * 0.75, 0.9)   # Spannung vor Reveal
add(boom(), A['die'], 0.55)
for i in range(4): add(heart(), A['und2'] + 0.2 + i * 0.6, 1.0)
add(engine(A['vote'] - A['geraeusch'] + 1.0), A['geraeusch'] - 0.6, 1.0)
add(hiss(), A['vote'] - 0.35, 0.9, 0.2)
add(ding(), A['vote'] + 0.05, 1.0)
add(piano(mid(57 - 12), 4.0, 1.0), A['vote'] + 0.05, 0.9); add(pad([mid(57), mid(60), mid(64)], 4.0), A['vote'], 1.4)

if VOICE:
    import subprocess
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', VOICE, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    v = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
    L *= 0.45; R *= 0.45; add(v, 0.0, 1.6)

fade = np.clip((END - tt_) / 0.5, 0, 1); L *= fade; R *= fade
mx = np.stack([L, R], 1); mx /= max(1e-9, np.abs(mx).max()) / 0.89
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype(np.int16).tobytes())
print('ok', out, round(END, 2))
