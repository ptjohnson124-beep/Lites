"""Veion take 4: put the user's blade design on him and letter his tie.

Run from the repo root: python3 sprites/veion/ref/paint_take4.py <fonts-dir>
(<fonts-dir> holds the unpacked @fontsource/oswald package.)
"""
import math
import sys
from collections import deque
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

base = Image.open('sprites/veion/ref/veion_base_take4.png').convert('RGB')
design = Image.open('sprites/lieutenants/ref/blade_design.png').convert('RGB')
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

# sheathed sword from the bottom half of the design sheet, with alpha
sw = design.crop((0, 420, design.width, 830))
alpha = Image.new('L', sw.size, 255)
for border, comp in white_regions(sw, 200):     # low enough to drop the pale rim
    xs = [p[0] for p in comp]
    ys = [p[1] + 420 for p in comp]
    cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
    # see-through holes: inside the ring sight, the guard rings and the cord bow
    hole = (len(comp) > 25 and (330 < cx < 425 or (600 < cx < 830 and cy > 560))
            and sum(min(sw.getpixel(p)) for p in comp) / len(comp) > 238)
    if border or hole:
        for p in comp:
            alpha.putpixel(p, 0)
sw = sw.convert('RGBA')
sw.putalpha(alpha.filter(ImageFilter.MinFilter(5)))      # shave the soft fringe

# place it: flipped across its own axis, handle in his fist, tip toward bottom left
S = 3
theta, scale = math.radians(131), 0.492
pommel = (779.6, 93.7)
ax, ay = 12, 606 - 420                     # pommel centre in the crop
c, s = math.cos(theta), math.sin(theta)
k = scale * S
# forward: q = P*S + k * [[c, s], [s, -c]] (p - a); the matrix is its own inverse
px0, py0 = pommel[0] * S, pommel[1] * S
coef = (c / k, s / k, ax - (c * px0 + s * py0) / k,
        s / k, -c / k, ay - (s * px0 - c * py0) / k)
layer = sw.convert('RGBa').transform((W * S, H * S), Image.AFFINE, coef, Image.BICUBIC)
layer = layer.resize((W, H), Image.LANCZOS).convert('RGBA')

# match his outline weight
edge = layer.getchannel('A').filter(ImageFilter.MaxFilter(3))
lined = Image.new('RGBA', (W, H), (20, 17, 20, 0))
lined.putalpha(edge)
lined.alpha_composite(layer)
layer = lined

# remove the old sword (painted to background white)
clean = base.copy()
d = ImageDraw.Draw(clean)
white = (254, 254, 254)
z = lambda pts: [(590 + x / 5, 60 + y / 5) for x, y in pts]
d.polygon([(753, 88), (758, 77), (772, 76), (788, 90), (787, 99), (753, 150), (731, 138), (727, 130)], fill=white)
d.polygon([(686, 184), (714, 206), (694, 232), (668, 214)], fill=white)                  # lower grip
d.polygon([(643, 205), (658, 201), (704, 233), (700, 246), (690, 247), (643, 218)], fill=white)  # guard
d.ellipse([643, 168, 680, 207], fill=white)                                              # old ring
d.polygon([(660, 220), (688, 236), (658, 278), (621, 278)], fill=white)                  # bare steel
# old scabbard end: traced to the outside of the sleeve outline
end = [(200, 700), (266.5, 700), (265, 710), (262.5, 728), (259.5, 745), (257, 760), (254.5, 775),
       (252.2, 787), (254, 792), (257, 794), (258.5, 800), (260, 815), (260, 825), (200, 825)]
mask = Image.new('L', (W * 4, H * 4), 0)
ImageDraw.Draw(mask).polygon([(x * 4, y * 4) for x, y in end], fill=255)
clean.paste(white, (0, 0), mask.resize((W, H), Image.LANCZOS))
d = ImageDraw.Draw(clean)

bg = Image.new('L', (W, H), 0)
for border, comp in white_regions(clean, 225):
    if border or len(comp) > 150:       # also the sealed gaps beside and under his arms
        for p in comp:
            bg.putpixel(p, 255)

bg = bg.filter(ImageFilter.MaxFilter(5))         # reach into the soft edge of his outline

# sword behind him: only where the background shows (multiply keeps soft outlines)
on_white = Image.new('RGB', (W, H), (255, 255, 255))
on_white.paste(layer, (0, 0), layer)
behind = ImageChops.multiply(on_white, clean)
out = Image.composite(behind, clean, bg)

# the grip runs in front of his palm and behind his fingers
grip = Image.new('L', (W, H), 0)
ImageDraw.Draw(grip).polygon([(786, 80), (800, 100), (708, 222), (680, 202)], fill=255)
front = ImageChops.multiply(grip, layer.getchannel('A'))
out.paste(layer.convert('RGB'), (0, 0), front)

S4 = 4
fingers = Image.new('L', (W * S4, H * S4), 0)
poly = z([(598,372),(635,352),(680,362),(712,392),(737,430),(735,462),(716,470),(726,495),
          (724,528),(698,542),(696,575),(686,598),(662,606),(655,640),(628,650),(640,668),
          (700,690),(760,700),(790,780),(700,775),(620,772),(560,735),(520,690),(485,610),
          (478,575),(490,548),(515,535),(508,505),(525,478),(552,468),(550,440),(570,415),(598,405)])
ImageDraw.Draw(fingers).polygon([(x * S4, y * S4) for x, y in poly], fill=255)
out.paste(base, (0, 0), fingers.resize((W, H), Image.LANCZOS))

# ANTI-ROVER woven down the tie in gold, reading top to bottom
font = ImageFont.truetype(sys.argv[1] + '/fontsource-oswald-6.0.2/package/files/'
                          'oswald-latin-600-normal.woff2', 17 * 8)
name, gap = 'ANTI-ROVER', 14
length = int(sum(font.getlength(ch) for ch in name)) + gap * (len(name) - 1)
word = Image.new('L', (length, 24 * 8), 0)
pen, x = ImageDraw.Draw(word), 0
for ch in name:
    pen.text((x, word.height / 2), ch, font=font, fill=255, anchor='lm')
    x += font.getlength(ch) + gap
word = word.rotate(-90, expand=True)
word = word.resize((word.width // 8, word.height // 8), Image.LANCZOS)
out.paste((196, 160, 62), (504 - word.width // 2, 496 - word.height // 2), word)

out.save('sprites/veion/ref/veion_take4_paintover.png')
