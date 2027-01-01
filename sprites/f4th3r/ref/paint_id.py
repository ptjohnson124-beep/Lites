"""F4TH3R's BlackBox ID: draws the card and clips it under his waist band.
Same card family as Merov's (red box mark, ledger barcode). Run from the repo
root."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

R = 'sprites/f4th3r/ref/'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
BODY, INK, SILVER, RED = (30,28,34), (8,6,10), (178,176,186), (236,38,46)
WHITE, GOLD, VIOLET = (238,236,242), (226,182,82), (170,138,246)
base = Image.open(R + 'f4th3r_base_take2.png').convert('RGB')
font = lambda n: ImageFont.truetype(BOLD, n)

card = Image.new('RGBA', (600, 800), (0,0,0,0))
d = ImageDraw.Draw(card)
edge = [(14,6),(520,6),(594,80),(594,766),(566,794),(34,794),(6,766),(6,14)]
d.polygon(edge, fill=BODY)
d.line(edge + edge[:2], fill=SILVER, width=13, joint='curve')
d.line([(30,30),(508,30),(570,92),(570,750),(550,770),(50,770),(30,750),(30,30)], fill=(96,30,40), width=4)
d.rounded_rectangle((230,34,370,62), radius=14, fill=INK, outline=SILVER, width=5)

# the black box mark and wordmark
top,lt,rt,mid,bl,br,bot = (100,78),(56,102),(144,102),(100,126),(56,154),(144,154),(100,180)
d.polygon([top,rt,br,bot,bl,lt], fill=(4,2,4))
for a, b in ((top,rt),(rt,br),(br,bot),(bot,bl),(bl,lt),(lt,top),(lt,mid),(rt,mid),(mid,bot)):
    d.line([a,b], fill=RED, width=8, joint='curve')
d.text((362,112), 'BLACKBOX', font=font(63), anchor='mm', fill=WHITE)
d.text((362,164), 'MERC  LEDGER', font=font(32), anchor='mm', fill=RED)
d.rectangle((44,196,556,204), fill=RED)

# photo, taken from his own sprite
face = base.crop((456,375,594,545)).resize((252,310), Image.LANCZOS)
card.paste(face, (46,222))
d.rectangle((46,222,298,532), outline=SILVER, width=7)
for x, y, sx, sy in ((36,212,1,1),(308,212,-1,1),(36,542,1,-1),(308,542,-1,-1)):
    d.line([(x+sx*40,y),(x,y),(x,y+sy*40)], fill=RED, width=7)

col = 440
d.text((col,244), 'CAIRN', font=font(52), anchor='mm', fill=WHITE)
d.text((col,300), 'RITTER', font=font(52), anchor='mm', fill=WHITE)
d.text((col,350), 'HOUSE KRANEIR', font=font(23), anchor='mm', fill=SILVER)
for i in range(5):                                          # five stars
    cx, cy = 344 + i*48, 398
    pts = [(cx + (22 if k % 2 == 0 else 9)*math.sin(k*math.pi/5),
            cy - (22 if k % 2 == 0 else 9)*math.cos(k*math.pi/5)) for k in range(10)]
    d.polygon(pts, fill=GOLD)
d.text((col,445), 'LEGENDARY', font=font(34), anchor='mm', fill=GOLD)
# House anchor beside the chip
d.ellipse((498,466,518,486), outline=SILVER, width=5)
d.line([(508,486),(508,534)], fill=SILVER, width=7)
d.line([(494,496),(522,496)], fill=SILVER, width=6)
d.arc((480,492,536,536), 10, 170, fill=SILVER, width=8)
d.rounded_rectangle((340,472,432,532), radius=10, fill=GOLD, outline=(120,90,30), width=4)
for x in (370,402):
    d.line([(x,474),(x,530)], fill=(120,90,30), width=4)
d.line([(342,502),(430,502)], fill=(120,90,30), width=4)

d.text((300,590), 'F4TH3R', font=font(108), anchor='mm', fill=WHITE)
wave = [(x, 652 + 15*math.sin(x/9)*math.exp(-((x-300)/120)**2)) for x in range(46,555,2)]
d.line(wave, fill=VIOLET, width=6, joint='curve')     # his tether's frequency
d.text((300,691), 'CN/KRA/RITTER/0013', font=font(38), anchor='mm', fill=SILVER)
x, k = 62, 0
widths = (1,2,1,1,3,1,2,1,1,2,1,3,1,2,2,1,1,3,1,2,1,1,2,1,3,1,1,2)
while x < 536:
    w = widths[k % len(widths)] * 6
    d.rectangle((x,720,min(x+w,538)-1,758), fill=WHITE)
    x += w + 6; k += 1
card.save(R + 'f4th3r_blackbox_id.png')

# ---- on him: a short strap from the waist band, then the card -----------------
turned = card.rotate(-4, expand=True, resample=Image.BICUBIC)     # turn big, then shrink
small = turned.resize((round(turned.width*.12), round(turned.height*.12)), Image.LANCZOS)
small = small.filter(ImageFilter.UnsharpMask(1, 60, 2))
S = 4
out = base.copy()
lay = Image.new('RGBA', (base.width*S, base.height*S), (0,0,0,0))
g = ImageDraw.Draw(lay)
s = lambda *p: [(x*S, y*S) for x, y in p]
g.polygon(s((416,860),(428,860),(429,892),(417,892)), fill=(20,18,24), outline=(5,4,6))
g.line(s((418,864),(419,890)), fill=(92,88,100), width=S)
g.ellipse(s((416,884),(430,896)), outline=SILVER, width=int(2.4*S))
out.paste(lay.resize(base.size, Image.LANCZOS), (0,0), lay.resize(base.size, Image.LANCZOS))
at = (424 - small.width//2, 890)
for colour, blur, alpha, off in (((0,0,0), 3, .6, (3,4)), (RED, 5, .45, (0,0))):
    m = Image.new('L', base.size, 0)
    m.paste(small.getchannel('A'), (at[0]+off[0], at[1]+off[1]), small.getchannel('A'))
    m = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v*alpha))
    out.paste(Image.new('RGB', base.size, colour), (0,0), m)
out.paste(small, at, small)
out.save(R + 'f4th3r_base_APPROVED.png')
