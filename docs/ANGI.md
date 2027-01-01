## 2026-12 — simple redo, this session's workflow

Her real name is **Angiel**. Decided to stop extending the old
measurement-driven pipeline below (edge density / flatness / colour-count
acceptance tests, built for packed sprites at 63-96px) and instead redo
her base art the same simple way as every other character this session:
reference images + one numbered prompt + iterate, full detail allowed
since this is a standalone illustration, not a packed sprite.

This redo is her **clean base — no ritualization glitch, no gold cracks,
no fragmentation.** The user's brief for it made no mention of the
glitch/ritualization effects at all, which matches the pattern every
other character followed (clean base first, corrupted/hostile variant as
a separate later pass — see Mira's Prime Distortion, Zalir's Error
reveal). The old doc below argues she has no "un-ritualized" state in
canon and that the half-ritualized look IS her default — that's still
presumably true lore, but it isn't what this base art pass covers; if a
ritualized/glitched version is wanted later, treat it as its own task,
same as Mira/Zalir's second states.

Reference used: `sprites/angi/ref/angiel_source_clean.jpg` — a cleaner,
higher-detail copy of the same 羊仙/SHEEP FAIRY source art, supplied by
the user, with no glitch overlay. This also follows the old doc's own
best-practice lesson (never attach a rejected/prior generation — attach
the concept art and start fresh).

New identity details from the user, not in the old doc below:
- She has an **adult, voluptuous build** — full thighs and bust, not the
  lean/young-teen proportions the rest of this session's cast has.
- Her **horns read as mechanical receivers/antennae**, not purely organic.
- **The padding in her clothing is what lets her hover slightly** — a
  simpler in-fiction mechanism than the old doc's "ritualization is
  eating her from the top down" explanation, though both can coexist.
- **Hooves and eyelashes should be clearly visible.**
- Her eyes have **horizontal, rectangular "minus-sign" pupils**, like a
  real sheep/goat's.
- The weapon, its wires, and her hair/wool all need to be **hyper-
  detailed**, not simplified — this is the opposite instruction from the
  old sprite-legibility budget below, and that's fine, this art isn't
  being packed down to 90px.
- **The weapon's weight should crack the ground** directly beneath where
  it rests — the one deliberate, scoped exception to this session's
  usual plain-white-background rule; nothing else about the background
  changes.
- Her current clothes read as "kinda basic" and want a light rework, not
  a full redesign.

## Base — approved
`sprites/angi/ref/angiel_base_FINAL_APPROVED.png`. Landed everything
except the horizontal slot-shaped goat pupils — four attempts across two
tools, including an isolated minimal fresh-chat try with a real goat-eye
photo, all came back with ordinary round pupils. Logged as a real limit
of this approach (a precise shape inside an already-small iris on a
full-body illustration), not a wording problem, and the user chose to
accept round pupils rather than keep spending generations on it.

Landed: adult/voluptuous/towering build, open purple energy arc above
her head (not a headband), cream-white eyelashes, mechanical
receiver-horns with cables running to her hair/shoulder, a waist-mounted
device as the actual source of her hover-glow, hyper-detailed
weapon-rig/cables/wool, large hooves with cream leg-wrap covering most
of the shin, a black jacket clearly distinct from her cream wool/hair,
consistent green nail colour, and a small cracked-ground patch under
the weapon's own weight.

---

# Angi — ritualized form

Her design is not being invented. Almost all of it is already written into
`tracker/BLACKBOX_MERC_OS.html`; this file is the extraction, so it stops
being re-derived.

## Her unit record

```
name: Angi          role: "Reversed Ritual"      cat: Angel / sub: Artificial
ico: halo           acc: #c9a6ff                 soulEngineType: voidnull
hp 210   pow 18  prec 18  soul 24  def 15  eva 34  atk 20
hz: min 15, max 400, stable 130-300, current 210
weapon: RAM-SPAWNER — Angi's own build (melee, slash)
downQuote: "(halo inverts)"
```

She is a **WINGS virus carrier**, and pairs with Vergil as the *Anomaly Pair*
("two carriers of impossible tech — Abel fragment, reversed ritual").

### The engine — why she is boss-adjacent

> IMPRINT NODE — ANGI/NP-00 "Unmade Engine" (**not a Lite**)
> Form: **no fixed shape. A scar with momentum, not a designed system.**
>
> standard Ritualization overwrites the soul and reshapes the body from the
> inside out. **Angi's reversal inverted this catastrophically** — in fighting
> the process off, her own body **consumed her Soul Engine** as the price of
> coming back. She won. She also doesn't have an engine anymore in any sense
> the rest of the team's engines mean the term.
>
> `fuel: HP, not MF — she spends herself, there is no pool to draw from`
> `active THE_PUSH()  passive DOESNT_STOP()  passive EROSION_PROOF()`
> `ultimate THE_UNMADE_HOUR()`

A fully ritualized Angi is **the thing she won against, finished**. That is the
whole design brief in one line.

### Her ritualized form, already specified

```
"Angi": { form: "Cantor (unimaginable raw power)",
          desc: "a Cantor built from nothing but overwhelming, undocumented force.",
          regenMult: 1.2,
          maskColor: "#e8b13a", maskGlow: "rgba(232,177,58,.5)" }
mask: "UNDOCUMENTED. UNCONTAINED. UNMAKE."
full: "ANGI OUTPUTS. NO RECORD OF WHAT SHE BECOMES EXISTS, OR EVER WILL."
```

**Cantor-Class** in the bestiary: 144Hz, "Seraphic Needle", group *Ritualized*,
level 18, crystal eye, Whisperlink micro-prayers, weakness Overstimulation
Collapse.

### Her two states in play

`angiAllOut` drives a bar in the unit card: **HOLDING BACK** at 35%, slate
`#5a6f85` — **ALL OUT** at 100%, red `#ff6b70`. Her barks are cheerful and
apologetic ("Oops. Sorry! Kind of.", "I did NOT mean to hit that hard—"), which
is the point: the ritualized form is her with nothing held back.

### Crowned

The bestiary already contains an **"Antenna-Crowned Cantor"**. The reference
mecha has exactly those trailing antennae, so the crowned state is named and
described before it is drawn.

## Measured palette

From `sprites/angi/ref/angi_prior_state.png`, magenta backdrop masked out:

| element | mean | dominant buckets |
|---|---|---|
| lime armour | **`#B4DC28`** (original) | filtered edit reads `#A0B43C` |
| gold arcs | `#DCCB6E` | `#C8C850` `#B4C850` |
| cream fur | `#E3D6C2` | `#C8B4A0` `#F0DCC8` `#DCC8B4` |
| dark skin | `#8C6B55` | `#78503C` `#A08C78` |
| black kit | `#201B17` | `#141414` `#000000` |

**CORRECTION, AND THEN A CORRECTION OF THE CORRECTION.**

This file first said the gold arcs were the ritualization leaking out of her.
It was then "corrected" to say that was wrong — that the arcs were a filter
artefact, because `angi_ORIGINAL_art.jpg` has none and `angi_prior_state.png`
does.

**The first version was right.** The two images are not an original and an
edit of the same thing. They are two different states:

| file | what it is |
|---|---|
| `angi_ORIGINAL_art.jpg` | the **source illustration** the design is adapted from (a sheep-god gaming shut-in). Reference for hardware and silhouette only. |
| `angi_prior_state.png` | **Angi herself, as she currently is: half ritualized.** The gold arcs and the glitch fragmentation are her condition, not post-processing. |

So the gold arcs are canon and must never be dropped from her sprite. The
colour reading still stands on its own terms though — the saturated lime
`#B4DC28` from the source is truer than the warm-cast `#A0B43C`.

The lesson, since it cost a whole generation: **two images of a character are
not necessarily the same image twice.** Ask which state each one shows before
calling either of them an artefact.

Her tracker accent `#c9a6ff` is not missing from the art either — it is the
violet iridescence on the visor.

## The rule ritualization follows in this world

From the existing art, not from theory. **Evie idle** is a grey, dead-eyed
chibi; **Evie ritualized** is a formal black suit with vivid blue-magenta hair
and *a CRT television showing colour bars where her head should be*; **Evie
crowned** is the same with the screen torn to static and a doll in her arms.

Ritualization does not mean "the same character, glowing". It **overwrites the
person with a symbol**. That matches the engine text exactly — *reshapes the
body from the inside out*.

The **G:Wings Husk** shows the other end: a flat black de-featured silhouette,
red speckling, torn render-fragment wings, a red mark where a halo would be.
*"Barely holding a shape."*

So Angi's ritualized form keeps only what proves a person was there — her
cream-white hair, what is left of her fur coat, and her arcs — and replaces
everything else. Her inverted halo carries the meaning.

## Build order

1. ritualized base sprite ← current
2. ritualized idle
3. prior-state base + idle (**the transformation is gated on this**; she has no
   sprite at all yet and is not in CAST)
4. transformation clip — note `transform` is not one of the roles the feed
   knows, so it packs fine but needs wiring before it will play
5. crowned (Antenna-Crowned Cantor)

## Reference files

| file | what it is |
|---|---|
| `sprites/angi/ref/angi_ORIGINAL_art.jpg` | **the true original — use this for palette and detail** |
| `sprites/angi/ref/angi_prior_state.png` | a filtered edit of the above; warm cast, added glitch and gold arcs |
| `sprites/angi/ref/take1_prior_base.png` | first generated base sprite; rejected, see below |
| `sprites/angi/ref/ritual_form_reference_RED.jpg` | the silhouette to recolour; **red is wrong**, it recolours to lime + gold |


## What the original art actually shows

The source piece is titled 羊仙 / **SHEEP FAIRY** / 羊の神, subtitled
*Royal house Internet addiction syndrome* (御宅网瘾综合征). She is a sheep god
who became a gaming shut-in. Angi keeps all of it: **horns, sheep-wool hair,
wool coat.**

### The RAM-SPAWNER is a gaming rig, not a gun

This was got badly wrong on the first pass, which described "a melee striking
weapon on a heavy rectangular frame" and produced a generic sci-fi cannon. The
original shows:

- a **giant smartphone** chassis forming the main body — the triple camera
  array and flash are plainly visible on the back
- a **Nintendo Switch** docked into the left side, neon green and pink Joy-Cons
- **PC heatsink panels** in grey and silver
- a **console** at the base
- a lime roll-cage frame over the top with white stripe markings
- heavy black and green cables looping off it and pooling on the floor

The name stops being arbitrary once you see it: **RAM**-SPAWNER. So does her
whole kit — Rising Guard, Heavy Cancel, Guard Break, and *Meter Burn Finish,
"her own added flair, not copied from any game, a technique she wrote herself
once she understood the pattern language well enough."* Her pick quotes are
fighting-game quotes. She is a gamer and her weapon is her setup.

### She fights by playing

She does not swing the rig. She holds the **lime-green controller**; the rig
follows her, tethered by its cables. The fighting stance and the controller are
the same joke, and the mechanics already agree with it.

### The expression is not a grin

The first generated base had her grinning, because the prompt asked for one.
It should be **teeth gritted, jaw clenched** — tension, not delight. Her unit
card runs a bar between `HOLDING BACK` (35%, slate `#5a6f85`) and `ALL OUT`
(100%, red `#ff6b70`). The clenched jaw *is* the holding back. Her cheerful,
apologetic barks are what she sounds like with it held.


## She is half ritualized RIGHT NOW

This is her default state, not a stage to pass through, and it is what the
base sprite has to show. Measured on `angi_prior_state.png`, the breakup is
not evenly spread:

| | fragment pixels |
|---|--:|
| top third | **6205** |
| middle third | 3834 |
| bottom third | **1342** |

**She is coming apart from the head down**, roughly five to one. Her feet are
still whole. That single fact does a lot of work: it gives the transformation
a direction, it explains why she floats (the weight is leaving her top first),
and it keeps her readable as a person from the waist down.

### What the sprite needs that kept getting left out

Recorded because these were dropped from three consecutive briefs:

1. **The glitch itself** — hard-edged rectangular blocks, displaced scanline
   slices, cyan `#4FD6E8` and warm chromatic split at the torn edges. Never a
   blur, never a soft glow.
2. **Weight physics** — the wool compresses where it rests and stretches where
   it hangs; every cable sags in a real curve; each machine part hangs *below*
   its attachment point and pulls that cable taut above it. Only the glitch
   fragments rise, because they have stopped being matter.
3. **Floating** — feet off the ground with a separated shadow, and everything
   loose hanging in a dead plumb line, which is what actually sells it.
4. **The wire wing** — dozens of cables fanning from **one** shoulder blade
   only. The asymmetry is the half.
5. **The machine coiled to her** — the rig's parts hang around her on cables
   like extra limbs. She holds nothing. No controller.
6. **Ominous and imposing.** She is boss-adjacent. Chin down, looking up from
   under the brow, teeth gritted. Not cosy, not cheerful.

## Scale is a design constraint, not a finishing step

Measured, after v3 was written as a brief for an illustration rather than a
sprite:

| | colours at 800px |
|---|--:|
| Angi's reference art | **1251** |
| generated take 2 | 960 |
| Maverick's accepted sheet | 549 |
| house range | 150–647 |
| Cole's rejected rebuild | 1326 |

Her art sits beside the Cole rebuild that was thrown out for looking like it
came from another game. And `bb_atlas.py` puts the cast on screen at **63–96
px tall**; rendered at that size the reference's glitch, cables and face are
all sub-pixel mush.

**The rule that falls out: a feature smaller than ~3% of body height does not
exist.** Every idea survives, but only rebuilt at a size that reads:

| idea | illustration version | sprite version |
|---|---|---|
| glitch | hundreds of fine fragments, chromatic fringing | **10–14 hand-sized slabs**, no fringing |
| gold current | fine branching web | **5–6 thick forked arcs** |
| the machine | phone, Switch, heatsinks, console, stylus | **3 head-sized pieces**; the rest clutters the outline |
| wire wing | dozens of thin cables | **8–10 finger-thick cables**, one bold shape |
| face | fully rendered | two eye shapes, one brow line, one mouth line |

Also: keep the cell narrow. `commonFigure()` takes the minimum of
`unit * min(1, avail/cell_w)` across the whole cast, so a wide cell does not
just shrink her — it can shrink **everyone**. The wing, parts and fragments
stay within about one body-width sideways and half a head-height above.

## Take 3: good art, wrong shape

The v4 generation (`sprites/angi/ref/take3_half_ritual.png`) is the best
Angi so far and still unusable, for a reason that only appears at display
size.

Rendered at 63–96 px, **the machine parts hanging out to her left balance the
cable wing on her right**, and she reads as a symmetrical winged moth. Her
body becomes a dark strip roughly 18 px wide. The one-sided wing was the
entire visual signal that she is half-transformed, and the composition
cancels it.

Measured: content extent 1036 × 1425, aspect **0.73** — nearly square.

### What can and cannot be fixed after generation

Worth separating, because three briefs were spent on the wrong half:

| problem | fixable in post? |
|---|---|
| colour count (1885 vs 650 ceiling) | **yes** — the export palette-locks it; Maverick went 670 → 112 with no visible loss |
| painterly rendering | mostly — the lock flattens a lot of it |
| detail too fine to read | no |
| wide or symmetrical silhouette | **no** |
| body too small a fraction of the cell | **no** |

So colour count should not be briefed at all. It cost words in v4 for
nothing. The brief's job is the silhouette, the feature sizes and the aspect
ratio — the things that are decided at generation time and permanent after.

### The composition rule for this character

One side only. The wing extends; nothing else does. The machine parts tuck in
against her body and overlap her outline rather than floating out beside her.
As a black shape she must read as a figure with **one** wing — lopsided. Image
clearly taller than wide, roughly 2:3, with her body at least a third of the
total width.

## The measurable target: a shape budget

Benchmarked take 3 against two sprites from this game that already read at
90 px. The discriminator is not colour count or detail size — it is **how
many separate things are in the picture.**

| at 90 px | width | colours | **edge density** |
|---|--:|--:|--:|
| Maverick (works) | 39 | 176 | **19.2** |
| Neven (works) | 26 | 97 | **21.2** |
| Angi take 3 | 41 | 355 | **36.7** |

Edge density is mean pixel-to-pixel contrast — a direct measure of visual
noise. Working sprites sit at 19–21. Take 3 is nearly double.

Counting objects explains it. Maverick is roughly twenty: hood, hair, face,
jacket, two sleeves, two hands, chest rig, a few straps, trousers, two boots,
mask, horns. Take 3 is north of three hundred: ~30 wool lobes, ~40 cables,
~200 glitch specks, 6 machine parts with internal detail.

**Acceptance test for any sprite from here on: edge density under ~22 and
colour count under ~200, measured at 90 px.** Both are cheap to check before
committing to an idle, and both would have caught this before three
generations were spent on it.

The budget written into prompt v5 totals about 35 objects. It is deliberately
tighter than Maverick's twenty plus her extras, because the wing, the glitch
and the machine parts are the whole character and have to survive.

### What the crop test showed

Deleting the left-hand machine parts from take 3 and re-cropping moved aspect
0.75 → 0.47 and silhouette symmetry 0.726 → 0.668, and she stopped reading as
a moth. **She was still mush.** Composition and legibility are two
independent failures; fixing one does not touch the other.

## Take 4: the two kinds of simplicity

The shape budget worked. Take 4 is one-winged, taller than wide, inside the
object count, and correctly proportioned — **2.4 faces tall against Neven's
2.4 and Maverick's 2.7**, so head size was never the issue. It still reads as
a cartoon, and one measurement says why:

| | flatness | mid-tones |
|---|--:|--:|
| Maverick | **22.4%** | 37.2% |
| Neven | **23.2%** | 68.9% |
| Ralkis | 32.7% | 8.5% |
| **take 4** | **53.4%** | 19.2% |

Flatness = share of pixels in a completely uniform 3×3 neighbourhood, i.e.
no modelling at all. Take 4 is **more than double** the working sprites.

**The mistake was conflating two different simplicities.** Reducing the
number of objects is what sprite scale demands. Reducing the *rendering* of
each object is what makes something look like clip art — and v5 asked for it
in as many words: "big simple shapes", "flat blocks of colour", "do not render
it finely". Maverick is twenty objects and every one is fully cel-shaded with
a lit side, a shadow side and a contact shadow.

| | right lever | wrong lever |
|---|---|---|
| legibility at 90 px | fewer objects | less shading |
| house style | full cel modelling | flat fills |

### Acceptance tests now, cumulative

Measured on the finished sprite, scaled to 90 px for the first two:

| test | target | why |
|---|---|---|
| edge density | **< 22** | more than that is mush at display size |
| colours @ 90 px | **< 200** | matches Maverick 176, Neven 97 |
| **flatness** | **22–33%** | over ~45% reads as a cartoon sticker |
| silhouette symmetry | **< 0.70** | higher reads as a moth, not a half-transformed figure |
| aspect | **~0.5–0.65** | keeps the cell narrow; a wide cell shrinks the whole cast |

## The cast has a colour grade, and she was outside it

Take 4 placed beside six cast sprites, all measured on the figure only with
backgrounds keyed out:

| | dark % | median lum | contrast | **saturation** |
|---|--:|--:|--:|--:|
| Ralkis | 94% | 37 | 20.1 | 29% |
| Mrs Namesin | 86% | 43 | 35.8 | 23% |
| Kevanna | 72% | 45 | 66.5 | **11%** |
| Maverick | 68% | 57 | 64.0 | **11%** |
| Neven | 51% | 70 | 40.0 | 24% |
| Vergil | 34% | 81 | 62.0 | 16% |
| **Angi take 4** | 49% | **83** | **82.8** | **33%** |

She is the lightest, the most saturated and the highest-contrast figure in
the cast. Kevanna and Maverick run at **11% saturation** — almost greyscale
with small colour accents — and Angi is three times that, with near-white
wool against pure black.

**The house style is muted and grimy with one or two burning accents.** That
is where the drama comes from: a dark figure, a little colour. A bright
figure everywhere has no accent left to burn.

### A measurement error worth recording

The first pass at this reported take 4 at **28% dark** and concluded she was
far too light. That was wrong. Take 4 is a PNG with no real alpha, so an
`alpha > 40` mask selected the whole bounding box including the white
background, which diluted the number. Keyed properly on non-white she is 49%.

Cast atlases have genuine alpha; generated sprites arriving on white do not.
**Key by colour, not by alpha, whenever the two sources are mixed in one
comparison.**

### Grade targets for any new sprite

| | target | note |
|---|--:|---|
| saturation | **11–24%** | Kevanna and Maverick are 11% |
| contrast | **35–66** | over ~70 is poster art |
| median luminance | **45–70** | over 80 is the lightest in the cast |
| dark share | **≥ 60%** | most of the figure sits in shadow |

## Why takes 4–7 all came back flat

Each prompt attached the previous attempt and asked for edits. That locks in
the earlier rendering: darkening a sticker gives a dark sticker. It is the
same failure that cost five takes on Maverick's face, and it was repeated
here after being written down.

**Rule: never attach a rejected generation.** Attach the concept art and the
cast, and start over.

## "Simple" was the wrong word, twice

The shape budget correctly identified that take 3's ~300 objects were
unreadable at 90 px. It was then written into the prompt as *"big simple
shapes", "flat blocks of colour", "do not render it finely"* — and that
produced the cartoon.

Maverick disproves the inference. He has straps, buckles, panel lines, a
mask and cables; he is dense. He reads at 90 px because his **value
structure** is strong — one big dark mass, two bright accents, detail living
inside it. Edge density 19.2 with all that detail present.

| what actually governs legibility | what does not |
|---|---|
| big clear value masses | low object count |
| a dark figure with 1–2 bright accents | flat fills |
| strong silhouette | absence of interior detail |

Detail is not the enemy. Flat vector rendering is. The budget stays as a
diagnostic (edge density < 22) and is dropped as an instruction.

## Her size

**Towering — the tallest character in the cast**, above Neven, and staged
from a **low angle looking up at her**. No other cast sprite is staged that
way; it is deliberate, she is boss-adjacent.

Consequence for keying her in later: her drawn body needs to exceed Neven's
**194**, which means a `unit` below his 87.6. Measure the drawn body and set
it from that, not from the ratio — see the Maverick entry for why the ratio
misleads.

## The low angle was a mistake

v8 staged her from below to sell her height. It was offered as an option and
chosen, and it does not survive the format.

Perspective puts the nearest thing largest. From below, that is her legs — so
at 90 px the sprite is two enormous bandaged legs and a brown mass, with her
head tiny and buried in the wool. **The head is what identifies a character
at sprite size**, and the camera angle is what destroyed it.

Every cast sprite is staged flat and eye-level. That is not a stylistic
accident; it is what survives being shrunk to a thumbnail. **A character's
size has to come from being drawn larger and longer-limbed, never from the
camera.**

## Take 5 scorecard

| test | take 5 | target | |
|---|--:|---|---|
| colours @90 | 158 | <200 | ✓ |
| contrast | 48.6 | 35–66 | ✓ |
| median luminance | 67.3 | 45–70 | ✓ |
| saturation | 23.4% | 11–24 | ✓ |
| dark share | 51.8% | ≥60 | close |
| aspect | 0.66 | 0.50–0.65 | ✗ |
| symmetry | 0.73 | <0.70 | ✗ worse than take 4 |
| edge density @90 | 28.7 | <22 | ✗ |
| **flatness** | **4.3%** | 22–33 | ✗ **over-corrected** |

**The grade is solved.** Four of the five colour tests pass and they should
be left alone from here.

### Detail versus texture

Flatness 4.3% against a 22–33% target means almost no clean surface anywhere
— every inch carries grime, speckle or mottling. v8 asked for "detailed" and
got *noise*, which at 90 px is mush.

The distinction that was missing:

| detail (wanted) | texture (ruinous at 90 px) |
|---|---|
| seams, buckles, panel lines | speckle, grain, dirt flecks |
| the spiral of a bandage wrap | mottling and spatter |
| folds and the edges of forms | noise over every surface |
| crisp shadow shapes | broken-up surfaces |

Working sprites have **large clean areas with a hard shadow across them**,
plus structural detail. That is what 22–33% flatness measures.

## Why the weapon changed every single time

It was described in words in every prompt, and re-worded in each new
version. A generator re-invents from wording; it cannot re-invent from a
picture. Five generations produced five different weapons for exactly this
reason, after being told to keep it the same.

`sprites/angi/ref/WEAPON_REFERENCE.png` crops the weapon out of both source
artworks side by side — the lime hook-frame, the black phone slab with its
triple camera array, the Switch with green and pink controllers, the grey
finned heatsink panels, the cable runs. **Attach it. Do not describe it.**

Generalises past Angi: **anything that must not change should be attached as
an image, not specified in text.** Text is a request; a reference is a
constraint.

## Prompt length is itself a failure mode

v8 and v9 ran past 150 lines. In a prompt that long the generator trades
instructions off against each other, and which ones survive is arbitrary —
which is why each take fixed the previous failure and broke something that
had been working. The grade landed and the staging broke; the staging landed
and the texture broke.

v10 is about 50 lines with three reference images carrying the design. The
text should only hold what is *not visible* in the references.

## The idle

Built from two 2×4 sheets. `tools/angi_idle_build.py` and
`tools/angi_idle_export.py`.

### Registration had to change: she floats

Maverick's pipeline anchors every frame on the **boot centroid**, which is
correct for someone standing and wrong for someone hovering — it would
cancel the exact motion the animation is made of.

Angi registers on the **ground shadow** instead, which the generator drew in
a consistent place in every cell. The figure and the shadow are split at the
empty band between them, the shadow is pinned to a fixed ground line, and
the figure is placed above it.

### The float was re-timed rather than re-requested

As generated, the curve was wrong in three ways:

| | as generated | asked for |
|---|--:|--:|
| sheet 1 travel | 33 px | — |
| sheet 2 travel | **9 px** | same as sheet 1 |
| sheet join 8→9 | **21 px jump** | 0 |
| loop join 16→1 | 3 px | 0 |

Sheet 2 barely moved and frame 9 started 21 px below where frame 8 ended — a
visible pop every half-cycle. But the *artwork* was right and only the
vertical placement was wrong, so the curve is imposed in the build step
(`HEIGHTS`, both joins matched at 7→7 and 0→0) rather than spending another
generation on it. Knowing which faults are repairable downstream saved a
round here.

Two details added in post that the generator drew static: the shadow
**shrinks 28% and fades 30%** as she rises, which is what a real contact
shadow does.

### Result

| | value | target |
|---|--:|---|
| silhouette median | **34.8** | cast band 25–45 |
| max | 51.3 | ceiling 70 |
| **CoV** | **0.15** | under 0.35 (Maverick 0.28) |
| sheet join | 40.1 | — |
| loop join | 31.4 | — |
| interior median | 32.5 | — |
| colours after lock | 75 | — |
| **edge density @90** | **19.03** | under 22 (Maverick 19.2) |

16 frames at 200 ms, 3.2 s cycle, WebP verified at 16 ANMF chunks.

200 ms rather than Maverick's 170 because this is a slow ominous float, not
a hyperactive teenager. No post bounce was needed: Maverick's heels column
was ignored across four generations, whereas Angi's float was drawn and then
re-timed, so the silhouette already lands mid-band.

Interior motion carries the life — interior median 32.5 against silhouette
34.8. The gold arcs are fully redrawn every frame and cost nothing against
the acceptance metric, which only penalises silhouette change.

## Ritualized base accepted

`sprites/angi/ref/ACCEPTED_ritualized_base.png` — first try, because the
accepted half-ritualized sprite was attached as the style anchor rather than
its grade and staging being re-described in prose.

**The two forms register**, which the transformation clip depends on:

| | half ritualized | ritualized |
|---|--:|--:|
| canvas | 1024×1536 | 1024×1536 |
| figure height | 1408 | 1421 |
| crown row | 11 | 12 |
| feet row | 1419 | 1433 |
| saturation | 22.7% | 21.4% |
| contrast | 56.3 | 52.0 |
| median luminance | 78 | 66 |
| red pixels | 0.92% | **0.59%** |
| width | 694 | **926** |

Within 1% on height and 1 px at the crown, so the clip can start on one and
land on the other with no re-registration. The ritualized form is 33% wider
because of the second wing — worth remembering when her cell is packed,
since `commonFigure()` takes the minimum across the cast and a wide cell can
shrink everyone.

### Edge density over-flags it

It reads **25.35** against a 22 target, and at 90 px it is the strongest
sprite in the set — the gold halo is an unmistakable bold ring and the two
wings are big clean shapes. The metric counts the wing cables as noise when
they are actually the silhouette.

That is the second time the acceptance tests have failed a sprite that is
plainly right. They are diagnostics for explaining a failure, not gates.

### The design logic between the forms

| | half | full |
|---|---|---|
| wings | one | **two** |
| silhouette | lopsided | **symmetrical** |
| glitch | breaking apart | **none, the tear is finished** |
| halo | absent | **complete, inverted** |
| the machine | hanging on cables | **worn** |

Symmetry was the bug on the first sprite and is the feature here: it is what
tells you the transformation completed.

## The ritualized idle

```
python3.13 tools/angi_idle_build.py  ritual_idle
python3.13 tools/angi_idle_export.py ritual_idle
```

Both scripts now take the clip tag as `argv[1]` — `idle` or `ritual_idle` —
and carry that clip's own float curve and timing. Re-running `idle` after
the refactor reproduces the original numbers exactly.

| | half-ritualized | ritualized |
|---|--:|--:|
| float travel | 34 px | **12 px** |
| frame time | 200 ms | **220 ms** |
| cycle | 3.20 s | 3.52 s |
| silhouette median | 34.8 | 34.3 |
| max | 51.3 | 49.7 |
| CoV | 0.15 | 0.16 |
| sheet join | 40.1 | 39.5 |
| loop join | 31.4 | **45.8** |
| colours after lock | 75 | 72 |
| edge density @90 | 19.03 | 23.12 |

**The halo carries the animation.** It rotates continuously through all 16
frames, which is why the silhouette still lands mid-band at 34.3 despite her
body drifting only 12 px. That was the design goal: something this finished
should be nearly still, with the life in the light rather than the pose, and
it keeps the two idles from reading as one animation in two costumes.

### The loop join is the weak point

45.8 against the half-ritualized idle's 31.4. The halo turns 315° by frame
16 and has to continue cleanly into frame 1's 0°, and the generator did not
land the last step exactly. It is well under the 70 ceiling and did not
justify another generation, but it is the one number worth revisiting if the
loop ever reads as a tick.

As generated, the float was also inverted from what was asked — sheet 1
travelled 9 px and sheet 2 travelled 17, where the brief asked for a rise
then a fall. The imposed `HEIGHTS` curve fixes it in the build step, the
same way the first idle's 21 px sheet-join pop was fixed.

## The transformation clip

```
python3.13 tools/angi_idle_build.py  transform
python3.13 tools/angi_idle_export.py transform
```

A **one-shot**, so it is handled differently from the two idles:

- no loop join — the step metric runs 1→15 only, and frame 16 is the end
- **no imposed float curve.** The idles get their vertical motion overwritten
  because the generator kept ignoring that column, but here whatever
  clearance each frame was drawn with above its own shadow *is* the
  animation, so it is preserved
- **non-uniform timing**, tightening as the machine closes on her and
  settling at the end: `180,150,130,120,110,110,110,110, 110,110,110,120,
  140,170,220,320` ms, 2320 ms total. All multiples of 10 so GIF and WebP
  report the same duration.
- `loop=1` rather than `loop=0`

### It actually morphs between the two forms

| | aspect (w/h) |
|---|--:|
| half-ritualized base | 0.466 |
| transform frame 1 | 0.514 |
| **transform frame 16** | **0.635** |
| ritualized base | 0.623 |

Frame 16 lands within 2% of the ritualized base. Width climbs monotonically
262 → 323 px (+23%) as the second wing unfurls, which is the clearest
evidence the beat structure landed rather than the frames just being 16
variations.

| | value |
|---|--:|
| silhouette median | 38.8 |
| max | 47.7 |
| CoV | 0.23 |
| sheet join | 40.5 |
| colours after lock | 78 |
| edge density @90 | **17.95** |

### Still to do for this clip

`transform` is **not a role the sprite feed knows**. It packs into the atlas
fine and sits unused until the feed is wired to play it — most likely off
the same trigger that flips her to her ritualized form.

## Angi: state of play

| | status |
|---|---|
| half-ritualized base | accepted |
| half-ritualized idle | **built, 3.20 s** |
| ritualized base | accepted |
| ritualized idle | **built, 3.52 s** |
| transformation | **built, 2.32 s one-shot** |
| crowned | not started |
| keyed into the tracker | **not started** |

Keying her in still needs: pack all three clips with `bb_atlas.py`, set her
`unit` from the **measured drawn body** so she stands taller than Neven's
194 (not from the ratio — see the Maverick entry for why that misleads),
register with `bb_cast.py`, and run the content-match audit.

## Role mapping corrected

The feed already supports her transformation exactly, and the first packing
pass had it wrong. From the sprite feed's own source:

```
const HOLD_LAST = new Set(["down","death","ragdoll","ritualized","hearing"]);
const AFTER = { death:"dead", ritualized:"crowned", cyberpsychosis:"unchained" };
```

> *"The ritualization is the same shape: it **erupts once**, ending with her
> stood on a trunk of wires under a thorned crown, and then **the crowned
> idle takes over** and keeps weaving that crown for as long as she stays
> ritualized."*

So `ritualized` is **the transformation itself** — it plays through once and
holds on its last drawing — and `crowned` is the looping state that follows.
No new role and no wiring were needed; the earlier note that `transform` had
to be wired was wrong.

| role | clip | behaviour |
|---|---|---|
| `idle` | half-ritualized float, 3.20 s | loops |
| `ritualized` | the transformation, 2.32 s | plays once, holds last frame |
| `crowned` | the Cantor idle, 3.52 s | loops, forever after |

This also answers the crowned question that was left open: **her Cantor idle
IS the crowned state.** The bestiary's name for it — *Antenna-Crowned
Cantor* — is already what the sprite shows, so no separate design is needed.
