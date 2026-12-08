# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | half-ritualized base | new chat | `angi_prior_state.png` + `angi_ORIGINAL_art.jpg` | **v4 ready** |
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

# PROMPT 1 v4 — Angi, half ritualized, BUILT FOR 90 PIXELS

**New chat. Attach `angi_prior_state.png` as IMAGE A and
`angi_ORIGINAL_art.jpg` as IMAGE B.**

v3 had the right content and the wrong scale — it was a brief for a poster.
Measured: her reference art is **1251 colours** against a house ceiling of
650, and at the 63–96 px the tracker actually draws at, the glitch, the fine
cables and her face are all sub-pixel mush. v4 keeps every idea and rebuilds
it out of shapes big enough to survive.

The governing rule: **a feature smaller than 3% of her height does not exist.**

```
I am giving you two reference images of a character called Angi.

IMAGE A is Angi as she is NOW: half-transformed, glitching apart, gold current
crawling over her. Use it for her STATE and her MOOD.

IMAGE B shows what her machine is built from. Use it for the HARDWARE only.

YOUR TASK: draw her as a single full-body GAME SPRITE on a plain white
background, in the half-ritualized state IMAGE A shows.

=== READ THIS FIRST: THIS IS A SPRITE, NOT AN ILLUSTRATION ===

This image will be displayed about 90 PIXELS TALL in a game. That is smaller
than a thumbnail. It completely controls how it must be drawn.

  - Anything smaller than about 1/30th of her body height will VANISH. Do not
    draw it.
  - Use BIG SIMPLE SHAPES with hard outlines and strong colour separation.
  - Use FEW COLOURS. Flat blocks of colour with one shadow tone each. No
    gradients, no airbrushing, no painted texture, no rendered highlights, no
    grain, no noise.
  - Think of a clean flat cel-shaded fighting-game character select portrait,
    not a painted illustration.

The references are painted and detailed. DO NOT imitate their rendering. Take
the design from them and redraw it flat, bold and simple.

=== HER SILHOUETTE IS THE WHOLE JOB ===

At this size people read the outline before anything else. Hers must be
instantly recognisable in black alone: a floating figure, a big round mass of
wool, two horns, and one ragged wing on a single side.

Keep her outline CLEAN and READABLE. Do not fringe it with small details.

=== SHE IS HALF RITUALIZED — coming apart from the head down ===

A transformation is eating her downward:

  - head, hair and shoulders breaking into pieces
  - chest and arms ragged at the edges
  - hips and legs solid
  - feet completely whole

Draw this with BIG BLOCKS, not fine static:

  - Exactly 10 to 14 fragments in the whole image. No more.
  - Each fragment is a hard-edged RECTANGLE, and each is LARGE — roughly the
    size of her hand, or bigger. None smaller than her eye.
  - They sit close in around her head and shoulders and drift outward and
    upward, getting sparser. The furthest ones are no more than one head-width
    away from her.
  - Each is a flat block of solid colour lifted from her body — a slab of wool
    cream, a slab of black, a slab of skin tone. No detail inside them.
  - Two or three horizontal SLICES of her head and shoulders shifted sideways
    by about half a head-width, like a torn scanline.

  X No fine pixel static. X No chromatic fringing or colour-split edges — it
  is invisible at this size. X No blur, smear or glow. X No dust or speckle.

=== GOLD CURRENT ===

Bright gold #E8B13A lightning over her body. Draw only 5 or 6 arcs TOTAL, each
THICK and boldly forked, running the length of a limb or across her chest.

  X Not a fine web. X Not hairline branching. Thin lines disappear at sprite
  size. Fewer and fatter.

=== HER MACHINE — coiled to her, not held ===

Her RAM-SPAWNER has come apart and its pieces hang around her on cables.

Use only THREE pieces, chosen because they are recognisable as blocky
silhouettes, and draw each one LARGE — each about the size of her head:

  1. the GIANT SMARTPHONE slab, its three camera lenses drawn as three big
     simple circles, floating over her right shoulder
  2. a GREY FINNED HEATSINK BLOCK, fins as four or five thick bold lines, low
     at her left hip
  3. a NEON LIME ROLL-CAGE SECTION with one white stripe, behind her head

  X Do not draw the Switch, the console, the stylus or the small devices. They
  are too small to read and they clutter her outline.

Each hangs below its own thick cable. SHE IS HOLDING NOTHING. Both hands are
empty and open. There is no game controller in this image.

=== THE WIRE WING — one side only ===

From her LEFT shoulder blade (the viewer's right) a wing of cables.

  - Only 8 to 10 cables, each THICK — as thick as her finger
  - They fan up and out, then fall, so the wing reads heavy rather than light
  - Together they must make ONE bold readable wing shape, not a thin scribble
  - The longest two or three trail down past her feet
  - The other shoulder has NO wing at all

That asymmetry is the half, and at this size it is the clearest signal that
something is wrong with her.

=== SHE IS FLOATING ===

Her feet hang off the ground, toes pointed slightly down. A soft dark oval
shadow on the ground below her, clearly separated from her feet.

Because nothing holds her up, everything loose falls in a dead plumb line:
her coat hangs long and narrow, the cables drop vertically before curving out
to the machine parts, the wing's long cables trail straight down.

=== WEIGHT — everything except the fragments must look heavy ===

  - THE WOOL compresses and flattens where it rests on her shoulders, and
    stretches long where it hangs. It never floats outward.
  - EVERY CABLE SAGS in a deep curve. No cable is a straight line. Thicker
    cables sag more.
  - EACH MACHINE PART hangs BELOW where its cable attaches, pulling that cable
    straight and taut above it while the slack gathers underneath.
  - HER COAT PULLS DOWN on her shoulders and creases there.
  - Only the glitch fragments rise. They have stopped being matter.

=== HER DESIGN ===

  - Dark brown skin, bright green eyes
  - SHEEP WOOL HAIR: cream-white, drawn as about a dozen BIG rounded lobes with
    thick outlines. Big simple bumps, not many small curls.
  - TWO GREY HORNS curling back, drawn large and clearly clear of the wool so
    they read in silhouette
  - A violet visor pushed up on her forehead — one simple flat shape
  - One round glowing amber lens at her right temple
  - A heavy wool COAT worn open, with a clear collar and hem so it reads as a
    separate garment from her hair
  - Black bodysuit and shorts
  - Neon lime wraps on thighs and shins — big flat blocks of colour
  - Cream bandage on her lower legs

Hair and coat must NOT merge into one mass. Together they take up about a
third of the image, not two thirds.

=== COLOURS — use only these, flat, one shadow tone each ===

  neon lime     #B4DC28     gold current   #E8B13A
  wool cream    #E3D6C2     wool shadow    #C8B4A0
  dark skin     #8C6B55     skin shadow    #78503C
  black         #141414     visor violet   #C9A6FF
  grey metal    #9AA0A6

Do not introduce other colours. Keep the total number of distinct colours in
the finished image LOW — this is a flat-shaded game sprite.

=== POSE AND FACE ===

Hanging upright in the air, squared to the viewer, shoulders low and level.
Arms loose at her sides, hands open and empty. Chin DOWN, looking up at the
viewer from under her brow.

She must look OMINOUS and IMPOSING. This is a boss. Not cute, not cosy.

Her teeth are GRITTED:
  - Lips parted and pulled back horizontally
  - Upper and lower teeth PRESSED TOGETHER along their whole length — a thin
    closed line of teeth, not an open mouth
  - Brows drawn down and in, a hard crease between them
  - Eyes narrowed and fixed on the viewer

Draw the face with FEW, BOLD marks. At this size it is two angry eye shapes,
one hard brow line and one gritted mouth line. Do not render it finely.

  X No smile. X No grin. X No raised mouth corners.

Do NOT draw a T-pose. Do NOT stand her on the ground. Do NOT draw her sitting.

=== KEEP HER COMPACT ===

Her cell has to stay narrow or she renders smaller than everyone else. The
wing, the machine parts and the fragments must all stay CLOSE to her body —
nothing further out sideways than about one of her body-widths, and nothing
above her head by more than half a head-height.

Spread nothing wide. Tuck it all in around her.

=== BACKGROUND ===

Plain flat WHITE and completely empty. No magenta, no pink, no texture, no
text, no logos, no UI panels, no title cards, no second view.

=== CHECK BEFORE YOU FINISH ===

  1. Is it drawn FLAT — no gradients, no painted texture, no rendered noise?
  2. Would the silhouette alone still read as her?
  3. Are there 10-14 LARGE rectangular fragments, none tiny?
  4. Are there only 3 machine parts, each about head-sized?
  5. Is the wing 8-10 thick cables on ONE side, making one bold shape?
  6. Is she floating, with a separated shadow below?
  7. Does every cable sag, with the heavy parts hanging below their cables?
  8. Are her teeth gritted with no smile?
  9. Is everything tucked close to her body rather than spread wide?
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
