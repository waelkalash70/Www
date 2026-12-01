import os
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__))
F=os.path.join(H,"../fonts/Fredoka-Bold.ttf"); FI="/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
W,Hh=540,1164
msgs=[("Willst du 10.000 €?",(60,60,68)),("Keine Fragen.\nNur ein Spiel.",(60,60,68)),("Steig in den Fahrstuhl.\nJETZT.",(150,25,25))]
def screen(n):
    im=Image.new("RGB",(W,Hh),(14,15,20)); d=ImageDraw.Draw(im)
    d.text((40,40),"23:47",font=ImageFont.truetype(FI,30),fill=(230,230,230))
    d.rectangle((0,100,W,230),fill=(28,29,36))
    d.ellipse((30,125,110,205),fill=(80,80,90)); d.text((70,165),"?",font=ImageFont.truetype(FI,46),fill=(240,240,240),anchor="mm")
    d.text((130,140),"Unbekannte Nummer",font=ImageFont.truetype(FI,32),fill=(255,255,255))
    d.text((130,182),"online",font=ImageFont.truetype(FR,24),fill=(120,200,120))
    y=280; f=ImageFont.truetype(FI,40)
    for t,c in msgs[:n]:
        bb=d.multiline_textbbox((0,0),t,font=f,spacing=10)
        w,h=bb[2]-bb[0],bb[3]-bb[1]
        d.rounded_rectangle((30,y,30+w+50,y+h+44),radius=32,fill=c)
        d.multiline_text((55,y+18),t,font=f,fill=(255,255,255),spacing=10)
        y+=h+44+30
    d.rounded_rectangle((25,Hh-110,W-25,Hh-40),radius=35,fill=(35,36,44))
    d.text((60,Hh-75),"Nachricht",font=ImageFont.truetype(FR,28),fill=(130,130,140),anchor="lm")
    if n==0:
        d.rounded_rectangle((30,280,170,350),radius=32,fill=(60,60,68))
        for k in range(3): d.ellipse((62+k*30,305,82+k*30,325),fill=(200,200,205))
    im.save(os.path.join(H,"ui",f"chat{n}.png"))
for n in (0,1,2,3): screen(n)
