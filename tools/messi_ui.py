import os
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__))
FI="/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
W,Hh=540,1164
im=Image.new("RGB",(W,Hh),(250,250,250)); d=ImageDraw.Draw(im)
f=lambda s,b=True: ImageFont.truetype(FI if b else FR,s)
d.text((40,40),"07:12",font=f(30),fill=(20,20,20))
d.ellipse((40,120,200,280),fill=(230,230,230),outline=(90,160,230),width=8)
d.text((120,200),"10",font=f(70),fill=(40,90,200),anchor="mm")
for i,(n,l) in enumerate([("1.412","Beiträge"),("500 Mio.","Follower"),("612","Gefolgt")]):
    x=[262,375,478][i]
    d.text((x,175),n,font=f(26),fill=(20,20,20),anchor="mm")
    d.text((x,215),l,font=f(19,False),fill=(90,90,90),anchor="mm")
d.text((40,300),"Fussball-Legende  |  #10",font=f(28),fill=(20,20,20))
d.rounded_rectangle((40,350,W-40,410),radius=14,fill=(30,120,240))
d.text((W/2,380),"Bearbeiten",font=f(26),fill=(255,255,255),anchor="mm")
y=450
for t,c in [("642.318 neue Benachrichtigungen",(230,40,60)),("98.411 neue Nachrichten",(30,120,240)),("Verpasster Anruf: Trainer (12)",(30,160,80))]:
    d.rounded_rectangle((30,y,W-30,y+95),radius=22,fill=(255,255,255),outline=(225,225,225),width=3)
    d.ellipse((50,y+22,100,y+72),fill=c)
    d.text((120,y+47),t,font=f(24),fill=(20,20,20),anchor="lm")
    y+=115
for r in range(2):
    for k in range(3):
        d.rectangle((30+k*163,y+10+r*165,30+k*163+155,y+10+r*165+155),fill=[(200,60,60),(240,240,240),(60,60,70),(230,180,40),(60,120,200),(200,200,200)][r*3+k])
im.save(os.path.join(H,"ui","m_phone.png"))
