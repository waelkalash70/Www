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

# ---------- Musik: spannend/mysteriös (dunkle Synths, pulsierender Bass) ----------
def saw(f, n, harm=10, phase=0.0):
    t = np.arange(n) / SR; x = np.zeros(n)
    for k in range(1, harm + 1):
        if f * k > 9000: break
        x += np.sin(2 * np.pi * f * k * t + phase * k) / k
    return x * 0.55
def music(drops, swell_at, e1=None, build_at=None):
    bpm = 100; beat = 60 / bpm; e8 = beat / 2; bar = 4 * beat
    prog = [50, 46, 43, 45]  # D  Bb  G  A  (Grundtöne, Moll-Feeling: Dm Bb Gm A)
    chords = {50: [50, 53, 57], 46: [46, 50, 53], 43: [43, 46, 50], 45: [45, 49, 52]}
    BASS = np.zeros(N); PAD = np.zeros(N); ARP = np.zeros(N); DR = np.zeros(N)
    nb = int(END / bar) + 2
    for b in range(nb):
        root = prog[b % 4]; t0 = b * bar
        # Pad: verstimmte Sägezähne, weich
        n = int((bar + 0.6) * SR); i = int(t0 * SR)
        if i >= N: break
        x = sum(saw(mid(m) * d, n, 6) for m in chords[root] for d in (0.997, 1.003)) / 6
        tt_ = np.arange(n) / SR; e = np.minimum(1, tt_ / 0.6) * np.minimum(1, np.maximum(0, (bar + 0.6 - tt_) / 0.6))
        j = min(N, i + n); PAD[i:j] += (x * e)[:j - i]
        # Bass: pulsierende Achtel (Sidechain-Gefühl)
        for k in range(8):
            ts = t0 + k * e8; i2 = int(ts * SR); n2 = int(e8 * SR)
            if i2 >= N: break
            xb = saw(mid(root - 12), n2, 7) + 0.6 * np.sin(2 * np.pi * mid(root - 24) * np.arange(n2) / SR)
            eb = np.minimum(1, np.arange(n2) / SR / 0.025) * np.exp(-np.arange(n2) / SR / 0.16)
            j2 = min(N, i2 + n2); BASS[i2:j2] += (xb * eb)[:j2 - i2] * (1.0 if k % 2 == 0 else 0.75)
        # Arp: 16tel, hell, gezupft
        ch = chords[root]; pat = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12, ch[0] + 24, ch[1] + 12, ch[2] + 12]
        for k in range(16):
            ts = t0 + k * beat / 4; i3 = int(ts * SR); n3 = int(0.25 * SR)
            if i3 >= N: break
            m = pat[k % 8]; tt3 = np.arange(n3) / SR
            xa = (np.sin(2 * np.pi * mid(m) * tt3) + 0.3 * np.sin(2 * np.pi * mid(m) * 3 * tt3)) * np.exp(-tt3 / 0.07)
            j3 = min(N, i3 + n3); ARP[i3:j3] += xa[:j3 - i3] * (0.5 if k % 4 else 0.7)
        # Drums: Sub-Kick auf jeder Zählzeit, Hi-Hat auf Offbeats
        for k in range(4):
            ts = t0 + k * beat; i4 = int(ts * SR); n4 = int(0.35 * SR)
            if i4 >= N: break
            tt4 = np.arange(n4) / SR; kk = np.sin(2 * np.pi * (45 + 90 * np.exp(-tt4 / 0.04)) * tt4) * np.exp(-tt4 / 0.18)
            j4 = min(N, i4 + n4); DR[i4:j4] += kk[:j4 - i4] * 0.9
            ih = int((ts + beat / 2) * SR); nh = int(0.05 * SR)
            if ih < N: jh = min(N, ih + nh); DR[ih:jh] += (rng.standard_normal(nh) * np.exp(-np.arange(nh) / SR / 0.012))[:jh - ih] * 0.12
    # Intensität über die Zeit: Start nur Pad+Bass, Arp ab ~3 s, Drums ab ~6 s
    arp_g = np.clip((tt - 2.5) / 1.5, 0, 1); dr_g = np.clip((tt - 5.5) / 1.0, 0, 1)
    if e1 is not None: dr_g = np.where(tt >= e1, np.clip((tt - e1) / 0.3, 0, 1) * 1.15, dr_g)
    M = BASS * 0.55 + PAD * 0.32 + ARP * 0.16 * arp_g + DR * 0.55 * dr_g
    # Riser vor dem Drop
    g = np.ones(N); DRN = np.zeros(N)
    for a, b in drops:
        n = int(1.2 * SR); i = int((a - 1.2) * SR)
        if i > 0:
            ttr = np.arange(n) / SR; fr = 200 + 2500 * (ttr / 1.2) ** 2
            r = (rng.standard_normal(n) * 0.25 + np.sin(2 * np.pi * np.cumsum(fr) / SR) * 0.15) * (ttr / 1.2) ** 2
            M[i:i + n] += r[:max(0, min(n, N - i))]
        # Drop: nur tiefer Drone während der Pause
        g = np.where((tt >= a) & (tt < b), 0.0, g)
        g = np.where(tt >= b, np.minimum(g, np.clip((tt - b) / 0.4, 0, 1) + (tt >= b + 0.4)), g)
        n = int((b - a + 0.5) * SR); i = int(a * SR); ttd = np.arange(n) / SR
        dr = (np.sin(2 * np.pi * mid(26) * ttd) + 0.5 * np.sin(2 * np.pi * mid(38) * 1.002 * ttd)) * np.exp(-ttd / 2.5) * 0.5
        hit = np.sin(2 * np.pi * (40 + 60 * np.exp(-ttd / 0.05)) * ttd) * np.exp(-ttd / 0.5) * 1.2
        j = min(N, i + n); DRN[i:j] += (dr + hit)[:j - i] * 0.9
    sw = 1 + 0.45 * np.clip((tt - swell_at) / 2.5, 0, 1)
    fade_in = np.clip(tt / 0.6, 0, 1); fade_out = np.clip((END - tt) / 1.4, 0, 1)
    return (M * g * sw + DRN) * fade_in * fade_out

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

mus = music(drops, swell, A.get('e1'))
vol_m = 0.55 if not VOICE else 0.085
L += mus * vol_m; R += mus * vol_m
for x, t0, g, pan in sfx: add(x, t0, g * (0.4 if VOICE else 1.0), pan)
if VOICE:
    v = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'/home/user/Www/parabel/vo/{name}.mp3', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    v = np.frombuffer(v, np.int16) / 32768.0; add(v * 1.6, 0.0, 1.0, 0)
mx = max(np.abs(L).max(), np.abs(R).max()); L /= mx / 0.89; R /= mx / 0.89
st = (np.stack([L, R], 1) * 32767).astype(np.int16)
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
print('Audio', out, round(END, 2), 's')
