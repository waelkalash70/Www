"""Captions, POV effects (blink, blackouts), rule banner, end card, comic grain + synth sound design."""
import numpy as np, subprocess, sys, os, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "../frames2/f_%04d.png")
OUT = sys.argv[1]
N = 471
FPS = 30
W, H = 1080, 1920
FONT = os.path.join(HERE, "../fonts/Fredoka-Bold.ttf")
WAV = os.path.join(HERE, "../audio2.wav")

WHITE, YELLOW = (255, 255, 255), (255, 214, 40)
CAPS = [("Wer schreibt mir das?!", 0, 28, WHITE), ("10.000 €…?", 30, 58, WHITE),
        ("Okay… nur kurz gucken.", 62, 92, WHITE), ("Seit wann hat das Haus\neinen Keller?", 112, 140, WHITE),
        ("Minus 27?!", 150, 176, WHITE), ("Wo… wo bin ich?", 205, 238, WHITE),
        ("Wer sind die alle…?", 242, 283, WHITE), ("Hey… weißt du, wo—", 392, 432, YELLOW)]

def font(sz):
    return ImageFont.truetype(FONT, sz)

def caption(d, txt, col, age, y=0.64):
    s = 1.12 if age == 0 else 1.0
    d.multiline_text((W / 2, H * y), txt, font=font(int(66 * s)), fill=col, anchor="mm", align="center",
                     stroke_width=7, stroke_fill=(0, 0, 0), spacing=8)

def banner(im, age):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    a = min(1, age / 4)
    d.rectangle((0, 150, W, 420), fill=(10, 10, 12, int(225 * a)))
    d.line((0, 420, W, 420), fill=(255, 214, 40, int(255 * a)), width=5)
    d.text((48, 190), "SPIEL 1", font=font(96), fill=(255, 214, 40, int(255 * a)), stroke_width=4, stroke_fill=(0, 0, 0))
    if age > 10:
        d.text((48, 320), "Wer zuerst spricht, verliert.", font=font(60), fill=(255, 255, 255, 255),
               stroke_width=4, stroke_fill=(0, 0, 0))
    im.alpha_composite(ov)

rng = np.random.default_rng(0)
grain_tiles = [Image.fromarray((rng.normal(0, 9, (H // 2, W // 2))).clip(-30, 30).astype(np.int16).astype(np.uint8))
               for _ in range(4)]
yy, xx = np.mgrid[0:H, 0:W]
vig = (1 - 0.38 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) ** 1.4).clip(0.45, 1)[..., None]

def fx(arr, f):
    # paper grain + vignette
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

def blink_open(f):
    # 188..230 wake up: closed -> half -> closed -> open
    seq = [(188, 0.0), (196, 0.35), (202, 0.1), (208, 0.0), (216, 0.6), (222, 0.45), (232, 1.0)]
    for (a, va), (b, vb) in zip(seq, seq[1:]):
        if a <= f < b:
            return va + (vb - va) * (f - a) / (b - a)
    return 1.0 if f >= 232 else 0.0

def make_audio():
    sr = 44100
    T = N / FPS + 0.2
    n_all = int(sr * T)
    out = np.zeros(n_all)
    r = np.random.default_rng(3)
    def add(sig, at, g=1.0):
        i = int(at * sr); j = min(n_all, i + len(sig))
        if i < n_all:
            out[i:j] += g * sig[: j - i]
    def tone(f, dur, a=0.005, d=0.3):
        x = np.arange(int(dur * sr)) / sr
        return np.sin(2 * np.pi * f * x) * np.minimum(x / a, 1) * np.exp(-x / d)
    def noise(dur, smooth=1):
        n = r.standard_normal(int(dur * sr))
        return np.convolve(n, np.ones(smooth) / smooth, "same") if smooth > 1 else n
    t = lambda fr: fr / FPS
    # room tone + low drone throughout (tension rises)
    x = np.arange(n_all) / sr
    drone = 0.05 * np.sin(2 * np.pi * 55 * x) + 0.03 * np.sin(2 * np.pi * 82.4 * x + 0.5 * np.sin(2 * np.pi * 0.2 * x))
    drone *= np.clip(0.4 + x / T, 0, 1.2)
    out += drone + 0.006 * noise(T, 40)[:n_all]
    # message pings
    for fr in (2, 31, 61):
        add(tone(1318, 0.25, d=0.12) + 0.6 * tone(1760, 0.25, d=0.1), t(fr) + 0.0, 0.25)
    add(tone(880, 0.12, d=0.05), t(61) + 0.1, 0.2)
    # elevator ding + doors + motor
    add(tone(1046, 1.2, d=0.5) + 0.5 * tone(1568, 1.2, d=0.4), t(93), 0.3)
    add(noise(0.6, 60) * np.linspace(0.2, 1, int(0.6 * sr)), t(96), 0.4)
    add(tone(60, 0.4, 0.001, 0.08) + 0.3 * noise(0.4, 20) * np.exp(-np.arange(int(0.4 * sr)) / sr / 0.05), t(112), 0.8)
    xs = np.arange(int(t(176 - 112) * sr)) / sr
    motor = (0.5 * np.sin(2 * np.pi * (45 + 25 * xs / xs[-1]) * xs) + 0.2 * noise(len(xs) / sr, 30)[: len(xs)]) * 0.3
    add(motor, t(112))
    for fr in (114, 122, 128, 133, 138, 143, 148, 153):
        add(tone(1400, 0.08, d=0.03), t(fr), 0.12)
    # flicker buzz
    for fr in (158, 163, 167, 171):
        add(np.sign(np.sin(2 * np.pi * 120 * np.arange(int(0.08 * sr)) / sr)) * 0.5, t(fr), 0.15)
    # blackout impact + silence then tinnitus
    out[int(t(176) * sr):int(t(188) * sr)] *= 0.05
    add(tone(45, 1.5, 0.001, 0.4) + 0.4 * noise(1.5, 10) * np.exp(-np.arange(int(1.5 * sr)) / sr / 0.1), t(176), 1.0)
    xs = np.arange(int(2.0 * sr)) / sr
    add(np.sin(2 * np.pi * 6200 * xs) * np.exp(-xs / 0.9) * 0.1, t(188))
    # PA chime + boom on rule
    for k, f in enumerate((659, 523, 392)):
        add(tone(f, 0.7, d=0.35), t(290) + k * 0.22, 0.25)
    add(tone(38, 2.0, 0.002, 0.7) + 0.2 * tone(76, 2.0, 0.002, 0.5), t(308), 1.0)
    # heartbeat before neighbour speaks
    for fr in range(370, 432, 18):
        add(tone(55, 0.15, 0.002, 0.04), t(fr), 0.8)
        add(tone(50, 0.15, 0.002, 0.04), t(fr) + 0.18, 0.6)
    # BUZZER at 432 then silence, then sting on end card
    xs = np.arange(int(0.55 * sr)) / sr
    buzz = np.sign(np.sin(2 * np.pi * 220 * xs)) * 0.6 + np.sign(np.sin(2 * np.pi * 233 * xs)) * 0.4
    out[int(t(432) * sr):] *= 0.0
    add(buzz, t(432), 0.5)
    add(tone(41, 1.6, 0.002, 0.6) + 0.3 * noise(1.6, 6) * np.exp(-np.arange(int(1.6 * sr)) / sr / 0.2), t(445), 0.9)
    out /= max(1e-6, np.abs(out).max()) / 0.9
    with wave.open(WAV, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((out * 32767).astype(np.int16).tobytes())

make_audio()
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                       "-r", str(FPS), "-i", "-", "-i", WAV, "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT],
                      stdin=subprocess.PIPE)
for f in range(N):
    if f >= 432 or 176 <= f < 188:
        im = Image.new("RGB", (W, H), (0, 0, 0))
        if f >= 445:
            d = ImageDraw.Draw(im)
            a = min(1, (f - 445) / 6)
            d.text((W / 2, H * 0.44), "TEIL 2", font=font(150), fill=(int(220 * a), int(30 * a), int(30 * a)), anchor="mm")
            d.text((W / 2, H * 0.53), "folgt…", font=font(70), fill=(int(230 * a),) * 3, anchor="mm")
        ff.stdin.write(im.tobytes())
        continue
    im = Image.open(FR % f).convert("RGB").resize((W, H), Image.LANCZOS)
    if 188 <= f < 240:  # wake-up blur
        im = im.filter(ImageFilter.GaussianBlur(max(0, 14 * (1 - (f - 188) / 50))))
    if f in (159, 160, 164, 165, 168, 169):  # flicker darkness
        im = Image.eval(im, lambda v: v // 4)
    im = Image.fromarray(fx(np.asarray(im), f))
    if 188 <= f < 232:
        eyelids(im, blink_open(f))
    d = ImageDraw.Draw(im)
    for txt, a, b, col in CAPS:
        if a <= f < b:
            caption(d, txt, col, f - a, 0.8 if f < 92 else 0.64)
    if 300 <= f < 432:
        rgba = im.convert("RGBA")
        banner(rgba, f - 300)
        im = rgba.convert("RGB")
    ff.stdin.write(im.tobytes())
ff.stdin.close()
ff.wait()
