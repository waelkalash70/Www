import os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__))
FI = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
f = lambda s, b=True: ImageFont.truetype(FI if b else FR, s)
W, Hh = 540, 1164
im = Image.new("RGB", (W, Hh), (14, 16, 30)); d = ImageDraw.Draw(im)
for y in range(Hh):
    c = int(14 + 22 * y / Hh)
    d.line((0, y, W, y), fill=(c // 2, c // 2, c + 10))
# status bar: no signal
d.text((34, 36), "Kein Netz", font=f(26), fill=(255, 90, 90))
for k in range(4):
    x = W - 170 + k * 16
    d.rectangle((x, 56 - k * 7, x + 10, 62), fill=(90, 90, 110))
d.line((W - 175, 30, W - 105, 66), fill=(255, 90, 90), width=5)
d.rounded_rectangle((W - 85, 38, W - 38, 62), radius=5, outline=(200, 200, 210), width=3)
d.rectangle((W - 81, 42, W - 74, 58), fill=(255, 70, 70))
d.text((W / 2, 300), "02:00", font=f(150), fill=(235, 235, 250), anchor="mm")
d.text((W / 2, 410), "Samstag, 5. Dezember", font=f(30, False), fill=(190, 190, 210), anchor="mm")
d.rounded_rectangle((36, 560, W - 36, 760), radius=34, fill=(40, 42, 62))
d.text((70, 610), "Mobilfunk", font=f(26, False), fill=(170, 170, 190), anchor="lm")
d.text((70, 665), "Kein Netz verfügbar", font=f(36), fill=(255, 255, 255), anchor="lm")
d.text((70, 715), "Anrufe nicht möglich", font=f(28, False), fill=(255, 120, 120), anchor="lm")
d.text((W / 2, Hh - 120), "Akku 3 %", font=f(28), fill=(255, 90, 90), anchor="mm")
os.makedirs(os.path.join(H, "ui"), exist_ok=True)
im.save(os.path.join(H, "ui", "z_phone.png"))
print("ok")
