# Cole — idle animation

24 frames, delivered as three images of eight in a 2 x 4 grid. It loops.

Attach `sprites/cole/cole_base_new.png` and paste the prompt. It draws frames
1 to 8. Say **next** for 9 to 16, **next** again for 17 to 24.

## The arc

| frames | act |
|---|---|
| 1 to 8 | at rest and uncomfortable; the cybernetics wake on their own |
| 9 to 16 | the third arm runs a calibration; he talks himself into looking capable and raises the gun |
| 17 to 24 | the Grasp cracks the cylinder, he counts rounds, and the confidence drains out |

The discomfort is the point. The confident face in the middle is a
performance that does not quite fit him, and the moment he looks into the
cylinder it is gone.

The Grasp opening the revolver gives the third arm a job in the idle, which is
better characterisation than having it hang there, and it solves the problem
that his other hand is on fire.

## The light cues, in order

1. Violet spine nodes pulse upward (frame 3)
2. Faint see-through gold eye rings fade in (frames 4 to 5)
3. Red lattice wires light in a wave, shoulder to fingertips (frame 6)
4. Repulser disc in the palm lights (frame 7)
5. Gold rings fade out (frame 8)
6. Spine nodes flash on the Grasp's fist (frame 10)
7. Gold rings return as he builds the confident face (frames 14 to 16)
8. Everything peaks at full aim (frame 16, brightest frame of the loop)
9. Gold rings fade as the performance collapses (frame 19)
10. Spine nodes flash on the cylinder snap (frame 20)
11. Wires dim from fingertips back to the shoulder (frames 21 to 23)

---

## Revision 1 — why the first batch failed

Measured on the returned frames 1 to 8:

- **Gold eye rings, head-band pixel count per frame:** 33, 24, 35, 47, 37, 23,
  32, 28. Flat noise. They never switch on and never switch off. The brief
  said "VERY FAINT" and "see-through", which is correct for the base sprite
  where they sit as ambient detail, and wrong for the idle where they are an
  event that has to read.
- **Mean frame-to-frame step 27.4**, against roughly 40 to 90 for the cast's
  other idles. Five of the eight frames were written as "Pose: unchanged", so
  the batch is a lighting sequence played over a frozen body.

Both are brief errors rather than generation errors. Two rules now sit above
everything else in the prompt: lights are events that are either fully off or
boldly on, and no two frames may share a pose.

The arm calibration and the gun check are frames 9 to 24 and had not been
generated when this was reported. They are strengthened anyway, since a cue
written as subtly as the rings were will land as weakly.

---

## SETUP PROMPT — paste once, with the sprite attached

```text
You are drawing an IDLE ANIMATION for the character in ATTACHED IMAGE 1.

IMAGE 1 is Cole, finished and correct. It is the ONLY source of truth for his
design. Copy him exactly: the same chibi proportions, the same head size, the
same face, the same teal hair and ponytail, the same black tactical clothing
and every buckle, the same boots, the same flat cel shading with hard edges
and no gradients.

=== HIS PARTS, AND WHAT GLOWS ===
Learn these before drawing. Each has its own colour and they NEVER swap.

1. HIS RIGHT ARM (VIEWER'S LEFT) — his own FLESH arm, brown skin. A dense
   branching network of thin RED LATTICE WIRES runs under the skin from
   shoulder to fingertips. He HOLDS THE REVOLVER in this hand.
   - The revolver: long barrel with a slotted vented rib along the top, a
     chunky cylinder, pale worn silver-grey, bone-white grip.
   - A round REPULSER DISC set in his palm, pale blue-white.
   - Small gold glowing FINGERNAILS.

2. HIS LEFT ARM (VIEWER'S RIGHT) — a dark scorched prosthetic with ORANGE
   heat seams and ORANGE FLAME. The only fire on him.

3. THE THIRD ARM — a big RED lacquered arm on his upper back, hanging down
   his right side. PAINTED red, it never glows. It is adult-sized and far too
   big for him. It can move and grip.

4. HIS SPINE — small VIOLET nodes on exposed vertebrae at the back of his neck.

5. HIS EYES — glowing VIOLET. Faint, thin, SEE-THROUGH pale gold rings can
   appear around them. These rings fade in and out during this animation.

6. His RIGHT leg has the same thin RED WIRES on the shin. Teal is hair only.

=== LAYOUT: A 2 x 4 GRID, EIGHT FRAMES ===
- ONE image, EXACTLY EIGHT frames, as a GRID: FOUR ACROSS, TWO ROWS DOWN.
- READING ORDER: left to right along the TOP row, then left to right along the
  BOTTOM row.
- All eight cells exactly the same width and height.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no checkerboard, no fill,
  no gradient, no ground shadow, no glow pooled behind him, no cell borders.
- Each figure AT LEAST 420 PIXELS TALL. Roughly 2,000 x 1,200 overall. Render
  at the maximum resolution you can. If you cannot manage that, SAY SO BEFORE
  DRAWING rather than delivering a small sheet.

=== CONSISTENCY ===
- HIS SIZE IS LOCKED. His head is exactly the same size in every frame of every
  image. Never zoom in, never zoom out.
- HIS FEET stay on one shared baseline, the same height in both rows and in
  every image.
- NOTHING TOUCHES A CELL EDGE. If a pose or effect would reach one, widen every
  cell and keep him the same size.
- NO frame numbers, labels, borders, captions, or readable text anywhere.
- FLAT CEL SHADING ONLY. Three tones per material maximum, hard edges, no
  gradients, no texture, no metallic sheen. Match IMAGE 1 exactly.
- BANNED: pixel art, voxel art, 8-bit, 16-bit, retro game looks, painterly or
  airbrushed rendering, photorealism, 3D render look.

=== THIS IS A LOOP ===
It runs 24 frames across three images and then returns to frame 1 and repeats.
Frame 24 must sit very close to frame 1 so the join is invisible.

=== THE STORY OF THE LOOP ===
A frightened child waits, his machinery wakes up and runs itself through a
self-check without being asked, he talks himself into looking capable, raises
the gun, checks it, and then the confidence drains straight back out of him.
HIS DISCOMFORT IS THE POINT. The confident face in the middle is a performance
and it should not quite fit him.

Draw the FIRST image now: frames 1 to 8. Then stop. I will say "next" for
frames 9 to 16, and "next" again for frames 17 to 24.

=== TWO RULES THAT OVERRIDE EVERYTHING BELOW ===

RULE A — THE GLOWING PARTS MUST ACTUALLY TURN ON AND OFF.
Every light cue in this animation is an EVENT, not an atmosphere. When a frame
says a light is OFF, draw NOTHING there at all — zero pixels, not a dim hint.
When a frame says it is ON, draw it BRIGHT and OBVIOUS, large enough to spot
instantly at a glance.

The gold eye rings especially. They must be COMPLETELY ABSENT in some frames
and CLEARLY, BOLDLY VISIBLE in others. A viewer flicking between two frames
must see them switch on. They can still be translucent enough to see his eye
through the middle, but the RING ITSELF is a bright, thick, unmistakable circle
of pale gold light. Do not make them subtle. Do not make them faint. Subtle is
the exact mistake to avoid here.

RULE B — HIS BODY MOVES IN EVERY SINGLE FRAME.
This is an animation, not a lighting test on a statue. No two frames may share
the same pose. In every frame change at least two of these: the tilt of his
head, the height of his shoulders, his weight between his feet, the angle of
his hanging arms, the position of his ponytail, the angle of the revolver.
Make the movement big enough to see. If two frames look nearly identical,
both are wrong.

=== IMAGE 1 — FRAMES 1 TO 8: AT REST, THE CYBERNETICS WAKE UP ===

FRAME 1 — REST
Pose: standing as in the reference, weight even, shoulders low and slumped.
Head: level but his eyes are cast DOWN and AWAY to one side. Uncomfortable.
Face: eyebrows high and pinched, mouth a small flat line.
Arms: flesh arm down, revolver hanging barrel-down. Burning arm down, hand
open. Third arm hanging behind and beside him, hand open.
Ponytail: hanging straight down.
LIGHTS: GOLD RINGS COMPLETELY ABSENT — draw nothing around his eyes. Red wires
dark, barely a trace. Repulser disc DARK and unlit. Spine nodes dark. Eyes a
dim soft violet. Orange flame low and small.

FRAME 2 — THE BREATH IN
Pose: SHOULDERS LIFT CLEARLY on an intake of breath, chest expanding. His
weight shifts visibly onto his left foot and his hip swings with it.
Head: tilts a little further away, chin dropping.
Face: eyes close to a slit on the breath.
Arms: both hanging arms swing slightly with the weight shift, revolver
swinging a few degrees.
Ponytail: swings out to one side.
LIGHTS: still all off. No rings.

FRAME 3 — THE SPINE FIRES
Pose: shoulders DROP hard on the breath out, body settling lower, weight
coming back to centre.
Head: snaps up to level, a small jolt as the spine fires.
Face: eyes open wide, startled.
Arms: a small jolt through both, revolver bouncing.
Ponytail: swinging back across.
LIGHTS: THE VIOLET SPINE NODES BLAZE ON — bright, obvious violet dots on the
exposed vertebrae at the back of his neck, with a small violet glow around
them. Brightest at the top. Everything else still dark. No rings yet.

FRAME 4 — THE RINGS SNAP ON
Pose: he straightens slightly, head coming up, shoulders squaring a little.
Head: lifts and turns to face forward.
Face: eyes wide.
Arms: revolver settles, the flesh arm lifting an inch from his side.
LIGHTS: THE GOLD RINGS APPEAR, BRIGHT. A clear, thick, bold ring of pale gold
light in front of each eye — unmistakable, instantly visible, with his violet
eye showing through the middle. This is a hard switch from nothing to full.
Spine nodes still lit. Eyes brighten.

FRAME 5 — THE WIRES RUN
Pose: he turns his torso a few degrees toward his flesh arm, head following.
Head: tipped down to watch his own arm.
Face: eyes down, eyebrows up, mouth opening slightly.
Arms: the flesh arm lifts further, elbow bending, bringing the revolver up to
hip height.
LIGHTS: THE RED LATTICE WIRES BLAZE ON along his whole flesh arm, every branch
bright red from shoulder to fingertips, plus the wires on his shin. GOLD RINGS
STILL BRIGHT. Spine nodes lit.

FRAME 6 — THE REPULSER
Pose: he rotates his wrist so the PALM FACES THE VIEWER, arm raised to waist
height, revolver angled across his body.
Head: tilted down and to the side, clearly studying his own hand.
Face: eyes wide and down, mouth open a little. Mildly alarmed by his own body.
LIGHTS: THE REPULSER DISC IN HIS PALM BLAZES ON — a bright pale blue-white
circle with a clean flare around it, large and obvious. Wires still bright.
GOLD RINGS STILL BRIGHT.

FRAME 7 — SHAKING IT OFF
Pose: the arm drops back toward his side, wrist rotating back, shoulders
coming down. Weight shifts onto the other foot.
Head: turning back to centre, chin coming down.
Face: eyes closing briefly, a small wince.
Ponytail: swings the other way.
LIGHTS: THE REPULSER GOES OUT completely. Red wires still bright. Gold rings
beginning to thin but still clearly visible.

FRAME 8 — THE RINGS GO
Pose: settling, shoulders low again, revolver back at his side barrel-down,
weight returning toward centre but not quite there.
Head: level, eyes forward.
Face: eyebrows still up, mouth closed.
LIGHTS: THE GOLD RINGS ARE COMPLETELY GONE — draw nothing around his eyes.
The red wires STAY BRIGHT and lit. Spine nodes settle to a steady low violet
that is still visible. Repulser dark.
```

---

## BATCH 2 — say "next", then paste this

```text

=== IMAGE 2 — FRAMES 9 TO 16: THE BIG ARM CALIBRATES, THEN HE AIMS ===

Same grid, same character size, same baseline as the previous image.

THE BIG RED ARM IS THE STAR OF THIS IMAGE. In the last image it barely moved.
Here it must move A LOT, and the movement must be large and obvious: its hand
opening wide, snapping into a fist, opening again, the whole arm swinging and
tensing. If the red arm looks the same in two frames, both are wrong.

FRAME 9 — THE GRASP SPLAYS
Third arm: THE BIG RED HAND THROWS ITSELF WIDE OPEN. All its dark fingers
snap out straight and stiff and spread as far apart as they go, like a machine
testing its full range. The whole arm straightens and swings slightly away
from his body. This is a big, sudden, mechanical gesture.
Body: a visible jolt runs through him, shoulders twitching up.
Head: he does NOT look at it. Face forward, resigned.
Face: eyebrows up, mouth a flat line. Used to this happening without asking.
Lights: red wires bright, spine nodes low violet, no gold rings, repulser dark.

FRAME 10 — THE FIST
Third arm: THE BIG HAND SLAMS SHUT into a tight, hard fist. Every finger fully
curled in, the fist a solid compact block. The arm tenses, elbow bending in
toward his body, the shoulder plate rising.
Body: a harder jolt. His own shoulders jump and his weight rocks back.
Head: he flinches away from it, head turning aside.
Face: eyes wide, a small wince.
Lights: THE VIOLET SPINE NODES FLASH BRIGHT as the fist closes.

FRAME 11 — RELEASING
Third arm: the fist opens SLOWLY and deliberately, caught mid-way — some
fingers already straight, others still half curled. Not the same shape as
frame 9 or frame 10. The arm lowers back toward his side.
Body: settling from the jolt, shoulders coming down.
Head: turning back to centre.
Face: eyebrows up, eyes forward.
Lights: spine nodes dimming back to low violet.

FRAME 12 — SETTLED
Third arm: hand at a relaxed half-open rest, fingers loose and slightly
curled, arm hanging beside him again. Clearly a different hand shape again.
Body: still, weight even. A small exhale, chest falling.
Head: level.
Face: mouth opens slightly on the breath, then closed.
Lights: steady, wires bright, no rings.

FRAME 13 — THE GUN COMES UP
Flesh arm: the elbow bends hard and the REVOLVER SWINGS UP from his side,
barrel rising forward. Already at hip height, clearly in motion.
Body: a step forward onto his front foot, weight committing, hips turning
square.
Head: turning to face front squarely, chin coming up.
Face: THE CHANGE STARTS. His eyebrows come DOWN out of the worried shape for
the first time in the loop. Mouth firming.
Lights: the red wires on that arm BLAZE brighter with the effort.

FRAME 14 — CHEST HEIGHT
Flesh arm: revolver up at chest height, forearm horizontal, barrel forward.
Body: fully squared, SHOULDERS BACK AND CHEST OUT. He is visibly making
himself bigger and taller than frame 13.
Head: level, facing front.
Face: eyebrows LEVEL now. Jaw set. Mouth a firm straight line.
Lights: THE GOLD RINGS SNAP BACK ON, bright and obvious, same bold rings as
before. Not faint.

FRAME 15 — THE PERFORMANCE
Flesh arm: arm extending further, revolver rising toward eye level.
Body: standing as tall as he can, up slightly on the balls of his feet.
Head: CHIN UP, looking down the barrel.
Face: THE FORCED CONFIDENT FACE. Eyebrows LOW and level, eyes narrowed, mouth
set hard. It is a child's impression of a confident adult and it does not
quite fit his small round face. Something about it should look slightly wrong.
Lights: gold rings bright, eyes burning violet, wires blazing.

FRAME 16 — FULL AIM
Flesh arm: FULLY EXTENDED, revolver out at arm's length, sighting along the
slotted barrel rib. Never longer than his own arm.
Body: braced, back foot planted, leaning slightly into the aim.
Head: chin up, one eye narrowed along the sights.
Face: the confident face at its absolute fullest.
Third arm: hanging, hand open, out of the way.
Lights: EVERYTHING AT MAXIMUM. Gold rings brightest, red wires blazing, the
repulser lit, spine nodes bright violet, the orange flame leaping higher on
the other arm. This is the brightest frame in the entire loop and it should
look it.
```

---

## BATCH 3 — "next" again, then paste this

```text

=== IMAGE 3 — FRAMES 17 TO 24: HE CHECKS THE GUN, AND DEFLATES ===

Same grid, same character size, same baseline as the previous two images.

THIS IMAGE IS ABOUT THE GUN CHECK, AND IT MUST BE UNMISTAKABLE. The big red
arm reaches across, SWINGS THE REVOLVER'S CYLINDER OUT TO THE SIDE, he looks
into the chambers, and it snaps shut. If a viewer cannot see the cylinder
hanging open away from the gun's frame, this image has failed.

FRAME 17 — THE GRASP REACHES
Third arm: THE BIG RED ARM SWINGS FORWARD from behind him in a large obvious
movement, crossing in front of his chest, its big dark fingers opening as
they come toward the revolver. The arm is clearly travelling.
Flesh arm: still extended, revolver still up and aimed.
Head: still up, still sighting.
Face: the confident face still held.
Lights: everything still at maximum, gold rings bright.

FRAME 18 — CRACKED OPEN
Third arm: the big fingers have taken hold of the revolver's CYLINDER and
SWUNG IT OUT TO THE SIDE. Draw the cylinder clearly HINGED OPEN, standing out
away from the gun's frame at an angle, with a visible gap where it left the
body of the gun and the round chamber holes showing. This is the key image of
the whole animation — make it read.
Flesh arm: the revolver has tilted, barrel angling upward, elbow bending so
it comes back toward him.
Head: tipping down and sideways to look into the open cylinder.
Face: THE PERFORMANCE BEGINS TO CRACK. Eyebrows starting to climb.
Lights: gold rings dimming but still visible.

FRAME 19 — COUNTING
Third arm: holding the cylinder open and steady, fingers still on it.
Flesh arm: revolver drawn in close, chambers turned toward his face.
Head: tipped right over, looking straight into the chambers.
Face: THE PERFORMANCE IS GONE. Eyebrows HIGH and pinched, eyes wide and
worried, mouth open. He is counting and he does not like the number.
Lights: THE GOLD RINGS GO COMPLETELY OUT — draw nothing around his eyes. His
eyes dim. The flame drops lower.

FRAME 20 — SNAP SHUT
Third arm: FLICKS the cylinder shut hard, the arm snapping back with the
motion, fingers coming off the gun.
Flesh arm: the revolver jolts with the snap, kicking in his hand.
Body: a visible flinch at the sound, shoulders jumping, head pulling back.
Face: eyes squeezed half shut, a wince.
Lights: SPINE NODES FLASH BRIGHT once on the snap, then nothing else lit but
the wires.

FRAME 21 — WITHDRAWING
Third arm: the big red arm swings back behind him in a large movement,
returning to hang at his right side, hand opening as it goes.
Flesh arm: revolver LOWERING, elbow bending, arm coming down past his chest.
Body: the squared-up stance collapsing, shoulders rolling forward.
Head: chin dropping.
Face: eyebrows high, mouth closed.
Lights: red wires DIMMING in a wave from his fingertips back up to the
shoulder. Repulser dark.

FRAME 22 — SMALLER
Third arm: back at its hanging rest, hand half open.
Flesh arm: revolver nearly at his side, barrel swinging down.
Body: SHOULDERS DROP FULLY. He visibly shrinks — noticeably shorter and
narrower than he was at frame 16. All the height he was holding is gone.
Head: level but low.
Face: eyebrows high and pinched, mouth small. Fully uncomfortable again.
Lights: wires dim and nearly out, flame low, spine nodes low.

FRAME 23 — LOOKING AWAY
Pose: weight settling back onto both feet, a last small shift of the hips.
Flesh arm: revolver hanging barrel-down at his side as in frame 1.
Head: his eyes go back DOWN and AWAY to one side, avoiding everything.
Face: worried, resigned, small.
Ponytail: swinging gently back toward rest.
Lights: red wires almost out, repulser dark, spine nodes very low, eyes back
to a dim soft violet. NO GOLD RINGS.

FRAME 24 — RESET
Exactly the pose and exactly the lighting of FRAME 1, with only the faintest
trace of sway left in the ponytail. Everything off. This frame hands straight
back into frame 1 so the loop joins invisibly.
```

---

## What I check when the three images come back

- **Gold ring pixels per frame.** Must read near zero in frames 1 to 3, 8,
  19 to 24, and high in 4 to 7 and 14 to 18. A flat count across frames means
  the cue did not land.
- **Mean frame-to-frame step above 40.** Under 30 reads as a statue.
- The cylinder visibly hinged open in frame 18.
- The red hand in a different shape in each of frames 9 to 12.
- Colour discipline: orange on the left arm only, red wires on his right side
  only, the Grasp never glowing, teal in the hair only.
- Frame 24 close enough to frame 1 for the loop to join.

---

## BUILT

24 frames cut from three 2x4 grids, per-batch scale corrected, boot-registered,
inverse-step timed to 4,400 ms, looping. Output at
`sprites/cole/cole_idle.webp` and `.gif`, 416 x 420, 24 ANMF frames.

### Measured

| | result |
|---|--:|
| mean frame-to-frame step | **77.2** (was 27.4) |
| batch 1 mean step | 34.1 |
| batch 2 mean step | 100.0 |
| batch 3 mean step | 97.5 |
| loop seam, frame 24 to 1 | 104.3 against a median of 90.1 |
| per-batch scale correction | x1.019, x0.961, x0.998 |
| boot anchor spread before registration | 130 px horizontal |

### Rebuild — jitter, colour and speed

Three complaints, three different causes. Only one was in the encoder.

**Too fast.** 4,400 ms over 24 frames put the active section at 90 to 150 ms
per frame against the cast's 140 to 232. Now 7,200 ms, 300 ms average, with
nothing faster than 190 ms.

**Colour shimmer — in the SOURCE, not the GIF.** A fixed point on his jacket
measured a different colour in all 24 frames, from (52,42,50) to (8,10,6),
and the clip held **327,838 distinct RGB values**. Each sheet was drawn
independently so the flats drift. Two fixes: the GIF now uses one global
palette rather than quantising each frame separately, and the frames
themselves are palette-locked to **72 colours** before encoding, taking the
clip from 327,838 distinct values to 72. See `tools/bb_palette_lock.py`.

**Scale wander — the generator draws each ROW at its own scale.** Figure
height by row ran 450, 448, 429, 450, 422, 423. Correcting per row rather
than per image cut the spread from 12.0% to 7.2% and the frame-to-frame
height jump from 1.5% to 1.0%.

**Registration was already right.** Boot-centroid anchoring was baked off
against lower-body midpoint and against cross-correlation of the lower-body
column profile; it won, planting the feet to a 2.4 px mean jump against 15.0
and 3.8. Smoothing the anchor made it worse, so it is left alone.

### Two things worth knowing
