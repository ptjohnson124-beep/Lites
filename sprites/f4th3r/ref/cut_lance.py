"""Cuts the beam-mode Lasa lance out of the user's sheet, turns the beam black
and stands it upright. The design is untouched. Run from the repo root."""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np

K = 3                                           # upscale of the 1200x600 sheet
src = Image.open('sprites/f4th3r/ref/lance_inspiration_sheet.jpg').convert('RGB')
big = src.resize((src.width*K, src.height*K), Image.LANCZOS)
# outlines picked on a 2x view of the sheet starting at x=230
to_big = lambda pts: [((x/2 + 230)*K, y/2*K) for x, y in pts]
def mask(poly):
    m = Image.new('L', big.size, 0); ImageDraw.Draw(m).polygon(to_big(poly), fill=255)
    return np.array(m) > 0
body = mask([(1045,20),(1120,20),(1120,60),(1060,120),(900,285),(830,370),(825,445),(790,470),
             (815,485),(760,545),(720,580),(760,620),(785,660),(755,700),(750,745),(690,745),
             (620,760),(560,830),(470,905),(370,995),(300,1005),(330,955),(300,920),(230,910),
             (180,925),(200,875),(250,830),(160,835),(185,770),(260,690),(340,600),(420,530),
             (440,430),(440,345),(480,340),(540,320),(560,335),(545,380),(580,400),(630,375),
             (690,325),(710,335),(700,370),(760,360),(820,300),(1000,110)])

a = np.array(big).astype(float)
alpha = np.clip((np.sqrt(((a - 210)**2).sum(axis=2)) - 12)/22, 0, 1) * body
blue = (a[..., 2] - a[..., 0] > 14) & (a[..., 1] > 90)
alpha[blue] = 0                                 # old beam out, redrawn below
weapon = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
weapon.putalpha(Image.fromarray((alpha*255).astype(np.uint8)))
turned = weapon.rotate(-135, resample=Image.BICUBIC, expand=True)
box = turned.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()
cut = turned.crop(box)
pad, top = 60, 280                              # top: room for the beam
out = Image.new('RGBA', (cut.width + pad*2, cut.height + top + pad), (255, 255, 255, 255))
out.paste(cut, (pad, top), cut)

# the black beam: a smooth taper from the emitter mouth, violet rim and glow
S = 3
prof = [(75, 422, 0), (180, 423, 11), (300, 424, 19), (450, 426, 29), (600, 427, 37),
        (800, 427, 43), (1000, 428, 48), (1180, 428, 50), (1262, 428, 40)]
fit = lambda y: 60 + (y - 75) * (top + 903 - 60) / (1262 - 75)
prof = [(fit(y), x, h) for y, x, h in prof]
poly = [((x - h)*S, y*S) for y, x, h in prof] + [((x + h)*S, y*S) for y, x, h in prof[::-1]]
m = Image.new('L', (out.width*S, out.height*S), 0)
ImageDraw.Draw(m).polygon(poly, fill=255)
m = m.resize(out.size, Image.LANCZOS)
glow = Image.new('RGBA', out.size, (140, 112, 200, 0))
glow.putalpha(m.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(11)).point(lambda v: int(v*.6)))
out.alpha_composite(glow)
out.paste((178, 158, 236, 255), mask=m)
out.paste((14, 10, 18, 255), mask=m.filter(ImageFilter.MinFilter(11)))
out.convert('RGB').save('sprites/f4th3r/ref/lance_black_beam.png')
print(out.size)
