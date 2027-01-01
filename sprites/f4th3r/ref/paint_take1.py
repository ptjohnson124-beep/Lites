"""F4TH3R take 1 paint-over: black lance glove, folded massive lance, new soul
tether. Run from the repo root."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

src = Image.open('sprites/f4th3r/ref/f4th3r_base_take1.png').convert('RGB')
W, H = src.size
PAD, S = 230, 3                          # PAD: room above for the lance tip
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
gone = Image.new('L', (W, H), 0)
g = ImageDraw.Draw(gone)
g.ellipse((346,656,478,687), fill=255)                       # old waist ring
g.line([(436,673),(634,785)], fill=255, width=15)            # old waist thread
g.line([(422,1374),(614,1374)], fill=255, width=11)          # old ankle thread
gone = np.array(gone) > 0
for x in range(W):
    ys = np.flatnonzero(gone[:, x])
    for run in np.split(ys, np.flatnonzero(np.diff(ys) > 1) + 1):
        if len(run):
            up, down = a[run[0]-2, x], a[run[-1]+2, x]
            f = ((run - run[0] + 1) / (len(run) + 1))[:, None]
            a[run, x] = up*(1 - f) + down*f
belt = (np.arange(W) >= 362) & (np.arange(W) < 440)          # real folds, not a blend
for y in range(656, 688):
    m = gone[y] & belt
    a[y, m] = a[y + 34, m]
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
P = lambda u, v: (X0 + v, Y0 - u)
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

# ---- 5. the soul tether -------------------------------------------------------
bg = flood_bg(base)
open_bg = bg.astype(float)
glow, ink = layer(), layer()
gd, d = ImageDraw.Draw(glow), ImageDraw.Draw(ink)

def oval(cx, cy, rx, ry, deg, a0=0, a1=360):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    out = []
    for k in range(int(a0), int(a1) + 1, 3):
        x, y = rx*math.cos(math.radians(k)), ry*math.sin(math.radians(k))
        out.append((cx + x*c - y*s, cy + x*s + y*c))
    return out
def band(pts, w, glow_w=None, hair=True):
    stroke(gd, pts, (150,112,232,235), glow_w or w*2.6)
    stroke(d, pts, RIM, w + 6); stroke(d, pts, VOID, w)
    if hair:
        stroke(d, pts, (150,126,214), 1.1)
def halo(cx, cy, rx, ry, deg, w=8, ring=10, ticks=12):
    """a wrapped halo: heavy black-light band, fine outer ring, short rays"""
    band(oval(cx, cy, rx, ry, deg), w)
    outer = oval(cx, cy, rx + ring, ry + ring*.8, deg)
    stroke(gd, outer, (150,112,232,170), 7); stroke(d, outer, (156,128,232), 2.4)
    for k in range(ticks):
        t = 360*k/ticks + 15
        p0 = oval(cx, cy, rx + ring, ry + ring*.8, deg, t, t)[0]
        p1 = oval(cx, cy, rx + ring + 9, ry + ring*.8 + 8, deg, t, t)[0]
        stroke(d, [p0, p1], (92,66,170), 3.4)
def chain(p0, p1, sag, link=19):
    """interlocking links of light"""
    pt = lambda t: (p0[0] + (p1[0]-p0[0])*t, p0[1] + (p1[1]-p0[1])*t + sag*4*t*(1-t))
    length = sum(math.dist(pt(i/60), pt((i+1)/60)) for i in range(60))
    count = max(3, int(length / (link*1.45)))
    for i in range(count):
        t = (i + .5)/count
        x, y = pt(t); x2, y2 = pt(min(1, t + .01)); x1, y1 = pt(max(0, t - .01))
        deg = math.degrees(math.atan2(y2-y1, x2-x1))
        band(oval(x, y, link, 11 if i % 2 == 0 else 2.4, deg), 4 if i % 2 == 0 else 4.6, 8, hair=False)

# chains first, so the halos sit on top of their ends
chain((478,692), (640,784), 14)
chain((423,1373), (611,1373), 22)
# throat <-> the hand that holds it, linked like a chain
halo(676, 523, 55, 15, 3, w=9, ring=8, ticks=10)
halo(741, 514, 20, 39, 38, w=9, ring=8, ticks=8)
band(oval(676, 523, 55, 15, 3, -50, 40), 9)
# waist <-> her wrist
halo(661, 790, 36, 20, -14, w=8, ring=8, ticks=9)
# ankle <-> ankle
halo(382, 1372, 46, 14, 0, w=9, ring=9, ticks=10)
halo(652, 1372, 43, 14, 0, w=9, ring=9, ticks=10)

def finish(where):
    drop(glow.filter(ImageFilter.GaussianBlur(6*S)), where)
    drop(ink, where)
finish(np.ones((H+PAD, W)))

# the waist halo goes all the way round him: front in view, back behind
def wrap(cx, cy, rx, ry, front, w=9):
    global glow, ink, gd, d
    for a0, a1, where in ((180, 360, open_bg), (0, 180, front)):
        glow, ink = layer(), layer(); gd, d = ImageDraw.Draw(glow), ImageDraw.Draw(ink)
        band(oval(cx, cy, rx, ry, 0, a0, a1), w)
        outer = oval(cx, cy, rx + 10, ry + 8, 0, a0, a1)
        stroke(gd, outer, (150,112,232,170), 7); stroke(d, outer, (156,128,232), 2.4)
        for t in range(a0 + 15, a1, 30):
            stroke(d, [oval(cx, cy, rx+10, ry+8, 0, t, t)[0], oval(cx, cy, rx+19, ry+16, 0, t, t)[0]], (92,66,170), 3.4)
        finish(where)
beside_her = 1 - poly_mask((W, H+PAD), [(x, y+PAD) for x, y in
                           [(556,600),(545,660),(532,695),(536,730),(760,730),(760,600)]])
wrap(448, 670, 128, 24, beside_her)

# two great halos, interlocked, behind their heads: the bond itself
def crown(cx, cy, r, where):
    global glow, ink, gd, d
    glow, ink = layer(), layer(); gd, d = ImageDraw.Draw(glow), ImageDraw.Draw(ink)
    halo(cx, cy, r, r, 0, w=11, ring=13, ticks=24)
    stroke(d, oval(cx, cy, r - 14, r - 14, 0), (176,156,238), 2)
    finish(where)
hers = [(590,420),(592,390),(610,370),(620,345),(645,295),(660,300),(690,335),(691,284),(746,290),
        (752,325),(772,340),(755,385),(752,420),(776,445),(786,470),(830,490),(880,545),(885,620),
        (590,620),(584,480)]
crown(522, 170, 168, open_bg)
crown(700, 372, 138, 1 - poly_mask((W, H+PAD), [(x, y+PAD) for x, y in hers]))
# weave them: his passes over hers at the top crossing; lower down hers is in front
glow, ink = layer(), layer(); gd, d = ImageDraw.Draw(glow), ImageDraw.Draw(ink)
band(oval(522, 170, 168, 168, 0, 10, 36), 11)
stroke(d, oval(522, 170, 181, 178.4, 0, 10, 36), (156,128,232), 2.4)
finish(np.ones((H+PAD, W)))

base.save('sprites/f4th3r/ref/f4th3r_take1_paintover.png')
print(base.size)
