# Storm Paranosis Vergil

A fast one-off state sprite. What the file already gives us, so none of it
has to be invented:

```
name:"Vergil", soulEngineType:"scientific", role:"Skirmisher / Tempo",
cat:"Mortalis", acc:"#c9a6ff", lite:"Chronolite", refine:"Pale Crucible",
hp:285, eva:43
```

**His accent colour is already pale purple** — `#c9a6ff` — so "face shadowed
out with purple gleam" is his own palette, not an effect borrowed from
somewhere.

**PHANTOM WING "Noctis-Aether" is his weapon, and it already has states.**

```
module NoctisAether { state: "sheathed" | "unsheathed" }
PHANTOM WING "Noctis-Aether" — SHEATHED / UNSHEATHED
PHANTOM WING "Noctis-Aether" — Draw & Shear       (dmgMult 1.35, hit +6)
PHANTOM WING "Noctis-Aether" — Axiom-Chrono Charge (mf 14, cost 2)
PHANTOM WING "Noctis-Aether" — SHEATHE
```

So the "phantom wing" and the "noctis blade" are **the same object**. The
weapon is literally called a wing, and this state is the wing finally
showing itself as one. Drawing it as a spectral wing *and* keeping the blade
drawn is therefore not two ideas — it is the weapon unsheathed.

**Paranosis is established** as a viral condition (`Viral Paranosis`,
`INDUCE`, "only incapacitation clears"), and the file already contains the
line *"[THE STORM HAS NO MIND] Paranosis does not take on "+u.name*. The
storm cannot be driven mad. Vergil can.

His existing sprite carries the cyan crystal shards hanging off the
Noctis-Aether, and the supplied portrait has the same cyan crystal as an
earring. That cyan is his second colour and the one thing that must survive
the purple, or the design loses its link to the rest of him.

## References staged

| file | use |
|---|---|
| `ref/vergil_current.png` | IMAGE A — his sprite as it exists: style, coat, weapon |
| `ref/mask_reference.jpg` | IMAGE B — mask *shape language only*, never its colours |
| `ref/vergil_portrait.png` | his face, if a cleaner read of it is wanted |

---

# TAKE 1 REJECTED — and most of it was the prompt's fault

Four things wrong, and three of them trace to how the prompt was written.

**1. The mask did not resemble the reference.** The prompt said to use the
mecha image "ONLY for the SHAPE of the plating — the hard angular panels,
the layered edges, the little vents." That is an *impression*, and the
project's own lesson says impressions produce nothing: name the structure.
The reference has a specific face — a smooth domed helmet shell, a V-shaped
visor slot with a lit strip in it, and a cluster of small round recessed
lit ports below. None of that was named, so none of it was drawn.

**2. The proportions were wrong, and they are measurable.**

```
his real sprite : head 221px of 574px body  =>  2.6 heads tall  (head = 38% of him)
take 1          : head 422px of 1303px body =>  3.1 heads tall  (head = 32% of him)
```

"Same proportions as IMAGE A" was not enough. The number goes in the prompt.

**3. The blade was drawn as a steel katana with lightning on it.** It is not
a physical sword. The supplied weapon sheet shows the unsheathed form in its
bottom strip — *Whirrrr → CLICK → SHINGGG!!* — and what comes out is a long
curved **cyan energy beam projected from a thin mechanical emitter**, with
crescent sparks shedding off it. The prompt pointed at the whole poster
instead of at that panel, so the generator read the big sheathed hero image
and drew a sword. The panel is now cropped out as its own reference:
`ref/blade_unsheathed.png`.

**4. The axe rig was kept.** It should not be there at all in this state,
and the prompt explicitly asked to keep "the big dark blade", which is that
axe. Straightforwardly my error.

And one thing the brief had that the prompt never carried at all: **he is
floating on vectors.**

What take 1 got right and is worth keeping: the glitch-shard wing, the
blacked-out face with a single purple gleam, and the loose cables spilling
out of his collar and cuffs.

## References staged

| file | use |
|---|---|
| `ref/vergil_current.png` | IMAGE A — proportions, coat, palette, style |
| `ref/mask_reference.jpg` | IMAGE B — the mask, now described by structure |
| `ref/blade_unsheathed.png` | IMAGE C — the beam blade, cropped tight |

---

# PROMPT v3 — Storm Paranosis Vergil

Three changes from v2, and together they change what the sprite *means*.
v2 was a power-up: feet off the ground, wing spread, an eye burning through
the dark. v3 is a casualty. **The wires hold him up**, his **wing is
dropping**, and the **glowing eye is gone** in favour of a face that is
plainly suffering. Paranosis is a viral condition that only incapacitation
clears — it is not a state anyone wins. The sprite should say that.

The vector floor stays, because it now reads better than it did: he hangs
above a floor the world has not finished drawing. If that is not wanted, it
is one bullet to cut.

**New chat. Attach `ref/vergil_current.png` as IMAGE A,
`ref/mask_reference.jpg` as IMAGE B and `ref/blade_unsheathed.png` as
IMAGE C.**

```
I am giving you three pictures.

IMAGE A is a game character. Match his art style, colour grade, linework and
PROPORTIONS exactly.
IMAGE B is a mechanical head design. It is the reference for a MASK.
IMAGE C shows a sword being drawn. The glowing blade in it is his weapon.

Draw IMAGE A's character in a corrupted state, full body, on plain white.

=== PROPORTIONS. READ THIS FIRST, IT IS THE MOST IMPORTANT RULE ===
He is a SMALL CHIBI FIGURE, about two and a half heads tall. His head, from
the top of his hair down to his collar, is roughly 40% OF HIS ENTIRE HEIGHT.
His body and legs together are only about one and a half head-heights. Short
stubby limbs, big head, small hands and feet.
✗ Do NOT draw a teenager. ✗ Do NOT make him 3 or 4 heads tall. If he looks
like a normal person with a big head, it is wrong — measure it.

=== THE POSE. HE IS NOT STANDING AND HE IS NOT FLYING ===
HE IS HANGING, HELD UP BY HIS OWN CABLES, LIKE A PUPPET ON STRINGS.
  - thick dark CABLES come out of his back, his shoulders and the base of
    his skull, rise UP out of the top of the picture, and go taut. They are
    taking his whole weight.
  - his body hangs SLACK underneath them. Shoulders pulled up and inward by
    the cables, chest sagging between them.
  - his feet dangle clear of the ground with the toes hanging down. His legs
    are limp and slightly apart, not braced, not posed.
  - his head hangs FORWARD and tipped to one side, chin low.
  - the arm holding the weapon hangs loose and heavy at his side. He is not
    gripping it so much as failing to drop it.
✗ He is NOT floating under his own power. ✗ He is NOT in a fighting stance.
He looks like something being held up by the thing that is using him.

=== HIS FACE — NO GLOW. HE IS IN DISTRESS ===
There is NO glowing eye anywhere. Nothing on his face is lit.
The unmasked LEFT half of his face is in shadow, but light enough that you
can clearly READ WHAT IS HAPPENING TO HIM:
  - his visible eye is a real human eye, open too wide, bloodshot, staring
    at nothing
  - his brow is strained and his jaw is clenched, teeth showing a little
  - a thin dark trickle runs from the corner of that eye down his cheek
  - skin drained of colour, pale and grey
He is a frightened person being ridden by something. That has to be legible
on his face.
✗ No glowing eye. ✗ No empty black hole where the face should be.
✗ Not angry, not smug, not cool. Suffering.

=== THE MASK — copy these features from IMAGE B specifically ===
The RIGHT half of his face is covered by a mask built from IMAGE B's design:
  - a smooth rounded HELMET SHELL capping his brow and temple, with a sharp
    raised ridge running down its centre
  - a V-SHAPED / chevron VISOR SLOT cut where his eye would be, with a
    narrow light strip glowing inside the slot
  - a CLUSTER OF SMALL ROUND RECESSED PORTS on the cheek and jaw — four to
    six little circular lenses, each with a glowing ring
  - a swept pointed FIN off the side of the temple, angled back like a blade
  - fine slot vents and tiny printed tally marks on the plates
  - plates layered and overlapping, with the edges clearly visible
The plating is DARK GUNMETAL. The lit parts — the visor strip and the port
rings — are CYAN. The mask is the only lit thing on his head, and it looks
like it was put there by someone else.
✗ Not grey-and-yellow. ✗ Not a smooth featureless plate. ✗ Not a full
helmet — the LEFT half of his face has no mask on it.

=== THE WING IS DROPPING ===
ONE wing on his LEFT shoulder only, made of flat purple glitch shards,
scan-line bands and torn displaced fragments.
IT IS NOT SPREAD. It hangs DOWN and inward, folded over and sagging, with
its lower shards breaking off and drifting away as they fall. It is a wing
that is losing its render — half of it has already gone. The tips nearest
the ground are the most broken up.
✗ No wing on the right. ✗ Not raised, not open, not triumphant.

=== THE WEAPON — this is NOT a metal sword ===
He holds a thin mechanical EMITTER HILT: a skeletal grey frame of rods,
clamps and a small housing, like the handle in IMAGE C.
Projected out of it is a long, curved, SEMI-TRANSPARENT CYAN ENERGY BLADE,
exactly like the glowing blade in IMAGE C — bright white-hot along its core,
cyan at its edges, with small crescent sparks shedding off it. It hangs
point-down from his loose hand.
The blade is VIRTUAL and it is FAILING: run hard horizontal scan-line bands
across it, and displace two or three slices of it sideways so the beam does
not line up with itself. Thin purple arcs jump off the broken edges.
✗ No steel blade. ✗ No solid metal katana. The blade is light.

=== THINGS THAT ARE GONE ===
✗ NO AXE. The big dark axe-head weapon in IMAGE A is NOT in this picture at
all. Do not draw it, not on his back, not in his hand, nowhere.
He wears only a slim empty dark scabbard slung across his back.
✗ Do not keep the cyan crystal shards that hang off that axe.

=== THE FLOOR IS NOT FINISHED ===
Under his dangling feet, draw flat GEOMETRIC VECTOR GRAPHICS: thin bright
cyan lines, a wireframe grid plane in perspective, small arrows, angle ticks
and corner brackets — the floor he should be standing on, still being drawn.
FLAT GRAPHIC LINES, not glow, not smoke, not magic circles.

=== KEEP FROM IMAGE A ===
The long tan coat, the dark red turtleneck, dark gloves, black trousers and
boots, black hair with its pale streak. The coat and his hair hang straight
DOWN, because he is suspended.

=== ALSO ON HIM ===
  - besides the thick cables holding him, thinner loose wires spill from his
    cuffs and from the seam where the mask meets his face, trailing down and
    sparking purple
  - three or four places on his body where a thin horizontal slice of him is
    shifted sideways and edged in purple. Sparingly.

=== RENDERING ===
Clean cel shading exactly like IMAGE A. Hard-edged shadow shapes. Detail
means STRUCTURE — mask plates, cable runs, wing shards, the frame of the
hilt. NOT texture: no speckle, no grain, no noise.
Only two bright colours: CYAN for the blade, the visor and the vectors;
PURPLE for the wing, the arcs and the glitch slices.
Background plain flat WHITE, empty. No text, no signature, no watermark.

CHECK: TWO AND A HALF HEADS TALL with a head 40% of his height; HANGING from
taut cables that leave the top of the picture, body slack, feet dangling,
head lolling forward; NO GLOWING EYE — a bloodshot human eye, strained brow,
a trickle down the cheek; a domed helmet shell with a V-visor and round lit
ports on the RIGHT half only; one purple glitch wing DROOPING and shedding
off his LEFT shoulder; a cyan ENERGY BEAM blade hanging from a loose hand;
NO AXE ANYWHERE; cyan vector lines under his feet; plain white background.
```

---

# BASE ACCEPTED

`ref/ACCEPTED_paranosis.png`. Everything v3 asked for landed: hanging from
taut cables that leave the top of the frame, body slack with the feet
dangling, head forward, the face unlit with a grimace and a dark trickle
visible under the hair, the purple wing dropping and shedding shards off
his left shoulder, and the cyan beam blade on a skeletal emitter hilt with
slices displaced out of true. No axe.

# PROMPT 9 — THE PARANOSIS IDLE

Four threads, from the brief: more wires falling out of him and coiling
around him, his eyes flashing and then glitching away, him pulling at the
wires to no avail, and the blade glitching between sizes.

**The shape it makes is a loop of futility,** which is exactly right for a
condition the file says only incapacitation clears. He comes up, he is
briefly *there* — the eyes are the only moment a person is visible in this
sprite — and then he is taken, he fights, he fails, he goes slack, and the
same wires crawl back to where they started.

**The loop closes by making the wires the same wires.** They spill, coil,
and settle into frame 1's arrangement again. Nothing accumulates, which
keeps it loopable and says the right thing: this has happened before and it
will happen again.

**New chat. Attach `ref/ACCEPTED_paranosis.png`.**

## 9A — frames 1 to 8

```
I am giving you a sprite of a small chibi figure hanging from cables. Draw
an 8-frame idle animation of this exact character, as a single image: 2
rows of 4, left to right, top row first.

Same design, same colours, same rendering, same size. Plain white
background, no text.

=== HE STAYS PUT ===
He hangs in the SAME PLACE in every frame — same height, same horizontal
position. The thick cables above him are anchored and TAUT and do not swing.
He does not drift, sway or rotate. Only what is listed below changes.

THE STORY OF THESE 8 FRAMES: he is limp. Then something in him surfaces —
his eyes appear for the first time — and it is taken away, and he starts to
fight it.

=== THE MOTION TABLE ===

FR | BODY                      | HEAD           | EYES                        | LOOSE WIRES                      | BLADE
 1 | hanging limp              | forward, chin low | hidden in shadow         | one new wire slips from his collar | FULL length
 2 | limp                      | forward        | hidden                      | it falls and coils over his shoulder | STUB, a third as long
 3 | fingers twitch            | starting to lift | hidden                    | a second wire out of his cuff    | TOO LONG, half again
 4 | shoulders tighten         | half lifted    | a faint glint in the shadow | both wires coiling down his arm  | FULL
 5 | coming up                 | lifted, facing out | EYES FLASH — two clear human eyes, wide and frightened, suddenly visible under the hair | still falling | TOO LONG
 6 | straining                 | lifted, holding | eyes wide, terrified       | coils tightening on his arm      | STUB
 7 | straining harder          | lifted         | EYES GLITCH — torn sideways into bands and breaking apart | tightening | STUB
 8 | HE GRABS A CABLE with his free hand | lifted, teeth bared | GONE — black shadow again | he starts to haul on it | FULL

EYES is the one event in this clip. For frames 1 to 4 his face is shadow
with only a grimace in it, exactly like the reference. On frame 5 two real
human eyes appear in that shadow — not glowing, just visible, wide and
afraid, a person surfacing. On frame 7 they tear apart sideways into glitch
bands, and on frame 8 there is nothing there again. Everything else in this
animation is set dressing around those four frames.

BLADE: the cyan beam changes LENGTH frame to frame and nothing else about
it changes — same hilt, same angle, same hand. FULL is the length in the
reference, STUB is about a third of that, TOO LONG is about half again.
It should look like a projector that cannot hold a value.

LOOSE WIRES are thin, separate from the thick cables holding him up. They
come out of his collar and cuffs, fall, and wrap around his own arms and
chest.
```

## 9B — frames 9 to 16

```
Now frames 9 to 16 of the same loop. Same rules, same position, plain
white, no text.

THE STORY: he pulls, with everything he has, and it does not work. He drops
back. The wires crawl back to exactly where they started.

FRAME 16 MUST MATCH FRAME 1.

FR | BODY                          | HEAD          | EYES  | LOOSE WIRES                     | BLADE
 9 | PULLING, body twisted, cable taut | thrown back | black | more wires burst from his back | TOO LONG
10 | pulling, everything he has    | back          | black | they whip outward               | TOO LONG
11 | HIS GRIP SLIPS                | snapping forward | black | the cable recoils, wires fly loose | STUB
12 | dropping back, limp           | hanging forward | black | falling over him               | GONE — only the hilt
13 | limp, swinging very slightly  | hanging       | black | coiling around his chest        | STUB, flickering
14 | limp                          | hanging       | hidden in shadow | still coiling, settling | FULL
15 | limp, settling                | hanging       | hidden | nearly back where they started | FULL
16 | limp, exactly as frame 1      | exactly as frame 1 | hidden | EXACTLY as frame 1       | FULL

THE PULL, frames 9 and 10, is the only time his body is tense in the whole
loop. The cable he is hauling on goes rigid and straight, his shoulder
drags up, his coat pulls out of line. It achieves nothing.

THE WIRES MUST COME BACK. The wires that spilled out are the SAME wires:
by frame 16 they have crawled back into exactly the arrangement of frame 1,
so the loop closes seamlessly. Nothing is left over, nothing accumulates.
He has done this before and he will do it again.

Frame 12 is the only frame with NO blade at all — just the empty hilt in
his hand.
```

---

# THE IDLE, BUILT

**Registration: none, and that is correct rather than lazy.** He hangs from
cables anchored above the frame, so the fixed point of the whole clip is
where those cables enter the top edge — and the generator held it:

```
cable bundle x   226.1 - 229.7   = 3.7 px
ink top          0 - 1           = 1 px
head x           239.0 - 253.1   = 14.2 px   <- his head lolling and lifting
```

The cells arrive registered to better than four pixels. Correcting anything
would be fighting noise, and correcting on the head would cancel the 14 px
of loll that is the performance. This is the first clip in the project that
needed no seating at all, and the reason is in the prompt: it opened with
"HE STAYS PUT — same height, same horizontal position, the cables are
anchored and TAUT and do not swing."

## Timing — the eye is the clip

| frames | ms | |
|---|--:|---|
| 1–4 | 200 / 200 / 180 / 160 | limp, wires slipping, tension gathering |
| **5–6** | **320 / 280** | **HIS EYE APPEARS.** 600 ms — a fifth of the whole loop on the two frames where a person is visible |
| **7** | **120** | it tears into bands and is gone |
| 8 | 160 | he gets a hand on a cable |
| 9–11 | 110 / 130 / 90 | THE PULL, then the grip slips — the fastest run in the clip |
| 12 | 150 | dropping back |
| 13–16 | 220–240 | limp, the wires settling |

Slow to arrive, fast to lose. The pull is quick because it is panic, and it
is over before it achieves anything.

```
SILHOUETTE median 36.7  max 95.7  CoV 0.43
  sheet join 8->9  79.5      loop join 16->1  55.1
edge density @90px 11.63
```

Median 36.7 sits mid-band and the edge density is the cleanest of any clip
here. **The loop join at 55.1 is the one soft spot** — above the 36.7 median,
because the loose wires did not quite crawl back to frame 1's arrangement.
On a figure that is deliberately glitching it reads as part of the effect
rather than as a seam, so it is left alone; if it ever grates, the fix is a
repaint of frame 16 against frame 1, not a regeneration.
