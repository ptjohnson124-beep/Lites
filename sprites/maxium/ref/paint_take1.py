"""Preview for Maxium: lift the drone and case, and put his sword across his back.

Run from the repo root: python3 sprites/maxium/ref/paint_take1.py [base] [out]
"""
import math
import sys
from collections import deque
from PIL import Image, ImageChops, ImageDraw, ImageFilter

BASE = sys.argv[1] if len(sys.argv) > 1 else 'sprites/maxium/ref/maxium_base_take1.png'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'sprites/maxium/ref/maxium_blade_preview.png'
base = Image.open(BASE).convert('RGB')
design = Image.open('sprites/lieutenants/ref/maxium_blade_design.png').convert('RGB')
W, H = base.size

def white_regions(im, thr):
    """Connected near-white areas as (touches_border, pixel list)."""
    w, h = im.size
    px = im.load()
    seen = bytearray(w * h)
    for y0 in range(h):
        for x0 in range(w):
            if seen[y0 * w + x0] or min(px[x0, y0]) < thr:
                continue
            seen[y0 * w + x0] = 1
            q, comp, border = deque([(x0, y0)]), [], False
            while q:
                x, y = q.popleft()
                comp.append((x, y))
                if x in (0, w - 1) or y in (0, h - 1):
                    border = True
                for a, b in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                    if 0 <= a < w and 0 <= b < h and not seen[b * w + a] and min(px[a, b]) >= thr:
                        seen[b * w + a] = 1
                        q.append((a, b))
            yield border, comp

# lift the drone and its case to make room for the hilt
drone_box, case_box = (55, 150, 421, 268), (55, 362, 421, 630)
drone, case = base.crop(drone_box), base.crop(case_box)
clean = base.copy()
for box in (drone_box, case_box):
    clean.paste((254, 254, 254), box)
clean.paste(drone, (drone_box[0], drone_box[1] - 132))
clean.paste(case, (case_box[0], case_box[1] - 190))

# the crimson cord is lifted off the sheet so it can hang the right way up
z = lambda pts: [(560 + x / 4, 530 + y / 4) for x, y in pts]
outline = z([(383,103),(420,88),(640,88),(660,108),(625,175),(700,168),(795,188),(852,250),(856,335),
             (802,410),(720,428),(640,405),(592,385),(574,420),(584,560),(622,700),(682,840),(736,942),
             (724,978),(658,990),(600,882),(548,720),(516,600),(506,440),(472,560),(480,720),(494,850),
             (532,978),(470,1012),(434,1004),(408,880),(396,720),(416,540),(446,404),(340,432),
             (256,404),(222,325),(220,265),(256,216),(322,200),(428,226),(440,180),(420,140)])
caps = [z([(412,868),(496,852),(534,982),(442,1010)]), z([(598,858),(676,828),(734,945),(652,984)])]
inside = Image.new('L', design.size, 0)
ImageDraw.Draw(inside).polygon(outline, fill=255)
r, g, b = design.split()
red = ImageChops.subtract(r, ImageChops.add(g, g, 1.6)).point(lambda v: 255 if v > 14 else 0)
metal = Image.new('L', design.size, 0)
for cap in caps:
    ImageDraw.Draw(metal).polygon(cap, fill=255)
keep = ImageChops.lighter(ImageChops.multiply(red, inside), metal).filter(ImageFilter.MaxFilter(5))
bow = design.convert('RGBA')
bow.putalpha(ImageChops.multiply(keep, ImageChops.lighter(inside, metal)))

plain = design.copy()
plain.paste((255, 255, 255), (612, 540, 778, 800))
plain.paste(design.crop((800, 556, 966, 630)), (612, 556))

TOP = 470
sw = plain.crop((0, TOP, design.width, 800))
alpha = Image.new('L', sw.size, 255)
for border, comp in white_regions(sw, 200):
    cx = sum(p[0] for p in comp) / len(comp)
    if border:
        for p in comp:
            alpha.putpixel(p, 0)
sw = sw.convert('RGBA')
sw.putalpha(alpha.filter(ImageFilter.MinFilter(3)))

# across his back at the waist: flipped so the sights face the open side
S = 3
theta, scale = math.radians(40), 0.545
pommel = (112, 452)
ax, ay = 12, 585 - TOP
c, s = math.cos(theta), math.sin(theta)
k = scale * S
px0, py0 = pommel[0] * S, pommel[1] * S
coef = (c / k, s / k, ax - (c * px0 + s * py0) / k,
        s / k, -c / k, ay - (s * px0 - c * py0) / k)
layer = sw.convert('RGBa').transform((W * S, H * S), Image.AFFINE, coef, Image.BICUBIC)
layer = layer.resize((W, H), Image.LANCZOS).convert('RGBA')
lined = Image.new('RGBA', (W, H), (20, 17, 20, 0))
lined.putalpha(layer.getchannel('A').filter(ImageFilter.MaxFilter(3)))
lined.alpha_composite(layer)
layer = lined

# tie the cord back on, tassels hanging down
knot = (685, 605)                           # knot centre on the sheet
turn = bow.crop((knot[0] - 180, knot[1] - 180, knot[0] + 180, knot[1] + 180))
turn = turn.convert('RGBa').rotate(-18, Image.BICUBIC)
turn = turn.resize((round(360 * scale), round(360 * scale)), Image.LANCZOS).convert('RGBA')
along = (knot[0] - ax) * scale
at = (pommel[0] + along * c, pommel[1] + along * s)
layer.alpha_composite(turn, (round(at[0] - turn.width / 2), round(at[1] - turn.height / 2)))

bg = Image.new('L', (W, H), 0)
sealed = []
for border, comp in white_regions(clean, 228):
    if border:
        for p in comp:
            bg.putpixel(p, 255)
    elif len(comp) > 150:
        sealed.append(comp)
# sealed gaps the sword passes through (never the shirt or skin: checked by eye)
cover = layer.getchannel('A')
for comp in sealed:
    hit = sum(1 for p in comp if cover.getpixel(p) > 128)
    if hit:
        xs, ys = [p[0] for p in comp], [p[1] for p in comp]
        print('gap', len(comp), (min(xs), min(ys), max(xs), max(ys)), 'sword pixels', hit)
        for p in comp:
            bg.putpixel(p, 255)
bg = bg.filter(ImageFilter.MaxFilter(3))

on_white = Image.new('RGB', (W, H), (255, 255, 255))
on_white.paste(layer, (0, 0), layer)
Image.composite(ImageChops.multiply(on_white, clean), clean, bg).save(OUT)
