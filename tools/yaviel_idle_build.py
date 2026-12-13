"""Yaviel idle - 16 frames, two sheets of 8 in one row each.

REGISTRATION IS ALMOST A NO-OP HERE, AND THAT IS THE POINT. The brief pinned
her centre line and her boot soles, and the generator held them: measured off
the raw sheets, figure height is 572 px in all eight cells of sheet 1 and 571
in sheet 2, and the sole row is 617 in all sixteen. So this anchors on the
BOOT BAND rather than correcting drift that is not there, and the offsets it
prints should all be within a pixel or two. If they are not, the sheets
changed and the rest of this file is wrong.

WHY THE BOOT BAND AND NOT THE INK BBOX. She carries a rifle and a sword
crossed on her back with all four ends clear of her body, so the ink bbox is
mostly weapon. CAST_PROPORTIONS.md is explicit that cell size is an input to
the renderer and not a measure of a character, so her BODY is measured the way
Vergil's axe forced: rows carrying at least 22% of the widest row's mass.

TIMING. The clip is a jam and a correction, so it is not evenly paced. The two
frames where the scrap shoulder has seized and she has not yet reacted are the
longest in the loop at 320 ms - the stillness is the beat - while the twitch,
the strike and the impact run at 70-90 ms. Everything is a multiple of 10 ms so
the GIF and the WebP report identical totals.
"""
from PIL import Image
import numpy as np

REF = "/home/user/Lites/sprites/yaviel/ref/"
OUT = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/yaviel"

# RETIMED TWICE, AND THE SECOND PASS FOUND THE REAL FAULT. The first cut ran
# 2800 ms and read as hurried. Slowing the whole thing to 4930 ms made it
# drag AND the jam still could not be seen, which ruled timing-in-general out
# and pointed at the distribution: the JAM ITSELF -- cell 4, where the
# shoulder seizes -- was the FASTEST beat in the clip at 130 ms, while the two
# cells of aftermath held 1040 ms between them. The event flashed past and
# then the clip sat still looking at the result. So this holds the seize at
# 380 ms and cuts the dead hold to 520, which makes the jam more visible and
# the clip shorter at the same time.
#
# THE SLAM HAPPENS TWICE WITH A 150 ms CATCH BETWEEN THEM, and nothing else
# is hurried to pay for it. Five passes of moving one number at a time found
# the shape. The gap: a third of a second was a stumble, one second stalled,
# two seconds killed it. The body: cutting the dead air to compensate for a
# long gap made the whole clip read as rushed. So the dead air comes back to
# 3600 ms of non-gap time and the gap becomes a beat you FEEL rather than
# watch -- just enough that the second strike reads as a second strike and
# not a double tap.
#
# The gap is bought entirely by holding a cell longer, not by drawing
# anything: ORDER replays cells 7 and 8 -- the raise and the impact, sparks
# and all -- before cell 9 lets the shoulder seat. Eighteen frames from
# sixteen unique cells, so the atlas does not grow at all; bb_atlas stores a
# repeated cell once and points at it twice.
#        home set twitch JAM held dim  rai HIT  CATCH HIT  seat down home set blade claw flick home
ORDER   = [  0,  1,   2,   3,  4,  5,   6,  7,     6,  7,   8,   9,  10, 11,  12,  13,  14,  15]
DUR     = [260,260, 140, 380,260,260, 110,200,   150,200, 170, 120, 240,260, 200, 130, 150, 260]
CELL    = ["home","settle","finger twitch","JAM: shoulder seizes","held","held + optic dim",
           "raise","IMPACT","seats","hand down","home","settle","blade rewrites",
           "claw re-seats","optic flicker","home (loop)"]
BEATS   = [CELL[i] for i in ORDER]
BEATS[8] = "CATCH - fist still up, it did not take"


def key(rgb):
    """Flood-free white key: alpha from how far a pixel is off pure white."""
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    a = np.maximum(np.clip((251.0 - mn) / 8.0, 0, 1), np.clip((mx - mn - 4.0) / 6.0, 0, 1))
    out = np.zeros(rgb.shape[:2] + (4,), np.float32)
    safe = np.maximum(a, 1e-3)[..., None]
    out[..., :3] = np.clip((rgb - 255.0 * (1.0 - a[..., None])) / safe, 0, 255)
    out[..., 3] = a * 255.0
    return out


# CUT AT THE QUIETEST COLUMN NEAR EACH BOUNDARY, not on the even split. The
# effects pass put orbiting shards out past the figure on both sides, so the
# even boundary now lands on 2-30 ink pixels and would slice a shard in half
# and hand the other half to the neighbouring cell. Searching +/-22 px finds a
# column with 0-9 ink within 1-6 px of the even line every time. This is the
# same lesson the Error sheets taught: hunting for a blank RUN fails, but the
# quietest single column near the expected boundary is reliable.
cells = []
for name in ["idle_sheet_1", "idle_sheet_2"]:
    A = np.asarray(Image.open(REF + name + ".webp").convert("RGB")).astype(np.float32)
    H, W, _ = A.shape
    col = (A.sum(axis=2) < 700).sum(axis=0)
    cuts = [0]
    for b in range(1, 8):
        x = int(round(b * W / 8))
        lo, hi = max(0, x - 22), min(W, x + 23)
        cuts.append(lo + int(np.argmin(col[lo:hi])))
    cuts.append(W)
    print(f"{name} cuts: " + " ".join(f"{c}({col[min(c, W-1)]})" for c in cuts))
    for i in range(8):
        cells.append(key(A[:, cuts[i]:cuts[i + 1]]))
assert len(cells) == 16

# The slices are now slightly different widths, so seat each in a common
# canvas before anything measures them. Residual offset is what the boot
# registration below exists to remove.
CW = max(c.shape[1] for c in cells) + 24
tmp = []
for c in cells:
    pad = np.zeros((c.shape[0], CW, 4), np.float32)
    pad[:, 12:12 + c.shape[1]] = c
    tmp.append(pad)
cells = tmp

figs = []
for rgba in cells:
    ink = rgba[..., 3] > 40
    ys, xs = np.nonzero(ink)
    top, feet = ys.min(), ys.max()
    band = feet - int(0.05 * (feet - top))          # boot band only
    by, bx = np.nonzero(ink[band:feet + 1])
    # BODY height, not ink height: rows carrying >=22% of the widest row's mass
    per = ink.sum(axis=1)
    thick = np.nonzero(per >= 0.22 * per.max())[0]
    figs.append(dict(rgba=rgba, feet=feet, cx=bx.mean(), ink_h=feet - top + 1,
                     body_top=thick.min(), body_bot=thick.max(),
                     body_h=thick.max() - thick.min() + 1))

print("per-frame, as drawn:")
print("  ink height  " + " ".join(f"{f['ink_h']:4d}" for f in figs))
print("  body height " + " ".join(f"{f['body_h']:4d}" for f in figs))
print("  sole row    " + " ".join(f"{f['feet']:4d}" for f in figs))
print("  boot cx     " + " ".join(f"{f['cx']:6.1f}" for f in figs))

tgt_x = float(np.median([f["cx"] for f in figs]))
tgt_y = int(np.median([f["feet"] for f in figs]))
print(f"\nanchor: boot centroid x={tgt_x:.1f}, sole row y={tgt_y}")
print("  shift " + " ".join(f"{tgt_x - f['cx']:+.1f}/{tgt_y - f['feet']:+d}" for f in figs[:4]) + " ...")

H, W = cells[0].shape[:2]
PAD = 8
canvas = []
for f in figs:
    dx, dy = int(round(tgt_x - f["cx"])), int(round(tgt_y - f["feet"]))
    out = np.zeros((H, W, 4), np.float32)
    ys0, ys1 = max(0, dy), min(H, H + dy)
    xs0, xs1 = max(0, dx), min(W, W + dx)
    out[ys0:ys1, xs0:xs1] = f["rgba"][ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
    canvas.append(out)

# THE FREQUENCY RINGS, MADE FAINTER. The red rings came back too solid. They
# appear on only two of the sixteen cells, so they do not need a colour rule
# guessed at in advance: the other fourteen cells give a per-pixel MEDIAN of
# what is normally there, and anything that turned pink against that median is
# ring. Colour alone would not do -- her skin is a warm brown that sits in the
# same corner of the space -- so a pixel qualifies only if it is light, pink,
# AND pinker than its own median by a margin.
#
# Fading is then a pull back toward that median rather than an alpha change:
# where a ring crosses white it fades to white, and where it crosses her
# sleeve it fades to the sleeve, which is what a weaker overlay would do. An
# alpha reduction would have punched translucent holes in her arm instead.
RING_CELLS = [7, 12]          # impact, and the blade's rewrite
RING_KEEP  = 0.42             # how much of the ring survives

stack = np.stack([canvas[i] for i in range(16) if i not in RING_CELLS])
med = np.median(stack, axis=0)
for i in RING_CELLS:
    c = canvas[i]
    r, g, b = c[..., 0], c[..., 1], c[..., 2]
    mr, mg = med[..., 0], med[..., 1]
    pink = (r - g > 25) & (np.abs(g - c[..., 2]) < 32) & (r > 195) & (g > 110)
    gained = ((r - g) - (mr - mg)) > 15
    m = pink & gained
    print(f"  cell {i+1}: {int(m.sum())} ring px faded to {RING_KEEP:.0%}")
    for ch in range(4):
        c[..., ch] = np.where(m, med[..., ch] + (c[..., ch] - med[..., ch]) * RING_KEEP,
                              c[..., ch])

# THE OPTIC, BROUGHT BACK UP. Comparing this take against the earlier one
# frame by frame, the effects pass won on everything it was for -- the jam is
# 2.5x more visible, the impact throws 24 orange pixels against 2, and the
# shards carry 5x the movement -- but it LOST the eye. The earlier take lit
# the lens at 15-26 px a frame; this one manages 3-16 and is inconsistent
# about it. Her glowing optic is a signature, so it is restored here rather
# than by splicing frames: swapping any earlier-take frame in would make the
# orbiting shards vanish for that cell, which is a hard pop, and the two
# takes are 2% apart in figure height besides.
#
# Only a tight box around the eye is touched, not "anything yellow-green in
# the head": a gold shard drifts past her temple on one cell and a wider mask
# caught it. And the boost is skipped wherever the lens is already dark, so
# the two dim beats stay dark.
EYE = (108, 164, 148, 206)          # y0, y1, x0, x1 in cell coordinates
for idx, c in enumerate(canvas):
    y0, y1, x0, x1 = EYE
    box = c[y0:y1, x0:x1]
    r, g, b = box[..., 0], box[..., 1], box[..., 2]
    lens = (g - b > 45) & (g > 110) & (r < 215) & (box[..., 3] > 120)
    if lens.sum() < 6:              # dim beat: leave it dark
        continue
    box[..., 1] = np.where(lens, np.clip(g * 1.22 + 26, 0, 255), g)
    box[..., 0] = np.where(lens, np.clip(r * 1.10 + 12, 0, 255), r)
    box[..., 2] = np.where(lens, np.clip(b * 0.80, 0, 255), b)

# common crop over every frame, so the clip has one cell size
acc = np.zeros((H, W), bool)
for c in canvas:
    acc |= (c[..., 3] > 12)
ys, xs = np.nonzero(acc)
y0, y1 = max(0, ys.min() - PAD), min(H, ys.max() + 1 + PAD)
x0, x1 = max(0, xs.min() - PAD), min(W, xs.max() + 1 + PAD)
frames = [c[y0:y1, x0:x1] for c in canvas]
print(f"\ncrop -> {x1-x0} x {y1-y0}")

body = float(np.median([f["body_h"] for f in figs]))
print(f"median BODY height {body:.1f} px (ink median {np.median([f['ink_h'] for f in figs]):.0f})")

# joins, including the loop
def seam(a, b):
    ai, bi = a[..., 3] > 40, b[..., 3] > 40
    u = (ai | bi).sum()
    return 100.0 * (ai ^ bi).sum() / max(1, u)

play = [frames[i] for i in ORDER]
N = len(play)
j = [seam(play[i], play[(i + 1) % N]) for i in range(N)]
print("\njoins along the PLAYED order (silhouette %):")
for i in range(N):
    tag = "  <-- LOOP" if i == N - 1 else ""
    print(f"  {i+1:2d}->{(i+1)%N+1:2d}  {j[i]:5.2f}%  {BEATS[i]}{tag}")
print(f"  median {np.median(j):.2f}%   max {max(j):.2f}%   loop {j[-1]:.2f}% "
      f"({j[-1]/np.median(j):.2f}x median)")

import os
os.makedirs(OUT, exist_ok=True)
imgs = [Image.fromarray(np.uint8(np.clip(f, 0, 255)), "RGBA") for f in play]
imgs[0].save(OUT + "/idle.webp", save_all=True, append_images=imgs[1:],
             duration=DUR, loop=0, lossless=True, quality=100)
print(f"\nwrote {OUT}/idle.webp  {sum(DUR)} ms over {len(play)} frames "
      f"({len(set(ORDER))} unique cells)")
