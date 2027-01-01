#!/usr/bin/env python3
"""Measure every cast member's DRAWN body height, the way the tracker draws it.

Ratio (cell_h / unit) is the number bb_atlas.py reports, and it misleads: a
cell is as tall as the TALLEST clip in it, so a character with weapon or
effect headroom scores a high ratio while drawing small. Maverick's cell is
93% full and Vergil's is 77%, so equal ratios would put them at very
different sizes. Heights must always be set from the measured body.

The feed draws at zoom = target/unit for a target common to the whole cast,
so drawn height is body_px_in_cell * target / unit. target cancels when
comparing characters, and the scale is fixed here by pinning Maverick to the
161.1 recorded in CAST_PROPORTIONS.md.

Body height is the median over the idle clip's frames rather than the max:
an idle breathes, and the max would read a character's height off the top of
their bounce.

WHAT IT USED TO MEASURE, AND WHY THAT WAS WRONG. The height was the full ink
bounding box of the cell -- everything in the picture, props included. That
counts whatever a character is carrying as part of them, and it counts it
UNEVENLY: Vergil's Engine Axe stands about 200 px above his hair and was
scored as his height, while Kevanna, who holds nothing above her head, got
nothing added. Every unit pinned off those numbers inflated whoever carried
the most, which is why he rendered a head taller than characters he should
stand level with.

WHY THERE IS NO CLEVER DETECTOR HERE. Three were tried and each failed on a
different character: thresholding on row width normalises against the axe
itself; tracking the figure's centre line up from the feet walks onto the
axe where the haft fuses to his torso for forty rows; taking the axis from
the lower body puts it in the gap between a figure's boots and stops the
climb at the ankles. That third attempt measured five characters as one
pixel tall. Telling a body from the thing it is holding is not reliably
automatable on this art.

So the number is HAND-READ, ONCE, PER CHARACTER, and stored as `body_top` in
the atlas manifest. `--rulers` prints the sheet to read it off. A character
with no override falls back to the old ink bbox, which is exactly as wrong
as before and no worse -- the listing marks those rows so it is obvious who
still needs doing.

    python3.13 tools/bb_drawn.py [name ...]
    python3.13 tools/bb_drawn.py --rulers [name ...]
"""
import json, sys, glob, os
import numpy as np
from PIL import Image

CAL_NAME, CAL_DRAWN = "maverick", 161.1

def cells_of(name):
    m = json.load(open(f"web/{name}_atlas.json"))
    sheet = np.asarray(Image.open(f"web/{name}_atlas.webp").convert("RGBA"))
    cw, ch = m["cell"]; cols = m["cols"]
    clip = m["clips"].get("idle") or m["clips"][sorted(m["clips"])[0]]
    out = []
    for ci in sorted(set(clip["frames"])):
        r, c = divmod(ci, cols)
        out.append(sheet[r*ch:(r+1)*ch, c*cw:(c+1)*cw])
    return m, out


def body_px(name):
    m, cells = cells_of(name)
    top = m.get("body_top")
    hs = []
    for cell in cells:
        ys, _ = np.nonzero(cell[..., 3] > 12)
        if not len(ys):
            continue
        hs.append(ys.max() - (int(top) if top is not None else ys.min()) + 1)
    if not hs:
        raise RuntimeError("no measurable frames")
    return float(np.median(hs)), m["unit"], m["cell"][1], top is not None


def rulers(names, out="sprites/body_top_rulers.png"):
    """One ruled cell per character, for reading `body_top` off by eye."""
    from PIL import ImageDraw, ImageFont
    try:
        F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 12)
    except Exception:
        F = ImageFont.load_default()
    panels = []
    for n in names:
        try:
            m, cells = cells_of(n)
        except Exception as e:
            print(f"{n}: {e}"); continue
        cw, ch = m["cell"]
        im = Image.fromarray(cells[0], "RGBA")
        S = max(1, int(420 / ch))
        im = im.resize((cw * S, ch * S), Image.NEAREST)
        bg = Image.new("RGBA", (cw * S + 50, ch * S), (18, 22, 30, 255))
        bg.alpha_composite(im, (50, 0))
        dr = ImageDraw.Draw(bg)
        for y in range(0, ch, 5):
            maj = (y % 20 == 0)
            dr.line([(42 if maj else 46, y * S), (cw * S + 50, y * S)],
                    fill=(126, 240, 255, 110) if maj else (90, 110, 130, 55), width=1)
            if maj:
                dr.text((2, y * S - 6), f"{y:3d}", font=F, fill=(170, 200, 220, 255))
        cur = m.get("body_top")
        if cur is not None:
            dr.line([(0, int(cur) * S), (cw * S + 50, int(cur) * S)], fill=(255, 190, 0, 255), width=2)
        dr.text((54, 4), f"{n.upper()}  body_top={cur}", font=F, fill=(255, 255, 255, 255))
        panels.append(np.asarray(bg.convert("RGB")))
    if not panels:
        return
    H = max(p.shape[0] for p in panels); W = sum(p.shape[1] for p in panels)
    canv = np.full((H, W, 3), 18, np.uint8); x = 0
    for p in panels:
        canv[:p.shape[0], x:x + p.shape[1]] = p; x += p.shape[1]
    Image.fromarray(canv).save(out)
    print(f"wrote {out}  -- read the crown of each head off the ruler and set "
          f"body_top in web/<name>_atlas.json (gold line = current value)")

argv = [a for a in sys.argv[1:] if a != "--rulers"]
if "--rulers" in sys.argv[1:]:
    rulers(argv or sorted(os.path.basename(p).replace("_atlas.json", "")
                          for p in glob.glob("web/*_atlas.json")))
    sys.exit(0)

names = argv or sorted(os.path.basename(p).replace("_atlas.json", "")
                               for p in glob.glob("web/*_atlas.json"))
rows = []
for n in names:
    try:
        b, u, ch, pinned = body_px(n)
    except Exception as e:
        print(f"{n}: {e}"); continue
    rows.append((n, b, u, ch, b/u, pinned))
cb, cu = next(((b, u) for n, b, u, *_ in rows if n == CAL_NAME), (None, None))
if cb is None:
    b, u, _, _ = body_px(CAL_NAME); cb, cu = b, u
K = CAL_DRAWN / (cb/cu)
print(f"{'character':14}{'body px':>9}{'unit':>8}{'cell h':>8}{'ratio':>8}{'DRAWN':>8}  src")
for n, b, u, ch, r, pinned in sorted(rows, key=lambda x: x[4]*K):
    print(f"{n:14}{b:>9.0f}{u:>8.1f}{ch:>8d}{ch/u:>8.3f}{r*K:>8.1f}  "
          f"{'pinned' if pinned else 'INK BBOX - prop-contaminated, needs body_top'}")
miss = [n for n, *_, p in rows if not p]
if miss:
    print(f"\n{len(miss)} of {len(rows)} characters still measured off the ink "
          f"bbox. Run --rulers to read their body_top.")
