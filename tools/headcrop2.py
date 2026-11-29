P = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/BLACKBOX_MERC_OS_44.html"
H = open(P, encoding="utf-8", errors="replace").read()
a = H.index("    if (x1 >= x0) {")
b = H.index("  } catch (e) { out = null; }", a)
old = H[a:b]
new = '''    if (x1 >= x0) {
     // Seek a SQUARE crop, because the icon box is square. The raw head band
     // is wide and short on a wide character -- the M.C.P. came out 100x30,
     // a sliver -- so the short side grows until it matches the long one.
     // Vertically first, which just shows more chest; only then horizontally,
     // centred on the head so it stays the subject.
     let cx0 = x0, cx1 = x1, cy0 = y0, cy1 = Math.min(fr.sh - 1, bandY1);
     let w = cx1 - cx0 + 1, hh = cy1 - cy0 + 1;
     if (hh < w) {
      cy1 = Math.min(fr.sh - 1, cy0 + w - 1);
      hh = cy1 - cy0 + 1;
     }
     if (w > hh) {
      const mid = Math.round((cx0 + cx1) / 2), half = Math.floor(hh / 2);
      cx0 = Math.max(0, mid - half);
      cx1 = Math.min(fr.sw - 1, cx0 + hh - 1);
      cx0 = Math.max(0, cx1 - hh + 1);
     }
     const padX = Math.round((cx1 - cx0 + 1) * 0.06), padY = Math.round((cy1 - cy0 + 1) * 0.06);
     cx0 = Math.max(0, cx0 - padX); cx1 = Math.min(fr.sw - 1, cx1 + padX);
     cy0 = Math.max(0, cy0 - padY); cy1 = Math.min(fr.sh - 1, cy1 + padY);
     out = { sx: fr.sx + cx0, sy: fr.sy + cy0, sw: cx1 - cx0 + 1, sh: cy1 - cy0 + 1 };
    }
   }
'''
assert old.count("if (x1 >= x0) {") == 1
H = H[:a] + new + H[b:]
open(P, "w", encoding="utf-8").write(H)
print("patched headCrop to seek square")
