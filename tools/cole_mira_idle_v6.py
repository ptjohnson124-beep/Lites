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
    a = np.array(Image.open(path).convert('RGB')).astype(np.float32)
    H, W = a.shape[:2]; ch, cw = H//rows, W//cols
    return [hybrid_key(a[r*ch:(r+1)*ch, c*cw:(c+1)*cw]) for r in range(rows) for c in range(cols)]

def boots(f, band=26, lum=95, t=100):
    """Cole's boots - the dark mass at the bottom. Mira's boots are white."""
    ink = f[...,3] > t
    bot = np.nonzero(ink.any(axis=1))[0].max()
    m = ink & (f[...,:3].mean(axis=2) < lum)
    m[:bot-band] = False
    ys, xs = np.nonzero(m)
    return xs.mean(), ys.max(), int(m.sum())

def shift_y(f, dy):
    if dy == 0: return f.copy()
    out = np.zeros_like(f)
    if dy > 0: out[dy:] = f[:-dy]
    else: out[:dy] = f[-dy:]
    return out

F = cells('sprites/cole_mira/ref/SRC_v6_s1.webp') + cells('sprites/cole_mira/ref/SRC_v6_s2.webp')
for i, f in enumerate(F, 1):
    r = drop_bleed(f)
    if r: print(f'  f{i}: dropped {r}px of cross-cell bleed')

print('ground line before registration:', [boots(f)[1] for f in F])
# Cole must hold still while Mira moves around him. Registering on the pair's
# ground line alone lets the generator's recentring slide him inside the cell,
# because the pair's bounding box swings as she changes sides.
#
# The anchor is COLE'S BOOT SOLES. Mira's boots are white, so the bottom few
# rows of ink are his alone - a wider band picks up her dark leggings and a
# hue mask picks up her cyan panels and her glitch ghost, both of which were
# tried and both of which drift.
def cole_soles(f, t=120, band=10):
    a = f[...,3] > t
    bot = np.nonzero(a.any(axis=1))[0].max()
    m = a & (f[...,:3].mean(axis=2) < 90)
    m[:bot-band] = False
    if m.sum() < 80: return None
    ys, xs = np.nonzero(m)
    return xs.mean(), ys.max(), int(m.sum())

TARGET_Y = 411
_s = [cole_soles(f) for f in F]
assert all(s is not None for s in _s), 'soles not found in every cell'
TARGET_X = float(np.median([s[0] for s in _s]))
def shift_x(f, dx):
    if dx == 0: return f
    o = np.zeros_like(f)
    if dx > 0: o[:, dx:] = f[:, :-dx]
    else: o[:, :dx] = f[:, -dx:]
    return o
print('Cole sole cx:', [round(s[0],1) for s in _s])
F = [shift_x(shift_y(f, TARGET_Y - s[1]), int(round(TARGET_X - s[0])))
     for f, s in zip(F, _s)]

ORDER = [11,12,13,14,15,16,1,2,3,4,5,6,7,8,9,10]
BEATS = ['eyes violet','faces front','glitch out L','gone + ghost','back on R','~home',
         'HOME','settle','glitch out R','gone + ghost','Cole looks R','looking at nothing',
         'she arrives L','hold the joke','DOUBLE TAKE','found her']
DUR   = [ 280, 260, 130, 220, 130, 300, 300, 260, 130, 220, 200, 300, 130, 320, 110, 320]
assert len(ORDER) == len(DUR) == len(BEATS) == 16 and all(d % 10 == 0 for d in DUR)
F = [F[i-1] for i in ORDER]

def step(a, b):
    aa, ba = a[...,3]/255.0, b[...,3]/255.0
    mx = np.maximum(aa, ba); mn = np.minimum(aa, ba); den = mx.sum()
    return ((np.abs(aa-ba)*255.0*mx).sum()/den,
            (np.abs(a[...,:3]-b[...,:3]).mean(axis=2)*mn*mx).sum()/den)

print(f'\n{"#":>3} {"beat":<16} {"ms":>5} {"sil":>7} {"int":>7}')
sils = []
for i in range(16):
    j = (i+1) % 16
    s, it = step(F[i], F[j]); sils.append(s)
    tag = '  <-- LOOP JOIN' if i == 15 else ('  <-- sheet join' if i == 7 else '')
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
ims[0].save('sprites/cole_mira/cole_mira_idle_v6.webp', save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True, quality=100, method=4)
gif = [Image.alpha_composite(Image.new('RGBA', im.size, (255,255,255,255)), im).convert('P', palette=Image.ADAPTIVE, colors=255) for im in ims]
gif[0].save('sprites/cole_mira/cole_mira_idle_v6.gif', save_all=True, append_images=gif[1:],
            duration=DUR, loop=0, disposal=2, optimize=True)
np.save('sprites/cole_mira/frames_v6.npy', np.stack(C))
print('wrote cole_mira_idle.webp / .gif')
