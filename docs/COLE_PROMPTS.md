# Cole Fairwind Vellusan — animation prompts (v4)

## How this works, and why it changed

The previous versions asked for one twelve-frame strip per clip. That is what
was wrecking the art. A twelve-frame strip came back with figures 207 pixels
tall. The same generator, asked for two or three frames at a time, came back
at 740 to 855 pixels. Four times the detail, for free.

So this version is built in batches of four frames, and it is built to be run
as ONE ChatGPT conversation per clip rather than one message per sheet.

1. Start a new chat. Attach `sprites/cole/cole_base.png`. Paste the SETUP
   PROMPT. It will answer READY.
2. Paste batch 1. You get an image of frames 1 to 4.
3. Paste batch 2, then batch 3, in the same chat.
4. Send me the images. Batch scale drift is normal and I correct it
   automatically, so do not re-roll for size.

You do not need to re-paste the setup between batches. You do need a fresh
chat, with the sprite attached again, for each new clip.

Nothing asks for a bookend any more. I build the loop back to his idle myself.

| clip | frames | batches |
|---|--:|--:|
| ATTACK | 12 | 3 |
| HIT | 12 | 3 |
| BLOCK | 12 | 3 |
| TAUNT | 12 | 3 |
| SPEC | 12 | 3 |
| SOUL | 16 | 4 |

---

## SETUP PROMPT — paste once per clip, with the sprite attached

```text
You are drawing animation frames for a sprite called Cole. The attached image
is his finished base sprite and it is the ONLY source of truth for his design.
Read it carefully before you draw anything.

WHO HE IS
A child, roughly ten years old, standing among adults. Big head, short limbs.
Dark skin, brown eyes, bright teal hair with a long ponytail down his back.
Black tactical gear covered in white-edged buckles and straps. Heavy black boots.
He is frightened most of the time and does everything anyway.

HIS BODY
- His RIGHT arm, on the VIEWER'S LEFT, is a prosthetic: heavy black gunmetal,
  a round ball shoulder joint, chunky upper arm and forearm plates, a solid
  mechanical hand. Thick and armoured. NOT thin, NOT skeletal, NOT a rod,
  NOT a cable, NOT segmented like a hose.
- That arm burns with TEAL flame. Bright teal, aquamarine, cyan-green, the same
  colour family as his hair. BANNED, in every frame, forever: orange, red,
  yellow, gold, amber, white-hot, embers, sparks that read as fire. If any
  frame has a warm-coloured flame, that image is wrong and must be redrawn.
- His LEFT arm, on the viewer's right, is a normal flesh arm with a bare hand.
- His RIGHT leg is a prosthetic from the knee down: black plates with teal
  glow lines running down the shin.

ARM LENGTH IS A HARD RULE
Measure his upper arm and forearm on the attached sprite. His arm is never
longer than that, in any pose, in any frame. If he cannot reach something, he
STEPS CLOSER. The arm never stretches, telescopes or extends.

SCALE LOCK
I am going to ask you for several images in a row, and they get assembled into
one animation. Every figure you draw in every image must be THE SAME SIZE as
every other. Use the attached sprite's head as your measuring stick: his head
is the same size in every frame of every image. Do not zoom in for dramatic
frames and do not zoom out for wide poses. If a pose needs more room, make the
image wider, never the character smaller.

HIS GEAR
He carries a long silver revolver and a matte black war-axe. In these animation
frames BOTH ARE PUT AWAY and neither is drawn, unless I specifically ask for
one. His metal hand is empty. Do not add weapons on your own.

HOW TO DELIVER EVERY IMAGE
- One horizontal row of exactly 4 frames, left to right, in equal cells.
- Fully transparent background. No white, no grey, no drawn checkerboard, no
  colour fill, no ground shadow, no glow behind him, no vignette.
- Draw BIG. Each figure at least 700 pixels tall.
- His feet sit on one single horizontal line across the row, unless a beat
  says otherwise.
- Nothing touches a cell edge. If a pose or effect would reach the edge, make
  every cell wider and keep him the same size. Never crop, never shrink him.
- No frame numbers, no labels, no borders, no cell outlines, no captions, and
  no readable letters, words or numbers anywhere in the image.
- Clean vector-weight ink with flat cel shading, identical to the attached
  sprite. It must NEVER read as pixel art, voxel art, 8-bit or 16-bit.

Do not draw anything yet. Reply with the single word READY and nothing else.
```

---

# ATTACK — 12 frames

*a straight punch with the metal arm*

### Batch 1 — frames 1 to 4

```text
Draw frames 1 to 4 of Cole's attack clip, as one row of 4 frames, following every rule from the setup.

THE FACE RULE for this whole clip: his eyebrows stay pushed UP and TOGETHER,
the worried shape, in every frame including the impact. He never looks angry,
never snarls, never bares his teeth, never smirks, never looks confident. He is
a frightened child throwing everything he has into one honest punch.

1. His exact idle pose from the base sprite. Arm down at his side, teal flame idling off it.
2. His head comes up and the worried look arrives. Eyebrows up and together, eyes wide. A short step forward on his flesh-side foot.
3. His weight drops onto his back leg. The metal fist pulls back to his ribs, elbow tight against his side. His flesh hand comes up open in front of his chest.
4. Deep coil. Hips turned away from the target, fist still at his ribs, shoulders hunched up near his ears, teal flame streaming backwards off the arm.
```

### Batch 2 — frames 5 to 8

```text
Now frames 5 to 8 of the same clip, same row of 4 format, same size as the last image.

5. The fist leaves. Elbow starting to extend, hips snapping back around, a teal flame trail forming behind the fist.
6. Mid-punch. The arm is half extended and his whole body is driving through behind it.
7. IMPACT. Full extension, and the arm is straight but NO LONGER than his own arm. A hard teal-white flash at the knuckles with a short radial burst of teal sparks. Back heel up, hips square, mouth open with effort. Still worried.
8. Follow-through. His own punch pushes his shoulder up and back, his head tips back slightly, his flesh hand flings out for balance.
```

### Batch 3 — frames 9 to 12

```text
Now frames 9 to 12 of the same clip, same row of 4 format, same size as the last image.

9. The arm snaps back. The elbow folds hard and the fist travels back towards his chest, with the teal flame streaking forwards off it, the opposite way to the punch.
10. The fist arrives tucked against his chest and he half-turns away. The flinch that comes after the fact.
11. He straightens out of it and looks down at his own metal fist.
12. Almost back to his idle pose, arm lowering, teal flame settling.
```

---

# HIT — 12 frames

*taking a hit*

### Batch 1 — frames 1 to 4

```text
Draw frames 1 to 4 of Cole's hit clip, as one row of 4 frames, following every rule from the setup.

This is a child taking a real hit. The back half is what matters: he gets most
of the way to the floor, and then his head comes up first.

1. His exact idle pose from the base sprite.
2. Impact. His whole body jackknifes, torso folding over, head snapping down, feet still planted. A short white impact flash on his side.
3. Deepest fold. Bent nearly double, flesh hand clutching his side, eyes shut hard, mouth open in a gasp.
4. Driven backwards. Both feet sliding, arms loose, head still down.
```

### Batch 2 — frames 5 to 8

```text
Now frames 5 to 8 of the same clip, same row of 4 format, same size as the last image.

5. His back foot catches while his body is still travelling, so he is stretched out. Back leg braced, torso trailing behind it.
6. Lowest point. Down on one knee, flesh hand flat on the ground, metal arm hanging. Head down. He looks like he might stay there.
7. THE TURN. His head comes up first and nothing else moves. Eyes open, looking straight ahead at whatever hit him.
8. The teal flame on the arm surges. He starts pushing off his ground hand.
```

### Batch 3 — frames 9 to 12

```text
Now frames 9 to 12 of the same clip, same row of 4 format, same size as the last image.

9. Rising. One knee off the ground, body still low.
10. Nearly up and unsteady. Shoulders uneven, weight still back.
11. Straightening. Chest out, breathing hard.
12. Almost back to his idle pose.
```

---

# BLOCK — 12 frames

*blocking with the metal arm*

### Batch 1 — frames 1 to 4

```text
Draw frames 1 to 4 of Cole's block clip, as one row of 4 frames, following every rule from the setup.

He has no guard training whatsoever. His block is to throw the metal arm across
his own face, turn away, and let the arm eat it. Worried the whole way through.

1. His exact idle pose from the base sprite.
2. Flinch. His head turns away from the incoming side, shoulders up.
3. The metal arm comes up fast and crosses in front of his face, forearm horizontal. His flesh hand grabs his own metal forearm to brace it.
4. Guard set. Side-on, head tucked behind the forearm, eyes shut, both hands on the one arm. Teal flame climbing.
```

### Batch 2 — frames 5 to 8

```text
Now frames 5 to 8 of the same clip, same row of 4 format, same size as the last image.

5. IMPACT. A hard teal-white flash where the hit meets the forearm, the flame blowing out bright, a short radial burst of teal sparks.
6. The hit drives through him. Both feet skidding back, but the guard holds and the arm stays up.
7. Heaviest push. Knees bent deep, back foot braced hard, the arm visibly shaking, two short jets of teal flame venting out from behind the forearm.
8. It stops. Full brace, completely still, arm still up, teal flame at its brightest.
```

### Batch 3 — frames 9 to 12

```text
Now frames 9 to 12 of the same clip, same row of 4 format, same size as the last image.

9. He lets the arm down a few inches. One eye opens behind it.
10. Guard breaking. The arm comes down, flesh hand releasing it, and he looks over the top of it.
11. The arm comes down to his side, shoulders dropping.
12. Almost back to his idle pose.
```

---

# TAUNT — 12 frames

*startled by his own success, and embarrassed about being pleased*

### Batch 1 — frames 1 to 4

```text
Draw frames 1 to 4 of Cole's taunt clip, as one row of 4 frames, following every rule from the setup.

IMPORTANT: this is NOT a gloat and NOT a swagger. Do not give him a confident
pose, a smirk, a finger point, crossed arms, or a raised weapon. The entire
point of this clip is that he is delighted and embarrassed about being
delighted.

1. His exact idle pose from the base sprite.
2. His eyebrows go up. His head lifts slightly. His mouth opens a little.
3. Full surprise. Eyes wide, both eyebrows high, mouth open. He is looking at what he just did.
4. He looks down at his own metal arm instead, as if it did it without him.
```

### Batch 2 — frames 5 to 8

```text
Now frames 5 to 8 of the same clip, same row of 4 format, same size as the last image.

5. Still looking at the arm, he opens and closes the metal hand once. The teal flame pulses.
6. His head snaps up and to one side, checking whether anybody saw that.
7. His head snaps to the other side. The same check.
8. His shoulders come down. He has stopped checking.
```

### Batch 3 — frames 9 to 12

```text
Now frames 9 to 12 of the same clip, same row of 4 format, same size as the last image.

9. The grin starts. Small, one-sided, and he is trying to stop it.
10. Full grin, eyes crinkled. Genuinely delighted and visibly trying to hide it.
11. He catches himself. The grin pulls in and his flesh hand comes up, palm out, in a small apologetic gesture.
12. The half-shrug. One shoulder up, flesh hand still out, head tilted.
```

---

# SPEC — 12 frames

*drawing a binding ring in the air*

### Batch 1 — frames 1 to 4

```text
Draw frames 1 to 4 of Cole's spec clip, as one row of 4 frames, following every rule from the setup.

He draws a slim dark stylus with a teal nib in his FLESH hand and draws ONE
CLOSED CIRCLE of teal light in the air, then sends it away.

THE RING IS ONE UNBROKEN CIRCLE. It is a plain ring of teal light, like a drawn
hoop. It has no writing on it, no symbols, no runes, no letters, no numbers, no
pattern. Just a circle. If anything inside or around it could be read as a
character, the image is wrong.

The metal arm hangs at his side for this whole clip and its teal flame stays
LOW and calm. The arm is not involved.

1. His exact idle pose from the base sprite.
2. He plants his back foot and squares up. His chin lifts.
3. His flesh hand goes to his chest and draws out a slim dark stylus.
4. The stylus is up at shoulder height in his flesh hand, and its teal nib lights to a single bright point.
```

### Batch 2 — frames 5 to 8

```text
Now frames 5 to 8 of the same clip, same row of 4 format, same size as the last image.

5. He begins the circle. The first half of a ring of teal light trails the moving nib in the air in front of him.
6. The ring is three quarters drawn, the nib coming back round towards where it started.
7. The circle closes. One clean unbroken ring of teal light hangs in the air in front of him.
8. He taps the centre of the ring with the nib and the whole ring flashes bright.
```

### Batch 3 — frames 9 to 12

```text
Now frames 9 to 12 of the same clip, same row of 4 format, same size as the last image.

9. He drops the stylus hand and pushes his open palm forward. The ring starts to travel away from him.
10. The ring is further off and smaller, still a clean circle, moving away.
11. The ring is small and faint and fades out completely before it gets anywhere near the cell edge.
12. Gone. He stands with his hand still out, breathing, the stylus lowering.
```

---

# SOUL — 16 frames

*FINAL LINE, with his sister behind him*

### Batch 1 — frames 1 to 4

```text
Draw frames 1 to 4 of Cole's soul clip, as one row of 4 frames, following every rule from the setup.

This is his biggest move. For four frames in the middle he stops being a
frightened kid, and then he is one again.

THE LINE IS ONE STRAIGHT HORIZONTAL STROKE OF TEAL LIGHT. A single clean bar
of light behind him, like a ruled underline. It has no writing on it, no
symbols, no runes, no letters, no numbers, no texture. One line. If anything
could be read as a character, the image is wrong.

THE SISTER is a slightly taller girl's silhouette drawn ONLY in soft
translucent teal-white light. No face, no features, no clothing detail, no hair
detail. A shape and a hand, nothing more. She is never solid or fully opaque.

The metal arm hangs at his side for this whole clip and its flame stays LOW.
The light in this clip comes from the line, not from him.

1. His exact idle pose from the base sprite.
2. His head drops. Both arms hang loose. He is gathering himself.
3. Everything goes still. The teal flame on the arm sinks almost to nothing.
4. A single point of teal light appears in the air beside his head.
```

### Batch 2 — frames 5 to 8

```text
Now frames 5 to 8 of the same clip, same row of 4 format, same size as the last image.

5. The point draws out sideways into one thin straight horizontal line of light behind him, at shoulder height.
6. The line extends past both his shoulders, perfectly straight, growing brighter.
7. The line is now wider than he is and burning bright. His hair and clothing lift from the light. His head is still down.
8. His head comes up. His eyes are solid light with no pupils. His mouth is opening.
```

### Batch 3 — frames 9 to 12

```text
Now frames 9 to 12 of the same clip, same row of 4 format, same size as the last image.

9. The sister's silhouette fades in behind him, translucent, one hand resting on his shoulder.
10. THE DECLARATION. Mouth wide open, both arms thrown out and down, the line flaring to near-white. Her hand is still on his shoulder.
11. Peak. The line is a full white-out. He is a dark silhouette against it with his arms out. She is a brighter shape behind him.
12. The line snaps in the middle and its two halves travel apart, fading out completely before they reach the cell edges.
```

### Batch 4 — frames 13 to 16

```text
Now frames 13 to 16 of the same clip, same row of 4 format, same size as the last image.

13. She fades. For this one frame only, her hand is still visible on his shoulder.
14. Gone. Cole drops, head down, both hands on his knees, shoulders heaving. His eyes are normal again.
15. He straightens slowly, one hand coming off his knee. Still breathing hard.
16. Almost back to his idle pose.
```
