# John — Mad God Corrupted

## His record

```
name: "John"   lvl 51   cat: Mortalis   ico: flask
role: "Former Kraneir — Chemist, Put Out Of The House, Kept Working"
```

> **d:** *"A former Kraneir. The House broke his skull and put him out over his
> ethics — and over other things about his work that the Cache's sources
> decline to write down, which is itself the most informative line in his
> file. He kept working. He carries **Mad God Corruption in a sealed thoracic
> reservoir** and can bring it up and spew it, which does appalling damage to
> whatever is in front of him and drops him for a full round afterward
> without exception. He is entirely aware of the trade and makes it anyway.
> **Lass goes where he goes.**"*

### Engine

```
IMPRINT NODE — KRAN-CORE // KRAN-CORE_v0.9
  (House-discarded, chemist's-grade, CORRUPTED — drafted)
• Form: a hand-ground wafer behind the respirator seal, off-register on
  purpose. Coating: reagent-glaze (three colour-coded tubes).

module John {
  passive SEALED_RESPIRATOR(){ face.never_removed ; corruption_in −50% }
  active BANDOLIER_DRAW(tube){ tube ∈ {red, amber, blue} }
  active THE_SPEW(){ room_in_front ; corruption bypass ; allies_in_front_hit=true ;
                     self.Stunned(1) ; reservoir=0 }
  active HOUSE_PIECE(t){ pierce ; retained_unlawfully }
  fault REFUSED_LEDGER(){ sources.decline(to_write) }
}
```

### The line this whole design hangs on

> **A MOUTHFUL, HELD** — *"Doesn't open it fully... he is NOT stunned — the
> only one of the three that lets him keep his feet. **It builds reservoir
> pressure instead, and pressure is the thing that eventually opens on its
> own.**"*

**The mask does not crack because something hit him. It cracks from the
inside, because the reservoir finally opened.** That is the one event his
engine exists to prevent — `SEALED_RESPIRATOR(){ face.never_removed }`, the
passive that halves incoming corruption, failing.

So Mad God Corrupted John is not a palette swap. It is the moment the thing
he has been carrying in his chest wins.

## References

| file | what it is |
|---|---|
| `john_and_lass_concept.jpg` | John is the **masked figure on the left** — gas mask, long white lab coat, black gloves and gear. The girl is Lass, who goes where he goes. Not part of this sprite. |
| `madgod_head_reference.jpg` | How the Mad God shows **through the crack** — a black mask with round filter lenses burning red, heavy halftone, red and blue signal tearing |

## Build order

1. corrupted base sprite ← current
2. idle
3. keyed into the tracker

Worth noting for later: John has **no sprite at all** in his uncorrupted
state either, and he is not in CAST.

---

# PROMPT 1 — Mad God Corrupted John, base sprite

**New chat. Attach THREE images:**

| | file |
|---|---|
| IMAGE A | `john_and_lass_concept.jpg` — his design. **He is the masked one on the left.** |
| IMAGE B | `madgod_head_reference.jpg` — what shows through the crack |
| IMAGE C | `sprites/CAST_STYLE_REFERENCE.png` — the house style |

```
Draw a full-body game sprite of a character called John, on a plain white
background.

IMAGE A is a sketch of two characters. JOHN IS THE ONE ON THE LEFT — the
tall figure in the gas mask and the long white lab coat. IGNORE THE GIRL ON
THE RIGHT completely; she is not in this image.

IMAGE B is a close-up of something else: a mask with round filter lenses
burning red. That is what is coming out of him. Use it for the red glow and
the burning lenses only — do not copy its camera angle or its crop.

IMAGE C shows four characters from the game he belongs to. Match their
STAGING, COLOUR GRADE, LINEWORK and level of detail.

WHO HE IS

A chemist who carries a corruption sealed inside his chest. His gas mask is
the thing that keeps it in, and he has never once taken it off.

RIGHT NOW THE SEAL HAS FAILED. The pressure built until it opened the mask
from the INSIDE.

RULES:

1. KEEP HIS DESIGN FROM IMAGE A — a tall man in a full-face gas mask with two
   round filter canisters, a long white lab coat worn open over black
   tactical clothing, heavy black gloves, heavy black boots. Stickers and
   scratched marks on the mask.

2. THE CRACK — the most important thing in this image.
   A jagged split runs across his gas mask, and it was broken OUTWARD from
   behind. The edges push out toward the viewer, not in. Draw it like
   pressurised glass that failed, not like something struck it.

3. WHAT IS IN THE CRACK. Red light pours out of it, far brighter than
   anything else in the picture. Inside, barely resolved, something is
   looking back out — suggest a shape, do not draw a clear face. The two
   round lenses of the mask also burn the same red from behind, the way they
   do in IMAGE B.

4. THE LEAK. Thin red vapour escapes from the crack and from the seams at his
   collar and his filters, drifting upward. A little red has run down the
   front of his mask and stained the white coat below it.

5. HIS CHEST. The sealed reservoir sits in his chest, and it is lit — a dull
   red glow coming through his shirt and the open front of the coat, like a
   lamp under cloth.

6. THE TUBES. A bandolier across his chest holds three colour-coded glass
   tubes — one RED, one AMBER, one BLUE. Draw all three clearly. They are the
   only colours on him besides the corruption.

7. POSE. Standing, straight on, feet planted, weight settled. One hand hangs
   open at his side. The other is raised near his own face, fingers spread,
   not quite touching the crack — the gesture of a man who has just realised
   what has happened and cannot do anything about it.
   Do NOT draw him in a T-pose. Do NOT draw him lunging or attacking.

8. COLOUR. Dark and muted like IMAGE C. The lab coat is a dirty off-white,
   grey in shadow, stained at the hem — not bright white. Everything else is
   near-black and dark grey. The ONLY vivid things are the red from the crack,
   the burning lenses, the chest glow, and the three tubes.

9. RENDERING. Clean cel shading, hard-edged shadow shapes, light from the
   upper left. Detail means STRUCTURE — the mask straps and buckles, the
   filter threads, coat seams and creases, glove stitching. Not texture: no
   speckle, no grain, no halftone dots over everything.

10. Straight on, eye level, flat camera like IMAGE C. Taller than wide. Plain
    flat WHITE background, completely empty. No text, no second figure.

CHECK: only ONE figure, the masked man; no girl; mask cracked OUTWARD with
red pouring out; both filter lenses burning red; red vapour at the seams; the
chest glowing through the coat; three tubes in red, amber and blue; coat
dirty off-white not bright; everything else dark and muted; plain white
background.
```

---

# PROMPT 2 — his idle

Written once the base lands, as two 2×4 sheets on the usual pattern.

Already decided: **he barely moves, and the corruption moves constantly.**
He is a man standing very still because moving makes it worse. So the
silhouette step stays low and the life goes into interior motion, which costs
nothing against the acceptance metric:

- the red in the crack **pulses**, brightening and dimming on its own rhythm
- the vapour rises continuously and never repeats
- the chest glow swells and fades like breathing, but **out of step** with his
  actual breathing
- the filter lenses flicker
- the liquid in the three tubes shifts
- his raised hand trembles slightly
- his coat hem and the bandolier lag behind what little he does move

The thing to avoid is a normal idle bounce. He is holding still on purpose.
MD
