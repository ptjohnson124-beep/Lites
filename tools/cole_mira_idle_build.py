"""Cole + Mira paired idle.

The generated sheets run fumble -> stance -> point -> aim -> glitch -> pat ->
high five -> recoil.  As drawn, the loop had to close on recoil -> fumble, the
single most violent step in the clip (silhouette delta 86).

The brief was "fumbling into a proper stance", which makes the stance the
destination, not the opening.  Rotating the sequence by four puts the loop
point on settle -> stance (delta 27.6) and leaves the causal chain intact:
the high five is still what knocks them into the fumble, and the fumble now
resolves back into the stance the loop starts from.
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
    """Remove components that touch a cell border and are not part of a figure."""
    ink = f[...,3] > t
    lab, n = ndimage.label(ink)
    if n <= 1: return 0
    sizes = ndimage.sum(ink, lab, range(1, n+1))
    main = int(np.argmax(sizes)) + 1
    removed = 0
    h, w = ink.shape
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

F = cells('sprites/cole_mira/SRC_s1.webp') + cells('sprites/cole_mira/SRC_s2.webp')
for i, f in enumerate(F, 1):
    r = drop_bleed(f)
    if r: print(f'  f{i}: dropped {r}px of cross-cell bleed')

# register y to a common ground line (the two sheets sit ~6.5px apart)
TARGET = 411
for i in range(len(F)):
    F[i] = shift_y(F[i], TARGET - boots(F[i])[1])

# ---- the rotation: start on the settled stance (drawn frame 5) ----
ORDER = [5,6,7,8,9,10,11,12,13,14,15,16,1,2,3,4]
BEATS = ['stance','stance+breath','point','track','AIM','glitch out','glitch in',
         'pat','release','turn + arm up','HIGH FIVE','recoil','fumble','fumble',
         'fumble low','settle']
DUR   = [ 320, 300, 260, 180, 340, 110, 130, 220, 220, 200, 260, 240, 230, 210, 210, 300]
assert len(ORDER) == len(DUR) == len(BEATS) == 16
assert all(d % 10 == 0 for d in DUR)
S = [F[i-1] for i in ORDER]

def step(a, b):
    aa, ba = a[...,3]/255.0, b[...,3]/255.0
    mx = np.maximum(aa, ba); mn = np.minimum(aa, ba); den = mx.sum()
    return ((np.abs(aa-ba)*255.0*mx).sum()/den,
            (np.abs(a[...,:3]-b[...,:3]).mean(axis=2)*mn*mx).sum()/den)

print(f'\n{"pos":>4} {"drawn":>6} {"beat":<16} {"ms":>5} {"sil":>7} {"int":>7}')
sils = []
for i in range(16):
    j = (i+1) % 16
    s, it = step(S[i], S[j]); sils.append(s)
    tag = '  <-- LOOP JOIN' if i == 15 else ('  <-- sheet join' if ORDER[i] == 8 else '')
    print(f'{i+1:4d} {ORDER[i]:6d} {BEATS[i]:<16} {DUR[i]:5d} {s:7.2f} {it:7.2f}{tag}')
a = np.array(sils)
print(f'\nmedian {np.median(a):.2f}  max {a.max():.2f}  CoV {a.std()/a.mean():.2f}  total {sum(DUR)} ms')

# ---- crop to a common box with margin, then export ----
def bb(f, t=40):
    ink = f[...,3] > t
    ys = np.nonzero(ink.any(axis=1))[0]; xs = np.nonzero(ink.any(axis=0))[0]
    return xs.min(), xs.max(), ys.min(), ys.max()
B = np.array([bb(f) for f in S])
x0, x1, y0, y1 = B[:,0].min(), B[:,1].max(), B[:,2].min(), B[:,3].max()
PT, PB, PS = 26, 12, 12
H, W = S[0].shape[:2]
cx0, cx1 = max(0, x0-PS), min(W-1, x1+PS)
cy0, cy1 = max(0, y0-PT), min(H-1, y1+PB)
C = [f[cy0:cy1+1, cx0:cx1+1] for f in S]
print(f'crop {cx1-cx0+1}x{cy1-cy0+1}  top gap {y0-cy0} ({100*(y0-cy0)/(cy1-cy0+1):.1f}%)')

ims = [Image.fromarray(np.clip(f,0,255).astype(np.uint8), 'RGBA') for f in C]
ims[0].save('sprites/cole_mira/cole_mira_idle.webp', save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True, quality=100, method=4)
gif = [Image.alpha_composite(Image.new('RGBA', im.size, (255,255,255,255)), im).convert('P', palette=Image.ADAPTIVE, colors=255) for im in ims]
gif[0].save('sprites/cole_mira/cole_mira_idle.gif', save_all=True, append_images=gif[1:],
            duration=DUR, loop=0, disposal=2, optimize=True)
np.save('sprites/cole_mira/frames.npy', np.stack(C))
print('wrote cole_mira_idle.webp / .gif')
