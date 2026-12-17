"""Korte Kompi-video (10-15 s), besluit Nathan 17 dec 2026. Geen nieuwe ElevenLabs-credits: beat en geluidjes uit code,
optioneel bestaande stem (wav uit een oude video: ffmpeg -i oud.mp4 -vn -ac 1 -ar 44100 <naam>.wav).
Gebruik: voeg een item toe aan V plus tekeningen in hook_art/a_art, dan: python3 build_kort.py <naam> (uitvoer in de huidige map)."""
import os,sys,math,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image,ImageDraw
from kompi_lib import kompi,panel,ct,f,W,H,GREEN,WHITE
FPS=30; DUR=13.2
def clamp(x): return max(0.0,min(1.0,x))
def back(x):
    x=clamp(x); c=1.9
    return 1+(c+1)*(x-1)**3+c*(x-1)**2
def ease(x): x=clamp(x); return 1-(1-x)**3
INK=(30,40,60); RED=(226,84,84); NAVY=(22,38,72)
def text(im,t,size,cx,cy,col=WHITE,scale=1.0,angle=0,weight="ExtraBold",stroke=0):
    if scale<=0.02: return
    fn=f(weight,size); d=ImageDraw.Draw(im)
    w=int(d.textlength(t,font=fn))+40; h=int(size*1.5)
    layer=Image.new("RGBA",(w,h),(0,0,0,0))
    ImageDraw.Draw(layer).text((20,int(size*.1)),t,font=fn,fill=col,stroke_width=stroke,stroke_fill=NAVY)
    if scale!=1: layer=layer.resize((max(1,int(w*scale)),max(1,int(h*scale))),Image.LANCZOS)
    if angle: layer=layer.rotate(angle,expand=True,resample=Image.BICUBIC)
    im.paste(layer,(int(cx-layer.width/2),int(cy-layer.height/2)),layer)
def subcard(im,cx,cy,angle=0,scale=1.0,note="Laatst gebruikt: ?",red=False,stamp=0):
    c=Image.new("RGBA",(760,420),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle([0,0,759,419],44,fill=(255,255,255))
    d.rounded_rectangle([40,44,150,154],28,fill=(130,110,220))
    d.polygon([(78,70),(78,128),(124,99)],fill=WHITE)
    d.text((185,52),"Abonnement",font=f("ExtraBold",56),fill=INK)
    d.text((185,120),"voorbeeld",font=f("SemiBold",32),fill=(120,130,150))
    d.text((40,200),"€12 per maand",font=f("ExtraBold",78),fill=INK)
    d.rounded_rectangle([40,320,720,386],20,fill=(253,232,232) if red else (238,241,246))
    d.text((64,332),note,font=f("Bold",34),fill=RED if red else (90,100,120))
    if stamp>0:
        s=Image.new("RGBA",(600,170),(0,0,0,0)); sd=ImageDraw.Draw(s)
        sd.rounded_rectangle([6,6,593,163],30,outline=(25,160,115),width=14,fill=(255,255,255,235))
        ct(sd,"OPGEZEGD",f("ExtraBold",90),300,30,(25,160,115))
        k=1+1.6*(1-ease(stamp))
        s=s.resize((int(600*k),int(170*k))).rotate(12,expand=True,resample=Image.BICUBIC)
        c.alpha_composite(s,(max(0,380-s.width//2),max(0,210-s.height//2))) if s.width<=760 else None
    if scale!=1: c=c.resize((int(760*scale),int(420*scale)),Image.LANCZOS)
    c=c.rotate(angle,expand=True,resample=Image.BICUBIC)
    im.paste(c,(int(cx-c.width/2),int(cy-c.height/2)),c)
def coin(d,x,y,r=44):
    d.ellipse([x-r,y-r,x+r,y+r],fill=(255,205,70),outline=(190,140,30),width=7)
    ct(d,"€",f("ExtraBold",48),x,y-30,(140,100,20))
import wave
import numpy as np
R=44100
rng=np.random.default_rng(1)
def beat(D):
    a=np.zeros(int(R*D))
    rng=np.random.default_rng(1)
    def add(t,s,v=1.0):
        i=int(t*R); n=min(len(s),len(a)-i)
        if n>0: a[i:i+n]+=s[:n]*v
    def tt(d): return np.arange(int(R*d))/R
    def kick():
        t=tt(.25); return np.sin(2*np.pi*(50*t+70*(1-np.exp(-t*30))/30))*np.exp(-t*14)
    def hat():
        t=tt(.05); n=rng.standard_normal(len(t)); return np.diff(n,prepend=0)*np.exp(-t*90)
    def pluck(fr,d=.22):
        t=tt(d); return (np.sin(2*np.pi*fr*t)+.3*np.sin(4*np.pi*fr*t))*np.exp(-t*14)*np.minimum(1,t*300)
    def pop():
        t=tt(.12); return np.sin(2*np.pi*(350*t+2500*t*t))*np.exp(-t*30)
    def whoosh():
        t=tt(.35); n=rng.standard_normal(len(t)); k=np.ones(30)/30
        return np.convolve(n,k,'same')*np.sin(np.pi*t/.35)**2*3
    def ding(fr=1318):
        t=tt(.5); return (np.sin(2*np.pi*fr*t)+.5*np.sin(2*np.pi*fr*1.5*t))*np.exp(-t*9)
    return a,add,kick,hat,pluck,pop,whoosh,ding
V={
 "boodschappen":dict(cuts=[(4.44,7.23),(0.0,3.02),(15.95,18.59)],
   subs=["Jij die niets doet loopt met honger door de winkel.","Slimme jij schrijft een lijstje voor ze naar de supermarkt gaat.","Probeer nu 7 dagen gratis. Daarna vanaf 3,75 euro per maand."],
   hook=("Met honger naar","de supermarkt?"),bar=None),
 "feestdagen":dict(cuts=[(5.27,8.44),(0.0,3.16),(13.24,17.72)],
   subs=["Jij die niets doet kijkt pas in januari naar de rekening.","Slimme jij spreekt vooraf een bedrag af voor de feestdagen.","Probeer nu 7 dagen gratis. Daarna vanaf 3,75 euro per maand."],
   hook=("Wat kost","december jou?"),bar=None),
 "kleine_bedragen":dict(cuts=[(2.46,6.63),(9.09,12.49),(20.36,24.97)],
   subs=["Bijvoorbeeld 4 euro per dag. Dat is ongeveer 120 euro per maand.","Slimme jij telt het één keer op en kiest wat het haar waard is.","Probeer nu 7 dagen gratis. Daarna vanaf 3,75 euro per maand."],
   hook=("4 euro per dag.","En per maand?"),bar="Voorbeeld, jouw bedrag kan anders zijn"),
}
def wrap(d,t,fn,mw):
    out=[];c=""
    for w in t.split():
        x=(c+" "+w).strip()
        if d.textlength(x,font=fn)<=mw: c=x
        else: out.append(c); c=w
    return out+[c]
def box(d,x,y,w,h,col,r=30,**k): d.rounded_rectangle([x,y,x+w,y+h],r,fill=col,**k)
def apple(d,x,y,i):
    c=[(226,84,84),(255,190,60),(110,190,90),(150,110,220)][i%4]
    if i%2: box(d,x-40,y-60,80,120,c,18); box(d,x-24,y-20,48,30,WHITE,6)
    else: d.ellipse([x-52,y-52,x+52,y+52],fill=c); d.line([(x,y-52),(x+14,y-76)],fill=(80,120,60),width=10)
def hook_art(n,im,d,u):
    if n=="boodschappen":
        for i in range(9):
            st=.12+i*.22
            if u>st:
                p=ease((u-st)/.45); x=380+(i%3)*160+(20 if i>=3 else 0); ty=1010-(i//3)*120
                apple(d,x,int(500+(ty-500)*p),i)
        d.polygon([(230,880),(850,880),(780,1110),(310,1110)],outline=WHITE,width=16)
        d.line([(230,880),(150,800)],fill=WHITE,width=16)
        for x in (380,700): d.ellipse([x-36,1130,x+36,1202],fill=WHITE)
        kompi(d,540,1330+int(8*math.sin(u*14)),95,"sad",tint=(140,175,165))
    elif n=="feestdagen":
        h=int(120+640*ease(u/2.6)); y=620
        box(d,300,y,480,h,(255,255,255),14)
        ct(d,"BON DECEMBER",f("ExtraBold",44),540,y+30,INK)
        for i,l in enumerate(["cadeaus","eten","uitjes","kerstboom","vuurwerk","nog iets..."]):
            yy=y+120+i*90
            if yy<y+h-60: d.text((340,yy),l,font=f("SemiBold",40),fill=INK); d.text((650,yy),"€ ...",font=f("Bold",40),fill=RED)
        kompi(d,180,1270-int(30*abs(math.sin(u*7))),90,"sad",tint=(140,175,165))
    else:
        n_=min(30,1+int(u*11))
        for i in range(n_): coin(d,300+(i%6)*96,1070-(i//6)*88,40)
        ct(d,f"dag {n_}",f("ExtraBold",70),540,1125)
        ct(d,f"€{4*n_}",f("ExtraBold",150),540,475,GREEN)
        kompi(d,540,1330+int(8*math.sin(u*9)),95,"happy")
def a_art(n,im,d,u):
    if n=="boodschappen":
        box(d,250,520,580,560,WHITE,40); ct(d,"Lijstje",f("ExtraBold",70),540,550,INK)
        for i,l in enumerate(["Brood","Groente","Fruit","Koffie"]):
            y=690+i*92; box(d,310,y,56,56,(238,241,246),12)
            d.text((400,y),l,font=f("Bold",48),fill=INK)
            if u>.5+i*.45: d.line([(318,y+28),(336,y+46),(372,y+4)],fill=(25,160,115),width=12)
    elif n=="feestdagen":
        box(d,250,600,580,420,WHITE,40); ct(d,"December",f("ExtraBold",60),540,630,INK)
        ct(d,"mijn bedrag",f("SemiBold",44),540,720,(100,110,130))
        ct(d,"€ ___" if u<1.0 else "gekozen ✓",f("ExtraBold",100),540,810,(25,160,115))
    else:
        for i,(a,b,st) in enumerate([("per dag","€4",0),("per maand","± €120",.6),("per jaar","€1.460",1.3)]):
            if u>st:
                y=520+i*190; dx=int((1-back((u-st)/.35))*700)
                box(d,200+dx,y,680,160,WHITE,30); d.text((240+dx,y+50),a,font=f("Bold",48),fill=INK)
                d.text((840+dx-d.textlength(b,font=f("ExtraBold",80)),y+32),b,font=f("ExtraBold",80),fill=(25,160,115))
def audio(n,cfg):
    # Met oude stem: cfg['cuts'] + n.wav. Zonder stem: cfg['durs'] = seconden per scene (hook, slimme jij, afsluiting).
    out=np.zeros(int(R*40)); segs=[]; t=0.25
    if cfg.get('cuts'):
        with wave.open(n+'.wav') as w: src=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
        for (a,b) in cfg['cuts']:
            c=src[int(a*R):int(b*R)].copy(); r=int(.02*R); c[:r]*=np.linspace(0,1,r); c[-r:]*=np.linspace(1,0,r)
            i=int(t*R); out[i:i+len(c)]+=c; segs.append((t,t+len(c)/R)); t+=len(c)/R+.08
    else:
        for d in cfg['durs']: segs.append((t,t+d)); t+=d+.08
    D=round(t+1.0,2); out=out[:int(D*R)]
    a,add,kick,hat,pluck,pop,whoosh,ding=beat(D)
    bt=60/116; notes=[220,262,330,262,196,247,294,247,175,220,262,220,196,247,294,392]
    for i in range(int(D/bt)+1):
        add(i*bt,kick(),.45); add(i*bt+bt/2,hat(),.09); add(i*bt,pluck(notes[i%16]),.13)
    add(0,pop(),.5); add(.12,pop(),.5)
    for s,_ in segs[1:]: add(s-.15,whoosh(),.3)
    add(segs[1][0]+1.0,ding(),.2); add(D-1.0,ding(1568),.3)
    a=a[:len(out)]; a=a/np.abs(a).max()*.16
    mix=out/max(1e-9,np.abs(out).max())*.85+a*(1 if cfg.get('cuts') else 4); mix*=np.minimum(1,(D-np.arange(len(mix))/R)/.4)
    mix=mix/max(1,np.abs(mix).max())*.95
    with wave.open(n+'_mix.wav','wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((mix*32767).astype(np.int16).tobytes())
    return segs,D
def make(n):
    cfg=V[n]; segs,D=audio(n,cfg); s1,s2=segs[1][0]-.08,segs[2][0]-.08
    def draw(t):
        im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im); idx=0
        if t<s1:
            panel(d,(0,0,W,H),(38,74,132),(18,30,60))
            h1,h2=cfg['hook']
            text(im,h1,104,540,240,scale=back(t/.25+.45)); text(im,h2,104,540,370,GREEN,scale=back((t-.1)/.3+.3))
            hook_art(n,im,ImageDraw.Draw(im),t)
        elif t<s2:
            idx=1; u=t-s1
            panel(d,(0,0,W,H),(120,200,240),(250,220,160)); d.rectangle([0,1420,W,H],fill=(240,214,150))
            text(im,"Slimme jij",130,540,320,(40,60,90),scale=back(u/.3))
            d=ImageDraw.Draw(im); a_art(n,im,d,u)
            kompi(d,540,1260-int(30*abs(math.sin(u*5))),100,"happy",shades=True)
        else:
            idx=2; u=t-s2
            panel(d,(0,0,W,H),(30,60,110),(18,30,60))
            text(im,"Probeer",90,540,290,scale=back(u/.3)); text(im,"7 dagen gratis",132,540,440,GREEN,scale=back((u-.15)/.3))
            text(im,"daarna vanaf",64,540,610,scale=back((u-1.0)/.3)); text(im,"€3,75 per maand",104,540,720,GREEN,scale=back((u-1.4)/.3))
            d=ImageDraw.Draw(im)
            for i,ln in enumerate(["via de website · jaarabonnement €44,99 · maandelijks €4,99","opzeggen kan altijd · start met €0,01 iDEAL-controle"]):
                ct(d,ln,f("SemiBold",30),540,810+i*42,(200,214,230))
            text(im,"Link in bio ↓",100,540,1000,scale=back((u-1.8)/.3)*(1+.04*math.sin(t*9)))
            d=ImageDraw.Draw(im); kompi(d,540,1250-int(30*abs(math.sin(u*4))),100,"happy",shades=True)
        d=ImageDraw.Draw(im)
        ct(d,"Mijnbudgetkompas",f("Bold",40),540,90,(20,100,80) if idx==1 else GREEN)
        if cfg['bar']:
            box(d,160,1450,760,56,(10,16,34),16); ct(d,cfg['bar'],f("SemiBold",28),540,1460,GREEN)
        fn=f("ExtraBold",44); L=wrap(d,cfg['subs'][idx],fn,900)
        box(d,60,1525,960,len(L)*58+30,(10,16,34),28)
        for i,l in enumerate(L): ct(d,l,fn,540,1538+i*58)
        box(d,160,1720,760,60,(10,16,34),18); ct(d,"Algemene info, geen persoonlijk financieel advies.",f("SemiBold",28),540,1732,(220,228,240))
        return im
    out=f"video_kompi_{n}_kort.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-i",n+"_mix.wav","-t",str(D),"-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k",out],stdin=subprocess.PIPE)
    for i in range(int(D*30)): p.stdin.write(draw(i/30).tobytes())
    p.stdin.close(); p.wait()
    ts=[0.05,s1*.8,s1+1.9,D-.3]
    for k,t in enumerate(ts): subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",out,"-frames:v","1","-vf","scale=270:-1",f"g_{n}_{k}.png"],check=True)
    print(n,D,[round(a,1) for a,_ in segs])
if __name__ == "__main__":
    for n in (sys.argv[1:] or V): make(n)
