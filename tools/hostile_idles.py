"""The six generic hostile idles, built from one tool.

They go through the same pipeline as the cast but they are not cast members,
and two things about them needed handling that a person sprite never raises.

ANCHORING. Registration normally keys on something that does not change --
boots, dark clothing, a ground line. Half of these have no such feature. The
Choir Husk's entire lower body is tatters that are REDRAWN every frame by
design, so anything derived from its silhouette's bottom edge is noise; it is
anchored on the solid head disc at the origin of its ray burst instead. The
bloom Cantor has no feet at all, only a flat-based white column, so it anchors
on that column's bright mass. Each creature names its own anchor below.

PER-SHEET SCALE. The Error's two sheets came back 2172x724 and 1774x887, with
the figure drawn at a different size in each. That is the Brit failure exactly
-- two halves generated in separate sessions, matching nowhere -- so every
creature's sheet 2 is measured against its sheet 1 and rescaled before
registration, whether it needs it or not.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

def hybrid_key(rgb, thr=246, erode=2):
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    wa = np.maximum(np.clip((251.0-mn)/8.0,0,1), np.clip((mx-mn-4.0)/6.0,0,1))
    near = mn > thr
    lab, n = ndimage.label(near)
    border = set(lab[0].tolist())|set(lab[-1].tolist())|set(lab[:,0].tolist())|set(lab[:,-1].tolist())
    border.discard(0)
    bg = np.isin(lab, list(border)) if border else np.zeros_like(near)
    core = ndimage.binary_erosion(~bg, np.ones((3,3)), iterations=erode)
    out = np.zeros(rgb.shape[:2]+(4,), np.float32)
    safe = np.maximum(wa,1e-3)[...,None]
    soft = np.clip((rgb - 255.0*(1.0-wa[...,None]))/safe, 0, 255)
    out[...,:3] = np.where(core[...,None], rgb, soft)
    out[...,3]  = np.where(core, 255.0, wa*255.0)
    return out

def drop_bleed(f, t=40, keep=400, edge_bias=False):
    """Remove ink that belongs to the neighbouring cell.

    The size test alone is not enough for the Error, whose frequency field is
    a set of rings LARGER than its own cell: a neighbour's ring arc is far
    bigger than any sensible `keep`, and raising `keep` until it caught them
    would also have deleted the Error's own rings, which are separate
    components from its body too.

    What separates them is not size but POSITION. The figure's own ring is
    centred on the figure, so even when the cell clips it the remaining arc
    still straddles the middle. A neighbour's arc hugs one side. So with
    edge_bias the test becomes: touches a left or right edge, and its centre
    of mass sits outside the middle 60% of the cell.
    """
    ink = f[...,3] > t
    lab, n = ndimage.label(ink)
    if n <= 1: return 0
    sizes = ndimage.sum(ink, lab, range(1, n+1))
    main = int(np.argmax(sizes)) + 1
    W = f.shape[1]
    removed = 0
    for k in range(1, n+1):
        if k == main: continue
        m = lab == k
        touches_side = m[:,0].any() or m[:,-1].any()
        touches_any = touches_side or m[0].any() or m[-1].any()
        drop = touches_any and sizes[k-1] < keep
        if edge_bias and touches_side and not drop:
            cx = np.nonzero(m)[1].mean()
            if cx < W*0.2 or cx > W*0.8: drop = True
        if drop:
            f[m] = 0.0; removed += int(sizes[k-1])
    return removed

def cells(path, cols=8):
    """Cut a one-row sheet at the QUIETEST column near each boundary.

    The first version looked for runs of entirely blank columns and fell back
    to an even split when it could not find exactly cols-1 of them. It fell
    back constantly, and the fallback was usually right -- measured afterwards,
    every boundary on most of these sheets has literally zero ink at the even
    line. The detector was the problem, not the sheets.

    Searching a window around each even boundary for the column with the least
    ink handles both cases with one rule: on a clean sheet it finds a zero and
    cuts there, and on a sheet whose figures overlap -- the Error's sheet 2,
    whose halo rings run into each other, carrying 19 to 53 px of ink across
    four of its seven boundaries -- it finds the thinnest crossing available
    instead of blindly slicing a ring in half.
    """
    a = np.array(Image.open(path).convert('RGB')).astype(np.float32)
    H, W = a.shape[:2]
    col = (a.min(axis=2) < 246).sum(axis=0)
    win = int(W / cols * 0.18)
    cuts, carried = [0], []
    for c in range(1, cols):
        x = round(W * c / cols)
        lo, hi = max(cuts[-1] + 1, x - win), min(W - 1, x + win)
        j = lo + int(np.argmin(col[lo:hi])) if hi > lo else x
        cuts.append(j); carried.append(int(col[j]))
    cuts.append(W)
    out = [hybrid_key(a[:, cuts[c]:cuts[c+1]]) for c in range(cols)]
    w = max(f.shape[1] for f in out)
    out = [np.pad(f, ((0,0),(0,w-f.shape[1]),(0,0))) for f in out]
    bad = sum(1 for v in carried if v > 0)
    print(f'   {path.split("/")[-1]:<26} {W}x{H}  cuts carry {carried}'
          + (f'  ({bad} boundaries overlap)' if bad else '  (all clean)'))
    return out

# ---- anchors -------------------------------------------------------------
def anchor_feet(f, band=30, t=100):
    """Bottom band of ink: for anything that stands on the floor."""
    ink = f[...,3] > t
    ys = np.nonzero(ink.any(axis=1))[0]
    bot = int(ys.max())
    m = ink.copy(); m[:max(0, bot-band)] = False
    ys2, xs2 = np.nonzero(m)
    return float(xs2.mean()), float(bot)

def anchor_bright(f, t=100, lum=200):
    """Brightest mass: the bloom Cantor's white fluted column."""
    ink = (f[...,3] > t) & (f[...,:3].mean(axis=2) > lum)
    if ink.sum() < 200: return anchor_feet(f)
    ys, xs = np.nonzero(ink)
    return float(xs.mean()), float(ys.max())

def anchor_crown(f, band=46, t=140, lum=70):
    """The top of the solid dark mass: the Choir Husk.

    Its tatters are redrawn every frame by design, so nothing derived from the
    bottom of its silhouette can register it -- keyed on its feet it drifted
    189px. The first attempt here looked for the head as a separate dark BLOB
    in the upper third, which never matched: head, shoulders and tatters are
    one connected component whose centroid sits well below the upper third, so
    the search found nothing and silently fell back to the feet. Taking the
    topmost dark row and the centre of mass of the band just below it needs no
    component to be separate, and the crown of the head is the one part of
    this creature the brief holds still.
    """
    dark = (f[...,3] > t) & (f[...,:3].mean(axis=2) < lum)
    if dark.sum() < 200: return anchor_feet(f)
    rows = np.nonzero(dark.any(axis=1))[0]
    top = int(rows.min())
    m = dark.copy(); m[top+band:] = False
    ys, xs = np.nonzero(m)
    return float(xs.mean()), float(top)

ANCHORS = dict(feet=anchor_feet, bright=anchor_bright, crown=anchor_crown)

def shift(f, dx, dy):
    o = np.zeros_like(f)
    H, W = f.shape[:2]
    ys0, ys1 = max(0, dy), min(H, H+dy)
    xs0, xs1 = max(0, dx), min(W, W+dx)
    o[ys0:ys1, xs0:xs1] = f[ys0-dy:ys1-dy, xs0-dx:xs1-dx]
    return o

def figure_h(frames, t=60):
    hs = []
    for f in frames:
        ys = np.nonzero((f[...,3] > t).any(axis=1))[0]
        hs.append(ys.max() - ys.min() + 1)
    return float(np.median(hs))

def rescale(frames, s):
    out = []
    for f in frames:
        h, w = f.shape[:2]
        im = Image.fromarray(np.clip(f,0,255).astype(np.uint8), 'RGBA')
        im = im.resize((max(1,int(round(w*s))), max(1,int(round(h*s)))), Image.LANCZOS)
        out.append(np.asarray(im).astype(np.float32))
    return out

def step(a, b):
    aa, ba = a[...,3]/255.0, b[...,3]/255.0
    mx = np.maximum(aa, ba); mn = np.minimum(aa, ba); den = mx.sum()
    return ((np.abs(aa-ba)*255.0*mx).sum()/den,
            (np.abs(a[...,:3]-b[...,:3]).mean(axis=2)*mn*mx).sum()/den)

def build(key, anchor, pad_extra=0, edge_bias=False):
    s1 = f'sprites/hostiles/sheets/{key}_s1.png'
    s2 = f'sprites/hostiles/sheets/{key}_s2.png'
    A, B = cells(s1), cells(s2)
    for f in A + B: drop_bleed(f, edge_bias=edge_bias)
    h1, h2 = figure_h(A), figure_h(B)
    s = h1 / h2
    if abs(s - 1.0) > 0.01:
        B = rescale(B, s)
        print(f'   sheet 2 figure {h2:.0f} vs sheet 1 {h1:.0f} -> scaled by {s:.4f}')
    else:
        print(f'   sheet 2 figure {h2:.0f} vs sheet 1 {h1:.0f} -> no rescale needed')
    F = A + B
    H = max(f.shape[0] for f in F) + 2*pad_extra
    W = max(f.shape[1] for f in F) + 2*pad_extra
    P = []
    for f in F:
        o = np.zeros((H, W, 4), np.float32)
        o[:f.shape[0], :f.shape[1]] = f
        P.append(o)
    fn = ANCHORS[anchor]
    pts = [fn(f) for f in P]
    tx = float(np.median([p[0] for p in pts]))
    ty = float(np.median([p[1] for p in pts]))
    R = [shift(f, int(round(tx-p[0])), int(round(ty-p[1]))) for f, p in zip(P, pts)]
    drift_before = max(max(abs(p[0]-tx) for p in pts), max(abs(p[1]-ty) for p in pts))
    pts2 = [fn(f) for f in R]
    drift_after = max(max(abs(p[0]-tx) for p in pts2), max(abs(p[1]-ty) for p in pts2))
    print(f'   anchor "{anchor}" drift {drift_before:.1f}px -> {drift_after:.1f}px')
    return R


# ---- timing ---------------------------------------------------------------
# Each creature is paced to its OWN beat, because the thing that makes each
# one wrong is a different thing. The spire is a clock and gets a perfectly
# even 180ms, which no other clip in the project has -- evenness is its
# character. The hooked one is the opposite: its strain stages are quick, the
# cell where it gives is the quickest in the clip, and the slack cells after
# are the longest, because the dead time is what says it failed again. The
# husk holds its build for two or three cells and then changes, so its
# "nearly right" cells get 420ms to land before it is wrong again.
DURS = {
 'error':         [200,150,150,150,150,150,150,150, 200,150,150,150,150,150,150,150],
 'cantor_loom':   [220,200,200,180,180,200,200,220, 180,200,220,200,180,200,220,240],
 'cantor_bloom':  [260,220,240,220,260,220,240,220, 260,220,240,220,260,220,240,260],
 'cantor_spire':  [180]*16,
 'cantor_hooked': [300,160,160,160,220,120,300,320, 300,160,160,160,220,120,300,320],
 'choir_husk':    [240,200,200,240,200,200,420,240, 200,200,240,200,420,240,200,240],
}

def export(key, R, dur, outdir='sprites/hostiles'):
    """Crop to the union of ink, keep the cast's ~6.5% top gap, write both."""
    import os, json
    assert len(R) == len(dur) and all(d % 10 == 0 for d in dur)
    def bb(f, t=40):
        ink = f[...,3] > t
        ys = np.nonzero(ink.any(axis=1))[0]; xs = np.nonzero(ink.any(axis=0))[0]
        return xs.min(), xs.max(), ys.min(), ys.max()
    B = np.array([bb(f) for f in R])
    x0, x1, y0, y1 = B[:,0].min(), B[:,1].max(), B[:,2].min(), B[:,3].max()
    PB, PS, TOPFRAC = 10, 12, 0.065
    H, W = R[0].shape[:2]
    cx0, cx1 = max(0, x0-PS), min(W-1, x1+PS)
    cy1 = min(H-1, y1+PB)
    gap = int(round(TOPFRAC*(cy1-y0+1)/(1.0-TOPFRAC)))
    C = [np.concatenate([np.zeros((gap, cx1-cx0+1, 4), np.float32),
                         f[y0:cy1+1, cx0:cx1+1]], axis=0) for f in R]
    d = f'{outdir}/{key}'
    os.makedirs(d, exist_ok=True)
    ims = [Image.fromarray(np.clip(f,0,255).astype(np.uint8), 'RGBA') for f in C]
    ims[0].save(f'{d}/{key}_idle.webp', save_all=True, append_images=ims[1:],
                duration=dur, loop=0, lossless=True, quality=100, method=4)
    gif = [Image.alpha_composite(Image.new('RGBA', im.size, (255,255,255,255)), im)
           .convert('P', palette=Image.ADAPTIVE, colors=255) for im in ims]
    gif[0].save(f'{d}/{key}_idle.gif', save_all=True, append_images=gif[1:],
                duration=dur, loop=0, disposal=2, optimize=True)
    json.dump({"clips": {"idle": {"src": f"{key}_idle.webp"}}},
              open(f'{d}/pack_map.json','w'), indent=1)
    print(f'   {key}_idle  {C[0].shape[1]}x{C[0].shape[0]}  top gap {100*gap/C[0].shape[0]:.1f}%'
          f'  {sum(dur)} ms')
    return C


# ---- where the loop is cut -------------------------------------------------
# These clips are built from hard cuts, so the usual 25-45 silhouette band is
# the wrong test: a step of 50 is not a defect here, it is the brief. What
# matters is whether the JOIN is an outlier against the clip's own motion, and
# by that test the Error was the one real failure -- a join of 99 against a
# median of 50, equal to its largest step anywhere.
#
# Nothing about frame 1 is special in an idle that runs forever, so the fix is
# free: start the loop somewhere else. Every one of the six has a quieter cut
# available than the one it was generated with, and after rotating, all six
# join more quietly than their own median step.
#
#   error   99.04 -> 23.35     spire  56.19 -> 26.89     husk  38.42 -> 23.06
#   loom    21.51 -> 11.55     hooked 20.23 -> 11.77     bloom  7.69 ->  4.63
ROT = {'error': 9, 'cantor_loom': 1, 'cantor_bloom': 2,
       'cantor_spire': 2, 'cantor_hooked': 14, 'choir_husk': 9}

def rotate(frames, dur, r):
    """Rotate frames AND their durations together, so every drawing keeps the
    time it was given."""
    return frames[r:] + frames[:r], dur[r:] + dur[:r]
