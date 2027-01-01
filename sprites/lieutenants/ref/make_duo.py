"""Stand the two approved lieutenants side by side. Run from the repo root.

Order follows the look reference (Veion left). Maxium is the taller of the two.
"""
from PIL import Image, ImageChops

WHITE = (255, 255, 255)
MARGIN, GAP, VEION_SCALE = 40, 30, 0.92

def figure(path):
    """Crop to the drawing, with the near-white paper flattened to pure white."""
    im = Image.open(path).convert('RGB')
    paper = im.convert('L').point(lambda v: 255 if v >= 250 else 0)
    im.paste(WHITE, (0, 0), paper)
    return im.crop(ImageChops.invert(im).getbbox())

veion = figure('sprites/veion/ref/veion_base_APPROVED.png')
veion = veion.resize((round(veion.width * VEION_SCALE), round(veion.height * VEION_SCALE)), Image.LANCZOS)
maxium = figure('sprites/maxium/ref/maxium_base_APPROVED.png')

def edges(im, left):
    """Outermost drawn pixel in each row (None where the row is empty)."""
    ink = im.convert('L').point(lambda v: 255 if v < 235 else 0)
    out = []
    for y in range(im.height):
        box = ink.crop((0, y, im.width, y + 1)).getbbox()
        out.append(None if box is None else box[0] if left else box[2])
    return out

height = max(veion.height, maxium.height)
vy, my = height - veion.height, height - maxium.height       # feet on one line
right, left = edges(veion, False), edges(maxium, True)
# closest they can stand without anything touching
shift = max(right[y - vy] - left[y - my] for y in range(max(vy, my), height)
            if right[y - vy] is not None and left[y - my] is not None) + GAP

canvas = Image.new('RGB', (shift + maxium.width + 2 * MARGIN, height + 2 * MARGIN), WHITE)
for im, x, y in ((veion, 0, vy), (maxium, shift, my)):
    box = (x + MARGIN, y + MARGIN, x + MARGIN + im.width, y + MARGIN + im.height)
    canvas.paste(ImageChops.darker(canvas.crop(box), im), box[:2])
canvas.save('sprites/lieutenants/ref/lieutenants_duo.png')
print(canvas.size, veion.size, maxium.size, shift)
