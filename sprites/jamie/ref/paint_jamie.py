"""Jamie: take 2 as the base, plus the parts of take 3 worth keeping, painted.

Hanging gold bling on her round glasses, engine smoke, bigger hair sparkles,
the tagged makeup case (kiss prints removed), her redone jacket with a peony
lining, studs and star chain, and her BlackBox ID. Writes her unamused face
(jamie_painted.png) and a haughty smirk (jamie_haughty.png).
Run from the repo root. Coordinates are take 2's own (1024x1536) unless noted.
"""
import math
import os
from collections import deque
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

R = 'sprites/jamie/ref/'
TOP, K, Q = 100, 2, 4          # headroom for smoke, output scale, supersample
a = Image.open(R + 'jamie_take2.png').convert('RGB')
b = Image.open(R + 'jamie_take3.png').convert('RGB')
W, H = a.size


def background(img, hole=40):
    """True where the pixel is the white backdrop (outside, or a closed gap)."""
    near = np.asarray(img).min(axis=2) >= 247
    h, w = near.shape
    seen, bg = np.zeros_like(near), np.zeros_like(near)
    for y0, x0 in zip(*np.nonzero(near)):
        if seen[y0, x0]:
            continue
        seen[y0, x0] = True
        q, pts, edge = deque([(y0, x0)]), [], False
        while q:
            y, x = q.popleft()
            pts.append((y, x))
            edge = edge or y in (0, h - 1) or x in (0, w - 1)
            for v, u in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= v < h and 0 <= u < w and near[v, u] and not seen[v, u]:
                    seen[v, u] = True
                    q.append((v, u))
        if edge or len(pts) >= hole:
            ys, xs = zip(*pts)
            bg[ys, xs] = True
    return bg


def mask_of(arr):
    return Image.fromarray((arr * 255).astype(np.uint8))


def move(layer, s, src, dst, size):
    """Place `layer` so its point src lands on dst, scaled by s."""
    inv = 1 / s
    return layer.transform(size, Image.AFFINE,
                           (inv, 0, src[0] - dst[0] * inv, 0, inv, src[1] - dst[1] * inv),
                           Image.BICUBIC)


# ---- 1. clear the old case, drop in take 3's tagged one -------------------------
bg_a = background(a)
base = a.copy()
ImageDraw.Draw(base).rectangle((20, 858, 243, 1100), fill=(255, 255, 255))

bb = np.asarray(b).astype(int)
solid = bb.min(axis=2) < 248
r, g, bl = bb[..., 0], bb[..., 1], bb[..., 2]
kiss = (r > 120) & (r - g > 45) & (bl > g - 6)
tags = Image.new('L', (W, H), 0)
for box in ((64, 912, 93, 946), (94, 921, 126, 956), (126, 931, 154, 965), (150, 928, 168, 952),
            (158, 910, 188, 948)):
    ImageDraw.Draw(tags).ellipse(box, fill=255)
kiss &= np.asarray(tags) > 0
kiss = (np.asarray(mask_of(kiss).filter(ImageFilter.MaxFilter(3))) > 0) & (np.asarray(tags) > 0)
clean = bb.copy()
clean[kiss] = (196, 193, 198)
clean = Image.fromarray(clean.astype(np.uint8))
case = np.zeros_like(solid)
case[851:1102, 45:266] = solid[851:1102, 45:266]
piece = clean.convert('RGBA')
piece.putalpha(mask_of(case).filter(ImageFilter.GaussianBlur(0.6)))
piece = move(piece, 1.02, (161.5, 975), (132.5, 968), (W, H))
base.paste(piece, (0, 0), piece)

bg = background(base)
bg = bg | (bg_a & (np.asarray(base).min(axis=2) >= 247))

# ---- painting helpers (all in take 2 coordinates) -------------------------------
class Layer:
    def __init__(self, box):
        self.x0, self.y0, x1, y1 = box
        self.w, self.h = int((x1 - self.x0) * K), int((y1 - self.y0) * K)
        self.im = Image.new('RGBA', (self.w * Q, self.h * Q), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def p(self, x, y):
        return ((x - self.x0) * K * Q, (y - self.y0) * K * Q)

    def poly(self, pts, fill, line=None, width=0.7):
        q = [self.p(*v) for v in pts]
        self.d.polygon(q, fill=fill)
        if line:
            self.d.line(q + [q[0]], fill=line, width=int(width * K * Q), joint='curve')

    def ell(self, x, y, rx, ry, fill=None, line=None, width=0.7):
        self.d.ellipse([*self.p(x - rx, y - ry), *self.p(x + rx, y + ry)], fill=fill,
                       outline=line, width=int(width * K * Q) if line else 0)

    def line(self, pts, fill, width):
        self.d.line([self.p(*v) for v in pts], fill=fill, width=int(width * K * Q), joint='curve')
        for v in (pts[0], pts[-1]):
            self.ell(v[0], v[1], width / 2, width / 2, fill=fill)

    def stamp(self):
        small = self.im.resize((self.w, self.h), Image.LANCZOS)
        img.paste(small, (int(self.x0 * K), int((self.y0 + TOP) * K)), small)


# ---- 2. engine smoke, set behind her ------------------------------------------
img = Image.new('RGB', (W * K, (H + TOP) * K), (255, 255, 255))


# take 3's smoke, minus whatever its own hat hid: each plume is cut out with
# round billows and given a fresh rim along the cut
def zx(x, y):                           # traced on a 1.5x crop that began at x=150
    return (150 + x / 1.5, y / 1.5)


def plume(balls, extra=None):
    cut = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(cut)
    for x, y, rad in balls:
        (cx, cy), rr = zx(x, y), rad / 1.5
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=255)
    if extra:
        d.polygon([zx(*v) for v in extra], fill=255)
    pinkish = (r > 165) & (r - g > 45) & (r - bl > 10)
    smoky = (bb.min(axis=2) < 244) & ~pinkish & (np.asarray(cut) > 0)
    shape = mask_of(smoky).filter(ImageFilter.MedianFilter(5))
    # smooth the outline at output size before drawing the rim on it
    big = (W * K, H * K)
    shape = shape.resize(big, Image.BICUBIC).filter(ImageFilter.GaussianBlur(3.2))
    shape = shape.point(lambda v: 255 if v > 128 else 0)
    ink = shape.filter(ImageFilter.MinFilter(5))
    rim = ink.filter(ImageFilter.MinFilter(9))
    layer = b.resize(big, Image.LANCZOS)
    layer.paste((158, 102, 186), (0, 0), ImageChops.subtract(ink, rim).filter(ImageFilter.GaussianBlur(1))
                .point(lambda v: v * 7 // 8))
    layer.paste((46, 30, 56), (0, 0), ImageChops.subtract(shape, ink))
    layer = layer.convert('RGBA')
    layer.putalpha(shape.filter(ImageFilter.GaussianBlur(0.8)))
    wide = Image.new('RGBA', (W * K, (H + TOP) * K), (0, 0, 0, 0))
    wide.paste(layer, (0, TOP * K))
    wide = move(wide, 1.047, (627 * K, (175 + TOP) * K), (657 * K, (83 + TOP) * K), wide.size)
    img.paste(wide, (0, 0), wide)


# from the pipe behind her, up and round to the back of her hat
plume([(240, 350, 24), (228, 312, 34), (245, 275, 44), (215, 225, 44), (240, 180, 52),
       (300, 150, 56), (352, 140, 44), (396, 128, 30)])
# from the two stacks, away over the blade
plume([(712, 246, 20), (772, 240, 24), (716, 205, 40), (778, 196, 42), (728, 150, 44),
       (770, 104, 52), (716, 128, 34)],
      extra=[(752, 60), (830, 22), (900, 0), (1215, 0), (1215, 148), (1100, 158),
             (1000, 172), (930, 196), (870, 208), (830, 170), (790, 128)])

fg = mask_of(~bg).filter(ImageFilter.GaussianBlur(0.5))
img.paste(base.resize((W * K, H * K), Image.LANCZOS), (0, TOP * K), fg.resize((W * K, H * K), Image.LANCZOS))


def bez(p0, p1, p2, n=24):
    return [tuple((1 - t) ** 2 * p0[i] + 2 * (1 - t) * t * p1[i] + t * t * p2[i] for i in (0, 1))
            for t in (k / n for k in range(n + 1))]


# ---- 3. gold rims on the round glasses -------------------------------------------
arr = np.asarray(img).astype(float)
yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]]
tx, ty = xx / K, yy / K - TOP
ring = np.zeros(tx.shape, bool)
for cx, cy in ((482.8, 218.7), (548.6, 218.6)):
    d2 = np.hypot(tx - cx, ty - cy)
    ring |= (d2 > 21.5) & (d2 < 27.5)
ring |= (tx > 506) & (tx < 525) & (ty > 213) & (ty < 220)
silver = ring & (arr.min(axis=2) > 120) & (arr.max(axis=2) - arr.min(axis=2) < 60)
lum = arr.mean(axis=2, keepdims=True) / 255
gold = np.clip(np.concatenate([lum * 300, lum * 232, lum * 110], axis=2), 0, 255)
arr[silver] = gold[silver]
img = Image.fromarray(arr.astype(np.uint8))

INK, GOLD, LIGHT = (54, 28, 14, 255), (236, 184, 62, 255), (255, 232, 150, 255)


def star(layer, x, y, ro, ri, fill, line, n=5, rot=-90, width=0.8):
    pts = [(x + (ro if i % 2 == 0 else ri) * math.cos(math.radians(rot + i * 180 / n)),
            y + (ro if i % 2 == 0 else ri) * math.sin(math.radians(rot + i * 180 / n)))
           for i in range(2 * n)]
    layer.poly(pts, fill, line, width)


def chain(layer, pts, metal=GOLD, ink=INK):
    run, last, i = 0.0, pts[0], 0
    for q in pts[1:]:
        run += math.dist(last, q)
        if run >= 4.6:
            ang = math.atan2(q[1] - last[1], q[0] - last[0])
            rx, ry = (3.3, 2.0) if i % 2 == 0 else (3.0, 0.9)
            oval = [(q[0] + rx * math.cos(t) * math.cos(ang) - ry * math.sin(t) * math.sin(ang),
                     q[1] + rx * math.cos(t) * math.sin(ang) + ry * math.sin(t) * math.cos(ang))
                    for t in (k * math.pi / 10 for k in range(21))]
            layer.line(oval, ink, 2.2)
            layer.line(oval, metal, 1.1)
            run, i = 0.0, i + 1
        last = q


plain_size = img.size

# ---- her own jacket --------------------------------------------------------------
# the user's redo of the painted sprite; only the coat is taken from it (these
# coordinates are output pixels)
plain = img
coat = Image.open(R + 'jamie_jacket_take1.png').convert('RGB').resize(plain_size, Image.LANCZOS)
where = Image.new('L', plain_size, 0)
d = ImageDraw.Draw(where)
d.polygon([(1196, 815), (1330, 800), (1420, 820), (1470, 850), (1500, 920), (1580, 1000), (1700, 1100),
           (1730, 1300), (1700, 1440), (1600, 1500), (1640, 1660), (1660, 1760), (1520, 1790),
           (1420, 1750), (1360, 1640), (1285, 1500), (1240, 1420), (1180, 1380), (1170, 1250),
           (1188, 1000), (1196, 900)], fill=255)
d.polygon([(760, 1060), (900, 1100), (950, 1250), (945, 1420), (900, 1470), (892, 1600), (850, 1760),
           (800, 1900), (780, 2010), (730, 2200), (560, 2200), (470, 2140), (440, 1990), (468, 1880),
           (468, 1800), (520, 1640), (600, 1480), (650, 1340), (690, 1200)], fill=255)
d.polygon([(1336, 836), (1336, 774), (1450, 774), (1450, 836)], fill=255)      # old lapel tip
d.rectangle((564, 1470, 610, 1530), fill=255)
d.rectangle((896, 1590, 1040, 1775), fill=0)                       # her ID card
where = where.filter(ImageFilter.GaussianBlur(1.5))


# ---- her own touches on the coat -------------------------------------------------
def cut_out(pts):
    """A piece of the sprite (output pixels) with a smooth edge."""
    m = Image.new('L', (plain.width * 2, plain.height * 2), 0)
    ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in pts], fill=255)
    m = m.resize(plain.size, Image.LANCZOS)
    piece = plain.convert('RGBA')
    piece.putalpha(m)
    return piece.crop(m.getbbox())


def zz(x, y):                          # traced on a 3x crop of her sleeve
    return (600 + x / 3, 860 + y / 3)


peony = cut_out([zz(*v) for v in (
    (600, 150), (640, 145), (690, 160), (720, 185), (760, 175), (800, 195), (815, 230), (805, 255),
    (850, 250), (880, 270), (890, 300), (875, 340), (830, 370), (810, 400), (835, 420), (840, 460),
    (830, 500), (790, 520), (780, 545), (740, 555), (700, 545), (665, 505), (650, 480), (640, 520),
    (610, 555), (560, 570), (520, 550), (480, 520), (470, 480), (480, 450), (500, 440), (450, 420),
    (430, 390), (440, 360), (480, 330), (460, 300), (465, 275), (500, 240), (520, 210), (550, 190))])
leaf = cut_out([zz(*v) for v in (
    (335, 600), (355, 560), (390, 520), (440, 495), (490, 495), (520, 520), (500, 560), (450, 590),
    (390, 605))])

# 1. the lining: her sleeve's peonies, printed on the black satin
inner = Image.new('L', plain.size, 0)
ImageDraw.Draw(inner).polygon(
    [(450 + x / 1.25, 1150 + y / 1.25) for x, y in (
        (470, 260), (530, 140), (570, 120), (600, 200), (580, 330), (545, 400), (505, 520), (465, 640),
        (425, 790), (405, 900), (390, 1000), (360, 1100), (340, 1180), (320, 1140), (285, 1080),
        (240, 1040), (235, 1000), (260, 950), (250, 945), (120, 915), (70, 912), (100, 880),
        (200, 830), (270, 795), (290, 700), (320, 600), (360, 500), (400, 420), (440, 330))], fill=255)

print_layer = Image.new('RGBA', plain.size, (0, 0, 0, 0))
for art, x, y, s, turn in (
        (leaf, 770, 1890, 1.0, 10), (leaf, 668, 1790, 0.9, 150), (leaf, 870, 1600, 0.9, 60),
        (leaf, 775, 1440, 0.8, -160), (leaf, 880, 1230, 0.7, 20), (leaf, 700, 2010, 0.8, -70),
        (peony, 736, 1822, 0.92, 18), (peony, 826, 1520, 0.72, -28), (peony, 668, 1975, 0.56, -45),
        (peony, 884, 1318, 0.58, 35), (peony, 850, 1760, 0.46, 70)):
    bit = art.resize((round(art.width * s), round(art.height * s)), Image.LANCZOS)
    bit = bit.rotate(turn, Image.BICUBIC, expand=True)
    print_layer.alpha_composite(bit, (x - bit.width // 2, y - bit.height // 2))


def dress(img):
    img.paste(coat, (0, 0), where)
    under = np.asarray(img).astype(float)
    top = under.max(axis=2)
    satin = (top < 125) & (np.abs(under[..., 0] - under[..., 2]) < 30)
    satin = mask_of(satin & (np.asarray(inner) > 0)).filter(ImageFilter.GaussianBlur(0.6))
    # the satin's own folds and creases darken the print as it crosses them
    shade = np.clip(under.mean(axis=2) / 62, 0.22, 1.22)[..., None]
    flowers = np.asarray(print_layer).astype(float)
    inked = np.clip(flowers[..., :3] * (0.12 + 0.74 * shade), 0, 255)
    cover = (flowers[..., 3:] / 255) * (np.asarray(satin).astype(float)[..., None] / 255)
    img.paste(Image.fromarray((under * (1 - cover) + inked * cover).astype(np.uint8)), (0, 0))


def o(x, y):                           # output pixels to take 2's coordinates
    return (x / K, y / K - TOP)


def hardware():
    """Round studs like her hat band, and a star on a silver chain."""
    ink, metal = (40, 28, 42, 255), (214, 210, 224, 255)
    studs = Layer((*o(1220, 820), *o(1480, 1340)))
    for x, y in ((1420, 872), (1398, 936), (1376, 998), (1353, 1060), (1329, 1122), (1304, 1184),
                 (1282, 1244), (1266, 1300)):
        cx, cy = o(x, y)
        studs.ell(cx, cy, 4.3, 4.3, fill=metal, line=ink, width=1.1)
        studs.ell(cx + 0.7, cy + 0.9, 2.2, 2.2, fill=(150, 130, 152, 255))
        studs.ell(cx - 1.1, cy - 1.2, 1.4, 1.4, fill=(255, 255, 255, 255))
    studs.stamp()
    hang = Layer((*o(1320, 1020), *o(1600, 1300)))
    chain(hang, bez(o(1478, 1070), o(1448, 1178), o(1346, 1108), 70), metal, ink)
    chain(hang, bez(o(1508, 1074), o(1534, 1130), o(1522, 1196), 60), metal, ink)
    cx, cy = o(1521, 1222)
    star(hang, cx, cy, 13.5, 6.2, metal, ink, width=1.0)
    star(hang, cx, cy, 6, 2.8, (244, 74, 150, 255), ink, width=0.6)
    hang.stamp()


# her own unamused face is the sprite; the smirk is the alternate for haughty beats
plain = img
for name, haughty in (('jamie_painted', False), ('jamie_haughty', True)):
    img = plain.copy()
    dress(img)
    hardware()
    if haughty:
        # ---- 6. the smirk ------------------------------------------------------------------
        skin = img.getpixel((int(517 * K), int((256 + TOP) * K)))
        patch = Image.new('L', img.size, 0)
        ImageDraw.Draw(patch).ellipse([(507 * K, (240 + TOP) * K), (529 * K, (252.5 + TOP) * K)], fill=255)
        img.paste(skin, (0, 0), patch.filter(ImageFilter.GaussianBlur(2.4)))
        lips = Layer((496, 228, 545, 268))
        upper = bez((507.5, 246.5), (517, 250), (530.5, 241.5))
        lower = bez((530.5, 241.5), (522, 256), (510, 248))
        lips.poly(upper + lower, (216, 62, 104, 255))
        lips.poly([(511, 248.4), (517, 248.4), (524, 246)] + bez((524, 246), (518, 254), (511, 248.4)),
                  (238, 104, 140, 255))
        lips.line(upper, (96, 22, 40, 255), 1.5)
        lips.line([(530.5, 241.5), (532.6, 238.6)], (96, 22, 40, 255), 1.3)
        lips.line([(516, 251.4), (520.5, 250.6)], (255, 214, 226, 255), 1.3)
        lips.stamp()

        # ---- 7. heavy lids: the looking-down-on-you eyes ------------------------------
        near = img.getpixel((int(470 * K), int((227 + TOP) * K)))
        skin_lid = tuple(int(v * 0.93) for v in near)
        lids = Layer((448, 188, 584, 228))
        for old, new, flick in (
                (((497, 208), (481, 193), (463, 205)), ((497, 209.5), (481, 204), (462, 204.5)), (455.5, 199)),
                (((534, 208), (550, 193), (568, 205)), ((534, 209.5), (550, 204), (569, 204.5)), (575.5, 199))):
            edge = bez(*new)
            lids.poly(edge + bez(*old)[::-1], skin_lid + (255,))
            lids.line(bez(*old)[3:-3], (128, 44, 70, 255), 0.9)
            lids.line(edge, (44, 12, 26, 255), 2.7)
            out = -1 if flick[0] < new[2][0] else 1
            lids.poly([(new[2][0] - out * 5, new[2][1] - 1.4), flick, (new[2][0] + out * 1.5, new[2][1] + 2.2)],
                      (44, 12, 26, 255))
        lids.stamp()

    if not haughty:
        # ---- 6c. the same flat, unimpressed mouth, drawn bigger --------------------
        skin = img.getpixel((int(517.4 * K), int((256 + TOP) * K)))
        patch = Image.new('L', img.size, 0)
        ImageDraw.Draw(patch).ellipse([(509 * K, (241.5 + TOP) * K), (526 * K, (252 + TOP) * K)], fill=255)
        img.paste(skin, (0, 0), patch.filter(ImageFilter.GaussianBlur(2.0)))
        lips = Layer((500, 234, 536, 262))
        part = bez((509, 248.6), (517.4, 243.6), (525.8, 248.6))
        bow = bez((509, 248.6), (512.8, 242.8), (517.4, 244.6))[:-1] + bez((517.4, 244.6), (522, 242.8), (525.8, 248.6))
        lips.poly(bow + part[::-1], (184, 66, 88, 255))
        lips.poly(part + bez((523.4, 248), (517.4, 256), (511.4, 248)), (222, 108, 120, 255))
        lips.line(part, (104, 26, 44, 255), 1.4)
        lips.line([(515, 250.6), (519, 250.4)], (255, 208, 210, 255), 1.2)
        lips.stamp()

    # ---- 4. the hanging bling ---------------------------------------------------------
    bling = Layer((420, 190, 620, 380))
    left = bez((458, 219), (438, 262), (447, 318), 90)
    right = bez((574, 219), (596, 262), (586, 316), 90)
    chain(bling, left)
    chain(bling, right)
    # lipstick charm
    bling.ell(447, 320, 2.4, 2.4, fill=GOLD, line=INK)
    bling.poly([(443, 323), (451, 323), (451, 338), (443, 338)], GOLD, INK)
    bling.poly([(444.5, 316 + 22), (449.5, 338), (449.5, 344), (444.5, 344)], LIGHT, INK)
    bling.poly([(444.5, 344), (449.5, 344), (449.5, 349), (444.5, 353)], (232, 42, 118, 255), INK)
    bling.line([(445, 325), (445, 336)], LIGHT, 1.4)
    # star charm
    star(bling, 586, 327, 12, 5.4, GOLD, INK)
    star(bling, 586, 327, 4.6, 2.2, (244, 74, 150, 255), INK, width=0.5)
    for x in (458, 574):                                              # the hinge gems
        star(bling, x, 218, 7.5, 3.6, GOLD, INK)
        bling.ell(x, 218, 2.3, 2.3, fill=(244, 74, 150, 255), line=INK, width=0.5)
    bling.stamp()

    # ---- 5. sparkles that actually read -----------------------------------------------
    PINK = (233, 30, 122, 255)
    fx = Layer((360, -40, 670, 230))
    for x, y, s in ((398, 112, 25), (622, 64, 30), (645, 140, 15), (452, 2, 17),
                    (592, 12, 12), (436, 183, 22), (592, 196, 27), (376, 166, 11)):
        star(fx, x, y, s, s * 0.17, (255, 255, 255, 255), PINK, n=4, width=1.5)
        star(fx, x, y, s * 0.42, s * 0.1, (255, 214, 235, 255), None, n=4)
    for x, y, s in ((417, 138, 3.4), (408, 150, 2.2), (604, 40, 3.2), (636, 94, 2.4),
                    (474, -8, 2.6), (622, 170, 3), (388, 88, 2.4)):
        fx.ell(x, y, s, s, fill=(255, 255, 255, 255), line=PINK, width=1.2)
    fx.stamp()

    # ---- 8. her BlackBox ID on the blank card --------------------------------------
    if os.path.exists(R + 'jamie_blackbox_id.png'):
        card = Image.open(R + 'jamie_blackbox_id.png').convert('RGBA')
        card = card.resize((53 * K + 2, 75 * K), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1, 70, 2))
        img.paste(card, (457 * K - 1, (702 + TOP) * K), card)
        clip = a.crop((477, 694, 492, 713)).resize((15 * K, 19 * K), Image.LANCZOS)
        img.paste(clip, (477 * K, (694 + TOP) * K))

    img.save(R + name + '.png')
    print(name, img.size)
