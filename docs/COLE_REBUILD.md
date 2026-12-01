# Cole Fairwind Vellusan — rebuild from square one

Starting over from the base sprite up. The sprite we had been animating showed
one prosthetic arm and one ordinary arm, which is about a fifth of him.

## What the tracker actually says he is

From his unit record in `BLACKBOX_MERC_OS`:

- **He lost his hands.** DIRECTIVE AND ACTION was earned for a line written
  across the Tomb of Ishmael "holding the stylus in his gums and his mouth,
  because there was nothing else left to hold it with". `tongueRing` is the
  Faith Resonance ring, "which no longer has to sit on a finger".
- **Five grafts**, flagged in code as body parts rather than gear, with the
  comment anticipating "no matter how many arms he ends up with":

  | graft | lite | note |
  |---|---|---|
  | THE DREAMER // GRASP | — | Dustwalker arm, oversized, "the only one of the three he chose" |
  | PYRELITE BURNING ARM | Pyrelite | "where the other one used to be. Vent it or it keeps climbing" |
  | KEVANNA'S LATTICE | Hungerlite | "His sister's lattice, in his right arm. She did the work herself." |
  | LEFT HAND REPULSER | — | "Vera's shoulder actuator, repurposed into his palm. Fires a force cone." |
  | SPINE OSSIA FLOOD | — | lumbar reservoir, a charge count rather than a health bar |

- **Halos.** READ THE STORY: "The halos sit around his nails and over his right
  eye for exactly this." PRAY — FAITH RESONANCE "forces the halo to actually
  manifest".
- **Kevanna is his sister**, and the arm she built is his RIGHT arm — which is
  exactly where the teal arm sits on the old sprite.
- He carries AXE OMEGA, LAST WORD (the revolver), PIERCE STUDY V.12 (a rapier),
  TRUE STORY (twin pistols) and EYE SCANNER, a floating eye drone.

## The contradiction, and how it is settled

His kit says PYRELITE with self-burn and "a jet of burning metal-heat". That is
fire. The sprite's arm burned teal, and every prompt so far banned warm colours
outright, which fought the record.

Settled by splitting it, since he has more than one arm:

- **RIGHT side is teal.** Kevanna's Hungerlite lattice arm, and the lined leg.
  Her work, careful and well made.
- **LEFT side is orange.** The Pyrelite burning arm, where the other one used
  to be, with the vent hardware and the repulser disc in the palm.
- **Halos are pale gold.** Ishmael's blessing, kept small so it never competes
  with the orange.

Orange is therefore no longer banned, but it is now **confined to one named
arm**, which makes it checkable: hue can be measured per side of the sprite.

## Decisions taken

- Three visible arms: Kevanna's lattice, the Pyrelite arm, and the GRASP.
- Halos at the nails and over the right eye: yes.
- Prosthetic leg: kept, teal-lined, on the right to match Kevanna's side.
- Tongue ring: not drawn on the base sprite.
- EYE SCANNER drone: not drawn on the base sprite.

## Order of work

1. Base sprite. ← current step
2. Idle, once the base is approved.
3. The six clips: attack, hit, block, taunt, spec, soul.

Nothing downstream is written until the base exists, because every clip prompt
anchors to it as the single source of truth.

---

## Revision 3 — the arms, corrected

Two corrections that changed the whole arm layout.

**The red reference arm is THE DREAMER // GRASP, not Kevanna's work.** It is
the sleek, expensive, well-engineered one. That fits the record better than
the previous guess: the Grasp is "the only one of the three he chose", and he
would choose the good one.

**Kevanna's Lattice is officially THE WRITER'S HANDSHAKE, and it is not a
prosthetic.** It is his own flesh arm with her lattice wires run through it,
gleaming red. Which reframes the graft note — *"His sister's lattice, in his
right arm. She did the work herself"* — she did not build him an arm, she
worked on the one he still had. It is the only part of him that is still his.

Knock-on calls taken rather than asked:

- The Grasp's reference is a full adult-proportioned arm. On a ten-year-old
  that is inherently oversized, which satisfies "oversized enough to close
  around whatever piece of his other kit needs it most" without turning it
  into a cartoon claw. So it is the reference design at adult scale, mounted
  on his back, visibly not fitting him.
- The right leg changes from red lacquer to the same fine RED LATTICE WIRES,
  since Kevanna's signature is now wires rather than paint.

### Final colour registers

| register | where | emissive? |
|---|---|---|
| thin red gleaming wires | right arm (flesh), right leg | yes, fine lines only |
| matte red lacquer | the Dreamer // Grasp | no — paint, not light |
| orange | left arm only | yes — the only fire on him |
| violet | eyes, spine lights, axe spike, book seam | yes |
| pale gold | fingertip halos, right-eye halo | yes, small |
| teal | hair only | no |

Red appears twice on purpose and the two are not alike: fine lines of red
light threaded through a human arm, versus a solid red painted machine.

## Revision 4 — proportions

The first full generation got the DESIGN right and the BUILD wrong. Three
arms correct and correctly assigned, red wires in the flesh arm and the leg,
repulser disc, wrist dock, violet eyes, gold halos, spine lights, axe, book,
and orange confined to the left arm. What it missed was that he is a child.

Scaled against the cast it stood with Neven and Ralkis, not with Cole and
Kevanna. Which exposed something bigger: the cast spans two incompatible
proportion systems. Kevanna is about 3.5 head-heights, old Cole 4, Neven 6.5.

Decided: **realistic child at five head-heights**. The same drawing system as
Neven and Ralkis, with a genuine ten-year-old inside it — shorter legs, larger
head, softer face — rather than a chibi. That follows the direction the cast
has been moving and still reads as a child beside the party.

So the redraw works from three references rather than starting over, since the
design no longer needs inventing:

| image | job |
|---|---|
| 1. `sprites/neven/neven_base.png` | rendering style, and an adult scale yardstick |
| 2. `sprites/cole/ref/cole_design_v1.png` | the design, which is correct |
| 3. `sprites/cole/ref/cole_official_art.png` | his face |

The part references are retired: the design image already carries the axe, the
book and all three arms correctly.

## Revision 5 — the real diagnosis, corrected

The first full generation was judged "too adult" and the next prompt was
written around proportions. Measuring it properly with gridlines showed that
was wrong: Cole gen 1 is about five head-heights and Dahlia's A-pose is about
six, so he was already the MORE child-proportioned of the two.

What actually separates him from the child sprites that work is rendering
economy, and it is measurable:

| sprite | edge density | distinct colours (16-step) |
|---|--:|--:|
| Dahlia, the target | 18.9% | 335 |
| Kevanna | 4.5% | 424 |
| Neven | 12.5% | 185 |
| **Cole gen 1** | 20.5% | **1326** |

Line density is nearly identical to Dahlia's. Colour count is four times hers
and seven times Neven's. He was painted with gradients while the whole cast is
flat cel with a handful of tones. That, not the build, is why he read as
belonging to a different game.

So the final prompt leads with FLATNESS: three tones per material at most,
hard edges only, no gradients, no texture, no metallic sheen, and the hardware
simplified to few big clean shapes. Grit is a handful of hard-edged chips
rather than surface texture, because texture is what blew the colour count up.

Proportions are still specified, but as "match image 1" rather than as the
headline fix.

## Revision 6 — chibi, matching the cast's other children

Rendering the cast at their true tracker heights settled the last open
question, and it reversed an earlier decision of mine.

| sprite | tracker ratio | build | colours |
|---|--:|---|--:|
| Mira | 1.56 | chibi, ~3.5 heads | 647 |
| **Cole, target** | **1.70** | **chibi, ~3.5 heads** | target a few hundred |
| Evie | 1.62 | chibi, ~3.5 heads | **150** |
| Kevanna | 1.83 | chibi, ~3.5 heads | 424 |
| Dahlia | — | realistic, ~6 heads | 335 |
| Neven | 2.25 | realistic, ~6.5 heads | 185 |

Every child already in the cast is chibi at roughly 3.5 head-heights. Dahlia
and Neven are the realistic ones. The earlier "realistic child, ~5 heads"
decision, which I recommended, would have put Cole in Neven's system: at
near-identical on-screen height beside Mira his head would have been about 40%
smaller than hers, and they would not have read as the same cast.

So Cole is chibi, and Dahlia is dropped as a reference entirely.

**Evie becomes image 1.** She is a child, in the right system, and at 150
distinct colours she is the flattest sprite in the cast — a better style
target than anything else available.

**Cole's on-screen ratio goes to 1.70**, up from 1.57. That puts him clearly
above Mira at 1.56 and Evie at 1.62, still well under Kevanna at 1.83. This is
a single number in the atlas and needs no redraw; apply it when the new sprite
is packed.

## Revision 7 — Vergil, and the proportions finally settled

Vergil is also a child, which adds the data point that settles this. Measured
with gridlines over each sprite:

| child | chin falls at | heads | tracker ratio | colours |
|---|---|--:|--:|--:|
| Mira | 1/3 line | ~3 | 1.56 | 647 |
| Evie | 1/3 line | ~3 | 1.62 | 150 |
| Kevanna | 1/3 line | ~3 | 1.83 | 424 |
| Vergil | 1/4 line | ~4 | 2.17 | 443 |
| Cole, first generation | just past 1/4 | ~4.5 | — | **1326** |

The cast's children span three to four head-heights rather than one system,
and Cole's first generation at about four and a half was already close to
Vergil's build. The proportions were never the main failure. The cast runs
150 to 650 distinct colours and that generation used 1326, which is the
actual reason it looked like it came from a different game.

Settled: **three and a half head-heights**, above the girls at three and
below Vergil at four. That matches his on-screen ratio of 1.70, which puts
him above Mira and Evie and below Kevanna and Vergil.

Earlier revisions of this document swung between a realistic five-head build
and a three-head chibi. Both were overcorrections from eyeballing. The
gridline measurement above supersedes them.

## Reference images

Kept in `sprites/cole/ref/`:

| file | role |
|---|---|
| `style_target_evie.png` | image 1 — flatness and build target, 150 colours |
| `cole_design_v1.png` | image 2 — WHAT he wears and carries, never HOW it is drawn |
| `cole_official_art.png` | image 3 — his face |
| `scale_peer_mira.png` | not attached; the height he is measured against |
| `proportion_target_dahlia.png` | superseded, wrong proportion system |
| `dreamer_grasp.png`, `lab_of_horrors.jpg`, `axe_omega.jpg` | superseded by the design image |

---

## STEP 1 — THE BASE SPRITE PROMPT

Attach three images in this order: Evie, the design image, the official art.

```text
Draw Cole: one standing full-body character sprite on a fully transparent
background, drawn in exactly the same style and body proportions as
ATTACHED IMAGE 1.

=== THE THREE ATTACHMENTS ===
Three images, three different jobs. Do not mix them up.

IMAGE 1 — a girl with grey-green twin-tails in a dark top and baggy trousers.
A DIFFERENT CHARACTER. Do not draw her, and do not copy her hair, face,
clothing or colours. She is the STYLE AND BUILD TARGET. Cole must look like
the same artist drew him for the same game on the same day. Copy her
proportions, her flat shading, her clean linework and her simplicity.

IMAGE 2 — a boy with three arms. This is COLE and his DESIGN IS CORRECT. Take
from it WHAT he wears and carries and WHICH arm is which. Do NOT copy HOW it
is drawn. Image 2 is painted with gradients, far too detailed, and far too
tall and old. Those are exactly the things this redraw fixes.

IMAGE 3 — official artwork of Cole, head and shoulders. His FACE: face shape,
skin tone, the small scar marks on his cheek and nose, and how his teal hair
falls. His eyes there are ordinary brown; here they GLOW VIOLET. Do not
reproduce the watermark.

=== RULE 1: CHIBI BUILD, THREE AND A HALF HEADS ===

Cole is a small child built like the girl in IMAGE 1, with one difference:
he is slightly LESS squashed than she is.

- THE GIRL IN IMAGE 1 is about THREE head-heights tall.
- COLE IS THREE AND A HALF head-heights tall. Measure it: his head, stacked
  three and a half times, equals his full standing height from the top of his
  hair to the soles of his boots. He is a little leggier than she is, but only
  a little.
- His HEAD IS HUGE relative to his body, hair included.
- His BODY IS SMALL AND COMPACT: a short torso, short arms and legs, narrow
  shoulders barely wider than his head.
- SIMPLE SMALL HANDS. Do not draw detailed fingers with knuckles.
- BIG EYES filling much of the face, set low on the head.
- CHUNKY OVERSIZED BOOTS, like IMAGE 1's.

The boy in IMAGE 2 is drawn at about four and a half head-heights, which is
too tall and too old. Bring him down to three and a half: enlarge the head,
shorten the legs, shrink the torso.

He is CHIBI. Small, stylised and cute in build, even though his gear is grim.

=== RULE 2: DRAW IT FLAT ===
Every surface is ONE FLAT COLOUR, plus at most ONE darker shadow tone, plus
at most ONE lighter highlight. THREE TONES PER MATERIAL, MAXIMUM. Hard edges
between them. Nothing blends.

- NO GRADIENTS anywhere, on anything, ever.
- NO soft or blurred shading, NO airbrushing, NO ambient occlusion.
- NO metallic reflections, NO glossy speculars, NO chrome sheen.
- NO surface texture, NO noise, NO grain, NO carbon-fibre pattern, NO
  hatching, NO scratch textures.
- If you are about to blend two colours, stop and use a hard edge instead.

IMAGE 1 uses only a few dozen colours in the whole drawing. IMAGE 2 uses
thousands. Be as economical as IMAGE 1.

=== RULE 3: SIMPLIFY THE HARDWARE HARD ===
He carries a lot of machinery, and on a small chibi body it will not fit
unless it is drastically simplified. Draw every mechanical part as a FEW BIG
CLEAN SHAPES with flat fills. Cut panel lines, bolts, seams, vents and small
parts down to the handful that define each shape. Everything must still read
clearly at thumbnail size.

Worn and field-repaired is shown with FIVE OR SIX hard-edged chips or scorch
marks on the whole figure, drawn as simple flat shapes. Not texture, not dirt.

=== HIS THREE ARMS — THE POINT OF THE DESIGN ===
Three arms from three sources, none matching. All short and stubby to match
his chibi build.

RIGHT ARM, on the VIEWER'S LEFT — his own FLESH arm. Brown skin, black
sleeve, a small simple hand. A few thin glowing RED LINES under the skin of
the hand and forearm, drawn as clean thin lines, never a glow cloud. A small
circular REPULSER DISC in the palm with a pale blue-white centre. A small
rectangular DOCKING PORT on the outside of the wrist. Not armoured, not
burning.

LEFT ARM, on the VIEWER'S RIGHT — a crude dark metal prosthetic. Chunky
blackened plates in simple blocky shapes. A few glowing ORANGE seams between
plates and a couple of vent slots. ORANGE FLAME burns off it, drawn as clean
flat flame shapes in two tones, never as soft fire. THIS IS THE ONLY FIRE ON
HIM.

THIRD ARM, mounted on his UPPER BACK at the right shoulder blade — rising
above his shoulder line and hanging down his right side, hand open near his
hip. DEEP RED flat armour plates over a black frame with a couple of bronze
accents and slim dark fingers. It is a FULL-SIZED ADULT ARM on a tiny chibi
body, so it is comically too big for him and nearly as long as he is tall.
That is intentional and should be obvious. It is PAINTED red and DOES NOT
GLOW.

=== EVERYTHING ELSE ===
- Eyes GLOW VIOLET: flat violet irises with a near-white core, big and round.
  A thin PALE GOLD ring around each eye.
- FINGERNAILS on the flesh hand glow PALE GOLD. Lit nails only. Do NOT draw
  gold rings around his fingers or knuckles.
- A few small VIOLET dots on exposed mechanical vertebrae at the back of his
  neck, above the collar.
- RIGHT leg: a dark prosthetic from the knee down with the same thin red
  lines on the shin. Left leg ordinary, in a boot. Both legs short and stubby.
- Black tactical gear: high-collared jacket, chest harness and waist belt with
  SQUARE WHITE-OUTLINED BUCKLES, a thigh strap, a cargo pocket, chunky boots.
  Keep the buckles simple and few.
- AXE OMEGA on his hip: a small matte black axe, a bearded blade one side, a
  spike with a VIOLET edge the other. Simple flat shapes.
- THE LAB OF HORRORS at his hip: a closed dark book with BRASS-GOLD edge
  banding and a thin VIOLET line of light at its seam.
- Bright TEAL hair, in a big chibi hair mass with a long tail. The only teal
  on him.

=== COLOUR DISCIPLINE ===
- Thin RED LINES: right arm and right leg only. Lines, never a mass.
- Flat RED PAINT, unlit: the back-mounted third arm only.
- ORANGE: the left arm only. The only fire.
- VIOLET: eyes, neck dots, axe spike, the book's seam.
- PALE GOLD: eye rings and fingernails only.
- TEAL: hair only.
Never swap these. His right arm is never armoured or burning. His left arm is
never red. The third arm never glows.

=== EXPRESSION AND POSE ===
Worried: eyebrows raised and slightly pinched, mouth closed in a small flat
line, big eyes a little too wide. Not scowling, not smiling, not brave.

Standing at rest, facing the viewer, turned very slightly to one side, weight
even on both feet. His flesh arm and his burning arm hang at his sides, hands
open. The third arm hangs behind and beside him. Axe holstered, book closed.
No weapons drawn, no action pose.

=== OUTPUT ===
- ONE figure, full body, head to boots, nothing cropped.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no checkerboard, no fill,
  no gradient, no ground shadow, no glow behind him, no scenery, no border.
- A tall portrait image, around 1,100 x 1,500 pixels, the figure filling
  nearly the full height.
- No text, labels, captions, numbers, watermark or signature anywhere.
- BANNED: pixel art, voxel art, 8-bit, 16-bit, retro game looks, painterly or
  airbrushed rendering, photorealism, 3D render look.
```

### Acceptance checks

- **Head-to-height ratio: 3.5.** Chin at roughly two sevenths of total height.
- **Distinct colour count: a few hundred.** Over about 650 and it is still
  being painted rather than drawn flat. This is the check that actually
  matters.
- Hue per region: orange on the left arm only, red lines on the right side
  only, the third arm unlit, teal confined to the hair.
- Three arms on the correct sides, no gold rings on the fingers.
- Transparent background, soft antialiased edges.

## Still to do after the sprite lands

1. Pack at ratio 1.70 rather than 1.57.
2. Idle.
3. The six clips: attack, hit, block, taunt, spec, soul.
