# Mika — Shuttle Manager

93 mentions. **8 stage-ally appearances, second only to Mr. Stranger.**

```
unit({ name:"Mika", soulEngineType:"realitybreaking", role:"Shuttle Manager"
  /* Her real power is deliberately hidden, and it stays hidden HERE too —
     role prints on the unit card, so a parenthetical saying "something is
     being kept from you" was doing the exact opposite of what it described.
     What she actually is can be read off the Axiomlite, the reality-breaking
     engine, 640 HP on a civilian... */ })
```

> *"Mika's real power stays hidden (the number shown is what she lets people
> see)"*

The unit card even prints `(true power hidden)` beside her name, and the
comment above is the author catching themselves hinting and stopping.

**That rule governs the sprite.** Her art has one job and it is a negative
one: give nothing away. No aura, no glow, no ominous staging, nothing that
whispers "there is more here." She is a logistics worker with a phone and a
work drone, and that is the whole read. The concept art is correct precisely
because it is underwhelming — a bored kid in an oversized coat.

This makes her the only character in the cast whose sprite succeeds by being
the least dramatic thing on the field.

## What the concept gives

Chin-length pale green hair with a long swept fringe; a dark headset band
over one ear and round the back of the skull; violet eyes with heavy lower
lashes, bored; **a barcode tattooed on her cheek with a serial beneath it**;
a big oversized grey technical anorak with a tall funnel collar, GREEN
piping along every seam, a green cross-hatch mark on one sleeve and a zip
chest pocket; dark leggings; a slim phone in one hand, the other in the
pocket; and a floating spherical **work drone** with a single dark camera
lens, a yellow sensor ring, projecting a pale blue holographic cone with a
little emoticon in it.

## Height

A young adult who holds an administrative post. Targeting around **166**,
just under Mrs Namesin's 167.8 at the bottom of the adult band — set at pack
time from the measured body with `bb_drawn.py`.

---

# PROMPT — Mika, base sprite

**New chat. Attach `sprites/mika/ref/mika_concept.png` as IMAGE A and
`sprites/CAST_STYLE_REFERENCE.png` as IMAGE B.**

```
Draw a full-body game sprite of the green-haired girl in IMAGE A, on a
plain white background.

IMAGE B shows four characters from the game she belongs to. Match them in
STAGING, COLOUR GRADE, LINEWORK and level of detail.

THE MOST IMPORTANT THING ABOUT THIS CHARACTER: she must look ORDINARY.
She is a shuttle manager — an office worker who runs freight schedules. She
is the least dramatic person in this game and the picture has to say so.
✗ NO aura, NO glow around her, NO energy, NO power effects.
✗ NOTHING ominous, NOTHING mysterious, NO dramatic shadow on her face.
✗ She is not posed heroically and she is not posed threateningly.
If she looks impressive, the drawing is wrong.

RULES:

1. STAGING — STRAIGHT AT THE VIEWER, eye level, flat camera, BOTH SHOULDERS
   SQUARE TO THE FRONT, like every figure in IMAGE B. Full body, head to
   feet, nothing cropped. ✗ No three-quarter turn.

2. POSE — slouched and unbothered. Weight on one leg with the hip dropped,
   the other knee slightly bent. Shoulders a little rounded. She is looking
   DOWN at the phone in her hand, not at the viewer. She is at work and she
   is bored.

3. KEEP EXACTLY FROM IMAGE A:
     - chin-length PALE GREEN hair with a long fringe swept across one eye
     - a dark HEADSET BAND over one ear and round the back of her head,
       with a pale strap detail on it
     - violet eyes with heavy lower lashes, half-lidded
     - A BARCODE TATTOOED ON HER CHEEK with a row of small serial digits
       printed under it
     - a big OVERSIZED GREY TECHNICAL ANORAK: a tall funnel collar standing
       up around her neck, sleeves too long for her, the hem down past her
       hips, a zipped chest pocket, and a kangaroo pocket at the front
     - BRIGHT GREEN PIPING running along every seam and hem of that coat,
       plus a green cross-hatch marking on one sleeve
     - dark grey-navy leggings and plain dark shoes

4. THE PHONE — a slim dark phone held up in one hand, screen toward her.
   Her other hand is shoved in the kangaroo pocket.

5. THE DRONE — a small floating sphere beside her head, about the size of a
   grapefruit: a two-tone white-and-dark-grey shell, ONE large dark camera
   lens on the front, a small YELLOW sensor ring on its side. It projects a
   narrow PALE BLUE holographic cone downward, and inside the cone is a
   simple cartoon EMOTICON FACE — the kind of thing a work assistant shows.
   It is cute office equipment, not a weapon and not a familiar.
   The blue of that hologram is the only cool light in the image.

6. COLOUR — the cast grade from IMAGE B: worn and desaturated. The coat is
   a flat mid-GREY. Her hair is a soft pale green, not neon. The GREEN
   PIPING and the BLUE HOLOGRAM are the only saturated colours, and both
   are small. Everything else is grey, navy and skin.

7. RENDERING — clean cel shading like IMAGE B, hard-edged shadow shapes,
   light from the upper left. The coat is heavy technical fabric: it hangs
   in big soft folds with real weight, the sleeves bunch at her wrists, the
   hem sits heavy. Detail means STRUCTURE: the seams and piping of the
   coat, the zip of the chest pocket, the bars of the barcode, the panel
   lines of the drone. NOT texture — no speckle, no grain.

8. Line weight varies: heavy on the outer silhouette, finer inside.
   Background plain flat WHITE, completely empty. No text anywhere except
   the serial digits under the barcode. No signature, no watermark.

CHECK: facing STRAIGHT AT THE VIEWER, shoulders square; slouched, weight on
one hip, looking DOWN at her phone; pale green chin-length hair with a long
fringe; dark headset band; BARCODE on her cheek; oversized grey anorak with
a tall funnel collar and GREEN PIPING on every seam; one hand in the
kangaroo pocket; a small floating drone with one camera lens and a pale blue
holographic emoticon; NO glow, NO aura, NO drama; plain white background.
```
