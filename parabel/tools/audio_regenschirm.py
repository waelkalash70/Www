# Ton für „In dieser Stadt – Ohne Schirm“ (Regen, Trend-Beat, SFX, optional Stimme)
# python3 tools/audio_regenschirm.py <anchors.json> <out.wav> [--voice vo/regenschirm.mp3]
import numpy as np, json, sys, wave
anc, out = sys.argv[1:3]
VOICE = sys.argv[sys.argv.index('--voice') + 1] if '--voice' in sys.argv else None
A = json.load(open(anc)); END = A['end']
SR = 44100; N = int(SR * (END + 0.2)); L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(3)

def add(x, t0, g=1.0, pan=0.0):
    i = int(t0 * SR); j = min(N, i + len(x))
    if i >= N or j <= i: return
    L[i:j] += x[:j - i] * g * np.sqrt(1 - pan); R[i:j] += x[:j - i] * g * np.sqrt(1 + pan)
def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def lp(x, c):  # einfacher Tiefpass (c 0..1)
    y = np.empty_like(x); a = 0.0
    for i, v in enumerate(x): a += c * (v - a); y[i] = a
    return y
def mid(m): return 440 * 2 ** ((m - 69) / 12)

# ---------- Regen (durchgehend, am Ende leiser) ----------
n = N; noise = rng.standard_normal(n)
rainbed = noise - np.concatenate([[0], noise[:-1]]) * 0.7          # heller
drops = np.zeros(n); idx = rng.integers(0, n - 2000, int(END * 60))
for i in idx: drops[i:i + 400] += rng.standard_normal(400) * env(400, 0.0005, 0.002) * 0.6
fade = np.ones(n); a = int(A['mit'] * SR); b = int((A['mit'] + 1.5) * SR); fade[a:b] = np.linspace(1, 0.35, b - a); fade[b:] = 0.35
rainmix = (rainbed * 0.05 + drops * 0.25) * fade
L += rainmix; R += np.roll(rainmix, 300)

# ---------- Musik: verspielter Trend-Beat (C-Dur, 104 bpm) ----------
BPM = 104; B = 60 / BPM
def pluck(f, dur=0.35):
    k = int(dur * SR); t = np.arange(k) / SR
    x = sum(np.sin(2 * np.pi * f * h * t) / h ** 1.3 for h in range(1, 6)); return x * env(k, 0.002, 0.12) * 0.35
def kick():
    k = int(0.35 * SR); t = np.arange(k) / SR; return np.sin(2 * np.pi * (50 + 90 * np.exp(-t / 0.04)) * t) * env(k, 0.001, 0.12)
def clap():
    k = int(0.2 * SR); x = rng.standard_normal(k); e = np.zeros(k)
    for d in (0, 0.01, 0.02): s = int(d * SR); e[s:] += env(k - s, 0.0005, 0.03)
    return lp(x, 0.5) * e * 0.5
def hat():
    k = int(0.05 * SR); x = rng.standard_normal(k); return (x - np.roll(x, 1)) * env(k, 0.0005, 0.012) * 0.15
def bass(f, dur):
    k = int(dur * SR); t = np.arange(k) / SR; return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * env(k, 0.005, dur * 0.6) * 0.4
CH = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]   # C Am F G
HOOK = [72, 76, 79, 76, 74, 72, 74, 76]
music = np.zeros((2, N))
def m_add(x, t0, g=1.0):
    i = int(t0 * SR); j = min(N, i + len(x))
    if i < N and j > i: music[0, i:j] += x[:j - i] * g; music[1, i:j] += x[:j - i] * g
beat = 0; t0 = 0.3
drops_ = [(A['und'], A['alle1'] + 0.3), (A['k1'] - 0.35, A['k1'] + 0.15)]
while t0 < END - 0.6:
    if not any(a <= t0 < b for a, b in drops_):
        bar = int(beat // 4) % 4; full = t0 > A['jetzt2'] or (A['also2'] < t0 < A['k1'])
        sad = A['regel'] <= t0 < A['heute']
        if beat % 4 == 0: m_add(bass(mid(CH[bar][0] - 24), B * 1.8), t0, 0.9)
        if beat % 2 == 0: m_add(kick(), t0, 0.55 if not sad else 0.3)
        if beat % 4 in (1, 3) and (full or not sad): m_add(clap(), t0, 0.5)
        for e in (0, 0.5): m_add(hat(), t0 + e * B, 1.0)
        m_add(pluck(mid(HOOK[(beat * 2) % 8] - (3 if sad else 0))), t0, 0.32)
        m_add(pluck(mid(HOOK[(beat * 2 + 1) % 8] - (3 if sad else 0))), t0 + B / 2, 0.25)
        if full and beat % 4 == 0:
            for nn in CH[bar]: m_add(pluck(mid(nn + 12), 0.8), t0, 0.12)
    t0 += B; beat += 1
music *= np.clip((np.arange(N) / SR) / 0.8, 0, 1) * np.clip((END - np.arange(N) / SR) / 0.8, 0, 1)
L += music[0] * 0.5; R += music[1] * 0.5

# ---------- Soundeffekte ----------
def whoosh(dur=1.4):
    k = int(dur * SR); x = rng.standard_normal(k); t = np.arange(k) / SR
    y = lp(x, 0.08) * np.sin(np.pi * t / dur) ** 2; return y * 3.0
def pop(f=700):
    k = int(0.1 * SR); t = np.arange(k) / SR; return np.sin(2 * np.pi * (f + 900 * np.exp(-t / 0.015)) * t) * env(k, 0.001, 0.03) * 0.6
def meow():
    k = int(0.7 * SR); t = np.arange(k) / SR; f = 520 + 260 * np.sin(np.pi * t / 0.7) + 15 * np.sin(2 * np.pi * 6 * t)
    ph = np.cumsum(f) / SR; x = sum(np.sin(2 * np.pi * ph * h) * a for h, a in [(1, 1), (2, 0.5), (3, 0.35), (4, 0.15)])
    return x * np.sin(np.pi * t / 0.7) ** 0.7 * 0.25
def thump():
    k = int(0.18 * SR); t = np.arange(k) / SR; return (np.sin(2 * np.pi * (90 + 120 * np.exp(-t / 0.02)) * t) * env(k, 0.001, 0.05) + rng.standard_normal(k) * env(k, 0.0005, 0.008) * 0.4) * 0.8
def splash():
    k = int(1.2 * SR); x = rng.standard_normal(k); t = np.arange(k) / SR
    return (lp(x, 0.35) * env(k, 0.003, 0.35) * 1.6 + np.sin(2 * np.pi * (55 + 60 * np.exp(-t / 0.05)) * t) * env(k, 0.002, 0.15)) * 0.9
def cheer(dur=1.2):
    k = int(dur * SR); x = rng.standard_normal(k); t = np.arange(k) / SR
    v = sum(np.sin(2 * np.pi * (300 + 120 * j + 40 * np.sin(t * (3 + j))) * t + j) for j in range(6)) / 6
    return (lp(x, 0.25) * 0.8 + v * 0.3) * np.minimum(1, t / 0.08) * np.exp(-t / (dur * 0.6))
def sparkle():
    k = int(0.6 * SR); out_ = np.zeros(k)
    for j, m in enumerate([84, 88, 91, 96]): s = int(j * 0.08 * SR); kk = k - s; tt = np.arange(kk) / SR; out_[s:] += np.sin(2 * np.pi * mid(m) * tt) * env(kk, 0.002, 0.15) * 0.2
    return out_

add(meow(), A['heute'] + 0.4, 0.7, 0.3)
add(sparkle(), A['gegeben'] + 0.25, 0.8)
add(meow()[: int(0.35 * SR)], A['gegeben'] + 0.5, 0.5, 0.3)
add(whoosh(2.2), A['wind'] - 0.6, 0.9, -0.3); add(whoosh(1.6), A['wind'] + 0.6, 0.7, 0.3)
for i in range(12): add(pop(500 + 60 * (i % 5)), A['alle1'] + 0.05 + i * 0.07, 0.6, (i % 3 - 1) * 0.5)
add(whoosh(1.4), A['alle1'], 0.6, 0.2)
# Jonglieren: Kontakte
j0 = A['also2'] + 0.15; per = 1 / 1.6; tt = j0 + per * 0.0
while tt < A['k1'] - 0.3: add(thump(), tt, 0.6); tt += per
add(thump(), A['k1'] - 0.25, 1.0); add(splash(), A['k1'], 1.0); add(cheer(1.4), A['k1'] + 0.2, 0.55)
# Fußballspiel: Ballkontakte alle 0.75 s
tt = A['jetzt2'] + 0.1
while tt < A['k2'] - 0.2: add(thump(), tt, 0.4, np.sin(tt) * 0.5); tt += 0.75
add(sparkle(), A['mit'], 0.7)
for k_ in ('k2', 'k3', 'k4'): add(cheer(1.1), A[k_], 0.8); add(clap(), A[k_], 1.2); add(kick(), A[k_], 0.8)

if VOICE:
    import subprocess
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', VOICE, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    v = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
    L *= 0.45; R *= 0.45; add(v, 0.0, 1.6)

mx = np.stack([L, R], 1); mx /= max(1e-9, np.abs(mx).max()) / 0.89
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype(np.int16).tobytes())
print('ok', out, round(END, 2))
