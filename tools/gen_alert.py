HEAD = """ONE sheet of SIX frames of a LOOPING full-screen alert texture, laid out as a
grid THREE WIDE and TWO TALL, read left to right, top row then bottom row.
Every cell is the same size and WIDESCREEN, about 3 wide to 2 tall. No gaps,
no gutters, no borders and no frame numbers.

{WHATIS}

===========================================================================
THIS IS A BACKGROUND. READ THIS BEFORE ANYTHING ELSE.
===========================================================================
This texture is never seen on its own. It plays full-screen BEHIND large
headline text that is drawn over it live -- a title, a character's name and a
line of explanation -- and that text is what the viewer is meant to read.

Two things follow, and they are the whole brief:

1. NO HEADLINE TEXT OF YOUR OWN. Do not write a warning, a word, a title or a
   message anywhere in this image. Small incidental readout noise is welcome
   -- rows of tiny illegible digits, meter ticks, serial fragments, bar
   scales -- at a size nobody would try to read. If a piece of text could be
   read from across a room, it is too big and it will collide with the real
   headline.
2. THE MIDDLE MUST STAY DARK AND QUIET. Picture an oval across the centre of
   each cell, about 60% of the width and 45% of the height. Inside it: near
   black, almost nothing happening, no bright shapes, no high contrast, no
   busy detail. ALL of the activity lives in the outer margins -- the top
   and bottom bands and the left and right thirds. The centre is where the
   words go.

===========================================================================
PALETTE
===========================================================================
{PALETTE}
Everything else is near-black: #05070c to #101520. There is no white light
and no broad bright area anywhere. This plays at full screen in a dark room.

===========================================================================
WHAT IS IN IT
===========================================================================
{WHAT}

===========================================================================
HOW THE SIX FRAMES DIFFER
===========================================================================
{MOVE}

Frame 6 must lead straight back into frame 1, so the loop closes without a
jump. Whatever is travelling should be one step short of its frame 1 position
in frame 6, not back at it.

===========================================================================
REFUSALS
===========================================================================
{REF}
- Do not write any readable word, warning, title or message. No "WARNING", no
  "ALERT", no "DANGER", no "ERROR", in any language or alphabet.
- Do not brighten, fill or decorate the centre of the cells. It stays dark,
  low-contrast and nearly empty in all six.
- Do not use white or near-white over large areas. The brightest marks are
  thin and small.
- Do not draw a character, a creature, a face, a hand or a body.
- Do not use photographic imagery, lens flare, bokeh, depth of field or
  motion blur.
- Do not put a border, vignette frame, gutter, caption bar or grid line
  between the six cells.
- Do not vary the framing, zoom or perspective between cells. The camera is
  fixed and flat-on; only the content changes.
- Do not number the frames or label the sheet.
"""

A = {}

A['cyberpsychosis'] = dict(
 WHATIS="""It is called CONTROL LOST. It plays when a character's chrome has taken over
from them -- two systems holding root on one body, both issuing orders.""",
 PALETTE="""Violet and pale lilac only: #c9a6ff, #8a5cf0, #6a3fd0, plus a cold magenta
#ff5ce1 used sparingly for the sharpest marks.""",
 WHAT="""- TWO LATTICES THAT DISAGREE. Across the outer margins, two fine rectilinear
  grids are drawn over each other, one violet and one magenta, OFFSET by a
  clear margin and very slightly rotated against each other so they never
  line up. Thin lines, low brightness. This is the single clearest idea in
  the image: two systems laid over one body, neither giving way.
- STACKED DATA BANDS. Along the left and right thirds, horizontal bars of
  flat violet at varying lengths and thicknesses, stacked like a readout.
  Some solid, some broken into dashes.
- ROOT CONFLICT MARKERS. In the top and bottom bands, a scattering of small
  hard-edged violet brackets and chevrons, paired and facing each other, as
  if two claims are bracketing the same address.
- TINY ILLEGIBLE DIGITS in rows beside the bands, at a size nobody could read.""",
 MOVE="""1. HOME. Both lattices present, offset. Bands at their base lengths.
2. The MAGENTA lattice jumps one step sideways; the violet one does not move.
   Two or three bands change length.
3. The VIOLET lattice jumps one step the OTHER way. Different bands change.
4. BOTH lattices jump at once, further apart than they have been. The bracket
   pairs in the margins all flip to face outward in this frame only.
5. The lattices begin converging -- closer than frame 4 but still not aligned.
   Brackets back to facing inward.
6. Closer still, one step short of the frame 1 offset. Bands nearly at their
   base lengths. This frame leads back into frame 1.""",
 REF="""- Do not let the two lattices ever align or become one grid. They are never
  reconciled; that is the point.
- Do not draw circuitry, chips, motherboards or anything that reads as a
  literal computer part.
- Do not use green, cyan, amber or red anywhere.""")

A['virus_pmf'] = dict(
 WHATIS="""It is called CARRIER FAILING. It plays when a character carrying the WINGS
virus has had their psycho-mental fortitude fall far enough that the thing
they carry stops being dormant.""",
 PALETTE="""Crimson and dark red only: #ff6b70, #d8343c, #7a1620, plus a dull orange
#ff9a4d used only for the smallest marks.""",
 WHAT="""- HAZARD CHEVRONS. Heavy crimson chevrons, angled about 45 degrees, running
  as a band across the TOP and the BOTTOM of each cell. Thick, flat, hard-
  edged, evenly spaced. These are the strongest shapes in the image.
- FALLING BAR METERS. Down the left and right thirds, vertical columns of
  stacked rectangular segments, like a level meter -- most segments dark and
  empty, a few lit crimson near the bottom of each column. They read as
  something that has drained.
- CONTAINMENT TICKS. Small crimson corner brackets and short rule marks
  scattered in the outer margins, with rows of tiny illegible digits beside
  them.
- A SOFT DARK RED BLOOM leaking inward from the left and right EDGES only,
  dark enough to stay well below the text, never reaching the centre.""",
 MOVE="""1. HOME. Chevron bands in place. Meters at their base levels.
2. Both chevron bands step sideways by one chevron width, in OPPOSITE
   directions, top band one way and bottom band the other. One meter drops a
   segment.
3. Chevrons step again. A second meter drops a segment. The edge bloom pushes
   slightly further in.
4. Chevrons step again. EVERY lit meter segment goes dark for this one frame
   except the single lowest one. The bloom is at its furthest.
5. The meters come back a little -- a few segments relit, fewer than frame 1.
   Chevrons step. Bloom receding.
6. Meters nearly back to their frame 1 levels; chevrons one step short of
   their frame 1 position. This frame leads back into frame 1.""",
 REF="""- Do not make the chevrons yellow, or black-and-yellow. They are crimson on
  near-black.
- Do not draw a biohazard symbol, a radiation trefoil, a skull or any
  recognised warning emblem.
- Do not use violet, cyan, green or gold anywhere.""")

A['giga'] = dict(
 WHATIS="""It is called TELEMETRY COMPROMISED. It plays when a signature matching Dr.
GIGA is on the field and the party's cuff readings can no longer be trusted.""",
 PALETTE="""Gold and amber only: #ffd873, #e8b13a, #8a6412, plus a pale bone #d8cbab for
the thinnest lines.""",
 WHAT="""- A CALIBRATION FIELD. Across the outer margins, a precise instrument grid:
  long thin gold rules, crossed tick marks at regular intervals, small
  numbered graduations. It should read as a machine measuring something very
  carefully -- clean, cold and exact, not decorative.
- DRIFTING CROSSHAIRS. Three or four small gold crosshair reticles placed in
  the outer margins, each with a tiny bracket frame around it.
- A SECOND SET OF GRADUATIONS, drawn in the pale bone colour, overlaid on the
  gold ones and DISAGREEING with them -- the same scale, measured twice, not
  matching. Subtle. A viewer should feel the mismatch before they find it.
- Rows of tiny illegible gold digits along the very top and very bottom.""",
 MOVE="""1. HOME. Reticles in place. Both sets of graduations present and mismatched.
2. Each reticle slides one small step, all in the same direction. The bone
   graduations shift slightly further out of agreement.
3. Reticles step again. One reticle's bracket frame closes tighter around it.
4. Reticles step again. EVERY tick mark on the gold grid lengthens slightly
   for this one frame -- the instrument straining -- then returns.
5. Reticles step. The bone graduations begin moving back toward the gold ones
   without reaching them.
6. Reticles one step short of their frame 1 positions, graduations still
   mismatched but near their frame 1 offset. This frame leads back into
   frame 1.""",
 REF="""- Do not make it look festive, warm or ornamental. Gold here is instrument
  brass, not decoration.
- Do not draw a clock face, a compass rose or a dial that reads as a watch.
- Do not use crimson, violet, cyan or green anywhere.""")

A['break'] = dict(
 WHATIS="""It is called SYSTEM BREAK. It plays at round 20, when the structured economy
is suspended -- the grid everything else runs on stops holding.""",
 PALETTE="""Cold cyan and steel only: #7fe3ff, #2aa8cf, #16506a, plus a very pale ice
#cfefff for the thinnest lines.""",
 WHAT="""- A WIREFRAME GRID, COMING APART. Across the outer margins, a regular cyan
  wireframe lattice in clean perspective-free squares -- and it is FRACTURING:
  some squares are displaced sideways out of line, some have a corner missing,
  some have slipped half a square from their neighbours. The breakage is worst
  at the outer edges and the grid is most intact closest to the centre.
- FLOATING LOOSE SEGMENTS. A dozen short cyan line pieces that have come away
  from the grid entirely, drifting free in the margins at angles the grid
  never uses.
- STRUCTURAL CALLOUTS. A few small ice-coloured square brackets marking
  individual broken cells, each with tiny illegible digits beside it.""",
 MOVE="""1. HOME. The grid fractured as described. Loose segments in place.
2. Two more squares slip out of line, further out than any before. The loose
   segments each drift one step.
3. Three squares that were displaced snap BACK into alignment, while two new
   ones break. The net damage is the same; the damage has moved.
4. The worst frame: the outermost column of squares on both sides is almost
   entirely displaced, and the loose segments are at their furthest from the
   grid. The centre is still untouched.
5. The grid partially recovers -- about half the frame 4 damage repaired, in
   hard jumps, nothing sliding back.
6. Damage back to near the frame 1 pattern but not identical, and the loose
   segments one step short of their frame 1 positions. This frame leads back
   into frame 1.""",
 REF="""- Do not draw the grid in perspective, as a floor, a tunnel or a horizon. It
  is flat-on and parallel to the screen.
- Do not add glow, bloom, neon spill or a scanline overlay to the grid lines.
  They are thin, flat and hard-edged.
- Do not break the grid in the CENTRE of the cells. The centre stays intact,
  dark and quiet.
- Do not use crimson, violet, gold or green anywhere.""")

for k, d in A.items():
    txt = HEAD.format(**d)
    p = f'docs/alert_{k}_prompt.txt'
    open(p, 'w').write(txt)
    print(f'{p}  {len(txt.splitlines())} lines')
