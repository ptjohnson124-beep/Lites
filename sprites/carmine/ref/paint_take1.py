# Paints Carmine's red gloves, red round glasses and star glints onto take 1.
# Run from the repo root.
from PIL import Image,ImageDraw,ImageFilter
import numpy as np, math
R='sprites/carmine/ref/';S=8
src=Image.open(R+'carmine_base_take1.png').convert('RGB')
a=np.array(src).astype(float);r,g,b=a[...,0],a[...,1],a[...,2]
skin=(r>30)&(g>r*.36)&(g<r*.8)&(b<r*.78)

# ---- gloves: recolour the drawn hands, so anatomy and line work are kept
OPEN=[(140,488),(261,488),(260,508),(262.5,529),(266,551),(262,580),(140,580)]
NEEDLE=[(660,205),(762,205),(762,353),(734,352.5),(717,351),(700,345.5),(660,343)]
area=Image.new('L',src.size,0);d=ImageDraw.Draw(area)
d.polygon(OPEN,fill=255);d.polygon(NEEDLE,fill=255)
mask=skin&(np.array(area)>0)
L=a@np.array([.299,.587,.114])
stops=[0,20,50,75,102,130,160,255]
ramp=[(20,0,4),(45,0,8),(96,2,18),(142,6,26),(204,14,36),(234,34,52),(255,104,108),(255,190,190)]
red=np.stack([np.interp(L,stops,[c[i] for c in ramp]) for i in range(3)],-1)
a[mask]=red[mask]
out=Image.fromarray(a.clip(0,255).astype('uint8'))

def paint(box,draw):
    global out
    z=out.crop(box).resize(((box[2]-box[0])*S,(box[3]-box[1])*S),Image.LANCZOS).convert('RGBA')
    P=lambda x,y:((x-box[0])*S,(y-box[1])*S)
    draw(z,ImageDraw.Draw(z),P)
    out.paste(z.convert('RGB').resize((box[2]-box[0],box[3]-box[1]),Image.LANCZOS),box[:2])
def stroke(d,P,pts,w,c):
    d.line([P(*q) for q in pts],fill=c,width=max(1,int(w*S)),joint='curve')
    for x,y in (pts[0],pts[-1]):
        X,Y=P(x,y);h=w*S/2;d.ellipse([X-h,Y-h,X+h,Y+h],fill=c)
INK=(26,8,12);GLOSS=(255,214,214)

def cuffs(z,d,P):
    stroke(d,P,[(256.6,509),(258.6,529),(262,549)],4.2,(150,6,26))
    stroke(d,P,[(255,509),(257,529),(260.4,548.5)],1,(244,70,80))
    stroke(d,P,[(260.2,508.6),(262.4,529),(266,549.4)],1.7,INK)
paint((240,495,285,565),cuffs)
def cuff2(z,d,P):
    stroke(d,P,[(704,338.6),(717,343.6),(731,345.4)],4.2,(150,6,26))
    stroke(d,P,[(704.6,337),(717,341.8),(730.6,343.6)],1,(244,70,80))
    stroke(d,P,[(703.4,342),(717,347.4),(731.4,349)],1.7,INK)
paint((690,325,745,360),cuff2)
def shine(z,d,P):
    for pts,w in (([(184,497.6),(194,498.4),(204,501)],1.7),([(214,503),(219,505.6)],1.3),
                  ([(154,541.4),(163,539.6),(172,540.4)],1.5),([(230,514),(242,510.6),(252,511)],1.6),
                  ([(172,559),(180,556.6)],1.2)):
        stroke(d,P,pts,w,GLOSS)
paint((140,488,270,575),shine)
def shine2(z,d,P):
    for pts,w in (([(724,229),(731,236),(735,246)],1.6),([(741,279),(747,285),(749.6,291)],1.7),
                  ([(727,283),(737,278)],1.3),([(741,309),(737,318),(731,325)],1.5),([(693,243),(695,252)],1.2)):
        stroke(d,P,pts,w,GLOSS)
paint((680,215,760,335),shine2)

# ---- star glints
def stars(z,d,P):
    th=math.radians(-17);c,s=math.cos(th),math.sin(th)
    for x,y in ((480,215.6),(546.6,195)):
        tone=out.getpixel((int(x)-5,int(y)+2))
        X,Y=P(x,y);d.ellipse([X-3.6*S,Y-4.6*S,X+3.6*S,Y+4.6*S],fill=tone)
        pts=[]
        for i,k in enumerate((8,1.7,6.2,1.7,8,1.7,6.2,1.7)):
            g=math.radians(-90+45*i);u,v=k*math.cos(g),k*math.sin(g)
            pts.append(P(x+u*c-v*s,y+u*s+v*c))
        d.polygon(pts,fill=(255,252,250))
paint((465,180,565,235),stars)

# ---- round red glasses, low on the nose so both eyes stay clear
def glasses(z,d,P):
    eyes=((478.6,223),(549.6,201));rad=24.5
    over=Image.new('RGBA',z.size,(0,0,0,0));o=ImageDraw.Draw(over)
    for x,y in eyes:                                   # clear lenses
        stroke(o,P,[(x-17,y+8),(x-9,y+17)],2.4,(255,255,255,110))
        stroke(o,P,[(x-10.5,y+6.5),(x-5.5,y+12)],1.2,(255,255,255,90))
    z.alpha_composite(over);d=ImageDraw.Draw(z)
    arms=([(456,230.6),(448,231),(441,228)],[(572.6,194),(581,189.6),(589,188)])
    bridge=[(502,215.6),(507,209),(514,206),(521,205.6),(527,208.4)]
    def ring(x,y,w,c,a0=0,a1=360):
        pts=[(x+rad*math.cos(math.radians(g)),y+rad*math.sin(math.radians(g))) for g in range(a0,a1+1,4)]
        d.line([P(*q) for q in pts],fill=c,width=int(w*S),joint='curve')
    for w,c in ((6,INK),(3.6,(224,16,40))):
        for arm in arms: stroke(d,P,arm,w-.6,c)
        stroke(d,P,bridge,w-1,c)
        for x,y in eyes: ring(x,y,w,c)
    for x,y in eyes:
        ring(x,y,1.3,(255,208,208),196,252);ring(x,y,1.3,(255,208,208),264,272)
        ring(x,y,1.1,(132,0,22),20,140)
paint((430,165,600,260),glasses)
out.save(R+'carmine_take1_paintover.png')
