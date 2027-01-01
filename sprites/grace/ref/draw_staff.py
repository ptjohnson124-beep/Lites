"""Draws Grace's staff, her own design, as a generator reference.
Run from the repo root."""
import math, random
from PIL import Image, ImageDraw

W, H, S = 760, 1800, 6
CX, RY, R = 380, 430, 178
INK, BLACK, MID, SHINE = (22,18,24), (46,40,50), (68,60,74), (128,116,138)
WINE, LWINE, GOLD, PALE, DEEP = (128,26,48), (184,52,74), (232,177,58), (255,222,130), (143,106,28)
BONE, BONE2 = (212,206,198), (170,162,160)
RED, CYAN = (255,42,77), (42,220,235)

img = Image.new('RGBA', (W*S, H*S), (254,254,254,255))
d = ImageDraw.Draw(img)
q = lambda pts: [(x*S, y*S) for x, y in pts]

def shape(pts, fill, line=INK, w=4):
    d.polygon(q(pts), fill=fill)
    if line:
        d.line(q(pts + pts[:2]), fill=line, width=int(w*S), joint='curve')
def line(pts, fill, w):
    d.line(q(pts), fill=fill, width=max(1, int(w*S)), joint='curve')
def dot(x, y, r, fill, edge=INK, w=1.4):
    d.ellipse(q([(x-r, y-r), (x+r, y+r)]), fill=fill, outline=edge, width=int(w*S))
def polar(a, r, cx=CX, cy=RY):
    return (cx + r*math.cos(math.radians(a)), cy + r*math.sin(math.radians(a)))
def gem(x, y, rx, ry):
    shape([(x, y-ry), (x+rx, y), (x, y+ry), (x-rx, y)], WINE, w=3)
    shape([(x, y-ry*.62), (x-rx*.62, y), (x, y)], LWINE, None)
    dot(x - rx*.22, y - ry*.3, 2.2, (255,232,236), None)
def pixel(x, y, s):
    for dx, col in ((-2.5, RED), (2.5, CYAN), (0, GOLD)):
        shape([(x+dx, y), (x+dx+s, y), (x+dx+s, y+s), (x+dx, y+s)], col, None)

# --- the thorn hanging over the ring ------------------------------------------
for s in (-1, 1):
    shape([(CX+12*s,104), (CX+50*s,84), (CX+62*s,44), (CX+44*s,70), (CX+10*s,86)], BLACK)
    line([(CX+16*s,97), (CX+46*s,80), (CX+56*s,56)], GOLD, 2.6)
    dot(CX+62*s, 44, 3.5, GOLD)
shape([(380,30),(398,92),(390,132),(380,252),(370,132),(362,92)], BLACK)
shape([(380,30),(380,252),(390,132),(398,92)], MID, None)
line([(380,30),(398,92),(390,132),(380,252),(370,132),(362,92),(380,30)], INK, 4)
shape([(380,62),(390,98),(380,196),(370,98)], WINE, w=2)
line([(380,70),(380,188)], LWINE, 2.2)
for y, w in ((134,15), (148,13), (162,11)):
    line([(CX-w,y), (CX+w,y+7)], GOLD, 3.4)
gem(CX, 103, 11, 17)

# --- astrolabe and network lines round the star --------------------------------
for r, w in ((116, 1.8), (103, 1.0)):
    d.ellipse(q([(CX-r, RY-r), (CX+r, RY+r)]), outline=DEEP, width=int(w*S))
for i in range(48):
    a = i * 7.5
    line([polar(a, 116), polar(a, 116 - (10 if i % 4 == 0 else 5))], DEEP, 1.6 if i % 4 == 0 else .9)
nodes = [polar(a, 116) for a in (-135, -45, 45, 135)]
for n, (px, py) in enumerate(nodes):
    line([(px, py), (CX, RY)], DEEP, 1.1)
for px, py in nodes:
    dot(px, py, 6, GOLD); dot(px, py, 2, PALE, None)

# --- the ring: a broken halo that is also a serpent ----------------------------
A0, A1, N = -66.0, -370.0, 17
thick = lambda u: 62 * (1 - u) ** .55 + 6
for i in range(N - 1, -1, -1):
    u0, u1, um = i/N, (i+.94)/N, (i+.47)/N
    a0, a1, am = (A0 + (A1-A0)*u for u in (u0, u1, um))
    t0, t1, tm = thick(u0), thick(u1), thick(um)
    if i % 2 == 1 and i < 14:                          # dorsal fins
        h = 10 + tm * .24
        shape([polar(am+5, R+tm/2), polar(am-3, R+tm/2+h), polar(am-6, R+tm/2)], MID, w=3)
        dot(*polar(am-3, R+tm/2+h-2), 2.6, GOLD, None)
    if i in (2, 8, 12):                                # gold keels
        shape([polar(am+6, R+t0/2), polar(am-2, R+t0/2+34), polar(am-8, R+t0/2)], GOLD, w=3)
        line([polar(am+1, R+t0/2+4), polar(am-2, R+t0/2+28)], PALE, 2.4)
    outer = [polar(a0, R+t0/2), polar(am, R+tm/2+7), polar(a1, R+t1/2)]
    inner = [polar(a1, R-t1/2), polar(am, R-tm/2), polar(a0, R-t0/2)]
    shape(outer + inner, BLACK)
    if tm > 15:
        line([polar(a0-1, R+t0*.30), polar(am, R+tm*.30+4), polar(a1+1, R+t1*.30)], MID, tm*.17)
        for k in (.28, .62):                           # scale chevrons
            ak = a0 + (a1-a0)*k
            line([polar(ak+1.6, R+tm*.02), polar(ak-1.4, R+tm*.18+2), polar(ak+1.6, R+tm*.36+3)], SHINE, 1.8)
        line([polar(a0-1, R-t0*.24), polar(am, R-tm*.24), polar(a1+1, R-t1*.24)], WINE, tm*.19)
        line([polar(a0-1.4, R-t0*.40), polar(am, R-tm*.40), polar(a1+1.4, R-t1*.40)], GOLD, 2.2)
        line([polar(a0-2, R-t0*.08), polar(am+2, R-tm*.08), polar(am-1, R-tm*.24),
              polar(a1+2, R-t1*.24)], GOLD, 1.5)       # circuit trace
        dot(*polar(a0-2.4, R-t0*.08), 2.8, PALE, DEEP, 1)
        for ak in (a0-2.6, a1+2.6):
            dot(*polar(ak, R+tm*.38), 2.1, SHINE, INK, .8)
tip = lambda f, s: (polar(A1, R)[0] + f*math.cos(math.radians(A1-90)) + s*math.cos(math.radians(A1)),
                    polar(A1, R)[1] + f*math.sin(math.radians(A1-90)) + s*math.sin(math.radians(A1)))
shape([tip(-2,4), tip(12,16), tip(20,6), tip(42,0), tip(20,-6), tip(12,-16), tip(-2,-4)], WINE, w=3)  # spade tip
line([tip(6,0), tip(30,0)], GOLD, 2)

hx, hy = polar(A0, R)
def at(f, s):                              # f forward (toward the gap), s outward
    fa, oa = math.radians(A0 + 90), math.radians(A0)
    return (hx + math.cos(fa)*f + math.cos(oa)*s, hy + math.sin(fa)*f + math.sin(oa)*s)
shape([at(-16,30), at(-64,66), at(-6,46)], GOLD, w=3)                        # horns
shape([at(-4,34), at(-36,80), at(10,42)], GOLD, w=3)
line([at(-14,36), at(-46,56)], PALE, 2)
shape([at(28,-8), at(72,-22), at(36,-36), at(-8,-36), at(-14,-18)], BLACK)   # lower jaw
shape([at(22,-2), at(60,-8), at(86,6), at(30,8)], WINE, w=2)                 # mouth
line([at(34,0), at(70,-4), at(92,-1), at(104,6)], LWINE, 3.2)                # forked tongue
line([at(92,-1), at(104,-10)], LWINE, 3.2)
for f, h in ((62,-14), (50,-9), (40,-7)):
    shape([at(f+4,5), at(f,5+h), at(f-4,5)], PALE, w=1.4)
for f in (60, 46):
    shape([at(f+4,-16), at(f,-7), at(f-4,-18)], PALE, w=1.4)
shape([at(-16,34), at(20,44), at(48,34), at(82,16), at(88,4), at(34,2), at(2,-16), at(-16,-22)], BLACK)
line([at(-8,28), at(22,36), at(46,28), at(74,14)], MID, 6)
line([at(-10,-6), at(8,6), at(34,11), at(76,8)], GOLD, 2)
for f in (-2, 10, 22):
    line([at(f-4,-6), at(f+3,2), at(f-4,9)], SHINE, 1.6)
dot(*at(76,17), 2.6, INK, None)
shape([at(2,26), at(20,34), at(40,22), at(20,14)], GOLD, w=2.5)              # eye
line([at(10,24), at(32,24)], INK, 4)
dot(*at(16,29), 2.2, (255,250,230), None)
line([at(-2,38), at(22,42), at(44,30)], SHINE, 2.4)

# --- the morning star -----------------------------------------------------------
def star(cx, fill, edge=None):
    pts = []
    for i, ln in enumerate((104, 42, 86, 42, 104, 42, 86, 42)):
        a = -90 + 45*i
        pts += [polar(a, ln, cx), polar(a + 22.5, 18, cx)]
    shape(pts, fill, edge, 2.6)
star(CX-5, RED); star(CX+5, CYAN); star(CX, GOLD, DEEP)
for i, ln in enumerate((104, 42, 86, 42, 104, 42, 86, 42)):                  # facets
    a = -90 + 45*i
    shape([(CX, RY), polar(a, ln-3), polar(a+22.5, 16)], PALE, None)
shape([polar(a, r) for a, r in ((-90,34),(0,26),(90,34),(180,26))], GOLD, DEEP, 2)
shape([polar(a, r) for a, r in ((-90,19),(0,14),(90,19),(180,14))], (255,248,214), None)

# --- halos (back halves, drawn before the pole) ---------------------------------
HALOS = [(892, 152, 34, -12), (1012, 104, 24, 15)]
def oval(cy, rx, ry, tilt, deg, dx=0):
    t, a = math.radians(tilt), math.radians(deg)
    x, y = rx*math.cos(a), ry*math.sin(a)
    return (CX + dx + x*math.cos(t) - y*math.sin(t), cy + x*math.sin(t) + y*math.cos(t))
def arc(cy, rx, ry, tilt, a0, a1, dx=0):
    return [oval(cy, rx, ry, tilt, a0 + (a1-a0)*k/60, dx) for k in range(61)]
def halo(a0, a1):
    for cy, rx, ry, tilt in HALOS:
        for dx, col, w in ((-4, RED, 12), (4, CYAN, 12), (0, DEEP, 15), (0, GOLD, 10)):
            line(arc(cy, rx, ry, tilt, a0, a1, dx), col, w)
        line(arc(cy-2, rx, ry, tilt, a0+25, a0+80), PALE, 3)
        line(arc(cy, rx*.88, ry*.80, tilt, a0, a1), DEEP, 1.2)
        for k in range(a0 + 8, a1, 18):
            line([oval(cy, rx-4, ry-3, tilt, k), oval(cy, rx+4, ry+3, tilt, k)], DEEP, 1.8)
halo(180, 360)

# --- pole -----------------------------------------------------------------------
shape([(370,700),(390,700),(388,1668),(372,1668)], BLACK)
line([(376,800),(376,1590)], SHINE, 2.4)
for k in range(13):                                          # wine grip wrap
    y = 1128 + k*17
    shape([(369,y), (391,y+9), (391,y+21), (369,y+12)], WINE if k % 2 == 0 else (104,20,40), w=2)
for y in (1112, 1352):
    shape([(365,y), (395,y), (395,y+17), (365,y+17)], GOLD, w=3)
    gem(CX, y+8, 5, 7)
y = 1392
while y < 1560:                                              # circuit line
    line([(380,y), (380,y+18), (386,y+26), (386,y+40), (380,y+48)], GOLD, 1.8)
    dot(380, y, 2.8, PALE, DEEP, 1)
    y += 56
for y in (1090, 1375, 1575):
    shape([(368,y), (392,y), (392,y+7), (368,y+7)], GOLD, w=2)

# --- spine neck -----------------------------------------------------------------
shape([(348,626),(412,626),(398,670),(362,670)], BLACK)
line([(354,636),(406,636)], GOLD, 3); gem(CX, 654, 8, 12)
y = 668
for i, w in enumerate((44, 40, 35, 30, 26)):
    shape([(CX-w,y), (CX-12,y+6), (CX,y), (CX+12,y+6), (CX+w,y), (CX+w*.45,y+20),
           (CX+11,y+32), (CX-11,y+32), (CX-w*.45,y+20)], BONE if i % 2 == 0 else BONE2, w=3.5)
    line([(CX, y+6), (CX, y+26)], WINE, 5)
    for s in (-1, 1):
        shape([(CX+s*w,y), (CX+s*(w-13),y+3), (CX+s*(w-7),y+9)], GOLD, w=1.6)
        line([(CX+s*8,y+13), (CX+s*w*.5,y+12)], (120,112,116), 1.6)
    y += 30
for s in (-1, 1):                                            # cables down the neck
    pts = [(CX + s*(38 - 20*k/20 + 5*math.sin(k*.9)), 648 + k*9) for k in range(21)]
    line(pts, INK, 5.5); line(pts, WINE if s < 0 else MID, 2.6)
shape([(366,822),(394,822),(398,848),(362,848)], GOLD, w=3)
line([(368,830),(392,830)], DEEP, 2)
halo(0, 180)

# --- a bitten apple on a chain, crossbar, foot ------------------------------------
shape([(262,1604),(306,1590),(454,1590),(498,1604),(454,1622),(306,1622)], BLACK)
for s, x in ((-1, 306), (1, 454)):
    shape([(x,1590), (x+s*44,1604), (x,1622)], GOLD, w=3)
    shape([(x-s*8,1590), (x+s*6,1566), (x+s*10,1592)], BLACK, w=3)
    shape([(x-s*8,1622), (x+s*6,1646), (x+s*10,1620)], BLACK, w=3)
    line([(CX+s*20,1606), (x-s*6,1606)], GOLD, 2)
    dot(x-s*34, 1606, 3.4, PALE, DEEP, 1)
dot(CX, 1606, 24, GOLD); gem(CX, 1606, 14, 19)
for k in range(5):                                           # chain
    d.ellipse(q([(291-4, 1622+k*13), (291+4, 1638+k*13)]), outline=DEEP, width=int(2.4*S))
d.ellipse(q([(272,1690), (296,1718)]), fill=WINE, outline=INK, width=int(3*S))
d.ellipse(q([(286,1690), (310,1718)]), fill=WINE, outline=INK, width=int(3*S))
d.ellipse(q([(280,1694), (302,1715)]), fill=WINE)
d.ellipse(q([(302,1697), (318,1712)]), fill=(254,254,254))   # the bite
line([(291,1692), (294,1682)], INK, 3); line([(294,1686), (304,1682)], GOLD, 3)
dot(281, 1699, 3, (255,214,220), None)
shape([(366,1660),(394,1660),(380,1764)], BLACK)
shape([(380,1660),(394,1660),(380,1764)], MID, None)
line([(366,1660),(380,1764),(394,1660)], INK, 4)
line([(380,1672),(380,1736)], WINE, 3)
shape([(365,1648),(395,1648),(395,1668),(365,1668)], GOLD, w=3)

# --- loose pixels ------------------------------------------------------------------
random.seed(4)
for bx, by, n in ((150,330,6), (606,520,7), (545,250,4), (215,930,4), (545,860,4), (440,1700,3), (250,560,3)):
    for _ in range(n):
        pixel(bx + random.uniform(-26,26), by + random.uniform(-34,34), random.choice((5,7,10)))

img.resize((int(W*1.4), int(H*1.4)), Image.LANCZOS).convert('RGB').save('sprites/grace/ref/grace_staff.png')
