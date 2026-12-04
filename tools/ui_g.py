import os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__))
FI = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
f = lambda s, b=True: ImageFont.truetype(FI if b else FR, s)
W, Hh = 540, 1164
# 0: banking app – balance infinite
im = Image.new("RGB", (W, Hh), (245, 247, 252)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, W, 330), fill=(25, 60, 140))
d.text((40, 30), "08:02", font=f(24), fill=(200, 215, 255))
d.text((40, 110), "Mein Konto", font=f(34), fill=(255, 255, 255))
d.text((40, 190), "Kontostand", font=f(26, False), fill=(190, 205, 245))
d.text((40, 225), "∞ €", font=f(80), fill=(255, 220, 90))
for k, (t, v, c) in enumerate((("Unbekannt", "+ ∞ €", (30, 160, 80)), ("Bäckerei", "- 2,40 €", (200, 50, 50)), ("Handyvertrag", "- 19,99 €", (200, 50, 50)))):
    y = 380 + k * 130
    d.rounded_rectangle((30, y, W - 30, y + 110), radius=22, fill=(255, 255, 255), outline=(225, 228, 240), width=3)
    d.ellipse((50, y + 28, 104, y + 82), fill=(230, 235, 250))
    d.text((125, y + 55), t, font=f(28), fill=(30, 30, 40), anchor="lm")
    d.text((W - 55, y + 55), v, font=f(28), fill=c, anchor="rm")
d.rounded_rectangle((40, Hh - 190, W - 40, Hh - 90), radius=30, fill=(25, 60, 140))
d.text((W / 2, Hh - 140), "Überweisen", font=f(34), fill=(255, 255, 255), anchor="mm")
im.save(os.path.join(H, "ui", "g_phone0.png"))
# 1: spending tracker – 0,000001 %
im = Image.new("RGB", (W, Hh), (245, 247, 252)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, W, 200), fill=(200, 40, 50))
d.text((40, 30), "07:02", font=f(24), fill=(255, 210, 210))
d.text((40, 105), "Noch 00:59:59", font=f(46), fill=(255, 255, 255))
d.text((40, 250), "Heute ausgegeben:", font=f(28, False), fill=(90, 90, 100))
for k, (t, v) in enumerate((("Frühstück XXL", "12.400 €"), ("Sportwagen x 3", "3,2 Mio. €"), ("Trinkgeld", "50.000 €"))):
    y = 300 + k * 90
    d.text((40, y), t, font=f(30), fill=(30, 30, 40))
    d.text((W - 40, y), v, font=f(30), fill=(200, 40, 50), anchor="ra")
d.text((40, 600), "Davon verbraucht:", font=f(28, False), fill=(90, 90, 100))
d.text((40, 640), "0,000001 %", font=f(70), fill=(200, 40, 50))
d.rounded_rectangle((40, 760, W - 40, 810), radius=25, fill=(225, 228, 240))
d.rounded_rectangle((40, 760, 52, 810), radius=6, fill=(200, 40, 50))
d.text((W / 2, 900), "Rest: ∞ €", font=f(54), fill=(30, 30, 40), anchor="mm")
im.save(os.path.join(H, "ui", "g_phone1.png"))
print("ok")
