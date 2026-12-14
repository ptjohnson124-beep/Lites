#!/usr/bin/env python3.13
"""Audit which sprite clips on disk are keyed into a tracker HTML.

Matches by IMAGE CONTENT, not by filename: every cast atlas is decoded from
its embedded base64 data URI, three frames are sampled from each keyed clip,
and each is matched against every clip in sprites/ of the same length -- counted
either raw or after dedupe, because a clip that repeats a cell is packed with
that cell stored ONCE. Brit's idle is the first such clip in the project: her
dance plays cells 3 and 4 twice, so 38 frames pack to 36 cells, and gating on
the raw count alone excluded her only correct candidate and reported her as
unkeyed when she was keyed correctly.

Correct matches score about 0.008 to 0.03. Anything above 0.05 is not a match.

Usage: python3.13 tools/bb_audit_keys.py <tracker.html> [sprites_dir]
"""
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
import numpy as np, json, base64, io, glob, os, sys

def load_cast(path):
    s = open(path, encoding="utf-8", errors="replace").read()
    i = s.index("const CAST = ["); st = s.index("[", i); d = 0
    for j in range(st, len(s)):
        if s[j] == "[": d += 1
        elif s[j] == "]":
            d -= 1
            if d == 0: return json.loads(s[st:j+1])
    raise SystemExit("could not bracket-match CAST")

def inkcrop(im):
    a = np.array(im.convert("RGBA")); o = a[..., 3] > 8
    if o.sum() < 20: return None
    ys = np.where(o.any(axis=1))[0]; xs = np.where(o.any(axis=0))[0]
    return im.crop((xs.min(), ys.min(), xs.max()+1, ys.max()+1))

def feat(im):
    c = inkcrop(im)
    if c is None: return None
    a = np.array(c.convert("RGBA").resize((40, 56), Image.LANCZOS)).astype(float) / 255.0
    al = a[..., 3]
    return np.concatenate([al.ravel(), (a[..., :3] * al[..., None]).reshape(-1)])

_UNIQ = {}
def uniq_len(key, frames):
    """How many DISTINCT drawings a disk clip holds.

    A played frame is not a drawing: a pose repeated for pacing is written out
    once per slot in the animation but packed into the atlas once. Comparing a
    keyed clip's cell count against a disk clip's raw frame count therefore
    misses exactly the clips that use repeats. Exact equality is the right test
    because the repeats come from re-emitting the same array, not from
    redrawing -- so they are bit-identical, and a tolerance would risk
    collapsing two genuinely different held poses into one.
    """
    if key not in _UNIQ:
        seen = []
        for f in frames:
            if not any(np.array_equal(f, g) for g in seen): seen.append(f)
        _UNIQ[key] = len(seen)
    return _UNIQ[key]

def main():
    html = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
    sdir = sys.argv[2] if len(sys.argv) > 2 else "sprites"
    cast = load_cast(html)
    disk = {}
    # The hostiles are grouped a level deeper -- sprites/hostiles/<key>/ --
    # because six generic creatures plus their references and base sprites are
    # worth keeping together. A one-level glob silently left them out of the
    # candidate set, so every one of them was reported as unkeyed while being
    # keyed correctly; the nearest thing it could find for the Choir Husk was
    # Mira's Prime Distortion at 0.1761.
    found = sorted(set(glob.glob(os.path.join(sdir, "*", "*.webp")))
                   | set(glob.glob(os.path.join(sdir, "*", "*", "*.webp"))))
    for f in found:
        im = Image.open(f); fr = []
        for k in range(im.n_frames):
            im.seek(k); g = feat(im.copy())
            if g is not None: fr.append(g)
        disk[os.path.relpath(f, sdir).replace(".webp", "")] = fr

    used, rows, total = set(), [], 0
    for e in cast:
        at = e.get("atlas") or {}
        clips = at.get("clips") or {}
        total += len(clips)
        src = e.get("src", "")
        if not src.startswith("data:"):
            rows.append((e["key"], "(atlas not embedded)", 0, None, 9)); continue
        sh = Image.open(io.BytesIO(base64.b64decode(src.split(",", 1)[1]))).convert("RGBA")
        cw, ch = at["cell"]; cols = at["cols"]
        for clip, v in sorted(clips.items()):
            ns = sorted(set(v["frames"]))
            gs = []
            for n in (ns[0], ns[len(ns)//2], ns[-1]):
                r, c = divmod(n, cols)
                g = feat(sh.crop((c*cw, r*ch, (c+1)*cw, (r+1)*ch)))
                if g is not None: gs.append(g)
            best = (9.0, None)
            for k, frames in disk.items():
                if not frames: continue
                if len(ns) not in (len(frames), uniq_len(k, frames)): continue
                t = sum(min(np.abs(g - f2).mean() for f2 in frames) for g in gs) / max(1, len(gs))
                if t < best[0]: best = (t, k)
            rows.append((e["key"], clip, len(ns), best[1], best[0]))
            if best[1] and best[0] < 0.05: used.add(best[1])

    print("%-18s %-15s %3s  %-30s %s" % ("cast key", "clip", "fr", "matched disk file", "dist"))
    for k, c, n, m, dd in rows:
        flag = "" if (m and dd < 0.05) else "   <-- NO CONFIDENT MATCH"
        print("%-18s %-15s %3d  %-30s %.4f%s" % (k, c, n, m or "-", dd, flag))
    print("\n%d cast entries, %d clips keyed" % (len(cast), total))
    missing = [k for k in sorted(disk) if k not in used]
    print("\nDISK CLIPS NOT KEYED (%d):" % len(missing))
    for k in missing: print("   ", k)

if __name__ == "__main__":
    main()
