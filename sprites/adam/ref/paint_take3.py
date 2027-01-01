"""Paint-over of Adam take 3. Run from the repo root.
Happy open grin and wide eyes, blood on the bag, the detailed badge kept small."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from badge import badge

R = 'sprites/adam/ref/'
src = Image.open(R + 'adam_base_take3.png').convert('RGB')
W, H = src.size
A = np.array(src).astype(float)
S = 6

# --- eyes opened wide (local stretch upward from the lower lid) ---------------
gx, gy = np.meshgrid(np.arange(W), np.arange(H))
sy = gy.astype(float)
for cx, cy in ((442, 236), (538, 235)):
    d2 = ((gx - cx) / 34) ** 2 + ((gy - cy) / 24) ** 2
    s = 1 + .45 * np.clip(1 - d2, 0, 1) ** .6
    sy = np.where(d2 < 1, 246 + (gy - 246) / s, sy)
y0 = np.floor(sy).astype(int).clip(0, H - 2); f = (sy - y0)[..., None]
A = A[y0, gx] * (1 - f) + A[y0 + 1, gx] * f

# old mouth line out
for x in range(462, 521):
    top, bot = A[285, x].copy(), A[303, x].copy()
    for y in range(286, 303):
        k = (y - 285) / 18
        A[y, x] = top * (1 - k) + bot * k

img = Image.fromarray(A.round().astype('uint8')).convert('RGBA')

def sheet():
    o = Image.new('RGBA', (W * S, H * S), (0,0,0,0))
    return o, ImageDraw.Draw(o)
down = lambda o: o.resize((W, H), Image.LANCZOS)
q = lambda pts: [(x * S, y * S) for x, y in pts]

# blush, on skin only
o, d = sheet()
for cx, cy in ((437, 265), (545, 263)):
    d.ellipse(q([(cx-16, cy-7), (cx+16, cy+7)]), fill=(238,128,122,90))
o = down(o).filter(ImageFilter.GaussianBlur(4))
r, g, b = A[..., 0], A[..., 1], A[..., 2]
skin = (r > 225) & (g > 195) & (r - b > 9)
o.putalpha(Image.fromarray((np.array(o)[..., 3] * skin).astype('uint8')))
img.alpha_composite(o)

# grin
xs = np.linspace(465, 517, 60); t = (xs - 491) / 26
upper = list(zip(xs, 289 - 3.5 * t**2))
lower = list(zip(xs, 285.5 + 21 * np.clip(1 - t**2, 0, 1) ** .8))
mouth = q(upper + lower[::-1])
m = Image.new('L', (W * S, H * S), 0); ImageDraw.Draw(m).polygon(mouth, fill=255)
o, d = sheet()
d.polygon(mouth, fill=(112,34,44,255))
d.ellipse(q([(476, 298), (506, 313)]), fill=(222,108,112,255))
d.polygon(q(upper + [(x, min(y + 7, l)) for (x, y), (_, l) in zip(upper, lower)][::-1]), fill=(253,251,249,255))
clip = Image.new('RGBA', o.size, (0,0,0,0)); clip.paste(o, (0,0), m); d = ImageDraw.Draw(clip)
d.line(mouth + mouth[:2], fill=(52,28,32,255), width=int(1.7 * S), joint='curve')
d.line(q([(462.5, 283.5), (466.5, 287)]), fill=(52,28,32,255), width=int(1.5 * S))
d.line(q([(519.5, 283.5), (515.5, 287)]), fill=(52,28,32,255), width=int(1.5 * S))
img.alpha_composite(down(clip))

# eye glints
o, d = sheet()
for cx, cy in ((442, 233), (536, 232)):
    d.ellipse(q([(cx-9, cy-8), (cx-1, cy+1)]), fill=(255,255,255,255))
    d.ellipse(q([(cx+3, cy+4), (cx+7, cy+8)]), fill=(255,255,255,245))
img.alpha_composite(down(o))

# --- blood on the bag ---------------------------------------------------------
BAG = [(220,680),(195,710),(160,770),(100,835),(55,930),(33,1010),(20,1060),(22,1110),(30,1150),
       (55,1195),(100,1240),(140,1262),(180,1272),(215,1270),(260,1250),(312,1217),(289,1188),
       (294,1070),(309,980),(329,870),(349,780),(366,705),(350,694),(333,690),(318,650),
       (300,640),(265,660),(245,668)]
rnd = random.Random(5)
nr = np.random.default_rng(5)
BW, BH = 420, 720                        # working window: x 0..420, y 620..1340
OY = 620
K = 4

def noise(cell):
    n = nr.random((BH * K // cell + 2, BW * K // cell + 2)) * 255
    return np.array(Image.fromarray(n.astype('uint8')).resize((BW * K, BH * K), Image.BICUBIC)).astype(float) - 128

def mask():
    m = Image.new('L', (BW * K, BH * K), 0)
    return m, ImageDraw.Draw(m)

def ball(d, x, y, r):
    d.ellipse([(x - r) * K, (y - OY - r) * K, (x + r) * K, (y - OY + r) * K], fill=255)

def rough(m, blur, amount, cell):
    f = np.array(m.filter(ImageFilter.GaussianBlur(blur * K))).astype(float)
    return (f + noise(cell) * amount + noise(cell // 3) * amount * .45) > 128

def stroke(d, p0, p1, p2, r0, r1):
    for i in range(90):
        u = i / 89
        x = (1-u)**2 * p0[0] + 2*u*(1-u) * p1[0] + u*u * p2[0]
        y = (1-u)**2 * p0[1] + 2*u*(1-u) * p1[1] + u*u * p2[1]
        ball(d, x, y, r0 + (r1 - r0) * u)

# soaked through the bottom, heaviest along the lowest edge
m, d = mask()
for x in range(45, 300, 9):
    low = float(np.interp(x, [45,100,140,180,215,260,300], [1195,1240,1262,1272,1270,1250,1222]))
    tall = 20 + 26 * rnd.random() + (22 if 70 < x < 135 else 0)
    for k in range(5):
        ball(d, x + rnd.uniform(-7, 7), low + 6 - tall * k / 5, 10 + rnd.random() * 7)
soak = rough(m, 5, .75, 64)

# splashes
m, d = mask()
for cx, cy, r in ((84, 984, 21), (262, 1090, 12), (284, 744, 10)):
    for _ in range(9):
        ball(d, cx + rnd.gauss(0, r * .45), cy + rnd.gauss(0, r * .4), r * rnd.uniform(.35, .7))
    for _ in range(11):
        a = rnd.uniform(0, 6.28); ln = r * rnd.uniform(1.4, 2.3)
        stroke(d, (cx, cy), (cx + math.cos(a)*ln*.5, cy + math.sin(a)*ln*.5),
               (cx + math.cos(a)*ln, cy + math.sin(a)*ln), r * .2, .6)
        if rnd.random() < .6:
            ball(d, cx + math.cos(a)*ln*1.3, cy + math.sin(a)*ln*1.3, rnd.uniform(1, 2.6))
splash = rough(m, 1.2, .5, 24)

# a hand dragged across, broken up toward the end
m, d = mask()
for k, (dx, dy, ln) in enumerate(((0, 0, 1.0), (14, -7, 1.15), (27, -10, 1.05), (38, -8, .82))):
    a = (147 + dx, 838 + dy)
    stroke(d, a, (a[0] + 22 * ln, a[1] + 46 * ln), (a[0] + 62 * ln, a[1] + 66 * ln), 6.2, 1.2)
    ball(d, a[0], a[1], 7)
yy = (np.mgrid[0:BH*K, 0:BW*K][0] / K + OY)
smear = (np.array(m.filter(ImageFilter.GaussianBlur(1.5 * K))).astype(float)
         + noise(28) * .9 - np.clip(yy - 858, 0, None) * 1.5) > 118

# drips running down from the stains
m, d = mask()
for x, y, ln, w in ((76,996,66,3.6),(95,992,34,2.8),(262,1096,46,3.0),(283,750,62,2.8),(291,748,26,2.0),
                    (60,1200,40,3.4),(97,1228,44,4.0),(129,1240,34,3.0),(232,1250,28,2.8)):
    stroke(d, (x, y), (x + rnd.uniform(-3, 3), y + ln * .5), (x + rnd.uniform(-2, 2), y + ln), w, w * .45)
    ball(d, x + rnd.uniform(-1, 1), y + ln, w * .95)
for x, y, r in ((106,1008,2.6),(166,903,3.2),(239,1138,3),(214,748,2),(122,1112,2.4),(270,955,2),(190,1180,2)):
    ball(d, x, y, r)
drips = rough(m, .6, .25, 12)

def shift(a, dx, dy):
    return np.roll(np.roll(a, int(dy * K), 0), int(dx * K), 1)

wicked = rough(Image.fromarray((soak * 255).astype('uint8')).filter(ImageFilter.MaxFilter(15 * K + 1)), 9, 1.1, 40)
near = Image.fromarray((soak * 255).astype('uint8')).filter(ImageFilter.MaxFilter(15 * K + 1))
wicked &= np.array(near.filter(ImageFilter.GaussianBlur(9 * K))) > 40      # no stray speckle
wet = splash | drips
out = np.zeros((BH * K, BW * K, 4), float)
out[wicked] = (58, 6, 12, 120)                          # faint stain creeping up the cloth
out[soak] = (80, 6, 14, 196)
out[soak & (noise(72) > 4)] = (108, 10, 20, 204)
out[smear] = (118, 14, 24, 205)
out[wet] = (132, 14, 24, 245)
out[wet & ~shift(wet, -2.2, -2.6)] = (74, 4, 12, 250)                      # shadow edge
out[wet & ~shift(wet, 2.4, 2.8) & (noise(40) > 8)] = (188, 38, 40, 245)
out[splash & ~shift(wet, 3.4, 4.2) & (noise(20) > 70)] = (244, 180, 176, 235)   # wet glints
low = soak & ~shift(soak, -1.5, -7) & (noise(56) > 22)                    # gloss along the sag
out[low] = (170, 30, 36, 225)

bag = Image.new('L', (W * S, H * S), 0); ImageDraw.Draw(bag).polygon(q(BAG), fill=255)
bag = np.array(down(bag).filter(ImageFilter.MinFilter(7))).astype(float) / 255
blood = Image.new('RGBA', (W, H), (0,0,0,0))
blood.paste(Image.fromarray(out.astype('uint8'), 'RGBA').resize((BW, BH), Image.LANCZOS), (0, OY))
blood = np.array(blood).astype(float)
lum = np.array(src.convert('L')).astype(float)
folds = np.clip(.8 + .0046 * np.where(lum < 110, lum, 55), .78, 1.28)      # bag folds show through
blood[..., :3] = np.clip(blood[..., :3] * folds[..., None], 0, 255)
blood[..., 3] *= bag
img.alpha_composite(Image.fromarray(blood.astype('uint8'), 'RGBA'))

# drops falling clear of the bag
o, d = sheet()
for x, y, r in ((97,1300,3.4),(99,1326,2.4),(130,1290,2.6),(232,1296,3.0)):
    d.ellipse(q([(x-r, y-r), (x+r, y+r*1.15)]), fill=(138,16,26,255))
    d.polygon(q([(x-r*.75, y-r*.5), (x, y-r*2.7), (x+r*.75, y-r*.5)]), fill=(138,16,26,255))
img.alpha_composite(down(o))

# --- badge, small -------------------------------------------------------------
big = badge(img.crop((398,80,584,308)).convert('RGB'))
flat = Image.new('RGB', (big.width + 120, big.height + 120), (254,254,254))
flat.paste(big, (60,60), big); flat.save(R + 'adam_badge.png')
small = big.resize((70, round(70 * big.height / big.width)), Image.LANCZOS)
img.alpha_composite(small.filter(ImageFilter.UnsharpMask(radius=.7, percent=110)), (506, 458))
img.convert('RGB').save(R + 'adam_take3_paintover.png')
