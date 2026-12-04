"""Profile picture variants for the POV mystery storytime channel (comic style, circle-safe).
usage: python3 profilbild.py OUTDIR"""
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1]
S = 2048                     # supersampled canvas, saved at 1024
INK = (12, 12, 16)
LW = 22                      # outline width at 2048

def radial_bg(c_in, c_out, center=(0.5, 0.42), r=0.75):
    yy, xx = np.mgrid[0:S, 0:S] / S
    d = np.sqrt((xx - center[0]) ** 2 + (yy - center[1]) ** 2) / r
    d = np.clip(d, 0, 1)[..., None]
    a = np.array(c_in, float) * (1 - d) + np.array(c_out, float) * d
    return Image.fromarray(a.astype(np.uint8), "RGB")

def grain(im, amt=10):
    n = np.random.default_rng(1).normal(0, amt, (S, S, 1))
    a = np.asarray(im).astype(np.float32) + n
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def eyes(d, cx, cy, sc=1.0, look=(0.15, 0.1), squint=False):
    for sx in (-1, 1):
        ex, ey = cx + sx * 150 * sc, cy
        rw, rh = 105 * sc, 125 * sc
        d.ellipse((ex - rw, ey - rh, ex + rw, ey + rh), fill=(245, 245, 240), outline=INK, width=LW)
        px, py = ex + look[0] * rw, ey + look[1] * rh
        pr = 48 * sc
        d.ellipse((px - pr, py - pr * 1.1, px + pr, py + pr * 1.1), fill=INK)
        d.ellipse((px + pr * 0.15, py - pr * 0.75, px + pr * 0.55, py - pr * 0.35), fill=(255, 255, 255))
        if squint:  # heavy upper lid -> suspicious
            d.chord((ex - rw - 6, ey - rh - 6, ex + rw + 6, ey + rh + 6), 180 + 10 * sx, 360 - 10 * sx, fill=INK)
            d.line((ex - rw, ey - rh * 0.05 + sx * 18 * -1, ex + rw, ey - rh * 0.05 - sx * 18 * -1), fill=INK, width=LW)

def hooded(bg_in, bg_out, hood, accent=None, squint=True, glow=True):
    im = radial_bg(bg_in, bg_out)
    d = ImageDraw.Draw(im)
    cx = S / 2
    # shoulders / body
    d.rounded_rectangle((cx - 820, 1430, cx + 820, 2400), radius=420, fill=hood, outline=INK, width=LW)
    # hood
    d.ellipse((cx - 560, 330, cx + 560, 1560), fill=hood, outline=INK, width=LW)
    # hood shading (darker right side)
    sh = tuple(int(c * 0.72) for c in hood)
    d.pieslice((cx - 560 + LW, 330 + LW, cx + 560 - LW, 1560 - LW), 300, 60, fill=sh)
    # face opening (dark void)
    d.ellipse((cx - 380, 560, cx + 380, 1420), fill=(8, 8, 12), outline=INK, width=LW)
    # hoodie strings
    for sx in (-1, 1):
        d.line((cx + sx * 190, 1470, cx + sx * 210, 1820), fill=(235, 235, 230), width=26)
        d.ellipse((cx + sx * 210 - 26, 1800, cx + sx * 210 + 26, 1852), fill=(235, 235, 230), outline=INK, width=8)
    # soft glow behind the eyes
    g = Image.new("RGB", (S, S), (0, 0, 0))
    ImageDraw.Draw(g).ellipse((cx - 330, 820, cx + 330, 1110), fill=(90, 90, 80))
    g = g.filter(ImageFilter.GaussianBlur(70))
    if glow:
        im.paste(Image.fromarray(np.clip(np.asarray(im).astype(int) + np.asarray(g).astype(int), 0, 255).astype(np.uint8)))
    d = ImageDraw.Draw(im)
    eyes(d, cx, 960, 1.0, look=(0.2, 0.05), squint=squint)
    if accent:  # number patch on chest like a player number
        d.rounded_rectangle((cx + 260, 1650, cx + 560, 1830), radius=30, fill=accent, outline=INK, width=14)
    im = grain(im, 8)
    return im

def door_gap():
    im = radial_bg((40, 40, 46), (6, 6, 8), center=(0.5, 0.5), r=0.7)
    d = ImageDraw.Draw(im)
    cx = S / 2
    gap = 300
    # light behind the gap
    glow = Image.new("RGB", (S, S), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.rectangle((cx - gap / 2, 0, cx + gap / 2, S), fill=(255, 196, 70))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    im = Image.fromarray(np.clip(np.asarray(im).astype(int) + np.asarray(glow).astype(int), 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    d.rectangle((cx - gap / 2, 0, cx + gap / 2, S), fill=(255, 205, 90))
    # face in the gap (dark), only eyes lit
    d.rectangle((cx - gap / 2, 720, cx + gap / 2, 1300), fill=(20, 18, 16))
    for sx in (-1, 1):
        ex = cx + sx * 70
        ex = cx + sx * 78
        d.ellipse((ex - 62, 880, ex + 62, 1020), fill=(245, 245, 240), outline=INK, width=12)
        d.ellipse((ex - 2, 920, ex + 44, 985), fill=INK)
    # elevator doors (steel) with outlines
    steel, steel_d = (150, 156, 166), (110, 116, 126)
    d.rectangle((0, 0, cx - gap / 2, S), fill=steel, outline=INK, width=LW)
    d.rectangle((cx + gap / 2, 0, S, S), fill=steel_d, outline=INK, width=LW)
    for x in (cx - gap / 2 - 60, cx + gap / 2 + 60):
        d.line((x, 0, x, S), fill=INK, width=8)
    # floor display
    d.rounded_rectangle((cx - 300, 140, cx + 300, 380), radius=24, fill=(14, 14, 16), outline=INK, width=LW)
    d.text((cx, 262), "?", fill=(255, 60, 40), anchor="mm",
           font=__import__("PIL.ImageFont", fromlist=["x"]).truetype(
               os.path.join(os.path.dirname(os.path.abspath(__file__)), "../tools/Fredoka-Bold.ttf")
               if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "Fredoka-Bold.ttf"))
               else FONT, 170))
    return grain(im, 8)

FONT = sys.argv[2] if len(sys.argv) > 2 else "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
os.makedirs(OUT, exist_ok=True)
variants = {
    "profil_A_teal.png": hooded((40, 120, 125), (8, 26, 32), (72, 76, 82), accent=None),
    "profil_B_rot.png": hooded((190, 40, 40), (40, 6, 8), (60, 62, 68), accent=None),
    "profil_C_fahrstuhl.png": door_gap(),
}
for name, im in variants.items():
    im.resize((1024, 1024), Image.LANCZOS).save(os.path.join(OUT, name))
# preview: all three as circles side by side
prev = Image.new("RGB", (3 * 420 + 80, 500), (250, 250, 250))
mask = Image.new("L", (400, 400), 0)
ImageDraw.Draw(mask).ellipse((0, 0, 400, 400), fill=255)
for i, name in enumerate(variants):
    im = Image.open(os.path.join(OUT, name)).resize((400, 400), Image.LANCZOS)
    prev.paste(im, (20 + i * 420 + 20, 40), mask)
    # tiny size check (like in comments)
    tiny = im.resize((48, 48), Image.LANCZOS)
    m2 = Image.new("L", (48, 48), 0)
    ImageDraw.Draw(m2).ellipse((0, 0, 48, 48), fill=255)
    prev.paste(tiny, (20 + i * 420 + 196, 448), m2)
prev.save(os.path.join(OUT, "vorschau_kreis.png"))

# final pick (user): red, annoyed half-lidded eyes, no glow — exactly the first draft
fin = hooded((190, 40, 40), (40, 6, 8), (60, 62, 68), squint=True, glow=False)
fin.save(os.path.join(OUT, "profilbild_final_rot_2048.png"))
fin.resize((1024, 1024), Image.LANCZOS).save(os.path.join(OUT, "profilbild_final_rot.png"))
