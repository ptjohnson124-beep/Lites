# Cole + Mira — paired idle (prompt v1)

Brief: *"cole and mira idle together, them akwardly fumbling into a proper stance.
mira will point and cole will aim that direction and mira will glitch behind him and
do a pat on the back for him encouraging him. they will do a high five thrn loop,
mksr it make sense"*

## The loop's causal close

The brief ends with a high five and asks that the loop make sense. It does, because
the high five is **badly positioned**: Mira is behind Cole's shoulder when it happens,
so Cole has to twist and reach back across his own body, up on one foot, and the
impact runs down the link into his detached red arm and spins him. That is what dumps
them both back into the frame-1 fumble. Nothing resets arbitrarily — the celebration
is the cause of the stumble.

## Measured constraints

| | value | source |
|---|---|---|
| Cole drawn height | 147.0 | `tools/bb_drawn.py` |
| Mira drawn height | 131.9 | same — **Mira = 90% of Cole** |
| Cole head | 32.6% of total height, 3.07 heads | width-profile pinch at 32% |
| Mira neck | **none** — flat silhouette 16%–48% | no pinch anywhere in the profile |
| Cole cell / unit | [178, 204] / 120.0 | `web/cole_atlas.json` |
| Mira cell / unit | [192, 195] / 124.9 | `web/mira_atlas.json` |
| Facing | dead-on, both | tracker has zero `ctx.scale`/`translate` |

## Canon the beats rest on

- *"Mira's line to Cole: monsters know monsters"* — the encouragement is in character.
- `[MIRA TAKES IT] ... Mira was already there — the hit goes through her instead` —
  she interposes for him; she heals him at a 2x multiplier. The back-pat is the
  gentlest version of a thing she already does.
- *"not one, six, because the storm has her waveform and a waveform does not care how
  many times it is played"*; `MIRA — PRIME DISTORTION (boss, pixelating, broadcasts
  more of herself)` — her glitch-step is **waveform replay**, so it is scan-band
  displacement with a lingering render, not a teleport puff.
- `Cole: his pupils briefly sync with Mira's vial light — his eyes flicker faintly
  violet` — his eyes may brighten on the frames she is closest.

## Beat map (16 frames, two 2x4 sheets)

| # | beat | Cole | Mira |
|---|---|---|---|
| 1 | fumble | on right foot only, torso tipped toward her, revolver swung wide | mid-stumble leaning away, one arm out, panels scattered and tilted |
| 2 | fumble | plants second foot too hard, knees uneven | over-corrects the other way, panels swinging |
| 3 | lowest point | half-crouched, shoulders uneven, floating red arm adrift behind him | coat still settling, halo dashes ragged |
| 4 | catch it | squares shoulders, feet level | straightens, coat falls, halo evens for the first time |
| 5 | STANCE HELD | braced, revolver low at hip, flame arm steady | upright at screen left, panels lock into a neat arc |
| 6 | wind-up | still, watching her | elbow leads, hand not yet out, head turning screen right |
| 7 | POINT | head starting to track | arm fully extended past him to screen right, index finger out, one panel snaps to the same bearing |
| 8 | track | head and shoulders rotate right, revolver swinging up | holds the point |
| 9 | AIM | revolver up and level along her bearing, flame arm tucked back as counterweight, eyes bright | still pointing, holding the line |
| 10 | GLITCH OUT | unaware, still aiming | torn into horizontal scan bands, cyan after-image left standing, pointing arm the last solid part |
| 11 | GLITCH IN | still aiming | assembling behind his screen-left shoulder out of the same bands, thin cyan arrival seam, old position a fading ghost |
| 12 | PAT | aim jolts, shoulders rise | palm flat on his back between the shoulder blades, small cyan impact ring |
| 13 | release | posture softens, revolver drops out of aim, first hint of a smile | hand lifting off |
| 14 | notice | turns his head back over his screen-left shoulder; **detached red arm floats up over that shoulder on its own, palm open** | raising her hand to meet it |
| 15 | HIGH FIVE | twisted hard, weight up on one foot, revolver swung out for nothing | palm meets the floating red hand above and behind his shoulder; cyan-and-orange flash at contact |
| 16 | recoil | the impact runs down the link into his shoulder and spins him — off his footing, flame arm flaring as he grabs for balance | knocked back a half-step, laughing into her collar, panels scattering, halo ragged again |

Frame 16's posture logic is frame 1's, so the loop joins without a pop.

## Prompt as sent

See `cole_mira_prompt.txt` beside this file.

---

# v2 — the actual idle

v1 was built as a scene: fumble, point, aim, glitch, pat, high five. Rotating it
so the loop closed on the stance brought the join from 86 to 27.6, but the body of
the clip still ran a median step of 59 with a max of 102. That is transformation-
grade motion. An idle sits at 25-45 with a low spread, because an idle is cyclic,
not narrative — narratives end, and a thing that ends cannot loop.

v2 therefore holds the pose and moves almost nothing:

**Locked:** feet, hips, shoulders, the gap between them, Cole's revolver, Mira's
hands, both head heights, the ground line, the camera, the scale.

**Cyclic, and each must return to its start by frame 16:** one slow shared breath
(shoulders rising about an eye's width), Mira's braid, her coat hem, her holo
panels (closed ovals), her halo (turning by exactly one dash gap over the loop),
Cole's flame, Cole's floating arm.

**Three events, two of them colour-only** — the Mika lesson, where a colour-only
glint gave the most even clip in the project at CoV 0.15:

| frames | event | silhouette cost |
|---|---|---|
| 5-9 | Mira tilts her head up at Cole, then tucks back into her collar | small, one head |
| 7 | Cole's eyes flare violet, syncing to her vial light | **none** |
| 13 | Mira's signal flickers — scan lines, washed colours, outline unchanged | **none** |

Frames 7 and 13 are stated as colour changes with the outline explicitly frozen,
so they cost nothing in the step metric while still giving the loop two beats.

The canon each event rests on: `Cole: his pupils briefly sync with Mira's vial
light — his eyes flicker faintly violet when he speaks`, and Mira as a waveform
the storm can replay, which makes an idle-state flicker native to her rather than
an effect laid on top.

v1 is kept as `sprites/cole_mira/cole_mira_idle.*` and is a good one-shot.

Frame 16 is specified as "copy frame 1 and change only the braid and the flame",
because "almost exactly frame 1" was in the v1 prompt and did not survive the
sheet boundary — sheet 1 was drawn before sheet 2 existed, so frame 1 could not
be matched by a frame that did not yet exist.


---

# v3 — the middle, and pressed together

v2 measured beautifully and looked like nothing was happening. That is my
error, not the generator's: after v1 came in at a median step of 59 I wrote
amplitudes like *"shoulders lift by about the width of one eye"* and locked
feet, hips, shoulders, hands and heads. The result runs a median of 17.3 and
reads as a still image with a breath on it.

So v1 was a scene, v2 was a held pose, and v3 aims between them. Two changes.

**They overlap.** The user wants them almost on top of each other, and that is
not just composition — it is what makes the motion work. Two touching figures
can share one movement, so the main beat of v3 is a **shared weight shift**:
their hips drift half a head width one way and then the other across the loop,
shoulders counter-leaning, the pair moving as a single body. Apart, that reads
as two people swaying; pressed together it reads as one unit breathing. Their
outlines are specified to merge into a single shape rather than two silhouettes
with air between them.

**Amplitudes are given as numbers, and the numbers are bigger.** Half a head
width for the breath and the lean, a full braid swing, the flame doubling in
height, the red arm drifting a head height, the panels orbiting around and
behind Cole rather than hovering. Each one is still cyclic and still returns to
its frame-1 position, so the loop closes — but none of them is invisible.

**The beats got reciprocal.** v2 had Mira glance up and Cole's eyes flare. In
v3 she leans in and looks up, and then *Cole tips his head down toward her* —
the first time he moves his head in any version. Two-way, and it costs one
frame.

**The glitch got bigger.** v2's was a one-frame colour wash with the outline
frozen, which was cheap and read as almost nothing. v3 keeps the frozen
outline but adds **a second translucent copy of her standing offset to one
side, lagging**, held over two frames while it dissolves. Still no silhouette
cost on her own body, far more visible, and closer to her canon — a waveform
the storm can play more than once.


---

# v4 — the red arm, and the circuit

Two problems with v3's sheets.

**The red arm went to Mira.** It came back floating at the far left of every
cell, beside her, reading as hers. It is Cole's, and it is the one piece of him
that is detached, so a generator with two figures and one loose limb will
attach it to whichever it likes. v4 pins it three ways: it belongs to Cole, it
is on the VIEWER'S RIGHT which is the far side from Mira, and there is exactly
ONE red arm in the picture and Mira has no mechanical parts at all. The
refusals repeat it, because a single statement has not held for three versions.

**The idle needed a reason to loop.** The user's beat — Mira circles him,
glitching, and Cole does a double take to find her — is a *circuit*, which is
exactly what an idle wants: she leaves, goes round, and comes back to where she
started, so the loop closes because the journey closed.

| frames | |
|---|---|
| 1–2 | home, Mira on Cole's left |
| 3–4 | she glitches out, leaving a cyan after-image |
| 5–6 | Cole notices the gap and turns his head the WRONG way |
| 7–8 | she reappears on his right; he is still looking left |
| 9 | **the double take** — head whips round mid-snap, hair trailing |
| 10–11 | he finds her; his eyes flare violet, colour only |
| 12 | he faces front, she settles on his right |
| 13–14 | she glitches out again — **and this time he does not react at all** |
| 15–16 | she reappears on his left, home, back to frame 1 |

The second disappearance is the one that makes it an idle rather than a gag:
he has stopped looking. It also costs nothing, because "Cole does not move" is
the cheapest frame there is.

Only Cole's **head** turns — his body stays square and his feet never move,
which keeps the dead-on house standard intact through a beat that is entirely
about him turning.

The arm had to be placed deliberately for the circuit to work: it floats HIGH,
at shoulder height and above, so that when Mira arrives on that same side there
is room for her underneath it.


## v4 sheet 1 — the arm, and why it is a repaint

The frames themselves came back right: Mira glitches out leaving a cyan
after-image, Cole turns his head the wrong way, she reappears on his far side
while he is still looking left. That is the beat, and it works.

The arm is still wrong, but differently from before. It is on the correct side
now. What it does instead is *move*, measured across the eight cells:

| | |
|---|---|
| pixel count | 1157 – 1546, a **30.6%** swing |
| horizontal centroid | 359.8 – 420.5, **60.7px** of slide |
| vertical centroid | 71.7 – 190.9, **119.2px** — cell 8 jumps it up bodily |
| bbox | 27–56px wide, 55–101px tall |

And in several cells its shoulder cap sits on top of Cole's hair rather than
clear of him, which is the "clipping" read.

Part of that is my fault: v4's prompt said the arm floats "HIGH, at shoulder
height and above", so that Mira would have room underneath when she arrived on
that side. The generator applied it only in the cell where she is there, which
is exactly the instruction producing exactly the jump.

Because the frames are good, the fix is a **repaint of this sheet** rather than
a regeneration — the Z-corkscrew pattern. `cole_mira_v4_ARM_REPAINT.txt` holds
everything constant and changes only the arm: same size, same shape, same
position in all eight cells, a visible gap of about a third of a head's width
between it and Cole, and — the correction to my own instruction — **it does not
move out of Mira's way**. Where she crosses it, she is simply drawn in front
and the arm is partly hidden behind her.
