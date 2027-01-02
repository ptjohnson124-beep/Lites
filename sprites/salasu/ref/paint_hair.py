"""Salasu: keep take 1 and lift only the long hair over from take 2.

The hair locks are traced by hand. Take 1's gear stays on top of them.
Run from the repo root.
"""
from PIL import Image, ImageChops, ImageDraw, ImageFilter

one = Image.open('sprites/salasu/ref/salasu_base_take1.png').convert('RGB')
two = Image.open('sprites/salasu/ref/salasu_base_take2.png').convert('RGB')
W, H = one.size

# take 2 sits a little higher below the chest; line it up row by row
aligned = Image.new('RGB', (W, H), (255, 255, 255))
for y in range(H):
    dy = 0 if y < 350 else -14 if y > 600 else round(-14 * (y - 350) / 250)
    if 0 <= y + dy < H:
        aligned.paste(two.crop((1, y + dy, W, y + dy + 1)), (0, y))

def mask(img, test):
    m = Image.new('L', (W, H), 0)
    m.putdata([255 if test(p) else 0 for p in img.getdata()])
    return m

def polys(*shapes):
    m = Image.new('L', (W, H), 0)
    for s in shapes:
        ImageDraw.Draw(m).polygon(s, fill=255)
    return m

lum = lambda p: (p[0] * 299 + p[1] * 587 + p[2] * 114) // 1000
AND = ImageChops.multiply
OR = ImageChops.lighter
NOT = ImageChops.invert

left = [(462, 140), (482, 200), (478, 280), (466, 340), (452, 380), (446, 450), (434, 540),
        (400, 630), (372, 690), (346, 740), (308, 780), (296, 815), (262, 850), (225, 830),
        (205, 780), (205, 690), (225, 640), (235, 600), (205, 570), (198, 500), (168, 550), (162, 470),
        (210, 440), (250, 415), (285, 375), (305, 330), (345, 305), (350, 250), (340, 195), (385, 190),
        (425, 185), (445, 150)]
right = [(556, 150), (602, 165), (645, 195), (650, 262), (628, 300), (650, 325), (695, 335),
         (705, 385), (735, 430), (760, 480), (778, 525), (765, 575), (722, 575), (698, 525),
         (682, 470), (662, 405), (638, 365), (600, 335), (570, 300), (574, 230)]
never = [[(466, 160), (566, 160), (566, 235), (540, 262), (500, 262), (466, 225)],   # face
         [(532, 355), (612, 355), (625, 505), (555, 505)]]                           # raised hand

dark = mask(aligned, lambda p: lum(p) < 100 and -22 < p[2] - p[0] < 30)
body = dark.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))
empty = mask(one, lambda p: min(p) > 244)
gear = mask(one, lambda p: lum(p) < 135 or max(p) - min(p) > 50)
gear = gear.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
gear = AND(gear, NOT(empty))                    # no white halo beside the cables

def silhouette(img):                            # everything not connected white
    m = mask(img, lambda p: min(p) > 205)
    for seed in ((0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)):
        if m.getpixel(seed) == 255:
            ImageDraw.floodfill(m, seed, 128)
    return m.point(lambda v: 0 if v == 128 else 255)

arm1 = AND(silhouette(one), polys([(0, 440), (300, 440), (350, 500), (330, 600), (0, 790)]))
arm2 = polys([(x - 1, y + 10) for x, y in ((196, 578), (230, 548), (305, 498), (344, 515),
                                          (343, 534), (312, 552), (268, 594), (200, 628))])
blocked = OR(OR(polys(*never), arm1), arm2.filter(ImageFilter.MaxFilter(7)))

hair = OR(body, AND(dark, empty))
hair = AND(hair, ImageChops.subtract(polys(left, right), blocked))
hair = AND(hair, NOT(gear))


# behind her right shoulder the hair falls over the back machine, and one lock
# crosses the sleeve; these are traced tightly, so take 1's gear does not block them
def up(*pts):                                   # take 2 points, in aligned space
    return [(x - 1, y + max(0, round(14 * (y - 350) / 250))) for x, y in pts]

behind = up((625, 320), (650, 326), (672, 340), (697, 358), (718, 388), (712, 420), (732, 432),
            (757, 444), (771, 466), (775, 488), (770, 512), (754, 528), (744, 532))
behind += [(752, 534), (747, 515), (744, 490), (734, 468), (716, 452), (700, 424), (684, 404),
           (676, 386), (664, 366), (650, 350), (624, 342)]
lock = up((612, 338), (636, 343), (654, 364), (666, 390), (671, 412), (664, 432), (650, 443),
          (633, 448), (646, 432), (653, 412), (647, 388), (636, 370), (621, 355), (603, 343))
extra = AND(polys(behind, lock), mask(aligned, lambda p: lum(p) < 112 and -22 < p[2] - p[0] < 30))
node = Image.new('L', (W, H), 0)
ImageDraw.Draw(node).ellipse((682, 390, 719, 428), fill=255)
hair = OR(hair, ImageChops.subtract(extra, node))

# trim slivers left over from take 2's coat and arm
trim = ImageDraw.Draw(hair)
trim.polygon([(220, 793), (250, 784), (250, 800), (227, 819), (215, 812)], fill=0)
trim.line([(293, 805), (309, 788)], fill=0, width=7)
trim.line([(254, 851), (265, 839)], fill=0, width=7)
trim.polygon([(196, 516), (222, 521), (222, 539), (196, 547)], fill=0)

# drop crumbs and stray hairlines
thick = hair.filter(ImageFilter.MinFilter(5)).load()
px, seen = hair.load(), set()
for x0 in range(W):
    for y0 in range(H):
        if not px[x0, y0] or (x0, y0) in seen:
            continue
        seen.add((x0, y0))
        stack, comp = [(x0, y0)], []
        while stack:
            x, y = stack.pop()
            comp.append((x, y))
            for q in ((x+1, y), (x-1, y), (x, y+1), (x, y-1), (x+1, y+1), (x-1, y-1), (x+1, y-1), (x-1, y+1)):
                if 0 <= q[0] < W and 0 <= q[1] < H and px[q] and q not in seen:
                    seen.add(q)
                    stack.append(q)
        if len(comp) < 180 or sum(1 for q in comp if thick[q]) < 25:
            for q in comp:
                px[q] = 0

lines = mask(one, lambda p: lum(p) < 90).filter(ImageFilter.MaxFilter(5))
one.paste(aligned, (0, 0), hair.filter(ImageFilter.GaussianBlur(0.6)))

# close the pale fringe left between the arm's outline and the hair behind it
pale = mask(one, lambda p: min(p) > 150 and max(p) - min(p) < 30)
fringe = AND(AND(hair.filter(ImageFilter.MaxFilter(5)), lines), AND(pale, polys(
    [(150, 470), (345, 470), (345, 640), (190, 760)])))
one.paste((34, 29, 38), (0, 0), fringe)
one.paste(one.filter(ImageFilter.MedianFilter(3)), (0, 0), fringe.filter(ImageFilter.MaxFilter(3)))
one.save('sprites/salasu/ref/salasu_hair_paintover.png')
