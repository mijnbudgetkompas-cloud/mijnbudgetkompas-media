from PIL import Image, ImageDraw, ImageFont
FD="/usr/share/fonts/opentype/inter/"
W,H=1080,1350
GREEN=(79,209,161); WHITE=(255,255,255); SOFT=(200,214,230)
TOP=(22,38,72); BOT=(42,90,140)
def f(n,s): return ImageFont.truetype(FD+n+".otf",s)
def wrap(d,t,font,maxw):
    words=t.split(); lines=[]; cur=""
    for w in words:
        test=(cur+" "+w).strip()
        if d.textlength(test,font=font)<=maxw: cur=test
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def ctext(d,t,font,y,col,maxw=940):
    for ln in wrap(d,t,font,maxw):
        w=d.textlength(ln,font=font); d.text(((W-w)/2,y),ln,font=font,fill=col)
        y+=int(font.size*1.22)
    return y
def frame(i=None,n=None):
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(TOP[k]+(BOT[k]-TOP[k])*t) for k in range(3)))
    ctext(d,"Mijnbudgetkompas",f("Inter-Bold",40),70,GREEN)
    foot="Algemene info, geen persoonlijk financieel advies."
    ft=f("Inter-SemiBold",28)
    if n: foot+=f"    {i}/{n}"
    w=d.textlength(foot,font=ft); d.text(((W-w)/2,H-90),foot,font=ft,fill=SOFT)
    return im,d
OUT="/home/claude/mijnbudgetkompas-media/w52"
A="januaribudget"; T=7
im,d=frame(1,T)
y=ctext(d,"Januaribudget",f("Inter-ExtraBold",104),360,GREEN)
y=ctext(d,"in 5 stappen",f("Inter-ExtraBold",84),y,WHITE)
ctext(d,"Veeg door en bewaar deze post",f("Inter-SemiBold",48),y+50,WHITE)
im.save(f"{OUT}/{A}_1.png")
steps=[("1. Kijk wat er in januari afgaat","Vaste lasten, plus jaarabonnementen en verzekeringen die in januari verlengen."),
("2. Tel de decemberrekeningen op","Creditcard, achteraf betalen en cadeaus komen vaak pas in januari binnen."),
("3. Kies een bedrag per week","Deel wat overblijft door het aantal weken tot je volgende salaris."),
("4. Eerst opzij, dan uitgeven","Zet je spaarbedrag apart zodra je salaris binnen is."),
("5. Houd het bij","Zet je uitgaven meteen in de app. Dan zie je wat er nog over is.")]
for k,(h,b) in enumerate(steps,start=2):
    im,d=frame(k,T)
    y=ctext(d,h,f("Inter-ExtraBold",76),300,WHITE,maxw=920)
    ctext(d,b,f("Inter-SemiBold",50),y+40,WHITE,maxw=880)
    im.save(f"{OUT}/{A}_{k}.png")
im,d=frame(7,T)
y=ctext(d,"Een rustige start",f("Inter-ExtraBold",92),360,GREEN)
y=ctext(d,"van 2027",f("Inter-ExtraBold",92),y,GREEN)
y=ctext(d,"Bewaar deze post.",f("Inter-SemiBold",54),y+50,WHITE)
ctext(d,"Link in bio",f("Inter-ExtraBold",64),y+40,GREEN)
im.save(f"{OUT}/{A}_7.png")
# foto
im,d=frame()
y=ctext(d,"Eén geldklus",f("Inter-ExtraBold",108),380,WHITE)
y=ctext(d,"voor 2027?",f("Inter-ExtraBold",108),y,WHITE)
y=ctext(d,"Begin met je vaste lasten.",f("Inter-ExtraBold",68),y+40,GREEN,maxw=900)
ctext(d,"Link in bio",f("Inter-SemiBold",50),y+50,WHITE)
im.save(f"{OUT}/foto_geldklus_2027.png")
