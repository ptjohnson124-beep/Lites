# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | half-ritualized base | — | — | **DONE (take 6)** |
| 2 | ritualized base | new chat | accepted base + red mecha + weapon crop | **ready** |
| 3 | half-ritualized idle | 3A new chat, 3B same chat | `ACCEPTED_half_ritual_base.png` | **ready** |
| 4 | ritualized idle | new chat | approved ritualized base | after 2 lands |
| 5 | transformation | new chat | sprites 1 + 2 | needs 3 and 4 to agree |
| 6 | crowned | same chat as 4 | ritualized idle sheet | variant of 4 |

Reference art lives in `sprites/angi/ref/`. Canon extraction, measured
palette and the design reasoning are in `docs/ANGI.md`.

Thread rule, learned the hard way on Maverick: **rejected output poisons a
thread** — the model drifts back toward its own last answer. Start a new chat
to redo something; stay in the thread only to continue from something good.

---

# PROMPT 1 — DONE (take 6 accepted)

`sprites/angi/ref/ACCEPTED_half_ritual_base.png`

Landed on the tenth prompt version / sixth generation. What finally worked:
three reference images (her art, the cast sheet, a **crop of the weapon**)
and a 50-line prompt, after v8 and v9 ran past 150 lines and churned.

**It fails 6 of my 9 acceptance tests and is obviously correct.** Those
targets were fitted to six cast sprites and then treated as laws. The one
that was real is **edge density**, which predicted every mush failure and
which the accepted sprite passes at **16.83 — better than Maverick's 19.2**.

| test | accepted | verdict |
|---|--:|---|
| edge density @90 | **16.83** | keep this test |
| saturation / contrast | 22.7% / 56.3 | keep, loose |
| aspect, flatness, median lum, dark %, symmetry | all "fail" | **drop — over-fitted** |

Symmetry is the clearest bad metric: it scores 0.82, the worst of any take,
on the sprite that reads most clearly as one-sided. It compares bounding-box
halves, which is not what lopsided means to an eye.

---

# PROMPT 3 — her idle (16 frames, two 2×4 sheets)

**Run 1: new chat, attach `ACCEPTED_half_ritual_base.png`. Run 2: same chat.**

Pipeline facts this has to satisfy, from Maverick's build:

- 16 frames as **two 2×4 sheets**, 8 per sheet. A single 4×4 costs 2.4× the
  figure area and the face with it.
- The joins are frames **8→9** (sheet join) and **16→1** (loop). Both must be
  neighbouring moments. Sheet 2's frame 9 is drawn as a **redraw of frame 8**.
- **Lag sells weight.** Cole's ponytail measured r = +0.72 at three frames
  behind versus +0.44 in sync. Her wool and coat are far heavier.
- **Interior motion is free.** The acceptance metric only penalises
  silhouette change, so lightning, screens and glitch can move as much as
  they like. Silhouette step wants a median of 25–45 and a CoV under 0.35.
- Adjectives of restraint produce nothing. **Per-frame state tables work.**

## PROMPT 3A — frames 1 to 8

```
I am giving you a character sprite. Draw an 8-frame idle animation of this
exact character, as a single image: 2 rows of 4 frames, read left to right,
top row first.

Same character, same design, same colours, same rendering, same size in every
frame. Plain white background. Each frame shows her full body with the same
camera and the same floor line.

She is floating, so the animation is a slow drift up and down, with
everything that hangs on her lagging behind.

=== THE MOTION TABLE — follow it frame by frame ===

FRAME | HEIGHT | WOOL & COAT   | CABLES      | GOLD ARCS        | GLITCH
  1   |   0    | hangs lowest  | still       | 2 arcs, dim      | 11 blocks, close
  2   |   1    | still lowest  | start right | 3 arcs, brighter | 12 blocks
  3   |   2    | starting up   | drifting R  | 2 arcs, new paths| 12, drifting up
  4   |   4    | rising, 2 beh | right-most  | 5 arcs, brightest| 13, spread wider
  5   |   5    | still rising  | easing back | 3 arcs           | 12
  6   |   6    | nearly up     | centre      | 4 arcs, bright   | 13, highest
  7   |   7    | at full lift  | drift left  | 2 arcs, dim      | 12, thinning
  8   |   7    | lagging up    | left-most   | 3 arcs           | 11, close again

HEIGHT is how far off the ground she hangs, 0 is lowest and 7 is highest.
Move her whole body up by that amount. The change between neighbouring
frames must be small and smooth.

WOOL & COAT lag about three frames behind her body. When she rises, her wool
and coat hang lower for a beat before following; the hem trails. They must
never move in the same frame as her body.

CABLES sway slowly side to side, one full pass across these 8 frames. Each
cable keeps its deep sag.

GOLD ARCS are completely redrawn every frame. Different branches, different
positions, different count as listed. They never repeat.

GLITCH BLOCKS drift upward and outward a little each frame, with one or two
new ones detaching from her shoulders. Each is a piece of her own colours.

=== WHAT MUST NOT CHANGE ===

  - her pose, stance, the angle of her head and the position of her arms
  - the machine parts and where they hang on her
  - her face and expression — teeth gritted in every frame
  - the shape of the cable wing
  - her size, and the camera distance

This is an IDLE. She is hanging in the air, straining, not acting. Nothing
swings, nothing steps, nothing turns.

=== FRAME 1 AND FRAME 8 ===

Frame 8 runs on into a second sheet that continues this animation, and the
whole thing loops back to frame 1. Frame 1 is her lowest point and frame 8
her highest, and both are moments of pause — make them the calmest frames,
with the least motion in them.

Output: one image, 2 rows of 4, same scale and floor line in every frame,
plain white background.
```

## PROMPT 3B — frames 9 to 16

**Same chat, straight after 3A.**

```
Now the second half of the same animation: frames 9 to 16, same format,
2 rows of 4 on one image.

FRAME 9 IS A REDRAW OF FRAME 8 from the sheet you just made. Same height,
same wool position, same cable position. Copy it, then carry on. The two
sheets are joined at that frame and it must not jump.

=== THE MOTION TABLE ===

FRAME | HEIGHT | WOOL & COAT    | CABLES      | GOLD ARCS        | GLITCH
  9   |   7    | lagging up     | left-most   | 3 arcs           | 11, close
 10   |   7    | at full lift   | easing back | 5 arcs, brightest| 12, spread
 11   |   6    | starting down  | centre      | 2 arcs, dim      | 13, highest
 12   |   5    | still high     | drift right | 4 arcs           | 12
 13   |   4    | falling, 2 beh | right-most  | 3 arcs, new paths| 12, thinning
 14   |   2    | falling        | easing back | 5 arcs, bright   | 11
 15   |   1    | nearly down    | centre      | 2 arcs, dim      | 11, close
 16   |   0    | hangs lowest   | still       | 3 arcs           | 11, closest

Same rules as before. Wool and coat lag three frames behind her body — on the
way down they stay high for a beat, then drop. Gold arcs fully redrawn every
frame. Glitch blocks settle back in toward her as she descends.

=== THE LOOP ===

Frame 16 runs straight back into frame 1 of the first sheet. In both she is
at her lowest point, her wool is at its lowest, and the cables are still.
They should look like neighbouring frames, not like a cut.

=== WHAT MUST NOT CHANGE ===

Her pose, head angle, arm positions, machine parts, face, gritted teeth,
cable wing shape, size and camera distance — all identical to the first
sheet.

Output: one image, 2 rows of 4, same scale and floor line as the first
sheet, plain white background.
```

---

# PROMPT 2 — fully ritualized (the Cantor)

**New chat. Attach all three:**

| | file |
|---|---|
| IMAGE A | `sprites/angi/ref/ACCEPTED_half_ritual_base.png` — her, and the exact style to match |
| IMAGE B | `sprites/angi/ref/ritual_form_reference_RED.jpg` — the shape, in the wrong colour |
| IMAGE C | `sprites/angi/ref/WEAPON_REFERENCE.png` — the hardware the armour is made of |

Built on what finally worked for her base: **three references, a short
prompt, and show rather than describe.** IMAGE A is the style anchor — its
grade, linework and staging were accepted, so the prompt points at it instead
of re-specifying any of that.

### The design logic

| | half ritualized (done) | fully ritualized |
|---|---|---|
| wings | **one** cable wing | **two** — the second has grown in |
| silhouette | lopsided | **symmetrical** |
| glitch | breaking apart, blocks drifting | **none** — the tearing finished |
| halo | — | **complete, inverted, hanging downward** |
| her body | visible | gone; sealed armour |
| the machine | hanging around her on cables | **worn** |

Symmetry was the tell that the first sprite was wrong. Here it is the tell
that the transformation is *complete*, which is why the rule inverts.

Canon this has to hit, from `docs/ANGI.md`: her ritualized form is a
**Cantor**, mask colour **`#e8b13a`**, mask line *"UNDOCUMENTED. UNCONTAINED.
UNMAKE."* Her `downQuote` is **"(halo inverts)"**.

```
Draw a full-body game sprite, on a plain white background, of what the
character in IMAGE A transforms into.

IMAGE A is Angi. Match her RENDERING, COLOUR GRADE, LINEWORK, STAGING and
SIZE exactly — same flat eye-level camera, same cel shading, same dark muted
palette. This must look like the same artist drew both.

IMAGE B is the SHAPE of the transformed form: a tall armoured angel-machine
with a sealed helmet, long curved blade-claws and trailing antennae.
IMAGE B IS THE WRONG COLOUR — it is red, and there must be NO RED in your
drawing.

IMAGE C is her machine. The armour is BUILT FROM IT.

RULES:

1. THE RECOLOUR
     every glowing red sigil  ->  GOLD #E8B13A, lit from within
     every red armour accent  ->  NEON LIME #B4DC28, flat, not glowing
     the dark armour mass     ->  BLACK #141414
     the blade-claws          ->  black at the base, lime along the length,
                                  a gold edge-line
   No red anywhere.

2. THE ARMOUR IS HER MACHINE, WORN. Use the pieces in IMAGE C: the black
   phone slab with its triple camera array becomes her chest plate, its
   screen edge-lit. The grey finned heatsink becomes her shoulder plates.
   The lime hook-frame splits into the blade-claws and the antennae. Someone
   should be able to say "that used to be her rig."

3. BOTH WINGS NOW. In IMAGE A she has one wing of cables on one side. Here
   she has TWO, one from each shoulder blade, matched and symmetrical. Thick
   black cables fanning up and then falling, heavy. The second wing growing
   in is what says the transformation finished.

4. NO GLITCH. IMAGE A is mid-transformation and breaking into blocks. That
   is over. She is whole again, as something else. No fragments, no
   displaced slices, no torn edges.

5. THE HALO. Above and behind her head, a ring of hard-edged gold #E8B13A
   light, INVERTED — tipped over and pointing downward. Complete and unbroken
   now, not cracked. This is the single most important element.

6. WHAT PROVES IT IS STILL HER — three things survive:
     - her cream sheep wool, erupting from under and around the helmet
     - her two grey horns, grown larger, pushing out THROUGH the helmet and
       cracking it where they come through
     - a collar of the same wool across her shoulders, what is left of her
       coat after the armour grew up through it
   Everything else human is gone. No skin, no face, sealed helmet.

7. POSE AND STAGING. Floating, feet off the ground, toes down, a dark shadow
   below her — same as IMAGE A. Straight on, eye level, flat camera. Arms
   loose at her sides, claws open. Same height in frame and same camera
   distance as IMAGE A so the two images can be laid over each other.

8. GOLD CURRENT. Five or six thick branching arcs of #E8B13A crawling over
   the armour and jumping between the antennae. The brightest things in the
   picture.

9. COLOUR. Dark, muted and worn, exactly like IMAGE A. Only the lime accents,
   the gold sigils, the gold current and the halo are vivid.

10. RENDERING. Clean cel shading, light from the upper left, hard-edged
    shadow shapes, structural detail — panel lines, seams, scuffs on the
    plating. Not texture, not speckle.

11. Background plain flat WHITE, completely empty.

CHECK: no red anywhere; armour recognisably built from IMAGE C; TWO wings;
no glitch fragments; inverted gold halo, complete; wool and horns breaking
through the helmet; floating with a shadow; same size, camera and grade as
IMAGE A.
```

---

# PROMPT 4 — ritualized idle

Written once the ritualized base is accepted, on the same two-sheet pattern
as her half-ritualized idle (`tools/angi_idle_build.py`).

One decision already made: **this idle does not bounce.** Something that
heavy and that finished should be nearly still, with the motion living in
the gold current, the antennae and the halo drifting. Stillness reads as more
dangerous than movement, and it stops the two idles looking like one
animation in two costumes.

Her half-ritualized idle runs a float of 34 px over 16 frames. This one
should run **well under half that**, with the silhouette near the bottom of
the cast band rather than mid-band, and the interior motion carrying it.

---

# PROMPT 5 — the transformation clip

Gated on both idles existing. `transform` is not a role the sprite feed
knows, so it packs fine but needs wiring before it will play.

Her canon: she **merges with her machine** — the RAM-SPAWNER comes apart and
rebuilds around her as the armour. So the clip is the pieces in IMAGE C
leaving their cables and closing onto her body, the second wing unfurling,
the glitch fragments flying back in, and the halo completing and inverting.

---

# PROMPT 6 — crowned

Built the way Evie's crowned was: her ritualized form plus an escalation,
not a new design. The bestiary already names it — **Antenna-Crowned Cantor**
— so the crown is the antennae.
