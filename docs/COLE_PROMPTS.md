# Cole Fairwind Vellusan — animation prompts (v2)

Six clips: attack, hit, block, taunt, spec, soul.

Attach `sprites/cole/cole_base.png` to every one. Generate one at a time.
Paste the SHARED BLOCK first, then the clip's own section underneath it.

## What v1 got wrong

- Said his flame was orange fire. It is TEAL. The generator split the
  difference and changed colour mid-clip.
- Described the arm as "plates with glowing seams". It is a thick armoured
  prosthetic. It got rebuilt as a thin rod and stretched to double length.
- Never mentioned the revolver, so the gun was fused onto the arm.
- Never mentioned the leg prosthetic or the holstered second pistol.
- Asked for a flaming swing. It should be a real punch.

The mechanical gates all passed in v1 (transparent, 12 frames, feet locked to
1px, true bookend) so they are unchanged here apart from a resolution floor.

Target frame counts:

| clip   | frames | target total |
|--------|-------:|-------------:|
| attack |     12 |      1760 ms |
| hit    |     12 |      1400 ms |
| block  |     12 |      1700 ms |
| taunt  |     14 |      2700 ms |
| spec   |     16 |      2300 ms |
| soul   |     16 |      2600 ms |

---

## SHARED BLOCK — paste this first, every time

Attached is Cole's finished base sprite. It is the only source of truth for his
design. Match it exactly: same face, same hair, same clothing, same colours,
same line weight, same flat cel shading, same child body proportions, same
height, same direction he is facing. Do not redesign him. Do not age him up.
Do not make him taller. Do not restyle him. Do not mirror or flip him.

He is a CHILD among adults. Keep the head large relative to the body and the
limbs short, exactly as the attached sprite has them.

READ HIS DESIGN OFF THE ATTACHED SPRITE. These five things are the ones that
get broken, so they are spelled out:

1. THE FLAME IS TEAL. His prosthetic arm burns with a bright teal / aquamarine
   / cyan-green flame, the same colour family as his hair. It is NOT fire and
   NOT heat. BANNED COLOURS for the flame, anywhere, in any frame: orange, red,
   yellow, gold, amber, white-hot, ember. If any frame shows an orange or
   yellow flame the sheet has failed. Teal only, start to finish.

2. THE ARM IS THICK AND ARMOURED. His right arm (on the viewer's left) is a
   heavy black-gunmetal prosthetic: a round ball shoulder joint, chunky upper
   arm and forearm plates, a solid mechanical hand. It is NOT thin, NOT
   skeletal, NOT a rod, NOT segmented like a cable. Copy its silhouette from
   the attached sprite.

3. THE ARM IS A CHILD'S ARM LENGTH. Look at the attached sprite and measure his
   upper arm and his forearm. The prosthetic is never longer than that in any
   frame. If his fist cannot reach, he STEPS CLOSER. He does not stretch, and
   the arm never telescopes or extends.

4. THE REVOLVER IS A SEPARATE OBJECT HE IS HOLDING. The long silver revolver is
   gripped in the metal hand, barrel pointing down. It is NOT part of the arm,
   NOT built into it, NOT fused to the wrist, and the arm does NOT turn into a
   gun barrel. He can rotate his wrist and he can close his fist around the
   grip, but the revolver is always a distinct silver object held in a hand.

5. HIS OTHER EQUIPMENT STAYS. His left arm is a normal flesh arm with a bare
   hand. A second dark pistol with a teal-glowing insert sits holstered on his
   right hip. His right leg is also a prosthetic from the knee down, black
   plates with teal glow lines. All three appear in every frame they would be
   visible in.

HARD GATES. If any one of these is true the sheet has failed and must be
redrawn:
- The frames are not all exactly the same width and height.
- Each frame is less than 400 pixels tall. Draw it big.
- The background is not fully transparent. No white, no grey, no drawn-in
  checkerboard, no colour fill, no ground shadow, no vignette.
- Any frame's art touches, overlaps or is cut off by the edge of its own cell.
- He changes size, design, colour or facing between frames.
- The flame is any colour other than teal.
- The result reads as pixel art, voxel art, 8-bit or 16-bit. BANNED. This is
  clean vector-weight ink with flat cel shading, identical to the attached
  sprite.
- Frames are stacked vertically, or laid out in a grid, instead of one row.
- Any readable letter, word, number or caption appears anywhere.

FORMAT: one single horizontal strip. Frames left to right in equal cells.
Transparent background. No gaps between cells, no borders, no cell outlines,
no frame numbers, no labels, no title.

ANTI-CROP: he must never touch a cell edge. If a pose or an effect would reach
the edge, do NOT crop it and do NOT shrink him. Instead make every cell wider
and keep his body exactly the same size, so the extra room goes around him.
All cells stay equal to each other.

FEET: his feet stay on one single horizontal line across the whole strip,
except where a beat explicitly lifts them.

BOOKEND: the last frame must be a pixel-for-pixel copy of frame 1. Copy frame 1
and paste it as the last frame. Do not redraw it from scratch.

---

## 1. ATTACK — 12 frames — a real punch

He throws a straight punch with the metal arm. He is not a fighter, so this is
a frightened child throwing everything he has into one honest punch.

THE FACE IS THE POINT. From frame 2 to frame 11 his eyebrows are pushed UP and
TOGETHER — the worried shape — in EVERY frame, including the impact frame. He
never looks angry. He never snarls, never bares his teeth, never smirks, never
looks confident or determined. He looks worried the entire way through, like
he is not sure he should be doing this and is doing it anyway.

The revolver stays gripped in the metal hand the whole clip. On the wind-up he
rotates his wrist so the barrel lies back flat along the underside of his
forearm, and the punch lands on the metal knuckles.

1. Frame 1 is his idle pose from the attached sprite, unchanged. Revolver
   barrel-down, teal flame idling off the arm.
2. His head comes up and the worried look arrives — eyebrows up and together,
   eyes wide. He takes a short step forward on his flesh-side foot.
3. He rotates the metal wrist so the revolver's barrel lies back along the
   underside of his forearm, and the metal hand closes into a fist. The teal
   flame brightens.
4. Wind-up. His weight drops onto his back leg, the metal fist is pulled back
   to his ribs with the elbow tight against his side, and his flesh hand comes
   up open in front of his chest. Shoulders hunched up near his ears.
5. His hips start to turn and his back foot pivots. The fist has not moved yet.
   Teal flame streaming backwards off the arm.
6. The punch fires. The metal fist drives straight forward from his ribs, elbow
   extending, shoulder following it. A straight teal flame trail behind the fist.
7. IMPACT at full extension. The arm is straight but NO LONGER than his own arm.
   A hard teal-white flash at the knuckles and a short radial burst of teal
   sparks. His whole body is behind it — back heel up, hips square, mouth open
   with effort. Eyebrows still up and together. Still worried.
8. The shock comes back into him. His own punch pushes his shoulder up and back,
   his head tips back slightly, and his flesh hand flings out for balance.
9. He snatches the fist back to his chest and half-turns away — the flinch that
   arrives after the fact. Teal flame guttering low.
10. He comes up out of the stance and looks down at his own metal fist. The
    flame settles.
11. He rotates the wrist back and the revolver drops barrel-down into its grip
    again. Shoulders coming down.
12. Pixel-for-pixel copy of frame 1.

### Alternate, if the revolver keeps fighting the punch

Swap frames 3 to 8 for a front kick with the prosthetic RIGHT LEG. Keep the
revolver hanging barrel-down in the metal hand untouched for the whole clip,
keep the same worried face rule, and put the teal flash and spark burst on the
metal shin instead of the knuckles. Frames 1, 2 and 9 to 12 are unchanged.

---

## 2. HIT — 12 frames

A child taking a real hit. What matters is the back half: he gets most of the
way to the floor and then his head comes up first. He does not go down.

1. Frame 1 is his idle pose from the attached sprite.
2. Impact. His whole body jackknifes — torso folds over, head snaps down, feet
   still planted. A short white impact flash on his side.
3. Deepest fold. Bent nearly double, flesh hand clutching his side, eyes shut
   hard, mouth open in a gasp. The revolver stays in the metal hand.
4. Driven backwards. Both feet sliding, arms loose, head still down.
5. The back foot catches while his body is still travelling, so he is stretched
   out — back leg braced, torso trailing behind it.
6. Lowest point. Down on one knee, flesh hand flat on the ground, metal arm
   hanging with the revolver still in it. Head down. This is the frame where he
   looks like he might stay there.
7. THE TURN. His head comes up first and nothing else moves. Eyes open, looking
   straight ahead at whatever hit him.
8. The teal flame on the arm surges. He starts pushing off his ground hand.
9. Rising. One knee off the ground, body still low.
10. Nearly up and unsteady — shoulders uneven, weight still back.
11. Straightening. Chest out, breathing hard.
12. Pixel-for-pixel copy of frame 1.

---

## 3. BLOCK — 12 frames

He has no guard training at all. His block is to throw the metal arm across his
own face, turn away from the hit, and let the arm eat it.

1. Frame 1 is his idle pose from the attached sprite.
2. Flinch. Head turns away from the incoming side, shoulders up.
3. The metal arm comes up fast and crosses in front of his face, forearm
   horizontal, revolver still gripped with the barrel sticking out past his
   elbow. His flesh hand grabs his own metal forearm to brace it.
4. Guard set. He is side-on, head tucked behind the forearm, eyes shut, both
   hands on the one arm. The teal flame climbs.
5. IMPACT. A hard teal-white flash where the hit meets the forearm, the flame
   blowing out bright, and a short radial burst of teal sparks.
6. The hit drives through him. Both feet skidding back, but the guard holds and
   the arm stays up.
7. Heaviest push. Knees deeply bent, back foot braced hard, the arm visibly
   shaking, two short jets of teal flame venting out from behind the forearm.
8. It stops. Full brace, completely still, arm still up, teal flame at its
   brightest.
9. He lets the arm down a few inches. One eye opens behind it.
10. Guard breaking. The arm comes down, flesh hand releasing it. He is looking
    over the top of it.
11. Arm nearly down, revolver swinging back to barrel-down. Flame settling.
12. Pixel-for-pixel copy of frame 1.

---

## 4. TAUNT — 14 frames

IMPORTANT: this is NOT a swagger and NOT a gloat. Cole is apologetic and
startled by his own success. The whole point of this clip is that he is pleased
and embarrassed about being pleased. Do not give him a confident pose, a smirk,
a finger point, crossed arms, or a raised weapon.

1. Frame 1 is his idle pose from the attached sprite.
2. His eyebrows go up. Head lifts slightly. Mouth opens a little.
3. Full surprise — eyes wide, both eyebrows high, mouth open. He is looking at
   what he just did.
4. He looks down at his own metal arm instead, as if it did it without him.
5. Still looking at the arm, he opens and closes the metal hand once around the
   revolver's grip. The teal flame pulses.
6. His head snaps up and to one side — checking whether anybody saw that.
7. Head snaps to the other side. Same check.
8. Shoulders come down. He has stopped checking.
9. The grin starts. Small, one-sided, and he is trying to stop it.
10. Full grin, eyes crinkled. Genuinely delighted and visibly trying to hide it.
11. He catches himself. The grin pulls in and his flesh hand comes up, palm out,
    in a small apologetic gesture.
12. The half-shrug: one shoulder up, flesh hand still out, head tilted.
13. Hand coming down, shoulder dropping, grin fading to a small private smile.
14. Pixel-for-pixel copy of frame 1.

---

## 5. SPEC — 16 frames

This is a directive going out. He draws a slim stylus in his FLESH hand, writes
a short line in the air, and pushes it away from himself toward his allies.

EXTRA HARD GATE FOR THIS CLIP: the glowing writing must be an ABSTRACT flowing
ribbon of strokes that only suggests handwriting at a glance. Do not render any
real letters, words, numbers or sentences. If a single legible character
appears, the sheet has failed. Think of it as one continuous ornamental line of
light, not as text. The ribbon is the same teal as his flame.

The metal arm hangs at his side with the revolver barrel-down for this whole
clip, and its teal flame stays LOW and calm. The arm is not involved.

1. Frame 1 is his idle pose from the attached sprite.
2. He plants his back foot and squares up. Chin lifts.
3. His flesh hand goes to his chest to draw the stylus.
4. The stylus is out — a slim dark pen with a bright teal nib, held up at
   shoulder height in his flesh hand.
5. The nib lights to a single bright teal point.
6. First stroke. A short glowing teal arc trails the nib at chest height in
   front of him.
7. Second stroke. The line extends. He is leaning into it, mouth open, speaking
   as he writes.
8. Third stroke. An unbroken ribbon of glowing teal script-light now hangs in
   the air in front of him.
9. He finishes with a hard downward tick of the nib. The whole ribbon flashes
   brighter.
10. He drops the pen hand and pushes his open palm forward, sending the line away.
11. The ribbon begins to travel away from him, thinning at his end.
12. Mid-travel. The ribbon is a long thin streak moving away from him, fading
    out completely before it gets anywhere near the cell edge.
13. The tail releases off his hand. A few bright teal motes left behind.
14. Gone. He is standing with his hand still out, breathing.
15. Hand lowering, stylus going back to his chest, shoulders dropping.
16. Pixel-for-pixel copy of frame 1.

---

## 6. SOUL — 16 frames

This is the big one. For four frames in the middle he stops being a frightened
kid, and then he is one again. A wall of glowing script rises behind him and
his dead sister's silhouette appears with a hand on his shoulder.

EXTRA HARD GATE FOR THIS CLIP: the script wall must be an ABSTRACT dense field
of flowing glowing strokes. Do not render any real letters, words, numbers or
sentences anywhere in it. If a single legible character appears, the sheet has
failed.

The sister: a slightly taller girl's silhouette drawn ONLY in soft translucent
teal-white light. No face, no features, no clothing detail, no hair detail. A
shape and a hand, nothing more. She must never be solid or fully opaque.

The metal arm hangs at his side with the revolver barrel-down for this whole
clip and its flame stays LOW. The light in this clip comes from the script,
not from him.

1. Frame 1 is his idle pose from the attached sprite.
2. His head drops. Both arms hang loose. He is gathering himself.
3. Everything goes still. The flame on the arm sinks almost to nothing.
4. A single point of teal light appears in the air behind his head.
5. The point spreads sideways into a thin horizontal line behind him at head
   height.
6. The line thickens and fills with glowing unreadable teal script-light — a
   dense band of flowing strokes behind him, wider than he is.
7. The band is now a wall of script behind him, from his knees to above his
   head. His hair and clothing lift from the light. His head is still down.
8. His head comes up. His eyes are solid light with no pupils. Mouth opening.
9. The sister's silhouette fades in behind him, translucent, one hand resting
   on his shoulder.
10. THE DECLARATION. Mouth wide open, both arms thrown out and down, the whole
    script wall flaring to near-white. Her hand is still on his shoulder.
11. Peak. The script wall is a full white-out. He is a dark silhouette against
    it with his arms out. She is a brighter shape behind him.
12. The wall shatters outward into long bright shards travelling away from him,
    all of them fading out before they reach the cell edges.
13. She fades. For this one frame only her hand is still visible on his shoulder.
14. Gone. Cole drops — head down, both hands on his knees, shoulders heaving.
    His eyes are normal again.
15. He straightens slowly, one hand coming off his knee. Still breathing hard.
16. Pixel-for-pixel copy of frame 1.
