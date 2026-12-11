#!/usr/bin/env python3
"""Cut alert sheets into looping clips and key them into the tracker.

These are NOT sprites and deliberately do not go through bb_atlas. A sprite
needs a ground line, an anchor and a shared figure scale so a character does
not change size when a clip changes; a full-screen alert texture has no figure
in it and none of that applies. It is also drawn by an <img>, not a canvas --
an animated WebP in an <img> animates by itself, so a card that is on screen
for six seconds costs no tick loop and no second copy of an animation engine.

Lossy, not lossless. The sprite atlases are lossless because a character is
scaled, keyed and composited; this plays once, full-bleed, under a scrim that
is 42% to 86% black. Lossless here would cost megabytes in a tracker that is
already 37MB and nobody would see the difference through the scrim.

    python3.13 tools/alert_clips.py cyberpsychosis sprites/alerts/cyberpsychosis_sheet.png
    python3.13 tools/alert_clips.py --key                 # key everything built so far
"""
import base64, glob, os, re, sys
import numpy as np
from PIL import Image

OUT   = 'sprites/alerts'
W, H  = 960, 540          # 16:9, the size it is actually displayed at
COLS, ROWS = 3, 2
DUR   = [140, 140, 140, 180, 140, 160]   # ms; 900ms loop, ~7 cycles per alert
HTML  = 'tracker/BLACKBOX_MERC_OS.html'
MARK0 = '<!-- BEGIN BLACKBOX ALERT CLIPS -->'
MARK1 = '<!-- END BLACKBOX ALERT CLIPS -->'


def cut(path):
    """Split the 3x2 sheet. Cells are even here -- unlike the character
    sheets, there is no figure that can walk out of its cell, so there is no
    gap to hunt for and an even split is exactly right."""
    im = Image.open(path).convert('RGB')
    cw, ch = im.width // COLS, im.height // ROWS
    out = []
    for r in range(ROWS):
        for c in range(COLS):
            cell = im.crop((c*cw, r*ch, (c+1)*cw, (r+1)*ch)).resize((W, H), Image.LANCZOS)
            out.append(cell)
    return out


def build(key, sheet):
    os.makedirs(OUT, exist_ok=True)
    frames = cut(sheet)
    assert len(frames) == len(DUR)
    dst = f'{OUT}/{key}_alert.webp'
    frames[0].save(dst, save_all=True, append_images=frames[1:], duration=DUR,
                   loop=0, quality=72, method=5)
    # the centre must stay dark enough for the headline to read over it
    mid = np.asarray(frames[0].crop((int(W*.2), int(H*.27), int(W*.8), int(H*.72)))).mean()
    print(f'{key}: {len(frames)} frames, {sum(DUR)} ms, '
          f'{os.path.getsize(dst)/1024:.0f} KB, centre luma {mid:.1f}/255'
          + ('' if mid < 60 else '   <-- CENTRE TOO BRIGHT for text'))
    return dst


def key_into_html():
    clips = sorted(glob.glob(f'{OUT}/*_alert.webp'))
    if not clips:
        sys.exit('no built clips in ' + OUT)
    lines, total = [], 0
    for p in clips:
        k = os.path.basename(p).replace('_alert.webp', '')
        b = open(p, 'rb').read(); total += len(b)
        lines.append('  window.__BB_ALERT_CLIPS[%r] = "data:image/webp;base64,%s";'
                     % (k, base64.b64encode(b).decode()))
    block = (MARK0 + '\n<script>\n'
             '/* Written by tools/alert_clips.py. Each value is one looping\n'
             '   animated WebP; PASS 53 draws it as the full-bleed layer of the\n'
             '   matching alert. A key with no entry here still shows its alert,\n'
             '   drawn from its own hazard bars and tone. */\n'
             'window.__BB_ALERT_CLIPS = window.__BB_ALERT_CLIPS || {};\n'
             '(function(){\n' + '\n'.join(lines) + '\n})();\n</script>\n' + MARK1)
    s = open(HTML, encoding='utf-8', errors='replace').read()
    if MARK0 in s:
        s = re.sub(re.escape(MARK0) + r'.*?' + re.escape(MARK1), lambda m: block, s, flags=re.S)
    else:
        # before PASS 53, so the registry exists by the time the pass reads it
        anchor = '<!-- BEGIN BLACKBOX PASS 53'
        assert anchor in s, 'PASS 53 not found'
        s = s.replace(anchor, block + '\n\n' + anchor, 1)
    open(HTML, 'w').write(s)
    print(f'keyed {len(clips)} clip(s), {total/1024:.0f} KB raw '
          f'-> {total*4/3/1024:.0f} KB as base64')


if __name__ == '__main__':
    if len(sys.argv) == 2 and sys.argv[1] == '--key':
        key_into_html()
    elif len(sys.argv) == 3:
        build(sys.argv[1], sys.argv[2]); key_into_html()
    else:
        sys.exit(__doc__)
