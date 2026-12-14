"""Cole + Mira paired idle, v2 - the quiet loop.

v1 was a scene: fumble, point, aim, glitch, pat, high five. Rotating it so the
loop closed on the stance brought the join from 86 to 27.6, but the body of the
clip still ran a median step of 59 with a max of 102, which is transformation-
grade motion. An idle is cyclic rather than narrative.

v2 holds the pose. The pair never move their feet, hips or shoulders. One slow
shared breath carries the loop; the braid, coat hem, holo panels, halo, flame
and floating arm each complete a cycle inside the 16 frames. Three events sit
on top, two of them colour-only with the outline frozen - Cole's eyes syncing
violet to Mira's vial light on frame 7, and a one-frame signal flicker across
Mira on frame 13 - which is the Mika glint trick: a beat that costs nothing in
the step metric.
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

def drop_bleed(f, t=40, keep=400):
    ink = f[...,3] > t
    lab, n = ndimage.label(ink)
    if n <= 1: return 0
    sizes = ndimage.sum(ink, lab, range(1, n+1))
    main = int(np.argmax(sizes)) + 1
    removed = 0
    for k in range(1, n+1):
        if k == main or sizes[k-1] >= keep: continue
        m = lab == k
        if m[0].any() or m[-1].any() or m[:,0].any() or m[:,-1].any():
            f[m] = 0.0; removed += int(sizes[k-1])
    return removed

def cells(path, rows=2, cols=4):
    """Cut a sheet on its REAL cell boundaries, not an assumed even grid.

    Sheet 2 of this pair came back with its figures at a 408px pitch inside a
    1774px sheet, where an even quarter is 443. Splitting evenly walked the
    figure 35px further left in every cell across a row - which registration
    then reads as the character sliding, and "fixing" that would have shifted
    real content. So the columns with no ink are found and the cuts are made
    down the middle of them, falling back to the even split if the gaps are
    not clean."""
    a = np.array(Image.open(path).convert('RGB')).astype(np.float32)
    H, W = a.shape[:2]; ch = H//rows
    ink = a.min(axis=2) < 246
    col = ink.sum(axis=0)
    blank = col <= max(1, col.max()*0.01)
    runs, s = [], None
    for i, v in enumerate(blank):
        if v and s is None: s = i
        elif not v and s is not None:
            if i - s > 10: runs.append((s, i))
            s = None
    if s is not None and W - s > 10: runs.append((s, W))
    interior = [r for r in runs if r[0] > 0 and r[1] < W]
    if len(interior) == cols - 1:
        cuts = [0] + [ (r[0]+r[1])//2 for r in interior ] + [W]
        print(f'   {path.split("/")[-1]}: cut on content gaps at {cuts[1:-1]} '
              f'(even split would be {[round(W*k/cols) for k in range(1,cols)]})')
    else:
        cuts = [round(W*k/cols) for k in range(cols+1)]
        print(f'   {path.split("/")[-1]}: {len(interior)} gaps found, falling back to an even split')
    out = []
    for r in range(rows):
        for c in range(cols):
            out.append(hybrid_key(a[r*ch:(r+1)*ch, cuts[c]:cuts[c+1]]))
    return out

def boots(f, band=26, lum=95, t=100):
    """Ground line from the darkest mass at the bottom of the cell."""
    ink = f[...,3] > t
    bot = int(np.nonzero(ink.any(axis=1))[0].max())
    m = ink & (f[...,:3].mean(axis=2) < lum)
    m[:max(0,bot-band)] = False
    if m.sum() < 40:
        ys, xs = np.nonzero(ink); return float(xs.mean()), bot
    ys, xs = np.nonzero(m)
    return float(xs.mean()), int(ys.max())

def shift_y(f, dy):
    if dy == 0: return f.copy()
    o = np.zeros_like(f)
    if dy > 0: o[dy:] = f[:-dy]
    else: o[:dy] = f[-dy:]
    return o


def brit_height(f):
    """Brit's own drawn height. She is the only figure with dark pixels - the
    echo is pale cyan - so her dark mass finds her columns, and the ink in
    those columns is her."""
    a = f[...,3] > 120
    m = a & (f[...,:3].mean(axis=2) < 95)
    if m.sum() < 300: return None
    ys, xs = np.nonzero(m)
    col = a[:, xs.min():xs.max()+1]
    yy = np.nonzero(col.any(axis=1))[0]
    return int(yy.max() - yy.min() + 1)

def rescale(f, s):
    im = Image.fromarray(np.clip(f,0,255).astype(np.uint8), 'RGBA')
    im = im.resize((max(1,round(f.shape[1]*s)), max(1,round(f.shape[0]*s))), Image.LANCZOS)
    return np.asarray(im).astype(np.float32)

_A = cells('sprites/brit/ref/SRC_A_s1.webp')
_B = cells('sprites/brit/ref/SRC_A_s2.webp')

# The two sheets came back at different canvas sizes - 1536x1024 and 1448x1086 -
# and Brit is drawn 444px tall in the first and 484px in the second. Played
# straight she grows 9% the moment the clip crosses the sheet join. Her own
# height is the thing to match, not the cell or the pair's bbox, because the
# echo is a second full figure that is present in some cells and not others.
_ha = float(np.median([h for h in (brit_height(f) for f in _A) if h]))
_hb = float(np.median([h for h in (brit_height(f) for f in _B) if h]))
_s = _ha / _hb
print(f'Brit is {_ha:.0f}px on sheet 1 and {_hb:.0f}px on sheet 2 -> scaling sheet 2 by {_s:.4f}')
_B = [rescale(f, _s) for f in _B]
F = _A + _B
# Gap-cut cells are not all the same width, so pad each to the widest before
# anything else - everything downstream assumes one canvas size.
_W = max(f.shape[1] for f in F); _H = max(f.shape[0] for f in F)
F = [np.pad(f, ((0, _H-f.shape[0]), (0, _W-f.shape[1]), (0,0))) for f in F]
print(f'cells padded to {_W}x{_H}')

for i, f in enumerate(F, 1):
    r = drop_bleed(f)
    if r: print(f'  f{i}: dropped {r}px of cross-cell bleed')

print('ground line before registration:', [boots(f)[1] for f in F])
# Brit must hold still while the echo arrives and leaves. She is the only
# thing in the cell with DARK pixels - the echo is pale cyan throughout and
# her boots are white - so her black hoodie and shorts are an anchor the echo
# cannot pollute, which a bbox or a ground-line measure would not be.
def brit_dark(f, t=120, lum=95):
    a = f[...,3] > t
    m = a & (f[...,:3].mean(axis=2) < lum)
    if m.sum() < 300: return None
    ys, xs = np.nonzero(m)
    return xs.mean(), ys.max(), int(m.sum())

TARGET_Y = 411
_d = [brit_dark(f) for f in F]
assert all(x is not None for x in _d), 'no dark mass found in some cell'
TARGET_X = float(np.median([d[0] for d in _d]))
def shift_x(f, dx):
    if dx == 0: return f
    o = np.zeros_like(f)
    if dx > 0: o[:, dx:] = f[:, :-dx]
    else: o[:, :dx] = f[:, -dx:]
    return o
print('Brit dark cx:', [round(d[0],1) for d in _d])
_b = [boots(f) for f in F]
F = [shift_x(shift_y(f, TARGET_Y - b[1]), int(round(TARGET_X - d[0])))
     for f, b, d in zip(F, _b, _d)]

# The play order REPEATS the two gesture cells. The echo's motion is cyclic by
# construction - level, tilt, level, tilt - so playing cells 3 and 4 twice
# reads as it doing the gesture twice, at a natural pace, and costs no new
# art. Holding those two cells longer instead would have made the dance last
# the same time while looking laboured, which is not what "longer" meant.
# Repeats are free downstream too: bb_atlas stores unique cells once and the
# manifest is a list of indices.
ORDER = [1, 2, 3, 4, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
BEATS = ['HOME, alone','echo arrives','gesture','tilt','gesture','tilt',
         'laughing','FULL LAUGH','PHONE SLIPS','the scramble','THE CATCH',
         'echo gets its phone','echo films her','she realises','THUMBS DOWN',
         'echo dissolving','nearly empty','~frame 1']
# The phone slip was 110ms and went by before you saw it - now 220. The thumbs
# down was 380 and is now 620, the longest frame in the clip by a distance,
# because it is the punchline and it should sit there.
# Two different fixes for two different problems. The DANCE is motion, so it
# gets repeated cells (above) - holding a gesture looks laboured. The ECHO
# FILMING HER is stillness: it holds the camera steady and she is caught in
# it, so that beat gets long HOLDS instead. Repeating those cells would
# re-play her noticing after she had already noticed.
DUR   = [ 300, 120, 200, 200, 200, 200, 260, 300, 220, 200, 300, 200, 460, 440, 620, 150, 160, 320]
assert len(ORDER) == len(DUR) == len(BEATS) and all(d % 10 == 0 for d in DUR)
F = [F[i-1] for i in ORDER]

def step(a, b):
    aa, ba = a[...,3]/255.0, b[...,3]/255.0
    mx = np.maximum(aa, ba); mn = np.minimum(aa, ba); den = mx.sum()
    return ((np.abs(aa-ba)*255.0*mx).sum()/den,
            (np.abs(a[...,:3]-b[...,:3]).mean(axis=2)*mn*mx).sum()/den)

print(f'\n{"#":>3} {"beat":<16} {"ms":>5} {"sil":>7} {"int":>7}')
sils = []
N=len(F)
for i in range(N):
    j = (i+1) % N
    s, it = step(F[i], F[j]); sils.append(s)
    tag = '  <-- LOOP JOIN' if i == N-1 else ('  <-- sheet join' if i == 7 else '')
    print(f'{i+1:3d} {BEATS[i]:<16} {DUR[i]:5d} {s:7.2f} {it:7.2f}{tag}')
a = np.array(sils)
print(f'\nmedian {np.median(a):.2f}  max {a.max():.2f}  CoV {a.std()/a.mean():.2f}  total {sum(DUR)} ms')

def bb(f, t=40):
    ink = f[...,3] > t
    ys = np.nonzero(ink.any(axis=1))[0]; xs = np.nonzero(ink.any(axis=0))[0]
    return xs.min(), xs.max(), ys.min(), ys.max()
# Padded above rather than cropped: cropping clamps at 3.7% because Cole's
# hair reaches the cell top, against the ~6.5% the rest of the cast carries.
B = np.array([bb(f) for f in F])
x0, x1, y0, y1 = B[:,0].min(), B[:,1].max(), B[:,2].min(), B[:,3].max()
PB, PS, TOPFRAC = 10, 12, 0.065
H, W = F[0].shape[:2]
cx0, cx1 = max(0, x0-PS), min(W-1, x1+PS)
cy1 = min(H-1, y1+PB)
gap = int(round(TOPFRAC*(cy1-y0+1)/(1.0-TOPFRAC)))
C = [np.concatenate([np.zeros((gap, cx1-cx0+1, 4), np.float32), f[y0:cy1+1, cx0:cx1+1]], axis=0) for f in F]
print(f'crop {C[0].shape[1]}x{C[0].shape[0]}  top gap {gap} ({100*gap/C[0].shape[0]:.1f}%)')

ims = [Image.fromarray(np.clip(f,0,255).astype(np.uint8), 'RGBA') for f in C]
ims[0].save('sprites/brit/brit_idle.webp', save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True, quality=100, method=4)
gif = [Image.alpha_composite(Image.new('RGBA', im.size, (255,255,255,255)), im).convert('P', palette=Image.ADAPTIVE, colors=255) for im in ims]
gif[0].save('sprites/brit/brit_idle.gif', save_all=True, append_images=gif[1:],
            duration=DUR, loop=0, disposal=2, optimize=True)
np.save('sprites/brit/frames.npy', np.stack(C))
print('wrote brit_idle.webp / .gif')
