"""Mika redo: her ID card, a crisp cheek barcode, and Chirp's one yellow eye.

Run from the repo root:  python3 sprites/mika/ref/redo_paint.py <fonts-dir>
Coordinates below are in the generated image's own pixels (1086x1448).
"""
import math
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

F = sys.argv[1]
OSW = F + '/fontsource-oswald-6.0.2/package/files/oswald-latin-600-normal.woff2'
MONO = F + '/fontsource-ibm-plex-mono-6.0.2/package/files/ibm-plex-mono-latin-600-normal.woff2'

src = Image.open('sprites/mika/ref/redo_take1.png').convert('RGB')
W, H = src.size

# ---- Chirp: the main lens goes yellow; the side ring goes grey, so it has one eye
S = 6
def ell(img, cx, cy, r, fill):
    m = Image.new('L', (W * S, H * S), 0)
    ImageDraw.Draw(m).ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=255)
    img.paste(fill, (0, 0), m.resize((W, H), Image.LANCZOS))

base = src.copy()
cone = [(x, y) for x in range(332, 362) for y in range(137, 166)
        if base.getpixel((x, y))[2] - base.getpixel((x, y))[0] > 45]
ell(base, 346.6, 150.8, 13.2, (52, 40, 22))
ell(base, 346.6, 150.8, 11.6, (196, 146, 18))
ell(base, 346.6, 150.3, 9.6, (246, 210, 42))
ell(base, 346.6, 150.3, 3.6, (122, 84, 8))
ell(base, 342.6, 146.2, 2.4, (255, 252, 214))
for x, y in cone:
    p = base.getpixel((x, y))
    base.putpixel((x, y), tuple(round(0.3 * p[i] + 0.7 * (112, 192, 226)[i]) for i in range(3)))
for x in range(268, 288):
    for y in range(158, 192):
        r, g, b = base.getpixel((x, y))
        if r > 110 and g > 100 and b < min(r, g) - 30:
            v = int(0.24 * r + 0.62 * g + 0.14 * b)
            base.putpixel((x, y), (int(v * .68), int(v * .72), int(v * .78)))

# ---- wipe the generated barcode off her cheek
old = [(558, 221), (590, 214), (594, 229), (588, 238), (566, 245), (561, 238)]
ring = [base.getpixel(p) for p in ((556, 232), (576, 247), (594, 222), (575, 217), (556, 222))]
skin = tuple(sorted(c[i] for c in ring)[2] for i in range(3))
m = Image.new('L', (W * 4, H * 4), 0)
ImageDraw.Draw(m).polygon([(x * 4, y * 4) for x, y in old], fill=255)
base.paste(skin, (0, 0), m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8)))

# ---- everything fine is painted at twice the size
K = 2
big = base.resize((W * K, H * K), Image.LANCZOS)
Q = 4                                            # supersample for the drawn pieces
def font(path, size):
    return ImageFont.truetype(path, int(size * Q))

def bars(d, x0, y0, w, h, pattern, fill):
    unit = w / sum(pattern)
    x = x0
    for i, n in enumerate(pattern):
        if i % 2 == 0:
            d.rectangle([x * Q, y0 * Q, (x + n * unit) * Q - 1, (y0 + h) * Q], fill=fill)
        x += n * unit

PATTERN = [1, 1, 1, 1, 2, 1, 1, 2, 3, 1, 1, 1, 2, 1, 1, 2, 1, 1, 3, 1, 1, 1, 1]

def paste_layer(layer, centre, angle=0):
    if angle:
        layer = layer.rotate(angle, Image.BICUBIC, expand=True)
    small = layer.resize((layer.width // Q, layer.height // Q), Image.LANCZOS)
    big.paste(small, (round(centre[0] * K - small.width / 2), round(centre[1] * K - small.height / 2)), small)

# cheek barcode: 62 x 42 in the doubled image, tilted with her head
bw, bh = 62, 44
tat = Image.new('RGBA', (bw * Q, bh * Q), (0, 0, 0, 0))
d = ImageDraw.Draw(tat)
ink = (38, 24, 30, 245)
bars(d, 1, 1, 60, 27, PATTERN, ink)
d.text((bw / 2 * Q, 36.5 * Q), '1 7 3 8 5', font=font(MONO, 12), fill=ink, anchor='mm')
paste_layer(tat, (575.6, 229.6), 11.5)

# ---- ID holder and card (a little larger than the blank one, so it reads)
cw, ch = 140, 208
card = Image.new('RGBA', (cw * Q, ch * Q), (0, 0, 0, 0))
d = ImageDraw.Draw(card)
def rr(box, r, **kw):
    if 'width' in kw:
        kw['width'] = int(kw['width'] * Q)
    d.rounded_rectangle([v * Q for v in box], r * Q, **kw)

rr((0, 0, 139, 207), 9, fill=(34, 30, 33, 255))
rr((3, 3, 136, 204), 7, fill=(160, 158, 162, 255))
rr((3, 3, 136, 18), 7, fill=(188, 186, 190, 255))
for x in (14, 126):
    d.ellipse([(x - 4) * Q, 8 * Q, (x + 4) * Q, 16 * Q], fill=(60, 56, 60, 255))
rr((54, 7, 86, 17), 4, fill=(48, 44, 48, 255))
rr((64, 0, 76, 14), 3, fill=(180, 178, 182, 255), outline=(34, 30, 33, 255), width=1.5)
rr((9, 23, 130, 199), 4, fill=(238, 240, 236, 255), outline=(40, 36, 40, 255), width=1.6)

# header
rr((11, 25, 128, 53), 3, fill=(31, 62, 38, 255))
d.polygon([(x * Q, y * Q) for x, y in ((15, 31), (20, 31), (23, 41), (26, 31), (31, 31), (25, 47), (21, 47))],
          fill=(120, 196, 60, 255))
d.text((80 * Q, 39 * Q), 'VELLUSAN', font=font(OSW, 20), fill=(248, 250, 244, 255), anchor='mm')
rr((11, 53, 128, 56), 0, fill=(110, 178, 44, 255))

# photo: her own face
photo = big.crop((488 * K, 118 * K, 604 * K, 262 * K)).resize((54 * Q, 67 * Q), Image.LANCZOS)
card.paste(photo, (43 * Q, 60 * Q))
rr((43, 60, 97, 127), 1, outline=(44, 40, 44, 255), width=1.5)

d.text((69.5 * Q, 140 * Q), 'MIKA', font=font(OSW, 23), fill=(24, 22, 26, 255), anchor='mm')
d.text((69.5 * Q, 160 * Q), 'SHUTTLE MANAGER', font=font(OSW, 13.2), fill=(31, 92, 40, 255), anchor='mm')
bars(d, 25, 171, 89, 15, PATTERN + [1, 2, 1, 1], (24, 22, 26, 255))
d.text((69.5 * Q, 192.5 * Q), 'ID 17385', font=font(MONO, 9.5), fill=(24, 22, 26, 255), anchor='mm')

# glare on the clear sleeve
glare = Image.new('RGBA', card.size, (0, 0, 0, 0))
ImageDraw.Draw(glare).polygon([(x * Q, y * Q) for x, y in ((92, 23), (112, 23), (52, 199), (32, 199))],
                              fill=(255, 255, 255, 34))
card = Image.alpha_composite(card, glare)

# a soft hard-edged shadow on the coat, then the card itself
cx, top = 537.2, 509.0
x0, y0 = round(cx * K - cw / 2), round(top * K)
shadow = card.resize((cw, ch), Image.LANCZOS).getchannel('A').point(lambda v: v * 90 // 255)
big.paste((30, 26, 30), (x0 + 6, y0 + 7), shadow)
small = card.resize((cw, ch), Image.LANCZOS)
big.paste(small, (x0, y0), small)

big.save('sprites/mika/ref/redo_painted.png')
