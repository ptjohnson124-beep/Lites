from PIL import Image,ImageDraw,ImageFilter,ImageFont
import math
R='sprites/merov/ref/';S=8
base=Image.open(R+'merov_base_take2.png').convert('RGB')
prev=Image.open(R+'merov_take1_paintover.png').convert('RGB').resize(base.size,Image.LANCZOS)
out=base.copy()
def paste_hi(box,draw):
    z=out.crop(box).resize(((box[2]-box[0])*S,(box[3]-box[1])*S),Image.LANCZOS)
    d=ImageDraw.Draw(z);P=lambda x,y:((x-box[0])*S,(y-box[1])*S);draw(z,d,P)
    out.paste(z.resize((box[2]-box[0],box[3]-box[1]),Image.LANCZOS),box[:2])
# ---- shoulder: the clean joint from before the hatch
m=Image.new('L',(base.width*4,base.height*4),0)
ImageDraw.Draw(m).polygon([(x*4,y*4) for x,y in ((270,381),(300,368),(337,362),(356,367),(371,388),(391,421),(398,452),(384,462),(365,492),(316,494),(309,446),(272,438))],fill=255)
out.paste(prev,(0,0),m.resize(base.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8)))
# ---- shoulder: three short launch tubes seated in a plate
def pod(z,d,P):
    dx,dy=-.42,-.91;nx,ny=-dy,dx                      # tube axis and its side normal
    def quad(x,y,l,w,c,off=0):
        pts=[(x+nx*(off+s*w/2)+dx*k,y+ny*(off+s*w/2)+dy*k) for s,k in ((-1,0),(1,0),(1,l),(-1,l))]
        d.polygon([P(*q) for q in pts],fill=c)
    def oval(x,y,a,b,c):
        pts=[(x+nx*a*math.cos(i/24*6.283)+dx*b*math.sin(i/24*6.283),y+ny*a*math.cos(i/24*6.283)+dy*b*math.sin(i/24*6.283)) for i in range(24)]
        d.polygon([P(*q) for q in pts],fill=c)
    ink=(30,24,26)
    for x,y,l in ((331,394,21),(344,384,23),(358,379,21)):
        quad(x,y,l,13.6,ink);quad(x,y,l,11,(122,115,116));quad(x,y,l,3,(184,176,175),-2.6);quad(x,y,l,3.4,(80,73,76),3.6)
        quad(x+dx*(l-7),y+dy*(l-7),2.2,13,ink)
        ex,ey=x+dx*l,y+dy*l
        oval(ex,ey,6.8,3.5,ink);oval(ex,ey,5.6,2.6,(176,168,168));oval(ex,ey,4,1.8,(40,14,16))
        oval(ex+dx*1.6,ey+dy*1.6,3.1,3.6,(150,14,24));oval(ex+dx*2.4-nx*.8,ey+dy*2.4-ny*.8,1.1,1.6,(244,110,108))
    plate=[(321,394),(336,386),(349,377),(364,372),(369,382),(355,389),(342,398),(327,406)]
    d.polygon([P(*q) for q in plate],fill=(146,139,139));d.line([P(*q) for q in plate+plate[:1]],fill=ink,width=int(1.6*S),joint='curve')
    d.line([P(*q) for q in plate[:4]],fill=(196,189,188),width=int(1.2*S))
    for x,y in ((327,398),(346,388),(363,378)):
        X,Y=P(x,y);d.ellipse([X-1.9*S,Y-1.9*S,X+1.9*S,Y+1.9*S],fill=(188,180,180),outline=ink,width=S)
paste_hi((300,340,384,416),pod)
# ---- eye: the drawn eye kept, three irises fused inside it, seven pupils between them
FUSED=[(535,159,10.8,(232,46,24)),(548.2,156.6,8.8,(196,12,60)),(547,169.4,10.8,(120,4,40))]
PUPILS=[(533.6,158.2,3.5),(539,163,1.8),(530.4,163.8,1.3),(549,156.8,2.9),(552,152.8,1.5),(546.4,170.4,3.4),(551.4,174,1.7)]
GLINTS=[(538.4,154.4,2.1),(552,159.6,1.3),(551.2,165.6,2.1)]
def eye(z,d,P):
    lid=[(178,560),(192,456),(228,366),(280,304),(352,262),(444,236),(538,238),(620,258),(682,294),(712,350),
         (724,424),(720,500),(698,586),(644,658),(560,716),(470,736),(380,730),(280,708),(214,668),(184,612)]
    white=Image.new('L',z.size,0);ImageDraw.Draw(white).polygon([P(x/14+510,y/14+130) for x,y in lid],fill=255)
    w=Image.new('RGB',z.size,(237,233,232));wd=ImageDraw.Draw(w)
    def disc(q,x,y,r,col):
        X,Y=P(x,y);q.ellipse([X-r*S,Y-r*S,X+r*S,Y+r*S],fill=col)
    wd.ellipse([*P(516,136),*P(570,153)],fill=(206,196,197))       # shade under the upper lid
    w=w.filter(ImageFilter.GaussianBlur(1.2*S));wd=ImageDraw.Draw(w)
    for x,y,r,_ in FUSED: disc(wd,x,y,r,(28,5,9))                  # one outline round all three
    colour=Image.new('RGB',z.size,(28,5,9));cd=ImageDraw.Draw(colour)
    shape=Image.new('L',z.size,0);sd=ImageDraw.Draw(shape)
    for x,y,r,col in FUSED:
        for k in range(10):
            f=k/9;disc(cd,x,y+r*.18*f,(r-1.3)*(1-.45*f),tuple(min(255,int(v*(.68+.5*f))) for v in col)) if k else disc(cd,x,y,r-1.3,tuple(int(v*.68) for v in col))
        disc(sd,x,y,r-1.3,255)
    w.paste(colour.filter(ImageFilter.GaussianBlur(1.7*S)),(0,0),shape)   # colours melt where they meet
    wd=ImageDraw.Draw(w)
    for x,y,r in PUPILS: disc(wd,x,y,r,(15,0,4))
    for x,y,r in GLINTS: disc(wd,x,y,r,(255,240,240))
    z.paste(w,(0,0),white.filter(ImageFilter.GaussianBlur(.5*S)))
paste_hi((510,130,580,190),eye)
# ---- folded blade unfolding from a forearm seam, running behind the snake
def blade(z,d,P):
    ink=(24,20,24)
    back=[(325,672),(321,698),(316,722),(309,752),(306,780),(309,810)]
    edge=[(329,658),(338,668),(343,695),(341,724),(334,756),(327,786),(320,814),(313,842)]
    body=edge+back[::-1]
    d.line([P(*q) for q in ((323,668),(319,698),(313,722),(305,752),(299,778),(295,802))],fill=ink,width=int(3.4*S),joint='curve')
    d.polygon([P(*q) for q in body],fill=(92,88,98))
    bevel=[(x-7 if i else x,y) for i,(x,y) in enumerate(edge[:-1])]
    d.polygon([P(*q) for q in edge+bevel[::-1]],fill=(188,192,204))
    mask=Image.new('L',z.size,0);ImageDraw.Draw(mask).polygon([P(*q) for q in body],fill=255)
    shine=z.copy();sd=ImageDraw.Draw(shine)
    for y,w in ((722,7),(738,2.6)):
        sd.line([P(296,y+14),P(356,y-20)],fill=(252,253,255),width=int(w*S))
    z.paste(shine,(0,0),mask)
    d=ImageDraw.Draw(z)
    d.line([P(x-1.5,y) for x,y in edge[1:-1]],fill=(250,251,255),width=int(1.3*S),joint='curve')
    d.line([P(*q) for q in body+body[:1]],fill=ink,width=int(2*S),joint='curve')
    for r,c in ((6,ink),(4.4,(150,143,146)),(1.7,ink)):
        X,Y=P(330,667);d.ellipse([X-r*S,Y-r*S,X+r*S,Y+r*S],fill=c)
import numpy as np
box=(270,640,356,852);a=np.array(base.crop(box)).astype(int)
red=(a[...,0]>75)&(a[...,0]>a[...,1]*1.6)&(a[...,0]>a[...,2]*1.5)
m=Image.fromarray((red*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
rim=np.array(m.filter(ImageFilter.MaxFilter(7)))>0
snake=Image.fromarray((((np.array(m)>0)|(rim&(a.mean(2)<110)))*255).astype('uint8'))
paste_hi(box,blade)
out.paste(base.crop(box),box[:2],snake.filter(ImageFilter.GaussianBlur(.7)))
# ---- Blackbox ID in place of the dog tags
def card():
    w,h=42,52;c=Image.new('RGBA',(w*S,h*S),(0,0,0,0));d=ImageDraw.Draw(c);s=lambda *v:[t*S for t in v]
    shp=[(3,1),(31,1),(41,11),(41,48),(38,51),(4,51),(1,48),(1,3)]
    d.polygon([tuple(s(*p)) for p in shp],fill=(30,28,32),outline=(8,6,8),width=2*S)
    d.line([tuple(s(*p)) for p in shp+[shp[0]]],fill=(176,172,180),width=int(1.1*S))
    d.rounded_rectangle(s(15,4,27,7),radius=S,fill=(12,10,12))
    def pt(x,y):return tuple(s(x,y))
    top,lt,rt,mid,bl,br,bot=(21,11),(12,16),(30,16),(21,21),(12,27),(30,27),(21,32)   # the black box
    d.polygon([pt(*p) for p in (top,rt,br,bot,bl,lt)],fill=(6,4,6))
    for a,b in ((top,rt),(rt,br),(br,bot),(bot,bl),(bl,lt),(lt,top),(lt,mid),(rt,mid),(mid,bot)):
        d.line([pt(*a),pt(*b)],fill=(236,38,46),width=int(1.3*S))
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(5.6*S))
    d.text(pt(21,37),'BLACKBOX',font=f,anchor='mm',fill=(236,234,238))
    x=6
    for bw in (1,2,1,1,3,1,2,1,1,2,1,3,1):
        d.rectangle(s(x,42,x+bw*.9,47),fill=(210,206,212));x+=bw+.9
    d.ellipse(s(34,13,38,17),fill=(236,38,46))
    return c.rotate(-7,expand=True,resample=Image.BICUBIC)
k=card();k=k.resize((round(k.width*1.17/S),round(k.height*1.17/S)),Image.LANCZOS)
glow=Image.new('L',out.size,0);glow.paste(k.getchannel('A'),(447-k.width//2,507),k.getchannel('A'))
glow=glow.filter(ImageFilter.GaussianBlur(3.5)).point(lambda v:int(v*.55))
out.paste(Image.new('RGB',out.size,(215,24,40)),(0,0),glow)
out.paste(k,(447-k.width//2,507),k)
out.save(R+'merov_take2_paintover.png')
