"""Draws F4TH3R's Lasa Rod Lancer (our own design, blades spread) as a
generator reference. Run from the repo root."""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, S = 760, 1800, 5
CX = 380
INK, STEEL, MID, SHINE = (16,14,18), (52,52,60), (78,78,88), (146,146,160)
BONE, BONE2 = (216,209,194), (168,158,142)
GOLD, DEEP, LEATHER = (190,150,74), (112,84,34), (74,48,40)
VOID, RIM, RIM2 = (10,6,14), (196,176,255), (122,96,188)

def layer():
    return Image.new('RGBA', (W*S, H*S), (0,0,0,0))
img = Image.new('RGBA', (W*S, H*S), (254,254,254,255))
d = ImageDraw.Draw(img)
q = lambda pts: [(x*S, y*S) for x, y in pts]
def shape(pts, fill, line=INK, w=4):
    d.polygon(q(pts), fill=fill)
    if line:
        d.line(q(pts + pts[:2]), fill=line, width=int(w*S), joint='curve')
def line(pts, fill, w):
    d.line(q(pts), fill=fill, width=max(1, int(w*S)), joint='curve')
def dot(x, y, r, fill, edge=INK, w=1.6):
    d.ellipse(q([(x-r, y-r), (x+r, y+r)]), fill=fill, outline=edge, width=int(w*S))
def mirror(pts, s):
    return [(CX + s*x, y) for x, y in pts]
def smooth(p, n=10):
    out = []
    for i in range(len(p) - 1):
        a, b, c, e = p[max(i-1,0)], p[i], p[i+1], p[min(i+2, len(p)-1)]
        for k in range(n):
            t = k / n
            out.append(tuple(.5*((2*b[j]) + (-a[j]+c[j])*t + (2*a[j]-5*b[j]+4*c[j]-e[j])*t*t
                                 + (-a[j]+3*b[j]-3*c[j]+e[j])*t**3) for j in (0, 1)))
    return out + [p[-1]]
def glow(pts, width, colour, blur, alpha):
    o = layer(); g = ImageDraw.Draw(o)
    g.line(q(pts), fill=colour + (alpha,), width=int(width*S), joint='curve')
    img.alpha_composite(o.filter(ImageFilter.GaussianBlur(blur*S)))
def black_edge(pts, w):
    """a black laser edge: violet corona, pale rim, dead black core"""
    global d
    glow(pts, w*2.6, RIM2, w*.55, 130); d = ImageDraw.Draw(img)
    line(pts, RIM, w + 5); line(pts, VOID, w)

# --- the black beam from the emitter ------------------------------------------
right = smooth([(22,508), (33,390), (27,250), (14,130), (0,34)])
beam = mirror(right, 1) + mirror(right, -1)[::-1]
glow(beam + beam[:1], 34, RIM2, 12, 170); d = ImageDraw.Draw(img)
d.polygon(q(beam), fill=VOID)
line(beam, RIM, 5)
line(smooth([(CX-9,495), (CX-16,370), (CX-11,240), (CX-3,110)]), (62,44,92), 4)
random.seed(9)
for _ in range(7):                                            # crackle
    s = random.choice((-1,1)); y = random.uniform(90,470); x = CX + s*random.uniform(30,46)
    pts = [(x, y)]
    for k in range(2):
        x += s*random.uniform(5,9); y += random.choice((-1,1))*random.uniform(5,10); pts.append((x, y))
    line(pts, RIM2, 2.6)

# --- four rib-curved blades on gold-pistoned arms ------------------------------
def piston(p0, p1):
    line([p0, p1], INK, 24); line([p0, p1], GOLD, 16); line([p0, p1], (232,196,118), 5)
    mx, my = (p0[0]+p1[0])/2, (p0[1]+p1[1])/2
    line([(mx, my), p1], INK, 18); line([(mx, my), p1], MID, 11)
    for p in (p0, p1):
        dot(*p, 12, STEEL); dot(*p, 4, SHINE, None)

for s in (-1, 1):                       # inner pair, set back
    back = smooth([(50,520), (82,420), (90,300), (76,210), (52,146)])
    front = smooth([(52,146), (60,240), (66,330), (56,430), (34,520)])
    shape(mirror(back + front, s), (40,40,48), w=3.5)
    black_edge(mirror(front, s), 8)
    line(mirror(smooth([(62,480), (78,400), (80,300), (68,220)]), s), SHINE, 2.5)

for s in (-1, 1):                       # outer pair
    back = smooth([(106,566), (178,460), (208,330), (190,190), (138,92), (112,62)])
    front = smooth([(112,62), (132,170), (142,280), (130,390), (104,470), (74,522)])
    for y, x in ((430,189), (372,202), (314,207), (256,203)):   # back barbs
        shape(mirror([(x-6,y+22), (x+26,y-14), (x-2,y-16)], s), STEEL, w=3.5)
    shape(mirror(back + front, s), STEEL)
    spine = smooth([(112,552), (170,458), (196,332), (180,200), (134,108)])
    line(mirror(spine, s), INK, 22); line(mirror(spine, s), BONE, 15)
    for k in range(5, len(spine)-4, 6):                         # vertebra notches
        x, y = spine[k]
        line(mirror([(x-9,y-3), (x+8,y+4)], s), BONE2, 3.4)
    shape(mirror([(140,470), (168,420), (178,330), (160,390), (136,440)], s), MID, w=2.5)
    for y in (300, 330, 360):
        line(mirror([(150,y), (166,y-9)], s), RIM, 3)
    black_edge(mirror(front, s), 13)
    piston((CX + s*62, 560), (CX + s*106, 520))
    piston((CX + s*74, 604), (CX + s*122, 548))
    shape(mirror([(80,504), (118,488), (132,544), (96,576), (74,548)], s), MID)
    dot(CX + s*102, 532, 9, GOLD); dot(CX + s*102, 532, 3, DEEP, None)

# --- emitter housing ---------------------------------------------------------------
shape([(320,504), (440,504), (470,536), (470,606), (436,644), (324,644), (290,606), (290,536)], STEEL)
shape([(320,504), (440,504), (470,536), (290,536)], MID, w=3)
d.ellipse(q([(328,486), (432,526)]), fill=GOLD, outline=INK, width=int(4*S))
d.ellipse(q([(342,492), (418,520)]), fill=VOID, outline=INK, width=int(3*S))
d.ellipse(q([(354,496), (406,514)]), outline=RIM, width=int(2.5*S))
right_base = [(22,508), (24,490)]
d.polygon(q(mirror(right_base, 1) + mirror(right_base, -1)[::-1]), fill=VOID)
shape([(322,548), (438,548), (438,600), (418,628), (342,628), (322,600)], (34,34,40), w=3)
# anchor crest
line([(380,556), (380,590)], BONE, 6); line([(366,566), (394,566)], BONE, 5)
d.ellipse(q([(374,546), (386,558)]), outline=BONE, width=int(3.4*S))
d.arc(q([(356,560), (404,594)]), 10, 170, fill=BONE, width=int(6*S))
for s in (-1, 1):
    shape(mirror([(24,574), (33,590), (17,592)], s), BONE, None)
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17*S)
d.text((380*S, 613*S), 'LASA', font=font, fill=(232,196,118), anchor='mm')
for s in (-1, 1):
    for y in (556, 574, 592):
        line(mirror([(52,y), (78,y-6)], s), INK, 5); line(mirror([(52,y), (78,y-6)], s), RIM2, 2)
    for x, y in ((80,540), (80,602)):
        dot(CX + s*x, y, 3.6, SHINE)

# --- vented neck and rib collar ------------------------------------------------------
y = 644
for i, w in enumerate((46, 38, 42, 32, 36, 26)):
    shape([(CX-w,y), (CX+w,y), (CX+w-6,y+15), (CX-w+6,y+15)], MID if i % 2 == 0 else STEEL, w=3)
    line([(CX-w+10,y+5), (CX+w-16,y+5)], SHINE, 2)
    y += 15
def tapered(pts, w0, w1, fill):
    n = len(pts) - 1
    for extra, col in ((6.5, INK), (0, fill)):
        for i, (x, y) in enumerate(pts):
            r = (w0 + (w1 - w0) * i / n) / 2 + extra / 2
            d.ellipse(q([(x-r, y-r), (x+r, y+r)]), fill=col)
for s in (-1, 1):                       # ribs: thick at the spine, ending in points
    for y0, reach in ((652, 82), (686, 68), (718, 54)):
        rib = smooth([(28,y0+2), (reach-14,y0+4), (reach,y0+22), (reach+2,y0+48), (reach-6,y0+68)], 22)
        tapered(mirror(rib, s), 13, 1.2, BONE)

# --- rod -------------------------------------------------------------------------
shape([(366,732), (394,732), (392,1598), (368,1598)], STEEL)
line([(373,744), (373,1590)], SHINE, 3); line([(388,744), (388,1590)], (36,36,42), 5)
def band(y, h, half=20, col=GOLD):
    shape([(CX-half,y), (CX+half,y), (CX+half,y+h), (CX-half,y+h)], col, w=3)
    line([(CX-half+5,y+h*.35), (CX+half-10,y+h*.35)], (240,212,140) if col == GOLD else SHINE, 2.4)
for y in (742, 832, 848):
    band(y, 11)
for y in (884, 926, 968):
    shape([(380,y), (390,y+14), (380,y+28), (370,y+14)], VOID, RIM2, 2)
band(1014, 22, 23)
shape([(364,1036), (396,1036), (396,1262), (364,1262)], LEATHER)
for k in range(13):
    y = 1040 + k*17
    line([(366,y), (394,y+13)], (44,28,24), 4); line([(366,y+4), (394,y+17)], (116,80,64), 1.8)
band(1262, 22, 23)
for y in (1340, 1358):
    band(y, 9, 19, MID)
line(smooth([(380,1374), (388,1420), (372,1466), (388,1512), (380,1560)]), INK, 6)
line(smooth([(380,1374), (388,1420), (372,1466), (388,1512), (380,1560)]), RIM2, 2.4)

# --- counterweight and spike ---------------------------------------------------------
for s in (-1, 1):
    shape(mirror([(20,1598), (66,1570), (54,1628), (70,1690), (22,1660)], s), STEEL)
    line(mirror([(32,1600), (54,1586), (45,1628), (56,1668)], s), BONE, 4)
shape([(356,1592), (404,1592), (412,1614), (412,1650), (398,1670), (362,1670), (348,1650), (348,1614)], MID)
band(1610, 14, 32)
dot(380, 1644, 11, VOID); dot(380, 1644, 5, RIM2, None)
shape([(362,1670), (398,1670), (380,1774)], STEEL)
shape([(380,1670), (398,1670), (380,1774)], MID, None)
line([(362,1670), (380,1774), (398,1670)], INK, 4)

img.resize((int(W*1.4), int(H*1.4)), Image.LANCZOS).convert('RGB').save('sprites/f4th3r/ref/lancer.png')
