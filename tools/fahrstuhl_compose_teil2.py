"""Long version (~60 s, 24 fps) of 'Der Fahrstuhl-Deal' Teil 1: ElevenLabs voices + SFX, captions, POV effects.
usage: python3 compose3.py OUT.mp4"""
import numpy as np, subprocess, sys, os, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "../frames_t2/f_%04d.png")
VOICE = "/home/user/Www/audio/fahrstuhl_teil2/%s.mp3"
OUT = sys.argv[1]
FPS = 24
T_END = 43.5
N = int(T_END * FPS)
W, H = 1080, 1920
FONT = os.path.join(HERE, "../fonts/Fredoka-Bold.ttf")
WAV = os.path.join(HERE, "../audio_t2.wav")
F = lambda t: int(round(t * FPS))

# voice line -> start time (s)
VO = {"01": 1.4, "02": 4.0, "03": 9.2, "04": 13.0, "05": 17.6, "06": 25.8, "07": 32.4, "08": 35.6}
WHITE, YELLOW = (255, 255, 255), (255, 214, 40)
CAPS = [("Er hat… gesprochen.", 1.4, 3.7, WHITE),
        ("Nummer null-zwei-neun.", 4.2, 7.0, YELLOW), ("Ausgeschieden.", 7.6, 8.9, YELLOW),
        ("Wo ist er hin?", 9.3, 10.6, WHITE), ("Eben saß er noch da…", 10.6, 12.5, WHITE),
        ("Siebzehn schaut mich an…", 13.3, 15.05, WHITE), ("…und legt den Finger\nauf die Lippen.", 15.05, 17.2, WHITE),
        ("Noch neun Minuten.", 17.9, 20.7, YELLOW), ("Wer den Raum verlässt…", 20.7, 22.6, YELLOW),
        ("…verliert ebenfalls.", 22.6, 24.3, YELLOW),
        ("Schreiben…", 26.1, 27.1, WHITE), ("…ist nicht sprechen.", 27.1, 28.7, WHITE),
        ("Hinter mir ist doch nur…", 32.5, 34.05, WHITE), ("…die Wand.", 34.05, 35.2, WHITE),
        ("Spiel zwei…", 35.8, 38.05, YELLOW), ("…hat bereits begonnen.", 38.05, 40.25, YELLOW)]
BLACK_RANGES = [(0.0, 1.0), (40.3, 99)]
BANNERS = [(7.6, 12.6, "029", "Ausgeschieden.", (255, 60, 50)), (17.4, 24.4, "SPIEL 1", "Wer spricht, verliert.", (255, 214, 40))]

def font(sz):
    return ImageFont.truetype(FONT, sz)

def caption(d, txt, col, age, y):
    s = 1.12 if age == 0 else 1.0
    d.multiline_text((W / 2, H * y), txt, font=font(int(64 * s)), fill=col, anchor="mm", align="center",
                     stroke_width=7, stroke_fill=(0, 0, 0), spacing=8)

def banner(im, age, title, sub, col):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    a = min(1, age / 4)
    d.rectangle((0, 150, W, 420), fill=(10, 10, 12, int(225 * a)))
    d.line((0, 420, W, 420), fill=col + (int(255 * a),), width=5)
    d.text((48, 190), title, font=font(96), fill=col + (int(255 * a),), stroke_width=4, stroke_fill=(0, 0, 0))
    if age > 6:
        d.text((48, 320), sub, font=font(60), fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    im.alpha_composite(ov)

rng = np.random.default_rng(0)
grain_tiles = [Image.fromarray((rng.normal(0, 9, (H // 2, W // 2))).clip(-30, 30).astype(np.int16).astype(np.uint8))
               for _ in range(4)]
yy, xx = np.mgrid[0:H, 0:W]
vig = (1 - 0.38 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) ** 1.4).clip(0.45, 1)[..., None]

def fx(arr, f):
    g = np.asarray(grain_tiles[f % 4].resize((W, H))).astype(np.int8).astype(np.float32)[..., None]
    return (arr.astype(np.float32) * vig + g).clip(0, 255).astype(np.uint8)

def eyelids(im, open_frac):
    d = ImageDraw.Draw(im)
    h = int(H / 2 * (1 - open_frac))
    if h > 0:
        d.rectangle((0, 0, W, max(0, h - 100)), fill=(0, 0, 0))
        d.ellipse((-W * 0.3, h - 200, W * 1.3, h), fill=(0, 0, 0))
        d.rectangle((0, min(H, H - h + 100), W, H), fill=(0, 0, 0))
        d.ellipse((-W * 0.3, H - h, W * 1.3, H - h + 200), fill=(0, 0, 0))

def blink_open(t):
    seq = [(27.0, 0.0), (27.4, 0.35), (27.7, 0.1), (28.0, 0.0), (28.4, 0.6), (28.7, 0.45), (29.2, 1.0)]
    for (a, va), (b, vb) in zip(seq, seq[1:]):
        if a <= t < b:
            return va + (vb - va) * (t - a) / (b - a)
    return 1.0 if t >= 29.2 else 0.0

def load_voice(n, sr):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", VOICE % n, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
    return x / max(1e-6, np.abs(x).max()) * 0.9

def make_audio():
    sr = 44100
    n_all = int(sr * (T_END + 0.3))
    sfx = np.zeros(n_all)
    vo = np.zeros(n_all)
    r = np.random.default_rng(3)
    def add(buf, sig, at, g=1.0):
        i = int(at * sr); j = min(n_all, i + len(sig))
        if 0 <= i < n_all:
            buf[i:j] += g * sig[: j - i]
    def tone(f, dur, a=0.005, d=0.3):
        x = np.arange(int(dur * sr)) / sr
        return np.sin(2 * np.pi * f * x) * np.minimum(x / a, 1) * np.exp(-x / d)
    def noise(dur, smooth=1):
        n = r.standard_normal(int(dur * sr))
        return np.convolve(n, np.ones(smooth) / smooth, "same") if smooth > 1 else n
    x = np.arange(n_all) / sr
    drone = 0.05 * np.sin(2 * np.pi * 55 * x) + 0.03 * np.sin(2 * np.pi * 82.4 * x + 0.5 * np.sin(2 * np.pi * 0.2 * x))
    drone *= np.clip(0.35 + x / T_END, 0, 1.2)
    sfx += drone + 0.006 * noise(T_END + 0.3, 40)[:n_all]
    # light buzz on at 1.0, PA chime at 3.8
    for t in (1.0, 1.15, 1.3):
        add(sfx, np.sign(np.sin(2 * np.pi * 120 * np.arange(int(0.08 * sr)) / sr)) * 0.5, t, 0.15)
    for k, f in enumerate((659, 523, 392)):
        add(sfx, tone(f, 0.7, d=0.35), 3.8 + k * 0.2, 0.22)
    add(sfx, tone(38, 1.8, 0.002, 0.6), 7.6, 0.8)
    # clock ticks during countdown
    for k in range(7):
        add(sfx, tone(2400, 0.04, 0.0005, 0.01) + 0.5 * noise(0.04) * np.exp(-np.arange(int(0.04 * sr)) / sr / 0.005), 17.4 + k, 0.3)
    # phone vibration + pings + send swoosh
    add(sfx, np.sign(np.sin(2 * np.pi * 150 * np.arange(int(0.45 * sr)) / sr)) * 0.3, 24.4, 0.35)
    for t in (25.0, 30.6):
        add(sfx, tone(1318, 0.25, d=0.12) + 0.6 * tone(1760, 0.25, d=0.1), t, 0.25)
    xs = np.arange(int(0.3 * sr)) / sr
    add(sfx, np.sin(2 * np.pi * (600 + 1400 * xs / xs[-1]) * xs) * np.exp(-xs / 0.1), 29.4, 0.15)
    # heartbeat while turning around
    t = 31.6
    while t < 35.4:
        add(sfx, tone(55, 0.15, 0.002, 0.04), t, 0.8)
        add(sfx, tone(50, 0.15, 0.002, 0.04), t + 0.18, 0.6)
        t += 0.6
    # door creak
    xs = np.arange(int(3.4 * sr)) / sr
    creak = np.sin(2 * np.pi * (180 + 60 * np.sin(2 * np.pi * 1.3 * xs)) * xs) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 23 * xs)))
    add(sfx, creak * np.minimum(xs / 0.3, 1) * np.exp(-xs / 2.5), 36.5, 0.25)
    # voices
    for n, t0 in VO.items():
        add(vo, load_voice(n, sr), t0, 1.0)
    out = 0.55 * sfx / max(1e-6, np.abs(sfx).max()) + vo
    out[int(40.3 * sr):] *= 0.0
    add(out, tone(41, 2.0, 0.002, 0.7) + 0.3 * noise(2.0, 6) * np.exp(-np.arange(int(2.0 * sr)) / sr / 0.2), 40.9, 0.85)
    out /= max(1e-6, np.abs(out).max()) / 0.95
    with wave.open(WAV, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((out * 32767).astype(np.int16).tobytes())

make_audio()
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                       "-r", str(FPS), "-i", "-", "-i", WAV, "-c:v", "libx264", "-preset", "slow", "-b:v", "6M", "-maxrate", "8M", "-bufsize", "12M",
                       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT],
                      stdin=subprocess.PIPE)
for f in range(N):
    t = f / FPS
    if any(a <= t < b for a, b in BLACK_RANGES):
        im = Image.new("RGB", (W, H), (0, 0, 0))
        if t >= 40.9:
            d = ImageDraw.Draw(im)
            a = min(1, (t - 40.9) / 0.3)
            d.text((W / 2, H * 0.44), "TEIL 3", font=font(150), fill=(int(220 * a), int(30 * a), int(30 * a)), anchor="mm")
            d.text((W / 2, H * 0.53), "folgt…", font=font(70), fill=(int(230 * a),) * 3, anchor="mm")
        ff.stdin.write(im.tobytes())
        continue
    src = f if os.path.exists(FR % f) else f - 1  # rendered "on twos"
    im = Image.open(FR % src).convert("RGB").resize((W, H), Image.LANCZOS)
    if any(a <= t < a + 0.08 for a in (1.0, 1.15, 1.3)):
        im = Image.eval(im, lambda v: v // 4)
    im = Image.fromarray(fx(np.asarray(im), f))
    d = ImageDraw.Draw(im)
    for txt, a, b, col in CAPS:
        if a <= t < b:
            caption(d, txt, col, f - F(a), 0.8 if 24.4 <= t < 32.0 else 0.64)
    for a0, b0, ti, su, co in BANNERS:
        if a0 <= t < b0:
            rgba = im.convert("RGBA")
            banner(rgba, f - F(a0), ti, su, co)
            im = rgba.convert("RGB")
    ff.stdin.write(im.tobytes())
ff.stdin.close()
ff.wait()
