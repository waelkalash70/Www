"""Long version (~60 s, 24 fps) of 'Der Fahrstuhl-Deal' Teil 1: ElevenLabs voices + SFX, captions, POV effects.
usage: python3 compose3.py OUT.mp4"""
import numpy as np, subprocess, sys, os, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "../frames3/f_%04d.png")
VOICE = "/home/user/Www/audio/fahrstuhl_teil1/%s.mp3"
OUT = sys.argv[1]
FPS = 24
T_END = 60.0
N = int(T_END * FPS)
W, H = 1080, 1920
FONT = os.path.join(HERE, "../fonts/Fredoka-Bold.ttf")
WAV = os.path.join(HERE, "../audio3.wav")
F = lambda t: int(round(t * FPS))

# voice line -> start time (s)
VO = {"01": 0.3, "02": 4.5, "03": 7.8, "04": 11.8, "05": 17.05, "06": 23.3, "07": 27.5, "08": 30.3,
      "09": 34.0, "10": 38.6, "11": 45.1, "12": 51.8, "13": 55.1}
WHITE, YELLOW = (255, 255, 255), (255, 214, 40)
CAPS = [("Viertel vor zwölf…", 0.3, 2.0, WHITE), ("…wer schreibt mir\njetzt noch?", 2.0, 4.2, WHITE),
        ("Sehr witzig.", 4.5, 6.4, WHITE), ("Moment…", 7.8, 8.9, WHITE),
        ("Woher weiß der, dass wir\neinen Fahrstuhl haben?", 8.9, 11.55, WHITE),
        ("Okay. Nur kurz gucken.", 11.8, 13.6, WHITE), ("Dann fahr ich\nwieder hoch.", 13.6, 15.7, WHITE),
        ("Minus fünf?", 17.05, 18.5, WHITE), ("Minus dreizehn?!", 18.5, 20.3, WHITE),
        ("Unser Haus hat doch\ngar keinen Keller…", 20.3, 22.4, WHITE), ("Nein, nein, NEIN—", 23.3, 25.8, WHITE),
        ("Wo… wo bin ich?", 27.5, 29.95, WHITE), ("Warum haben alle…\nNummern auf dem Rücken?", 30.3, 33.7, WHITE),
        ("031…", 34.0, 35.5, WHITE), ("…das… bin ich.", 35.5, 37.9, WHITE),
        ("Willkommen.", 38.6, 39.95, YELLOW), ("Ihr habt alle zugestimmt.", 39.95, 42.95, YELLOW),
        ("Ihr wurdet bezahlt.", 42.95, 45.0, YELLOW), ("Spiel eins beginnt jetzt.", 45.1, 48.65, YELLOW),
        ("Wer zuerst spricht…", 48.72, 50.35, YELLOW), ("…verliert.", 50.35, 51.55, YELLOW),
        ("Nicht reden.", 51.8, 53.3, WHITE), ("Einfach… nicht reden.", 53.3, 55.0, WHITE),
        ("Hey…", 55.1, 56.05, YELLOW), ("…weißt du, wo—", 56.05, 57.15, YELLOW)]
BLACK_RANGES = [(25.8, 27.0), (57.15, 99)]
BANNER = (48.72, 57.15)

def font(sz):
    return ImageFont.truetype(FONT, sz)

def caption(d, txt, col, age, y):
    s = 1.12 if age == 0 else 1.0
    d.multiline_text((W / 2, H * y), txt, font=font(int(64 * s)), fill=col, anchor="mm", align="center",
                     stroke_width=7, stroke_fill=(0, 0, 0), spacing=8)

def banner(im, age):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    a = min(1, age / 4)
    d.rectangle((0, 150, W, 420), fill=(10, 10, 12, int(225 * a)))
    d.line((0, 420, W, 420), fill=(255, 214, 40, int(255 * a)), width=5)
    d.text((48, 190), "SPIEL 1", font=font(96), fill=(255, 214, 40, int(255 * a)), stroke_width=4, stroke_fill=(0, 0, 0))
    if age > 8:
        d.text((48, 320), "Wer zuerst spricht, verliert.", font=font(60), fill=(255, 255, 255, 255),
               stroke_width=4, stroke_fill=(0, 0, 0))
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
    # phone: vibration at start + pings
    add(sfx, np.sign(np.sin(2 * np.pi * 150 * np.arange(int(0.35 * sr)) / sr)) * 0.3, 0.0, 0.3)
    for t in (4.1, 6.5, 7.3):
        add(sfx, tone(1318, 0.25, d=0.12) + 0.6 * tone(1760, 0.25, d=0.1), t, 0.25)
    # elevator
    add(sfx, tone(1046, 1.2, d=0.5) + 0.5 * tone(1568, 1.2, d=0.4), 11.6, 0.3)
    add(sfx, noise(0.9, 60) * np.linspace(0.2, 1, int(0.9 * sr)), 14.7, 0.4)
    add(sfx, tone(60, 0.4, 0.001, 0.08) + 0.3 * noise(0.4, 20) * np.exp(-np.arange(int(0.4 * sr)) / sr / 0.05), 15.6, 0.8)
    xs = np.arange(int((25.8 - 15.6) * sr)) / sr
    motor = (0.5 * np.sin(2 * np.pi * (45 + 30 * xs / xs[-1]) * xs) + 0.2 * noise(len(xs) / sr + 0.01, 30)[: len(xs)]) * 0.3
    add(sfx, motor, 15.6)
    for t in (16.2, 16.5, 16.75, 17.0, 17.9, 18.55, 22.3, 22.8):
        add(sfx, tone(1400, 0.08, d=0.03), t, 0.12)
    for t in (23.15, 23.7, 24.3, 24.8):
        add(sfx, np.sign(np.sin(2 * np.pi * 120 * np.arange(int(0.1 * sr)) / sr)) * 0.5, t, 0.15)
    sfx[int(25.8 * sr):int(27.0 * sr)] *= 0.05
    add(sfx, tone(45, 1.5, 0.001, 0.4) + 0.4 * noise(1.5, 10) * np.exp(-np.arange(int(1.5 * sr)) / sr / 0.1), 25.8, 1.0)
    xs = np.arange(int(2.5 * sr)) / sr
    add(sfx, np.sin(2 * np.pi * 6200 * xs) * np.exp(-xs / 1.0) * 0.08, 27.0)
    # PA chime, boom on rule
    for k, f in enumerate((659, 523, 392)):
        add(sfx, tone(f, 0.7, d=0.35), 38.0 + k * 0.22, 0.25)
    add(sfx, tone(38, 2.0, 0.002, 0.7) + 0.2 * tone(76, 2.0, 0.002, 0.5), 48.72, 1.0)
    # heartbeat
    t = 51.6
    while t < 57.1:
        add(sfx, tone(55, 0.15, 0.002, 0.04), t, 0.8)
        add(sfx, tone(50, 0.15, 0.002, 0.04), t + 0.18, 0.6)
        t += 0.75 if t < 54.5 else 0.55
    # voices
    for n, t0 in VO.items():
        add(vo, load_voice(n, sr), t0, 1.0)
    out = 0.55 * sfx / max(1e-6, np.abs(sfx).max()) + vo
    # buzzer + silence + sting
    xs = np.arange(int(0.6 * sr)) / sr
    buzz = np.sign(np.sin(2 * np.pi * 220 * xs)) * 0.6 + np.sign(np.sin(2 * np.pi * 233 * xs)) * 0.4
    out[int(57.15 * sr):] *= 0.0
    add(out, buzz, 57.15, 0.45)
    add(out, tone(41, 1.8, 0.002, 0.6) + 0.3 * noise(1.8, 6) * np.exp(-np.arange(int(1.8 * sr)) / sr / 0.2), 57.9, 0.8)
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
        if t >= 57.7:
            d = ImageDraw.Draw(im)
            a = min(1, (t - 57.7) / 0.3)
            d.text((W / 2, H * 0.44), "TEIL 2", font=font(150), fill=(int(220 * a), int(30 * a), int(30 * a)), anchor="mm")
            d.text((W / 2, H * 0.53), "folgt…", font=font(70), fill=(int(230 * a),) * 3, anchor="mm")
        ff.stdin.write(im.tobytes())
        continue
    src = f if os.path.exists(FR % f) else f - 1  # rendered "on twos"
    im = Image.open(FR % src).convert("RGB").resize((W, H), Image.LANCZOS)
    if 27.0 <= t < 29.4:
        im = im.filter(ImageFilter.GaussianBlur(max(0, 14 * (1 - (t - 27.0) / 2.4))))
    if any(a <= t < a + 0.12 for a in (23.15, 23.7, 24.3, 24.8)):
        im = Image.eval(im, lambda v: v // 4)
    im = Image.fromarray(fx(np.asarray(im), f))
    if 27.0 <= t < 29.2:
        eyelids(im, blink_open(t))
    d = ImageDraw.Draw(im)
    for txt, a, b, col in CAPS:
        if a <= t < b:
            caption(d, txt, col, f - F(a), 0.8 if t < 11.6 else 0.64)
    if BANNER[0] <= t < BANNER[1]:
        rgba = im.convert("RGBA")
        banner(rgba, f - F(BANNER[0]))
        im = rgba.convert("RGB")
    ff.stdin.write(im.tobytes())
ff.stdin.close()
ff.wait()
