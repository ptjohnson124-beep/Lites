# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | half-ritualized base | new chat | `angi_prior_state.png` + `angi_ORIGINAL_art.jpg` | **v10 ready** |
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

# PROMPT 1 v10 — short prompt, three reference images

**New chat. Attach all three:**

| | file |
|---|---|
| IMAGE A | `sprites/angi/ref/angi_prior_state.png` — her design and mood |
| IMAGE B | `sprites/CAST_STYLE_REFERENCE.png` — the house style |
| IMAGE C | `sprites/angi/ref/WEAPON_REFERENCE.png` — her exact hardware |

Two changes in approach.

**The weapon is attached, not described.** It mutated in every single
generation because each prompt re-worded it and the generator re-invented it
from that wording. A crop of the real thing cannot be reinterpreted.

**The prompt is short.** v8 and v9 ran past 150 lines, and in a prompt that
long everything is negotiable — the generator trades one instruction off
against another. The three images carry the design; the text only carries
the handful of rules that are not visible in them.

```
Draw a full-body game sprite of the character in IMAGE A, on a plain white
background.

IMAGE B shows four characters from the same game. Match them exactly in
STYLE, STAGING, COLOUR GRADE and LINEWORK. She has to look like she belongs
in that line-up.

IMAGE C is her machine. Use those exact pieces. Do not redesign it.

RULES:

1. STAGING — straight on, eye level, flat camera, exactly like IMAGE B. No
   low angle, no perspective, no foreshortening. Her face must be clearly
   visible and readable.

2. HEIGHT — she is the tallest character in the game. Show it with long
   limbs and a lean frame, about seven and a half heads, while drawn the
   same way as IMAGE B.

3. SILHOUETTE — SHE IS LOPSIDED. A wing of thick black cables fans from her
   LEFT shoulder (the viewer's RIGHT) and is the only thing that extends out
   from her body. Her other side is clean and close — arm near her body,
   coat hanging straight down, nothing sticking out. If the shape looks
   balanced or symmetrical, it is wrong. The image must be clearly taller
   than wide.

4. SHE FLOATS — feet off the ground, toes down, a dark shadow below her.

5. HER MACHINE — pieces from IMAGE C hang on thick sagging cables, tucked
   CLOSE against her body and overlapping her outline. The lime hook-frame,
   the black phone slab with its three camera lenses, the grey finned
   heatsink. Exactly those objects, scuffed and worn. Both her hands are
   empty and open — no controller.

6. HALF TRANSFORMED — her upper body is breaking into chunky hard-edged
   rectangular blocks that drift upward. Each block is a piece of HER — her
   wool, her skin, her black suit — not stone, not rubble, not texture. About
   a dozen, heaviest at her head and shoulders, gone by her hips. Her legs
   and feet are whole.

7. GOLD LIGHTNING — five or six thick branching arcs of #E8B13A over her
   body, with a near-white core. The brightest things in the picture.

8. COLOUR — dark, muted and worn like IMAGE B. Her wool is dirty greyed
   oatmeal, not white. Blacks, greys and dull browns dominate. Only the neon
   lime accents and the gold lightning are vivid. Two thirds of her in
   shadow.

9. RENDERING — clean cel shading. Large flat areas with hard-edged shadow
   shapes, light from the upper left. Detail means STRUCTURE — seams,
   buckles, panel lines, coat folds, the spiral of her bandage wrap. It does
   NOT mean texture: no speckle, no grain, no mottling, no dirt flecks over
   every surface.

10. HER FACE — teeth gritted, lips pulled back with the teeth pressed
    together, brows down and in, eyes narrowed. Ominous. Never smiling.

11. Background plain white and completely empty.

CHECK: straight-on camera, face readable, lopsided silhouette with one wing,
taller than wide, machine matches IMAGE C, clean surfaces not textured, dark
and muted with only lime and gold vivid.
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
