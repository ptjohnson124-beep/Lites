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

# PROMPT v2 — Storm Paranosis Vergil

**New chat — do NOT continue the old one, it will drift back to its own last
answer. Attach `ref/vergil_current.png` as IMAGE A,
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

=== THE MASK — copy these features from IMAGE B specifically ===
The RIGHT half of his face is covered by a mask built from IMAGE B's design:
  - a smooth rounded HELMET SHELL capping his brow and temple, with a sharp
    raised ridge running down its centre
  - a V-SHAPED / chevron VISOR SLOT cut where his eye would be, with a
    bright narrow light strip glowing inside the slot
  - a CLUSTER OF SMALL ROUND RECESSED PORTS on the cheek and jaw — four to
    six little circular lenses, each with a glowing ring
  - a swept pointed FIN off the side of the temple, angled back like a blade
  - fine slot vents and tiny printed tally marks on the plates
  - plates layered and overlapping, with the edges clearly visible
The plating is DARK GUNMETAL. The lit parts — the visor strip and the port
rings — are CYAN.
✗ Not grey-and-yellow. ✗ Not a smooth featureless plate. ✗ Not a full helmet
— the LEFT half of his face has no mask on it.

=== HIS FACE ===
The unmasked left half is in near-black shadow. One bright PALE PURPLE eye
gleams out of that shadow. You should read the shape of his head and almost
nothing else.

=== THE WEAPON — this is NOT a metal sword ===
He holds a thin mechanical EMITTER HILT: a skeletal grey frame of rods,
clamps and a small housing, like the handle in IMAGE C.
Projected out of it is a long, curved, SEMI-TRANSPARENT CYAN ENERGY BLADE,
exactly like the glowing blade in IMAGE C — bright white-hot along its core,
cyan at its edges, with small crescent sparks shedding off it.
The blade is VIRTUAL and it is FAILING: run hard horizontal scan-line bands
across it, and displace two or three slices of it sideways so the beam does
not line up with itself. Thin purple arcs jump off the broken edges.
✗ No steel blade. ✗ No solid metal katana. The blade is light.

=== THINGS THAT ARE GONE ===
✗ NO AXE. The big dark axe-head weapon in IMAGE A is NOT in this picture at
all. Do not draw it, not on his back, not in his hand, nowhere.
He wears only a slim empty dark scabbard slung across his back.
✗ Do not keep the cyan crystal shards that hang off that axe — they are gone
with it.

=== HE IS FLOATING ON VECTORS ===
His feet are OFF THE GROUND and he hangs in the air, toes pointed slightly
down. Underneath and around his feet, draw flat GEOMETRIC VECTOR GRAPHICS:
thin bright cyan lines, a wireframe grid plane in perspective, small arrows,
angle ticks and corner brackets — as if the world is still drawing the floor
he should be standing on and has not finished. These are FLAT GRAPHIC LINES,
not glow, not smoke, not magic circles.

=== KEEP FROM IMAGE A ===
The long tan coat, the dark red turtleneck, dark gloves, black trousers and
boots, black hair with its pale streak.

=== ALSO ON HIM ===
  - thin dark CABLES spilling loose out of his collar, his cuffs and the
    seam where the mask meets his face, trailing down and sparking purple
  - ONE phantom wing on his LEFT shoulder only, made of flat purple glitch
    shards, scan-line bands and torn displaced fragments — a wing that is
    still loading. No wing on the right.
  - three or four places on his body where a thin horizontal slice of him is
    shifted sideways and edged in purple. Sparingly.

=== RENDERING ===
Clean cel shading exactly like IMAGE A. Hard-edged shadow shapes. Detail
means STRUCTURE — mask plates, cable runs, wing shards, the frame of the
hilt. NOT texture: no speckle, no grain, no noise.
Only two bright colours in the whole image: CYAN for the blade, the visor
and the vectors; PURPLE for the eye-gleam, the wing and the arcs.
Background plain flat WHITE, empty. No text, no signature, no watermark.

CHECK: TWO AND A HALF HEADS TALL with a head 40% of his height; a domed
helmet shell with a V-visor slot and a cluster of round lit ports on the
RIGHT half of his face only; the left half black with one purple gleam; a
CYAN ENERGY BEAM blade with scan-lines and displaced slices, held on a
skeletal emitter hilt; NO AXE ANYWHERE; feet off the ground with flat cyan
vector lines and a wireframe plane under them; one purple glitch wing on the
LEFT shoulder; plain white background.
```
