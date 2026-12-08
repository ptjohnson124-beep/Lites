# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | half-ritualized base | new chat | `angi_prior_state.png` + `angi_ORIGINAL_art.jpg` | **v3 ready** |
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

# PROMPT 1 v3 — Angi, HALF RITUALIZED (her current state)

**New chat. Attach BOTH: `angi_prior_state.png` as IMAGE A (her actual state)
and `angi_ORIGINAL_art.jpg` as IMAGE B (the hardware reference).**

v1 and v2 both failed the same way: they described a person standing with her
gear. She is not that. She is **half ritualized** — mid-transformation,
floating, coming apart — and that is the whole sprite.

```
I am giving you two reference images of a character called Angi.

IMAGE A is Angi as she is NOW: half-transformed, glitching apart, gold current
crawling over her, fragments of her breaking off into the air.

IMAGE B is the same character before any of that, and it is there for ONE
reason: it shows what her machine is actually built from. Use it for the
hardware only.

YOUR TASK: draw her as a single full-body character sprite on a plain white
background, in the state IMAGE A shows — half ritualized.

She must look OMINOUS and IMPOSING. Not cute, not cosy, not cheerful. This is
a boss. Someone seeing this should be uneasy.

=== THE MOST IMPORTANT THING: SHE IS HALF RITUALIZED ===

A transformation is happening to her and it is not finished. It is eating her
from the TOP DOWN:

  - Her HEAD, HAIR AND SHOULDERS are coming apart — breaking into hard-edged
    rectangular pixel blocks that detach and drift up and outward into the air
    around her
  - Her CHEST AND ARMS are frayed at the edges, with smaller fragments lifting
    off
  - Her HIPS AND LEGS are still solid and whole
  - Her FEET are completely intact

The fragmentation must be heaviest above her head and must thin out to nothing
by her knees. Roughly five times as much breakup at the top as at the bottom.

This is not a filter laid over the whole picture. It is her body failing in one
direction.

=== THE GLITCH — draw it as real geometry, not as a blur ===

  - Hard-edged RECTANGULAR BLOCKS of her, displaced sideways from where they
    should be, in a range of sizes from tiny to a hand's width
  - Whole horizontal SLICES of her shifted left or right, like a torn scanline
  - CHROMATIC SPLIT at the torn edges: a thin cyan #4FD6E8 offset on one side
    and a warm red-orange on the other
  - Loose blocks drifting away from her into clear white space, getting smaller
    and sparser the further out they go
  - A few blocks that are pure flat colour with no detail in them at all

No soft blur. No motion smear. No gaussian glow. Hard edges on every fragment.

=== GOLD CURRENT ===

Bright gold #E8B13A electrical arcs crawl over her whole body — branching,
thin, forking like lightning. They run along her limbs, jump between the
machine parts around her, and are brightest where she is breaking apart worst.
This is the transformation burning through her.

=== HER MACHINE — coiled around her, NOT held ===

Her RAM-SPAWNER has come apart. Its pieces now hang and coil AROUND her body on
thick black cables, like extra limbs that belong to her.

Use IMAGE B for what the pieces are. They must stay recognisably the same
hardware:

  - the GIANT SMARTPHONE chassis with its triple camera array
  - the NINTENDO SWITCH with its neon green and pink controllers
  - the GREY FINNED PC HEATSINK PANELS
  - the CONSOLE from the base of the rig
  - sections of the NEON LIME ROLL-CAGE with white stripe markings

These float and hang around her at different heights — one over each shoulder,
one low at her hip, one behind her — each one slung on its own thick cable. The
cables wrap and coil around her arms, her waist and her legs on their way out
to the pieces. Several screens are still on and lit.

SHE IS NOT HOLDING ANYTHING. Both hands are empty and open. There is no game
controller anywhere in this image.

=== THE WIRE WING ===

On ONE side of her only — her left, the viewer's right — a WING made of cables.

Dozens of black cables of different thicknesses fan out and up from her
shoulder blade in the shape of a spread wing. They arc out, then fall, so the
wing reads as heavy rather than light. The longest cables trail far down past
her feet. Gold current runs along some of them.

The other shoulder has NO wing. That asymmetry is the point: she is half
transformed, and only half of her has wings yet.

=== SHE IS FLOATING ===

Her feet hang a short distance off the ground, toes pointed slightly down,
weight gone out of her legs.

THE WAY YOU SELL THIS IS WITH WHAT HANGS. Because nothing is holding her up,
every loose thing on her falls straight down in a dead plumb line:

  - her coat hangs straight down, pulled long and narrow
  - the cables drop vertically before curving away to the machine parts
  - the wing's long cables trail straight down
  - her leg wraps hang slightly loose

Draw a soft shadow on the ground beneath her, separated from her feet.

=== WEIGHT — every object must look like it has mass ===

This keeps getting left out. Nothing here is weightless:

  - HER WOOL is heavy. It compresses and flattens where it sits on her
    shoulders, and stretches long where it hangs. It does not float outward.
  - THE CABLES SAG. Each one hangs in a deep natural curve between its two
    ends. Thicker cables sag more. No cable is a straight line.
  - THE MACHINE PARTS ARE HEAVY. Each hangs BELOW the point its cable attaches
    to, pulling that cable taut and straight above it while the slack gathers
    below.
  - HER COAT PULLS DOWN on her shoulders, creasing the fabric there.
  - The only things that rise are the glitch fragments, because they have
    stopped being matter.

=== HER DESIGN — keep all of it ===

  - Dark brown skin, bright green eyes
  - SHEEP WOOL HAIR: thick cream-white wool in distinct rounded lobes with
    clean outlines, heavy, falling past her shoulders. Not a soft cloud.
  - TWO GREY HORNS curling back from her head, partly buried in the wool
  - A translucent visor pushed up on her forehead, violet and blue iridescent
  - One round glowing amber lens at her right temple
  - A heavy SHEEP WOOL COAT worn open, with a visible collar, lapels and hem so
    it reads as a separate garment from her hair
  - Black bodysuit and shorts, belted
  - Neon lime padded wraps on thighs and shins
  - Cream bandage wrapping on her lower legs

Her hair and coat must NOT merge into one shape. Draw the boundary. Together
they should take up about a third of the image, not two thirds.

=== COLOURS ===

  neon lime        #B4DC28    gold current     #E8B13A
  wool cream       #E3D6C2    shadow           #C8B4A0
  dark skin        #8C6B55    deep shadow      #78503C
  black            #141414    visor            #C9A6FF
  glitch cyan      #4FD6E8

=== HER POSE AND FACE ===

Hanging in the air, upright, squared to the viewer, shoulders low and level.
Arms loose at her sides with the hands open and empty, fingers slightly spread.
Chin DOWN, looking up at the viewer from under her brow.

Her teeth are GRITTED:
  - Lips parted and pulled back horizontally
  - Upper and lower teeth PRESSED TOGETHER along their whole length — a thin
    closed line of teeth, not an open mouth
  - Jaw muscle tight and visible at the hinge
  - Brows drawn down and in, a hard crease between them
  - Eyes narrowed, fixed on the viewer

She is enduring this, not enjoying it.

  X No smile. X No grin. X No open shouting mouth. X No raised mouth corners.

Do NOT draw a T-pose. Do NOT draw her standing on the ground. Do NOT draw her
sitting or crouching.

=== PROPORTION AND RENDERING ===

Tall adult woman, about six and a half heads. Flat cel shading, clean black
line art, hard-edged shadows. No airbrushing, no painterly blending. The only
things that glow are the gold current, the amber lens and the lit screens.

Keep the distinct colour count low — this is a game sprite.

=== BACKGROUND ===

Plain flat WHITE and completely empty. No magenta, no pink, no background
texture, no text, no logos, no UI panels, no title cards, no second view.
Only the figure, her floating machine parts, her wing and her drifting
fragments.

=== CHECK BEFORE YOU FINISH ===

  1. Is she floating, with a shadow on the ground below her feet?
  2. Is the breakup heaviest above her head and absent at her feet?
  3. Are the fragments hard-edged rectangular blocks, not a blur?
  4. Are her machine parts hanging around her on coiled cables, with none of
     them in her hands?
  5. Is there a cable wing on ONE side only?
  6. Does every cable sag in a curve, with the heavy parts hanging below their
     attachment points?
  7. Is gold current branching over her body?
  8. Are her teeth gritted with no smile at all?
  9. Does she look ominous and imposing rather than cosy?
 10. Is the background plain white and completely empty?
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
