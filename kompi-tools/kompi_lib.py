from PIL import Image, ImageDraw, ImageFont
import math
FD="/usr/share/fonts/opentype/inter/"
def f(n,s): return ImageFont.truetype(FD+"Inter-"+n+".otf",s)
W,H=1080,1920
GREEN=(79,209,161); WHITE=(255,255,255)
def kompi(d,cx,cy,r,mood="happy",shades=False,tint=None):
    body=tint or (79,209,161)
    # arms
    d.line([(cx-r,cy+10),(cx-r-70,cy+60)],fill=body,width=26)
    d.line([(cx+r,cy+10),(cx+r+70,cy+60)],fill=body,width=26)
    # legs
    d.line([(cx-r//2,cy+r),(cx-r//2,cy+r+70)],fill=body,width=26)
    d.line([(cx+r//2,cy+r),(cx+r//2,cy+r+70)],fill=body,width=26)
    # body ring + face
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=body,outline=(255,255,255),width=10)
    d.ellipse([cx-r+28,cy-r+28,cx+r-28,cy+r-28],fill=(245,250,248))
    # compass needle on forehead
    d.polygon([(cx,cy-r+38),(cx-14,cy-r+78),(cx+14,cy-r+78)],fill=(220,70,70))
    d.polygon([(cx,cy-r+118),(cx-14,cy-r+78),(cx+14,cy-r+78)],fill=(40,60,90))
    ey=cy-5
    if shades:
        d.rounded_rectangle([cx-95,ey-28,cx-8,ey+22],12,fill=(20,20,30))
        d.rounded_rectangle([cx+8,ey-28,cx+95,ey+22],12,fill=(20,20,30))
        d.line([(cx-8,ey-10),(cx+8,ey-10)],fill=(20,20,30),width=6)
    else:
        for ex in (-50,50):
            d.ellipse([cx+ex-16,ey-18,cx+ex+16,ey+18],fill=(30,40,60))
            d.ellipse([cx+ex-5,ey-10,cx+ex+5,ey],fill=WHITE)
    if mood=="happy":
        d.arc([cx-45,cy+20,cx+45,cy+80],10,170,fill=(30,40,60),width=8)
    else:
        d.arc([cx-40,cy+55,cx+40,cy+105],200,340,fill=(30,40,60),width=8)
        d.line([(cx-75,ey-40),(cx-30,ey-48)],fill=(30,40,60),width=7)
        d.line([(cx+75,ey-40),(cx+30,ey-48)],fill=(30,40,60),width=7)
def panel(d,box,top,bot):
    x0,y0,x1,y1=box
    for y in range(y0,y1):
        t=(y-y0)/(y1-y0); d.line([(x0,y),(x1,y)],fill=tuple(int(top[k]+(bot[k]-top[k])*t) for k in range(3)))
def ct(d,t,font,cx,y,col=WHITE):
    w=d.textlength(t,font=font); d.text((cx-w/2,y),t,font=font,fill=col)
