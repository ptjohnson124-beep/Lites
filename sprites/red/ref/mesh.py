"""Red: take 1b (broken hanging forearm) plus take 1a's sliced raised wrist.

The two are otherwise the same drawing. Run from the repo root.
"""
from PIL import Image, ImageDraw, ImageFilter

a = Image.open('sprites/red/ref/red_take1a.png').convert('RGB')
b = Image.open('sprites/red/ref/red_take1b.png').convert('RGB')
m = Image.new('L', b.size, 0)
ImageDraw.Draw(m).polygon([(580, 345), (672, 345), (715, 445), (715, 485), (595, 490)], fill=255)
b.paste(a, (0, 0), m.filter(ImageFilter.GaussianBlur(2)))
b.save('sprites/red/ref/red_mesh.png')
