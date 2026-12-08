# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | half-ritualized base | new chat | `angi_prior_state.png` + `angi_ORIGINAL_art.jpg` | **v5 ready** |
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

# PROMPT 1 v5 — Angi, half ritualized, SILHOUETTE FIRST

**New chat. Attach `angi_prior_state.png` as IMAGE A and `take3_half_ritual.png`
as IMAGE B.**

Take 3 (v4) was good art and the wrong shape. Rendered at the 63–96 px the
tracker draws at, the machine parts hanging out to her left visually balanced
the wire wing on her right, so she read as a **symmetrical winged moth** — and
the one-sided wing was the entire signal that she is half-transformed. Her body
was about 18 px wide on screen.

Two things changed in how this is briefed:

- **Colour count is no longer mentioned.** Take 3 measured 1885 against a 650
  ceiling and it does not matter — the export palette-locks it, the same way
  Maverick went 670 → 112 with no visible loss. Asking for it wasted words.
- **The brief now leads with the silhouette**, because that is the one thing
  that cannot be repaired after generation.

```
I am giving you two images of a character called Angi.

IMAGE A is Angi as she is now: half-transformed, glitching apart, gold current
crawling over her.

IMAGE B is a previous attempt at this exact sprite. The ARTWORK is right — the
design, the colours, the costume, the hardware, the mood are all correct and
should be kept. Only its COMPOSITION is wrong, and that is what you are fixing.

YOUR TASK: redraw IMAGE B with a different silhouette, on a plain white
background.

=== WHAT IS WRONG WITH IMAGE B ===

This is a game sprite displayed about 90 PIXELS TALL — smaller than a
thumbnail. At that size IMAGE B fails, for one reason:

The floating machine parts spread out to her LEFT, and the cable wing spreads
out to her RIGHT, by roughly the same amount. Shrunk down, those two balance
each other and she reads as a SYMMETRICAL WINGED INSECT. Her actual body
becomes a thin dark strip in the middle, too narrow to see.

The whole point of this character is that she is HALF transformed — one side
of her is becoming something else. A symmetrical silhouette destroys that.

=== THE FIX — ONE SIDE ONLY ===

  - The CABLE WING stays, on her LEFT shoulder (the viewer's RIGHT). It is the
    ONLY thing allowed to extend outward from her body.
  - The MACHINE PARTS move IN. They now hang CLOSE against her, tucked at her
    shoulders, chest and hips, OVERLAPPING her coat and body. They must sit
    inside her own outline, not float out on long cables beside her.
  - Her LEFT side (viewer's right) = winged, frayed, coming apart.
    Her RIGHT side (viewer's left) = clean, solid, close to her body, nothing
    sticking out.

Seen as a black shape with no detail, she should look like a standing figure
with ONE wing. Lopsided. Not a butterfly.

=== THE OVERALL SHAPE ===

The finished image must be clearly TALLER THAN IT IS WIDE — about two units
wide to three units tall. IMAGE B is nearly square, which is the problem.

  - Nothing extends sideways from her body by more than about half her own
    body width, except the single wing.
  - Nothing extends above her head by more than half a head-height.
  - Her body should occupy at least a THIRD of the total image width. In
    IMAGE B it is less than a fifth.

Tuck everything in tight around her.

=== THE SHAPE BUDGET — the hard constraint ===

Measured against two sprites from this game that already work at 90 px:

              separate objects   noise level at 90px
  Maverick          ~20                 19.2
  Neven             ~15                 21.2
  IMAGE B          300+                 36.7   <- unreadable

IMAGE B fails not because its details are small but because there are TOO
MANY SEPARATE THINGS. Around thirty wool lobes, forty cables, two hundred
glitch specks, six machine parts each with internal detail.

THE WHOLE IMAGE MUST CONTAIN NO MORE THAN ABOUT 35 SEPARATE VISIBLE OBJECTS.
Count them as you draw. The budget:

  her body, head, two arms, two legs             6
  wool hair, drawn as 8 ROUNDED LOBES            8
  the coat as ONE shape with a collar and hem    2
  two horns                                      2
  visor and amber lens                           2
  two neon lime leg wraps                        2
  wing cables — 8 thick ones ONLY                8
  glitch fragments — 12 blocks ONLY             12
  gold arcs — 5 thick forks ONLY                 5
  machine parts — 3 simple blocks                3

Anything not on that list, do not draw. No small bolts, no panel lines, no
cable clips, no connectors, no studs, no speckle, no dust, no texture marks,
no extra straps. Every one of those costs budget and buys nothing at 90 px.

When in doubt between two shapes and one, draw one.

=== MAKE EVERY FEATURE BIGGER ===

A feature smaller than about 1/30th of her body height disappears completely.
IMAGE B's detail is far too fine. Redraw these LARGER and FEWER:

  GLITCH FRAGMENTS — IMAGE B has hundreds of tiny specks that turn into noise.
  Use 10 to 14 fragments TOTAL, each a hard-edged rectangle about the size of
  her hand or bigger, each a flat block of solid colour with no detail inside.
  Keep them close around her head and left shoulder. Add two or three
  horizontal slices of her head shifted sideways by half a head-width.

  CABLES — IMAGE B's cables are thin and read as grey fuzz. Use FEWER and much
  THICKER. The wing is 8 to 10 cables, each as thick as her finger, fanning up
  and then falling so it reads heavy, together making ONE bold wing shape.

  GOLD CURRENT — IMAGE B's arcs are fine and branching and vanish at size. Use
  5 or 6 arcs TOTAL, each thick and boldly forked.

  MACHINE PARTS — use only THREE, each about the size of her head: the
  smartphone slab with its three camera lenses as big simple circles, a grey
  finned heatsink block, and a neon lime roll-cage section. Drop the Switch,
  the console and the small devices — at this size they are clutter.

  HER FACE — at 90 px it is two angry eye shapes, one hard brow line and one
  gritted mouth line. Do not render it finely.

=== KEEP EVERYTHING ELSE FROM IMAGE B ===

Her design in IMAGE B is correct. Keep it exactly: dark brown skin, green
eyes, cream wool hair in big lobes, the open wool coat, the violet visor on
her forehead, the amber lens, black bodysuit, neon lime leg wraps, cream
bandages, the floating pose with feet off the ground and a shadow below, the
open empty hands, the gritted teeth.

TWO ADDITIONS IMAGE B IS MISSING:

  1. TWO GREY HORNS curling back from her head. Draw them LARGE and clear of
     the wool so they show in silhouette. IMAGE B has none.
  2. Her coat must read as a separate garment from her hair — a visible collar
     and hem, so the two cream masses do not merge.

She is holding nothing. There is no game controller.

=== MOOD ===

Ominous and imposing. A boss. Chin down, looking up at the viewer from under
her brow, teeth gritted, no smile of any kind.

=== RENDERING ===

Flat cel shading, clean black line art, hard-edged shadows, big simple shapes.
No gradients, no airbrushing, no painted texture, no noise.

=== BACKGROUND ===

Plain flat WHITE and completely empty. No text, no logos, no panels, no second
view.

=== CHECK BEFORE YOU FINISH ===

   1. Can you count the separate objects, and is the total under about 35?
   2. Is the image clearly taller than it is wide, about 2 wide to 3 tall?
   3. As a black silhouette, does she read as a figure with ONE wing — lopsided,
     not symmetrical?
   4. Is the wing the only thing extending outward?
   5. Are the three machine parts tucked in tight, overlapping her body?
   6. Is her body at least a third of the total image width?
   7. Are there only 10-14 glitch fragments, each hand-sized or bigger?
   8. Are the wing cables thick enough to read as one bold shape?
   9. Are the two horns visible and clear of the wool?
  10. Are her teeth gritted with no smile?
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
