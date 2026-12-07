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

## Version 3 — keeping it special without the cutting

v2 stripped the idle to a single breath, which solved the cutting but left it
plain. v3 puts three small gestures back, each spread over four to six frames
so there are in-betweens, rather than five large ones crammed into 24 frames.

The technique is the whole point: **small movements drawn across many frames**.
v1 failed because the gestures were large and each frame was a new pose. The
same gestures at smaller amplitude, with in-betweens, read as motion instead.

**1. The big red arm flexes its fingers**, frames 1 to 8. The arm itself never
swings or lifts — only the hand, curling to a loose fist by frame 5 and open
again by frame 8. A limb checking itself.

**2. The eyes flicker to their real colour**, frames 6 to 7 and 13 to 14. The
implant drops for a moment and his natural AMBER-BROWN eyes show through, with
ordinary irises and pupils and no glow at all. The pale gold rings flash into
view on exactly those frames and nowhere else.

**3. He presses the cylinder**, frames 9 to 14. The revolver stays hanging
barrel-down and he never looks at it. Only his thumb moves and the cylinder
turns a notch. An absent-minded habit.

The breath runs underneath all of it, and his feet never move.

The amber comes from his official bust art, where his eyes are amber-brown
before the implant. So the flicker is his real eyes showing through rather
than an invented effect.

---

## THE PROMPT

Attach `sprites/cole/cole_base_new.png`.

```text
You are drawing a LOOPING IDLE ANIMATION for the character in ATTACHED IMAGE 1.

IMAGE 1 is Cole, finished and correct, and the ONLY source of truth for his
design. Copy him exactly: the same chibi proportions, head size, face, teal
hair and ponytail, black tactical clothing and every buckle, boots, and the
same flat cel shading with hard edges and no gradients.

=== HOW THIS ANIMATION MUST MOVE ===

Small movements, drawn across many frames. That is the whole technique.

Three small things happen in this loop. Each one is SPREAD ACROSS FOUR OR FIVE
FRAMES so it flows, instead of happening all at once. The gestures are SMALL
IN SIZE but they are CLEARLY THERE.

NEIGHBOURING FRAMES MUST LOOK ALMOST THE SAME. The change from one frame to
the next is a small step toward the next position, never a jump to it. If a
frame looks clearly different from the frame before it, the movement was too
big and should be split across more frames instead.

THINGS THAT NEVER HAPPEN IN THIS CLIP:
- He NEVER takes a step. His boots stay in exactly the same place throughout.
- He NEVER raises the revolver, never aims it, never points it.
- He NEVER swings the big red arm around or reaches with it.
- His body does not turn, lean or crouch. He stands still and breathes.

=== THE BREATH, UNDERNEATH EVERYTHING ===
One slow breath runs across all sixteen frames and never stops.
- Frames 1 to 6: breathing IN. Shoulders and chest rise a tiny amount per
  frame. A few pixels each time, no more.
- Frames 7 to 9: the top of the breath, barely changing.
- Frames 10 to 16: breathing OUT. Shoulders and chest sink gradually back,
  returning to the frame 1 position so the loop joins invisibly.
The ponytail drifts gently with the breath, a frame or two behind the body.

=== THE THREE THINGS THAT HAPPEN ===

ONE — THE BIG RED ARM FLEXES ITS FINGERS. Frames 1 to 8.
The big red arm KEEPS HANGING exactly where it is. The arm itself does not
swing or lift. Only its HAND moves, and only a little.
- Frame 1: hand hanging open, fingers relaxed and slightly spread.
- Frames 2 to 4: the fingers curl inward GRADUALLY, a little more each frame,
  not yet closed.
- Frame 5: the fingers reach a loose fist. Not a hard clench, just closed.
- Frames 6 to 8: the fingers open again gradually, back to relaxed by frame 8.
That is the entire movement. One slow flex, like a limb checking itself.

TWO — HIS EYES FLICKER TO THEIR REAL COLOUR. Frames 6, 7 and 13, 14.
His eyes normally GLOW VIOLET. Twice in this loop the implant drops for a
moment and you see HIS REAL EYE COLOUR, which is a warm AMBER-BROWN with a
normal round iris, a pupil and a white highlight — ordinary human eyes, not
glowing at all.
- Frame 6: the violet dims and the eyes are HALF-WAY, a muddy violet-amber.
- Frame 7: FULLY AMBER. Ordinary brown eyes. No glow whatsoever. At the same
  moment a THIN PALE GOLD RING flashes into view around each eye, clearly
  visible, then it is gone again.
- Frame 8: back to glowing violet. No gold ring.
- Frame 13: half-way again, violet dimming.
- Frame 14: FULLY AMBER again with the gold rings flashing, same as frame 7.
- Frame 15: back to glowing violet.
Nothing else about his face changes during these flickers. The flicker is in
the eyes only.

THREE — HE PRESSES THE CYLINDER OF THE REVOLVER. Frames 9 to 14.
The revolver STAYS HANGING BARREL-DOWN at his side the entire time. He does
not lift it. He does not look at it. His arm does not move. Only his THUMB
moves, and the cylinder turns.
- Frames 9 to 10: his thumb slides up onto the revolver's cylinder.
- Frames 11 to 12: he PRESSES, and the cylinder ROTATES by a small amount.
  Show the chamber holes shifting position slightly between these frames.
- Frames 13 to 14: the thumb slides back off and settles on the grip again.
An absent-minded habit, done without looking. Small, but visible.

=== HIS FACE ===
Uncomfortable throughout. Eyebrows raised and slightly pinched, mouth a small
flat line. His head drifts slowly: looking down-and-away at frame 1, almost
facing front around frame 8, back to down-and-away by frame 16. A couple of
degrees per frame. One slow blink around frames 3 to 4.

=== THE OTHER LIGHTS, ALL SLOW ===
- The RED LATTICE WIRES in his flesh arm and on his shin pulse once across the
  loop: dimmest at frame 1, brightest around frame 8, dim again by frame 16.
  A little change each frame, never a jump.
- The VIOLET SPINE NODES do the same slow pulse, a few frames offset.
- The REPULSER DISC in his palm stays DIM. It does not fire.
- The ORANGE FLAME on his other arm flickers gently and small, never leaping.
- Gold rings appear ONLY on frames 7 and 14, with the amber eyes. Nowhere else.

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

Draw the FIRST image now: frames 1 to 8 — the breath in, the red hand flexing
closed and open, the blink, and the first amber eye flicker at frames 6 and 7.
Then stop. I will say "next" for frames 9 to 16.

Remember: small movements, spread across several frames each. Neighbouring
frames should look almost the same.
```

## Acceptance checks

- **Silhouette step median between 25 and 45, nothing above 70.** v1 ran 55
  median and 110 max, which is what read as cutting.
- Coefficient of variation under 0.35.
- Figure height spread under 5% across both rows.
- Boot centroid jump under 3 px after registration.
- Amber eyes present on exactly frames 7 and 14, gold rings on those two
  frames only.
