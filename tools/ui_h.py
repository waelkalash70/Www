import os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__))
FI = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
f = lambda s, b=True: ImageFont.truetype(FI if b else FR, s)
W, Hh = 540, 1164
def pizza(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(225, 160, 70))
    d.ellipse((cx - r * 0.86, cy - r * 0.86, cx + r * 0.86, cy + r * 0.86), fill=(235, 80, 50))
    for k, (dx, dy) in enumerate(((-0.4, -0.3), (0.35, -0.4), (0.0, 0.1), (-0.3, 0.45), (0.45, 0.35), (0.1, -0.65))):
        x, y = cx + dx * r, cy + dy * r
        d.ellipse((x - r * 0.14, y - r * 0.14, x + r * 0.14, y + r * 0.14), fill=(170, 30, 35))
for done in (0, 1):
    im = Image.new("RGB", (W, Hh), (255, 248, 240)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 150), fill=(230, 60, 40))
    d.text((W / 2, 90), "PIZZA FLITZER", font=f(46), fill=(255, 255, 255), anchor="mm")
    d.text((40, 30), "07:31", font=f(24), fill=(255, 230, 220))
    items = [("Salami-Pizza", "x 3"), ("Extra Käse", "x 5"), ("Pizza Wurst-Deluxe", "x 2"), ("Leckerli (Beilage)", "x 1")]
    y = 190
    for t, n in items:
        d.rounded_rectangle((30, y, W - 30, y + 120), radius=22, fill=(255, 255, 255), outline=(235, 220, 205), width=3)
        pizza(d, 95, y + 60, 42)
        d.text((160, y + 60), t, font=f(27), fill=(40, 30, 30), anchor="lm")
        d.text((W - 60, y + 60), n, font=f(30), fill=(230, 60, 40), anchor="rm")
        y += 140
    d.text((40, y + 20), "Lieferung an:", font=f(26, False), fill=(110, 100, 95))
    d.text((40, y + 60), "BELLO  (Hund, 7 Jahre)", font=f(30), fill=(40, 30, 30))
    d.text((40, y + 120), "Bezahlt mit: Herrchens Karte", font=f(24, False), fill=(110, 100, 95))
    if not done:
        d.rounded_rectangle((40, Hh - 200, W - 40, Hh - 90), radius=30, fill=(40, 170, 80))
        d.text((W / 2, Hh - 145), "JETZT BESTELLEN", font=f(38), fill=(255, 255, 255), anchor="mm")
    else:
        ov = Image.new("RGBA", (W, Hh), (0, 0, 0, 150)); im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((50, 380, W - 50, 800), radius=40, fill=(255, 255, 255))
        d.ellipse((W / 2 - 80, 420, W / 2 + 80, 580), fill=(40, 170, 80))
        d.line((W / 2 - 40, 500, W / 2 - 8, 535, W / 2 + 45, 465), fill=(255, 255, 255), width=18)
        d.text((W / 2, 640), "Bestellt!", font=f(54), fill=(40, 30, 30), anchor="mm")
        d.text((W / 2, 720), "Ankunft in 20 Min.", font=f(32, False), fill=(110, 100, 95), anchor="mm")
    im.save(os.path.join(H, "ui", "h_phone%d.png" % done))
print("ok")
