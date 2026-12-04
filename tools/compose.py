"""Word-by-word captions + synth soundtrack, muxed to final 1080x1920 MP4."""
import numpy as np, subprocess, sys, os, wave
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "../frames/f_%04d.png")
OUT = sys.argv[1]
N = 311
FPS = 30
W, H = 1080, 1920
FONT = os.path.join(HERE, "../fonts/Fredoka-Bold.ttf")

WORDS = [("In", 0, 10), ("this", 10, 20), ("town", 20, 38), ("everyone", 38, 58), ("is", 58, 68),
         ("sleeping", 68, 95), ("except", 95, 112), ("me", 112, 135),
         ("KICKZ!", 135, 158), ("KICKZ!", 158, 180), ("KICKZ!", 180, 215),
         ("SHHH!!", 222, 262), ("oops", 268, 311)]
SHAKE = [(162, 168, 14), (184, 190, 10), (222, 228, 8)]

def caption(img, word, age):
    big = word.isupper()
    size = 132 if big else 104
    s = [1.35, 1.15, 1.04][age] if age < 3 else 1.0
    f = ImageFont.truetype(FONT, int(size * s))
    d = ImageDraw.Draw(img)
    fill = (255, 214, 30) if word.startswith("KICKZ") else ((255, 90, 70) if word.startswith("SHH") else (255, 255, 255))
    d.text((W / 2, H * 0.52), word, font=f, fill=fill, anchor="mm", stroke_width=int(11 * s), stroke_fill=(0, 0, 0))

# ------------------------------------------------------------- video


def make_audio():
    sr = 44100
    T = N / FPS + 0.3
    t = np.arange(int(sr * T)) / sr
    out = np.zeros_like(t)
    def add(sig, at, gain=1.0):
        i = int(at * sr)
        j = min(len(out), i + len(sig))
        out[i:j] += gain * sig[: j - i]
    def env(n, a=0.005, d=0.2):
        x = np.arange(n) / sr
        return np.minimum(x / a, 1) * np.exp(-x / d)
    rng = np.random.default_rng(1)
    bpm = 120
    beat = 60 / bpm
    # quiet night-time pluck loop until the kick, then drums kick in
    notes = [261.6, 329.6, 392.0, 329.6, 293.7, 349.2, 440.0, 349.2]
    i = 0
    tt = 0.0
    while tt < T:
        n = int(0.4 * sr)
        x = np.arange(n) / sr
        f = notes[i % len(notes)]
        add((np.sin(2 * np.pi * f * x) + 0.3 * np.sin(4 * np.pi * f * x)) * env(n, 0.003, 0.18), tt, 0.16)
        tt += beat / 2
        i += 1
    # drums from "KICKZ!" (frame 135 = 4.5s)
    tt = 4.5
    k = 0
    while tt < 7.2:
        n = int(0.3 * sr)
        x = np.arange(n) / sr
        add(np.sin(2 * np.pi * (50 + 110 * np.exp(-x * 30)) * x) * env(n, 0.002, 0.12), tt, 0.7)
        add(rng.standard_normal(int(0.05 * sr)) * env(int(0.05 * sr), 0.001, 0.015), tt + beat / 2, 0.15)
        if k % 2 == 1:
            add(rng.standard_normal(int(0.2 * sr)) * env(int(0.2 * sr), 0.001, 0.06), tt, 0.3)
        tt += beat / 2
        k += 1
    # hits on each KICKZ!
    for fr in (135, 158, 180):
        n = int(0.5 * sr)
        x = np.arange(n) / sr
        add(np.sin(2 * np.pi * (80 + 300 * np.exp(-x * 20)) * x) * env(n, 0.002, 0.15), fr / FPS, 0.6)
    # wind-up riser before kick
    n = int(0.75 * sr)
    x = np.arange(n) / sr
    add(rng.standard_normal(n) * (x / x[-1]) ** 2, 4.7, 0.18)
    # ball kick thump + whoosh
    n = int(0.25 * sr)
    x = np.arange(n) / sr
    add(np.sin(2 * np.pi * 70 * x) * env(n, 0.001, 0.05) + rng.standard_normal(n) * env(n, 0.001, 0.02), 162 / FPS, 0.9)
    n = int(0.7 * sr)
    w = rng.standard_normal(n)
    w = np.convolve(w, np.ones(30) / 30, "same") * np.sin(np.linspace(0, np.pi, n))
    add(w, 163 / FPS, 1.2)
    # net swish
    n = int(0.5 * sr)
    add(rng.standard_normal(n) * env(n, 0.01, 0.12), 184 / FPS, 0.25)
    # record scratch into silence + "SHHH"
    cut = int(7.3 * sr)
    out[cut:] *= 0.0
    n = int(0.25 * sr)
    x = np.arange(n) / sr
    add(np.sin(2 * np.pi * (900 * np.exp(-x * 12)) * x) * 0.5, 7.15, 0.35)
    n = int(1.2 * sr)
    sh = rng.standard_normal(n)
    sh = sh - np.convolve(sh, np.ones(8) / 8, "same")  # high-pass -> hissy "shh"
    add(sh * env(n, 0.05, 0.6), 222 / FPS, 0.5)
    # cricket ambience at the end + "oops" boing
    n = int(0.5 * sr)
    x = np.arange(n) / sr
    add(np.sin(2 * np.pi * (300 + 200 * np.sin(2 * np.pi * 6 * x)) * x) * env(n, 0.01, 0.25), 268 / FPS, 0.35)
    for c in np.arange(8.9, T, 0.45):
        n = int(0.08 * sr)
        x = np.arange(n) / sr
        add(np.sin(2 * np.pi * 4200 * x) * np.sin(np.pi * x / x[-1]) * (np.sin(2 * np.pi * 60 * x) > 0), c, 0.06)
    out /= max(1e-6, np.abs(out).max()) / 0.9
    with wave.open(os.path.join(HERE, "../audio.wav"), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes((out * 32767).astype(np.int16).tobytes())

make_audio()
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                       "-r", str(FPS), "-i", "-", "-i", os.path.join(HERE, "../audio.wav"),
                       "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
                       "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT],
                      stdin=subprocess.PIPE)

for f in range(N):
    im = Image.open(FR % f).convert("RGB").resize((W, H), Image.LANCZOS)
    for a, b, amp in SHAKE:
        if a <= f < b:
            dx, dy = np.random.default_rng(f).integers(-amp, amp + 1, 2)
            im = im.transform((W, H), Image.AFFINE, (1, 0, dx, 0, 1, dy)).resize((W, H))
            im = im.crop((amp, amp, W - amp, H - amp)).resize((W, H))
    for w, a, b in WORDS:
        if a <= f < b:
            caption(im, w, f - a)
    ff.stdin.write(im.tobytes())
ff.stdin.close()
ff.wait()
