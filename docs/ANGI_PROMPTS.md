# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | prior-state base | new chat | `angi_ORIGINAL_art.jpg` | **v2 ready** |
| 2 | ritualized base | **same chat as 1** | the red mecha image | **v2 ready** |
| 3 | prior-state idle | new chat | approved sprite 1 | after 1 lands |
| 4 | ritualized idle | new chat | approved sprite 2 | after 2 lands |
| 5 | transformation | new chat | sprites 1 + 2 | needs 3 and 4 to agree |
| 6 | crowned | same chat as 4 | ritualized idle sheet | variant of 4 |

Reference art lives in `sprites/angi/ref/`. Canon extraction, measured
palette and the design reasoning are in `docs/ANGI.md`.

Thread rule, learned the hard way on Maverick: **rejected output poisons a
thread** — the model drifts back toward its own last answer. Start a new chat
to redo something; stay in the thread only to continue from something good.

---

# PROMPT 1 v2 — prior state, base sprite

**New chat. Attach `sprites/angi/ref/angi_ORIGINAL_art.jpg` (and optionally the
filtered edit as a secondary).**

v1 is dead. It asked for a grin, described the rig as a generic melee weapon,
dropped the sheep traits and under-specified the cabling. All four came back
wrong, as they should have.

```
I am giving you reference art of a character called Angi. Study it closely.

YOUR TASK: redraw this character as a single clean full-body character sprite,
standing in a fighting stance on a plain white background.

I do NOT want a copy of the reference pose. In the reference she is sitting
down. I want the same character, same design, same hardware, redrawn standing
and ready to fight.

=== WHO SHE IS ===

A sheep god who became a gaming shut-in. Dark brown skin, green eyes. She
fights the way she plays: she holds a controller, and her machine does the
rest. Keep the sheep traits — they are not optional.

=== HER DESIGN — keep all of it ===

  - Dark brown skin, bright green eyes
  - SHEEP WOOL HAIR: thick cream-white wool in distinct rounded clumps, piled
    high and falling past her shoulders. Drawn as separate curled lobes with
    clean outlines, NOT as a soft formless cloud and NOT as ordinary curls.
  - TWO SMALL HORNS curling back from her head, grey, partly buried in the wool
  - A translucent visor pushed UP onto her forehead, violet and blue iridescent
    glass, with thin black cables running from it down past her jaw
  - One round glowing amber lens at her right temple
  - A heavy SHEEP WOOL COAT worn open — the same lobed wool as her hair, with a
    clear collar, clear lapels and a clear hem so the coat reads as a separate
    garment and not as more hair
  - A black bodysuit and black shorts underneath, with a belt
  - Neon green padded wraps on her thighs and shins
  - Cream bandage wrapping down her lower legs, with small printed text on it

IMPORTANT: her hair and her coat are the same material but must NOT merge into
one shape. Draw a visible boundary between them. In a previous attempt they
blended into a single enormous fluffy mass and the figure was lost inside it.
The wool should take up roughly a third of the image, not two thirds.

=== COLOURS — use these exactly ===

  neon lime        #B4DC28   the rig frame, her leg wraps. Bright and saturated.
  wool cream       #E3D6C2   hair and coat, shadowed at #C8B4A0
  dark skin        #8C6B55   deeper shadow at #78503C
  black            #141414   bodysuit, cables, rig chassis
  visor glass      #C9A6FF   violet and blue iridescence
  amber lens       #E8B13A   glowing

=== THE RAM-SPAWNER — it is a gaming rig, NOT a gun ===

This is the part most likely to go wrong. It is not a weapon, not a cannon and
not a rifle. It is her gaming setup, built into a frame, and it is roughly as
tall as she is. Looking at the reference you can see it is assembled from:

  - a GIANT SMARTPHONE forming the main black body, with its triple camera
    array and flash clearly visible on the back
  - a NINTENDO SWITCH docked into one side, with neon green and pink controllers
    attached to it
  - GREY AND SILVER PC HEATSINK PANELS, angular and finned
  - a GAMES CONSOLE at the base
  - a NEON LIME ROLL-CAGE FRAME over the top with a hooked loop and white stripe
    markings
  - a stylus and smaller devices tucked into the frame

Draw it standing upright on the ground just behind her and slightly to one
side, taking its own weight. She is not holding it and not carrying it.

=== THE CABLES — there must be far more than you think ===

The previous attempt had almost none. Cables are a main feature of this design,
not a detail:

  - THICK black cables looping off the top of the rig and hanging in long slack
    curves
  - cables running down both sides of the chassis and pooling in coils on the
    floor around her feet
  - a bundle running from the rig up to the visor on her forehead
  - a cable running from the rig to the controller in her hands
  - a few neon lime cables mixed in among the black ones

Draw them as real objects with weight and slack, hanging and curling, not as
thin straight lines.

=== HER POSE — fighting stance, holding a controller ===

She stands in a low fighting-game ready stance:

  - Weight on her back foot, front foot light and turned out
  - Knees bent, hips low, settled and springy
  - BOTH HANDS holding a NEON LIME GAME CONTROLLER up at chest height, thumbs
    on the sticks
  - Elbows in close to her body
  - Shoulders slightly hunched forward over the controller
  - Chin down, looking up and out at the viewer

The joke is that she is in a serious fighting stance while holding a game
controller, and the machine behind her is what actually fights. Both halves
need to read.

Do NOT draw her standing straight with her arms at her sides.
Do NOT draw her in a T-pose.
Do NOT draw her sitting, crouched, floating or flying.
Do NOT put the rig in her hands.

=== HER FACE — she is NOT smiling ===

This is the single most important thing to get right, and the previous attempt
got it wrong by drawing a grin.

Her teeth are GRITTED. Build the expression from these parts:

  - Lips parted, pulled back horizontally
  - Upper and lower teeth PRESSED TOGETHER, touching along their whole length.
    The mouth is not open. You should see a thin closed line of teeth.
  - The jaw muscle tight and visible at the hinge
  - Brows drawn DOWN and IN toward each other, a crease between them
  - Eyes narrowed and fixed hard on something in front of her

She is straining to hold something in. This is the face of someone two seconds
from losing their temper and refusing to.

  X Do NOT draw a grin.
  X Do NOT draw a smile of any kind.
  X Do NOT let the mouth corners turn upward.
  X Do NOT draw an open shouting mouth.

=== PROPORTION ===

Tall adult woman, roughly six and a half heads, long-limbed and athletic.

=== RENDERING ===

Flat cel shading with clean black line art, hard-edged shadow shapes. No soft
airbrushing, no painterly blending, no texture noise. The only things that glow
are the amber lens and the screens on the rig.

Keep the number of distinct colours low — this is a flat-shaded game sprite.

=== BACKGROUND ===

Plain flat WHITE, completely empty. No pink, no magenta, no background panels,
no Japanese or Chinese text, no title cards, no logos, no UI frames, no second
view. One figure and her rig on white, nothing else.

=== CHECK BEFORE YOU FINISH ===

  1. Are her teeth gritted and pressed together, with NO smile at all?
  2. Does the rig read as a phone, a Switch, PC parts and a console — not a gun?
  3. Is she holding a controller in both hands, with the rig standing separately?
  4. Are there thick cables looping, hanging and pooling on the floor?
  5. Does her coat read as a separate garment from her hair, with a visible
     boundary, collar and hem?
  6. Are the two horns visible in the wool?
  7. Is the lime a bright saturated neon #B4DC28, not a dull yellow-green?
  8. Is she in a bent-kneed fighting stance, not standing straight or T-posed?
  9. Is the background plain white and completely empty?
```

---

# PROMPT 2 v2 — ritualized, base sprite

**Same chat as prompt 1. Attach `sprites/angi/ref/ritual_form_reference_RED.jpg`**

Revised because the rig turned out to be gaming hardware. The ritualized armour
is that hardware worn, which is a far better image than generic mech plating.

```
Now I need her RITUALIZED form — what she turns into.

The image I am attaching now is the SHAPE I want: a tall armoured angel-machine
with a sealed helmet, long curved blade-claws, trailing antennae, and glowing
sigils on the chest and shoulder.

THAT IMAGE IS THE WRONG COLOUR. It is red. I need it in Angi's colours, drawn
in the same style as the sprite you just made.

=== WHAT THIS TRANSFORMATION ACTUALLY IS ===

She MERGES WITH HER RIG. The RAM-SPAWNER comes apart and rebuilds itself around
her body as armour. The gaming hardware becomes the armour, and it must still
be recognisable as gaming hardware:

  - The GIANT SMARTPHONE becomes her chest plate — worn as a breastplate, its
    camera array still visible on it, its screen edge-lit
  - The PC HEATSINK PANELS become her shoulder plates and shin guards, fins and
    all
  - The SWITCH and its controllers become the armour at her forearms
  - The CONSOLE at the rig's base becomes her backpack unit
  - The LIME ROLL-CAGE splits and becomes the long curved blade-claws on her
    hands and the trailing antennae above her head
  - The CABLES now run between the armour plates, out of the backpack and
    trailing behind her on the ground — more of them than before, not fewer

Someone looking at this should be able to say "that used to be her setup."
She is not holding the rig any more. She is wearing it.

=== THE RECOLOUR — use these exact colours ===

  Every glowing red sigil       -> GOLD #E8B13A, lit from within, with a warm
  (chest star, shoulder mark,      bloom spilling onto the armour around it
  helmet face mark)

  Every red armour accent       -> NEON LIME #B4DC28, flat painted plate colour,
                                   not glowing

  The dark armour mass          -> BLACK #141414, unchanged

  The blade-claws               -> black at the base, grading to LIME #B4DC28
                                   along the length, GOLD #E8B13A edge-line

  The trailing antennae         -> black, with thin GOLD #E8B13A light running
                                   along them like current in a wire

There must be NO RED anywhere in the final image.

=== WHAT PROVES IT IS STILL HER ===

Three things survive, and they are the only reason this reads as Angi:

1. HER WOOL. The same cream-white lobed sheep wool, erupting out from under and
   around the back of the helmet in a thick mane. Not contained.

2. HER HORNS. The two small grey horns, now grown larger and pushing out
   through the helmet itself, cracking it where they come through.

3. HER COAT. A collar of the same lobed wool across the shoulders and upper
   chest — what is left of the coat after the armour grew up through it.

Everything else human is gone. No visible skin. No face. The helmet is sealed.

=== THE HALO — the single most important element ===

Above and slightly behind her head floats a halo, and it is INVERTED:

  - A ring of hard-edged gold #E8B13A light, not a soft blur
  - Tipped over at a broken angle, pointing DOWNWARD, as if it fell and stopped
    halfway
  - Cracked on one side, the broken piece drifting slightly out of line
  - A few gold motes falling from the break

=== THE POSE ===

Standing, facing slightly to the viewer's right, feet planted wide and firmly on
the ground. Shoulders squared and low. One claw-hand hanging open at her side,
the other raised slightly with the blades half-curled.

Same height, same footing and same camera distance as the previous sprite, so
the two images can be laid over each other.

Her hands are empty. The controller is gone — she does not need it any more,
and that is the point.

Do NOT draw her in a T-pose. Do NOT draw her flying.

=== RENDERING AND BACKGROUND ===

Same flat cel shading, clean black line art and low colour count as the previous
sprite. Plain flat WHITE background, completely empty — no warning panels, no UI
frames, no text, no second view, no colour swatches. One figure on white.

=== CHECK BEFORE YOU FINISH ===

  1. Is there any red left? There must be none.
  2. Can you tell the armour used to be a phone, a console and PC parts?
  3. Are the sigils gold and glowing, the armour accents neon lime and flat?
  4. Is her lobed sheep wool spilling out around the helmet?
  5. Are the horns pushing through and cracking the helmet?
  6. Is the halo gold, tipped downward, and broken?
  7. Are there plenty of cables running between the plates and trailing behind?
  8. Is she the same height and camera distance as the previous sprite?
  9. Is the background plain white and completely empty?
```

---

# PROMPTS 3-6 — not written yet, on purpose

They are written **against the art that actually comes back**, not against
what it is hoped to look like. Generating sixteen idle frames from a base
with the wrong visor just produces sixteen frames of that mistake — which is
most of what went wrong across Maverick's five takes.

What is already decided about each:

**3 — prior-state idle.** A fighting-game idle: a small continuous bounce,
weight shifting between the feet, guard hand floating. Her coat and hair must
**lag** behind the bounce. Cole's ponytail measured r = +0.72 at three frames
behind versus +0.44 in sync, and her coat and hair are far heavier than his,
so they should lag harder.

**4 — ritualized idle.** Deliberately NOT a bounce. Something that heavy and
that wrong should be nearly still, with the motion living in the arcs, the
antennae and the broken halo drifting. Stillness reads as more dangerous, and
it stops the two idles looking like one animation in two costumes.

**5 — transformation.** The weapon comes apart and rebuilds around her. Gated
on 3 and 4 agreeing on height, footing and camera. Note: `transform` is not a
role the sprite feed knows, so it packs fine but needs wiring before it plays.

**6 — crowned.** Built the way Evie's was — her ritualized form plus an
escalation, not a new design. The bestiary already names it: **Antenna-Crowned
Cantor**.
