"""Long version (~60 s, 24 fps) of 'Der Fahrstuhl-Deal' Teil 1: ElevenLabs voices + SFX, captions, POV effects.
usage: python3 compose3.py OUT.mp4"""
import numpy as np, subprocess, sys, os, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "../frames_r/f_%04d.png")
VOICE = "/home/user/Www/audio/pov_ronaldo/%s.mp3"
OUT = sys.argv[1]
FPS = 24
T_END = 39.5
N = int(T_END * FPS)
W, H = 1080, 1920
FONT = os.path.join(HERE, "../fonts/Fredoka-Bold.ttf")
WAV = os.path.join(HERE, "../audio_r.wav")
F = lambda t: int(round(t * FPS))

# voice line -> start time (s)
VO = {"01": 0.5, "02": 4.3, "03": 7.8, "04": 10.7, "05": 13.8, "06": 17.9, "07": 23.3, "08": 26.5, "09": 30.5}
WHITE, YELLOW, BLUE = (255, 255, 255), (255, 214, 40), (130, 205, 255)
CAPS = [("Warum ist mein Bett…", 0.74, 2.5, WHITE), ("…so riesig?", 2.5, 3.95, WHITE),
        ("Und seit wann hab ich…", 4.38, 5.95, WHITE), ("…solche Arme?", 5.95, 7.35, WHITE),
        ("Moment.", 7.96, 8.95, WHITE), ("DAS bin ich?!", 9.0, 10.35, WHITE),
        ("Sechshundert Millionen\nFollower?!", 10.94, 13.45, WHITE),
        ("Okay…", 14.76, 15.85, WHITE), ("…das ist ziemlich geil.", 15.85, 17.5, WHITE),
        ("Chef! In einer Stunde\nist das Spiel.", 17.98, 20.35, BLUE), ("Achtzigtausend Leute\nwarten auf dich!", 20.45, 22.75, BLUE),
        ("Ich kann doch gar nicht\nFußball spielen…", 23.62, 26.0, WHITE),
        ("ELFMETER!", 26.58, 28.45, YELLOW), ("Mit der Nummer sieben…", 28.5, 30.15, YELLOW),
        ("Okay.", 30.66, 31.65, WHITE), ("Einfach so machen wie er.", 31.7, 33.45, WHITE)]
BLACK_RANGES = [(34.2, 99)]
BANNERS = [(0.0, 4.1, "POV:", "Du wachst als Ronaldo auf.", (255, 214, 40))]
SHAKE = (33.2, 34.2)

def vote_card(age):
    """Interactive end card: viewers decide Teil 4 in the comments."""
    im = Image.new("RGB", (W, H), (8, 6, 8))
    d = ImageDraw.Draw(im)
    a = min(1, age / 0.3)
    def fade(c):
        return tuple(int(v * a) for v in c)
    d.text((W / 2, 370), "DU ENTSCHEIDEST", font=font(70), fill=fade((255, 214, 40)), anchor="mm")
    d.text((W / 2, 560), "Trifft er?", font=font(100), fill=fade((255, 255, 255)), anchor="mm",
           align="center", spacing=10)
    opts = [("A", "TOR + SIUUU!", (30, 150, 70)), ("B", "Daneben! Peinlich.", (200, 40, 40))]
    for i, (k, txt, col) in enumerate(opts):
        if age < 0.5 + i * 0.4:
            continue
        y0 = 800 + i * 260
        d.rounded_rectangle((110, y0, W - 110, y0 + 200), radius=40, fill=col, outline=(255, 255, 255), width=6)
        d.ellipse((150, y0 + 40, 270, y0 + 160), fill=(255, 255, 255))
        d.text((210, y0 + 100), k, font=font(90), fill=col, anchor="mm")
        d.text((320, y0 + 100), txt, font=font(68), fill=(255, 255, 255), anchor="lm")
    if age > 1.6:
        d.text((W / 2, 1420), "Schreib A oder B in die Kommentare!", font=font(56), fill=(255, 255, 255), anchor="mm")
        d.text((W / 2, 1510), "Die Mehrheit entscheidet Teil 2.", font=font(50), fill=(200, 200, 200), anchor="mm")
    return im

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
    for k, f in enumerate((784, 988, 1175, 988, 784, 988)):
        add(sfx, tone(f, 0.25, d=0.12), 0.0 + k * 0.18, 0.18)
    rr = np.random.default_rng(5)
    for k in range(26):
        add(sfx, tone(1318 + rr.integers(-200, 300), 0.18, d=0.08), 10.5 + k * 0.11 + rr.uniform(0, 0.05), 0.14)
    for k in range(3):
        add(sfx, tone(110, 0.12, 0.001, 0.03) + 0.4 * noise(0.12, 6) * np.exp(-np.arange(int(0.12 * sr)) / sr / 0.02), 17.2 + k * 0.16, 0.6)
    xs = np.arange(int((34.2 - 22.8) * sr)) / sr
    crowd = noise(34.2 - 22.8 + 0.1, 25)[: len(xs)]
    env = np.clip(xs / 3.4, 0, 1) * 0.6 + 0.4 * (xs > 3.4)
    chant = 1 + 0.35 * np.sin(2 * np.pi * 0.9 * xs) * (xs > 3.4)
    add(sfx, crowd * env * chant * 2.2, 22.8, 0.5)
    xs = np.arange(int(0.7 * sr)) / sr
    add(sfx, np.sin(2 * np.pi * 3200 * xs + 8 * np.sin(2 * np.pi * 30 * xs)) * np.minimum(xs / 0.02, 1), 32.9, 0.25)
    t = 30.2
    while t < 34.1:
        add(sfx, tone(55, 0.15, 0.002, 0.04), t, 0.8)
        add(sfx, tone(50, 0.15, 0.002, 0.04), t + 0.17, 0.6)
        t += 0.5
    # voices
    for n, t0 in VO.items():
        add(vo, load_voice(n, sr), t0, 1.0)
    out = 0.55 * sfx / max(1e-6, np.abs(sfx).max()) + vo
    out[int(34.2 * sr):] *= 0.0
    add(out, tone(41, 2.0, 0.002, 0.7) + 0.3 * noise(2.0, 6) * np.exp(-np.arange(int(2.0 * sr)) / sr / 0.2), 34.3, 0.85)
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
        if t >= 34.3:
            im = vote_card(t - 34.3)
        ff.stdin.write(im.tobytes())
        continue
    src = f if os.path.exists(FR % f) else f - 1  # rendered "on twos"
    im = Image.open(FR % src).convert("RGB").resize((W, H), Image.LANCZOS)
    if SHAKE[0] <= t < SHAKE[1]:
        dx, dy = np.random.default_rng(f).integers(-28, 29, 2)
        im = im.transform((W, H), Image.AFFINE, (1, 0, dx, 0, 1, dy)).crop((30, 30, W - 30, H - 30)).resize((W, H))
    im = Image.fromarray(fx(np.asarray(im), f))
    d = ImageDraw.Draw(im)
    for txt, a, b, col in CAPS:
        if a <= t < b:
            caption(d, txt, col, f - F(a), 0.8 if 10.5 <= t < 13.6 else 0.64)
    for a0, b0, ti, su, co in BANNERS:
        if a0 <= t < b0:
            rgba = im.convert("RGBA")
            banner(rgba, f - F(a0), ti, su, co)
            im = rgba.convert("RGB")
    ff.stdin.write(im.tobytes())
ff.stdin.close()
ff.wait()
