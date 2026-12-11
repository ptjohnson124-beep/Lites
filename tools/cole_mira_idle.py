import numpy as np, sys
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

def cells(path, rows=2, cols=4):
    im = Image.open(path).convert('RGB'); a = np.array(im).astype(np.float32)
    H, W = a.shape[:2]; ch, cw = H//rows, W//cols
    out = []
    for r in range(rows):
        for c in range(cols):
            out.append(hybrid_key(a[r*ch:(r+1)*ch, c*cw:(c+1)*cw]))
    return out

def bbox(f, t=40):
    ink = f[...,3] > t
    ys = np.nonzero(ink.any(axis=1))[0]; xs = np.nonzero(ink.any(axis=0))[0]
    if not len(ys): return None
    return xs.min(), xs.max(), ys.min(), ys.max()

def dark_centroid(f, lum=95, t=100):
    ink = f[...,3] > t
    l = f[...,:3].mean(axis=2)
    m = ink & (l < lum)
    if m.sum() < 50: return None
    ys, xs = np.nonzero(m)
    return xs.mean(), ys.mean(), ys.max(), int(m.sum())

F = cells('sprites/cole_mira/SRC_s1.webp') + cells('sprites/cole_mira/SRC_s2.webp')
print(f'{len(F)} frames, cell {F[0].shape[1]}x{F[0].shape[0]}')
print(f'{"#":>3} {"bbox x0 x1 y0 y1":>24} {"w":>5} {"h":>5} | {"darkCx":>7} {"darkCy":>7} {"darkBot":>7} {"darkN":>7}')
for i, f in enumerate(F, 1):
    b = bbox(f); d = dark_centroid(f)
    print(f'{i:3d} {b[0]:6d}{b[1]:6d}{b[2]:6d}{b[3]:6d} {b[1]-b[0]+1:5d} {b[3]-b[2]+1:5d} | '
          f'{d[0]:7.1f} {d[1]:7.1f} {d[2]:7d} {d[3]:7d}')

# ---- Cole's boots: dark mass in the bottom band. Mira's boots are white. ----
def boots(f, band=26, lum=95, t=100):
    ink = f[...,3] > t
    ys = np.nonzero(ink.any(axis=1))[0]
    bot = ys.max()
    l = f[...,:3].mean(axis=2)
    m = ink & (l < lum)
    m[:bot-band] = False
    if m.sum() < 40: return None
    ys2, xs2 = np.nonzero(m)
    return xs2.mean(), ys2.max(), int(m.sum())

print()
print(f'{"#":>3} {"bootCx":>8} {"bootBot":>8} {"bootN":>7}')
for i, f in enumerate(F, 1):
    b = boots(f)
    print(f'{i:3d} {b[0]:8.1f} {b[1]:8d} {b[2]:7d}' if b else f'{i:3d}   NONE')

# ---- register: y only, to a common ground line. x drift is motion, not drift. ----
TARGET = 411
def shift_y(f, dy):
    out = np.zeros_like(f)
    if dy == 0: return f.copy()
    if dy > 0: out[dy:] = f[:-dy]
    else: out[:dy] = f[-dy:]
    return out

R = []
for f in F:
    b = boots(f)
    R.append(shift_y(f, TARGET - b[1]))

def step(a, b):
    aa, ba = a[...,3]/255.0, b[...,3]/255.0
    mx = np.maximum(aa, ba); mn = np.minimum(aa, ba)
    den = mx.sum()
    sil = (np.abs(aa-ba)*255.0*mx).sum()/den
    interior = (np.abs(a[...,:3]-b[...,:3]).mean(axis=2)*mn*mx).sum()/den
    return sil, interior

print()
print('--- frame steps (registered) ---')
sils = []
for i in range(16):
    j = (i+1) % 16
    s, it = step(R[i], R[j])
    sils.append(s)
    tag = '  <-- SHEET JOIN' if i == 7 else ('  <-- LOOP JOIN' if i == 15 else '')
    print(f'{i+1:3d} -> {j+1:<3d}  sil {s:7.2f}   interior {it:6.2f}{tag}')
a = np.array(sils)
print(f'\nmedian {np.median(a):.2f}  max {a.max():.2f}  CoV {a.std()/a.mean():.2f}')
