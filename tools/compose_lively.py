"""Test scene 'lebendige Figur + volle Villa' (9 s). usage: python3 compose_lively.py OUT.mp4"""
import numpy as np, subprocess, sys, os, wave
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "../frames_lv/f_%04d.png")
OUT = sys.argv[1]
FPS, T_END = 24, 9.0
N = int(T_END * FPS)
W, H = 1080, 1920
FONT = os.path.join(HERE, "../fonts/Fredoka-Bold.ttf")
WAV = os.path.join(HERE, "../audio_lv.wav")
WHITE, BLUE = (255, 255, 255), (130, 205, 255)
VO = {"/home/user/Www/audio/pov_ronaldo/06.mp3": 0.6, "/home/user/Www/audio/pov_ronaldo/07.mp3": 5.7}
CAPS = [("Chef! In einer Stunde\nist das Spiel.", 0.68, 3.05, BLUE), ("Achtzigtausend Leute\nwarten auf dich!", 3.15, 5.45, BLUE),
        ("Ich kann doch gar nicht\nFußball spielen…", 6.02, 8.6, WHITE)]
_f = {}
def font(s):
    if s not in _f:
        _f[s] = ImageFont.truetype(FONT, s)
    return _f[s]

sr = 44100
def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
def add(buf, x, t, g=1.0):
    s = int(t * sr); n = min(len(x), len(buf) - s)
    if n > 0:
        buf[s:s + n] += g * x[:n]
rng = np.random.default_rng(1)
n_all = int((T_END + 0.2) * sr)
sfx, vo = np.zeros(n_all), np.zeros(n_all)
# room tone
room = np.convolve(rng.normal(0, 1, n_all), np.ones(60) / 60, "same")
sfx += 0.15 * room / np.abs(room).max()
# footsteps
for t in np.arange(0.05, 0.95, 0.25):
    xs = np.arange(int(0.08 * sr)) / sr
    add(sfx, np.sin(2 * np.pi * 90 * xs) * np.exp(-xs / 0.015) + 0.3 * rng.normal(0, 1, len(xs)) * np.exp(-xs / 0.008), t, 0.6)
# knife chops in the kitchen (quiet, far)
for t in np.arange(0.0, 9.0, 0.25):
    xs = np.arange(int(0.04 * sr)) / sr
    add(sfx, rng.normal(0, 1, len(xs)) * np.exp(-xs / 0.004), t, 0.12)
for p, t0 in VO.items():
    add(vo, load(p), t0)
out = 0.35 * sfx / np.abs(sfx).max() + vo
out /= np.abs(out).max() / 0.95
with wave.open(WAV, "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
    wf.writeframes((out * 32767).astype(np.int16).tobytes())

ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-i", WAV, "-c:v", "libx264", "-preset", "slow", "-b:v", "8M", "-maxrate", "10M", "-bufsize", "16M",
                       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for f in range(N):
    t = f / FPS
    src = f
    while not os.path.exists(FR % src):
        src -= 1
    im = Image.open(FR % src).convert("RGB")
    d = ImageDraw.Draw(im)
    for txt, a, b, col in CAPS:
        if a <= t < b:
            s = 1.12 if f == int(a * FPS) else 1.0
            d.multiline_text((W / 2, H * 0.74), txt, font=font(int(64 * s)), fill=col, anchor="mm", align="center",
                             stroke_width=7, stroke_fill=(0, 0, 0), spacing=8)
    ff.stdin.write(im.tobytes())
ff.stdin.close(); ff.wait()
