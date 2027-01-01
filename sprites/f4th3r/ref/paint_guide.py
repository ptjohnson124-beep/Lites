"""Rough guide for F4TH3R's redraw: black glove, bigger folded lance, tether
bands wrapped on the limbs. Not final art. Run from the repo root."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

src = Image.open('sprites/f4th3r/ref/f4th3r_base_take1.png').convert('RGB')
W, H = src.size
PAD, S = 385, 3                          # PAD: room above for the lance tip
OUT, BASE, SHADE, DEEP = (14,12,18), (68,70,82), (46,47,58), (30,30,38)
LIGHT, EDGE, RED = (108,112,126), (162,168,184), (170,38,48)
GOLD, GOLDS, RIM, VOID = (204,166,74), (132,98,38), (188,166,246), (12,9,16)

def flood_bg(im):
    m = Image.fromarray(((np.array(im.convert('L')) > 238) * 255).astype(np.uint8)).copy()    # floodfill needs its own buffer
    ImageDraw.floodfill(m, (0, 0), 128)
    return np.array(m) == 128
def poly_mask(size, pts):
    m = Image.new('L', (size[0]*S, size[1]*S), 0)
    ImageDraw.Draw(m).polygon([(x*S, y*S) for x, y in pts], fill=255)
    return np.array(m.resize(size, Image.LANCZOS)) / 255.0

# ---- 1. his lance glove: white -> black --------------------------------------
glove = [(200,586),(204,581),(213,578),(224,573),(229,573),(240,578),(250,583),(251,571),(260,566),
         (265,567),(272,572),(274,583),(273,603),(276,610),(277,623),(276,634),(272,645),(265,650),
         (257,652),(251,646),(244,646),(231,650),(223,651),(222,657),(216,653),(207,647),(204,631),
         (198,627),(199,611),(195,607),(199,600),(201,594),(198,589)]
a = np.array(src).astype(float)
lum = a @ [0.299, 0.587, 0.114]
hand = poly_mask((W, H), glove) * ~flood_bg(src)
stops = [0, 60, 150, 205, 232, 248, 255]
table = np.array([(9,8,12),(10,9,13),(26,24,31),(34,32,40),(50,48,59),(66,64,77),(82,80,94)], float)
black = np.stack([np.interp(lum, stops, table[:, i]) for i in range(3)], axis=2)
a = a*(1 - hand[..., None]) + black*hand[..., None]

# ---- 2. take the old lance out ------------------------------------------------
old = [(0,0),(400,0),(400,300),(380,310),(357,316),(337,324),(325,335),(316,355),(312,380),(311,420),
       (309,450),(304,478),(300,500),(292,520),(283,540),(268,547),(264,556),(258,566),(254,600),
       (251,650),(256,680),(263,700),(263,1536),(0,1536)]
erase = poly_mask((W, H), old) * (1 - hand)
a = a*(1 - erase[..., None]) + 255*erase[..., None]
a[(a.min(axis=2) > 246)] = 255                  # flatten the off-white paper
# lift the old floating rings and threads off (violet pixels, grown, then filled)
violet = (a[..., 2] - a[..., 1] > 25) & (a[..., 2] > a[..., 0])
for x0, y0, x1, y1 in ((625,505,712,542), (340,650,628,780)):       # throat, waist + thread
    m = Image.fromarray((violet[y0:y1, x0:x1]*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(11))
    m = np.array(m) > 0
    c = a[y0-1:y1+1, x0-1:x1+1]
    inner = c[1:-1, 1:-1]
    inner[m] = c.mean(axis=(0, 1))
    for _ in range(400):
        avg = (c[:-2, 1:-1] + c[2:, 1:-1] + c[1:-1, :-2] + c[1:-1, 2:]) / 4
        inner[m] = avg[m]
    lum = inner.mean(axis=2)
    inner[m & (lum > 228)] = 255
gone = np.array(Image.fromarray((violet*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(15))) > 0
for x in range(335, 722):                                   # ankles: rebuild down each column
    ys = np.flatnonzero(gone[1352:1396, x]) + 1352
    for run in np.split(ys, np.flatnonzero(np.diff(ys) > 1) + 1):
        if len(run):
            up, down = a[run[0]-2, x], a[run[-1]+2, x]
            f = ((run - run[0] + 1) / (len(run) + 1))[:, None]
            a[run, x] = up*(1 - f) + down*f
base = Image.new('RGB', (W, H + PAD), (255,255,255))
base.paste(Image.fromarray(a.clip(0,255).astype(np.uint8)), (0, PAD))

def layer():
    return Image.new('RGBA', (W*S, (H+PAD)*S), (0,0,0,0))
q = lambda pts: [(x*S, (y+PAD)*S) for x, y in pts]
def shape(d, pts, fill, line=OUT, w=2.6):
    d.polygon(q(pts), fill=fill)
    if line:
        d.line(q(pts + pts[:2]), fill=line, width=int(w*S), joint='curve')
def stroke(d, pts, fill, w):
    d.line(q(pts), fill=fill, width=max(1, int(w*S)), joint='curve')
def dot(d, x, y, r, fill, edge=OUT, w=2):
    d.ellipse(q([(x-r, y-r), (x+r, y+r)]), fill=fill, outline=edge, width=int(w*S))
def drop(lay, where):
    """composite a supersampled layer, only where `where` (0..1) allows"""
    global base
    small = lay.resize(base.size, Image.LANCZOS)
    al = np.array(small.getchannel('A')) * where
    small.putalpha(Image.fromarray(al.clip(0,255).astype(np.uint8)))
    base = Image.alpha_composite(base.convert('RGBA'), small).convert('RGB')

# ---- 3. coat shoulder the old prong used to cover -----------------------------
patch = [(337,324),(346,326),(360,346),(380,380),(374,396),(360,394),(356,425),(332,429),(310,431),
         (311,380),(316,355),(325,335)]
cloth = base.crop((318, 880+PAD, 390, 990+PAD)).resize((72, 110))
fill = Image.new('RGB', base.size); fill.paste(cloth, (309, 322+PAD))
soft = poly_mask(base.size, [(x, y+PAD) for x, y in patch])
soft = Image.fromarray((soft*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
base = Image.composite(fill, base, soft)
co = layer(); d = ImageDraw.Draw(co)
stroke(d, [(343,325),(337,324),(325,335),(316,355),(312,380),(311,420),(309,450)], OUT, 3.4)
stroke(d, [(330,338),(338,372),(334,412)], (16,14,19), 2.2)
drop(co, np.ones((H+PAD, W)))

# ---- 4. the lance, folded: massive prongs in a dark mecha finish --------------
X0, Y0 = 236, 525
lan = layer(); d = ImageDraw.Draw(lan)
P = lambda u, v: (X0 + v*1.3, Y0 - u*1.2)        # bigger prongs
side = lambda pts, s: [P(u, s*v) for u, v in pts]
# haft and butt spike
shape(d, [(223,540),(249,540),(249,1428),(223,1428)], SHADE)
stroke(d, [(229,548),(229,1422)], LIGHT, 3.4); stroke(d, [(244,548),(244,1422)], DEEP, 4)
for y in (700, 716, 985, 1215, 1231):
    shape(d, [(219,y),(253,y),(253,y+11),(219,y+11)], BASE)
    stroke(d, [(224,y+3.5),(246,y+3.5)], EDGE, 1.8)
for y in range(770, 1190, 52):
    stroke(d, [(236,y),(236,y+16)], DEEP, 3.4)
for s in (-1, 1):
    shape(d, [(236+s*14,1436),(236+s*34,1424),(236+s*30,1458),(236+s*40,1492),(236+s*14,1474)], LIGHT)
    stroke(d, [(236+s*19,1440),(236+s*30,1434),(236+s*28,1458)], EDGE, 2.4)
shape(d, [(218,1418),(254,1418),(258,1470),(248,1480),(224,1480),(214,1470)], BASE)
shape(d, [(217,1440),(255,1440),(256,1452),(216,1452)], RED)
shape(d, [(224,1480),(248,1480),(236,1524)], LIGHT)
d.polygon(q([(236,1482),(246,1482),(236,1518)]), fill=SHADE)

for s in (-1, 1):
    shade = BASE if s < 0 else SHADE            # light from the left
    face = LIGHT if s < 0 else BASE
    # rear wings
    shape(d, side([(160,52),(110,100),(-2,138),(-36,130),(34,88),(26,50)], s), shade)
    shape(d, side([(112,88),(8,128),(-36,130),(34,88)], s), DEEP, w=1.6)
    stroke(d, side([(140,66),(100,100),(16,130)], s), EDGE, 2.4)
    shape(d, side([(290,98),(232,136),(148,150),(180,116),(200,96)], s), shade)
    stroke(d, side([(274,104),(228,132),(166,144)], s), RED, 3.4)
    # outer prong
    outer = [(108,38),(148,94),(208,124),(340,130),(356,112),(380,128),(520,112),(604,90),(690,42),
             (606,54),(574,68),(300,72),(170,50)]
    shape(d, side(outer, s), face)
    d.polygon(q(side([(176,56),(300,90),(572,84),(606,70),(684,45),(606,56),(574,69),(300,73)], s)), fill=shade)
    stroke(d, side([(300,90),(572,84),(606,70)], s), DEEP, 2)
    stroke(d, side([(208,115),(338,121),(355,103),(380,119),(519,103),(598,83),(648,58)], s), EDGE, 2.2)
    for u in range(312, 548, 24):                       # serrated inner edge
        shape(d, side([(u,71),(u+7,60),(u+16,60),(u+19,71)], s), shade, w=1.8)
    for k in range(3):                                  # vents
        stroke(d, side([(222+k*24,88),(240+k*24,108)], s), OUT, 5.5)
    shape(d, side([(392,88),(470,86),(492,104),(412,108)], s), shade, w=1.8)
    stroke(d, side([(404,97),(470,95)], s), RED, 3.6)
    # black laser edge along the outer prong
    edge = side([(214,130),(340,136),(357,118),(381,134),(521,118),(607,95),(694,41)], s)
    stroke(d, edge, RIM, 10); stroke(d, edge, VOID, 5.6)
    # inner prong, longer, closing to the point
    inner = [(128,12),(172,64),(240,72),(272,58),(430,60),(640,38),(748,3),(686,11),(240,14)]
    shape(d, side(inner, s), face)
    d.polygon(q(side([(180,38),(430,36),(640,24),(742,5),(686,11),(240,14),(140,16)], s)), fill=shade)
    stroke(d, side([(276,50),(430,52),(636,31),(704,17)], s), EDGE, 2.2)
    stroke(d, side([(300,36),(470,34),(520,28)], s), DEEP, 2.4)
    for u in (330, 470, 590):
        shape(d, side([(u,26),(u+26,26),(u+38,44),(u+12,44)], s), DEEP, w=1.4)
    # gold pistons from the hub to the prong root
    for u0, u1 in ((92,130),(122,160)):
        stroke(d, side([(u0,44),(u1,88)], s), OUT, 15)
        stroke(d, side([(u0,44),(u1,88)], s), GOLDS, 10)
        stroke(d, side([(u0+3,44),(u1+3,86)], s), GOLD, 4.6)
        for p in side([(u0,44),(u1,88)], s):
            dot(d, *p, 7, BASE)

# folded beam channel down the middle
chan = [P(u, v) for u, v in [(190,10),(560,9),(700,3),(742,0),(700,-3),(560,-9),(190,-10)]]
d.polygon(q(chan), fill=VOID); stroke(d, chan + chan[:1], RIM, 2.6)
# hub
rt = [(-8,20),(14,36),(46,58),(148,62),(196,46),(232,15)]
hub = [P(u, v) for u, v in rt] + [P(u, -v) for u, v in rt[::-1]]
shape(d, hub, BASE, w=3)
d.polygon(q([P(u, v) for u, v in [(-6,18),(46,56),(148,60),(194,45),(228,16),(120,20),(20,6)]]), fill=SHADE)
stroke(d, hub + hub[:2], OUT, 3)
for s in (-1, 1):
    shape(d, side([(42,6),(58,48),(132,50),(166,26),(150,6)], s), LIGHT if s < 0 else BASE, w=2.2)
    stroke(d, side([(70,42),(58,42),(54,30)], s), (238,238,244), 3.6)      # corner marks
    stroke(d, side([(126,44),(140,44),(150,34)], s), (238,238,244), 3.6)
    for u in (74, 90, 106):
        stroke(d, side([(u,14),(u,28)], s), OUT, 4.4)
shape(d, [P(u, v) for u, v in [(-6,-22),(12,-34),(12,34),(-6,22)]], RED)
dot(d, *P(190, 0), 21, SHADE); dot(d, *P(190, 0), 13, VOID, RIM, 3)
shape(d, [P(-8,-20), P(-8,20), P(-34,15), P(-34,-15)], BASE)
stroke(d, [P(-18,-14), P(-18,12)], EDGE, 2.4)

bg = flood_bg(base).astype(float)                       # the lance stays behind him
behind = np.array(Image.fromarray((bg*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) / 255.0
drop(lan, behind)

# ---- 5. the tether: bands wrapped on the limbs, joined by single strands -------
glow, ink = layer(), layer()
gd, d = ImageDraw.Draw(glow), ImageDraw.Draw(ink)
def oval(cx, cy, rx, ry, deg, a0, a1):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [(cx + rx*math.cos(math.radians(k))*c - ry*math.sin(math.radians(k))*s,
             cy + rx*math.cos(math.radians(k))*s + ry*math.sin(math.radians(k))*c) for k in range(a0, a1 + 1, 3)]
def band(pts, w):
    stroke(gd, pts, (140,104,220,150), w + 12)
    stroke(d, pts, RIM, w + 4); stroke(d, pts, VOID, w)
def wrap(cx, cy, rx, ry, deg=0, a0=-8, a1=188, w=7, gap=12):
    """two turns of ribbon; only the side facing us is drawn"""
    for k in (-.5, .5):
        off = k*gap
        band(oval(cx - math.sin(math.radians(deg))*off, cy + math.cos(math.radians(deg))*off,
                  rx, ry, deg, a0, a1), w)
def strand(p0, p1, sag):
    pts = []
    for i in range(201):
        t = i/200
        x, y = p0[0] + (p1[0]-p0[0])*t, p0[1] + (p1[1]-p0[1])*t + sag*4*t*(1-t)
        if .34 < t < .66:                                   # the sound-wave ripple
            u = (t - .34)/.32
            y += 13*math.sin(u*6*math.pi)*math.sin(u*math.pi)
        pts.append((x, y))
    band(pts, 4)

strand((486,690), (642,792), 16)
strand((414,1376), (618,1376), 22)
wrap(672, 517, 37, 10, 3)                       # her throat
band([(690 + x/7, 470 + y/7) for x, y in ((405,140),(460,170),(500,230),(505,292),(480,360),
      (430,420),(360,460),(290,470),(220,447),(188,392))], 9)      # his wrist, linked with it
band([(620 + x/9, 750 + y/9) for x, y in ((372,152),(300,160),(228,200),(170,262),(142,340),
      (162,420),(232,480),(332,510),(448,510),(548,478),(602,420),(612,362))], 9)    # her lower wrist
wrap(382, 1372, 31, 9)                          # his ankle
wrap(646, 1372, 27, 8)                          # her ankle
drop(glow.filter(ImageFilter.GaussianBlur(4*S)), np.ones((H+PAD, W)))
drop(ink, np.ones((H+PAD, W)))

glow, ink = layer(), layer(); gd, d = ImageDraw.Draw(glow), ImageDraw.Draw(ink)
wrap(447, 666, 103, 17, 0, 0, 180, w=9, gap=15)         # his waist, passing behind her
beside_her = 1 - poly_mask((W, H+PAD), [(x, y+PAD) for x, y in
                           [(556,600),(545,660),(532,695),(536,730),(760,730),(760,600)]])
drop(glow.filter(ImageFilter.GaussianBlur(4*S)), beside_her)
drop(ink, beside_her)

W2 = max(W, round(base.height*2/3))             # the generator's 2:3 frame
out = Image.new('RGB', (W2, base.height), (255,255,255))
out.paste(base, ((W2 - W)//2, 0))
out.save('sprites/f4th3r/ref/f4th3r_guide.png')
print(out.size)
