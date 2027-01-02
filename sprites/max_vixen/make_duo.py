"""Max and Vixen together: Vixen in front on the left, her elbow against his arm.

Blaster and keys stay on the outer sides. Run from the repo root.
"""
from collections import deque
import numpy as np
from PIL import Image, ImageFilter

SCALE = 0.93      # she stands shorter than him
MAX_X = 405       # how far right of her he stands

def cutout(path):
    rgb = np.asarray(Image.open(path).convert('RGB')).astype(int)
    low = rgb.min(axis=2)
    near = low >= 247
    H, W = near.shape
    seen = np.zeros_like(near)
    bg = np.zeros_like(near)
    for y0, x0 in zip(*np.nonzero(near)):
        if seen[y0, x0]:
            continue
        seen[y0, x0] = True
        q, pts, edge = deque([(y0, x0)]), [], False
        while q:
            y, x = q.popleft()
            pts.append((y, x))
            edge = edge or y in (0, H - 1) or x in (0, W - 1)
            for v, u in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= v < H and 0 <= u < W and near[v, u] and not seen[v, u]:
                    seen[v, u] = True
                    q.append((v, u))
        if edge or len(pts) >= 40:          # outside, or a gap between strands
            ys, xs = zip(*pts)
            bg[ys, xs] = True
    def grow(m):
        g = m.copy()
        g[1:] |= m[:-1]; g[:-1] |= m[1:]
        g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]
        return g
    # un-blend the anti-aliased rim from white, so no pale fringe shows over him
    near1 = grow(bg)
    rim = (near1 & ~bg) | (grow(near1) & ~bg & (low > 205))
    ref = np.asarray(Image.fromarray(low.astype(np.uint8)).filter(ImageFilter.MinFilter(5))).astype(float)
    a = np.clip((255 - low) / np.maximum(255 - ref, 60), 0, 1)
    clean = np.clip((rgb - 255 * (1 - a[..., None])) / np.maximum(a, 0.08)[..., None], 0, 255)
    rgb = np.where(rim[..., None], clean, rgb).astype(int)
    alpha = np.where(bg, 0, np.where(rim, a * 255, 255))
    out = Image.fromarray(np.dstack([rgb, alpha]).astype(np.uint8), 'RGBA')
    return out.crop(out.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()), \
        out.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()

her, hb = cutout('sprites/vixen/ref/vixen_take1.png')
him, mb = cutout('sprites/max/ref/max_take2.png')
her = her.convert('RGBa').resize((round(her.width * SCALE), round(her.height * SCALE)),
                                 Image.LANCZOS).convert('RGBA')

hx = round(hb[0] * SCALE)
mx = mb[0] + MAX_X
left = min(hx, mx) - 40
right = max(hx + her.width, mx + him.width) + 40
height = max(her.height, him.height) + 60
duo = Image.new('RGBA', (right - left, height), (255, 255, 255, 255))
ground = height - 30
duo.alpha_composite(him, (mx - left, ground - him.height))
duo.alpha_composite(her, (hx - left, ground - her.height))
duo.convert('RGB').save('sprites/max_vixen/max_vixen_duo.png')
print(duo.size)
