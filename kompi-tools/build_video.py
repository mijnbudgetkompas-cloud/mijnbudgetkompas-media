"""Generieke Kompi-videobouwer.
Gebruik: python3 build_video.py <id> <voice.mp3> <uitvoer.mp4> [--silent SECONDEN]
Specs staan in specs.py (VOORBEELD: SPECS['abonnementen']). Tijden van de ondertitels komen uit de audio (silencedetect), per zin."""
import sys, os, re, math, json, subprocess, shutil
from PIL import Image, ImageDraw
from kompi_lib import kompi, panel, ct, f, W, H, GREEN, WHITE
from specs import SPECS, CLOSE
FPS=20; NAVY=(22,38,72)
def wrap(d,t,font,maxw):
    out=[];cur=""
    for w in t.split():
        x=(cur+" "+w).strip()
        if d.textlength(x,font=font)<=maxw: cur=x
        else: out.append(cur);cur=w
    if cur: out.append(cur)
    return out
def ctl(d,txt,font,y,col,cx=540,maxw=940):
    for ln in wrap(d,txt,font,maxw):
        ct(d,ln,font,cx,y,col); y+=int(font.size*1.2)
    return y
def bubble(d,x,y,text,font,fill=(255,255,255),col=(30,40,60)):
    w=d.textlength(text,font=font)+50
    x0=max(20,min(x-w/2,W-20-w))
    d.rounded_rectangle([x0,y,x0+w,y+84],30,fill=fill); d.text((x0+25,y+16),text,font=font,fill=col)
def split(d,t,head,subA,subB,hi,bubA,bubB):
    panel(d,(0,260,540,1600),(120,200,240),(250,220,160)); panel(d,(540,260,1080,1600),(110,120,135),(70,80,95))
    d.line([(540,260),(540,1600)],fill=WHITE,width=6)
    bob=int(8*math.sin(t*4))
    d.ellipse([400,470,500,570],fill=(255,214,90))
    d.rectangle([0,1250,540,1600],fill=(240,214,150))
    d.ellipse([700,330,880,430],fill=(150,155,170)); d.ellipse([820,350,960,440],fill=(150,155,170))
    kompi(d,290,1130+bob,120,"happy",shades=True)
    kompi(d,810,1130-bob//2,120,"sad",tint=(140,175,165))
    ct(d,head,f("ExtraBold",54),W/2,140)
    ct(d,"Slimme jij",f("ExtraBold",60),270,330,(40,60,90)); ctl(d,subA or "",f("SemiBold",36),410,(40,60,90),270,480)
    ct(d,"Jij die niets doet",f("ExtraBold",54),810,570,(235,240,248)); ctl(d,subB or "",f("SemiBold",36),650,(235,240,248),810,480)
    if hi=="A" and bubA: bubble(d,290,880,bubA,f("Bold",34))
    if hi=="B" and bubB: bubble(d,810,880,bubB,f("Bold",34),fill=(220,225,235))
def card(d,t,lines,sub=None,shades=False):
    panel(d,(0,260,1080,1600),(30,60,110),(22,38,72))
    y=380
    for txt,size,col in lines:
        font=f("ExtraBold",size); c=GREEN if col=="g" else (200,214,230) if col=="s" else WHITE
        y=ctl(d,txt,font,y,c)+8
    if sub: ctl(d,sub,f("SemiBold",34),y+30,(200,214,230))
    kompi(d,540,1330+int(10*math.sin(t*4)),110,"happy",shades=shades)
def timings(vo,mp3):
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp3]))
    out=subprocess.run(["ffmpeg","-i",mp3,"-af","silencedetect=noise=-35dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
    gaps=[(a,b) for a,b in zip(st,en)]
    lead=gaps[0][1] if gaps and gaps[0][0]<0.05 else 0.0
    trail=st[-1] if len(st)>len(en) else dur
    chars=[len(s)+8 for s in vo]; tot=sum(chars); span=trail-lead
    bounds=[lead]; acc=0
    for c in chars[:-1]:
        acc+=c; guess=lead+span*acc/tot
        cand=[(abs((a+b)/2-guess),(a+b)/2) for a,b in gaps if lead<a and b<trail-0.2 and abs((a+b)/2-guess)<1.0]
        bounds.append(min(cand)[1] if cand else guess)
    bounds=sorted(bounds)
    segs=[]
    for i,s in enumerate(vo):
        a=0.0 if i==0 else bounds[i]; b=bounds[i+1] if i+1<len(vo) else dur
        segs.append((a,b,s))
    return segs,dur
def build(vid,mp3,outmp4,silent=None):
    sp=SPECS[vid]; vo=[s for s,_ in sp["scenes"]]; sc=[c for _,c in sp["scenes"]]
    if mp3: SEG,dur=timings(vo,mp3)
    else:
        n=sum(len(s)+8 for s in vo); SEG=[];a=0
        for s in vo:
            b=a+silent*(len(s)+8)/n; SEG.append((a,b,s)); a=b
        dur=silent
    bar=sp.get("bar")
    def draw(t):
        im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im)
        ct(d,"Mijnbudgetkompas",f("Bold",40),W/2,60,GREEN)
        idx=0
        for i,(a,b,_) in enumerate(SEG):
            if a<=t<b: idx=i
        s=sc[idx]
        if s[0]=="split": split(d,t,*s[1:])
        elif s[0]=="card": card(d,t,s[1],s[2] if len(s)>2 else None,s[3] if len(s)>3 else False)
        elif s[1]==1:
            card(d,t,[("Probeer nu",72,"w"),("7 dagen gratis",110,"g"),("Daarna vanaf",56,"w"),("€3,75 per maand",84,"g")],"Jaarabonnement €44,99 · maandelijks €4,99 · opzeggen kan altijd · start met €0,01 iDEAL-controle",True)
        else:
            card(d,t,[("De eerste 100 gebruikers",60,"w"),("krijgen daar nog",56,"w"),("10% korting",120,"g"),("op, 12 maanden lang",56,"w"),("Link in bio",64,"w")],None,True)
        lab=None
        if bar: lab=("Reclame" if s[0]=="close" and "Reclame" in bar else bar)
        if lab:
            d.rounded_rectangle([60,1620,1020,1700],20,fill=(0,0,0)); ct(d,lab,f("SemiBold",32),W/2,1646,GREEN)
        txt=SEG[idx][2]; fnt=f("ExtraBold",38); lines=wrap(d,txt,fnt,940); h=len(lines)*48+20
        ov=Image.new("RGBA",(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
        od.rounded_rectangle([50,1712,1030,1712+h],20,fill=(0,0,0,140)); im=Image.alpha_composite(im.convert("RGBA"),ov).convert("RGB"); d=ImageDraw.Draw(im)
        for i,ln in enumerate(lines): ct(d,ln,fnt,W/2,1722+i*48,WHITE)
        ct(d,"Algemene info, geen persoonlijk financieel advies.",f("SemiBold",24),W/2,1886,(200,214,230))
        return im
    fr="frames_"+vid; shutil.rmtree(fr,ignore_errors=True); os.makedirs(fr)
    total=dur+0.15
    for i in range(int(total*FPS)): draw(i/FPS).save(f"{fr}/f{i:05d}.png")
    cmd=["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",f"{fr}/f%05d.png"]
    cmd+=["-i",mp3] if mp3 else ["-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
    cmd+=["-t",str(total),"-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-shortest",outmp4]
    subprocess.run(cmd,check=True); shutil.rmtree(fr,ignore_errors=True)
    print("ok",vid,round(total,1),"s",[round(a,1) for a,_,_ in SEG])
if __name__=="__main__":
    vid,mp3,out=sys.argv[1:4]
    sil=float(sys.argv[sys.argv.index("--silent")+1]) if "--silent" in sys.argv else None
    build(vid,None if mp3=="-" else mp3,out,sil)
