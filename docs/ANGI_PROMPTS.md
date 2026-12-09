# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | half-ritualized base | new chat | `angi_prior_state.png` + `angi_ORIGINAL_art.jpg` | **v7 ready** |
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

# PROMPT 1 v7 — Angi: match the cast's grade, and shade her

**New chat. Attach `take4_half_ritual.png` as IMAGE A, and as many cast
sprites as you can as IMAGE B (Maverick, Kevanna, Mrs Namesin, Neven).**

Take 4's composition and shape budget are correct and must be frozen. Two
things are wrong, and both are measurable against the cast:

                 dark%   median   contrast   SATURATION   flatness
  Kevanna          72%      45       66.5        11%        —
  Maverick         68%      57       64.0        11%        22.4%
  Neven            51%      70       40.0        24%        23.2%
  Mrs Namesin      86%      43       35.8        23%        —
  **take 4**       49%    **83**   **82.8**    **33%**    **53.4%**

She is the lightest, the most saturated and the highest-contrast thing in the
cast, and she has double their flat unmodelled area. Kevanna and Maverick sit
at **11% saturation** — almost greyscale with small colour accents. Take 4 is
three times that, with near-white wool against pure black.

v6 asked only for shading. v7 asks for shading **and** the colour grade,
because the grade is most of why she does not look like she belongs.

```
I am giving you two sets of images.

IMAGE A is a game sprite of a character called Angi. Its DESIGN, POSE,
COMPOSITION, SILHOUETTE and the NUMBER AND PLACEMENT of every object in it
are correct. Do not change any of them.

The OTHER IMAGES are characters from the same game, shown so you can match
their look. Angi has to belong beside them.

YOUR TASK: redraw IMAGE A so it matches the other characters' rendering and
colour. Same pose, same shapes, same layout. Only HOW IT IS DRAWN changes.

=== WHAT IS WRONG WITH IMAGE A ===

Next to the other characters it looks like a bright vector sticker:

  1. IT IS TOO CLEAN AND TOO BRIGHT. Its colours are vivid and poster-like.
     The other characters are muted, desaturated and grimy — mostly blacks,
     greys, dull browns and dirty off-whites, with only small patches of
     strong colour.

  2. IT IS TOO FLAT. Nearly every shape is one solid colour inside an
     outline, with no modelling. The other characters have a lit side and a
     shadow side on every form.

Fix both.

=== FIX 1: THE COLOUR GRADE — pull it down ===

  MUTE EVERYTHING. Take the saturation out of roughly two thirds of the
  image. Grey and dirty the colours. This is a grim, worn-looking game, not a
  bright one.

  THE WOOL IS NOT WHITE. In IMAGE A it is near-white and it dominates. Make
  it a dirty greyed oatmeal — a dull warm grey, closer to old unwashed fleece
  than to cream. Its brightest lit edge should still be clearly darker than
  paper white. The wool is the largest area in the picture and it is the main
  reason she looks bright.

  THE LIME STAYS BRIGHT, BUT ONLY IN SMALL PATCHES. Neon lime #B4DC28 is her
  signature and should stay vivid — but as ACCENTS on a dark figure, the way
  the other characters use their one colour. Keep it on the leg wraps and a
  stripe or two of hardware. Do not let it cover large areas.

  DARKEN HER OVERALL. More of her should sit in shadow than in light. Push
  the coat's interior, the undersides of the wool, her lower legs and
  everything behind her arms down into genuine darkness. Aim for roughly two
  thirds of the figure reading as dark.

  THE GOLD AND THE LIME SHOULD BE THE ONLY THINGS THAT SING. Everything else
  is muted. That contrast is what will make her dramatic — a dark, grimy
  figure with a few burning accents, not a bright figure everywhere.

  ADD GRIME. Scuffs and dirt on the hardware, dark staining at the hem of the
  coat and at the ends of the leg bandages, soot around where the gold current
  burns across her. Nothing in this world is clean.

=== FIX 2: SHADE EVERY FORM ===

Light from the UPPER LEFT, slightly in front. CEL SHADING — hard-edged shadow
shapes with clean boundaries, not soft gradients. At least THREE tones on
every form: base, shadow, and a core shadow or highlight.

  EACH WOOL LOBE is a ball: lit upper-left, shadowed lower-right, with the
  lobes behind casting onto the ones in front. This is the biggest single
  change — the wool is most of the image and right now it is flat.

  HER SKIN needs form shadow: under each forearm, the inside of each thigh,
  under the jaw, under the collarbone.

  THE COAT needs hard shadow where it folds, where the lapels turn, inside
  the open front, and behind her arms. Hanging cloth has deep creases.

  THE BLACK BODYSUIT gets a lighter top surface and a near-black underside.

  THE MACHINE PARTS are hard metal and glass: a lit face, a mid-tone side, a
  dark underside, one sharp specular highlight per part.

  THE WING CABLES are cylinders — a highlight along the top of each, dark
  underneath. Flat black noodles read as cartoon.

  THE HORNS are ridged, lit on top, shadowed beneath.

Add CONTACT SHADOWS wherever things overlap: coat on shoulder, machine parts
on body, hair on coat, lobe on lobe.

=== LINE WEIGHT ===

IMAGE A's outline is uniformly heavy, which also reads as cartoon. Make it
vary — thicker on the outer silhouette and beneath forms, thinner on interior
detail and on edges facing the light, and let interior lines break or vanish
where a shadow already separates two shapes.

=== FIX THE GLITCH FRAGMENTS ===

In IMAGE A they are plain red, cyan and black rectangles that look like
confetti laid on top. They are pieces of HER: each must be a block of her own
colours — greyed wool, her skin brown, her black bodysuit — as though that
part of her was cut out and moved. A thin cyan or warm edge where it tore is
fine, but the body of each fragment is her.

Keep the same number, the same sizes and the same positions.

=== FIX THE GOLD CURRENT ===

In IMAGE A the arcs are smooth zigzags like clipart lightning. Make them
branch irregularly, with a bright near-white core and a gold #E8B13A outer
glow, and have them cling to the surfaces they cross. Keep the same number,
five or six, and keep them thick. These should be among the brightest things
in the picture.

=== DO NOT CHANGE ANY OF THIS ===

  - the pose: floating, feet off the ground, toes down, shadow below
  - the one-sided cable wing on the viewer's right; nothing extends left
  - the three machine parts tucked close against her body
  - the number, size and position of the glitch fragments
  - her proportions and head size
  - the horns, the visor, the amber lens
  - the gritted teeth and hard brow — she stays ominous, never cute
  - the tall narrow shape of the image
  - the plain white background
  - both hands empty, no controller

Do not add objects. No extra bolts, panel lines, studs, straps or speckle.
The object count in IMAGE A is correct.

=== CHECK BEFORE YOU FINISH ===

   1. Placed beside the other characters, does she look like she belongs?
   2. Is the wool a dirty greyed oatmeal rather than near-white?
   3. Is most of the figure muted, with lime and gold the only vivid things?
   4. Is roughly two thirds of her in shadow?
   5. Does every wool lobe have a lit side and a shadow side?
   6. Does her skin have form shadow?
   7. Do the machine parts read as scuffed metal with a specular highlight?
   8. Are there contact shadows where objects overlap?
   9. Does the line weight vary?
  10. Are the glitch fragments made of her colours, not red and cyan?
  11. Is the pose, silhouette and object count identical to IMAGE A?
  12. Is the background plain white and empty?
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
