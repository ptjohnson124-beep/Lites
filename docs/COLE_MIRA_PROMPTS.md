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
