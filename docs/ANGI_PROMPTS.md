# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | half-ritualized base | new chat | `angi_prior_state.png` + `angi_ORIGINAL_art.jpg` | **v9 ready** |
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

# PROMPT 1 v9 — straight on, clean surfaces, one wing

**New chat. Attach `angi_prior_state.png` as IMAGE A and
`CAST_STYLE_REFERENCE.png` as IMAGE B. Nothing else.**

Take 5 fixed the colour grade — saturation 23%, contrast 49, median
luminance 67, colours at 90 px 158, all inside the cast. Keep all of that.

Three things broke, and the first was a bad call in v8:

**The low camera angle has to go.** It was proposed in v8 and it does not
survive the format. Perspective puts her legs nearest the camera, so at 90 px
the sprite is *two enormous legs and a brown mass* — her head, the only thing
that identifies a character, is tiny and lost in the wool. Every cast sprite
is staged flat and eye-level for this reason. **Her size must come from being
drawn larger, not from the camera.**

**She went symmetrical again** — 0.73, worse than take 4's 0.67. Both arms
spread equally, the coat flares both ways, and the wing stops reading as
one-sided.

**And the texture over-corrected.** Flatness 4.3% against a 22–33% target
means almost no clean surface anywhere; every inch is grime and speckle. At
90 px that is mush — edge density 28.7 against a target under 22. v8 asked
for detail and got *noise*. Detail means structure — seams, buckles, panel
lines, folds. It does not mean texture on every surface.

```
I am giving you two images.

IMAGE A is concept art of a character called Angi — her design and her mood.

IMAGE B shows four characters from the game she belongs to. Match their
staging, their level of detail, their colour grade and their linework.

YOUR TASK: draw Angi as a full-body game sprite on a plain white background,
in the style of IMAGE B.

=== STAGING — straight on, exactly like IMAGE B ===

Draw her at EYE LEVEL, face on, from a normal straight-ahead camera, exactly
the way the four characters in IMAGE B are drawn. No perspective, no
foreshortening, no looking up at her, no dramatic angle. A flat character
sheet view.

Her HEAD must be clearly visible and clearly readable — her face is the most
important part of this image. Do not bury it, do not shrink it, do not tilt
it away.

=== SHE IS THE TALLEST CHARACTER IN THE GAME ===

Show this through PROPORTION, not through camera angle:

  - very long legs and long arms
  - about seven and a half heads tall, where the characters in IMAGE B are
    about six and a half
  - a narrow, lean, elongated frame

She should look tall standing next to them, drawn the same way they are.

=== WHAT SHE IS: HALF RITUALIZED ===

A transformation is tearing through her, unfinished, eating her from the top
down: her hair and shoulders breaking apart, her chest and arms ragged, her
hips and legs solid, her feet whole.

She FLOATS — feet off the ground, toes hanging down, a dark shadow below.

=== THE SILHOUETTE — SHE MUST BE LOPSIDED ===

This is the most important rule in this image.

  - Her LEFT side (the viewer's RIGHT) has a WING of thick black cables
    fanning up and out, then falling. It is the ONLY thing that extends away
    from her body.
  - Her RIGHT side (the viewer's LEFT) is CLEAN and CLOSE. Her arm hangs near
    her body. The coat hangs straight down. NOTHING juts out on that side.
  - Do not let the coat flare out to both sides. Do not spread both arms
    equally. Do not balance the composition.

Seen as a black shape, she must read as a tall figure with ONE wing.
Unbalanced. If it looks symmetrical, it is wrong.

The whole image should be clearly TALLER than it is wide — about two units
wide to three tall.

=== HER DESIGN ===

  - Dark brown skin, bright green eyes
  - Thick cream SHEEP WOOL hair in heavy rounded lobes, past her shoulders
  - TWO GREY RAM HORNS curling back from her head — smooth and solid, like
    real horn. Not made of blocks or stone.
  - A violet iridescent visor pushed up on her forehead, black cables running
    from it past her jaw
  - A round glowing amber lens at her right temple
  - A heavy wool COAT worn open, hanging STRAIGHT DOWN and close to her body.
    It is a coat, not a cape — it must not flare into a wide skirt.
  - Black bodysuit and shorts, belted
  - Neon lime armoured wraps on thighs and shins
  - Cream bandage wrapping on her lower legs

=== HER MACHINE ===

Pieces of her weapon hang on thick cables, tucked CLOSE against her body and
overlapping her outline: a smartphone slab with a triple camera array, a
finned grey heatsink, a section of neon lime roll-cage. Scuffed and worn.

Cables sag in real curves; each piece hangs below where its cable attaches.

Both hands are EMPTY and OPEN. No controller.

=== THE GLITCH ===

Her upper body breaks into hard-edged RECTANGULAR BLOCKS drifting upward.
Each block is made of her own colours — her wool, her skin, her black suit —
as though cut out and moved. Chunky, roughly hand-sized, around a dozen of
them, heaviest at her head and shoulders and gone by her hips.

They are flat blocks of HER. Not stone, not brick, not rubble, not texture.

=== GOLD CURRENT ===

Thick gold #E8B13A lightning branching over her body, bright near-white core,
clinging to the surfaces it crosses. Five or six arcs, bold. These are the
brightest things in the picture.

=== THE COLOUR GRADE — this was RIGHT last time, keep it ===

Dark, muted and worn, like IMAGE B. Dirty greyed-oatmeal wool, not white.
Blacks, greys and dull browns dominate. The only vivid things are the lime
accents and the gold current. About two thirds of her in shadow.

=== RENDERING — STRUCTURE, NOT TEXTURE ===

This is the part to get right.

Use CLEAN CEL SHADING: flat areas of colour with hard-edged shadow shapes.
Light from the upper left. Every form gets a lit side and a shadow side.

Each surface should have LARGE CLEAN AREAS with a crisp shadow across them —
not noise. Do NOT cover everything in speckle, grain, dirt flecks, mottling
or spatter. A previous attempt textured every surface and the result was
unreadable.

DETAIL MEANS STRUCTURE: seams, belt buckles, panel lines on the hardware, the
spiral of the bandage wrap, folds in the coat, the edge of the wool lobes.
Draw those crisply. Keep grime to a few deliberate places — the coat hem, the
ends of the bandages, the corners of the hardware.

Vary the line weight: heavy on the outer silhouette, finer inside.

=== HER FACE — clearly visible ===

Looking straight at the viewer. Teeth GRITTED: lips parted and pulled back,
upper and lower teeth pressed together, jaw tight, brows drawn down and in,
eyes narrowed. Ominous and imposing. No smile.

=== BACKGROUND ===

Plain flat WHITE and completely empty.

=== CHECK BEFORE YOU FINISH ===

   1. Is it drawn STRAIGHT ON at eye level, like IMAGE B — no low angle?
   2. Is her face clearly visible and readable?
   3. As a black shape, is she lopsided — a tall figure with ONE wing?
   4. Does the coat hang straight down rather than flaring to both sides?
   5. Is the image clearly taller than wide?
   6. Are surfaces CLEAN with hard shadows, rather than covered in texture?
   7. Is the detail structural — seams, buckles, folds — not speckle?
   8. Are the horns smooth solid horn, not blocks?
   9. Are the glitch blocks made of her own colours, not stone?
  10. Is she dark and muted with only lime and gold vivid?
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
