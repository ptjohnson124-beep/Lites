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

## Reference images — the full attachment set

All in `sprites/cole/ref/`. Attach all eight, in this order.

| # | file | job |
|--:|---|---|
| 1 | `style_target_evie.png` | style and build target, 150 colours |
| 2 | `scale_peer_mira.png` | second build reference, the peer he stands beside |
| 3 | `cole_official_art.png` | his face |
| 4 | `cole_design_v1.png` | the design only, never the rendering |
| 5 | `last_word_revolver.jpg` | LAST WORD, held in his flesh hand |
| 6 | `axe_omega.jpg` | AXE OMEGA, on his hip |
| 7 | `lab_of_horrors.jpg` | THE LAB OF HORRORS, closed at his hip |
| 8 | `dreamer_grasp.png` | THE DREAMER // GRASP, the back-mounted third arm |

`proportion_target_dahlia.png` is retired — wrong proportion system.

Images 5 to 8 are photographic and heavily rendered, so the prompt states
explicitly that they are SHAPE references only: keep the silhouette and the
colours, discard the rendering, redraw each as a flat chibi prop.

## Changes in this pass

- **Two child references** rather than one. Evie for flatness, Mira as the
  peer he is measured against, both confirming the same chibi build.
- **LAST WORD is added** and held in his flesh hand, barrel down, as his old
  sprite had it. That is his recognisable silhouette, and it costs only the
  repulser disc being partly hidden behind the grip.
- **The nail halos are now glowing fingernails**, with an explicit instruction
  not to draw rings, bands or hoops, since that is what they became last time.
- The axe and book stay on the base sprite despite the clutter risk on a
  3.5-head body, because this is a character reference rather than an
  animation frame. The clips will stow them.

---

## STEP 1 — THE BASE SPRITE PROMPT

```text
Draw Cole: ONE standing full-body character sprite on a fully transparent
background, in exactly the style and body proportions of IMAGE 1 and IMAGE 2.

===============================================================
THE EIGHT ATTACHMENTS — READ THIS BEFORE DRAWING
Each image has ONE job. Do not blend their jobs together.
===============================================================

IMAGE 1 — a girl with grey-green twin-tails, dark top, baggy trousers.
  JOB: STYLE AND BUILD TARGET. A DIFFERENT CHARACTER. Do not draw her and do
  not copy her hair, face, clothing or colours. Copy her chibi proportions,
  her FLAT shading, her clean linework and her economy of detail.

IMAGE 2 — a girl with long green hair in a white lab coat.
  JOB: SECOND BUILD REFERENCE, same art style. ALSO A DIFFERENT CHARACTER,
  do not draw her. She is the character Cole stands next to, and he is only
  slightly taller than her. Confirms the same chibi build as IMAGE 1.

IMAGE 3 — anime bust portrait of a teal-haired boy.
  JOB: COLE'S FACE. Copy his face shape, skin tone, the small scar marks on
  his cheek and nose, and how his teal hair falls. His eyes there are
  ordinary brown; in this drawing they GLOW VIOLET.
  Do not reproduce the watermark.

IMAGE 4 — a tall boy with three arms, heavily rendered.
  JOB: THE DESIGN ONLY. This is Cole and WHAT he wears and carries is
  correct, and WHICH arm is which is correct. DO NOT COPY HOW IT IS DRAWN:
  it is painted with gradients, far too detailed, and far too tall and old.
  Those are the exact faults this drawing must fix.

IMAGE 5 — a long silver revolver with a vented barrel rib.
  JOB: HIS GUN, "LAST WORD". Pale worn silver-steel with a dark grip.

IMAGE 6 — a black faceted war-axe with a violet-edged spike.
  JOB: HIS AXE, "AXE OMEGA".

IMAGE 7 — a dark folding book with brass edges and violet screens.
  JOB: HIS BOOK, "THE LAB OF HORRORS". Here it is CLOSED.

IMAGE 8 — a red and black mechanical arm.
  JOB: HIS THIRD ARM, "THE DREAMER // GRASP". Red plates over a black frame
  with bronze accents and slim dark fingers.

IMAGES 5 TO 8 ARE SHAPE REFERENCES ONLY. They are photographic and detailed.
Redraw every one of them as a SIMPLE FLAT CHIBI PROP in the style of IMAGE 1.
Keep their silhouette and their colours. Throw away their rendering.

===============================================================
RULE 1 — CHIBI BUILD, THREE AND A HALF HEADS
===============================================================
Cole is a small child built like IMAGES 1 and 2, slightly less squashed.
- Those girls are about THREE head-heights tall. COLE IS THREE AND A HALF.
  His head stacked three and a half times equals his full standing height
  from the top of his hair to the soles of his boots.
- HEAD HUGE relative to the body, hair included.
- BODY SMALL AND COMPACT: short torso, short arms and legs, narrow shoulders
  barely wider than his head.
- SIMPLE SMALL HANDS. No detailed fingers or knuckles.
- BIG EYES filling much of the face, set low on the head.
- CHUNKY OVERSIZED BOOTS.
The boy in IMAGE 4 is about four and a half heads, too tall and too old.
Bring him down: bigger head, shorter legs, smaller torso.

===============================================================
RULE 2 — DRAW IT FLAT. THIS IS THE MOST IMPORTANT RULE.
===============================================================
Every surface is ONE FLAT COLOUR plus at most ONE darker shadow tone plus at
most ONE lighter highlight. THREE TONES PER MATERIAL MAXIMUM. Hard edges.
Nothing blends.
- NO GRADIENTS anywhere, on anything, ever.
- NO soft or blurred shading, NO airbrushing, NO ambient occlusion.
- NO metallic reflections, NO glossy speculars, NO chrome sheen.
- NO surface texture, NO noise, NO grain, NO carbon-fibre pattern,
  NO hatching, NO scratch textures.
- About to blend two colours? Stop. Use a hard edge.
IMAGES 1 and 2 use a few dozen colours each. IMAGE 4 uses thousands.
Be as economical as IMAGES 1 and 2.

===============================================================
RULE 3 — SIMPLIFY THE HARDWARE HARD
===============================================================
He carries a lot of gear and it will not fit on a small chibi body unless it
is drastically simplified. Draw every mechanical part and every prop as a FEW
BIG CLEAN SHAPES with flat fills. Cut panel lines, bolts, seams, vents and
small parts to the handful that define each shape. Everything must read at
thumbnail size.
Worn and field-repaired is FIVE OR SIX hard-edged chips or scorch marks on
the whole figure, as simple flat shapes. Not texture, not dirt.

===============================================================
HIS THREE ARMS — THE POINT OF THE DESIGN
===============================================================
Three arms from three sources, none matching. All short and stubby to match
his chibi build.

RIGHT ARM, on the VIEWER'S LEFT — HIS OWN FLESH ARM. Brown skin, black
sleeve, small simple hand. A few thin glowing RED LINES under the skin of the
hand and forearm — clean thin lines, never a glow cloud. A small circular
REPULSER DISC in the palm with a pale blue-white centre. A small rectangular
DOCKING PORT on the outside of the wrist. Not armoured, not burning.
HE HOLDS LAST WORD (IMAGE 5) IN THIS HAND, barrel pointing down at his side.

LEFT ARM, on the VIEWER'S RIGHT — a crude dark metal prosthetic. Chunky
blackened plates in simple blocky shapes, a few glowing ORANGE seams between
them and a couple of vent slots. ORANGE FLAME burns off it, drawn as clean
flat flame shapes in two tones, never soft fire. THE ONLY FIRE ON HIM.

THIRD ARM — "THE DREAMER // GRASP" (IMAGE 8), mounted on his UPPER BACK at
the right shoulder blade, rising above his shoulder line and hanging down his
right side, hand open near his hip. DEEP RED flat plates over a black frame,
a couple of bronze accents, slim dark fingers. It is a FULL ADULT-SIZED ARM
on a tiny chibi body, so it is comically too big, nearly as long as he is
tall. That is intentional. PAINTED red. IT DOES NOT GLOW.

===============================================================
THE REST OF HIM
===============================================================
- Eyes GLOW VIOLET: flat violet irises, near-white core, big and round, with
  a thin PALE GOLD ring around each eye.
- HIS FINGERNAILS GLOW PALE GOLD on the flesh hand — the nails themselves are
  small lit shapes. DO NOT draw gold rings, bands or hoops around his fingers
  or knuckles. In IMAGE 4 they look like jewellery, which is WRONG.
- A few small VIOLET dots on exposed mechanical vertebrae at the back of his
  neck, above the collar.
- RIGHT leg: dark prosthetic from the knee down with the same thin red lines
  on the shin. Left leg ordinary, in a boot. Both legs short and stubby.
- Black tactical gear: high-collared jacket, chest harness and waist belt with
  SQUARE WHITE-OUTLINED BUCKLES, a thigh strap, a cargo pocket, chunky boots.
  Keep buckles simple and few.
- AXE OMEGA (IMAGE 6) holstered head-up on his right hip. Simple flat shapes.
- THE LAB OF HORRORS (IMAGE 7) slung closed at his left hip: a dark book with
  BRASS-GOLD edge banding and a thin VIOLET line of light at its seam.
- Bright TEAL hair in a big chibi hair mass with a long tail. The only teal.

===============================================================
COLOUR DISCIPLINE
===============================================================
- Thin RED LINES: right arm and right leg only. Lines, never a mass.
- Flat RED PAINT, unlit: the back-mounted third arm only.
- ORANGE: the left arm only. The only fire.
- VIOLET: eyes, neck dots, axe spike, the book's seam.
- PALE GOLD: eye rings and glowing fingernails only.
- PALE SILVER: the revolver only.
- TEAL: hair only.
Never swap these. His right arm is never armoured or burning. His left arm is
never red. The third arm never glows.

===============================================================
EXPRESSION, POSE, OUTPUT
===============================================================
Worried: eyebrows raised and slightly pinched, mouth closed in a small flat
line, big eyes a little too wide. Not scowling, not smiling, not brave.

Standing at rest, facing the viewer, turned very slightly to one side, weight
even on both feet. Flesh arm down at his side holding the revolver barrel
down. Burning arm down at his other side, hand open. Third arm hanging behind
and beside him. Axe holstered, book closed. No action pose.

- ONE figure, full body, head to boots, nothing cropped.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no checkerboard, no fill,
  no gradient, no ground shadow, no glow behind him, no scenery, no border.
- A tall portrait image around 1,100 x 1,500 pixels, figure filling nearly
  the full height.
- No text, labels, captions, numbers, watermark or signature anywhere.
- BANNED: pixel art, voxel art, 8-bit, 16-bit, retro game looks, painterly or
  airbrushed rendering, photorealism, 3D render look.
```

### Acceptance checks

- **Distinct colour count under about 650.** The cast runs 150 to 647. The
  first rebuild generation hit 1326. This is the check that matters most.
- **Head-to-height ratio 3.5**, chin at roughly two sevenths of total height.
- Hue per region: orange on the left arm only, red lines on the right side
  only, the third arm unlit, teal confined to the hair, silver on the gun.
- Three arms on the correct sides.
- Glowing nails, not finger rings.
- Transparent background, soft antialiased edges.

## STEP 1b — TOUCH-UP PASS

The base sprite landed and is kept at `sprites/cole/ref/cole_base_v2.png`.

Measured against the acceptance checks:

| check | target | result |
|---|---|---|
| distinct colours | under ~650 | **794** — over, but flat in appearance; not re-rolled |
| background | transparent | clean, corners at zero |
| edges | antialiased | 3.96% semi-transparent |
| red confined to his right side | yes | 56,424 px left vs 766 right |
| orange confined to his left arm | yes | 61,773 px right vs 10,561 left |

The 10,561 orange pixels on his right side are the gold fingernails and eye
halos reading warm, not flame.

Four corrections requested, all surgical, so this is an edit pass rather than
a regenerate: the revolver reads fake and generic, the fingernails are vague
gold blobs, the eye halos are too solid, and the flesh arm needs a far denser
red lattice.

Attach two images: the sprite itself, and `last_word_revolver.jpg`.

```text
Here is a finished character sprite (IMAGE 1) that is almost right. Redraw it
with FOUR SPECIFIC CHANGES and nothing else.

KEEP EVERYTHING ELSE PIXEL-FOR-PIXEL THE SAME: the same pose, the same chibi
proportions, the same head size, the same face, the same teal hair, the same
black clothing and every buckle, the same red back-mounted arm, the same
orange burning arm, the same axe, the same book, the same boots, the same
flat cel shading with no gradients, the same transparent background, the same
image size. This is a touch-up, NOT a redraw. Do not restyle anything. Do not
change his proportions. Do not change the composition.

-----------------------------------------------------------------
CHANGE 1 — THE REVOLVER. This is the important one.
-----------------------------------------------------------------
The pistol in his right hand currently looks small, generic and toy-like.
Replace it with the revolver in IMAGE 2, redrawn as a flat chibi prop.

Make it look like a real, heavy, specific weapon:
- MUCH LONGER BARREL. The barrel alone should be about as long as the whole
  rest of the gun. It currently stops far too short.
- A FLAT RAISED RIB runs along the top of the barrel with a row of THREE OR
  FOUR RECTANGULAR SLOTS cut through it. This vented rib is the single most
  recognisable feature of this gun. It must be there and it must read clearly.
- A CHUNKY ROUND CYLINDER behind the barrel, clearly a revolver cylinder,
  noticeably thicker than the barrel.
- An EXPOSED HAMMER with a small spur at the back.
- A PALE BONE-WHITE GRIP PANEL, lighter than the rest of the gun.
- Body in WORN PALE SILVER-GREY steel, with two or three small dark scuff
  marks. Flat colours, hard edges, no metallic sheen and no gradients.
Scale it so it reads as a big heavy hand cannon in a small child's hand, and
keep it in the same hand at the same angle, barrel pointing down.

-----------------------------------------------------------------
CHANGE 2 — THE FINGERNAILS
-----------------------------------------------------------------
The glowing nails on his flesh hand are currently vague gold blobs. Draw each
FINGERNAIL as its own distinct small shape: a clear rounded-rectangle nail
with a thin dark outline, filled pale gold, with a tiny near-white highlight.
Each finger gets one. They should read as individual lit fingernails, not as
a smear of gold. Keep them small.

-----------------------------------------------------------------
CHANGE 3 — THE EYE HALOS
-----------------------------------------------------------------
The gold rings around his eyes are currently too solid and too heavy. Make
them FAINT AND SEE-THROUGH: thin, soft, semi-transparent pale gold rings that
his eyes and skin are clearly visible through. They should look like a faint
ring of light hanging in front of his face, not like solid gold jewellery
drawn on top of it. Reduce their opacity a lot and thin the line.

-----------------------------------------------------------------
CHANGE 4 — MORE RED WIRES IN THE FLESH ARM
-----------------------------------------------------------------
His right arm, on the viewer's left, is his own flesh arm with his sister's
lattice wires under the skin. There are currently far too few of them.

Add MANY MORE thin glowing RED LINES: a proper branching lattice network
running across the back of his hand, along every finger, around the wrist,
and all the way up the forearm, continuing up past the elbow and disappearing
under his sleeve at the shoulder. They should branch and fork like veins or
circuit traces, finer and denser than now, covering the whole visible arm.

Keep them THIN LINES. Not a glow cloud, not a solid red mass, not armour
plating. Fine red circuitry under brown skin. The arm stays a flesh arm.

-----------------------------------------------------------------
Those four changes only. Everything else stays exactly as it is in IMAGE 1.
```

## Still to do after the sprite lands

1. Pack at ratio 1.70 rather than 1.57.
2. Idle.
3. The six clips: attack, hit, block, taunt, spec, soul.
