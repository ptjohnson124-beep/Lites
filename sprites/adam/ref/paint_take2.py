"""Paint-over of Adam take 2. Run from the repo root.
Shorter build, bigger coat and bag, no gun barrels, blade grown from the wrist,
and a detailed staff badge (also saved large as adam_badge.png)."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = 'sprites/adam/ref/'
src = Image.open(R + 'adam_base_take2.png').convert('RGB')
W, H = src.size
INK = (34, 30, 34)

def poly_mask(pts, S=4):
    m = Image.new('L', (W * S, H * S), 0)
    ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in pts], fill=255)
    return np.array(m.resize((W, H), Image.LANCZOS))

# --- gun barrels off --------------------------------------------------------
BAR = [(255,196),(322,196),(332,230),(340,268),(352,282),(364,300),(374,308),(352,312),
       (336,318),(322,325),(312,332),(302,340),(291,351),(255,351)]
src.paste((254,254,254), (0,0), Image.fromarray(poly_mask(BAR)))
ImageDraw.Draw(src).line([(290,352),(302,340),(312,332),(322,325),(336,318),(352,312),(376,308)],
                         fill=(52,46,46), width=3)
A = np.array(src)
for y in range(336, 394):                                # old lanyard cord
    x = int(round(506.5 + (y - 336) * 4.5 / 58))
    A[y, x-2:x+4] = A[y, x+6:x+12]
src = Image.fromarray(A)

def solid(pts):
    """inside the polygon and not page white; enclosed whites are kept"""
    p = poly_mask(pts)
    ink = (A.min(axis=2) < 249) & (p > 127)
    t = Image.new('L', (W + 2, H + 2), 0)
    t.paste(Image.fromarray((ink * 255).astype('uint8')), (1, 1))
    ImageDraw.floodfill(t, (0, 0), 128)
    return np.where(np.array(t)[1:-1, 1:-1] != 128, p, 0).astype('uint8')

def layer(alpha, rgb=None):
    out = Image.fromarray(A if rgb is None else rgb).convert('RGBA')
    out.putalpha(Image.fromarray(alpha))
    return out

HEAD = [(240,0),(660,0),(660,258),(528,258),(505,262),(492,268),(478,268),(460,279),
        (442,268),(425,262),(400,260),(380,257),(240,257)]
COAT = [(376,262),(420,252),(500,252),(539,262),(531,312),(545,336),(546,420),(541,520),
        (544,600),(553,660),(562,720),(574,800),(586,900),(596,1005),(608,1088),(614,1145),
        (596,1118),(576,1076),(562,1032),(552,1024),(470,1028),(346,1024),(330,1048),
        (312,1092),(294,1145),(286,1092),(283,1030),(296,930),(308,855),(323,700),(336,660),
        (352,620),(362,560),(374,480),(380,420),(384,360),(380,312)]
LEGS = [(320,1000),(571,1000),(571,1150),(590,1250),(612,1773),(270,1773),(300,1300),(320,1150)]
LEFT = [(286,346),(298,336),(314,327),(332,320),(352,312),(376,309),(392,325),(396,345),
        (402,368),(406,398),(397,414),(382,470),(366,530),(352,582),(366,636),(348,661),
        (300,665),(268,620),(250,624),(222,636),(204,602),(201,580),(214,545),(237,487),
        (262,428),(270,390)]
RIGHT = [(543,334),(575,339),(601,350),(623,390),(619,460),(613,500),(623,560),(630,585),
         (650,630),(684,670),(694,720),(706,840),(701,870),(698,904),(690,907),(668,891),
         (645,879),(637,862),(621,851),(609,820),(595,770),(579,720),(575,690),(581,625),
         (583,600),(571,580),(557,520),(547,455),(543,400)]
CUFF = [(634,836),(682,834),(702,870),(699,905),(690,908),(668,892),(645,880),(636,862)]
BLADE = [(650,1044),(690,1042),(706,1120),(762,1330),(798,1490),(808,1555),(797,1558),
         (744,1496),(734,1466),(688,1262),(648,1124),(646,1108)]
BAG = [(318,330),(372,318),(395,400),(385,480),(372,560),(366,640),(346,700),(318,860),
       (296,960),(284,1060),(282,1150),(286,1200),(272,1232),(250,1256),(196,1287),(170,1299),(150,1286),
       (146,1262),(108,1236),(60,1172),(50,1092),(62,1040),(100,960),(140,830),(170,760),
       (200,690),(214,640),(230,560),(262,470),(290,390)]

# --- vertical squash: head kept, torso and legs shortened ---------------------
KS, KO = [0, 272, 1020, 1600, H], [0, 272, 930, 1336, 1336 + int((H - 1600) * .95)]
fy = lambda y: float(np.interp(y, KS, KO))
HN = KO[-1]
PL, PR, PT = 44, 10, 34
CW, CH = W + PL + PR, HN + PT

def remap(img, sx, sy):
    """bilinear sample of an RGBA image; sx, sy are source coordinates per output pixel"""
    a = np.array(img).astype(float)
    a[..., :3] *= a[..., 3:] / 255
    a = np.pad(a, ((1, 1), (1, 1), (0, 0)))
    x = np.clip(sx + 1, 0, a.shape[1] - 1.001); y = np.clip(sy + 1, 0, a.shape[0] - 1.001)
    x0, y0 = x.astype(int), y.astype(int)
    fx, fr = (x - x0)[..., None], (y - y0)[..., None]
    o = ((a[y0, x0] * (1 - fx) + a[y0, x0 + 1] * fx) * (1 - fr) +
         (a[y0 + 1, x0] * (1 - fx) + a[y0 + 1, x0 + 1] * fx) * fr)
    al = o[..., 3:]
    o[..., :3] = np.where(al > 0, o[..., :3] * 255 / np.maximum(al, 1e-6), 0)
    return Image.fromarray(np.clip(o, 0, 255).astype('uint8'), 'RGBA')

gx, gy = np.meshgrid(np.arange(CW) - PL, np.arange(CH) - PT)
srcy = np.where(gy < 0, gy, np.interp(gy, KO, KS))
warp = lambda im: remap(im, gx, srcy)

# coat: wider toward the hem, a touch longer, taller collar
CX = 453
cy = np.where(srcy > 900, 900 + (srcy - 900) / 1.06, srcy)
kr = np.interp(cy, [0,250,330,400,450,700,1150], [1.09,1.09,1,1,1.05,1.16,1.30])
kl = np.interp(cy, [0,250,330,600,800,1150], [1.09,1.09,1,1,1.16,1.30])
coat = remap(layer(solid(COAT)), CX + (gx - CX) / np.where(gx >= CX, kr, kl), cy)

# bag: its own layer, filled in behind the arm and coat, then made heftier
grow = lambda m: np.array(Image.fromarray(m).filter(ImageFilter.MaxFilter(5)))
hidden = (grow(solid(LEFT)) > 60) | (grow(solid(COAT)) > 60)
bag_a = np.where(hidden, poly_mask(BAG), solid(BAG)).astype('uint8')
bag_rgb = A.copy()
fabric = (solid(BAG) > 200) & ~hidden & (A.max(axis=2) < 105)
todo = hidden & (bag_a > 0)
for dy, dx in ((190,-15),(260,-45),(340,-20),(430,-60),(520,-40),(600,-90),(150,-70),(100,-40)):
    ys, xs = np.nonzero(todo)
    yy, xx = np.clip(ys + dy, 0, H - 1), np.clip(xs + dx, 0, W - 1)
    ok = fabric[yy, xx]
    bag_rgb[ys[ok], xs[ok]] = A[yy[ok], xx[ok]]
    todo[ys[ok], xs[ok]] = False
bag_rgb[todo] = (50, 43, 43)
solid_a = Image.fromarray(np.where(bag_a > 127, 255, 0).astype('uint8'))
rim = (np.array(solid_a) > 0) & (np.array(solid_a.filter(ImageFilter.MinFilter(5))) == 0)
bag_rgb[rim & hidden] = (34, 30, 34)
BX, BY, SY = 390, 380, .97
sx = np.interp(gy, [367, 620, 800, 1000, 1260], [1.06, 1.1, 1.21, 1.25, 1.15])
bag = remap(layer(bag_a, bag_rgb), BX + (gx - BX) / sx, BY + (gy - fy(BY)) / SY)

canvas = Image.new('RGBA', (CW, CH), (254,254,254,255))
for l in (bag, warp(layer(solid(LEGS))), coat, warp(layer(solid(RIGHT)))):
    canvas.alpha_composite(l)

# blade: no handle and no hand, it grows out of the wrist
RX, RY, k = 670, 1047, .97
at = (670, fy(889))
blade = remap(layer(solid(BLADE)), RX + (gx - at[0]) / k, RY + (gy - at[1]) / k)
canvas.alpha_composite(blade)

def shape(img, pts, fill, line=INK, w=2.0):
    S = 6
    o = Image.new('RGBA', (CW * S, CH * S), (0,0,0,0)); d = ImageDraw.Draw(o)
    q = [((x + PL) * S, (y + PT) * S) for x, y in pts]
    d.polygon(q, fill=fill)
    if line: d.line(q + q[:2], fill=line, width=int(w * S), joint='curve')
    img.alpha_composite(o.resize((CW, CH), Image.LANCZOS))

y0, y1 = fy(880), fy(906)
shape(canvas, [(651,y0-3),(695,y1-3),(689,y1+13),(655,y0+11)], (44,40,44))
canvas.alpha_composite(warp(layer(solid(CUFF))))
shape(canvas, [(644,y0-5),(659,y0+1),(662,y0+30),(657,y0+47),(648,y0+22)], (236,234,232))
shape(canvas, [(699,y1-5),(686,y1-6),(684,y1+17),(689,y1+33),(698,y1+10)], (214,212,212))
shape(canvas, [(649,y0+4),(653,y0+5),(656,y0+27),(653,y0+22)], (182,160,126), line=None)
canvas.alpha_composite(warp(layer(solid(LEFT))))

# head: slightly bigger, pivoting on the chin
hs, ax, ay = 1.1, 459, 274
head = layer(solid(HEAD))
head = remap(head, ax + (gx - ax) / hs, ay + (gy - ay) / hs)
canvas.alpha_composite(head)

# --- staff badge --------------------------------------------------------------
F = '/usr/share/fonts/truetype/dejavu/'
bold = lambda n: ImageFont.truetype(F + 'DejaVuSans-Bold.ttf', n)
mono = lambda n: ImageFont.truetype(F + 'DejaVuSansMono-Bold.ttf', n)
GREEN, DEEP, GREY = (56,150,92), (26,66,48), (112,110,116)

def octagon(d, cx, cy, r, fill, outline=None, width=1):
    p = [(cx + r*math.cos(math.radians(22.5+45*i)), cy + r*math.sin(math.radians(22.5+45*i))) for i in range(8)]
    d.polygon(p, fill=fill)
    if outline: d.line(p + p[:2], fill=outline, width=width, joint='curve')

def holo(w, h):
    x, y = np.meshgrid(np.arange(w), np.arange(h))
    t = (x + y * 1.4) / 46
    c = np.stack([205 + 45*np.sin(t + p) for p in (0, 2.1, 4.2)], axis=-1)
    return Image.fromarray(np.clip(c, 0, 255).astype('uint8'))

def badge():
    w, h = 1080, 1650
    b = Image.new('RGBA', (w, h), (0,0,0,0)); d = ImageDraw.Draw(b)
    d.rounded_rectangle((470,0,610,200), 40, fill=(180,180,186), outline=INK, width=18)
    d.rounded_rectangle((505,34,575,120), 20, fill=(116,116,124), outline=INK, width=12)
    d.rounded_rectangle((10,150,1070,1640), 80, fill=(176,178,186), outline=INK, width=28)
    d.rounded_rectangle((56,196,1024,1594), 46, fill=(247,245,240), outline=INK, width=10)
    pr = Image.new('RGBA', (w, h), (0,0,0,0)); pd = ImageDraw.Draw(pr)
    for i in range(34):                                  # security print
        y = 500 + i * 32
        pd.line([(x, y + 14*math.sin(x/55 + i*.7)) for x in range(70, 1011, 10)], fill=(212,228,216), width=4)
    for r in range(60, 330, 38):
        octagon(pd, 790, 820, r, None, (214,230,220), 4)
    inside = Image.new('L', (w, h), 0)
    ImageDraw.Draw(inside).rounded_rectangle((62,202,1018,1588), 42, fill=255)
    b.paste(pr, (0,0), Image.fromarray(np.minimum(np.array(inside), np.array(pr)[..., 3])))
    d = ImageDraw.Draw(b)
    d.rounded_rectangle((430,216,650,262), 22, fill=INK)
    d.rectangle((62,292,1018,486), fill=DEEP)
    octagon(d, 180, 389, 78, (238,244,238)); octagon(d, 180, 389, 47, GREEN); octagon(d, 180, 389, 19, DEEP)
    d.text((292,362), 'ENGENE INC', font=bold(96), fill=(246,248,244), anchor='lm')
    d.text((296,446), 'SUBJECT PASS  //  SITE 01', font=mono(34), fill=(156,214,178), anchor='lm')
    d.rectangle((84,520,560,1096), fill=(188,192,196), outline=INK, width=14)
    face = src.crop((378,52,540,276)).resize((448,548), Image.LANCZOS)
    b.paste(face, (98,534))
    for yy in range(600, 1080, 80):
        d.line((98,yy,128,yy), fill=INK, width=8)
    hol = Image.new('L', (w, h), 0); octagon(ImageDraw.Draw(hol), 545, 1062, 100, 215)
    octagon(ImageDraw.Draw(hol), 545, 1062, 46, 0)
    full = Image.new('RGB', (w, h)); full.paste(holo(w, h))
    b.paste(full, (0,0), hol); d = ImageDraw.Draw(b)
    octagon(d, 545, 1062, 100, None, (90,88,96), 7)
    for label, value, y, size in (('SUBJECT', '001', 530, 150), ('CLASS', 'ANGEL', 746, 78), ('CLEARANCE', 'NONE', 888, 78)):
        d.text((600,y), label, font=mono(38), fill=GREY)
        d.text((598,y+40), value, font=bold(size), fill=INK)
        d.line((600,y+54+size,990,y+54+size), fill=(150,148,152), width=5)
    d.rounded_rectangle((690,1056,900,1138), 18, fill=(214,180,104), outline=INK, width=8)
    for x in (756, 834): d.line((x,1058,x,1136), fill=(120,92,44), width=7)
    d.line((692,1097,898,1097), fill=(120,92,44), width=7)
    d.text((540,1224), 'OFFMAN', font=bold(170), fill=INK, anchor='mm')
    d.text((540,1338), 'ADAM  \u00b7  FIRST-OF-MAN', font=bold(54), fill=DEEP, anchor='mm')
    d.line((92,1386,988,1386), fill=INK, width=8)
    random.seed(7); x = 96
    while x < 740:
        bw = random.choice((6,6,10,16,24))
        d.rectangle((x,1408,x+bw,1500), fill=INK); x += bw + random.choice((8,10,16))
    d.text((96,1512), 'EG-001-OFM  \u00b7  0x01', font=mono(40), fill=INK)
    for i, r in enumerate(range(12, 90, 13)):            # thumbprint
        d.arc((880-r*.78,1478-r,880+r*.78,1478+r), 150 + 37*i, 470 + 29*i, fill=INK, width=6)
    strip = holo(956, 30); b.paste(strip, (62,1560)); d = ImageDraw.Draw(b)
    d.line((962,210,1018,300), fill=(196,194,198), width=7)
    d.line((76,1250,150,1190), fill=(206,204,208), width=5)
    return b

big = badge()
flat = Image.new('RGB', (big.width + 120, big.height + 120), (254,254,254))
flat.paste(big, (60,60), big); flat.save(R + 'adam_badge.png')
bw = 116
small = big.resize((bw, round(bw * big.height / big.width)), Image.LANCZOS)
small = small.filter(ImageFilter.UnsharpMask(radius=.8, percent=90))
bx, by = 432 + PL, round(fy(366)) + PT
cord = Image.new('RGBA', (CW * 6, CH * 6), (0,0,0,0))
ImageDraw.Draw(cord).line([((506+PL)*6, (fy(322)+PT)*6), ((bx+58)*6, (by+4)*6)], fill=INK, width=14)
canvas.alpha_composite(cord.resize((CW, CH), Image.LANCZOS))
canvas.alpha_composite(small, (bx, by))
canvas.convert('RGB').save(R + 'adam_take2_paintover.png')
print(canvas.size)
