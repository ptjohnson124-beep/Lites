"""Salasu: black veins on her other forearm, and a smirk.

Reads the hair paintover, writes salasu_base_APPROVED.png. Run from the repo root.
"""
import math
import random
from PIL import Image, ImageChops, ImageDraw, ImageFilter

im = Image.open('sprites/salasu/ref/salasu_hair_paintover.png').convert('RGB')
W, H = im.size
random.seed(7)

# ---- give the one straight-cut hair edge beside the outstretched arm a curve
def curve(img, fill, shape, width=0):
    m = Image.new('L', (W * 4, H * 4), 0)
    d = ImageDraw.Draw(m)
    pts = [(x * 4, y * 4) for x, y in shape]
    if width:
        d.line(pts, fill=255, width=width, joint='curve')
    else:
        d.polygon(pts, fill=255)
    img.paste(fill, (0, 0), m.resize((W, H), Image.LANCZOS))

edge = [(229, 518), (224.5, 527), (221, 538), (219.5, 549), (219.5, 555)]
curve(im, (255, 255, 255), [(209, 522)] + edge[1:4] + [(218, 552), (209, 552)])
curve(im, (36, 31, 40), edge + [(227, 547), (234, 532), (238, 520)])
curve(im, (16, 12, 20), edge, width=7)

# ---- veins: only on bare skin of the raised forearm
area = Image.new('L', (W, H), 0)
ImageDraw.Draw(area).polygon([(596, 486), (640, 488), (705, 515), (726, 528), (732, 566), (722, 582),
                              (690, 574), (648, 546), (612, 515)], fill=255)
skin = Image.new('L', (W, H), 0)
skin.putdata([255 if p[0] > 165 and 14 < p[0] - p[2] < 80 and p[1] > 135 else 0 for p in im.getdata()])
skin = ImageChops.multiply(skin, area).filter(ImageFilter.MinFilter(3))

S = 4
ink = Image.new('L', (W * S, H * S), 0)
draw = ImageDraw.Draw(ink)

def jag(points, wob):
    out = [points[0]]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 4))
        nx, ny = y0 - y1, x1 - x0
        d = math.hypot(nx, ny) or 1
        for i in range(1, n + 1):
            k = random.uniform(-wob, wob) if i < n else 0
            out.append((x0 + (x1 - x0) * i / n + nx / d * k, y0 + (y1 - y0) * i / n + ny / d * k))
    return out

def vein(points, w0, w1, wob=1.3, twigs=0.3, depth=0):
    path = jag(points, wob)
    for i, (a, b) in enumerate(zip(path, path[1:])):
        w = w0 + (w1 - w0) * i / len(path)
        draw.line([(a[0] * S, a[1] * S), (b[0] * S, b[1] * S)], fill=255, width=max(2, round(w * S)))
        r = w * S / 2
        draw.ellipse((b[0] * S - r, b[1] * S - r, b[0] * S + r, b[1] * S + r), fill=255)
        if depth < 2 and random.random() < twigs:
            ang = math.atan2(b[1] - a[1], b[0] - a[0]) + random.choice((-1, 1)) * random.uniform(0.5, 1.1)
            n = random.uniform(5, 11) / (depth + 1)
            mid = (b[0] + math.cos(ang) * n * 0.55, b[1] + math.sin(ang) * n * 0.55)
            end = (b[0] + math.cos(ang + 0.3) * n, b[1] + math.sin(ang + 0.3) * n)
            vein([b, mid, end], w * 0.75, 0.5, 0.8, twigs * 0.6, depth + 1)

# underside, elbow to wrist
vein([(722, 560), (705, 566), (686, 556), (668, 545), (650, 533), (633, 521), (617, 506), (606, 495)],
     1.7, 0.8, twigs=0.42)
vein([(712, 576), (696, 566), (678, 560), (662, 547), (645, 541), (630, 527), (620, 514)],
     1.2, 0.6, twigs=0.3)
# round the elbow
vein([(725, 557), (716, 545), (719, 533), (708, 524)], 1.6, 0.7, twigs=0.5)
vein([(722, 560), (708, 551), (703, 538), (692, 530)], 1.3, 0.6, twigs=0.35)
# the strip of skin between the glove's two bands
vein([(704, 528), (688, 522), (672, 513), (655, 506), (640, 497), (628, 492)], 1.1, 0.6, 0.9, 0.25)

ink = ink.resize((W, H), Image.LANCZOS)
ink = ImageChops.multiply(ink, skin)
im.paste((52, 34, 48), (0, 0), ink)

# ---- smirk: pull one corner of the mouth up and out, and tilt the other brow down
def warp(img, box, handles, k=5):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    big = img.crop(box).resize((w * k, h * k), Image.BICUBIC)
    src = big.load()
    out = big.copy()
    dst = out.load()
    for j in range(h * k):
        for i in range(w * k):
            x, y = x0 + i / k, y0 + j / k
            dx = dy = 0.0
            for hx, hy, mx, my, sig in handles:
                g = math.exp(-((x - hx - mx) ** 2 + (y - hy - my) ** 2) / (2 * sig * sig))
                dx += mx * g
                dy += my * g
            if abs(dx) < 0.02 and abs(dy) < 0.02:
                continue
            u = min(max(i - dx * k, 0), w * k - 1.001)
            v = min(max(j - dy * k, 0), h * k - 1.001)
            a, b = int(u), int(v)
            fu, fv = u - a, v - b
            dst[i, j] = tuple(round((src[a, b][c] * (1 - fu) + src[a + 1, b][c] * fu) * (1 - fv)
                                    + (src[a, b + 1][c] * (1 - fu) + src[a + 1, b + 1][c] * fu) * fv)
                              for c in range(3))
    img.paste(out.resize((w, h), Image.LANCZOS), (x0, y0))

warp(im, (478, 190, 556, 238), [(534, 213, 3.0, -6.0, 6.0), (522, 213, 0.0, -1.5, 5.0),
                                 (496, 220, 0.0, 1.0, 4.5)])
warp(im, (464, 156, 510, 182), [(492, 170, 0.0, 2.4, 5.5)], k=5)

# the crease a smirk leaves at its raised corner
crease = Image.new('L', (W * S, H * S), 0)
d = ImageDraw.Draw(crease)
d.line([(x * S, y * S) for x, y in ((536.5, 202.5), (539.5, 205), (540.5, 208.5))],
       fill=255, width=4, joint='curve')
im.paste((120, 72, 72), (0, 0), crease.resize((W, H), Image.LANCZOS))

im.save('sprites/salasu/ref/salasu_base_APPROVED.png')
