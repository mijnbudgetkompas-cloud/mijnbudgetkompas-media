import sys, json, math, subprocess, os
from PIL import Image, ImageDraw
from kompi_lib import *
FPS=20
# (start, end, tekst) in seconden; wordt later vervangen door tijden uit de voice-over
SEG=json.load(open(sys.argv[1])) if len(sys.argv)>1 else [
 (0.0,2.4,"Twee versies van jou, 1 januari."),
 (2.4,6.8,"Tot en met 31 december kun je nog van zorgverzekeraar wisselen."),
 (6.8,9.6,"Jij A heeft vergeleken en kijkt wat past."),
 (9.6,13.2,"Jij B laat het zitten en zit er weer een jaar aan vast."),
 (13.2,19.0,"Voor 2027 is het verschil tussen de laagste en de hoogste basispremie ruim zeshonderd euro per jaar."),
 (19.0,22.8,"Dat is het uiterste. Bij jou kan het minder zijn, of niets."),
 (22.8,26.6,"Vergelijk daarom nu, bijvoorbeeld via onze partner Zorgkiezer."),
 (26.6,29.4,"Kijk in de app wat jij nu betaalt."),
 (29.4,34.2,"Daar vind je nog 67 andere bespaartips, vanaf 3,75 euro per maand."),
 (34.2,39.6,"De eerste 100 gebruikers krijgen 12 maanden lang 10% korting. Link in bio."),
]
END=SEG[-1][1]; TOTAL=END+2.5
NAVY=(22,38,72)
def wrap(d,t,font,maxw):
    out=[];cur=""
    for w in t.split():
        x=(cur+" "+w).strip()
        if d.textlength(x,font=font)<=maxw: cur=x
        else: out.append(cur);cur=w
    if cur: out.append(cur)
    return out
def bubble(d,x,y,text,font,fill=(255,255,255),col=(30,40,60)):
    w=d.textlength(text,font=font)+50
    d.rounded_rectangle([x-w/2,y,x+w/2,y+84],30,fill=fill)
    d.text((x-w/2+25,y+16),text,font=font,fill=col)
def split(d,t,hiA=False,hiB=False):
    panel(d,(0,260,540,1600),(120,200,240),(250,220,160)); panel(d,(540,260,1080,1600),(110,120,135),(70,80,95))
    d.line([(540,260),(540,1600)],fill=WHITE,width=6)
    bob=int(8*math.sin(t*4))
    d.ellipse([400,470,500,570],fill=(255,214,90))
    d.rectangle([0,1000,540,1130],fill=(60,170,210)); d.rectangle([0,1130,540,1600],fill=(240,214,150))
    d.line([(70,1550),(110,1000)],fill=(120,80,40),width=22)
    for a in range(-60,61,30):
        ex=110+160*math.cos(math.radians(a-90+30)); ey=1000+110*math.sin(math.radians(a-90+30)); d.line([(110,1000),(ex,ey)],fill=(40,140,80),width=16)
    kompi(d,290,1180+bob,120,"happy",shades=True)
    d.polygon([(450,1190+bob),(520,1190+bob),(485,1250+bob)],fill=(255,120,80)); d.line([(485,1250+bob),(485,1300+bob)],fill=WHITE,width=6)
    d.ellipse([700,330,880,430],fill=(150,155,170)); d.ellipse([820,350,960,440],fill=(150,155,170))
    for i in range(10):
        x=720+i*24; y=450+((t*160+i*17)%50); d.line([(x,y),(x-8,y+34)],fill=(170,200,240),width=4)
    kompi(d,810,1180-bob//2,120,"sad",tint=(140,175,165))
    d.rectangle([700,1270,760,1330],fill=WHITE); d.arc([740,1280,780,1320],270,90,fill=WHITE,width=6)
    ct(d,"Jij A",f("ExtraBold",64),270,330,(40,60,90)); ct(d,"heeft vergeleken",f("SemiBold",36),270,410,(40,60,90))
    ct(d,"Jij B",f("ExtraBold",64),810,570,(235,240,248)); ct(d,"heeft niet gekeken",f("SemiBold",36),810,650,(235,240,248))
    if hiA: bubble(d,290,900,"Dit past bij mij!",f("Bold",34))
    if hiB: bubble(d,810,900,"Weer een jaar vast...",f("Bold",34),fill=(220,225,235))
def card(d,t,lines,sub=None,kompi_mood="happy",shades=False):
    panel(d,(0,260,1080,1600),(30,60,110),(22,38,72))
    y=380
    for txt,font,col in lines:
        y=ctl(d,txt,font,y,col)
    if sub: ctl(d,sub,f("SemiBold",34),y+30,(200,214,230))
    bob=int(10*math.sin(t*4))
    kompi(d,540,1330+bob,110,kompi_mood,shades=shades)
def ctl(d,txt,font,y,col):
    for ln in wrap(d,txt,font,940):
        ct(d,ln,font,540,y,col); y+=int(font.size*1.2)
    return y
def draw(t):
    im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im)
    ct(d,"Mijnbudgetkompas",f("Bold",40),W/2,60,GREEN)
    idx=0
    for i,(a,b,_) in enumerate(SEG):
        if a<=t<b: idx=i
    if t>=END: idx=99
    if idx==0: split(d,t); ct(d,"Twee versies van jou, 1 januari",f("ExtraBold",56),W/2,140)
    elif idx in (1,): split(d,t); ct(d,"Overstappen kan t/m 31 december",f("ExtraBold",50),W/2,145)
    elif idx==2: split(d,t,hiA=True); ct(d,"Overstappen kan t/m 31 december",f("ExtraBold",50),W/2,145)
    elif idx==3: split(d,t,hiB=True); ct(d,"Overstappen kan t/m 31 december",f("ExtraBold",50),W/2,145)
    elif idx in (4,5):
        card(d,t,[("Basisverzekering 2027",f("Bold",48),(200,214,230)),("Verschil laagste en hoogste premie",f("Bold",44),WHITE),("tot ± €649",f("ExtraBold",120),GREEN),("per jaar",f("ExtraBold",64),GREEN)],
             "Uiterste verschil, geen belofte. Bij jou kan het minder zijn, of niets." if idx==5 else None, "happy")
        ct(d,"Bron: Welingelichte Kringen, 13 nov 2026",f("SemiBold",28),W/2,1560,(200,214,230))
    elif idx==6:
        card(d,t,[("Vergelijk bijvoorbeeld via",f("Bold",50),WHITE),("partner Zorgkiezer",f("ExtraBold",84),GREEN)],"Wat past, verschilt per persoon.","happy",True)
    elif idx==7:
        card(d,t,[("Kijk in de app",f("ExtraBold",84),GREEN),("wat jij nu betaalt",f("ExtraBold",64),WHITE)],None,"happy",True)
    elif idx==8:
        card(d,t,[("Nog 67 andere",f("ExtraBold",84),GREEN),("bespaartips in de app",f("ExtraBold",60),WHITE),("vanaf €3,75 per maand",f("ExtraBold",56),WHITE)],"Jaarabonnement, daarna maandelijks opzegbaar na het eerste jaar" if False else "Jaarabonnement €44,99 · maandelijks €4,99","happy",True)
    elif idx==9:
        card(d,t,[("De eerste 100 gebruikers",f("ExtraBold",64),WHITE),("12 maanden lang",f("ExtraBold",64),WHITE),("10% korting",f("ExtraBold",120),GREEN)],"Link in bio","happy",True)
    else:
        panel(d,(0,260,1080,1600),(30,60,110),(22,38,72))
        ct(d,"Mijnbudgetkompas",f("ExtraBold",84),W/2,640,GREEN); ct(d,"Link in bio",f("Bold",64),W/2,780,WHITE)
        kompi(d,540,1180+int(10*math.sin(t*4)),120,"happy",shades=True)
    # label Reclame + disclaimer
    if idx!=99:
        d.rounded_rectangle([60,1620,1020,1700],20,fill=(0,0,0)); ct(d,"Reclame  ·  Verbeelding, geen belofte" if idx<7 else "Reclame",f("SemiBold",32),W/2,1646,GREEN)
        # ondertitel
        txt=SEG[idx][2]; fnt=f("ExtraBold",46); lines=wrap(d,txt,fnt,900); h=len(lines)*58+30
        y0=1330 if idx>=4 else 1380
        y0=1700-h-0
        d.rounded_rectangle([50,1705-0,1030,1705],0,fill=None)
    # ondertitelvak onder Reclame-balk
    if idx!=99:
        txt=SEG[idx][2]; fnt=f("ExtraBold",38); lines=wrap(d,txt,fnt,940); h=len(lines)*48+20
        ov=Image.new("RGBA",(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
        od.rounded_rectangle([50,1712,1030,1712+h],20,fill=(0,0,0,140)); im=Image.alpha_composite(im.convert("RGBA"),ov).convert("RGB"); d=ImageDraw.Draw(im)
        for i,ln in enumerate(lines): ct(d,ln,fnt,W/2,1722+i*48,WHITE)
    ct(d,"Algemene info, geen persoonlijk financieel advies.",f("SemiBold",24),W/2,1886,(200,214,230))
    return im
out="frames"; os.makedirs(out,exist_ok=True)
for fn in os.listdir(out): os.remove(os.path.join(out,fn))
n=int(TOTAL*FPS)
for i in range(n): draw(i/FPS).save(f"{out}/f{i:05d}.png")
audio=sys.argv[2] if len(sys.argv)>2 else None
cmd=["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",f"{out}/f%05d.png"]
cmd+= ["-i",audio] if audio else ["-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
cmd+=["-t",str(TOTAL),"-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-shortest","kompi_zorg.mp4"]
subprocess.run(cmd,check=True)
print("ok",TOTAL)
