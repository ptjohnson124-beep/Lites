# Cole — idle, version 2

## Why version 1 is being replaced

Measured on the 24-frame build:

| | Cole v1 | a normal cast idle |
|---|--:|--:|
| silhouette step, median | **55.2** | 25 to 45 |
| silhouette step, max | **109.8** | under 70 |
| coefficient of variation | **0.50** | under 0.35 |
| transitions reading as cuts | 2 | 0 |
| transitions reading as held | 8 | few |

Consecutive poses sit about twice as far apart as a normal idle, which is why
it reads as cutting rather than moving, and the rhythm lurches between eight
near-frozen frames and sixteen large jumps.

The cause was an instruction in the v1 brief. After the first batch came back
static, the rewrite said "no two frames may share a pose, make the movement
big enough to see". That fixed the stiffness and overshot into cutting. For an
idle the opposite is true: neighbouring frames should be nearly identical, and
smoothness comes from small increments rather than from every frame being
different.

The deeper problem is content. 24 frames cannot carry five acts — waking,
calibrating, aiming, checking, deflating — so every frame became a new pose
instead of a step toward one.

## What changes

**One idea, not five.** He stands there, uncomfortable, and takes one slow
breath while his cybernetics idle. No gun raise, no aiming, no ammunition
check, no arm calibration, no gold rings. His feet never move.

**16 frames, two images.** One breath in, one breath out.

**The brief now asks for tiny increments explicitly**, and states that two
neighbouring frames looking nearly the same is the correct outcome.

**Rows must match in scale.** v1's generator drew each row at its own scale,
giving a 12% height spread. The brief now calls that out directly.

## The v1 frames are not wasted

Frames 13 to 24 are him raising LAST WORD, sighting along it, cracking the
cylinder and lowering it. That is a ranged attack, not an idle. It should
become his `attack` or `ranged` clip rather than being thrown away.

## Version 4 — state tables instead of adjectives

v3's batch 1 landed the blink, the amber eye flicker and the red hand flex.
Measured: figure height spread 0.7% across both rows, step CoV 0.19, no
cutting. But three elements came back dead:

| element | measured across 8 frames |
|---|---|
| orange flame | area 1180 to 1287, **2.8% change frame to frame** |
| revolver | centroid moved **1.7 px horizontally, 6.2 px vertically, total** |
| red lattice wires | 285 to 430 but unpatterned — noise, not a pulse |

The cause is the same mistake made four times in this clip. The brief said the
flame "flickers gently and small, never leaping", the gun "stays hanging
barrel-down, his arm does not move", and the wires "pulse, never in a jump".
The gold rings failed the same way three times running, from "faint and
see-through".

**Describing restraint produces nothing.** Every adjective of subtlety in
these briefs has come back as zero movement.

So v4 replaces adjectives with per-frame state tables. The flame gets an
explicit shape for each of the sixteen frames — how many tongues, how tall,
which way they lean, how many embers. The revolver gets a swing angle in
degrees per frame, since it hangs from his hand like a pendulum and should
move with the breath while the arm stays still. The wires and spine nodes get
a brightness number from 1 to 10 per frame. The hand gets a named finger
position per frame.

The gold rings are dropped. Three attempts, three failures, and the amber eye
flicker already carries that beat better than a ring would.

---

## THE PROMPT — frames 1 to 8

Attach `sprites/cole/cole_base_new.png`.

```text
You are drawing a LOOPING IDLE ANIMATION for the character in ATTACHED IMAGE 1.

IMAGE 1 is Cole, finished and correct, and the ONLY source of truth for his
design. Copy him exactly: the same chibi proportions, head size, face, teal
hair and ponytail, black tactical clothing and every buckle, boots, and the
same flat cel shading with hard edges and no gradients.

=== HOW TO READ THIS BRIEF ===

Every frame below lists the EXACT STATE of each moving part for that frame.
Draw the state listed. Do not average them out, do not keep anything "subtle",
and do not leave anything the same because it seems minor. If a part is listed
with a different value in frame 4 than in frame 3, it MUST visibly differ.

The parts that move every single frame are: THE FLAME, THE REVOLVER, THE RED
WIRES. None of them may ever be identical between two neighbouring frames.

What stays fixed: his boots never move, his body never turns or leans, he
never takes a step, and he never raises the revolver.

=== THE FLAME — IT IS DIFFERENT IN EVERY FRAME ===
The orange flame on his left arm (viewer's right). I describe its exact shape
per frame. Flames never repeat, so neither does this.
  f1: THREE separate tongues. Tallest reaches his shoulder. Tips point up.
  f2: TWO tongues, the middle two merged. Tallest now reaches his ear. One
      small ember detached above it.
  f3: FOUR short stubby tongues, none higher than his elbow. No embers.
  f4: TWO tall thin tongues, tallest above his head, leaning to the right.
  f5: ONE broad tongue, wide at the base, reaching his shoulder, leaning left.
  f6: THREE tongues again but all leaning right, tallest at his ear. Two
      embers floating off.
  f7: TWO stubby tongues at elbow height and one thin spike above the head.
  f8: THREE tongues, tallest at his shoulder, upright, one ember. Close to f1
      but NOT identical.

=== THE REVOLVER — IT SWINGS ===
He holds it loosely, barrel-down, and it hangs like a pendulum from his hand,
swinging as he breathes. The ARM does not move. Only the gun's ANGLE changes.
Measure the angle from straight down:
  f1: 0 degrees, straight down.
  f2: 4 degrees, barrel swung forward.
  f3: 7 degrees forward. The furthest forward it goes.
  f4: 5 degrees forward.
  f5: 1 degree forward, nearly vertical.
  f6: 3 degrees BACKWARD, barrel swung behind his leg.
  f7: 5 degrees backward. The furthest back it goes.
  f8: 2 degrees backward, returning toward vertical.
The swing must be visible. The barrel tip should move a clear distance
between frames, roughly the width of his boot from f3 to f7.

=== THE RED WIRES — BRIGHTNESS BY FRAME ===
The lattice wires under the skin of his flesh arm, and the ones on his shin.
Draw them at this brightness, where 1 is barely visible dark red and 10 is
blazing bright red-white:
  f1: 3    f2: 5    f3: 7    f4: 9
  f5: 10   f6: 8    f7: 5    f8: 3
At 10 the wires are thick, bright and obvious. At 3 they are thin dark lines.
The difference between f1 and f5 must be dramatic.

=== THE VIOLET SPINE NODES — BRIGHTNESS BY FRAME ===
Same 1 to 10 scale, offset from the wires:
  f1: 6    f2: 4    f3: 2    f4: 2
  f5: 4    f6: 7    f7: 9    f8: 8

=== THE BIG RED ARM'S HAND ===
The arm keeps hanging. Only the fingers move.
  f1: fully open, fingers spread.
  f2: fingers a quarter curled.
  f3: fingers half curled.
  f4: fingers three-quarters curled.
  f5: closed into a loose fist.
  f6: fingers half open again.
  f7: fingers three-quarters open.
  f8: fully open, fingers spread, as f1.

=== HIS EYES ===
  f1: glowing violet.   f2: glowing violet.
  f3: eyes half closed, violet.
  f4: eyes FULLY CLOSED. A blink.
  f5: open, glowing violet.
  f6: HALF AMBER. The violet dropping out, a muddy violet-amber.
  f7: FULLY AMBER. Ordinary warm brown eyes, round iris, pupil, white
      highlight, NO GLOW AT ALL.
  f8: back to glowing violet.
No gold rings anywhere. Do not draw them.

=== THE BREATH ===
Shoulders and chest rise a little each frame from f1 to f6, hold at f7, and
begin to sink at f8. The ponytail drifts with it, a frame behind.

=== HIS FACE ===
Uncomfortable throughout: eyebrows raised and slightly pinched, mouth a small
flat line. His head turns slowly from looking down-and-away at f1 toward
almost facing front by f8. A couple of degrees per frame.

=== HIS PARTS ===
- RIGHT ARM (viewer's left): FLESH arm, brown skin, thin red lattice wires
  under the skin, dim repulser disc in the palm, holding the revolver
  barrel-down. Hangs at his side.
- LEFT ARM (viewer's right): dark scorched prosthetic, orange heat seams, a
  small orange flame. Hangs at his side, unmoving.
- THIRD ARM: the big red arm on his upper back hanging down his right side.
  Only its fingers move, per THING ONE.
- Teal appears only in his hair.

=== LAYOUT ===
- ONE image, EXACTLY EIGHT frames, as a GRID: FOUR ACROSS, TWO ROWS DOWN.
- READING ORDER: left to right along the TOP row, then the BOTTOM row.
- All eight cells exactly the same width and height.
- CRITICAL: draw BOTH ROWS AT EXACTLY THE SAME SCALE. His head must be the
  same size in the bottom row as in the top row. Rows drawn at different
  scales make him pulse in size, which ruins the animation.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no checkerboard, no fill,
  no gradient, no ground shadow, no glow behind him, no cell borders.
- Each figure AT LEAST 420 PIXELS TALL, roughly 2,000 x 1,200 overall.
- His feet on one shared baseline, identical in both rows.
- NOTHING touches a cell edge. No frame numbers, labels, borders or text.
- FLAT CEL SHADING, three tones per material maximum, hard edges, no
  gradients, no texture, no metallic sheen.
- BANNED: pixel art, voxel art, 8-bit, 16-bit, retro looks, painterly or
  airbrushed rendering, photorealism, 3D render look.

Draw the FIRST image now: frames 1 to 8. Then stop. I will say "next" for frames 9 to 16.
```

---

## BATCH 2 — say "next", then paste this

```text
Now frames 9 to 16. Same grid, same character size, same baseline, same rules.
Every value below is the exact state for that frame. Nothing stays identical
between neighbouring frames.

=== THE FLAME — EXACT SHAPE PER FRAME ===
  f9:  TWO tongues, tallest at his shoulder, leaning left.
  f10: FOUR short tongues at elbow height, one ember above.
  f11: ONE tall narrow tongue reaching above his head, upright.
  f12: THREE tongues, middle tallest at his ear, two embers off the top.
  f13: TWO broad tongues at shoulder height, leaning right.
  f14: FIVE small stubby tongues, none above the elbow.
  f15: TWO tongues, tallest at his ear, upright, one ember.
  f16: THREE tongues, tallest at his shoulder, upright, one ember. Close to
       frame 1 for the loop, but drawn fresh.

=== THE REVOLVER — THE CYLINDER PRESS ===
The gun keeps hanging barrel-down and keeps swinging, AND his thumb works the
cylinder. Both happen at once. He never lifts it and never looks at it.

Swing angle, measured from straight down:
  f9: 0 deg    f10: 3 deg forward   f11: 5 deg forward   f12: 3 deg forward
  f13: 0 deg   f14: 3 deg back      f15: 5 deg back      f16: 2 deg back

The thumb and cylinder:
  f9:  thumb on the grip. Cylinder at rest. Draw the chamber holes clearly.
  f10: thumb lifted off the grip, moving up toward the cylinder.
  f11: thumb ON the cylinder, resting against it, not yet pushing.
  f12: thumb PUSHES. The cylinder has rotated roughly a sixth of a turn — the
       chamber holes are visibly in different positions than in f11.
  f13: thumb still pushing. Cylinder rotated a further sixth of a turn. The
       holes have moved again.
  f14: thumb easing off. Cylinder stops. Holes in their new position.
  f15: thumb sliding back down toward the grip.
  f16: thumb back on the grip, as f9.
The rotation must be visible. Between f11 and f13 the chamber holes travel a
clear distance around the cylinder face.

=== THE RED WIRES — BRIGHTNESS BY FRAME, 1 to 10 ===
  f9: 4    f10: 6   f11: 8   f12: 10
  f13: 8   f14: 6   f15: 4   f16: 3
At 10 thick and blazing, at 3 thin dark lines. f12 and f16 must look very
different from each other.

=== THE VIOLET SPINE NODES — 1 to 10 ===
  f9: 6    f10: 4   f11: 3   f12: 2
  f13: 4   f14: 6   f15: 7   f16: 6

=== THE BIG RED ARM'S HAND ===
It hangs. Only the fingers move, one slow flex, opposite phase to last time:
  f9: open.   f10: a quarter curled.   f11: half curled.   f12: half curled.
  f13: three-quarters curled.   f14: loose fist.
  f15: half open.   f16: fully open, as f1.

=== HIS EYES ===
  f9: glowing violet.    f10: glowing violet.
  f11: glowing violet.   f12: glowing violet.
  f13: HALF AMBER, the violet dropping out.
  f14: FULLY AMBER. Ordinary warm brown eyes, round iris, pupil, white
       highlight, NO GLOW AT ALL.
  f15: back to glowing violet.
  f16: glowing violet.
No gold rings anywhere.

=== THE BREATH ===
Shoulders and chest sink gradually from f9 through f14, then settle, reaching
exactly the frame 1 position by f16 so the loop joins invisibly. The ponytail
follows a frame behind.

=== HIS FACE ===
Uncomfortable throughout. His head turns slowly back from almost facing front
at f9 to looking down-and-away by f16. One slow blink across f11 and f12:
half closed at f11, fully closed at f12.
```

## Acceptance checks

- **Flame area varies more than 25% frame to frame.** It was 2.8%.
- **Revolver barrel tip travels a visible distance** between the furthest
  forward and furthest back frames. It moved 1.7 px total.
- **Red wire brightness follows the 1-to-10 curve**, dimmest and brightest
  frames obviously different.
- Figure height spread under 5% across both rows.
- Amber eyes on frames 7 and 14 only, no gold rings anywhere.


---

## Version 5 — secondary motion

The idle is keyed and working at 212 ms per frame. This section adds physical
weight, and it belongs in every clip from here on, not just the idle.

It cannot be added after the fact. The frames are flat drawings with no rig, so
there is nothing to attach cloth to, and warping them would smear the art. It
goes in the brief, the same way the flame and the revolver did.

**The whole effect is lag.** A ponytail that swings in the same frame as the
head reads as a rigid prop. The same ponytail swinging one frame later reads as
having mass. Nothing else about the drawing changes.

Three principles, expressed as numbers rather than adjectives, since adjectives
have produced nothing every time in this project:

- **Drag** — soft parts start moving a frame after the body.
- **Follow-through** — they overshoot and settle after the body has stopped.
- **Weight** — the ponytail lags two frames, straps and hem lag one.

A limit worth stating: he wears a fitted tactical jacket, so there is not much
loose cloth on him. The soft elements available are the ponytail, the loose
strap ends, the jacket hem and the hip pouches. That is enough for real
secondary motion but it is not a coat or a cape.

```text
=== SECONDARY MOTION: WEIGHT, DRAG AND FOLLOW-THROUGH ===

Everything soft on him has WEIGHT, so it does NOT move at the same time as his
body. It starts LATE and it arrives LATE. This one rule is what makes the
animation feel physical instead of like a paper cut-out being tilted.

THE LAG RULE. When his body moves in a frame, his ponytail, his jacket hem,
his loose strap ends and his hip pouches do NOT follow in that same frame.
They follow ONE FRAME LATER. The ponytail's tip follows TWO frames later than
his head, because it is the heaviest and longest thing on him.

So if his shoulders swing left in frame 5, the ponytail is still hanging where
it was. It swings left in frame 6. Its tip is still catching up in frame 7.

FOLLOW-THROUGH. When his body stops, the soft parts do not stop with it. They
overshoot slightly, then settle back over the next frame or two. A ponytail
that stops dead the instant the head stops looks like a stick.

=== THE WEIGHT SHIFT, WHICH DRIVES EVERYTHING ===
He is standing still, but he is not frozen. His weight rocks slowly from one
foot to the other and back across the loop. His boots never move; only his
hips and his balance do.

Hip offset from centre, in pixels, where positive is toward the viewer's right:
  f1:  0    f2: +2    f3: +4    f4: +5
  f5: +4    f6: +2    f7:  0    f8: -2
  f9: -4    f10: -5   f11: -4   f12: -2
  f13: 0    f14: +2   f15: +2   f16: +1
His shoulders lean slightly the OPPOSITE way to his hips, the way a person
standing counterbalances. A few pixels, never more.

=== THE BREATH, IN PIXELS ===
Shoulder height above the frame 1 position, in pixels:
  f1: 0    f2: +2    f3: +4    f4: +6
  f5: +7   f6: +8    f7: +8    f8: +7
  f9: +5   f10: +3   f11: +1   f12: 0
  f13: -1  f14: -1   f15: 0    f16: 0
His chest widens very slightly as it rises. At f6 to f7 the top of the breath
is held and the shoulders barely change. The small dip at f13 to f14 is the
bottom of the exhale, where he sinks just below his resting height before
settling back.

=== THE PONYTAIL — IT LAGS THE HEAD BY TWO FRAMES ===
Its angle from vertical, positive swinging toward the viewer's right:
  f1:  0    f2:  0    f3: +2    f4: +4
  f5: +6    f6: +6    f7: +4    f8: +2
  f9:  0    f10: -2   f11: -5   f12: -6
  f13: -5   f14: -3   f15: -1   f16: 0
Notice it is still at 0 in frame 2 while his hips have already moved, and it
is still swinging left in frame 13 after his hips have come back. That delay
is the point. It should also bend along its length rather than staying
straight: the base follows first and the tip arrives last, so it curves.

=== THE JACKET HEM AND THE STRAPS — ONE FRAME BEHIND ===
The loose ends of his chest harness and waist straps, and the bottom hem of
his jacket, swing one frame after his hips. Small movements, two or three
pixels, but they must be visibly out of step with the body. The hip pouch and
the book sway gently on their straps, also one frame behind.

=== WHAT DOES NOT HAVE WEIGHT ===
His three arms are metal, bone and machine. They do NOT drift or swing on
their own. They hang where they hang. Only the soft things lag.
```

Paste this block into the idle brief after the state tables, and keep the same
two-image structure. Frames 9 to 16 carry the second half of every table.


---

## Version 5 prompt — the idle with secondary motion

Attach `sprites/cole/cole_base_new.png`. Paste batch 1, say "next", paste
batch 2.

The physics is woven into the frame tables rather than bolted on at the end,
so the hip offset, breath and ponytail angle sit alongside the flame, gun and
light tables. The tables deliberately disagree with each other in several
frames, and the brief says so outright, because that disagreement is the
effect. The ponytail is still at 0 in frame 2 while the hips have moved, and
still swinging left at frame 13 after the hips have returned.

### BATCH 1 — frames 1 to 8

```text
You are drawing a LOOPING IDLE ANIMATION for the character in ATTACHED IMAGE 1.

IMAGE 1 is Cole, finished and correct, and the ONLY source of truth for his
design. Copy him exactly: the same chibi proportions, head size, face, teal
hair and ponytail, black tactical clothing and every buckle, boots, and the
same flat cel shading with hard edges and no gradients.

===============================================================
HOW TO READ THIS BRIEF
===============================================================
Every moving part has its own table below giving its EXACT STATE in every
frame. Draw the state listed. Do not average them out, do not keep anything
"subtle", and do not tidy them into agreement with each other. Several tables
deliberately DISAGREE with each other in the same frame — that disagreement is
what makes the animation feel physical, and removing it ruins the whole thing.

What never changes: his boots stay in exactly the same place, he never takes a
step, he never raises the revolver, he never aims, and the big red arm never
swings or reaches.

===============================================================
1. THE WEIGHT SHIFT — this drives everything else
===============================================================
He stands still but is not frozen. His weight rocks from one foot to the
other. His boots do not move; only his hips and balance do.

Hip offset from centre in pixels, positive toward the viewer's right:
  f1: 0    f2: +2    f3: +4    f4: +5
  f5: +4   f6: +2    f7: 0     f8: -2
His shoulders lean slightly the OPPOSITE way to his hips, a few pixels only,
the way a person counterbalances when standing.

===============================================================
2. THE BREATH — in pixels
===============================================================
Shoulder height above the frame 1 position:
  f1: 0    f2: +2    f3: +4    f4: +6
  f5: +7   f6: +8    f7: +8    f8: +7
His chest widens very slightly as it rises. Frames 6 and 7 are the top of the
breath held, so the shoulders barely change between them.

===============================================================
3. THE PONYTAIL — IT LAGS THE HEAD BY TWO FRAMES
===============================================================
This is the single most important thing in the brief. Everything soft on him
has WEIGHT, so it starts moving LATE and arrives LATE.

Ponytail angle from vertical, positive swinging toward the viewer's right:
  f1: 0    f2: 0     f3: +2    f4: +4
  f5: +6   f6: +6    f7: +4    f8: +2

Look at frame 2: his hips have already moved to +2 but the ponytail is STILL
AT 0. It has not caught up yet. That delay is the entire effect. If the
ponytail moves in the same frame as his body, he looks like a stiff plastic
figure being tilted. One frame late and he has mass.

The ponytail also BENDS along its length rather than staying straight: the
base swings first and the tip arrives last, so it curves through the motion.

===============================================================
4. THE STRAPS, HEM AND POUCHES — ONE FRAME BEHIND
===============================================================
The loose ends of his chest harness and waist straps, the bottom hem of his
jacket, and the pouch and book on his hip all swing ONE FRAME AFTER his hips.
Small movements, two or three pixels, but visibly out of step with his body.

HIS THREE ARMS DO NOT HAVE WEIGHT. They are metal, bone and machine. They do
not drift or swing on their own. Only soft things lag.

===============================================================
5. THE FLAME — A DIFFERENT FIRE IN EVERY FRAME
===============================================================
The orange flame on his left arm, on the viewer's right:
  f1: THREE separate tongues. Tallest reaches his shoulder. Tips point up.
  f2: TWO tongues, the middle two merged. Tallest reaches his ear. One small
      ember detached above it.
  f3: FOUR short stubby tongues, none higher than his elbow. No embers.
  f4: TWO tall thin tongues, tallest above his head, leaning right.
  f5: ONE broad tongue, wide at the base, reaching his shoulder, leaning left.
  f6: THREE tongues all leaning right, tallest at his ear. Two embers floating.
  f7: TWO stubby tongues at elbow height and one thin spike above the head.
  f8: THREE tongues, tallest at his shoulder, upright, one ember. Close to f1
      but NOT identical.

===============================================================
6. THE REVOLVER — IT SWINGS LIKE A PENDULUM
===============================================================
He holds it loosely barrel-down and it hangs from his hand. His ARM does not
move; only the gun's ANGLE changes. It also swings one frame behind his hips,
because it has weight too.

Angle from straight down, positive barrel swung forward:
  f1: 0    f2: 0     f3: +4    f4: +7
  f5: +5   f6: +1    f7: -3    f8: -5
The barrel tip must travel a clear distance, roughly the width of his boot,
between frame 4 and frame 8.

===============================================================
7. THE RED LATTICE WIRES — BRIGHTNESS 1 TO 10
===============================================================
The wires under the skin of his flesh arm and on his shin:
  f1: 3    f2: 5    f3: 7    f4: 9
  f5: 10   f6: 8    f7: 5    f8: 3
At 10 they are thick, bright and obvious. At 3 they are thin dark lines. The
difference between f1 and f5 must be dramatic.

===============================================================
8. THE VIOLET SPINE NODES — BRIGHTNESS 1 TO 10
===============================================================
  f1: 6    f2: 4    f3: 2    f4: 2
  f5: 4    f6: 7    f7: 9    f8: 8

===============================================================
9. THE BIG RED ARM'S HAND
===============================================================
The arm keeps hanging. Only the fingers move.
  f1: fully open, fingers spread.      f5: closed into a loose fist.
  f2: fingers a quarter curled.        f6: fingers half open again.
  f3: fingers half curled.             f7: fingers three-quarters open.
  f4: fingers three-quarters curled.   f8: fully open, as f1.

===============================================================
10. HIS EYES
===============================================================
  f1: glowing violet.          f5: open, glowing violet.
  f2: glowing violet.          f6: HALF AMBER, the violet dropping out.
  f3: eyes half closed.        f7: FULLY AMBER. Ordinary warm brown eyes,
  f4: eyes FULLY CLOSED.           round iris, pupil, white highlight,
      A blink.                     NO GLOW AT ALL.
                               f8: back to glowing violet.
No gold rings anywhere. Do not draw them.

===============================================================
11. HIS FACE
===============================================================
Uncomfortable throughout: eyebrows raised and slightly pinched, mouth a small
flat line. His head turns slowly from looking down-and-away at f1 toward
almost facing front by f8, a couple of degrees per frame.

===============================================================
LAYOUT
===============================================================
- ONE image, EXACTLY EIGHT frames, as a GRID: FOUR ACROSS, TWO ROWS DOWN.
- READING ORDER: left to right along the TOP row, then the BOTTOM row.
- All eight cells exactly the same width and height.
- CRITICAL: draw BOTH ROWS AT EXACTLY THE SAME SCALE. His head must be the
  same size in the bottom row as in the top row.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no checkerboard, no fill,
  no gradient, no ground shadow, no glow behind him, no cell borders.
- Each figure AT LEAST 420 PIXELS TALL, roughly 2,000 x 1,200 overall.
- His feet on one shared baseline, identical in both rows.
- NOTHING touches a cell edge. No frame numbers, labels, borders or text.
- FLAT CEL SHADING, three tones per material maximum, hard edges, no
  gradients, no texture, no metallic sheen.
- BANNED: pixel art, voxel art, 8-bit, 16-bit, retro looks, painterly or
  airbrushed rendering, photorealism, 3D render look.

Draw the FIRST image now: frames 1 to 8. Then stop. I will say "next" for
frames 9 to 16.
```

### BATCH 2 — say "next", then paste this

```text
Now frames 9 to 16. Same grid, same character size, same baseline, same rules.
Every table continues. Tables still deliberately disagree with each other in
the same frame — keep that disagreement.

1. HIP OFFSET, pixels, positive toward the viewer's right:
   f9: -4   f10: -5   f11: -4   f12: -2
   f13: 0   f14: +2   f15: +2   f16: +1
   Shoulders counterbalance the opposite way, a few pixels.

2. THE BREATH, shoulder height above the frame 1 position:
   f9: +5   f10: +3   f11: +1   f12: 0
   f13: -1  f14: -1   f15: 0    f16: 0
   The dip at f13 and f14 is the bottom of the exhale, where he sinks just
   below his resting height before settling back for the loop.

3. THE PONYTAIL, angle from vertical, LAGGING THE BODY BY TWO FRAMES:
   f9: 0    f10: -2   f11: -5   f12: -6
   f13: -5  f14: -3   f15: -1   f16: 0
   Look at frame 13: his hips have already returned to 0 but the ponytail is
   STILL swinging left at -5. It has not caught up. Keep that. It bends along
   its length, base first and tip last.

4. STRAPS, HEM AND POUCHES: one frame behind his hips, two or three pixels.
   The three arms still do not drift. Only soft things lag.

5. THE FLAME, a different fire every frame:
   f9:  TWO tongues, tallest at his shoulder, leaning left.
   f10: FOUR short tongues at elbow height, one ember above.
   f11: ONE tall narrow tongue reaching above his head, upright.
   f12: THREE tongues, middle tallest at his ear, two embers off the top.
   f13: TWO broad tongues at shoulder height, leaning right.
   f14: FIVE small stubby tongues, none above the elbow.
   f15: TWO tongues, tallest at his ear, upright, one ember.
   f16: THREE tongues, tallest at his shoulder, upright, one ember. Close to
        frame 1 for the loop but drawn fresh.

6. THE REVOLVER. It keeps swinging AND his thumb works the cylinder. Both at
   once. He never lifts it and never looks at it.
   Angle from straight down, positive barrel forward:
   f9: -3   f10: 0    f11: +3   f12: +5
   f13: +3  f14: 0    f15: -2   f16: -1
   The thumb and cylinder:
   f9:  thumb on the grip, cylinder at rest, chamber holes drawn clearly.
   f10: thumb lifted off the grip, moving up toward the cylinder.
   f11: thumb ON the cylinder, resting against it, not yet pushing.
   f12: thumb PUSHES. The cylinder has rotated about a sixth of a turn — the
        chamber holes are visibly in different positions than f11.
   f13: thumb still pushing. Rotated a further sixth. The holes move again.
   f14: thumb easing off. Cylinder stops in its new position.
   f15: thumb sliding back down toward the grip.
   f16: thumb back on the grip, as f9.
   The rotation must be visible: between f11 and f13 the chamber holes travel
   a clear distance around the cylinder face.

7. THE RED LATTICE WIRES, brightness 1 to 10:
   f9: 4    f10: 6   f11: 8   f12: 10
   f13: 8   f14: 6   f15: 4   f16: 3

8. THE VIOLET SPINE NODES, brightness 1 to 10:
   f9: 6    f10: 4   f11: 3   f12: 2
   f13: 4   f14: 6   f15: 7   f16: 6

9. THE BIG RED ARM'S HAND. Still hanging, only fingers move:
   f9: open.                    f13: three-quarters curled.
   f10: a quarter curled.       f14: loose fist.
   f11: half curled.            f15: half open.
   f12: half curled.            f16: fully open, as f1.

10. HIS EYES:
   f9: glowing violet.    f13: HALF AMBER, the violet dropping out.
   f10: glowing violet.   f14: FULLY AMBER. Ordinary warm brown eyes, round
   f11: half closed.           iris, pupil, white highlight, NO GLOW AT ALL.
   f12: FULLY CLOSED.     f15: back to glowing violet.
        A blink.          f16: glowing violet.
   No gold rings anywhere.

11. HIS FACE. Uncomfortable throughout. His head turns slowly back from almost
    facing front at f9 to looking down-and-away by f16.

Frame 16 must sit very close to frame 1 in pose and lighting so the loop joins
invisibly.
```

### What I check

- **Ponytail lag.** Its angle must trail the hip offset by about two frames.
  If they move together, the effect failed and nothing else matters.
- Flame area varying more than 25% frame to frame.
- Revolver barrel tip travelling visibly between its extremes.
- Figure height spread under 5% across both rows.
- Cylinder holes visibly rotated between frames 11 and 13.
- Amber eyes on frames 7 and 14 only.
