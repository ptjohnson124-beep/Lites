# Temper Husk

## What the canon gives us

There is **no Temper Husk in the tracker.** The husks that exist are glitch,
choir, wings, cantor, fear, demon, artillery and crew. This one is new and
the concept art defines it.

What the file does establish, and what this has to be consistent with:

**A husk is a burned-out Ritualized remnant.** Catalogued `cat:"Angel"`.

> **Cantor Husk** — *"burned-out Ritualized remnant. Whatever Cantor this
> used to be, the person's long gone. The output isn't."*
>
> **Glitch Husk** — *"corrupted WINGS-signal remnant. Barely holding a shape.
> The signal keeps trying to finish a sentence it started decades ago."*
> `virtualized: true`
>
> **Render Shard** — *"off anything virtualized or husked — a piece of a
> thing that was drawn rather than born."*

**"Temper"** appears twice, neither as a creature: the Reformist Smith's
`TEMPER` ability (*"doesn't just fix what broke, it makes it better than it
was"* — restores real exo plate) and the `ANCESTOR_TEMPERED` engine
refinement.

## What the art shows

`sprites/temper_husk/ref/temper_husk_concept.jpg`

A huge pale feathered angel-thing, hunched with its wings wrapped around
itself. Built out of dead consumer hardware:

- a **CRT monitor** worn at the chest, screen reading **GAME OVER**
- a second monitor-head up top, between two heavy black curved horns
- a blue **camera** and a white round **lens-eye** flanking it
- a red **game controller** gripped in clawed hands
- a **screwdriver**
- a retro **games console** and scattered **cartridges**
- **cables** everywhere, looping loose
- bird **talons**, and a long pink tongue or viscera trailing from the mass

**GAME OVER is the whole character in two words** — the husk rule says the
person is gone and the output isn't, and this one is still displaying.

Thematically it sits between two existing designs: **Evie's ritualized
form** (a CRT where her head should be) and **Angi** (a weapon built out of
gaming hardware). That is a reason to keep it, not a problem.

## Measured against the cast

| | husk art | cast | |
|---|--:|---|---|
| median luminance | **135** | 37–81 | far too light |
| dark share | **15.7%** | 34–94% | far too light |
| saturation | 29.6% | 11–29% | at the ceiling |
| contrast | 55.3 | 20–66 | fine |
| colours @800 | 3269 | 150–647 | palette lock handles it |
| edge density @90 | **18.81** | under 22 | **already fine** |

The detail level is not the problem, which is unusual and worth noting — the
density and busyness of this piece survive the shrink. **Brightness is the
only real deviation**, and it is the same correction Angi needed.

## Build order

1. base sprite ← current
2. idle — two 2×4 sheets, via `tools/angi_idle_build.py`'s pattern
3. keyed into the tracker, and a bestiary entry written for it

## Open question, not blocking

Nothing in the file connects "Temper" to this design. It may want a record
of its own once the sprite exists, saying what tempered thing burned out to
leave it.

---

# PROMPT 1 — Temper Husk, base sprite

**New chat. Attach `temper_husk_concept.jpg` as IMAGE A and
`sprites/CAST_STYLE_REFERENCE.png` as IMAGE B. Nothing else.**

Built on the pattern that landed Angi after ten tries: short prompt, the
design shown rather than described, the cast attached as the style anchor.

```
Draw a full-body game sprite of the creature in IMAGE A, on a plain white
background.

IMAGE B shows four characters from the game it belongs to. Match them in
STAGING, COLOUR GRADE, LINEWORK and level of detail. It has to look like it
belongs in that line-up.

Keep IMAGE A's design exactly. Only the staging and the colour change.

RULES:

1. STAGING — straight on, eye level, flat camera, exactly like IMAGE B. No
   low angle, no perspective. Full body, head to feet, nothing cropped.

2. POSE — standing on its bird talons, hunched forward, wings half-wrapped
   around itself the way they are in IMAGE A. Heavy and settled, taking its
   own weight. Not flying, not rearing up.

3. MAKE IT MUCH DARKER. This is the big change. IMAGE A is a pale, bright,
   rainbow-coloured piece and the game it is going into is grim and worn.
     - the feathers go from white to a dirty grey-brown, lit on top and
       deeply shadowed underneath
     - roughly two thirds of the creature sits in shadow
     - the bright cables lose most of their colour — dull them to muddy
       blues and ochres
     - the only things that stay vivid are THE GLOWING CRT SCREEN and one or
       two small hardware indicator lights
   Everything else is muted and filthy.

4. THE SCREEN IS THE FACE. The CRT at its chest is the brightest thing in
   the image by a wide margin — a sickly green glow reading GAME OVER. It
   should be the first thing anyone's eye lands on.

5. KEEP THE HARDWARE, exactly as in IMAGE A: the chest CRT, the monitor-head
   above it, the blue camera, the round white lens-eye, the red controller
   in its claws, the console, the scattered cartridges, the loose cable
   loops, the screwdriver. Scuffed, dusty, dead.

6. KEEP the two heavy black curved horns and the long pink tongue trailing
   from the mass.

7. RENDERING — clean cel shading. Large flat areas with hard-edged shadow
   shapes, light from the upper left. Detail means STRUCTURE: feather edges,
   panel lines, cable runs, the grille of the monitor. It does NOT mean
   texture — no speckle, no grain, no mottling over every surface.

8. Line weight varies: heavy on the outer silhouette, finer inside.

9. Background plain flat WHITE, completely empty. No signature, no text
   anywhere except GAME OVER on the screen itself.

CHECK: straight-on camera; standing on talons; mostly dark and muted; the
CRT is clearly the brightest thing; all the hardware from IMAGE A is
present; clean surfaces not textured; plain white background.
```
