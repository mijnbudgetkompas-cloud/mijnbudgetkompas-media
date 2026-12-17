"""Korte Kompi-video met verhaal: vraag, probleem, oplossing in Mijnbudgetkompas, wat je doet, afsluiting.
Gebruik: python3 build_app.py <naam> (verwacht <naam>.mp3 in de huidige map; bouwt op kompi-tools/build_kort.py)."""
import sys,math,subprocess,wave,numpy as np
sys.path.insert(0,'/home/claude/mijnbudgetkompas-media/kompi-tools')
from build_kort import *
from PIL import Image,ImageDraw
def W_(s): return [(w,float(a),float(b)) for w,a,b in (x.split('|') for x in s.split())]
WORDS={
"boodschappen":W_("Meer|0|.2 in|.24|.36 je|.4|.46 mandje|.48|.76 dan|.8|.93 gepland?|.96|1.84 Je|1.92|2 ging|2.08|2.16 voor|2.24|2.32 brood|2.4|2.64 en|2.68|2.72 melk.|2.84|3.52 Zet|3.56|3.68 je|3.76|3.84 boodschappen|3.88|4.24 in|4.28|4.32 de|4.4|4.48 app|4.64|4.8 en|4.88|4.96 zie|5.04|5.12 wat|5.2|5.28 je|5.32|5.36 deze|5.44|5.68 maand|5.72|5.84 al|5.92|6 uitgaf.|6.08|6.88 Met|6.92|6.96 een|7.04|7.12 lijstje|7.2|7.52 koop|7.6|7.76 je|7.8|7.84 gerichter.|7.92|8.8 Probeer|8.88|9.12 7|9.2|9.44 dagen|9.52|9.68 gratis,|9.76|10.4 daarna|10.48|10.88 vanaf|10.96|11.2 3,75|11.25|12.36 per|12.4|12.48 maand.|12.56|12.96"),
"feestdagen":W_("Wat|0|.24 kost|.28|.48 december|.6|.96 jou?|1|1.36 Cadeaus,|1.68|2.4 eten,|2.64|3.04 uitjes.|3.16|3.8 Zet|4|4.16 het|4.2|4.24 in|4.28|4.32 de|4.4|4.48 app|4.6|4.72 en|4.8|4.88 zie|4.96|5.04 wat|5.12|5.2 er|5.24|5.28 overblijft.|5.36|6.12 Dan|6.32|6.48 pas|6.56|6.72 je|6.76|6.8 op|6.88|6.96 tijd|7|7.2 aan,|7.28|7.68 niet|7.72|7.84 pas|7.92|8.08 in|8.12|8.16 januari.|8.24|8.92 Probeer|9.12|9.44 7|9.52|9.76 dagen|9.84|10 gratis,|10.08|10.8 daarna|10.84|11.2 vanaf|11.28|11.52 3,75|11.56|12.64 per|12.72|12.8 maand.|12.84|13.36"),
"kleine_bedragen":W_("4|0|.21 euro|.24|.59 per|.64|.77 dag.|.8|1.28 Wat|1.6|1.68 is|1.76|1.84 dat|1.92|2 per|2.04|2.08 jaar?|2.16|2.64 Bijvoorbeeld|2.8|3.28 1460|3.52|4.08 euro.|4.16|5.12 Houd|5.36|5.44 je|5.52|5.6 koffie|5.64|5.88 en|5.92|6 snacks|6.08|6.4 bij|6.52|6.64 in|6.68|6.72 de|6.8|6.88 app.|7|7.28 Dan|7.44|7.52 zie|7.6|7.68 je|7.72|7.76 wat|7.8|7.84 ze|7.92|8 kosten,|8.08|8.56 en|8.6|8.64 kies|8.72|8.88 jij|8.96|9.12 wat|9.2|9.28 je|9.32|9.36 mindert.|9.48|10.16 Probeer|10.24|10.56 7|10.64|10.8 dagen|10.88|11.12 gratis,|11.2|11.92 daarna|11.96|12.32 vanaf|12.4|12.64 3,75|12.68|13.72 per|13.76|13.84 maand.|13.92|14.48"),
}
# start van probleem, app, daarna, afsluiting
T={"boodschappen":(1.9,3.54,6.9,8.84),"feestdagen":(1.55,3.95,6.22,9.02),"kleine_bedragen":(2.74,5.28,8.58,10.2)}
G=(25,160,115)
def rr(d,x,y,w,h,col,r=30,**k): d.rounded_rectangle([x,y,x+w,y+h],r,fill=col,**k)
def right(d,t,fn,x,y,col): d.text((x-d.textlength(t,font=fn),y),t,font=fn,fill=col)
def title(im,a,b,u,cols=(WHITE,GREEN),size=96):
    text(im,a,size,540,240,cols[0],scale=back(u/.25+.4)); text(im,b,size,540,365,cols[1],scale=back((u-.1)/.3+.3))
def phone(d,u,head,label,big,rows,prog=None):
    y=470+int((1-ease(u/.35))*1100)
    rr(d,215,y,650,960,(12,18,34),80); rr(d,233,y+18,614,924,(246,249,252),66)
    ct(d,"Mijnbudgetkompas",f("ExtraBold",40),540,y+55,G); ct(d,head,f("SemiBold",34),540,y+115,(100,112,130))
    rr(d,265,y+180,550,230,(22,38,72),36); ct(d,label,f("SemiBold",34),540,y+205,(200,214,230)); ct(d,big,f("ExtraBold",100),540,y+260,GREEN)
    ct(d,"voorbeeld",f("SemiBold",24),540,y+420,(130,140,155))
    for i,(n,v) in enumerate(rows):
        if u>.45+i*.3:
            yy=y+470+i*105; rr(d,265,yy,550,88,WHITE,24,outline=(225,232,240),width=3)
            d.text((295,yy+22),n,font=f("Bold",36),fill=INK); right(d,v,f("ExtraBold",36),785,yy+22,INK)
def sky(d,top=(120,200,240),bot=(250,220,160)):
    panel(d,(0,0,W,H),top,bot)
def scene(n,k,u,im,d,t):
    blue=lambda: panel(d,(0,0,W,H),(38,74,132),(18,30,60))
    grey=lambda: panel(d,(0,0,W,H),(110,120,135),(52,60,76))
    sad=(140,175,165); bob=int(10*math.sin(t*9))
    if n=="boodschappen":
        if k<2:
            blue() if k==0 else grey()
            if k==0: title(im,"Meer in je mandje","dan gepland?",u)
            else: title(im,"Je ging voor","brood en melk",u)
            d2=ImageDraw.Draw(im); cnt=9 if k==0 else 2+int(u*12)
            for i in range(min(9,cnt)):
                p=ease((u-i*.07 if k==0 else u)/.35+(0 if k==0 else .3))
                apple(d2,400+(i%3)*140,int(520+((960-(i//3)*130)-520)*p),i)
            d2.polygon([(230,840),(850,840),(780,1090),(310,1090)],outline=WHITE,width=16)
            d2.line([(230,840),(150,760)],fill=WHITE,width=16)
            for x in (380,700): d2.ellipse([x-36,1110,x+36,1182],fill=WHITE)
            kompi(d2,540,1310+bob,95,"sad" if k else "happy",tint=sad if k else None)
        elif k==2:
            blue(); text(im,"Zet het erin",92,540,270,GREEN,scale=back(u/.3))
            phone(ImageDraw.Draw(im),u,"Deze maand","Boodschappen","€240",[("Supermarkt","€38"),("Supermarkt","€52"),("Bakker","€9")])
        else:
            sky(d); title(im,"Met een lijstje","koop je gerichter",u,((40,60,90),(20,110,85)),90)
            d2=ImageDraw.Draw(im); rr(d2,250,540,580,520,WHITE,40); ct(d2,"Lijstje",f("ExtraBold",70),540,570,INK)
            for i,l in enumerate(["Brood","Melk","Groente","Fruit"]):
                y=700+i*88; rr(d2,310,y,56,56,(238,241,246),12); d2.text((400,y),l,font=f("Bold",48),fill=INK)
                if u>.25+i*.3: d2.line([(318,y+28),(336,y+46),(372,y+4)],fill=G,width=12)
            kompi(d2,540,1250+bob,100,"happy",shades=True)
    elif n=="feestdagen":
        if k==0:
            blue(); title(im,"Wat kost","december jou?",u)
            d2=ImageDraw.Draw(im)
            rr(d2,330,520,420,400,(226,84,84),30); rr(d2,505,520,70,400,(255,205,70),4); rr(d2,330,680,420,70,(255,205,70),4)
            ct(d2,"?",f("ExtraBold",260),540,960,WHITE); kompi(d2,200,1280+bob,90,"sad",tint=sad)
        elif k==1:
            grey(); d2=ImageDraw.Draw(im)
            for i,(l,st) in enumerate([("Cadeaus",0),("Eten",.9),("Uitjes",1.45)]):
                if u>st:
                    y=360+i*230; dx=int((1-back((u-st)/.3))*700)
                    rr(d2,190+dx,y,700,190,WHITE,36); d2.text((240+dx,y+55),l,font=f("ExtraBold",66),fill=INK); right(d2,"€ ...",f("ExtraBold",66),840+dx,y+55,RED)
            kompi(d2,540,1220+bob,100,"sad",tint=sad)
        elif k==2:
            blue(); text(im,"Zie wat er overblijft",80,540,270,GREEN,scale=back(u/.3))
            phone(ImageDraw.Draw(im),u,"December","Resterend budget","€180",[("Cadeaus","€120"),("Eten","€85"),("Uitjes","€45")])
        else:
            sky(d); title(im,"Op tijd","aanpassen",u,((40,60,90),(20,110,85)),120)
            d2=ImageDraw.Draw(im); rr(d2,250,560,580,420,WHITE,40)
            ct(d2,"december",f("ExtraBold",64),540,600,INK); ct(d2,"niet pas in januari",f("SemiBold",44),540,700,(100,112,130))
            if u>.5: ct(d2,"✓",f("ExtraBold",200),540,740,G)
            kompi(d2,540,1230+bob,110,"happy",shades=True)
    else:
        if k==0:
            blue(); title(im,"4 euro per dag.","Per jaar?",u,size=110)
            d2=ImageDraw.Draw(im)
            for i in range(min(30,1+int(u*14))): coin(d2,300+(i%6)*96,950-(i//6)*92,40)
            kompi(d2,540,1240+bob,100,"happy")
        elif k==1:
            grey(); text(im,"Voorbeeld",70,540,330,scale=back(u/.3))
            text(im,"€1.460",250,540,620,(255,170,170),scale=back((u-.5)/.35)); text(im,"per jaar",80,540,820,scale=back((u-.8)/.3))
            d2=ImageDraw.Draw(im); ct(d2,"4 euro x 365 dagen",f("SemiBold",40),540,900,(225,230,240)); kompi(d2,540,1220+bob,110,"sad",tint=sad)
        elif k==2:
            blue(); text(im,"Houd het bij",92,540,270,GREEN,scale=back(u/.3))
            phone(ImageDraw.Draw(im),u,"Deze maand","Koffie en snacks","€120",[("Koffie","€3"),("Broodje","€5"),("Snack","€2")])
        else:
            sky(d); title(im,"Jij kiest wat","je mindert",u,((40,60,90),(20,110,85)),100)
            d2=ImageDraw.Draw(im)
            for i,(l,on) in enumerate([("Koffie",True),("Broodje",False),("Snack",False)]):
                y=560+i*160; rr(d2,250,y,580,130,WHITE,30); d2.text((290,y+36),l,font=f("ExtraBold",52),fill=INK)
                right(d2,"houden ✓" if on else "minder ↓",f("Bold",44),795,y+40,G if on else (200,120,40))
            kompi(d2,540,1180+bob,100,"happy",shades=True)
def chunks(ws):
    out=[];cur=[]
    for w in ws:
        cur.append(w)
        if w[0][-1] in ".?," or len(cur)==5: out.append(cur);cur=[]
    if cur: out.append(cur)
    return out
def make_app(n):
    ws=WORDS[n]; s=T[n]; D=round(ws[-1][2]+1.4,2); LEAD=0
    subprocess.run(["ffmpeg","-v","error","-y","-i",n+".mp3","-ac","1","-ar","44100",n+".wav"],check=True)
    with wave.open(n+'.wav') as w: src=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
    a,add,kick,hat,pluck,pop,whoosh,ding=beat(D)
    bt=60/116; notes=[220,262,330,262,196,247,294,247,175,220,262,220,196,247,294,392]
    for i in range(int(D/bt)+1):
        add(i*bt,kick(),.45); add(i*bt+bt/2,hat(),.09); add(i*bt,pluck(notes[i%16]),.13)
    add(0,pop(),.5)
    for x in s: add(x-.12,whoosh(),.3)
    add(s[1]+.5,ding(),.25)
    a=a/np.abs(a).max()*.14; v=np.zeros(len(a)); m=min(len(src),len(a)); v[:m]=src[:m]
    mix=v/np.abs(v).max()*.85+a; mix*=np.minimum(1,(D-np.arange(len(mix))/R)/.4); mix=mix/max(1,np.abs(mix).max())*.95
    with wave.open(n+'_mix.wav','wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((mix*32767).astype(np.int16).tobytes())
    cta=s[3]; CH=chunks([w for w in ws if w[1]<cta-.05])
    def draw(t):
        im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im)
        k=sum(t>=x-.05 for x in s); u=t-([0]+[x-.05 for x in s])[k]
        if k<4: scene(n,k,u,im,d,t)
        else:
            panel(d,(0,0,W,H),(30,60,110),(18,30,60))
            text(im,"Probeer",90,540,290,scale=back(u/.3+.3)); text(im,"7 dagen gratis",132,540,440,GREEN,scale=back((u-.15)/.3))
            text(im,"daarna vanaf",64,540,610,scale=back((u-1.2)/.3)); text(im,"€3,75 per maand",104,540,720,GREEN,scale=back((u-1.7)/.3))
            d=ImageDraw.Draw(im)
            for i,ln in enumerate(["via de website · jaarabonnement €44,99 · maandelijks €4,99","opzeggen kan altijd · start met €0,01 iDEAL-controle"]):
                ct(d,ln,f("SemiBold",30),540,810+i*42,(200,214,230))
            text(im,"Link in bio ↓",100,540,1000,scale=back((u-2.2)/.3)*(1+.04*math.sin(t*9)))
            d=ImageDraw.Draw(im); ct(d,"Mijnbudgetkompas",f("ExtraBold",64),540,1500,WHITE)
            kompi(d,540,1250-int(30*abs(math.sin(u*4))),100,"happy",shades=True)
        d=ImageDraw.Draw(im)
        ct(d,"Mijnbudgetkompas",f("Bold",40),540,90,(20,100,80) if (k==3) else GREEN)
        for j,c in enumerate(CH):
            end=CH[j+1][0][1] if j+1<len(CH) else cta-.05
            if c[0][1]<=t<end:
                size=52; line=" ".join(w[0] for w in c)
                while d.textlength(line,font=f("ExtraBold",size))>920: size-=2
                fn=f("ExtraBold",size); tot=d.textlength(line,font=fn); x=540-tot/2
                rr(d,x-30,1540,tot+60,110,(10,16,34),28)
                for i,w in enumerate(c):
                    nxt=c[i+1][1] if i+1<len(c) else end
                    d.text((x,1565),w[0],font=fn,fill=GREEN if w[1]<=t<nxt else WHITE); x+=d.textlength(w[0]+" ",font=fn)
        rr(d,160,1720,760,60,(10,16,34),18); ct(d,"Algemene info, geen persoonlijk financieel advies.",f("SemiBold",28),540,1732,(220,228,240))
        return im
    out=f"video_kompi_{n}_kort_v2.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-i",n+"_mix.wav","-t",str(D),"-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k",out],stdin=subprocess.PIPE)
    for i in range(int(D*30)): p.stdin.write(draw(i/30).tobytes())
    p.stdin.close(); p.wait()
    ts=[s[0]-.15,s[1]-.15,s[2]-.15,s[3]-.15,D-.4]
    for i,t in enumerate(ts): subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",out,"-frames:v","1","-vf","scale=270:-1",f"g_{n}_{i}.png"],check=True)
    print(n,D)
for n in (sys.argv[1:] or T): make_app(n)
