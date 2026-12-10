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

# PROMPT — Storm Paranosis Vergil

**New chat. Attach `ref/vergil_current.png` as IMAGE A and
`ref/mask_reference.jpg` as IMAGE B.**

```
I am giving you two pictures.

IMAGE A is a game character. That is the art style, colour grade, linework,
level of detail, proportions and staging you must match exactly. It is a
small, compact character and he must stay that shape.

IMAGE B is a piece of mechanical design. Use it ONLY for the SHAPE of the
plating — the hard angular panels, the layered edges, the little vents and
markings. DO NOT use its colours. Nothing in this drawing is grey-and-yellow.

Draw IMAGE A's character in a corrupted state, as a full-body sprite on a
plain white background.

RULES:

1. STAGING — straight on, eye level, flat camera, full body, head to feet,
   nothing cropped. Same proportions as IMAGE A.

2. KEEP FROM IMAGE A: the long tan coat, the dark red turtleneck, the dark
   gloves, the black trousers and boots, the black hair with its pale
   streak, and the big dark blade with the CYAN CRYSTAL SHARDS hanging off
   it. The cyan crystals must survive — they are the only cool colour he
   keeps.

3. HALF A MASK. The right half of his face is covered by a hard mechanical
   mask plate, built in the panel language of IMAGE B — angular, layered,
   with a sharp edge running down the centre line of his face. The other
   half of his face is bare. The mask is dark metal with pale purple light
   in its seams. ✗ NOT grey and yellow. ✗ Not a full helmet.

4. HIS FACE IS SHADOWED OUT. The bare half of his face is in heavy shadow —
   almost black — and his eye in it is a bright PALE PURPLE gleam shining
   out of that shadow. You should be able to read the shape of his head and
   almost nothing else of his features.

5. WIRES LEAKING OUT OF HIM. Thin dark cables spill from under his collar,
   from the cuffs of his coat, and from the seam where the mask meets his
   face. They hang loose and trail toward the floor. Some of them spark with
   small purple arcs. They look like they are coming OUT of him, not plugged
   into him.

6. THE BLADE IS DRAWN. The weapon is UNSHEATHED — a long bare blade held
   out and down, with the empty sheath still slung across his back. Along
   the blade, purple-white electrical ARCS jump between the edge and the
   air, bending in curves rather than straight lines.

7. A PHANTOM WING ON HIS LEFT SHOULDER. One single wing made of light and
   broken image, growing out of his LEFT shoulder only. It is not solid and
   it is not feathered — it is built from flat glitching shards, scan-line
   bands and torn fragments that look like a picture failing. Pale purple
   and white, semi-transparent, with pieces of it displaced sideways as if
   the image has been cut and shifted. It should look like a wing that is
   still loading.
   ✗ Only ONE wing, only on his LEFT. ✗ No wing on the right.

8. GLITCH THROUGH THE WHOLE FIGURE. In a few places, thin horizontal slices
   of him are shifted sideways by a small amount and edged in purple, as if
   the drawing has slipped. Use this sparingly — three or four places, not
   everywhere.

9. COLOUR — IMAGE A's grade, pushed darker and colder. The coat keeps its
   tan but duller. The only bright colours anywhere are the PALE PURPLE of
   the gleam, the wing and the arcs, and the CYAN of the crystals.

10. RENDERING — clean cel shading like IMAGE A. Hard-edged shadow shapes.
    Detail means STRUCTURE — mask panels, cable runs, the shards of the
    wing. NOT texture: no speckle, no grain, no noise overlay.

11. Background plain flat WHITE, completely empty. No text, no signature,
    no watermark, no UI, no frame.

CHECK: straight-on flat camera; same small proportions as IMAGE A; half a
dark mask on one side of his face; the bare half in near-black shadow with
one purple eye-gleam; wires spilling out of his collar and cuffs; the blade
UNSHEATHED with curved purple arcs along it and the empty sheath on his
back; ONE glitching light wing on his LEFT shoulder only; cyan crystals
still on the weapon; plain white background.
```
