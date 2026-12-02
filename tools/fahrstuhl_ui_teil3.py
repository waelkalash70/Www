import os
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__))
FI="/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
W,Hh=540,1164
def screen(name, contact, msgs, sub="online"):
    im=Image.new("RGB",(W,Hh),(14,15,20)); d=ImageDraw.Draw(im)
    d.text((40,40),"00:21",font=ImageFont.truetype(FI,30),fill=(230,230,230))
    d.rectangle((0,100,W,230),fill=(28,29,36))
    d.ellipse((30,125,110,205),fill=(80,80,90)); d.text((70,165),"?" if contact.startswith("Unbek") else "#",font=ImageFont.truetype(FI,46),fill=(240,240,240),anchor="mm")
    d.text((130,140),contact,font=ImageFont.truetype(FI,32),fill=(255,255,255))
    d.text((130,182),sub,font=ImageFont.truetype(FR,24),fill=(120,200,120))
    y=270; f=ImageFont.truetype(FI,36)
    for t,side,c in msgs:
        bb=d.multiline_textbbox((0,0),t,font=f,spacing=8); w,h=bb[2]-bb[0],bb[3]-bb[1]
        x0=30 if side=="L" else W-30-w-46
        d.rounded_rectangle((x0,y,x0+w+46,y+h+40),radius=28,fill=c)
        d.multiline_text((x0+23,y+16),t,font=f,fill=(255,255,255),spacing=8)
        y+=h+40+24
    d.rounded_rectangle((25,Hh-110,W-25,Hh-40),radius=35,fill=(35,36,44))
    d.text((60,Hh-75),"Nachricht",font=ImageFont.truetype(FR,28),fill=(130,130,140),anchor="lm")
    im.save(os.path.join(H,"ui",name))
G,B,R=(60,60,68),(40,110,230),(150,25,25)
screen("t3_mine.png","Unbekannte Nummer",[("Psst. Schreiben ist\nkein Sprechen. ;)","L",G),("Wer bist du?","R",B),("Dreh dich um.","L",G),("Geh durch die Tür.\nJETZT.","L",R)])
screen("t3_hers.png","031",[("Psst. Schreiben ist\nkein Sprechen. ;)","R",B),("Wer bist du?","L",G),("Dreh dich um.","R",B),("Geh durch die Tür.\nJETZT.","R",B)])
