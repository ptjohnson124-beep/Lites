# "Z" — the Engineer's Shadow

Already canon, and more deeply than the brief suggested.

```
BLESSED_DIRECTIVE_TEAM = [
 {slot:"\"Z\"", match:"Z",
  epithet:"the Engineer's Shadow — challenged Yaviel, built her own Pyrelite leg"},
 {slot:"Zalir",  ...}, {slot:"Felana", ...}, ...
]
```

> *"She wound a live Pyrelite core by hand **and walks on it**, so there is
> very little on anybody else's body she considers difficult. Real repair to
> an ally…"*

> *"She wound a live Pyrelite core by hand. Nobody else's hardware frightens
> her."*

And the stage where Kevanna retires her:

> `{ t: "breakGraft", to: Zq, match: "Pyrelite Leg",`
> `  label: "Kevanna takes “Z”'s Pyrelite core out through the knee in one motion" }`
> `{ t: "remove", to: Zq, label: "“Z” is on the floor, alive, out of the arc" }`

So four things are fixed before any art is made:

1. **Her Pyrelite is a LEG**, not a hand or a weapon. Pyrelite elsewhere in
   the file runs hot and vents — `activateVentPyreliteArm`, `dtypeSelf:"burn"`
   — so it is a thing that burns its own carrier.
2. **The core sits AT THE KNEE.** That is where it comes out of her.
3. **She built it herself, and she walks on it.** She is not a victim of her
   hardware; she is the person other people bring their hardware to.
4. **She is a repairer**, and she leads a named team of four.

She is also, per the brief, **tall for a kid** — so she wants to sit just
above Vergil at 151.0, the current tallest child, without reaching Justarr's
teen 158.4. Final number set at pack time from the measured body with
`bb_drawn.py`.

## What the concept art gives

Orange-copper hair in a high spiky ponytail, a dark face mask with a heavy
silver ZIPPER across it, big steel knuckled gauntlets, a tan-orange work
coat over black, striped wraps, heavy boots, a welding torch in hand. All of
it reads engineer rather than fighter, which is correct and must survive.

---

# PROMPT — "Z", base sprite

**New chat. Attach `sprites/z/ref/z_concept.png` as IMAGE A and
`sprites/CAST_STYLE_REFERENCE.png` as IMAGE B.**

```
Draw a full-body game sprite of the orange-haired girl in IMAGE A, on a
plain white background.

IMAGE B shows four characters from the game she belongs to. Match them in
STAGING, COLOUR GRADE, LINEWORK and level of detail. She has to look like
she belongs in that line-up.

IMAGE A is busy concept art with two views of her and a lot of background.
Take only the GIRL and her gear from it. Ignore the machine, the background
and the second smaller drawing.

RULES:

1. STAGING — straight on, eye level, flat camera, exactly like IMAGE B. No
   low angle, no perspective. Full body, head to feet, nothing cropped.

2. WHO SHE IS — a teenage ENGINEER, lanky and tall for her age, standing
   relaxed and a little impatient, weight on one hip. She is not posed for a
   fight and she is not holding a weapon. She fixes people and machines, and
   nobody else's hardware frightens her.

3. KEEP EXACTLY FROM IMAGE A:
     - long orange-copper hair pulled into a HIGH SPIKY PONYTAIL, with loose
       strands falling either side of her face
     - a dark face mask over her nose and mouth with a heavy SILVER ZIPPER
       running across it, closed
     - big steel GAUNTLETS with ridged knuckles, worn over dark sleeves
     - a tan-orange heavy work coat, open, over black clothing
     - striped grey-and-white wrapping on one limb
     - heavy black boots
     - a welding torch held loosely in one hand, not lit

4. ADD — THE PYRELITE LEG. This is the thing she is known for and it must
   be unmistakable. ONE of her legs, from mid-thigh down, is a mechanical
   prosthetic SHE BUILT HERSELF:
     - dark steel frame with exposed rods and cabling, visibly hand-made and
       mismatched — different metals, salvaged plates, one bolt that does
       not match the others
     - AT THE KNEE, a live PYRELITE CORE: a round housing holding a molten
       orange-white light, bright enough to throw a glow onto the frame
       around it. This is the single brightest thing in the whole sprite.
     - narrow VENT SLOTS along the shin, glowing orange from inside, with a
       little heat haze coming off them. It runs hot. It burns her.
   Her other leg is ordinary, in a boot.
   ✗ Do NOT give her two mechanical legs. ✗ Do NOT make it look
   factory-made or sleek — it is good work done with bad parts.

5. COLOUR — the cast grade from IMAGE B, grimy and worn. Her coat is a
   dull burnt orange, not bright. Everything else is dark grey and black.
   The ONLY vivid colour anywhere is the molten orange-white of the Pyrelite
   core and its vents, plus her hair, which is a duller copper than in
   IMAGE A.

6. RENDERING — clean cel shading. Large flat areas with hard-edged shadow
   shapes, light from the upper left, plus a second warm light thrown UPWARD
   onto her leg and coat hem from the core at her knee. Detail means
   STRUCTURE: the teeth of the zipper, the rods of the leg frame, the slots
   of the vents, the ridges of the gauntlets. NOT texture — no speckle, no
   grain, no soot smudging over everything.

7. Line weight varies: heavy on the outer silhouette, finer inside.

8. Background plain flat WHITE, completely empty. No text, no signature, no
   watermark, no machine, no sparks in the air.

CHECK: straight-on flat camera; high spiky orange ponytail; zipper mask
closed; steel knuckled gauntlets; tan-orange open work coat; ONE hand-built
mechanical leg with a glowing PYRELITE CORE AT THE KNEE as the brightest
thing in the image, and glowing vent slots down the shin; the other leg
ordinary; welding torch unlit in one hand; plain white background.
```
