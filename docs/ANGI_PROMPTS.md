# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | half-ritualized base | new chat | `angi_prior_state.png` + `angi_ORIGINAL_art.jpg` | **v6 ready** |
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

# PROMPT 1 v6 — Angi, half ritualized: KEEP THE SHAPES, RENDER THEM PROPERLY

**New chat. Attach `take4_half_ritual.png` as IMAGE A and
`angi_prior_state.png` as IMAGE B.**

Take 4 fixed the composition. It is one-winged, taller than wide, correctly
proportioned (2.4 faces tall against Neven's 2.4) and inside the shape budget.
It reads as a cartoon, and the measurement says exactly why:

                flatness   mid-tones
  Maverick        22.4%      37.2%
  Neven           23.2%      68.9%
  take 4        **53.4%**    19.2%

Flatness is the share of pixels sitting in a completely uniform neighbourhood
— no modelling at all. Take 4 has **more than double** the working sprites.

v5 confused two kinds of simplicity. **Fewer objects** was right. **Less
rendering** was wrong, and v5 asked for it outright: "big simple shapes",
"flat blocks of colour", "do not render it finely". Maverick is twenty
objects and every one of them is fully shaded.

v6 changes one thing: keep every shape exactly as it is, and model it.

```
I am giving you two images.

IMAGE A is a game sprite of a character called Angi. Its DESIGN, POSE,
COMPOSITION and SHAPES are all correct. Do not change any of them.

IMAGE B is earlier artwork of the same character, included to show how she
should be SHADED.

YOUR TASK: redraw IMAGE A with proper shading. Same character, same pose, same
silhouette, same objects, same layout. Only the rendering changes.

=== WHAT IS WRONG WITH IMAGE A ===

It looks like a cartoon sticker, because almost every shape is a single flat
colour with an outline around it and nothing inside. There is no form, no
light direction and no weight.

Compare IMAGE B: the same wool, the same coat, the same skin, but each form
has a lit side and a shadowed side, so it looks solid.

=== THE FIX — SHADE EVERY SHAPE ===

Light comes from the UPPER LEFT, slightly in front. Every single form gets a
lit side and a shadow side. Work in CEL SHADING: hard-edged shadow shapes with
clean boundaries, NOT soft airbrushed gradients.

Give each of these at least THREE tones — a base colour, a shadow, and either
a deeper core shadow or a highlight:

  EACH WOOL LOBE on her hair and coat. Right now they are flat cream circles.
  Each one is a ball of wool: lit on its upper left, shadowed on its lower
  right, with the lobes behind casting shadow onto the ones in front. This is
  the single biggest change — her wool is most of the image.

  HER SKIN. Her arms, legs, chest and face need form shadow. The underside of
  each forearm, the inside of each thigh, under the jaw, under the collarbone.
  Flat brown with no shading is what makes her look like a cartoon.

  THE COAT. Hard shadow where it folds, where the lapels turn, inside the open
  front, and where it is behind her arms. Cloth hanging has deep creases.

  THE BLACK BODYSUIT. Not pure flat black — give it a lighter top surface and
  a near-black underside so the body reads as three-dimensional.

  THE LIME LEG WRAPS. Lit top, shadowed underside, a hard highlight line along
  the upper edge of each padded section.

  THE MACHINE PARTS. Each is a hard-surfaced object: a bright lit face, a
  mid-tone side face, a dark underside, and a sharp specular highlight on one
  edge. They should look like metal and glass, not stickers.

  THE WING CABLES. Each cable is a cylinder — a highlight line along its upper
  length and a dark underside. Flat black noodles read as cartoon.

  HER HORNS. Ridged and curved, lit on top, shadowed beneath, with a lighter
  tip.

Add CONTACT SHADOWS: where the coat meets her shoulder, where the machine
parts overlap her body, where her hair sits on the coat, where one wool lobe
overlaps another.

=== LINE WEIGHT ===

IMAGE A's outline is the same heavy thickness everywhere, which also reads as
cartoon. Vary it: thicker on the outer silhouette and underneath forms,
thinner on interior detail and on edges facing the light. Let some interior
lines break or fade entirely where a shadow already separates the shapes.

=== FIX THE GLITCH FRAGMENTS ===

In IMAGE A they are plain red, cyan and black rectangles floating around her
head. They look like confetti stuck on top of the picture.

They are pieces of HER. Each fragment must be a block of HER OWN colours —
wool cream, her skin brown, her black bodysuit, her lime — as though that part
of her had been cut out and moved. A few may carry a thin cyan or warm edge
where they tore, but the body of each fragment is her, not an abstract colour.

Keep the same number and the same sizes. Only their colour is wrong.

=== FIX THE GOLD CURRENT ===

In IMAGE A the arcs are smooth zigzags like clipart lightning. Make them
branch irregularly, with a bright near-white core and a gold #E8B13A outer
glow, and have them cling to the surfaces they cross rather than floating over
them.

Keep the same number, five or six, and keep them thick.

=== DO NOT CHANGE ANY OF THIS ===

  - the pose: floating, feet off the ground, toes down, shadow below
  - the one-sided cable wing on the viewer's right, and nothing extending left
  - the three machine parts tucked close against her body
  - the number and placement of glitch fragments
  - her proportions and the size of her head
  - the horns, the visor, the amber lens
  - the gritted teeth and the hard brow — she stays ominous, not cute
  - the overall tall narrow shape of the image
  - the empty white background
  - both hands empty, no controller

Do not add objects. Do not add bolts, panel lines, studs, straps, speckle or
texture marks. The object count in IMAGE A is correct. Only shade what is
already there.

=== CHECK BEFORE YOU FINISH ===

   1. Does every wool lobe have a lit side and a shadow side?
   2. Does her skin have form shadow on the arms, legs and under the jaw?
   3. Do the machine parts read as hard metal with a specular highlight?
   4. Is each wing cable a cylinder with a highlight along its top?
   5. Are there contact shadows where objects overlap?
   6. Does the line weight vary instead of being uniformly thick?
   7. Are the glitch fragments made of HER colours, not red and cyan?
   8. Is the pose, silhouette and object count identical to IMAGE A?
   9. Is she still ominous rather than cute?
  10. Is the background plain white and empty?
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
