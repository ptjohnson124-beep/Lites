# Paints onto Carmine's take 1: red gloves, glasses, tie and belt, star glints,
# a pearl sheen on the coat, sleek boots and a red smear on the glitched parts.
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
# ---- tie and belt in red: recolour the dark fill, keep the drawn outline
def recolour(poly,stops,ramp):
    global out
    m=Image.new('L',src.size,0);ImageDraw.Draw(m).polygon(poly,fill=255)
    q=np.array(out).astype(float);lum=q@np.array([.299,.587,.114])
    neutral=(np.abs(q[...,0]-q[...,1])<28)
    sel=(np.array(m)>0)&neutral&(lum>15)&(lum<92)
    q[sel]=np.stack([np.interp(lum,stops,[c[i] for c in ramp]) for i in range(3)],-1)[sel]
    out=Image.fromarray(q.clip(0,255).astype('uint8'))
STOPS=[15,28,40,55,92];RAMP=[(40,0,6),(128,4,22),(188,10,34),(226,30,50),(252,120,120)]
recolour([(516,330),(527,320),(546,320),(558,330),(549,357),(552,382),(559,430),(563,477),(541,506),(517,477),(520,430),(525,382),(526,357)],STOPS,RAMP)
recolour([(456,552.5),(601,553.5),(614,576),(448,576)],STOPS,RAMP)

# ---- coat: pearl base, blue-lavender shade, hard white highlight bands
def poly_mask(*polys):
    m=Image.new('L',src.size,0);d=ImageDraw.Draw(m)
    for q in polys:d.polygon(q,fill=255)
    return np.array(m)>0
box=poly_mask([(150,285),(800,285),(800,1280),(150,1280)])
notcoat=poly_mask([(468,286),(562,286),(588,330),(594,520),(452,520),(458,340)],
                  [(538,598),(690,598),(690,800),(538,800)],[(662,222),(735,222),(700,395),(655,395)],
                  [(40,700),(180,700),(180,850),(40,850)],[(820,1070),(960,1070),(960,1220),(820,1220)])
q=np.array(out).astype(float);R_,G_,B_=q[...,0],q[...,1],q[...,2]
pale=(R_>198)&(G_>184)&(B_>186)&(G_<247.5)
shade=(R_>118)&(R_<216)&(R_-G_>4)&(R_-G_<30)&(B_>=G_-2)&(B_-R_<14)
coat=(pale|shade)&box&~notcoat
lum=q@np.array([.299,.587,.114])
pearl=np.stack([np.interp(lum,[110,160,205,232,255],[c[i] for c in
      ((126,122,150),(167,165,192),(212,212,232),(235,236,245),(247,248,253))]) for i in range(3)],-1)
q[coat]=pearl[coat]
out=Image.fromarray(q.clip(0,255).astype('uint8'))
def band(pts,w,c):
    """a tapered streak: w wide in the middle, pointed at both ends"""
    (x0,y0),(x1,y1)=pts;dx,dy=x1-x0,y1-y0;n=math.hypot(dx,dy);nx,ny=-dy/n,dx/n
    mx,my=x0+dx*.45,y0+dy*.45
    return ([(x0,y0),(mx+nx*w/2,my+ny*w/2),(x1,y1),(mx-nx*w/2,my-ny*w/2)],c)
W,PINK,AQUA=(255,255,255),(250,224,244),(206,240,252)
BANDS=[((372,716),(292,1086),13),((396,752),(346,1012),5),((322,842),(262,1140),7),
       ((648,716),(718,1086),13),((628,752),(668,1012),5),((702,842),(748,1122),7),
       ((206,548),(268,706),10),((296,506),(362,596),6),((322,596),(334,668),3),
       ((694,372),(752,474),10),((668,452),(692,560),5),
       ((394,372),(368,488),6),((626,346),(648,452),6),((372,340),(338,426),5),((656,330),(690,420),5)]
layer=out.copy();d=ImageDraw.Draw(layer)
for i,(a0,a1,w) in enumerate(BANDS):
    off=(a0[0]+w*.9,a0[1]+2),(a1[0]+w*.9,a1[1]+2)
    d.polygon(*band(off,w*.55,PINK if i%2 else AQUA))
    d.polygon(*band((a0,a1),w,W))
m=Image.fromarray((coat*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.5))
out.paste(layer,(0,0),m)
def sparkles(z,d,P):
    for x,y,k in ((322,1012,13),(716,968,11),(288,634,9),(726,436,9),(384,806,8)):
        for grow,c in ((1.45,(150,146,196)),(1,(255,255,255))):
            d.polygon([P(x+(k if i%2==0 else k*.16)*grow*math.cos(math.radians(45*i-90)),
                         y+(k if i%2==0 else k*.16)*grow*math.sin(math.radians(45*i-90))) for i in range(8)],fill=c)
paint((200,400,760,1040),sparkles)

# ---- boots: sleek knee boots with a low heel and red soles, no buckles or lugs
AXIS=511.75
HALF=[(362,1122),(384,1125.5),(402,1127),(422,1125),(440,1126.5),(436,1160),(431,1198),(424,1234),(417,1264),
      (411,1294),(406,1320),(405,1338),(408,1354),(410,1374),(409,1392),(411,1418),(413,1442),(412,1464),
      (408,1482),(401,1496),(390,1506),(378,1512),(366,1509),(356,1501),(349,1488),(347,1470),(350,1448),
      (356,1420),(361,1394),(363,1370),(364,1350),(367,1332),(366,1308),(364,1270),(362,1222),(361,1180)]
def spline(pts,n=6):
    q=[pts[0]]+pts+[pts[-1]];res=[]
    for p0,p1,p2,p3 in zip(q,q[1:],q[2:],q[3:]):
        for i in range(n):
            u=i/n
            res.append(tuple(.5*(2*p1[k]+(p2[k]-p0[k])*u+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*u*u+(3*p1[k]-p0[k]-3*p2[k]+p3[k])*u**3) for k in (0,1)))
    return res+[pts[-1]]
HALF=HALF[:4]+spline(HALF[4:]+HALF[:1])[:-1]        # flat top, curved sides and toe
ERASE=[(346,1185),(446,1185),(442,1220),(432,1262),(424,1340),(426,1400),(426,1522),(316,1522),(316,1480),(342,1420),(350,1340),(354,1262)]
flip=lambda pts:[(2*AXIS-x,y) for x,y in pts]
def boots(z,d,P):
    ink=(22,16,20)
    d.polygon([P(*v) for v in ERASE],fill=(254,254,254));d.polygon([P(*v) for v in flip(ERASE)],fill=(254,254,254))
    for side in (0,1):
        F=(lambda pts:flip(pts)) if side else (lambda pts:pts)
        poly=lambda pts,c:d.polygon([P(*v) for v in F(pts)],fill=c)
        heel=[(398,1474),(414,1470),(412,1509),(402,1510)]
        poly(heel,(34,26,30));stroke(d,P,F(heel+heel[:1]),2.6,ink)
        poly(HALF,(58,49,55))
        poly([(440,1127),(436,1160),(431,1198),(424,1234),(417,1264),(411,1294),(406,1320),(405,1338),(410,1374),(409,1392),
              (413,1442),(408,1482),(390,1506),(398,1470),(397,1420),(394,1350),(392,1330),(401,1270),(414,1190),(420,1126)],(36,29,34))
        stroke(d,P,F([(356,1500),(366,1509),(378,1512),(390,1506),(401,1496),(407,1485)]),5,(214,16,40))
        stroke(d,P,F([(364,1126),(384,1129.5),(402,1131),(422,1129),(438,1130)]),4.4,(206,14,38))
        stroke(d,P,F([(359,1464),(368,1450),(382,1446),(396,1452)]),1.4,ink)
        stroke(d,P,F(HALF+HALF[:1]),3,ink)
    for pts,w in (([(372,1140),(371,1200),(374,1258),(377,1300)],4.6),([(379,1352),(374,1396),(367,1436)],3.4),
                  ([(355,1482),(362,1466),(374,1459)],3.6),([(386,1142),(387,1180)],2)):
        stroke(d,P,pts,w,(190,176,188))
    for pts,w in (([(598,1140),(603,1210),(612,1270),(616,1298)],4.6),([(623,1352),(620,1396),(616,1440)],3.4),
                  ([(626,1478),(638,1462),(654,1458)],3.6),([(612,1142),(615,1180)],2)):
        stroke(d,P,pts,w,(190,176,188))
paint((310,1100,716,1526),boots)

# ---- glitch: the pixelated ends smear into red
def slice_(y0,y1,dx,x0=576,x1=682):
    part=out.crop((x0,y0,x1,y1));ImageDraw.Draw(out).rectangle([x0,y0,x1-1,y1-1],fill=(254,254,254))
    out.paste(part,(x0+dx,y0))
    d=ImageDraw.Draw(out)
    d.rectangle([590+dx,y0,668+dx,y0+1],fill=(232,30,52))
slice_(1268,1281,-10);slice_(1294,1301,9)
def mix(c,a):
    x,y,w,h=c;reg=np.array(out.crop((x,y,x+w,y+h))).astype(float)
    ink=reg.mean(2)>250
    reg=reg*(1-a)+np.array((204,12,38))*a
    reg[ink]=254
    out.paste(Image.fromarray(reg.astype('uint8')),(x,y))
rng=np.random.RandomState(7)
for (x0,x1,y0,y1,edge) in ((196,332,1148,1274,-1),(694,782,1134,1256,1)):
    for gy in range(y0,y1,11):
        for gx in range(x0,x1,11):
            deep=(gy-y0)/(y1-y0)+(.32 if (gx-(x0+x1)/2)*edge>0 else 0)
            v=deep+rng.uniform(-.35,.25)
            if v>.34: mix((gx,gy,11,11),.92 if v>.78 else .62 if v>.56 else .34)
d=ImageDraw.Draw(out)
for x,y,w,h,c in ((188,1186,52,4,(212,14,40)),(214,1203,66,3,(236,52,70)),(232,1224,48,5,(160,4,30)),(196,1168,30,2,(236,52,70)),
                  (262,1246,56,3,(212,14,40)),(300,1262,30,6,(160,4,30)),(754,1170,44,4,(212,14,40)),(736,1190,58,3,(236,52,70)),
                  (724,1214,42,5,(160,4,30)),(712,1238,32,3,(212,14,40)),(768,1152,24,2,(236,52,70)),
                  (148,1062,38,3,(212,14,40)),(160,1096,52,2,(236,52,70)),(176,1128,24,4,(160,4,30)),
                  (810,1008,34,3,(212,14,40)),(786,1056,56,2,(236,52,70)),(792,1100,30,4,(160,4,30)),
                  (566,1272,26,3,(236,52,70)),(664,1297,28,3,(212,14,40))):
    d.rectangle([x,y,x+w,y+h-1],fill=c)
out.save(R+'carmine_take1_paintover.png')
