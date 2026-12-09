# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | half-ritualized base | new chat | `angi_prior_state.png` + `angi_ORIGINAL_art.jpg` | **v8 ready** |
| 2 | ritualized base | **same chat as 1** | the red mecha image | **v2 ready** |
| 3 | prior-state idle | new chat | approved sprite 1 | after 1 lands |
| 4 | ritualized idle | new chat | approved sprite 2 | after 2 lands |
| 5 | transformation | new chat | sprites 1 + 2 | needs 3 and 4 to agree |
| 6 | crowned | same chat as 4 | ritualized idle sheet | variant of 4 |

Reference art lives in `sprites/angi/ref/`. Canon extraction, measured
palette and the design reasoning are in `docs/ANGI.md`.

Thread rule, learned the hard way on Maverick: **rejected output poisons a
thread** — the model drifts back toward its own last answer. Start a new chat
to redo something; stay in the thread only to continue from something good.

---

# PROMPT 1 v8 — CLEAN START. Do not attach take 4.

**New chat. Attach `angi_prior_state.png` as IMAGE A and
`CAST_STYLE_REFERENCE.png` as IMAGE B. Attach NOTHING ELSE.**

Takes 4 through 7 all inherited the same flat vector look because each prompt
attached the previous attempt and asked for edits. Darkening a sticker
produces a dark sticker. Take 4 is retired and must not be shown to the
generator again.

Two corrections to how this was being briefed:

- **The shape budget is dropped as a hard rule.** It was right that 300
  objects is unreadable at 90 px, but "fewer objects" got written as "draw it
  simply", and that is what produced the cartoon. Maverick has straps,
  buckles, panel lines, a mask and cables — he is dense, and he reads at 90 px
  because his *value structure* is strong: one big dark mass, two bright
  accents, detail living inside it. Detail is not the enemy. Flat vector
  rendering is.
- **She is TOWERING** — the tallest character in the cast, above Neven — and
  staged from a **low angle**, looking up at her. No other cast sprite is
  staged that way; that is deliberate, she is a boss.

```
I am giving you two images.

IMAGE A is concept art of a character called Angi. It is the correct DESIGN,
MOOD and RENDERING STYLE. Match how it is drawn: detailed, heavily shaded,
grimy, dramatic.

IMAGE B shows four characters from the game she belongs to. Match their
LEVEL OF DETAIL, their COLOUR GRADE and their LINEWORK. Notice that they are
dense and fully rendered, mostly dark, muted and worn, with only small
patches of strong colour.

YOUR TASK: draw Angi as a full-body game sprite on a plain white background,
in the style of IMAGE B, in the state IMAGE A shows.

Draw this from scratch. Do not simplify. Do not flatten. This must be a
DETAILED, GRAPHIC, DRAMATIC sprite — not a clean vector illustration and not
a cartoon.

=== SHE IS ENORMOUS, AND THE CAMERA IS BELOW HER ===

Angi is the tallest character in this game. She towers.

Draw her from a LOW ANGLE, as if the viewer is standing on the ground looking
steeply up at her:

  - Her feet and lower legs are the nearest thing to the camera and are the
    largest part of the drawing
  - Her body recedes upward and away, so her torso is foreshortened
  - Her head is the furthest point and reads smaller than it would head-on
  - Her chin and the underside of her jaw are visible; we are looking up into
    her face
  - The undersides of things are what we see: under the coat hem, under the
    wool, beneath the floating machine parts, the underside of the wing

Long-limbed and tall — about seven and a half heads. She should feel like she
does not fit in the frame.

=== WHAT SHE IS: HALF RITUALIZED ===

A transformation is tearing through her and is not finished. It eats her from
the top down:

  - her head, hair and shoulders are breaking apart
  - her chest and arms are ragged at the edges
  - her hips and legs are solid
  - her feet are whole

She is FLOATING, feet off the ground, toes hanging down, with a dark shadow
on the ground far below her.

=== HER DESIGN ===

  - Dark brown skin, bright green eyes
  - Thick cream-white SHEEP WOOL hair in heavy rounded lobes, past her
    shoulders
  - TWO LARGE GREY HORNS curling back from her head
  - A violet iridescent visor pushed up on her forehead, with black cables
    running from it past her jaw
  - A round glowing amber lens at her right temple
  - A heavy SHEEP WOOL COAT worn open, with a clear collar and hem
  - Black bodysuit and shorts, belted
  - Neon lime armoured wraps on her thighs and shins
  - Cream bandage wrapping on her lower legs

Her hair and coat are the same material but must not merge into one shape.

=== HER MACHINE, COILED TO HER ===

Her weapon has come apart. Its pieces hang around her on thick black cables,
close against her body, overlapping her outline — not floating out beside
her. They are gaming hardware: a large smartphone slab with a triple camera
array, a finned grey PC heatsink, and a section of neon lime roll-cage with
white stripe markings. Scuffed, worn, screens dimly lit.

Thick cables coil around her arms, waist and legs, sag between the pieces,
and trail down below her. Every cable hangs in a real curve; every piece
hangs below where its cable attaches.

SHE HOLDS NOTHING. Both hands empty and open. No game controller.

=== THE WIRE WING — one side only ===

From her LEFT shoulder blade (the viewer's RIGHT), a wing made of cables:
thick black cables fanning up and out, then falling, so it reads heavy. The
longest trail far down past her feet. Seen from below it should spread above
the camera.

Her other shoulder has NO wing. That asymmetry is the point — she is HALF
transformed.

=== THE GLITCH ===

Her upper body is breaking into hard-edged RECTANGULAR BLOCKS that detach and
drift upward. Each block is made of HER OWN colours — a slab of her wool, her
skin, her black suit — as though that part of her was cut out and moved. Some
carry a thin cyan or warm edge where they tore.

Blocks are large and chunky, not fine static or speckle. Heaviest around her
head and shoulders, thinning to nothing by her hips.

Two or three horizontal SLICES of her head and shoulders are shifted sideways,
like a torn scanline.

=== GOLD CURRENT ===

Thick gold #E8B13A lightning branching irregularly over her body, with a
bright near-white core, clinging to the surfaces it crosses. It is brightest
where she is breaking apart worst. These are among the brightest things in
the picture.

=== THE COLOUR GRADE — match IMAGE B ===

This is a grim, worn game. Most of the figure is DARK and MUTED.

  - Roughly two thirds of her sits in shadow
  - The wool is a dirty greyed oatmeal, NOT white — old unwashed fleece
  - Blacks, greys and dull browns dominate
  - The ONLY vivid things are the neon lime accents and the gold current
  - Add grime: scuffs on the hardware, staining at the coat hem and the ends
    of the bandages, soot where the current burns across her

A bright figure everywhere has no accent left to burn. The drama comes from a
dark, dirty figure with a few things glowing on it.

=== RENDERING — DETAILED, like IMAGE B ===

Rich cel shading. Light from the upper left. Every form has a lit side, a
shadow side and a core shadow. Deep folds in the cloth, form shadow on the
skin, specular highlights on the metal, contact shadows wherever objects
overlap.

Linework varies in weight — heavy on the outer silhouette and under forms,
fine on interior detail, broken where a shadow already separates two shapes.

Draw interior detail: seams, worn edges, buckles on the belt, the texture of
the bandage wrap, panel lines on the hardware. IMAGE B's characters are dense
with this. Do NOT reduce her to flat shapes with outlines.

=== HER FACE ===

Looking DOWN at the viewer from above, chin visible from underneath.

Teeth GRITTED: lips parted and pulled back, upper and lower teeth pressed
together along their whole length, jaw tight, brows drawn down and in, eyes
narrowed. She is straining to hold something in.

OMINOUS AND IMPOSING. A boss. No smile of any kind.

=== BACKGROUND ===

Plain flat WHITE and completely empty. No magenta, no pink, no texture, no
text, no logos, no panels, no second view.

=== CHECK BEFORE YOU FINISH ===

   1. Is it DETAILED and heavily shaded like IMAGE B — not flat or cartoonish?
   2. Is it drawn from BELOW, looking steeply up at her?
   3. Does she read as enormous, about seven and a half heads?
   4. Is most of her dark and muted, with only lime and gold vivid?
   5. Is the wool a dirty greyed oatmeal rather than white?
   6. Is she floating with a shadow far below?
   7. Is the cable wing on ONE side only?
   8. Are the machine parts tucked close against her, hanging on sagging cables?
   9. Are the glitch blocks made of her own colours and chunky, not speckle?
  10. Are her teeth gritted, with no smile?
  11. Is the background plain white and empty?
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
