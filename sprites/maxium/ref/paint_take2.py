"""Maxium take 2: sword sling from his belt, an eye in the mechanical palm, tie lettering.

Run from the repo root: python3 sprites/maxium/ref/paint_take2.py <fonts-dir>
(<fonts-dir> holds the unpacked @fontsource/oswald package.)
"""
import math
import sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

base = Image.open('sprites/maxium/ref/maxium_base_take2.png').convert('RGB')
design = Image.open('sprites/lieutenants/ref/maxium_blade_design.png').convert('RGB')
W, H = base.size
S = 4
out = base.copy()

LINE, LEATHER, SHEEN, STITCH = (12, 10, 12), (44, 37, 40), (84, 72, 76), (176, 36, 50)
SILVER, LIGHT, SHADE = (188, 190, 197), (236, 238, 243), (112, 114, 124)

def new():
    return Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))

def sc(pts):
    return [(x * S, y * S) for x, y in pts]

def stamp(layer, clip=None):
    small = layer.resize((W, H), Image.LANCZOS)
    alpha = small.getchannel('A')
    if clip:
        m = Image.new('L', (W * S, H * S), 255)
        ImageDraw.Draw(m).polygon(sc(clip), fill=0)
        alpha = ImageChops.multiply(alpha, m.resize((W, H), Image.LANCZOS))
    out.paste(small.convert('RGB'), (0, 0), alpha)

def curve(p0, p1, p2, n=60):
    return [tuple((1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c for a, b, c in zip(p0, p1, p2))
            for t in (i / n for i in range(n + 1))]

def offset(pts, d):
    res = []
    for i, (x, y) in enumerate(pts):
        ax, ay = pts[max(i - 1, 0)]
        bx, by = pts[min(i + 1, len(pts) - 1)]
        dx, dy = bx - ax, by - ay
        n = math.hypot(dx, dy)
        res.append((x - dy / n * d, y + dx / n * d))
    return res

def band(d, pts, half, fill):
    d.polygon(sc(offset(pts, half) + offset(pts, -half)[::-1]), fill=fill)

def strap(d, pts, half=7):
    band(d, pts, half + 2, LINE)
    band(d, pts, half, LEATHER)
    d.line(sc(offset(pts, half - 2.5)), fill=SHEEN, width=int(2 * S))
    for i in range(2, len(pts) - 2, 4):                     # crimson stitching
        d.line(sc([pts[i], pts[i + 2]]), fill=STITCH, width=int(1.6 * S))

def frame(cx, cy, angle, w, h):
    c, s = math.cos(angle), math.sin(angle)
    return [(cx + x * c - y * s, cy + x * s + y * c)
            for x, y in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]

def buckle(d, pts, t):
    i = int(t * (len(pts) - 1))
    (x, y), (x2, y2) = pts[i], pts[i + 1]
    a = math.atan2(y2 - y, x2 - x)
    d.polygon(sc(frame(x, y, a, 17, 22)), fill=LINE)
    d.polygon(sc(frame(x, y, a, 13, 18)), fill=SILVER)
    d.polygon(sc(frame(x, y, a, 7, 12)), fill=LEATHER)
    d.line(sc([(x - 7 * math.cos(a), y - 7 * math.sin(a)), (x + 6 * math.cos(a), y + 6 * math.sin(a))]),
           fill=LIGHT, width=int(2.4 * S))

def ring(d, x, y, r=8):
    for rad, col in ((r + 1.5, LINE), (r, SILVER), (r * .55, LINE), (r * .32, SHADE)):
        d.ellipse(sc([(x - rad, y - rad), (x + rad, y + rad)]), fill=col)

# 1. front strap: from the scabbard mouth up behind his arm to the belt
layer = new(); d = ImageDraw.Draw(layer)
front = curve((370, 637), (406, 628), (446, 590))
strap(d, front, 6)
ring(d, 370, 638, 7)
stamp(layer, clip=[(428, 540), (429, 600), (436, 645), (480, 660), (480, 540)])

# 2. rear strap: from under the jacket hem down to a clasp band near the tip
axis = math.radians(40.2)
layer = new(); d = ImageDraw.Draw(layer)
back = curve((712, 706), (745, 832), (757, 962))
strap(d, back)
buckle(d, back, 0.42)
cx, cy = 746, 978                                            # clasp on the scabbard
d.polygon(sc(frame(cx, cy, axis, 19, 35)), fill=LINE)
d.polygon(sc(frame(cx, cy, axis, 15, 31)), fill=SILVER)
d.polygon(sc(frame(cx - 3.5 * math.cos(axis), cy - 3.5 * math.sin(axis), axis, 4, 31)), fill=LIGHT)
d.polygon(sc(frame(cx + 4.5 * math.cos(axis), cy + 4.5 * math.sin(axis), axis, 2.4, 31)), fill=SHADE)
for g in (-1, 1.5):
    d.line(sc([(cx + g * math.cos(axis) + y * math.sin(axis), cy + g * math.sin(axis) - y * math.cos(axis))
               for y in (-15, 15)]), fill=SHADE, width=int(1 * S))
ring(d, 757.5, 963)
stamp(layer, clip=[(600, 600), (800, 600), (800, 712), (737, 712), (600, 726)])

# 3. an eye behind a shutter in the palm, taken from the pommel of his sword
R = 29
disc = Image.new('RGBA', (2 * R * S + 40, 2 * R * S + 40), (0, 0, 0, 0))
d = ImageDraw.Draw(disc)
mid = disc.width / 2

def circle(r, **kw):
    d.ellipse([mid - r * S, mid - r * S, mid + r * S, mid + r * S], **kw)

def polar(r, a):
    return (mid + r * S * math.cos(a), mid + r * S * math.sin(a))

circle(R + 2.2, fill=LINE)
for i in range(10):                                          # shutter leaves, lit from above
    a, step = i * math.pi / 5, math.pi / 5
    lit = .5 - .5 * math.sin(a + step)
    tone = tuple(round(u + (v - u) * lit) for u, v in zip(SHADE, LIGHT))
    leaf = [polar(R, a), polar(R, a + step / 2), polar(R, a + step),
            polar(25, a + step * 1.35), polar(21, a + step * 1.7), polar(23, a + step * .8)]
    d.polygon(leaf, fill=tone)
    d.line([polar(R, a), polar(23, a + step * .8), polar(21, a + step * 1.7)], fill=LINE, width=int(1.2 * S))
circle(22.5, fill=LINE)
for i in range(12):                                          # a deep socket
    k = i / 11
    circle(21 - 13 * k, fill=(round(26 + 74 * k), round(8 + 20 * k), round(12 + 26 * k)))
almond = [(11, 587), (25, 577), (40, 568), (57, 564), (75, 568), (90, 578), (102, 587),
          (88, 598), (72, 605), (57, 608), (40, 605), (24, 597)]
mask = Image.new('L', design.size, 0)
ImageDraw.Draw(mask).polygon(almond, fill=255)
eye = design.convert('RGBA'); eye.putalpha(mask)
eye = eye.crop((10, 562, 103, 610))
ew = 44 * S
eye = eye.resize((ew, round(ew * eye.height / eye.width)), Image.LANCZOS)
disc.alpha_composite(eye, (round(mid - eye.width / 2), round(mid - eye.height / 2)))
disc = disc.rotate(-15, Image.BICUBIC)
disc = disc.resize((disc.width // S, disc.height // S), Image.LANCZOS)
out.paste(disc, (834 - disc.width // 2, 196 - disc.height // 2), disc)

# 4. ANTI-ROVER down the tie, following its bend
font = ImageFont.truetype(sys.argv[1] + '/fontsource-oswald-6.0.2/package/files/'
                          'oswald-latin-600-normal.woff2', 14 * 8)
path = [(594.5, 297), (592, 314), (586.5, 329), (580, 348), (576.5, 368), (575, 390), (574.5, 412)]
lengths = [math.dist(a, b) for a, b in zip(path, path[1:])]

def at(s):
    for (a, b), n in zip(zip(path, path[1:]), lengths):
        if s <= n:
            break
        s -= n
    t = s / n
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))

name, gap = 'ANTI-ROVER', 1.1
widths = [font.getlength(ch) / 8 for ch in name]
s = (sum(lengths) - sum(widths) - gap * (len(name) - 1)) / 2
for ch, wide in zip(name, widths):
    (x, y), angle = at(s + wide / 2)
    glyph = Image.new('L', (26 * 8, 26 * 8), 0)
    ImageDraw.Draw(glyph).text((13 * 8, 13 * 8), ch, font=font, fill=255, anchor='mm')
    glyph = glyph.rotate(-angle, Image.BICUBIC).resize((26, 26), Image.LANCZOS)
    out.paste((202, 166, 66), (round(x) - 13, round(y) - 13), glyph)
    s += wide + gap

out.save('sprites/maxium/ref/maxium_take2_paintover.png')
