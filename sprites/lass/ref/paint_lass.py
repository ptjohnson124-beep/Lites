"""Lass: her take, plus what the sketch has and the take lost, painted.

Slit pupils under a heavier lid, a wider mouth with fangs, venom-thick drool,
a bat crowded with nails, and blood on it. Run from the repo root.
Coordinates are the take's own (1024x1536). Writes lass_painted.png at 2x.
"""
import math
import random
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

R = 'sprites/lass/ref/'
K, Q = 2, 8                                   # output scale, drawing scale
src = Image.open(R + 'lass_take1.png').convert('RGBA')
out = src.resize((src.width * K, src.height * K), Image.LANCZOS)
rng = random.Random(7)


class Layer:
    """A patch drawn large and laid down small."""

    def __init__(self, box):
        self.box = box
        self.size = ((box[2] - box[0]) * Q, (box[3] - box[1]) * Q)
        self.img = Image.new('RGBA', self.size, (0, 0, 0, 0))

    def pt(self, p):
        return ((p[0] - self.box[0]) * Q, (p[1] - self.box[1]) * Q)

    def mask(self, pts):
        m = Image.new('L', self.size, 0)
        ImageDraw.Draw(m).polygon([self.pt(p) for p in pts], fill=255)
        return m

    def put(self, sheet, clip=None):
        if clip is not None:
            sheet.putalpha(ImageChops.multiply(sheet.getchannel('A'), clip))
        self.img.alpha_composite(sheet)

    def poly(self, pts, fill, clip=None):
        s = Image.new('RGBA', self.size, (0, 0, 0, 0))
        ImageDraw.Draw(s).polygon([self.pt(p) for p in pts], fill=fill)
        self.put(s, clip)

    def oval(self, c, rx, ry, fill, clip=None):
        s = Image.new('RGBA', self.size, (0, 0, 0, 0))
        x, y = self.pt(c)
        ImageDraw.Draw(s).ellipse((x - rx * Q, y - ry * Q, x + rx * Q, y + ry * Q), fill=fill)
        self.put(s, clip)

    def line(self, pts, w, fill, clip=None, mid=None):
        """A stroke through pts; w is a width or a width for each end, and
        mid pinches (or swells) the middle of it."""
        w0, w1 = w if isinstance(w, tuple) else (w, w)
        s = Image.new('RGBA', self.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(s)
        n = len(pts) - 1
        for i in range(n):
            steps = max(2, int(math.dist(pts[i], pts[i + 1]) * Q / 1.5) + 1)
            for j in range(steps):
                t = j / (steps - 1)
                x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t
                y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t
                u = (i + t) / n
                if mid is None:
                    width = w0 + (w1 - w0) * u
                else:
                    width = mid + (w0 - mid) * (1 - u) ** 3 + (w1 - mid) * u ** 3
                r = width * Q / 2
                X, Y = self.pt((x, y))
                d.ellipse((X - r, Y - r, X + r, Y + r), fill=fill)
        self.put(s, clip)

    def paste_on(self, img):
        small = self.img.resize((self.size[0] * K // Q, self.size[1] * K // Q), Image.LANCZOS)
        img.alpha_composite(small, (self.box[0] * K, self.box[1] * K))


def bez(p0, p1, p2, n=14):
    return [tuple((1 - t) ** 2 * p0[i] + 2 * (1 - t) * t * p1[i] + t * t * p2[i] for i in (0, 1))
            for t in (k / (n - 1) for k in range(n))]


def closed(pts, n=8):
    """A smooth closed curve through pts."""
    out = []
    for i in range(len(pts)):
        a, b, c, d = (pts[(i + k - 1) % len(pts)] for k in range(4))
        for j in range(n):
            t = j / n
            out.append(tuple(0.5 * (2 * b[k] + (c[k] - a[k]) * t
                                    + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t
                                    + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3)
                             for k in (0, 1)))
    return out


LINE = (24, 18, 24, 255)

# ---- eyes: narrower, darker white, bright iris, slit pupil ---------------------
eyes = Layer((420, 150, 570, 190))
skin = src.getpixel((445, 154))[:3] + (255,)
for old, lid, iris in (
    ([(429.5, 163.6), (437, 161.6), (450, 161.6), (461, 163), (466.5, 166), (462, 170.5),
      (456, 174.5), (446, 175.5), (438, 174.8), (433.5, 171)],
     [(428, 163.8), (437, 165), (451, 165.2), (461, 165.8), (467, 167)], (450.5, 170)),
    ([(518, 167.8), (526, 165.8), (538, 166.2), (548, 167.6), (555.5, 170), (551, 175.5),
      (544, 179.6), (534, 179.4), (526, 176.8), (521, 172)],
     [(516.5, 168.4), (526, 169), (539, 169.6), (549, 170.2), (556.5, 171)], (535.5, 174.5))):
    m = eyes.mask(old)
    cx, cy = iris
    eyes.poly(old, (152, 146, 148, 255))
    eyes.oval((cx, cy), 8.2, 7.6, (74, 68, 74, 255), m)
    eyes.oval((cx, cy), 7.1, 6.6, (238, 238, 228, 255), m)
    eyes.oval((cx, cy), 2.6, 6.4, (188, 190, 172, 255), m)
    eyes.oval((cx, cy), 1.15, 5.8, (16, 12, 16, 255), m)
    eyes.oval((cx - 3.6, cy - 1.4), 1.1, 1.1, (255, 255, 255, 255), m)
    top = [p for p in lid]
    eyes.poly(top + [(top[-1][0], top[-1][1] - 7), (top[0][0], top[0][1] - 5)], skin,
              eyes.mask(old))
    eyes.line(lid, (2.2, 3.6), LINE)
    eyes.line([lid[-2], lid[-1], (lid[-1][0] + 5, lid[-1][1] - 0.6)], (3.2, 0.5), LINE)
    eyes.line([old[-1], old[-2], old[-3], old[-4], old[-5]], 1.2, (52, 42, 50, 255))
eyes.paste_on(out)

# ---- mouth: wider, fanged ------------------------------------------------------
mouth = Layer((450, 196, 530, 268))
M = [(465.5, 222.5), (470, 216.5), (477, 212), (488, 209.4), (499, 211.8), (507.5, 215.6),
     (512.5, 220), (510, 229), (504, 237), (495, 242.4), (483, 242.4), (474, 237.4),
     (468, 230.6)]
M = closed(M)
mm = mouth.mask(M)
mouth.poly(M, (26, 34, 78, 255))
mouth.oval((489, 226), 14, 9, (12, 14, 40, 255), mm)
mouth.line([(470, 219), (479, 214), (489, 212), (499, 214), (508, 219)], 4.5,
           (52, 70, 138, 255), mm)
IVORY, SHADE = (236, 232, 228, 255), (170, 164, 186, 255)
for x in (484.4, 489, 493.4):                                   # small upper teeth
    mouth.poly([(x - 1.8, 208), (x + 1.8, 208), (x, 215)], SHADE, mm)
for base_a, base_b, tip in (((473, 214.4), (481, 212), (475.4, 232.6)),   # fangs, upper
                            ((496, 211.6), (504.6, 214.8), (501.8, 233)),
                            ((469, 229.6), (475.6, 238.6), (470.6, 221.6)),  # lower
                            ((501.6, 239), (509, 229.6), (507, 220.6))):
    mid = ((base_a[0] + base_b[0]) / 2, (base_a[1] + base_b[1]) / 2)
    mouth.poly([base_a, base_b, tip], IVORY, mm)
    mouth.poly([mid, base_b, tip], SHADE, mm)
    mouth.line([base_a, tip, base_b], (0.9, 0.9), (40, 30, 54, 255), mm)
mouth.line(M + [M[0]], 1.9, LINE)
mouth.paste_on(out)

# the tongue goes back over the lower lip, exactly as drawn
T = [(478.6, 229.6), (484, 226), (491.5, 224.8), (499.5, 226.2), (506.4, 229.8), (503.6, 237),
     (499.6, 245), (496, 254), (494.4, 264), (460.5, 264), (464, 252), (468.6, 242),
     (473.4, 233.5)]
t = Layer((450, 220, 510, 266))
tm = t.mask(T).resize((60 * K, 46 * K), Image.LANCZOS)
piece = src.crop((450, 220, 510, 266)).resize((60 * K, 46 * K), Image.LANCZOS)
piece.putalpha(tm)
out.alpha_composite(piece, (450 * K, 220 * K))
edge = Layer((450, 196, 530, 268))
edge.line(bez((475.5, 233), (490, 220.5), (506.4, 229.8)), 1.3, (34, 16, 40, 255))
edge.paste_on(out)

# ---- drool, venom-tinted -------------------------------------------------------
wet = Layer((440, 200, 530, 520))
RIM, VENOM = (70, 52, 112, 150), (188, 184, 236, 190)


def strand(pts, w0, w1, thin, drop=0):
    wet.line(pts, (w0 + 1.1, w1 + 1.1), RIM, mid=thin + 1.0)
    wet.line(pts, (w0, w1), VENOM, mid=thin)
    if drop:
        x, y = pts[-1]
        bead = [(x, y - drop * 2.4), (x + drop * 0.75, y - drop * 0.4), (x + drop, y + drop * 0.6),
                (x, y + drop * 1.6), (x - drop, y + drop * 0.6), (x - drop * 0.75, y - drop * 0.4)]
        bead = closed(bead, 6)
        wet.poly(bead, VENOM)
        wet.line(bead + [bead[0]], 0.7, RIM)
        wet.oval((x - drop * 0.35, y + drop * 0.3), drop * 0.24, drop * 0.45, (255, 255, 255, 245))
    wet.line([(x - 0.3, y) for x, y in pts[1:-2]], 0.45, (255, 255, 255, 210))


strand(bez((475.4, 232), (474, 244), (481.6, 243)), 1.8, 1.4, 0.6)        # fang to tongue
strand(bez((501.8, 232.6), (500, 241), (497.4, 246)), 1.6, 1.2, 0.6)
strand(bez((467, 226), (462.5, 240), (463.6, 262)), 2.6, 1.0, 0.8, 2.3)   # left corner
strand(bez((510.6, 222), (512, 232), (509.6, 245)), 2.4, 0.9, 0.8, 1.9)   # right corner
strand(bez((466.6, 282), (462.4, 296), (463.4, 318)), 2.0, 0.6, 0.5, 2.0)  # off the tongue
strand(bez((469.4, 434), (468, 452), (469.4, 470)), 1.9, 0.6, 0.5, 2.6)   # off the tip
strand(bez((480.6, 213.5), (474.6, 227), (472.4, 232)), 1.5, 1.5, 0.35)   # jaw to jaw
strand(bez((497.4, 213.5), (505, 224), (504.6, 234)), 1.5, 1.5, 0.35)
strand(bez((473.6, 238), (470, 250), (471.2, 266)), 2.2, 0.8, 0.6, 1.8)   # over the lip
strand(bez((503.4, 236), (504.6, 247), (501.6, 256)), 2.0, 0.7, 0.6, 1.6)
wet.line(bez((467.4, 229), (468.4, 241), (475, 249)), (2.4, 0.6), (188, 184, 236, 120))  # chin
wet.line(bez((468.6, 232), (469.4, 240), (473, 245)), (0.7, 0.3), (255, 255, 255, 220))
for pts in (bez((480, 252), (473, 274), (471.4, 300)), bez((470.8, 312), (468.4, 332), (468.6, 356)),
            bez((492, 240), (488, 250), (486, 262))):
    wet.line(pts, (0.3, 0.3), (238, 230, 255, 190), mid=1.5)
wet.paste_on(out)

# ---- the bat -------------------------------------------------------------------
Z = [(243, 232), (228, 300), (212, 380), (198, 450), (182, 530), (168, 600), (150, 690),
     (132, 780), (118, 860), (103, 940), (88, 970), (78, 1050), (66, 1130), (55, 1200),
     (46, 1280), (50, 1310), (70, 1335), (110, 1348), (150, 1350), (190, 1335), (203, 1300),
     (208, 1220), (215, 1140), (222, 1060), (232, 990), (238, 960), (244, 880), (256, 780),
     (264, 700), (274, 600), (282, 520), (294, 420), (302, 330), (311, 240)]
BAT = [(x / 2 + 140, y / 2 + 840) for x, y in Z]

# blood soaks into the wood, so it takes the grain's light and dark
soak = Layer((150, 950, 300, 1520))
clip = soak.mask(BAT)


def splat(cx, cy, r, drips=0):
    p1, p2, p3 = (rng.uniform(0, math.tau) for _ in range(3))
    pts = []
    for i in range(48):
        a = i / 48 * math.tau
        k = r * (0.85 + 0.22 * math.sin(2 * a + p1) + 0.18 * math.sin(3 * a + p2)
                 + 0.12 * math.sin(7 * a + p3))
        pts.append((cx + math.cos(a) * k, cy + math.sin(a) * k * 1.15))
    white = (255, 255, 255, 255)
    soak.poly(pts, white, clip)
    for _ in range(int(r * 0.7) + 2):                          # flung off it
        a, d = rng.uniform(0, math.tau), rng.uniform(1.2, 2.4) * r
        far = (cx + math.cos(a) * d, cy + math.sin(a) * d)
        s = rng.uniform(0.8, 2.6)
        soak.line([(cx + math.cos(a) * d * 0.72, cy + math.sin(a) * d * 0.72), far], (0.3, s),
                  white, clip)
    for _ in range(drips):
        x = cx + rng.uniform(-0.5, 0.5) * r
        end = (x + rng.uniform(-3, 0), cy + rng.uniform(20, 46))
        soak.line([(x, cy), end], (4.6, 2.2), white, clip, mid=1.6)
        soak.oval(end, 1.9, 2.6, white, clip)


# the striking end is caked
cake = [(x, 1447 + 9 * math.sin(x / 7.3) + 6 * math.sin(x / 3.1 + 1)) for x in range(150, 263, 2)]
soak.poly(cake + [(262, 1520), (150, 1520)], (255, 255, 255, 255), clip)
for x, y0 in ((178, 1420), (214, 1412), (232, 1430)):       # running into the cake
    soak.line([(x - 2, y0), (x - 4, 1452)], (1.8, 5.5), (255, 255, 255, 255), clip)
for spec in ((196, 1420, 12, 2), (231, 1392, 9, 2), (206, 1352, 14, 3), (243, 1300, 7, 1),
             (204, 1268, 8, 2), (250, 1196, 10, 2), (226, 1142, 6, 1), (262, 1095, 5, 1),
             (238, 1060, 3.5, 0), (180, 1386, 7, 1)):
    splat(*spec)
cover = soak.img.getchannel('A').resize((150 * K, 570 * K), Image.LANCZOS)
patch = np.asarray(out.crop((150 * K, 950 * K, 300 * K, 1520 * K))).astype(float)
cov = np.asarray(cover).astype(float)[..., None] / 255
lum = patch[..., :3].mean(axis=2, keepdims=True)
blood = np.array([128, 16, 26]) * np.clip(lum / 150, 0.28, 1.25)
patch[..., :3] = patch[..., :3] * (1 - cov * 0.93) + blood * cov * 0.93
out.paste(Image.fromarray(patch.clip(0, 255).astype(np.uint8), 'RGBA'), (150 * K, 950 * K))
shine = Layer((150, 950, 300, 1520))
for x, y, r in ((194, 1416, 2.2), (204, 1346, 2.6), (229, 1389, 1.8), (248, 1192, 1.9),
                (178, 1470, 2.4), (212, 1455, 1.5)):
    shine.oval((x, y), r, r * 1.5, (255, 176, 176, 190), clip.copy())
shine.paste_on(out)

# nails
nails = Layer((130, 1040, 320, 1520))
STEEL, LIGHT = (70, 62, 66, 255), (184, 178, 180, 255)
RED = (126, 16, 26, 255)


def spike(b, angle, length, head=False, bloody=False, w=5.0):
    a = math.radians(angle)
    tip = (b[0] + math.cos(a) * length, b[1] + math.sin(a) * length)
    n = (-math.sin(a), math.cos(a))
    nails.oval(b, w * 0.62, w * 0.5, (28, 20, 24, 235))
    end = (w * 0.62, w * 0.62) if head else (w, 0.5)
    start = w * 0.62 if head else w
    nails.line([b, tip], (start + 2.0, end[1] + 2.0 if head else 1.6), LINE)
    nails.line([b, tip], (start, end[1] if head else 0.3), STEEL)
    off = (b[0] - n[0] * 0.9, b[1] - n[1] * 0.9)
    nails.line([off, ((off[0] + tip[0]) / 2, (off[1] + tip[1]) / 2)], (1.3, 0.5), LIGHT)
    if bloody:
        from_ = (b[0] + (tip[0] - b[0]) * 0.55, b[1] + (tip[1] - b[1]) * 0.55)
        nails.line([from_, tip], (start * 0.6, end[1] if head else 0.6), RED)
    if head:
        h0 = (tip[0] + n[0] * w * 0.85, tip[1] + n[1] * w * 0.85)
        h1 = (tip[0] - n[0] * w * 0.85, tip[1] - n[1] * w * 0.85)
        nails.line([h0, h1], 5.2, LINE)
        nails.line([h0, h1], 3.0, RED if bloody else STEEL)
        nails.oval((h1[0] + 0.5, h1[1] + 0.5), 0.8, 0.8, LIGHT)


# left flank: x on the wood's edge, then which way it points
for b, ang, ln, head, red in (
        ((231, 1142), 203, 24, False, False), ((211, 1252), 176, 26, False, True),
        ((199, 1296), 206, 25, True, False), ((192, 1346), 184, 27, False, False),
        ((183, 1398), 160, 24, False, True), ((177, 1431), 199, 28, False, True),
        ((171, 1466), 170, 23, True, True)):
    spike(b, ang, ln, head, red)
for b, ang, ln, head, red in (
        ((275, 1118), -22, 24, False, False), ((266, 1192), 6, 26, False, True),
        ((260, 1254), -27, 25, False, False), ((252, 1318), 14, 27, True, False),
        ((248, 1352), -14, 24, False, True), ((244, 1376), 27, 22, False, False),
        ((237, 1440), -8, 28, False, True), ((233, 1468), 24, 24, False, True)):
    spike(b, ang, ln, head, red)
# across the face of the wood, lying at all angles
for b, ang, ln, head, red in (
        ((262, 1132), 148, 17, False, False), ((240, 1184), 24, 18, True, False),
        ((236, 1240), 206, 19, False, True), ((250, 1218), 336, 16, True, False),
        ((222, 1292), 150, 18, False, False), ((208, 1362), 332, 19, False, True),
        ((232, 1388), 196, 18, True, False), ((200, 1416), 28, 18, False, True),
        ((228, 1446), 154, 20, False, True), ((196, 1470), 338, 18, True, True),
        ((222, 1484), 206, 17, False, True)):
    spike(b, ang, ln, head, red, w=4.4)
nails.paste_on(out)

out.convert('RGB').save(R + 'lass_painted.png')
print('wrote', R + 'lass_painted.png', out.size)
