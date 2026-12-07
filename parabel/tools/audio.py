# Ton-Mix: Musik + SFX (+ optional Stimme)  ->  WAV
# python3 audio.py <video> <anchors.json> <out.wav> [--voice]
import numpy as np, json, sys, wave, subprocess
name, anc, out = sys.argv[1:4]
VOICE = '--voice' in sys.argv
A = json.load(open(anc)); END = A['end']
SR = 44100; N = int(SR * (END + 0.3)); tt = np.arange(N) / SR
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(7)

def add(x, t0, g=1.0, pan=0.0):
    i = int(t0 * SR); j = min(N, i + len(x))
    if i >= N or j <= i: return
    L[i:j] += x[:j - i] * g * np.sqrt(1 - pan) ; R[i:j] += x[:j - i] * g * np.sqrt(1 + pan)
def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def note(f, dur, d=0.9, bright=1.0):  # Klavier-ähnlich
    n = int(dur * SR); t = np.arange(n) / SR
    x = sum((bright ** (k - 1)) / k ** 1.6 * np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k)) for k in range(1, 7))
    return x * env(n, 0.004, d) * 0.5
def pad(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * m * t + m) for m in (1, 1.003, 0.997, 2.001)) / 4
    e = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.2)
    return x * np.clip(e, 0, 1) * 0.12
def mid(m): return 440 * 2 ** ((m - 69) / 12)
def boing(dur=0.35, f0=220, f1=900):
    n = int(dur * SR); t = np.arange(n) / SR; f = f0 + (f1 - f0) * (t / dur) ** 0.6
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.18) * 0.5
def klong(f=420):
    n = int(1.4 * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / dd) for a, r, dd in [(1, 1, 0.5), (0.7, 2.76, 0.3), (0.5, 5.4, 0.18), (0.4, 8.9, 0.1), (0.3, 1.5, 0.6)])
    hit = rng.standard_normal(n) * np.exp(-t / 0.01) * 0.6
    return (x * 0.35 + hit) * 0.9
def whoosh(dur=0.45, up=True):
    n = int(dur * SR); x = rng.standard_normal(n); t = np.arange(n) / SR
    # gleitender Tiefpass
    y = np.zeros(n); a0 = 0.0
    for k in range(0, n, 256):
        p = k / n; c = (0.02 + 0.25 * (p if up else 1 - p)); seg = x[k:k + 256]
        out = np.empty_like(seg)
        for i, v in enumerate(seg): a0 += c * (v - a0); out[i] = a0
        y[k:k + 256] = out
    return y * np.sin(np.pi * t / dur) ** 2 * 1.6
def pop(f=900):
    n = int(0.12 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (f + 600 * np.exp(-t / 0.02)) * t) * env(n, 0.002, 0.04) * 0.6
def thud():
    n = int(0.5 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * (60 + 80 * np.exp(-t / 0.03)) * t) * env(n, 0.002, 0.12) + rng.standard_normal(n) * env(n, 0.001, 0.02) * 0.5) * 1.0
def tick():
    n = int(0.06 * SR); return rng.standard_normal(n) * env(n, 0.001, 0.008) * 0.5
def scratch():
    n = int(0.55 * SR); t = np.arange(n) / SR; f = 900 * np.exp(-t / 0.15) + 60
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 * env(n, 0.002, 0.3) + rng.standard_normal(n) * env(n, 0.002, 0.08) * 0.2

# ---------- Musik ----------
def music(drops, swell_at):
    bpm = 72; beat = 60 / bpm
    prog = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
    M = np.zeros(N); P = np.zeros(N)
    bar = 4 * beat; nb = int(END / bar) + 2
    for b in range(nb):
        ch = prog[b % 4]; t0 = b * bar
        x = pad(mid(ch[0] - 12), bar + 1.2); i = int(t0 * SR); j = min(N, i + len(x));
        if i < N: P[i:j] += x[:j - i]
        x = note(mid(ch[0] - 24), bar, 1.6); j = min(N, i + len(x))
        if i < N: M[i:j] += x[:j - i] * 0.55
        arp = [ch[0], ch[1], ch[2], ch[1] + 12, ch[2], ch[1], ch[0] + 12, ch[2]]
        for k, m in enumerate(arp):
            ts = t0 + k * beat / 2; x = note(mid(m), 1.6, 0.7, 0.8); i2 = int(ts * SR); j2 = min(N, i2 + len(x))
            if i2 < N: M[i2:j2] += x[:j2 - i2] * (0.38 if k % 2 else 0.5)
    g = np.ones(N)
    for a, b in drops:
        g = np.where((tt >= a) & (tt < b), 0, g)
        g = np.where(tt >= b, np.minimum(g, np.clip((tt - b) / 1.0, 0, 1) + (tt >= b + 1.0)), g)
    sw = 1 + 0.5 * np.clip((tt - swell_at) / 3, 0, 1)
    fade_in = np.clip(tt / 1.0, 0, 1); fade_out = np.clip((END - tt) / 1.2, 0, 1)
    return (M + P) * g * sw * fade_in * fade_out

sfx = []  # (sound, t, gain, pan)
if name == 'floh':
    sfx += [(boing(0.5, 200, 1100), 0.6, 0.6, 0), (whoosh(0.4), A['trotz'] - 0.2, 0.5, 0)]
    for k in range(6): sfx.append((boing(0.25, 300, 700), A['trotz'] + 0.05 + k * 1.1, 0.25, 0.1))
    sfx += [(whoosh(0.4), A['forscher'] - 0.2, 0.5, 0)]
    for d in (0.6, 0.85, 1.1): sfx.append((tick(), A['forscher'] + 1.3 + d, 0.6, 0))
    sfx += [(thud(), A['forscher'] + 3.0, 0.5, 0)]
    for k in range(10): sfx.append((tick(), A['forscher'] + 3.05 + k * 0.12, 0.35, 0.2))
    for kt in (A['klong1'], A['klong2']): sfx += [(boing(0.32, 250, 900), kt - 0.32, 0.35, 0), (klong(), kt, 0.8, 0)]
    for k in range(int((A['jeder'] - A['hund']) / 0.38)): sfx.append((klong(520 + 60 * (k % 3)), A['hund'] + 0.15 + k * 0.38, 0.22, (k % 2) * 0.4 - 0.2))
    sfx += [(whoosh(0.4), A['jeder'] - 0.2, 0.4, 0)]
    for k in range(3): sfx.append((pop(500 + 200 * k), A['nach'] + k * 0.45, 0.5, 0))
    sfx += [(whoosh(0.8, False), A['glas2'] - 0.8, 0.5, 0.3)]
    sfx += [(whoosh(0.4), A['flohe'] - 0.2, 0.4, 0)]
    for k in range(7): sfx.append((boing(0.3, 250, 600), A['genau'] - 0.3 + k * 1.11, 0.2, 0))
    sfx += [(pop(), A['keinen'], 0.5, 0), (pop(1200), A['nicht'], 0.5, 0)]
    sfx += [(scratch(), A['dumm'] - 0.1, 0.7, 0)]
    sfx += [(whoosh(0.4), A['e1'] - 0.2, 0.4, 0), (pop(), A['e1'] + 0.9, 0.4, 0), (whoosh(0.4), A['e2'] - 0.2, 0.4, 0), (whoosh(0.4), A['e3'] - 0.2, 0.4, 0), (thud(), A['e3'] + 0.85, 0.9, 0)]
    sfx += [(whoosh(0.4), A['seit'] - 0.2, 0.4, 0), (whoosh(0.9, False), A['deckelweg'], 0.4, 0), (pop(700), A['sitzt'], 0.6, 0), (pop(1000), A['wer'] - 0.1, 0.6, 0)]
    sfx += [(whoosh(0.6), A['denn'] - 0.3, 0.4, 0)]
    drops = [(A['dumm'] - 0.05, A['e1'] - 0.3)]; swell = A['denn']
else:
    drops = [(A['dumm'] - 0.05, A['e1'] - 0.3)]; swell = A['denn']
    for s in A.get('_sfx', []): pass
    import importlib.util
    spec = importlib.util.spec_from_file_location('ev', f'/home/user/Www/parabel/tools/sfx_{name}.py'); ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
    sfx += ev.events(A, dict(boing=boing, klong=klong, whoosh=whoosh, pop=pop, thud=thud, tick=tick, scratch=scratch, note=note, mid=mid, rng=rng, SR=SR, env=env))
    drops = getattr(ev, 'DROPS', lambda A: drops)(A)

mus = music(drops, swell)
vol_m = 0.55 if not VOICE else 0.075
L += mus * vol_m; R += mus * vol_m
for x, t0, g, pan in sfx: add(x, t0, g * (0.4 if VOICE else 1.0), pan)
if VOICE:
    v = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'/home/user/Www/parabel/vo/{name}.mp3', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    v = np.frombuffer(v, np.int16) / 32768.0; add(v * 1.6, 0.0, 1.0, 0)
mx = max(np.abs(L).max(), np.abs(R).max()); L /= mx / 0.89; R /= mx / 0.89
st = (np.stack([L, R], 1) * 32767).astype(np.int16)
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
print('Audio', out, round(END, 2), 's')
