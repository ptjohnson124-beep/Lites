"""Adam's Engene Inc staff badge, drawn at 1080x1650."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

INK = (34, 30, 34)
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

def badge(face):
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
    face = face.resize((448,548), Image.LANCZOS)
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
