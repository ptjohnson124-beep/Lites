# Angi — generation prompts

Run order matters. Prior state is drawn **first** because her ritualized
armour IS her weapon unfolded, so the weapon has to exist and be legible
before it can come apart.

| # | prompt | run in | attach | status |
|---|---|---|---|---|
| 1 | prior-state base | new chat | her prior-state art | **ready** |
| 2 | ritualized base | **same chat as 1** | the red mecha image | **ready** |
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

# PROMPT 1 — prior state, base sprite

**New chat. Attach: `sprites/angi/ref/angi_prior_state.png`**

```
I am giving you one reference image of a character called Angi.

YOUR TASK: redraw this exact character as a single clean full-body character
sprite, standing on a plain white background, in a fighting stance.

This is reference art, not a sprite. I need the same character, same design,
same colours, redrawn as a usable game sprite.

=== KEEP HER DESIGN EXACTLY ===

  - Dark brown skin
  - Voluminous cream-white curly hair, thick and wild, past her shoulders
  - A headset visor across her eyes with a violet iridescent sheen on the glass
    and one round glowing amber lens over her right eye
  - Thin black cables trailing from the headset down past her jaw
  - A huge, thick cream-coloured fur coat worn open, collar swallowing her neck
  - A black bodysuit underneath, with a belted waist
  - Lime-green armoured braces on her thighs and shins
  - White bandage wrapping on her lower legs
  - Gold electrical arcs crackling off her body, thin and branching

=== USE THESE EXACT COLOURS ===

  lime green armour    #A0B43C   flat painted plate colour
  gold arcs            #C8C850   bright, glowing, thin and branching
  cream fur and hair   #E3D6C2   with shadow at #C8B4A0
  dark skin            #8C6B55   with deeper shadow at #78503C
  black bodysuit       #141414
  visor sheen          #C9A6FF   violet iridescence on the glass only

=== HER WEAPON — draw it carefully, it matters later ===

She carries the RAM-SPAWNER: a massive lime-green and black mechanical weapon,
roughly as tall as she is. It is NOT a rifle — it is a melee striking weapon
built on a heavy rectangular frame, with an open hooked head at the top, thick
armour panels down its length in lime green #A0B43C over black #141414, exposed
mechanical segments, white stripe markings, and heavy cables running off it.

She holds it in her right hand, planted head-down on the ground beside her like
a heavy club resting between rounds. The whole weapon must be fully visible in
the image, not cropped.

Draw its panels and segments clearly and readably. This weapon gets taken apart
in a later image, so its construction needs to be legible.

=== HER POSE — a fighting game stance ===

She stands in a loose fighting-game ready stance, side-on to the viewer's right:

  - Weight on her back foot, front foot light and turned out
  - Knees bent, hips low, settled and springy
  - Free left hand raised in a loose open guard near her chin
  - Right hand down on the weapon's grip
  - Chin slightly tucked, looking out at the viewer over her guard
  - Fur coat hanging open and heavy, swinging a little with the stance

She is grinning — teeth showing, cocky and delighted, like someone who is
enjoying this and holding back on purpose.

Do NOT draw her standing straight with her arms at her sides.
Do NOT draw her in a T-pose.
Do NOT draw her floating, flying or crouched on the ground.

=== PROPORTION ===

Tall adult woman, roughly six and a half heads, long-limbed and athletic.

=== RENDERING ===

Flat cel shading with clean black line art. Hard-edged shadow shapes. No soft
airbrushing, no painterly blending, no texture noise. The only things that glow
are the gold arcs and the amber lens.

Keep the number of distinct colours low — this is a flat-shaded game sprite.

=== BACKGROUND ===

Plain flat WHITE, completely empty. No magenta, no background texture, no
glitch pixels, no scattered fragments, no text, no logos, no UI panels, no
second view. One figure and her weapon on white, nothing else.

=== CHECK BEFORE YOU FINISH ===

  1. Is the background plain white and completely empty?
  2. Is she in a bent-kneed fighting stance, not standing straight or T-posed?
  3. Is the whole weapon visible, uncropped, with readable panel construction?
  4. Is her hair cream-white, voluminous and curly?
  5. Is the fur coat thick, open, and cream?
  6. Is the visor on with one glowing amber lens?
  7. Are the gold arcs thin, branching and glowing?
  8. Is she grinning?
```

---

# PROMPT 2 — ritualized, base sprite

**Same chat as prompt 1. Attach: `sprites/angi/ref/ritual_form_reference_RED.jpg`**

```
Now I need her RITUALIZED form — what she turns into.

The image I am attaching now is the SHAPE I want: a tall armoured mecha-angel
with a sealed helmet, long curved blade-claws, trailing antennae, and glowing
sigils on the chest and shoulder.

THAT IMAGE IS THE WRONG COLOUR. It is red. I need it in Angi's colours, drawn
in the same style as the sprite you just made.

=== WHAT THIS TRANSFORMATION ACTUALLY IS ===

She MERGES WITH HER WEAPON. The RAM-SPAWNER comes apart and rebuilds itself
around her body as armour.

So this armour is not generic mech plating. It is her weapon, unfolded:

  - The weapon's lime-green panels become her shoulder plates and chest plate —
    the same panels, the same white stripe markings, now worn
  - The weapon's long black frame becomes her spine and back structure
  - The weapon's hooked head splits and becomes the long curved blade-claws on
    her hands
  - The weapon's exposed mechanical segments show at her joints — elbows, knees,
    waist — still reading as machinery that was recently a weapon
  - The heavy cables that hung off the weapon now run between the armour plates
    and out behind her

Someone looking at this should be able to tell it used to be the weapon from the
previous image. She is not holding the weapon any more. She is wearing it.

=== THE RECOLOUR — use these exact colours ===

  Every glowing red sigil       -> GOLD #E8B13A, lit from within, with a warm
  (chest star, shoulder mark,      bloom spilling onto the armour around it
  helmet face mark)

  Every red armour accent       -> LIME GREEN #A0B43C, flat painted plate
                                   colour, not glowing

  The dark armour mass          -> BLACK #141414, unchanged

  The blade-claws               -> black at the base, grading to LIME #A0B43C
                                   along the length, GOLD #E8B13A edge-line

  The trailing antennae         -> black, with thin GOLD #E8B13A light running
                                   along them like current in a wire

There must be NO RED anywhere in the final image.

=== WHAT PROVES IT IS STILL HER ===

Three things survive, and they are the only reason this reads as Angi:

1. HER HAIR. The same cream-white #E3D6C2 curls, erupting out from under and
   around the back of the helmet in a thick mane. Not contained.

2. HER FUR. A collar of the same cream fur across the shoulders and upper chest
   of the armour — it should look like what is left of her coat after the armour
   grew up through it.

3. HER ARCS. The gold arcs from the previous image, now far stronger. They crawl
   across the plating, jump between the antennae, and trail off the claw tips.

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

Do NOT draw her in a T-pose. Do NOT draw her flying.

=== RENDERING AND BACKGROUND ===

Same flat cel shading, clean black line art and low colour count as the previous
sprite. Plain flat WHITE background, completely empty — no warning panels, no UI
frames, no text, no second view, no colour swatches. One figure on white.

=== CHECK BEFORE YOU FINISH ===

  1. Is there any red left? There must be none.
  2. Can you tell the armour used to be the weapon from the previous image?
  3. Are the sigils gold and glowing, the armour accents lime and flat?
  4. Is her cream-white hair spilling out around the helmet?
  5. Is there a cream fur collar at her shoulders?
  6. Is the halo gold, tipped downward, and broken?
  7. Are gold arcs crawling over the plating and off the claw tips?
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
