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

---

## THE PROMPT

Attach `sprites/cole/cole_base_new.png`.

```text
You are drawing a QUIET IDLE ANIMATION for the character in ATTACHED IMAGE 1.

IMAGE 1 is Cole, finished and correct, and the ONLY source of truth for his
design. Copy him exactly: the same chibi proportions, head size, face, teal
hair and ponytail, black tactical clothing and every buckle, boots, and the
same flat cel shading with hard edges and no gradients.

=== THE SINGLE MOST IMPORTANT RULE: TINY INCREMENTS ===

This is a QUIET, LOOPING, BARELY-MOVING idle. It plays over and over while
nothing is happening, so it must be SMOOTH and almost unnoticeable.

EVERY FRAME MUST LOOK ALMOST IDENTICAL TO THE FRAME BEFORE IT.

The movement between two neighbouring frames should be so small that you have
to look twice to see it — a few pixels of shoulder, a slight tilt of the head,
the ponytail drifting. Think of it as ONE slow breath spread across all
sixteen frames, not sixteen different poses.

DO NOT give each frame its own distinct pose. DO NOT make big changes between
frames. If two neighbouring frames look nearly the same, THAT IS CORRECT.
If a frame looks clearly different from the one before it, it is WRONG.

He never takes a step. His feet stay planted in exactly the same place in all
sixteen frames. He never raises his arms. He never aims. He never lifts the
gun. The revolver stays hanging barrel-down at his side throughout.

=== WHAT ACTUALLY HAPPENS, AND IT IS VERY LITTLE ===

He stands there, uncomfortable, and breathes. His cybernetics idle quietly in
the background. That is the whole animation.

ONE SLOW BREATH across the sixteen frames:
- Frames 1 to 5: he breathes IN. Shoulders and chest rise very gradually, a
  tiny amount per frame. His head lifts a few pixels.
- Frames 6 to 8: the top of the breath. Barely any change at all between these
  three frames.
- Frames 9 to 14: he breathes OUT. Shoulders and chest sink gradually, a tiny
  amount per frame, settling slightly lower than where they started.
- Frames 15 to 16: settling back toward frame 1 so the loop joins invisibly.

ALONGSIDE THAT, three small things, each spread gently across several frames:

1. A SLOW BLINK around frames 4 to 7. His eyes close over two frames and open
   over two frames. Nothing else changes while he blinks.

2. HIS HEAD DRIFTS. Over the sixteen frames his head turns very slowly from
   looking slightly down-and-away, to almost facing front around frame 9, and
   back to down-and-away by frame 16. A few degrees per frame. He is avoiding
   eye contact and keeps drifting back to it.

3. THE PONYTAIL SWAYS once, gently, following the body a frame or two behind.

=== THE LIGHTS BREATHE TOO. SLOWLY. ===
Nothing switches on or off sharply in this clip. Everything fades gradually.

- The RED LATTICE WIRES in his flesh arm and on his shin pulse once across the
  whole loop: dimmest at frame 1, gradually brightening to their brightest
  around frame 8, gradually dimming back by frame 16. Change a little each
  frame, never in a jump.
- The VIOLET SPINE NODES do the same slow pulse, offset a few frames later.
- The REPULSER DISC in his palm stays DIM the whole time. It does not fire.
- NO GOLD EYE RINGS AT ALL in this clip. Do not draw them.
- The ORANGE FLAME on his other arm flickers gently, small, never leaping.
- His violet eyes stay a steady soft glow throughout.

=== HIS PARTS ===
- RIGHT ARM (viewer's left): his FLESH arm, brown skin, thin red lattice wires
  under the skin, a dim repulser disc in the palm, holding the revolver
  barrel-down. Hangs at his side, unmoving except for the breath.
- LEFT ARM (viewer's right): dark scorched prosthetic with orange heat seams
  and a small orange flame. Hangs at his side.
- THIRD ARM: the big red arm on his upper back, hanging down his right side,
  hand open. IT DOES NOT MOVE IN THIS CLIP. It just hangs.
- Teal appears only in his hair.

=== LAYOUT ===
- ONE image, EXACTLY EIGHT frames, as a GRID: FOUR ACROSS, TWO ROWS DOWN.
- READING ORDER: left to right along the TOP row, then the BOTTOM row.
- All eight cells exactly the same width and height.
- CRITICAL: draw BOTH ROWS AT EXACTLY THE SAME SCALE. His head must be the
  same size in the bottom row as in the top row. Rows drawn at different
  scales make the character pulse in size, which ruins the animation.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no checkerboard, no fill,
  no gradient, no ground shadow, no glow behind him, no cell borders.
- Each figure AT LEAST 420 PIXELS TALL, roughly 2,000 x 1,200 overall.
- His feet on one shared baseline, identical in both rows.
- NOTHING touches a cell edge. No frame numbers, labels, borders or text.
- FLAT CEL SHADING, three tones per material maximum, hard edges, no
  gradients, no texture, no metallic sheen.
- BANNED: pixel art, voxel art, 8-bit, 16-bit, retro looks, painterly or
  airbrushed rendering, photorealism, 3D render look.

Draw the FIRST image now: frames 1 to 8, the breath in and the blink. Then
stop. I will say "next" for frames 9 to 16, the breath out and the settle.

Remember: neighbouring frames should be almost indistinguishable.
```

## Acceptance checks

- **Silhouette step median between 25 and 45, nothing above 70.** This is the
  check that v1 failed and the whole point of the rewrite.
- Coefficient of variation under 0.35.
- Figure height spread under 5% across both rows.
- Feet planted: boot centroid jump under 3 px after registration.
- No gold rings anywhere.
