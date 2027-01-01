"""Draws Grace's staff, her own design, as a generator reference.
Run from the repo root."""
import math
from PIL import Image, ImageDraw

W, H, S = 760, 1800, 4
CX = 380
INK, BLACK, SHINE = (24,20,26), (46,40,50), (104,94,112)
WINE, GOLD, PALE, DEEP = (128,26,48), (232,177,58), (255,222,130), (143,106,28)
RED, CYAN = (255,42,77), (42,220,235)

img = Image.new('RGBA', (W*S, H*S), (254,254,254,255))
d = ImageDraw.Draw(img)
q = lambda pts: [(x*S, y*S) for x, y in pts]

def shape(pts, fill, line=INK, w=4):
    d.polygon(q(pts), fill=fill)
    if line:
        d.line(q(pts + pts[:2]), fill=line, width=int(w*S), joint='curve')

def polar(cx, cy, r, a):
    return (cx + r*math.cos(math.radians(a)), cy + r*math.sin(math.radians(a)))

# --- the thorn hanging into the broken top ------------------------------------
shape([(380,40),(396,92),(390,128),(380,250),(370,128),(364,92)], BLACK)
shape([(368,104),(330,84),(318,44),(336,70),(370,86)], BLACK)
shape([(392,104),(430,84),(442,44),(424,70),(390,86)], BLACK)
shape([(380,66),(388,98),(380,190),(372,98)], WINE, w=2)
d.line(q([(376,70),(372,110),(378,170)]), fill=SHINE, width=3*S)

# --- the ring: a broken halo that is also a serpent ----------------------------
RY, R = 430, 178
A0, A1 = -66.0, -66.0 - 304.0              # head (upper right) round to the tail tip
N = 15
def thick(u):                              # u: 0 at the head, 1 at the tail
    return 60 * (1 - u) ** .55 + 5
for i in range(N - 1, -1, -1):
    u0, u1 = i / N, (i + .93) / N
    a0, a1 = A0 + (A1 - A0) * u0, A0 + (A1 - A0) * u1
    am = (a0 + a1) / 2
    t0, t1 = thick(u0), thick(u1)
    outer = [polar(CX, RY, R + t0/2, a0), polar(CX, RY, R + thick((u0+u1)/2)/2 + 7, am),
             polar(CX, RY, R + t1/2, a1)]
    inner = [polar(CX, RY, R - t1/2, a1), polar(CX, RY, R - thick((u0+u1)/2)/2, am),
             polar(CX, RY, R - t0/2, a0)]
    shape(outer + inner, BLACK)
    if t1 > 14:
        d.line(q([polar(CX, RY, R - t0*.22, a0 - 1), polar(CX, RY, R - thick((u0+u1)/2)*.22, am),
                  polar(CX, RY, R - t1*.22, a1 + 1)]), fill=WINE, width=int(max(3, t1*.2)*S), joint='curve')
        d.line(q([polar(CX, RY, R + t0*.3, a0 - 2), polar(CX, RY, R + thick((u0+u1)/2)*.3 + 3, am)]),
               fill=SHINE, width=int(3.5*S))
    if i in (3, 7, 11):                    # three small gold keels
        shape([polar(CX, RY, R + thick(u0)/2 + 2, am + 5), polar(CX, RY, R + thick(u0)/2 + 30, am - 2),
               polar(CX, RY, R + thick(u0)/2 + 2, am - 6)], GOLD, w=3)

# head: a wedge turned across the gap toward the tail
hx, hy = polar(CX, RY, R, A0)
def at(f, s):                              # f forward (toward the gap), s outward
    fa = math.radians(A0 + 90)             # forward is on from the head end
    ox, oy = math.cos(math.radians(A0)), math.sin(math.radians(A0))
    return (hx + math.cos(fa)*f + ox*s, hy + math.sin(fa)*f + oy*s)
shape([at(-14,36), at(22,42), at(74,14), at(80,4), at(30,2), at(-14,-30)], BLACK)
shape([at(28,-6), at(68,-16), at(30,-30), at(-6,-32)], BLACK)      # lower jaw
shape([at(30,1), at(74,4), at(34,-7)], WINE, w=2)
shape([at(62,7), at(58,-6), at(52,6)], PALE, w=2)                  # fang
shape([at(4,26), at(20,30), at(36,20), at(18,15)], GOLD, w=2.5)    # eye
d.line(q([at(11,22.5), at(28,23)]), fill=INK, width=int(4*S))      # flat pupil
shape([at(-10,34), at(-42,62), at(8,40)], GOLD, w=3)               # brow crest

# --- the morning star inside it -------------------------------------------------
def star(cx, cy, fill, line=None):
    pts = []
    lengths = [126, 44, 92, 44, 126, 44, 92, 44]
    for i, ln in enumerate(lengths):
        a = -90 + 45*i
        pts.append(polar(cx, cy, ln, a))
        pts.append(polar(cx, cy, 17, a + 22.5))
    shape(pts, fill, line, 3)
star(CX - 5, RY, RED); star(CX + 5, RY, CYAN); star(CX, RY, GOLD, DEEP)
shape([polar(CX, RY, r, a) for r, a in ((54,-90),(11,-45),(38,0),(11,45),(54,90),(11,135),(38,180),(11,225))], PALE, None)

# --- the two slipped halos (back halves first) ----------------------------------
HALOS = [(892, 152, 34, -12), (1012, 104, 24, 15)]
def ring_pts(cy, rx, ry, tilt, a0, a1, dx=0):
    t = math.radians(tilt); out = []
    for k in range(61):
        a = math.radians(a0 + (a1 - a0)*k/60)
        x, y = rx*math.cos(a), ry*math.sin(a)
        out.append((CX + dx + x*math.cos(t) - y*math.sin(t), cy + x*math.sin(t) + y*math.cos(t)))
    return out
def halo(half):
    for cy, rx, ry, tilt in HALOS:
        a0, a1 = half
        for dx, col, w in ((-4, RED, 11), (4, CYAN, 11), (0, DEEP, 14), (0, GOLD, 9)):
            d.line(q(ring_pts(cy, rx, ry, tilt, a0, a1, dx)), fill=col, width=w*S, joint='curve')
        d.line(q(ring_pts(cy - 2, rx, ry, tilt, a0 + 25, a0 + 80)), fill=PALE, width=3*S, joint='curve')
halo((180, 360))

# --- pole, spine neck, crossbar, foot -------------------------------------------
shape([(371,700),(389,700),(388,1668),(372,1668)], BLACK)
d.line(q([(376,800),(376,1600)]), fill=SHINE, width=3*S)
shape([(352,628),(408,628),(396,668),(364,668)], BLACK)            # collar under the ring
y = 668
for i, w in enumerate((42, 38, 34, 29, 25)):                       # vertebrae
    shape([(CX - w, y), (CX - 12, y + 6), (CX, y), (CX + 12, y + 6), (CX + w, y),
           (CX + w*.45, y + 20), (CX + 11, y + 32), (CX - 11, y + 32), (CX - w*.45, y + 20)],
          (206,200,192) if i % 2 == 0 else (178,170,166), w=3.5)
    y += 30
shape([(368,822),(392,822),(396,846),(364,846)], GOLD, w=3)
halo((0, 180))
shape([(284,1606),(306,1592),(454,1592),(476,1606),(454,1620),(306,1620)], BLACK)
for x, s in ((306, -1), (454, 1)):
    shape([(x, 1592), (x + s*28, 1606), (x, 1620)], GOLD, w=3)
shape([(380,1588),(396,1606),(380,1624),(364,1606)], WINE, w=3)
shape([(368,1660),(392,1660),(380,1752)], BLACK)
shape([(367,1652),(393,1652),(393,1668),(367,1668)], GOLD, w=3)

img.resize((W, H), Image.LANCZOS).convert('RGB').save('sprites/grace/ref/grace_staff.png')
