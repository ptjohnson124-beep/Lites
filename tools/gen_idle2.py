import re
src = open('/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/gen_idle.py').read()
exec(src.split("for k, v in C.items()")[0])   # HEAD, S2REF, build

C2 = {}

C2['cantor_bloom'] = dict(
 NAME="the WIRE-BOUND CANTOR, black bloom build",
 CHAR="""It is not standing there. It is BLOOMING there, slowly, on a schedule that
has nothing to do with anything else in the room, and the parts of it are
opening and closing out of time with one another.""",
 LOCKED="""- THE WHITE FLUTED LOWER BODY never moves, never bends, never sways and never
  changes shape. It is a column. Its flutes are identical in every cell, and
  its flat square base stays in exactly the same place.
- Its small black head stays in the same place at the same tilt in every cell.
  It never turns, nods or looks. It has no face and never gains one.
- The red circle on the sternum stays exactly the same size and in exactly the
  same place. It is the one thing in this loop that is perfectly steady.
- The number of petals never changes and no petal ever detaches.""",
 MOVETITLE="PETALS SNAPPING BETWEEN FIXED OPENINGS",
 MOVE="""The single idea: EVERY PETAL HAS THREE POSITIONS and nothing else. Closed,
half, wide. A petal is only ever drawn in one of those three, and it CUTS
between them. There is no such thing as a petal partway.

1. THE FOUR LARGE PETALS SNAP INDEPENDENTLY. Each one changes on its own
   count, and no two change in the same cell more than once per sheet. At any
   moment the four are in a mix of openings - that mismatch is the effect, and
   a cell where all four match is a mistake.
2. THE SMALL LOWER PETALS RUN FASTER. They snap every cell or every other
   cell, always between the same three openings, never settling.
3. THE RED VEINS PULSE OUTWARD, AND NOT TOGETHER. In each bloom the red
   filament brightens from its core outward to the petal tips over two cells
   and is dull again on the third. Each bloom is at a different point in that
   three-cell count, so the figure is never uniformly bright or uniformly
   dull. The red is always FLAT pure red - "brighter" means MORE veins drawn,
   not a glow.
4. THE STRANDS DO NOT PARTICIPATE. The long thin black strands hang in exactly
   the same slack curves in every single cell. Nothing disturbs them. A thing
   this busy that does not stir its own hair is the point.
5. THE RED EYES RELOCATE. The small flat red almond shapes on the white column
   do not move - they VANISH and REAPPEAR somewhere else. One eye at most
   changes per cell: gone from where it was, present at a new height, no trail
   and no fade. Over the loop they drift downward as a group and the last pair
   returns to the frame 1 positions.""",
 FREQ="""THIN RED RINGS, SHRINKING INWARD. Flat hard-edged red circle outlines, drawn
around the sternum circle but LARGER, contracting toward it. Each cell a ring
steps inward to a smaller diameter - never sliding - and when it reaches the
sternum circle it is gone. A new one is born at the outermost diameter every
third cell, so two are in flight at once. They travel INWARD, toward the
figure, not outward from it. Nothing else on the sheet contracts, and that
single reversed direction is what makes it wrong.""",
 FRAMES="""{F}""",
 F1="""1. HOME POSE, exactly as IMAGE A. Upper-left petal WIDE, upper-right HALF,
   lower-left CLOSED, lower-right WIDE. Sternum veins at full. A ring at its
   outermost diameter.
2. Upper-right petal snaps to WIDE. Small petals all snap. Sternum veins dull.
   Ring steps inward.
3. Lower-left snaps to HALF. Small petals snap again. Lower-left bloom's veins
   go to full. One eye vanishes and reappears lower on the column.
4. Upper-left snaps to CLOSED. Sternum veins build. A new ring is born at the
   outer diameter. Ring 1 continues inward.
5. Lower-right snaps to HALF. Small petals snap. Lower-right veins full.
   Ring 1 reaches the sternum circle and is gone.
6. Upper-right snaps to CLOSED. Upper-left snaps to HALF - two in one cell,
   the only time this sheet. Sternum veins full.
7. Lower-left snaps to WIDE. Small petals snap. An eye relocates downward.
8. Upper-left snaps to WIDE. Lower-right snaps to CLOSED. Sternum veins dull.
   A new ring born.""",
 F2="""9.  Upper-right snaps to HALF. Small petals snap. Lower-left veins full.
10. Lower-right snaps to WIDE. An eye relocates. Ring steps inward.
11. Upper-left snaps to CLOSED. Small petals snap. Sternum veins full.
12. Lower-left snaps to CLOSED. Upper-right snaps to WIDE. A new ring born.
13. Upper-left snaps to HALF. Small petals snap. The relocated eyes begin
    returning toward their frame 1 heights.
14. Lower-right snaps to HALF. Lower-left snaps to HALF. Veins dull.
15. Upper-left snaps to WIDE. Upper-right snaps to HALF. The last eye returns
    to its frame 1 height. Sternum veins building.
16. EVERYTHING BACK TO FRAME 1 - upper-left WIDE, upper-right HALF, lower-left
    CLOSED, lower-right WIDE, every eye where IMAGE A has it, sternum veins at
    full, and a ring at its outermost diameter. The next cell after this one
    is frame 1 again.""",
 REF="""- Do not draw a petal part-open. Closed, half or wide, and nothing between.
- Do not open or close the petals in unison. They run on separate counts.
- Do not move, sway, bend or animate the white fluted column in any way.
- Do not move the strands. They are identical in all sixteen cells.
- Do not make the red glow, bloom, blur or change hue. More veins means
  brighter; the red itself is one flat pure colour throughout.
- Do not let an eye slide, fade or leave a trail. It is gone, then elsewhere.
- Do not let the rings expand outward. They contract inward, always.
- Do not add petals, remove petals or detach anything.""")

C2['cantor_spire'] = dict(
 NAME="the ELITE CANTOR, spire build",
 CHAR="""It is a machine that is still broadcasting and has nothing left to broadcast
to. It keeps its posture perfectly. Everything it does is a tick of a
mechanism, repeated because nothing told it to stop.""",
 LOCKED="""- ITS FEET stay planted on their two points, in the same two spots. It never
  steps, shifts, leans, sways or crouches. Its posture is rigid for the whole
  loop and that rigidity is the character.
- The torso, hips and legs are IDENTICAL in every cell. Draw them exactly the
  same. Nothing below the shoulders moves except the arms and the hands.
- The red filament lines in the plate gaps stay exactly as they are - same
  paths, same thickness, same flat red. They never pulse, brighten or crawl.
- The conduit loop behind the shoulders stays fixed.
- The big red ring behind it stays the same size and in the same place.""",
 MOVETITLE="A MECHANISM TICKING THROUGH A COUNT",
 MOVE="""The single idea: IT IS COUNTING SOMETHING. Every motion is discrete, equal in
size, and on a regular beat, like the hand of a clock. Nothing accelerates and
nothing drifts.

1. THE HEAD ROTATES IN CLICKS. One fixed increment per cell, always the same
   amount, always the SAME DIRECTION - it never reverses. Over sixteen cells
   it works its way round and comes back to where it started. The body beneath
   it does not follow at all; only the head turns on the neck.
2. THE CROWN SPIKES RETRACT IN SEQUENCE. The spikes are on runners. One spike
   slides down into the skull each cell, going round the crown in order, while
   the spike that went down three cells ago slides back up. Three are down at
   any time, and which three moves steadily round the ring.
3. THE DASHED SPARS EXTEND ONE DASH AT A TIME. Each wing-frame's dashed
   continuation gains one more dash per cell, growing outward. When a spar
   reaches six dashes it drops back to one in the very next cell, with no
   in-between. The three pairs are offset from one another, so they reset at
   different times.
4. THE RIGHT HAND COUNTS. Its four straight digits fold down one at a time,
   one per cell - first, second, third, fourth - then all four snap open at
   once on the fifth cell, and it begins again. It runs this count three and a
   bit times across the loop and does not align with anything else.
5. THE LEFT ARM NEVER MOVES. It hangs exactly as in IMAGE A in all sixteen
   cells. One arm counting and the other dead still is deliberate.""",
 FREQ="""THE RED RING TICKS ROUND. The big flat red circle behind the shoulders is
not solid - it is broken into forty short equal segments with equal gaps, like
a dial. Each cell the whole dial ROTATES by exactly one segment, in the
opposite direction to the head, and never by any other amount. One single
segment is drawn in a lighter red, and because the dial steps round, that
marked segment travels the ring - a counter that nothing is counting. The ring
never changes size, never breaks and never glows.""",
 FRAMES="""{F}""",
 F1="""1. HOME POSE, exactly as IMAGE A. Head facing dead ahead. Crown spikes 1, 2
   and 3 down. Spars at 1, 3 and 5 dashes. Right hand open. Dial marker at the
   top of the ring.
2. Head clicks one increment right. Spike 4 down, spike 1 rising. Spars gain a
   dash each. Right hand's first digit folds. Dial ticks one segment left.
3. Head clicks. Spike 5 down, spike 2 rising. The spar that reached six drops
   back to one. Second digit folds. Dial ticks.
4. Head clicks. Spike 6 down, spike 3 rising. Spars gain. Third digit folds.
   Dial ticks.
5. Head clicks - now a quarter of the way round. Spike 7 down, spike 4 rising.
   Fourth digit folds; the hand is closed. Dial ticks.
6. Head clicks. Spike 8 down, spike 5 rising. ALL FOUR DIGITS SNAP OPEN. A
   second spar resets to one dash. Dial ticks.
7. Head clicks. Spike 9 down, spike 6 rising. First digit folds. Spars gain.
   Dial ticks.
8. Head clicks - halfway round, now facing fully to one side. Spike 10 down,
   spike 7 rising. Second digit folds. Dial ticks.""",
 F2="""9.  Head clicks past the side. Spike 11 down, spike 8 rising. Third digit
    folds. The third spar resets. Dial ticks.
10. Head clicks. Spike 12 down, spike 9 rising. Fourth digit folds; hand
    closed. Spars gain. Dial ticks.
11. Head clicks. Spike 1 down again, spike 10 rising. ALL FOUR DIGITS SNAP
    OPEN. Dial ticks.
12. Head clicks - three quarters round. Spike 2 down, spike 11 rising. First
    digit folds. A spar resets. Dial ticks.
13. Head clicks. Spike 3 down, spike 12 rising. Second digit folds. Dial ticks.
14. Head clicks. Spike 4 down, spike 1 rising. Third digit folds. Spars gain.
    Dial ticks.
15. Head clicks - nearly back to dead ahead. Spike 5 down, spike 2 rising.
    Fourth digit folds. Dial ticks, marker nearly back at the top.
16. THE COUNT COMES HOME - head one click short of dead ahead so that the next
    click lands it exactly on frame 1; crown spikes 1, 2 and 3 down as in
    IMAGE A; spars at 1, 3 and 5 dashes; right hand OPEN; dial marker one
    segment short of the top. The next cell after this one is frame 1 again.""",
 REF="""- Do not let the head reverse, hesitate, or turn by different amounts. One
  fixed increment per cell, one direction, all the way round.
- Do not let the body, hips or legs move at all. Only head, crown, spars and
  the right hand.
- Do not move the left arm.
- Do not make the spars grow smoothly or by varying amounts. One dash per
  cell, and a hard reset to one dash.
- Do not pulse, brighten or animate the red filament lines on the plate.
- Do not let the red dial change size, glow, blur or break.
- Do not add a weapon, and do not have it reach, point, threaten or gesture.
- Do not give it a face or an expression. The mask has one red slot.""")

for k, v in C2.items():
    build(k, v)
