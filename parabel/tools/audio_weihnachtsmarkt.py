# Ton für „Weihnachtsmarkt-Drama – Folge 1“: Schellen, Glockenspiel-Melodie (eigene), Reality-TV-Stinger, SFX
# python3 tools/audio_weihnachtsmarkt.py <anchors.json> <out.wav> [--voice vo/weihnachtsmarkt1.wav]
import numpy as np, json, sys, wave
from numpy.fft import rfft, irfft, rfftfreq
anc, out = sys.argv[1:3]
VOICE = sys.argv[sys.argv.index('--voice') + 1] if '--voice' in sys.argv else None
A = json.load(open(anc)); END = A['end']
SR = 44100; N = int(SR * (END + 0.2)); L = np.zeros(N); R = np.zeros(N); tt_ = np.arange(N) / SR
rng = np.random.default_rng(12)
def add(x, t0, g=1.0, pan=0.0, buf=None):
    i = int(t0 * SR); j = min(N, i + len(x))
    if i >= N or j <= i or i < 0: return
    L[i:j] += x[:j - i] * g * np.sqrt(1 - pan); R[i:j] += x[:j - i] * g * np.sqrt(1 + pan)
def env(n, a=0.005, d=0.3): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def lpf(x, c): X = rfft(x); f = rfftfreq(len(x), 1 / SR); X *= 1 / np.sqrt(1 + (f / c) ** 2); return irfft(X, len(x))
def hpf(x, c): X = rfft(x); f = rfftfreq(len(x), 1 / SR); X *= (f / c) / np.sqrt(1 + (f / c) ** 2); return irfft(X, len(x))
def mid(m): return 440 * 2 ** ((m - 69) / 12)

# ---------- Instrumente ----------
def glock(f, dur=1.2, v=1.0):  # Glockenspiel
    k = int(dur * SR); t = np.arange(k) / SR
    return (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + 0.15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 10)) * env(k, 0.002, 0.45) * 0.22 * v
def pluck(f, dur=0.5, v=1.0):  # Pizzicato
    k = int(dur * SR); t = np.arange(k) / SR
    return sum(np.sin(2 * np.pi * f * h * t) / h ** 1.6 for h in range(1, 6)) * env(k, 0.002, 0.11) * 0.3 * v
def bassn(f, dur): k = int(dur * SR); t = np.arange(k) / SR; return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)) * env(k, 0.005, dur * 0.5) * 0.45
def sleigh():  # Schellen
    k = int(0.18 * SR); x = hpf(rng.standard_normal(k), 5000); t = np.arange(k) / SR
    tone = sum(np.sin(2 * np.pi * f * t) for f in (5200, 6400, 7900)) * 0.2
    return (x * 0.5 + tone) * env(k, 0.001, 0.05) * 0.35
def kick(): k = int(0.3 * SR); t = np.arange(k) / SR; return np.sin(2 * np.pi * (48 + 80 * np.exp(-t / 0.035)) * t) * env(k, 0.001, 0.1)

# ---------- Musik: verspielt (C-Dur, 116 bpm), Drama-Teile in Moll ----------
BPM = 116; B = 60 / BPM
PROG = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]   # C Am F G
PROG_M = [[57, 60, 64], [53, 57, 60], [52, 56, 59], [57, 60, 64]]  # Am F E Am (Drama)
MEL = [79, 76, 77, 79, 84, 83, 81, 79, 77, 76, 74, 76, 77, 74, 72, 74]
music = np.zeros(N)
def m(x, t0, g=1.0):
    i = int(t0 * SR); j = min(N, i + len(x))
    if 0 <= i < N and j > i: music[i:j] += x[:j - i] * g
quiet = [(A['mitternacht'] - 0.1, A['bruno3'] + 0.1), (A['bruno4'] - 0.05, A['end'])]  # Stille/Spannung
t0 = 0.3; beat = 0
while t0 < END - 0.5:
    if not any(a <= t0 < b for a, b in quiet):
        drama = A['finger'] <= t0 < A['nur2'] or A['aber'] <= t0
        P = PROG_M if drama else PROG; bar = (beat // 4) % 4; c = P[bar]
        if beat % 4 == 0: m(bassn(mid(c[0] - 24), B * 1.6), t0)
        if beat % 2 == 0: m(kick(), t0, 0.35)
        m(pluck(mid(c[beat % 3]), 0.4), t0 + B * 0.5, 0.55)
        for e in (0, 0.25, 0.5, 0.75): m(sleigh(), t0 + e * B, 0.9 if e in (0, 0.5) else 0.55)
        if beat % 2 == 0 and not drama: m(glock(mid(MEL[(beat // 2) % 16])), t0, 0.9)
        if drama and beat % 4 == 0: m(glock(mid(c[2] + 12), 1.6, 0.7), t0)
    t0 += B; beat += 1
music *= np.clip(tt_ / 0.5, 0, 1)
L += music * 0.5; R += np.roll(music, 180) * 0.5
# Markt-Atmosphäre (Stimmengewirr, gedämpft)
amb = lpf(rng.standard_normal(N), 700) * 0.05 * (1 + 0.3 * np.sin(tt_ * 0.7))
L += amb; R += np.roll(amb, 900)

# ---------- SFX ----------
def subdrop(dur=2.0): k = int(dur * SR); t = np.arange(k) / SR; return np.sin(2 * np.pi * (30 + 50 * np.exp(-t / 0.3)) * t) * np.minimum(1, t / 0.01) * np.exp(-t / 0.8)
def stinger():  # „dun dun DUN“ (Reality-TV)
    o = np.zeros(int(1.6 * SR))
    for j, (f, d) in enumerate([(mid(45), 0.0), (mid(45), 0.22), (mid(44), 0.48)]):
        k = int((0.9 if j == 2 else 0.2) * SR); t = np.arange(k) / SR; s = int(d * SR)
        x = sum(np.sign(np.sin(2 * np.pi * f * h * t)) / h ** 2 for h in (1, 2, 3)) * env(k, 0.003, 0.5 if j == 2 else 0.1) * 0.35
        o[s:s + k] += lpf(x, 1800)
    return o
def whoosh(dur=0.45): k = int(dur * SR); t = np.arange(k) / SR; return lpf(rng.standard_normal(k), 2500) * np.sin(np.pi * t / dur) ** 2 * 0.9
def clang():  # Gabel-Einschlag
    k = int(1.4 * SR); t = np.arange(k) / SR
    return (sum(np.sin(2 * np.pi * f * t) * a for f, a in [(820, 1), (1730, 0.6), (2950, 0.4), (4100, 0.25)]) * env(k, 0.001, 0.35) * 0.4 + np.sin(2 * np.pi * (60 + 90 * np.exp(-t / 0.03)) * t) * env(k, 0.001, 0.12))
def gasp(): k = int(0.5 * SR); t = np.arange(k) / SR; return lpf(hpf(rng.standard_normal(k), 600), 3500) * np.minimum(1, t / 0.05) * np.exp(-t / 0.18) * 0.7
def sparkle():
    k = int(0.9 * SR); o = np.zeros(k)
    for j, mm in enumerate([84, 88, 91, 96, 100]): s = int(j * 0.07 * SR); kk = k - s; t = np.arange(kk) / SR; o[s:] += np.sin(2 * np.pi * mid(mm) * t) * env(kk, 0.002, 0.18) * 0.2
    return o
def ding(): k = int(1.4 * SR); t = np.arange(k) / SR; return sum(np.sin(2 * np.pi * f * t) * a for f, a in [(988, 1), (1482, 0.4), (1976, 0.2)]) * env(k, 0.002, 0.5) * 0.35
def tick(): k = int(0.05 * SR); return hpf(rng.standard_normal(k), 3000) * env(k, 0.0005, 0.008) * 0.6
def bell():  # Kirchturm-Glocke
    k = int(3.5 * SR); t = np.arange(k) / SR; f = 196
    return sum(np.sin(2 * np.pi * f * r * t) * a * np.exp(-t * d) for r, a, d in [(0.5, 0.6, 0.8), (1, 1, 1.0), (1.19, 0.5, 1.4), (1.5, 0.4, 1.8), (2.0, 0.35, 2.2), (2.74, 0.2, 3)]) * np.minimum(1, t / 0.003) * 0.3
def kiss():
    k = int(0.25 * SR); t = np.arange(k) / SR
    return (np.sin(2 * np.pi * (900 - 1800 * t) * t) * env(k, 0.002, 0.04) + hpf(rng.standard_normal(k), 2000) * env(k, 0.001, 0.015) * 0.6) * 0.6
def scratch():  # Plattenkratzer
    k = int(0.5 * SR); t = np.arange(k) / SR; f = 300 + 900 * np.abs(np.sin(2 * np.pi * 3.2 * t)); ph = np.cumsum(f) / SR
    return lpf(np.sign(np.sin(2 * np.pi * ph)) * 0.3 + rng.standard_normal(k) * 0.4, 3000) * np.minimum(1, t / 0.01) * np.exp(-t / 0.25) * 0.8
def heart():
    k = int(0.5 * SR); t = np.arange(k) / SR; one = np.sin(2 * np.pi * (45 + 30 * np.exp(-t / 0.03)) * t) * env(k, 0.002, 0.07)
    two = np.zeros(k); s = int(0.2 * SR); two[s:] = one[:k - s] * 0.7; return (one + two) * 0.9
def rumble(dur): k = int(dur * SR); t = np.arange(k) / SR; return lpf(rng.standard_normal(k), 120) * (t / dur) ** 1.5 * 3.0
def riser(dur=1.2): k = int(dur * SR); t = np.arange(k) / SR; return lpf(rng.standard_normal(k), 3000) * (t / dur) ** 2.5 * 0.7

add(sparkle(), 0.3, 0.8); add(subdrop(), 0.3, 0.6)
add(whoosh(), A['regel'] - 0.2, 0.6)
add(stinger(), A['wer'], 0.9)
add(riser(0.8), A['gegessen'] - 0.8, 0.6); add(clang(), A['gegessen'], 1.0); add(gasp(), A['gegessen'] + 0.15, 0.6, -0.3); add(gasp(), A['gegessen'] + 0.22, 0.5, 0.3)
add(whoosh(0.35), A['heute'], 0.5)
add(sparkle(), A['lotte'] + 0.3, 1.0); add(whoosh(0.4), A['lotte'] + 0.2, 0.5, -0.4)
add(whoosh(0.4), A['na'] + 0.1, 0.5, 0.4)
add(ding(), A['okay'], 0.7)                            # Beichtstuhl
add(stinger(), A['finger'], 0.8); add(whoosh(0.4), A['finger'] + 0.1, 0.5, 0.4)
add(ding(), A['die'], 0.7)
add(whoosh(0.4), A['nur2'] + 0.3, 0.5)
add(sparkle(), A['ich2'] + 0.4, 0.7)
for i in range(8): add(tick(), A['mitternacht'] + i * 0.15, 0.8)
add(bell(), A['mitternacht'] + 0.6, 1.0)
add(kiss(), A['bruno3'] + 0.9, 1.0); add(sparkle(), A['bruno3'] + 0.95, 0.6)
add(scratch(), A['bruno4'] - 0.05, 1.0); add(subdrop(), A['bruno4'], 0.8)
for i in range(4): add(heart(), A['bruno4'] + 0.6 + i * 0.55, 0.9)
add(rumble(A['vote'] - A['und3']), A['und3'], 0.8); add(subdrop(2.5), A['greift'] + 0.4, 1.0); add(gasp(), A['greift'] + 0.5, 0.8)
add(stinger(), A['vote'] - 0.6, 0.9); add(ding(), A['vote'] + 0.1, 1.0)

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
