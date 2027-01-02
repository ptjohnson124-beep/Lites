"""Repaint John's three tubes from red, amber, blue to green, blue, violet.

Green, blue, violet "in that order, always" is his REAGENT BANDOLIER in the
tracker. The art came out red, amber, blue. This edits the accepted base and
both idle sheets in place; running it twice changes nothing, because each
mask only takes the colour it expects to find there.

    python3 tools/john_tubes.py
"""
from PIL import Image, ImageDraw
import numpy as np

REF = "sprites/john/ref/"
# new hue, then how far to push saturation and value: green, blue, violet
NEW = [(138, 0.92, 0.86), (215, 1.40, 0.90), (274, 1.10, 1.22)]
GATE = [lambda h: (h < 22) | (h > 325),                     # was red
        lambda h: (h >= 6) & (h < 60),                      # was amber
        lambda h: (h >= 190) & (h < 262)]                   # was blue
MINV = [0.42, 0.40, 0.22]
MINS = [0.38, 0.28, 0.30]

# glass outlines, without the caps
BASE = [[(506, 417), (527, 423), (515, 467), (511, 470), (501, 468), (497, 462)],
        [(534, 431), (554, 437), (542, 478), (537, 482), (527, 480), (524, 473)],
        [(560, 444), (580, 450), (567, 488), (562, 492), (552, 490), (549, 485)]]
# in the sheets the tubes sit at the same spot in every cell, give or take a
# pixel; these are cell coordinates where the blue tube's centre is (204, 159)
CELL = [[(185.2, 144.0), (192.2, 144.6), (188.4, 160.0), (181.6, 159.4)],
        [(194.4, 147.2), (201.6, 148.4), (196.8, 164.6), (190.2, 163.4)],
        [(203.0, 151.0), (210.2, 152.0), (206.2, 168.4), (199.6, 167.4)]]


def hsv(a):
    rgb = a / 255.0
    mx, mn = rgb.max(-1), rgb.min(-1)
    d = mx - mn
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    safe = np.where(d > 0, d, 1)
    h = np.where(mx == r, ((g - b) / safe) % 6,
                 np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4))
    return np.where(d > 0, h * 60, 0), d / np.maximum(mx, 1e-6), mx


def to_rgb(h, s, v):
    k = (np.array([5.0, 3.0, 1.0]) + h[:, None] / 60.0) % 6
    return 255.0 * v[:, None] * (1 - s[:, None] * np.clip(np.minimum(k, 4 - k), 0, 1))


def inside(shape, poly):
    k = 4
    m = Image.new("L", (shape[1] * k, shape[0] * k), 0)
    ImageDraw.Draw(m).polygon([(x * k, y * k) for x, y in poly], fill=255)
    return np.asarray(m.resize((shape[1], shape[0]), Image.BOX)) > 60


def grow(m):
    out = m.copy()
    out[1:] |= m[:-1]
    out[:-1] |= m[1:]
    out[:, 1:] |= out[:, :-1].copy()
    out[:, :-1] |= out[:, 1:].copy()
    return out


def repaint(a, polys):
    """a is an RGB float array, changed in place. Returns pixels changed."""
    h, s, v = hsv(a)
    total = 0
    for poly, (hue, ks, kv), gate, minv, mins in zip(polys, NEW, GATE, MINV, MINS):
        area = inside(a.shape, poly)
        core = area & gate(h) & (v > minv) & (s > mins)
        if not core.any():
            continue
        # take the dimmer anti-aliased rim too, or it stays the old colour
        m = core | (grow(grow(core)) & grow(area) & gate(h) & (v > 0.24) & (s > mins))
        drift = (h[m] - np.median(h[core]) + 180) % 360 - 180
        a[m] = to_rgb((hue + drift * 0.3) % 360, np.clip(s[m] * ks, 0, 1),
                      np.clip(v[m] * kv, 0, 1))
        total += int(m.sum())
    return total


def blue_centre(cell):
    h, s, v = hsv(cell)
    m = inside(cell.shape, [(196, 146), (214, 146), (214, 172), (196, 172)])
    m &= (h >= 190) & (h < 285) & (s > 0.35) & (v > 0.25)
    ys, xs = np.nonzero(m)
    return xs.mean(), ys.mean()


def main():
    p = REF + "ACCEPTED_john_base.png"
    a = np.asarray(Image.open(p).convert("RGB")).astype(float)
    print("base", repaint(a, BASE), "px")
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(p)
    for n in (1, 2):
        p = f"{REF}idle_sheet_{n}.png"
        a = np.asarray(Image.open(p).convert("RGB")).astype(float)
        ch, cw = a.shape[0] // 2, a.shape[1] // 4
        counts = []
        for r in range(2):
            for c in range(4):
                cell = a[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw]
                bx, by = blue_centre(cell)
                polys = [[(x + bx - 204, y + by - 159) for x, y in q] for q in CELL]
                counts.append(repaint(cell, polys))
        print(f"sheet {n}", counts)
        Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(p)


if __name__ == "__main__":
    main()
