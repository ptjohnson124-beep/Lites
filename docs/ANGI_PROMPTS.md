# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | half-ritualized base | — | — | **DONE (take 6)** |
| 2 | ritualized base | **same chat as 1** | the red mecha image | **v2 ready** |
| 3 | half-ritualized idle | 3A new chat, 3B same chat | `ACCEPTED_half_ritual_base.png` | **ready** |
| 4 | ritualized idle | new chat | approved sprite 2 | after 2 lands |
| 5 | transformation | new chat | sprites 1 + 2 | needs 3 and 4 to agree |
| 6 | crowned | same chat as 4 | ritualized idle sheet | variant of 4 |

Reference art lives in `sprites/angi/ref/`. Canon extraction, measured
palette and the design reasoning are in `docs/ANGI.md`.

Thread rule, learned the hard way on Maverick: **rejected output poisons a
thread** — the model drifts back toward its own last answer. Start a new chat
to redo something; stay in the thread only to continue from something good.

---

# PROMPT 1 — DONE (take 6 accepted)

`sprites/angi/ref/ACCEPTED_half_ritual_base.png`

Landed on the tenth prompt version / sixth generation. What finally worked:
three reference images (her art, the cast sheet, a **crop of the weapon**)
and a 50-line prompt, after v8 and v9 ran past 150 lines and churned.

**It fails 6 of my 9 acceptance tests and is obviously correct.** Those
targets were fitted to six cast sprites and then treated as laws. The one
that was real is **edge density**, which predicted every mush failure and
which the accepted sprite passes at **16.83 — better than Maverick's 19.2**.

| test | accepted | verdict |
|---|--:|---|
| edge density @90 | **16.83** | keep this test |
| saturation / contrast | 22.7% / 56.3 | keep, loose |
| aspect, flatness, median lum, dark %, symmetry | all "fail" | **drop — over-fitted** |

Symmetry is the clearest bad metric: it scores 0.82, the worst of any take,
on the sprite that reads most clearly as one-sided. It compares bounding-box
halves, which is not what lopsided means to an eye.

---

# PROMPT 3 — her idle (16 frames, two 2×4 sheets)

**Run 1: new chat, attach `ACCEPTED_half_ritual_base.png`. Run 2: same chat.**

Pipeline facts this has to satisfy, from Maverick's build:

- 16 frames as **two 2×4 sheets**, 8 per sheet. A single 4×4 costs 2.4× the
  figure area and the face with it.
- The joins are frames **8→9** (sheet join) and **16→1** (loop). Both must be
  neighbouring moments. Sheet 2's frame 9 is drawn as a **redraw of frame 8**.
- **Lag sells weight.** Cole's ponytail measured r = +0.72 at three frames
  behind versus +0.44 in sync. Her wool and coat are far heavier.
- **Interior motion is free.** The acceptance metric only penalises
  silhouette change, so lightning, screens and glitch can move as much as
  they like. Silhouette step wants a median of 25–45 and a CoV under 0.35.
- Adjectives of restraint produce nothing. **Per-frame state tables work.**

## PROMPT 3A — frames 1 to 8

```
I am giving you a character sprite. Draw an 8-frame idle animation of this
exact character, as a single image: 2 rows of 4 frames, read left to right,
top row first.

Same character, same design, same colours, same rendering, same size in every
frame. Plain white background. Each frame shows her full body with the same
camera and the same floor line.

She is floating, so the animation is a slow drift up and down, with
everything that hangs on her lagging behind.

=== THE MOTION TABLE — follow it frame by frame ===

FRAME | HEIGHT | WOOL & COAT   | CABLES      | GOLD ARCS        | GLITCH
  1   |   0    | hangs lowest  | still       | 2 arcs, dim      | 11 blocks, close
  2   |   1    | still lowest  | start right | 3 arcs, brighter | 12 blocks
  3   |   2    | starting up   | drifting R  | 2 arcs, new paths| 12, drifting up
  4   |   4    | rising, 2 beh | right-most  | 5 arcs, brightest| 13, spread wider
  5   |   5    | still rising  | easing back | 3 arcs           | 12
  6   |   6    | nearly up     | centre      | 4 arcs, bright   | 13, highest
  7   |   7    | at full lift  | drift left  | 2 arcs, dim      | 12, thinning
  8   |   7    | lagging up    | left-most   | 3 arcs           | 11, close again

HEIGHT is how far off the ground she hangs, 0 is lowest and 7 is highest.
Move her whole body up by that amount. The change between neighbouring
frames must be small and smooth.

WOOL & COAT lag about three frames behind her body. When she rises, her wool
and coat hang lower for a beat before following; the hem trails. They must
never move in the same frame as her body.

CABLES sway slowly side to side, one full pass across these 8 frames. Each
cable keeps its deep sag.

GOLD ARCS are completely redrawn every frame. Different branches, different
positions, different count as listed. They never repeat.

GLITCH BLOCKS drift upward and outward a little each frame, with one or two
new ones detaching from her shoulders. Each is a piece of her own colours.

=== WHAT MUST NOT CHANGE ===

  - her pose, stance, the angle of her head and the position of her arms
  - the machine parts and where they hang on her
  - her face and expression — teeth gritted in every frame
  - the shape of the cable wing
  - her size, and the camera distance

This is an IDLE. She is hanging in the air, straining, not acting. Nothing
swings, nothing steps, nothing turns.

=== FRAME 1 AND FRAME 8 ===

Frame 8 runs on into a second sheet that continues this animation, and the
whole thing loops back to frame 1. Frame 1 is her lowest point and frame 8
her highest, and both are moments of pause — make them the calmest frames,
with the least motion in them.

Output: one image, 2 rows of 4, same scale and floor line in every frame,
plain white background.
```

## PROMPT 3B — frames 9 to 16

**Same chat, straight after 3A.**

```
Now the second half of the same animation: frames 9 to 16, same format,
2 rows of 4 on one image.

FRAME 9 IS A REDRAW OF FRAME 8 from the sheet you just made. Same height,
same wool position, same cable position. Copy it, then carry on. The two
sheets are joined at that frame and it must not jump.

=== THE MOTION TABLE ===

FRAME | HEIGHT | WOOL & COAT    | CABLES      | GOLD ARCS        | GLITCH
  9   |   7    | lagging up     | left-most   | 3 arcs           | 11, close
 10   |   7    | at full lift   | easing back | 5 arcs, brightest| 12, spread
 11   |   6    | starting down  | centre      | 2 arcs, dim      | 13, highest
 12   |   5    | still high     | drift right | 4 arcs           | 12
 13   |   4    | falling, 2 beh | right-most  | 3 arcs, new paths| 12, thinning
 14   |   2    | falling        | easing back | 5 arcs, bright   | 11
 15   |   1    | nearly down    | centre      | 2 arcs, dim      | 11, close
 16   |   0    | hangs lowest   | still       | 3 arcs           | 11, closest

Same rules as before. Wool and coat lag three frames behind her body — on the
way down they stay high for a beat, then drop. Gold arcs fully redrawn every
frame. Glitch blocks settle back in toward her as she descends.

=== THE LOOP ===

Frame 16 runs straight back into frame 1 of the first sheet. In both she is
at her lowest point, her wool is at its lowest, and the cables are still.
They should look like neighbouring frames, not like a cut.

=== WHAT MUST NOT CHANGE ===

Her pose, head angle, arm positions, machine parts, face, gritted teeth,
cable wing shape, size and camera distance — all identical to the first
sheet.

Output: one image, 2 rows of 4, same scale and floor line as the first
sheet, plain white background.
```

---

# PROMPT 2 v2 — ritualized, base sprite

**Same chat as prompt 1. Attach `sprites/angi/ref/ritual_form_reference_RED.jpg`**

Revised because the rig turned out to be gaming hardware. The ritualized armour
is that hardware worn, which is a far better image than generic mech plating.

```
Now I need her RITUALIZED form — what she turns into.

The image I am attaching now is the SHAPE I want: a tall armoured angel-machine
with a sealed helmet, long curved blade-claws, trailing antennae, and glowing
sigils on the chest and shoulder.

THAT IMAGE IS THE WRONG COLOUR. It is red. I need it in Angi's colours, drawn
in the same style as the sprite you just made.

=== WHAT THIS TRANSFORMATION ACTUALLY IS ===

She MERGES WITH HER RIG. The RAM-SPAWNER comes apart and rebuilds itself around
her body as armour. The gaming hardware becomes the armour, and it must still
be recognisable as gaming hardware:

  - The GIANT SMARTPHONE becomes her chest plate — worn as a breastplate, its
    camera array still visible on it, its screen edge-lit
  - The PC HEATSINK PANELS become her shoulder plates and shin guards, fins and
    all
  - The SWITCH and its controllers become the armour at her forearms
  - The CONSOLE at the rig's base becomes her backpack unit
  - The LIME ROLL-CAGE splits and becomes the long curved blade-claws on her
    hands and the trailing antennae above her head
  - The CABLES now run between the armour plates, out of the backpack and
    trailing behind her on the ground — more of them than before, not fewer

Someone looking at this should be able to say "that used to be her setup."
She is not holding the rig any more. She is wearing it.

=== THE RECOLOUR — use these exact colours ===

  Every glowing red sigil       -> GOLD #E8B13A, lit from within, with a warm
  (chest star, shoulder mark,      bloom spilling onto the armour around it
  helmet face mark)

  Every red armour accent       -> NEON LIME #B4DC28, flat painted plate colour,
                                   not glowing

  The dark armour mass          -> BLACK #141414, unchanged

  The blade-claws               -> black at the base, grading to LIME #B4DC28
                                   along the length, GOLD #E8B13A edge-line

  The trailing antennae         -> black, with thin GOLD #E8B13A light running
                                   along them like current in a wire

There must be NO RED anywhere in the final image.

=== WHAT PROVES IT IS STILL HER ===

Three things survive, and they are the only reason this reads as Angi:

1. HER WOOL. The same cream-white lobed sheep wool, erupting out from under and
   around the back of the helmet in a thick mane. Not contained.

2. HER HORNS. The two small grey horns, now grown larger and pushing out
   through the helmet itself, cracking it where they come through.

3. HER COAT. A collar of the same lobed wool across the shoulders and upper
   chest — what is left of the coat after the armour grew up through it.

Everything else human is gone. No visible skin. No face. The helmet is sealed.

=== THE HALO — the single most important element ===

Above and slightly behind her head floats a halo, and it is INVERTED:

  - A ring of hard-edged gold #E8B13A light, not a soft blur
  - Tipped over at a broken angle, pointing DOWNWARD, as if it fell and stopped
    halfway
  - Cracked on one side, the broken piece drifting slightly out of line
  - A few gold motes falling from the break

=== THE POSE ===

Standing, facing slightly to the viewer's right, feet planted wide and firmly on
the ground. Shoulders squared and low. One claw-hand hanging open at her side,
the other raised slightly with the blades half-curled.

Same height, same footing and same camera distance as the previous sprite, so
the two images can be laid over each other.

Her hands are empty. The controller is gone — she does not need it any more,
and that is the point.

Do NOT draw her in a T-pose. Do NOT draw her flying.

=== RENDERING AND BACKGROUND ===

Same flat cel shading, clean black line art and low colour count as the previous
sprite. Plain flat WHITE background, completely empty — no warning panels, no UI
frames, no text, no second view, no colour swatches. One figure on white.

=== CHECK BEFORE YOU FINISH ===

  1. Is there any red left? There must be none.
  2. Can you tell the armour used to be a phone, a console and PC parts?
  3. Are the sigils gold and glowing, the armour accents neon lime and flat?
  4. Is her lobed sheep wool spilling out around the helmet?
  5. Are the horns pushing through and cracking the helmet?
  6. Is the halo gold, tipped downward, and broken?
  7. Are there plenty of cables running between the plates and trailing behind?
  8. Is she the same height and camera distance as the previous sprite?
  9. Is the background plain white and completely empty?
```

---

# PROMPTS 3-6 — not written yet, on purpose

They are written **against the art that actually comes back**, not against
what it is hoped to look like. Generating sixteen idle frames from a base
with the wrong visor just produces sixteen frames of that mistake — which is
most of what went wrong across Maverick's five takes.

What is already decided about each:

**3 — prior-state idle.** A fighting-game idle: a small continuous bounce,
weight shifting between the feet, guard hand floating. Her coat and hair must
**lag** behind the bounce. Cole's ponytail measured r = +0.72 at three frames
behind versus +0.44 in sync, and her coat and hair are far heavier than his,
so they should lag harder.

**4 — ritualized idle.** Deliberately NOT a bounce. Something that heavy and
that wrong should be nearly still, with the motion living in the arcs, the
antennae and the broken halo drifting. Stillness reads as more dangerous, and
it stops the two idles looking like one animation in two costumes.

**5 — transformation.** The weapon comes apart and rebuilds around her. Gated
on 3 and 4 agreeing on height, footing and camera. Note: `transform` is not a
role the sprite feed knows, so it packs fine but needs wiring before it plays.

**6 — crowned.** Built the way Evie's was — her ritualized form plus an
escalation, not a new design. The bestiary already names it: **Antenna-Crowned
Cantor**.
