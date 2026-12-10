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

# The cast reference was rebuilt first

The old `CAST_STYLE_REFERENCE.png` was composited from the **packed
atlases**, whose cells are about 198 px tall — already downscaled five to
seven times from the art they came from. As a style anchor that is
self-defeating: it hands a generator a blurred copy of the thing it is being
asked to match, and linework and cel edges are the first things to go.

`tools/build_cast_reference.py` rebuilds it from the **original accepted
base PNGs**, which are ~1400 px of drawn figure each. Figures are set at
their measured drawn heights from `CAST_PROPORTIONS.md`, so the line-up
teaches relative scale as well as style, and the common scale is the largest
that **upscales nobody** — bound by Angi, the tallest character against the
smallest source.

```
px per drawn unit 4.83
Justarr 1427->764   John 1525->868   Mr. Stranger 1409->940   Angi 1488->1040
```

1632×1132, against the old 1222×636.

---

# PROMPT — "Z", base sprite

**New chat. Attach `sprites/z/ref/z_concept.png` as IMAGE A and the rebuilt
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

SHE IS A TEENAGE ENGINEER and she is the person everyone brings their
broken hardware to. She built her own leg. Nothing anybody is carrying
frightens her. She should look capable and slightly impatient, like you are
interrupting her.

RULES:

1. STAGING — straight on, eye level, flat camera, exactly like IMAGE B.
   Full body, head to feet, nothing cropped. She is a CHILD-SIZED figure —
   smaller and lankier than everyone in IMAGE B, with a slightly large head
   for her body.

2. WEIGHT. This is as important as anything she is wearing. Everything on
   her is HEAVY and it has to look heavy:
     - She stands with her weight ON THE STEEL LEG, hip pushed out over it,
       the flesh leg relaxed and slightly bent. She trusts it completely.
     - The steel leg is planted flat and solid. The boot on the other foot
       is scuffed and turned out a little.
     - Her GAUNTLETS are heavy, so her arms hang slightly forward and her
       shoulders pull down a little under them.
     - Her work coat is thick canvas. It HANGS — straight folds falling
       from the shoulders, pulled visibly LOWER on the side where her tools
       are, dragging that whole side of the coat down.
     - Her ponytail has real weight: it falls and swings back behind her
       shoulder rather than floating out.
     - Every strap and pouch SAGS under what is in it.
   ✗ Nothing floats. ✗ Nothing is weightless or flared for drama.

3. HER FACE AND THE BANDANNA. She keeps her face covered and she does not
   take it off:
     - a dark BANDANNA pulled up high over her nose and mouth, sitting
       right under her eyes
     - across it runs a heavy INDUSTRIAL ZIPPER, closed, with oversized
       silver teeth and a chunky ring pull-tab hanging off it. This zipper
       is unique to her and it must be clearly readable.
     - above it, her eyes are sharp and direct, looking straight out at the
       viewer, slightly narrowed. A smear of grease on one cheekbone.

4. KEEP EXACTLY FROM IMAGE A:
     - long orange-copper hair in a HIGH SPIKY PONYTAIL, loose strands
       either side of her face
     - big steel GAUNTLETS with ridged knuckles over dark sleeves
     - a tan-orange heavy work coat, open, over black clothing
     - striped grey-and-white wrapping on one limb
     - heavy black boot on her ordinary foot

5. THE PYRELITE LEG — the thing she is known for, and it must be
   unmistakable. ONE leg, from mid-thigh down, is a mechanical prosthetic
   SHE BUILT HERSELF:
     - dark steel frame with exposed rods and cabling, visibly hand-made
       and MISMATCHED — different metals, salvaged plates, one bolt that
       does not match the others, a weld line that is strong but ugly
     - AT THE KNEE, a live PYRELITE CORE: a round housing holding a molten
       orange-white light. It is the single brightest thing in the sprite.
     - narrow VENT SLOTS down the shin, glowing orange from inside, with a
       little heat shimmer. It runs hot. It burns her.
   ✗ Not two mechanical legs. ✗ Not factory-made or sleek — this is good
   work done with bad parts.

6. THE TOOLBOX IS IN HER LEG. Set into the THIGH of the steel leg is a
   hinged TOOL COMPARTMENT — a latched panel, slightly ajar, with the
   handles of her tools standing up out of it: screwdrivers, pliers, a
   small spanner, a couple of spare drill bits. The panel edge is worn
   bright from being opened a thousand times.

7. THE HAND DRILL. She holds a chunky HAND DRILL loosely in her free hand,
   down at her side, grip in her fist and the bit pointing at the floor.
   It is scuffed, well used, and heavy enough to pull that arm straight.
   A welding torch hangs clipped at her belt, unlit.

8. WEAR AND USE — she works for a living and it shows:
     - heat discolouration, blue-brown, on the gauntlets and around the
       vent slots
     - scuffs and scrapes along the steel leg's shin where it has been
       knocked
     - a greasy rag tucked through her belt
     - the coat's cuffs frayed, one pocket sagging open

9. COLOUR — the cast grade from IMAGE B: grimy, worn, desaturated. Her coat
   is a DULL burnt orange, not bright. Everything else is dark grey and
   black. The ONLY vivid colour anywhere is the molten orange-white of the
   Pyrelite core and its vents. Her hair is a duller copper than IMAGE A.

10. RENDERING — clean cel shading like IMAGE B. Large flat areas with
    hard-edged shadow shapes, light from the upper left, PLUS a second warm
    light thrown UPWARD onto her thigh, the coat hem and the underside of
    her jaw by the core at her knee. Detail means STRUCTURE: the teeth of
    the zipper, the rods of the leg, the slots of the vents, the tool
    handles, the ridges of the gauntlets. NOT texture — no speckle, no
    grain, no soot smeared over everything.

11. Line weight varies: heavy on the outer silhouette, finer inside.

12. Background plain flat WHITE, completely empty. No text, no signature,
    no watermark, no machine, no sparks in the air.

CHECK: straight-on flat camera; child-sized and lanky; weight carried ON
the steel leg with the hip out; bandanna up under her eyes with a big
closed zipper and ring pull; high spiky orange ponytail; steel knuckled
gauntlets; coat hanging heavy and lower on the tool side; ONE hand-built
mechanical leg with a glowing PYRELITE CORE AT THE KNEE as the brightest
thing in the image; a latched TOOL COMPARTMENT in that thigh with tool
handles sticking out; a hand drill hanging in her free hand; plain white
background.
```
