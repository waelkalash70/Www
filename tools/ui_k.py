import os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__))
FI = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
f = lambda s, b=True: ImageFont.truetype(FI if b else FR, s)
W, Hh = 540, 1164
def sushi(d, cx, cy, r, kind):
    if kind == 0:   # maki
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(30, 45, 35))
        d.ellipse((cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8), fill=(250, 250, 245))
        d.ellipse((cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35), fill=(250, 120, 70))
    else:           # nigiri
        d.rounded_rectangle((cx - r, cy - r * 0.3, cx + r, cy + r * 0.55), radius=int(r * 0.4), fill=(250, 250, 245))
        d.rounded_rectangle((cx - r * 1.05, cy - r * 0.75, cx + r * 1.05, cy + r * 0.05), radius=int(r * 0.4), fill=(250, 130, 80))
        for k in range(3):
            x = cx - r * 0.6 + k * r * 0.6
            d.line((x, cy - r * 0.7, x + r * 0.25, cy), fill=(255, 200, 170), width=4)
for done in (0, 1):
    im = Image.new("RGB", (W, Hh), (248, 246, 255)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 150), fill=(40, 40, 60))
    d.text((W / 2, 90), "SUSHI EXPRESS", font=f(46), fill=(255, 140, 90), anchor="mm")
    d.text((40, 30), "07:42", font=f(24), fill=(200, 200, 220))
    items = [("Lachs-Nigiri", "x 12"), ("Thunfisch-Maki", "x 20"), ("Extra Lachs (nur Lachs)", "x 8"), ("Samtkissen (lila)", "x 1")]
    y = 190
    for k, (t, n) in enumerate(items):
        d.rounded_rectangle((30, y, W - 30, y + 120), radius=22, fill=(255, 255, 255), outline=(225, 220, 240), width=3)
        if k < 3:
            sushi(d, 95, y + 60, 40, k % 2)
        else:
            d.rounded_rectangle((60, y + 25, 130, y + 95), radius=20, fill=(150, 90, 210))
        d.text((160, y + 60), t, font=f(25), fill=(40, 30, 50), anchor="lm")
        d.text((W - 60, y + 60), n, font=f(30), fill=(235, 100, 60), anchor="rm")
        y += 140
    d.text((40, y + 20), "Lieferung an:", font=f(26, False), fill=(110, 100, 120))
    d.text((40, y + 60), "KÖNIGIN MIMI  (Katze)", font=f(30), fill=(40, 30, 50))
    d.text((40, y + 120), "Bezahlt mit: Karte vom Personal", font=f(24, False), fill=(110, 100, 120))
    if not done:
        d.rounded_rectangle((40, Hh - 200, W - 40, Hh - 90), radius=30, fill=(235, 100, 60))
        d.text((W / 2, Hh - 145), "JETZT BESTELLEN", font=f(38), fill=(255, 255, 255), anchor="mm")
    else:
        ov = Image.new("RGBA", (W, Hh), (0, 0, 0, 150)); im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((50, 380, W - 50, 800), radius=40, fill=(255, 255, 255))
        d.ellipse((W / 2 - 80, 420, W / 2 + 80, 580), fill=(40, 170, 80))
        d.line((W / 2 - 40, 500, W / 2 - 8, 535, W / 2 + 45, 465), fill=(255, 255, 255), width=18)
        d.text((W / 2, 640), "Bestellt!", font=f(54), fill=(40, 30, 50), anchor="mm")
        d.text((W / 2, 720), "Summe: 214,90 €", font=f(32, False), fill=(200, 60, 60), anchor="mm")
    im.save(os.path.join(H, "ui", "k_phone%d.png" % done))
print("ok")
