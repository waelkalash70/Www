import os
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__))
FI="/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
W,Hh=540,1164
MSGS=[("Psst. Schreiben ist\nkein Sprechen. ;)","L",(60,60,68)),("Wer bist du?","R",(40,110,230)),("Dreh dich um.","L",(150,25,25))]
def screen(n):
    im=Image.new("RGB",(W,Hh),(14,15,20)); d=ImageDraw.Draw(im)
    d.text((40,40),"00:13",font=ImageFont.truetype(FI,30),fill=(230,230,230))
    d.rectangle((0,100,W,230),fill=(28,29,36))
    d.ellipse((30,125,110,205),fill=(80,80,90)); d.text((70,165),"?",font=ImageFont.truetype(FI,46),fill=(240,240,240),anchor="mm")
    d.text((130,140),"Unbekannte Nummer",font=ImageFont.truetype(FI,32),fill=(255,255,255))
    d.text((130,182),"online",font=ImageFont.truetype(FR,24),fill=(120,200,120))
    y=280; f=ImageFont.truetype(FI,40)
    for t,side,c in MSGS[:n]:
        bb=d.multiline_textbbox((0,0),t,font=f,spacing=10); w,h=bb[2]-bb[0],bb[3]-bb[1]
        x0=30 if side=="L" else W-30-w-50
        d.rounded_rectangle((x0,y,x0+w+50,y+h+44),radius=32,fill=c)
        d.multiline_text((x0+25,y+18),t,font=f,fill=(255,255,255),spacing=10)
        y+=h+44+30
    if n==1:  # typing own reply
        d.rounded_rectangle((25,Hh-110,W-25,Hh-40),radius=35,fill=(35,36,44))
        d.text((60,Hh-75),"Wer bist d|",font=ImageFont.truetype(FR,28),fill=(230,230,235),anchor="lm")
    else:
        d.rounded_rectangle((25,Hh-110,W-25,Hh-40),radius=35,fill=(35,36,44))
        d.text((60,Hh-75),"Nachricht",font=ImageFont.truetype(FR,28),fill=(130,130,140),anchor="lm")
    im.save(os.path.join(H,"ui",f"t2_{n}.png"))
for n in (1,2,3): screen(n)
