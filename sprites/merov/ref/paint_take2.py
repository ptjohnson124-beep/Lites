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
# ---- eye: seven stolen irises in a wide-open eye, tilted with the head
def eye(z,d,P):
    cx,cy,th=542.5,162.5,math.radians(-18);c,s=math.cos(th),math.sin(th)
    L=lambda u,v:P(cx+u*c-v*s,cy+u*s+v*c)
    W,A,B=26,21.5,20
    us=[-W+2*W*i/60 for i in range(61)]
    up=lambda u:-A*max(0,1-(u/W)**2)**.55
    lo=lambda u:B*max(0,1-(u/W)**2)**.62
    # erase the old eye with the surrounding skin, soft edged
    skin=out.getpixel((531,139))
    m=Image.new('L',z.size,0);md=ImageDraw.Draw(m)
    md.polygon([L(u*1.04,up(u)-2) for u in us]+[L(u*1.04,lo(u)+1.5) for u in reversed(us)],fill=255)
    z.paste(Image.new('RGB',z.size,skin),(0,0),m.filter(ImageFilter.GaussianBlur(1.6*S)))
    white=Image.new('L',z.size,0);ImageDraw.Draw(white).polygon([L(u,up(u)) for u in us]+[L(u,lo(u)) for u in reversed(us)],fill=255)
    w=Image.new('RGB',z.size,(244,239,239));wd=ImageDraw.Draw(w)
    wd.polygon([L(u,up(u)) for u in us]+[L(u,up(u)*.55) for u in reversed(us)],fill=(208,194,196))
    def disc(u,v,r,col):
        X,Y=L(u,v);wd.ellipse([X-r*S,Y-r*S,X+r*S,Y+r*S],fill=col)
    spots=[(-4,-12.5,7,(240,52,26)),(10.5,-9,6.2,(118,0,48)),(15,3.5,7.2,(232,70,100)),(6,13,6.4,(134,8,8)),
           (-9.5,11,7.4,(250,96,40)),(-15.5,-2,6,(164,0,78)),(-1,1,9,(216,12,44))]   # main one last, on top
    for u,v,r,col in spots:
        disc(u,v,r,(30,6,10))
        for k in range(10):
            t=k/9;disc(u,v+r*.2*t,(r-1.15)*(1-.5*t),tuple(min(255,int(q*(.62+.55*t))) for q in col))
        disc(u,v,r*.34,(14,0,4))
        disc(u+r*.34,v-r*.38,r*.17,(255,240,242))
    z.paste(w,(0,0),white)
    d=ImageDraw.Draw(z);ink=(36,20,24)
    th_=lambda u:1.3+3.1*max(0,1-(u/W)**2)**.5
    d.polygon([L(u,up(u)+.6) for u in us]+[L(u,up(u)-th_(u)) for u in reversed(us)],fill=ink)
    d.line([L(u,lo(u)) for u in us if -19<u<23],fill=(92,56,58),width=int(1.2*S),joint='curve')
    for a,b_ in (((24,-6),(30,-11)),((25,-1),(31,-4)),((21,-11),(25,-17))):
        d.polygon([L(a[0]-1,a[1]-1.2),L(*b_),L(a[0],a[1]+1.4)],fill=ink)
    d.line([L(u*.92,up(u)-6.4) for u in us if -20<u<20],fill=(160,116,112),width=int(1.1*S),joint='curve')
paste_hi((506,126,580,196),eye)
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
def c(b,s):x=out.crop(b);return x.resize((int(x.width*s),int(x.height*s)),Image.LANCZOS)
o=Image.new('RGB',(1500,760),(190,190,190))
o.paste(c((470,115,600,215),6),(0,0));o.paste(c((270,320,420,450),3.6),(790,0));o.paste(c((405,450,495,580),3.6),(1170,0))
f=out.crop((240,0,800,640));o2=Image.new('RGB',(1500,1300),(190,190,190));o2.paste(o,(0,0));o2.paste(out.crop((230,90,720,620)),(0,700));o2.paste(c((230,620,360,900),2.2),(520,700));o2.save('/tmp/claude-0/s/734529371139/scratchpad/m6.png')
