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

    python3.13 tools/bb_drawn.py [name ...]
"""
import json, sys, glob, os
import numpy as np
from PIL import Image

CAL_NAME, CAL_DRAWN = "maverick", 161.1

def body_px(name):
    m = json.load(open(f"web/{name}_atlas.json"))
    sheet = np.asarray(Image.open(f"web/{name}_atlas.webp").convert("RGBA"))
    cw, ch = m["cell"]; cols = m["cols"]
    clip = m["clips"].get("idle") or m["clips"][sorted(m["clips"])[0]]
    hs = []
    for ci in sorted(set(clip["frames"])):
        r, c = divmod(ci, cols)
        cell = sheet[r*ch:(r+1)*ch, c*cw:(c+1)*cw]
        ys, _ = np.nonzero(cell[..., 3] > 12)
        if len(ys): hs.append(ys.max()-ys.min()+1)
    return float(np.median(hs)), m["unit"], ch

names = sys.argv[1:] or sorted(os.path.basename(p).replace("_atlas.json", "")
                               for p in glob.glob("web/*_atlas.json"))
rows = []
for n in names:
    try:
        b, u, ch = body_px(n)
    except Exception as e:
        print(f"{n}: {e}"); continue
    rows.append((n, b, u, ch, b/u))
cb, cu = next((b, u) for n, b, u, _, _ in rows if n == CAL_NAME) if \
    any(n == CAL_NAME for n, *_ in rows) else (None, None)
if cb is None:
    b, u, _ = body_px(CAL_NAME); cb, cu = b, u
K = CAL_DRAWN / (cb/cu)
print(f"{'character':14}{'body px':>9}{'unit':>8}{'cell h':>8}{'ratio':>8}{'DRAWN':>8}")
for n, b, u, ch, r in sorted(rows, key=lambda x: x[4]*K):
    print(f"{n:14}{b:>9.0f}{u:>8.1f}{ch:>8d}{ch/u:>8.3f}{r*K:>8.1f}")
