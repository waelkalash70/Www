"""Generic compose for the viral POV videos.  usage: python3 compose_viral.py CFG.py OUT.mp4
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
T_END, T_BLACK = cfg["T_END"], cfg["T_BLACK"]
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

def vote_card(age):
    q, a_txt, b_txt = cfg["VOTE"]
    im = Image.new("RGB", (W, H), (8, 6, 8))
    d = ImageDraw.Draw(im)
    a = min(1, age / 0.3)
    fade = lambda c: tuple(int(v * a) for v in c)
    d.text((W / 2, 370), "DU ENTSCHEIDEST", font=font(70), fill=fade(cfg.get("BANNER_COL", (255, 214, 40))), anchor="mm")
    d.multiline_text((W / 2, 570), q, font=font(96), fill=fade((255, 255, 255)), anchor="mm", align="center", spacing=10)
    for i, (k, txt, col) in enumerate((("A", a_txt, (30, 150, 70)), ("B", b_txt, (200, 40, 40)))):
        if age < 0.5 + i * 0.4:
            continue
        y0 = 800 + i * 260
        d.rounded_rectangle((110, y0, W - 110, y0 + 200), radius=40, fill=col, outline=(255, 255, 255), width=6)
        d.ellipse((150, y0 + 40, 270, y0 + 160), fill=(255, 255, 255))
        d.text((210, y0 + 100), k, font=font(90), fill=col, anchor="mm")
        d.text((320, y0 + 100), txt, font=font(64), fill=(255, 255, 255), anchor="lm")
    if age > 1.6:
        d.text((W / 2, 1420), "Schreib A oder B in die Kommentare!", font=font(56), fill=(255, 255, 255), anchor="mm")
        d.text((W / 2, 1510), "Die Mehrheit entscheidet Teil 2.", font=font(50), fill=(200, 200, 200), anchor="mm")
    return im

def caption(d, txt, col, age, y):
    s = 1.12 if age == 0 else 1.0
    d.multiline_text((W / 2, H * y), txt, font=font(int(64 * s)), fill=col, anchor="mm", align="center",
                     stroke_width=7, stroke_fill=(0, 0, 0), spacing=8)

def banner(im, age, title, sub, col=(255, 214, 40)):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    a = min(1, age / 4)
    d.rectangle((0, 150, W, 420), fill=(10, 10, 12, int(225 * a)))
    d.line((0, 420, W, 420), fill=col + (int(255 * a),), width=5)
    d.text((48, 190), title, font=font(96), fill=col + (int(255 * a),), stroke_width=4, stroke_fill=(0, 0, 0))
    if age > 6:
        d.text((48, 320), sub, font=font(58), fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    im.alpha_composite(ov)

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
out[int(T_BLACK * sr):] *= 0.0
A.add(out, A.tone(41, 2.0, 0.002, 0.7) + 0.3 * A.noise(2.0, 6) * np.exp(-np.arange(int(2.0 * sr)) / sr / 0.2), T_BLACK + 0.1, 0.85)
out /= max(1e-6, np.abs(out).max()) / 0.95
with wave.open(WAV, "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
    wf.writeframes((out * 32767).astype(np.int16).tobytes())

# ------------------------------------------------------------------ video
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                       "-r", str(FPS), "-i", "-", "-i", WAV, "-c:v", "libx264", "-preset", "slow", "-b:v", "8M", "-maxrate", "10M", "-bufsize", "12M",
                       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT],
                      stdin=subprocess.PIPE)
CAP_Y = cfg.get("CAP_Y", lambda t: 0.64)
yy, xx = np.mgrid[0:H, 0:W]
VIG = (1.0 - 0.55 * np.clip(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.6)) ** 2, 0, 1) ** 1.3)[..., None]
TINT = np.array(cfg.get("TINT", (0.92, 0.95, 1.08)))
def grade(im, t):
    k = 1.0
    for a0, b0, g in cfg.get("FLICKER", []):
        if a0 <= t < b0:
            k = g
    arr = np.asarray(im).astype(np.float32) * VIG * TINT * k
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
title, sub = cfg["BANNER"]
for f in range(N):
    t = f / FPS
    if t >= T_BLACK:
        im = Image.new("RGB", (W, H), (0, 0, 0)) if t < T_BLACK + 0.1 else vote_card(t - T_BLACK - 0.1)
        ff.stdin.write(im.tobytes())
        continue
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
    im = grade(im, t)
    d = ImageDraw.Draw(im)
    for txt, a, b, col in cfg["CAPS"]:
        if a <= t < b:
            caption(d, txt, col, f - F(a), CAP_Y(t))
    if t < 3.8:
        rgba = im.convert("RGBA")
        banner(rgba, f, title, sub, cfg.get("BANNER_COL", (255, 214, 40)))
        im = rgba.convert("RGB")
    ff.stdin.write(im.tobytes())
ff.stdin.close()
ff.wait()
print("done", OUT)
