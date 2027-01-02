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

# BASE ACCEPTED — first try

`sprites/john/ref/ACCEPTED_john_base.png`

| | John | cast |
|---|--:|---|
| saturation | 23.7% | 11–29 ✓ |
| median luminance | 54.0 | 37–81 ✓ |
| dark share | 58.5% | 34–94 ✓ |
| **edge density @90** | **11.48** | under 22 ✓ |
| aspect | 0.40 | tall and narrow |
| red pixels | 4.2% | the corruption only |

The cleanest-reading sprite in the project — the husk was 15.37, Maverick
19.2. A dark figure with one small vivid thing on it is exactly the house
rule, and 4.2% red is about as small as "one vivid thing" gets.

---

# PROMPT 2 — his idle (16 frames, two 2×4 sheets)

**Run 1: new chat, attach `ACCEPTED_john_base.png`. Run 2: same chat.**

## The idea: three rhythms that never agree

He barely moves. The corruption moves constantly. And critically, **the thing
in his chest does not breathe with him**:

| | rhythm |
|---|---|
| his breath | one slow cycle across all 16 frames, tiny |
| the chest glow | the **exact inverse** — brightest when his lungs are empty |
| the crack | no rhythm at all, an irregular flicker |

A failing seal should not keep time. Setting the chest glow against his
breath is the whole trick: it says the reservoir has its own pulse and his
body is just the container.

Silhouette step will be very low — he is a man standing still on purpose —
so the clip lives on interior motion, which costs nothing against the
acceptance metric. Same bet as Angi's rotating halo and the Guise's unison
snaps.

## PROMPT 2A — frames 1 to 8

```
I am giving you a character sprite. Draw an 8-frame idle animation of this
exact character, as a single image: 2 rows of 4 frames, left to right, top
row first.

Same character, same design, same colours, same rendering, same size, same
floor line in every frame. Plain white background.

HE BARELY MOVES. He is standing very still, because moving makes it worse.
Everything that moves in this animation is the corruption, not the man.

=== THE MOTION TABLE — follow it frame by frame ===

FR | BREATH | CHEST GLOW | CRACK | LENSES    | HAND
 1 |   0    |     3      |   2   | both dim  | still
 2 |   0    |     3      |   4   | L bright  | still
 3 |   1    |     2      |   1   | both dim  | twitch
 4 |   1    |     2      |   3   | R bright  | still
 5 |   2    |     1      |   1   | both dim  | tremor
 6 |   2    |     1      |   4   | both brt  | still
 7 |   2    |     1      |   2   | L bright  | twitch
 8 |   1    |     2      |   3   | both dim  | still

BREATH is how far his chest and shoulders rise, 0 emptied and 2 filled. This
is VERY small — a few pixels. His feet, legs, coat and head do not move at
all. Only his chest and shoulders.

CHEST GLOW is the red light coming through his shirt and the open front of
his coat, 0 faint and 3 bright. NOTICE IT RUNS OPPOSITE TO HIS BREATH — when
he fills, it dims; when he empties, it burns. This is deliberate. The thing
in his chest is not breathing with him.

CRACK is how brightly the split in his mask burns, 1 low and 4 blinding. It
does NOT follow a rhythm — it jumps around as listed, flickering like a seal
that is failing. Never ease it; change it sharply frame to frame.

LENSES are the two round filter lenses. They flicker INDEPENDENTLY of each
other and of everything else, as listed.

HAND is his raised hand near his face. "still" is no change, "twitch" is one
or two fingers jumping, "tremor" is the whole hand shaking slightly.

=== THE VAPOUR — redraw it completely every frame ===

Thin red vapour rises from the crack and from the seams at his collar and
filters. Draw it DIFFERENTLY in every single frame — different curls,
different heights, never repeating. It drifts upward and thins out.

More vapour comes out on the frames where the crack is brightest.

=== WHAT MUST NOT CHANGE ===

His stance, the position of his feet, legs, hips and head. His coat (except
a very slight lag at the hem behind his small chest movement). His gloves,
boots, belts, the three tubes, the mask itself. His size and the camera
distance.

He does not step, turn, sway or lean. He does not lower his raised hand.

=== FRAMES 1 AND 8 ===

Frame 8 runs into a second sheet continuing this, which loops back to frame
1. Frame 1 is the bottom of his breath.

Output: one image, 2 rows of 4, same scale and floor line throughout, plain
white background.
```

## PROMPT 2B — frames 9 to 16

**Same chat, straight after 2A.**

```
Now frames 9 to 16 of the same animation, same format, 2 rows of 4.

FRAME 9 IS A REDRAW OF FRAME 8 from the sheet you just made — same breath,
same chest glow, same hand. Copy it, then carry on.

FR | BREATH | CHEST GLOW | CRACK | LENSES    | HAND
 9 |   1    |     2      |   1   | both dim  | still
10 |   0    |     3      |   4   | R bright  | tremor
11 |   0    |     3      |   3   | both dim  | still
12 |   0    |     3      |   1   | L bright  | twitch
13 |   1    |     2      |   2   | both dim  | still
14 |   1    |     2      |   4   | both brt  | tremor
15 |   1    |     2      |   1   | R bright  | still
16 |   0    |     3      |   2   | both dim  | still

Same rules. The chest glow still runs opposite to his breath. The crack
still flickers with no rhythm. The vapour is still completely redrawn every
frame.

=== THE LOOP ===

Frame 16 runs straight back into frame 1. In both, his breath is at its
bottom, the chest glow is at its brightest, the crack is mid, both lenses
are dim and his hand is still. They must look like neighbouring frames.

=== WHAT MUST NOT CHANGE ===

Stance, feet, legs, head, coat, gloves, boots, belts, tubes, mask, size,
camera — identical to the first sheet.

Output: one image, 2 rows of 4, same scale and floor line as the first
sheet, plain white background.
```

---

## The idle, built

```
python3.13 tools/john_idle_build.py
python3.13 tools/john_idle_export.py
```

Anchors bottom-centre on the boot band, like Maverick.

### Deliberately NOT amplified

The husk's breath was amplified 5.1% → 9.7% of figure height because a large
animal under-delivered it. John is the opposite case. **Being nearly
motionless is the design**, and amplifying would have broken it.

| | breath range |
|---|--:|
| Angi | 9.7% |
| Temper Husk (after amplifying) | 9.7% |
| **John** | **3.0%** |

### Result

| | value |
|---|--:|
| silhouette median | **22.1** |
| max | 45.1 |
| CoV | 0.44 |
| interior median | 15.5 |
| sheet join | 38.5 |
| loop join | **16.0** |
| colours after lock | 61 |
| edge density @90 | 16.45 |
| | 16 × 210 ms = 3.36 s |

**Silhouette 22.1 is under the cast band and that is correct here** — he is
standing still on purpose. CoV 0.44 is likewise above the usual 0.35, and
the unevenness is the vapour churning while the man does not, which is the
intended read rather than chop.

210 ms is the slowest clip in the project (Angi 200/220, the husk 190, the
Guise 130). Run quick, he would look like he was fidgeting rather than
holding on.

### Keyed in

| | value |
|---|--:|
| drawn | **179.0** |
| cell | 88×198 |
| match | 0.0225 |

Placed between Mr Namesin (177.2) and the G:Wings Husk (180.9) — a tall
adult man, nothing more. The corruption is what makes him dangerous, not
his size.

Tracker now holds **19 cast entries and 90 clips**, all 90 script blocks
passing `node --check`.

### Still to do

He has **no uncorrupted sprite.** This is Mad God Corrupted John; plain John
does not exist as art yet. Worth knowing before anything in the engine tries
to show him before the seal fails.

---

# Plain John (before the seal fails)

Edit of the accepted corrupted sprite, posed like the user's sketch:
`john_plain_EDIT.txt`. Tubes are green, blue, violet, as in the sketch and his
THREE TUBES move. The corrupted sprite was painted red, amber, blue from the
engine block; its base, both idle sheets, the idle and the tracker atlas are
now green, blue, violet (`tools/john_tubes.py`).

The tracker's `john` slot had held the Wire-Bound Cantor's atlas since the
edge clean-up of 11 December (`080ab73`); his own art is back in it, and the
exports in `sprites/base_export/` are updated to match.

**Plain John approved:** `sprites/john/ref/john_plain_APPROVED.png`, first
generation. With Lass: `sprites/john_lass/john_lass_duo.png`
(`make_duo.py`), him on the left, her in front at 90% of his height.
