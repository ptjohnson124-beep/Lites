# Builds the twelve hostile idle sheet prompts. The SKELETON is shared because
# it is a pipeline requirement (16 frames, two sheets of eight, feet locked,
# dead-on, white ground, frame 16 must meet frame 1). Everything that decides
# what the thing LOOKS like when it moves is per-creature and deliberately
# has no vocabulary in common with its siblings -- the same discipline that
# split the six base prompts.
import os

HEAD = """ONE sprite sheet: frames {rng} of a 16-frame LOOPING IDLE of a single
character, standing still. EIGHT CELLS, in one row, evenly spaced, same size,
in order left to right.

IMAGE A is {NAME}, already drawn and approved. That exact drawing is the HOME
POSE. Copy it - the build, the palette, the proportions - and animate it.
IMAGE B is the cast style reference - match its line weight, FLAT CEL shading
and outline colour.{SHEET2REF}

{CHAR}

===========================================================================
LOCKED - these do not change in any cell
===========================================================================
{LOCKED}
- It faces DEAD-ON toward the viewer in every cell. No side view, no
  three-quarter view, no mirroring, no turning.
- The camera never moves, never zooms and never tilts. Every cell is framed
  identically, with the figure at the same size in the same place.
- Pure white background, #FFFFFF, in every cell. No floor, no shadow, no
  horizon, no background prop, no text, no frame, no border, no cell numbers
  and no dividing lines between cells.

===========================================================================
HOW IT MOVES - {MOVETITLE}
===========================================================================
{MOVE}

===========================================================================
THE FREQUENCY AROUND IT
===========================================================================
{FREQ}

===========================================================================
FRAME BY FRAME
===========================================================================
{FRAMES}

===========================================================================
REFUSALS
===========================================================================
{REF}
- Do not animate SMOOTHLY. Nothing here eases in or out, and nothing travels
  through the positions between its poses. Every change is a hard cut from
  one held pose to the next.
- Do not add digital-glitch decoration: no scanlines, no RGB split, no
  pixel-sorting, no static, no datamosh, no chromatic aberration, no VHS
  artefacts. The wrongness is in how the BODY behaves, not in the picture.
- Do not change the design between cells. The build, palette and proportions
  stay exactly as IMAGE A.
- Do not change the figure's overall size or position in the frame.
- Do not add motion blur, speed lines, trails, afterimages or ghosting.
- Do not add gradients, soft shading, airbrushing, glow, bloom or painterly
  texture. Flat cel colour with hard edges throughout.
- Do not let anything cross or touch a cell edge.
- Do not draw a dark background. Every cell is pure white.
- Do not add text, numbers, borders, gridlines, shadows or sparkles.
"""

S2REF = """
IMAGE C is sheet 1 of this same animation - frames 1 to 8, already drawn.
Match it exactly: same size, same framing, same palette, same line weight.
FRAME 16 MUST LEAD BACK INTO FRAME 1 OF IMAGE C. Look at that first cell and
land on it, so the loop closes without a jump."""

C = {}

C['error'] = dict(
 NAME="an ERROR",
 CHAR="""It is a failed render of a person, and it does not know that. It is trying
to stand the way a person stands, and the parts of it are not being updated
together.""",
 LOCKED="""- ITS FEET stay in the same two spots. It never steps, shifts its weight,
  leans or turns.
- Its height, its build and the length of its limbs never change.
- The flat parallel BAR-RIBS across the chest stay in the same place, the same
  count and the same spacing in every cell.
- The WING STUBS at the shoulder blades do not move, open or grow.
- The face stays a blank mask with its ONE off-centre eye marking. It never
  gains a mouth, a nose or a second eye.""",
 MOVETITLE="PARTS UPDATING AT DIFFERENT RATES",
 MOVE="""The single idea: THIS BODY IS NOT BEING REDRAWN ALL AT ONCE. Different parts
of it refresh on different schedules, so it is never in one coherent pose.

1. THE HEAD UPDATES FAST. It snaps to a new angle EVERY CELL - tipped left,
   level, tipped right, dropped forward, level - never repeating twice in a
   row and never passing through the angles in between. Hard cuts only.
2. THE ARMS UPDATE SLOWLY. They hold ONE position for FOUR cells, then snap to
   a different one and hold that for four. Two arm positions per sheet, no
   more. While the head is snapping every cell, the arms are stone.
3. THE COLOUR BLOCKS REASSIGN. Between some cells, a block of flat colour on
   the body simply becomes a different flat colour - a magenta thigh turns
   cyan, a yellow shoulder turns purple. The SHAPE of the block never changes,
   only its fill. Two or three blocks change per sheet, never the same block
   twice in a row, and the palette stays the one in IMAGE A.
4. THE STUMP TRIES TO FINISH. The unrendered arm ends in its flat plate for
   most cells. In exactly ONE cell per sheet, a complete hand is suddenly
   there - flat, one solid colour, slightly wrong in size - and in the next
   cell it is gone again and the flat plate is back. It never fades.
5. THE SEAMS SLIDE. The offset at the hip and the neck shifts sideways between
   cells, so the misalignment is never the same amount twice.""",
 FREQ="""CONCENTRIC RINGS, STEPPING OUTWARD. Thin hard-edged white circles centred on
the spiked halo, drawn flat with no glow. Across the 16 frames a ring is born
at the halo, and each cell it JUMPS outward to a larger diameter - never
sliding - getting thinner as it goes, until it leaves the figure and is gone.
Three rings are in flight at any time, evenly spaced apart, so the pattern
reads as a steady pulse. The spiked halo itself ROTATES one spike-width per
cell, always the same direction, in hard steps.""",
 FRAMES="""{F}""",
 F1="""1. HOME POSE, exactly as IMAGE A. Head level. Arms in position A. One ring
   just leaving the halo.
2. Head snaps hard to the LEFT. Arms unchanged. Ring 1 jumps outward. A new
   ring appears at the halo.
3. Head snaps DOWN, chin toward the chest. Arms unchanged. The left thigh
   block changes colour. Rings jump.
4. Head snaps level again. Arms unchanged - this is the last cell of arm
   position A. Hip seam slides further out of line.
5. Head snaps RIGHT. ARMS SNAP to position B: both raised slightly, elbows
   out, hands hanging. Rings jump.
6. Head snaps DOWN-LEFT. Arms hold B. THE STUMP HAS A HAND this cell - flat,
   one colour, a little too large.
7. Head snaps level. Arms hold B. THE HAND IS GONE, flat plate back. A
   shoulder block changes colour.
8. Head snaps hard RIGHT, further than before. Arms hold B. Neck seam at its
   worst offset. Rings mid-flight.""",
 F2="""9.  Head snaps level. ARMS SNAP to position C: dropped, hanging lower than
    home, fingers splayed. Rings jump.
10. Head snaps LEFT. Arms hold C. The right shin block changes colour.
11. Head snaps DOWN. Arms hold C. Hip seam slides back toward alignment.
12. Head snaps level. Arms hold C - last cell of this position.
13. Head snaps RIGHT. ARMS SNAP back toward the home position but not quite
    onto it. THE STUMP HAS A HAND this cell.
14. Head snaps DOWN-RIGHT. THE HAND IS GONE. The thigh block returns to the
    colour it had in frame 1.
15. Head snaps level. Arms almost home. The remaining changed blocks return to
    their frame 1 colours. Seams nearly aligned.
16. EVERYTHING BACK TO FRAME 1 - head level, arms in position A, every block
    the colour it is in IMAGE A, seams at their frame 1 offsets, and one ring
    just leaving the halo. The next cell after this one is frame 1 again.""",
 REF="""- Do not move the head smoothly or let it sweep. It CUTS between angles.
- Do not animate the arms every cell. They hold for four cells at a time, and
  that mismatch against the head is the entire effect.
- Do not change the SHAPE of a colour block when its fill changes.
- Do not let the hand fade, grow or dissolve. It is there for one cell and
  absent the next.
- Do not introduce colours that are not already in IMAGE A.
- Do not make the rings glow, blur or soften. Flat hard circles.""")

C['cantor_loom'] = dict(
 NAME="the WIRE-BOUND CANTOR, cable-loom build",
 CHAR="""The body is dead weight. The conduits are what is alive, and they move it the
way a hand moves a puppet that stopped cooperating a long time ago.""",
 LOCKED="""- ITS FEET stay in the same two spots, toes down and heels lifted. It never
  steps and never takes its own weight.
- The halo of bolted collars around its skull stays exactly where it is -
  same size, same place, same angle. It does not spin, tip or glow.
- The scripture plates wired to its chest stay in the same places, with the
  same stamped marks.
- Its arms hang limp at its sides for the ENTIRE loop. They never lift, never
  gesture, never bend.
- Where each conduit plugs into the body - every coupling, socket and bolt -
  stays fixed. The couplings never move on the skin.
- The number of conduits never changes.""",
 MOVETITLE="THE CABLES BREATHE, THE BODY DOES NOT",
 MOVE="""The single idea: SOMETHING IS BREATHING THROUGH THE CONDUITS, and the body
is only along for it. The body itself never initiates a motion in this loop.

1. THE CONDUIT ARCS SWELL AND SUBSIDE. Each thick arc widens slightly along
   its length and then narrows again, like something passing through it.
   Crucially they are OUT OF STEP with each other: the swell starts in the
   outermost arc and travels inward, one arc per cell, so at any moment some
   are fat and some are thin. Two full passes across the 16 frames.
2. THE BODY IS LIFTED AND DROPPED BY IT. When the arcs nearest the shoulders
   swell, the whole body is pulled UP by a small amount - head, torso, hanging
   arms and feet together, rigid, as one piece. When they subside it drops
   back. It never bends, sags or braces. A dead weight on a line.
3. THE JAW GRINDS. The clenched grimace opens and closes in HARD MECHANICAL
   STEPS - four fixed openings only: shut, barely parted, half open, wide.
   It jumps between them with no in-between, and it does not follow the
   breathing. It runs on its own wrong count.
4. THE LOOSE WIRE ENDS TRAVEL. The frayed open-ended wires hanging from the
   junctions lift and fall in a wave that runs from the figure's left side to
   its right across eight cells, then repeats. Only two or three are lifted at
   any time.
5. THE HEAD LOLLS, SLOWLY AND WRONGLY. It rolls a small amount, holding each
   position for two or three cells, and it never returns through the middle -
   it goes left, holds, cuts to right, holds, cuts to forward.""",
 FREQ="""A STANDING WAVE ACROSS ITS OWN BODY, and nowhere else. Flat horizontal bands,
one and a half pixels of a shade darker than whatever they cross, lying across
the figure only - they stop dead at its outline and never appear on the white.
Eight or nine of them, evenly spaced, spanning from the collarbone to the
ankles. Every cell they step DOWNWARD by a fraction of their own spacing, so
the pattern crawls slowly down the body and wraps around - a band leaving at
the ankles as a new one arrives at the collarbone. They do not bend around
the body's form. They are dead straight, as if something else is measuring it.""",
 FRAMES="""{F}""",
 F1="""1. HOME POSE, exactly as IMAGE A. All arcs at mid-thickness. Jaw SHUT. Head
   forward. Bands at their starting height.
2. The OUTERMOST arcs on both sides swell. Jaw jumps to HALF OPEN. Body still.
   Bands step down. The leftmost loose wires lift.
3. The swell moves one arc inward. Jaw stays half open. Head cuts to the LEFT.
   Bands step down.
4. The swell reaches the arcs nearest the shoulders - THE BODY IS PULLED UP,
   rigid, by a small amount. Jaw jumps to WIDE. Head holds left.
5. The shoulder arcs subside - THE BODY DROPS BACK to its frame 1 height. Jaw
   jumps to BARELY PARTED. Head holds left. Wires lifted at centre now.
6. The swell has passed; the outer arcs begin a second pass. Jaw SHUT. Head
   cuts to the RIGHT with no middle position.
7. Second swell travelling inward. Jaw jumps to HALF OPEN. Head holds right.
   Wires lifting on the right side.
8. The swell nears the shoulders again; the body is just beginning to lift.
   Jaw WIDE. Head holds right.""",
 F2="""9.  THE BODY IS PULLED UP again, rigid. Jaw jumps to BARELY PARTED. Head cuts
    back to FORWARD.
10. Body drops back. Jaw SHUT. Head holds forward. The wire wave restarts on
    the left.
11. Third swell begins at the outer arcs. Jaw HALF OPEN. Head cuts LEFT.
12. Swell travelling inward. Jaw WIDE. Head holds left. Bands crawling on.
13. Swell at the shoulders - BODY UP. Jaw BARELY PARTED. Head cuts FORWARD and
    stays forward for the rest of the loop.
14. Body drops. Jaw SHUT. Arcs settling back toward mid-thickness.
15. All arcs returning to mid-thickness. Jaw SHUT. Wires falling back to rest.
16. EVERYTHING BACK TO FRAME 1 - every arc at mid-thickness, jaw SHUT, head
    forward, body at its frame 1 height, wires at rest, and the bands one step
    short of their frame 1 position so the crawl carries straight on. The next
    cell after this one is frame 1 again.""",
 REF="""- Do not let the body act. It does not brace, flinch, reach, struggle or look
  around. Everything that happens to it is done BY the conduits.
- Do not let the body bend or sag when it is lifted. It moves as one rigid
  piece.
- Do not swell the arcs in unison. They go out of step, one after another, and
  that is the whole effect.
- Do not open the jaw smoothly. Four fixed openings, hard cuts between them.
- Do not lift, bend or move the arms at any point.
- Do not let the bands curve, wrap or follow the body's form, and do not let
  them appear on the white background.
- Do not add sparks, electricity, fluid, steam or energy effects.""")

def build(key, d):
    for n, rng, fr, ref in ((1, "1 to 8", d['F1'], ""), (2, "9 to 16", d['F2'], S2REF)):
        txt = HEAD.format(rng=rng, NAME=d['NAME'], SHEET2REF=ref, CHAR=d['CHAR'],
                          LOCKED=d['LOCKED'], MOVETITLE=d['MOVETITLE'], MOVE=d['MOVE'],
                          FREQ=d['FREQ'], FRAMES=fr, REF=d['REF'])
        p = f'docs/hostile_idle_{key}_SHEET{n}.txt'
        open(p, 'w').write(txt)
        print(f'{p}  {len(txt.splitlines())} lines')

for k, v in C.items():
    build(k, v)
