"""Clips F4TH3R's BlackBox ID under his waist band. The card itself is rendered
by tools/blackbox_id.js. Run from the repo root."""
from PIL import Image, ImageDraw, ImageFilter

R = 'sprites/f4th3r/ref/'
SILVER, RED = (178,176,186), (236,38,46)
base = Image.open(R + 'f4th3r_base_take2.png').convert('RGB')
card = Image.open(R + 'f4th3r_blackbox_id.png').convert('RGBA')

# ---- on him: a short strap from the waist band, then the card -----------------
turned = card.rotate(-4, expand=True, resample=Image.BICUBIC)     # turn big, then shrink
small = turned.resize((round(turned.width*.125), round(turned.height*.125)), Image.LANCZOS)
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
