"""Compose for the In-this-town trend videos (word-pop captions, no banner/vote).  usage: python3 compose_viral.py CFG.py OUT.mp4
CFG defines: FRAMES (dir name), VOICE (pattern), VO, CAPS, T_BLACK, T_END, BANNER (title, sub), VOTE (question, A, B),
CAP_Y(t) optional, sfx(A) function that adds sound effects with the helpers in A."""
import numpy as np, subprocess, sys, os, wave
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
cfg = {}
exec(open(os.path.join(HERE, sys.argv[1])).read(), cfg)
OUT = sys.argv[2]
FR = os.path.join(HERE, "../%s/f_%%04d.png" % cfg["FRAMES"])
FPS, W, H = 24, 1080, 1920
T_END = cfg["T_END"]
N = int(T_END * FPS)
FONT = os.path.join(HERE, "../fonts/Fredoka-Bold.ttf")
WAV = os.path.join(HERE, "../audio_%s.wav" % cfg["FRAMES"])
F = lambda t: int(round(t * FPS))
WHITE, YELLOW, BLUE = (255, 255, 255), (255, 214, 40), (130, 205, 255)
_f = {}
def font(sz):
    if sz not in _f:
        _f[sz] = ImageFont.truetype(FONT, sz)
    return _f[sz]

def caption(im, txt, col, age, size, y):
    s = {0: 1.35, 1: 1.18, 2: 1.06}.get(age, 1.0)
    d = ImageDraw.Draw(im)
    d.multiline_text((W / 2, H * y), txt, font=font(int(size * s)), fill=col, anchor="mm", align="center",
                     stroke_width=max(8, int(size * s * 0.11)), stroke_fill=(0, 0, 0), spacing=6)

# ------------------------------------------------------------------ audio
sr = 44100
n_all = int(sr * (T_END + 0.3))
r = np.random.default_rng(3)
class A:
    sr = sr; n_all = n_all; rng = r
    sfx = np.zeros(n_all); vo = np.zeros(n_all); music = np.zeros(n_all)
    @staticmethod
    def add(buf, sig, at, g=1.0):
        i = int(at * sr); j = min(n_all, i + len(sig))
        if 0 <= i < n_all:
            buf[i:j] += g * sig[: j - i]
    @staticmethod
    def tone(f, dur, a=0.005, d=0.3):
        x = np.arange(int(dur * sr)) / sr
        return np.sin(2 * np.pi * f * x) * np.minimum(x / a, 1) * np.exp(-x / d)
    @staticmethod
    def noise(dur, smooth=1):
        n = r.standard_normal(int(dur * sr))
        return np.convolve(n, np.ones(smooth) / smooth, "same") if smooth > 1 else n
    @staticmethod
    def bell(f, dur=0.6):
        return sum(A.tone(f * m, dur, 0.002, dur * 0.4 / m ** 0.5) * g for m, g in ((1, 1), (2.76, 0.4), (5.4, 0.2)))
    @staticmethod
    def jingle(at, dur, g=0.3):
        t = at
        rr = np.random.default_rng(int(at * 100))
        while t < at + dur:
            for k in range(3):
                A.add(A.sfx, A.tone(rr.uniform(2600, 4800), 0.12, 0.001, 0.035), t + rr.uniform(0, 0.05), g * rr.uniform(0.5, 1))
            t += rr.uniform(0.11, 0.2)
    @staticmethod
    def whoosh(at, dur=0.5, g=0.4):
        x = np.arange(int(dur * sr)) / sr
        A.add(A.sfx, A.noise(dur, 30)[: len(x)] * np.sin(np.pi * x / dur) ** 2, at, g)

def _kick():
    x = np.arange(int(0.28 * sr)) / sr
    f = 45 + 95 * np.exp(-x / 0.04)
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-x / 0.12)
def _clap():
    n = A.noise(0.18, 3)
    x = np.arange(len(n)) / sr
    return n * np.exp(-x / 0.05) * 0.6
def _hat():
    n = np.diff(A.noise(0.05, 1), prepend=0)
    x = np.arange(len(n)) / sr
    return n * np.exp(-x / 0.012) * 0.25
def _pluck(f, dur=0.22):
    return A.tone(f, dur, 0.002, 0.08) + 0.35 * A.tone(f * 2, dur, 0.002, 0.05) + 0.15 * A.tone(f * 3, dur, 0.002, 0.03)
def beat(t0, t1, bpm=124, drop=()):
    """original upbeat trend loop: kick / clap / hats / bass / pluck hook"""
    b = 60.0 / bpm
    roots = [130.8, 98.0, 110.0, 87.3]
    hook = [0, 2, 4, 2, 7, 4, 2, 0, 0, 2, 4, 7, 9, 7, 4, 2]
    scale = [523.3, 587.3, 659.3, 698.5, 784.0, 880.0, 987.8, 1046.5, 1174.7, 1318.5]
    i = 0
    t = t0
    while t < t1:
        bar = int(i // 8)
        quiet = any(a <= t < c for a, c in drop)
        if i % 2 == 0:
            A.add(A.music, _kick(), t, 0.0 if quiet else 1.0)
        if i % 4 == 2:
            A.add(A.music, _clap(), t, 0.0 if quiet else 0.8)
        A.add(A.music, _hat(), t + (0.0 if i % 2 == 0 else 0.02), 0.5)
        r = roots[bar % 4]
        if i % 2 == 1:
            A.add(A.music, A.tone(r, b * 0.45, 0.004, 0.15) + 0.4 * A.tone(r * 2, b * 0.45, 0.004, 0.1), t, 0.0 if quiet else 0.8)
        n = hook[i % 16]
        if (i % 16) not in (3, 11, 15):
            A.add(A.music, _pluck(scale[n % len(scale)]), t, 0.0 if quiet else 0.35)
        t += b / 2
        i += 1
def thump(t, g=0.9):
    x = np.arange(int(0.18 * sr)) / sr
    f = 70 + 160 * np.exp(-x / 0.02)
    A.add(A.sfx, (np.sin(2 * np.pi * np.cumsum(f) / sr) + 0.4 * A.noise(0.18, 3)[: len(x)] * np.exp(-x / 0.015)) * np.exp(-x / 0.06), t, g)
def boing(t, f0=180, f1=520, dur=0.45, g=0.4):
    x = np.arange(int(dur * sr)) / sr
    f = f0 + (f1 - f0) * (1 - np.exp(-x / 0.06)) + 25 * np.sin(2 * np.pi * 14 * x)
    A.add(A.sfx, np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-x / (dur * 0.5)), t, g)
def ping(t, f=1568, g=0.25):
    A.add(A.sfx, A.bell(f, 0.35) + 0.6 * A.bell(f * 1.5, 0.35), t, g)
def wuff(t, g=0.8, pitch=1.0):
    for k, (dt, f0) in enumerate(((0.0, 330), (0.2, 300))):
        dur = 0.16
        x = np.arange(int(dur * sr)) / sr
        f = pitch * (f0 * (1 + 0.6 * np.exp(-x / 0.03)))
        body = np.sign(np.sin(2 * np.pi * np.cumsum(f) / sr)) * 0.5 + np.sin(2 * np.pi * np.cumsum(f * 2) / sr) * 0.3
        env = np.minimum(x / 0.008, 1) * np.exp(-x / 0.05)
        sig = (body + 0.6 * A.noise(dur, 2)[: len(x)]) * env
        sig = np.convolve(sig, np.ones(6) / 6, "same")
        A.add(A.sfx, sig, t + dt, g)
A.beat, A.thump, A.boing, A.ping, A.wuff = staticmethod(beat), staticmethod(thump), staticmethod(boing), staticmethod(ping), staticmethod(wuff)

def load_voice(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
    return x / max(1e-6, np.abs(x).max()) * 0.9

cfg["sfx"](A)
for n, t0 in cfg["VO"].items():
    A.add(A.vo, load_voice(cfg["VOICE"] % n), t0, 1.0)
sfx = A.sfx / max(1e-6, np.abs(A.sfx).max())
mus = A.music / max(1e-6, np.abs(A.music).max())
out = cfg.get("SFX_GAIN", 0.4) * sfx + cfg.get("MUSIC_GAIN", 0.12) * mus + A.vo
fo = int((T_END - 0.35) * sr)
out[fo:] *= np.linspace(1, 0, len(out) - fo)
out /= max(1e-6, np.abs(out).max()) / 0.95
with wave.open(WAV, "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
    wf.writeframes((out * 32767).astype(np.int16).tobytes())

# ------------------------------------------------------------------ video
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                       "-r", str(FPS), "-i", "-", "-i", WAV, "-c:v", "libx264", "-preset", "slow", "-b:v", "8M", "-maxrate", "10M", "-bufsize", "12M",
                       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT],
                      stdin=subprocess.PIPE)
CAP_Y = cfg.get("CAP_Y", lambda t: 0.70)
for f in range(N):
    t = f / FPS
    src = f
    while not os.path.exists(FR % src):
        src -= 1
    im = Image.open(FR % src).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    for a0, b0 in cfg.get("SHAKE", []):
        if a0 <= t < b0:
            dx, dy = np.random.default_rng(f).integers(-24, 25, 2)
            im = im.transform((W, H), Image.AFFINE, (1, 0, dx, 0, 1, dy)).crop((30, 30, W - 30, H - 30)).resize((W, H))
    for txt, a, b, col, size in cfg["CAPS"]:
        if a <= t < b:
            caption(im, txt, col, f - F(a), size, CAP_Y(t))
    ff.stdin.write(im.tobytes())
ff.stdin.close()
ff.wait()
print("done", OUT)
