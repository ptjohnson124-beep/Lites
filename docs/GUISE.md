# Choir Proxy — Guise

## The canon, which is unusually generous

```
name: "Choir Proxy — Guise"   lvl 58   elite   count 3
g: "Eye of Illuminati's Guise"   sub: "Choir Proxy — Authored"
cat: Angel   ico: mask   virtualized: true   soulEngineType: corrupted
exoName: "Borrowed Face"   exo 220   integMax 1300
pmf 88  mf 92  eva 36  atk 40
```

> **role:** *"an editor of storms, wearing a face it logged off somebody in
> this building — **never right**"*
>
> **d:** *"They are not here for you. That is the worst thing about them.
> Everything they do to you is a side effect of protecting a program."*

### Its two grafts

- **THE LENS — an Eye, closed.** *"opens once per fight. Broken before it
  opens, this Proxy cannot READ or INDUCE."*
- **THE PEN — what it edits with.** *"a stylus the length of a forearm. It
  does not cut. It re-writes where it touches."*

### The firmware, which contains an animation direction

```
IMPRINT NODE — GUISE-FIRMWARE // ILLUM-EYE_v9.x
  (authored, not grown; the wafer was a person once and the firmware
   overwrote the entry)

module ChoirProxy {
  face: STORM.log.random_face()   // the mouth is always a frame late
  organ THE_LENS { open(){ READ(field) -> STORM.render_rules; once_per_fight } }
  active INDUCE(t){ t.status += PARANOSIS; if(t.has(PARANOSIS)) t.engine.believe(t.mind) }
  passive RULE(){ once/round: refuse(retaliation, "not your turn") }
  bespoke CLAIM(t, trait){ if(READ(t).flagged(trait)) take(trait); say("they're special") }
  exit_condition: work.done   // they leave when the storm has what it needs,
                              // not when they are hurt
}
```

**`// the mouth is always a frame late` is a literal animation instruction**,
written into the bestiary before anyone thought about sprites. The idle
honours it exactly: every frame, the mouth is drawn in the position the rest
of the face held in the *previous* frame.

## The design

A **stolen face**, head and shoulders only, covered in eyes. Not a body —
the user's call, and it matches `Borrowed Face` better than a figure would.

`sprites/guise/ref/guise_concept.jpg`

The concept is a near-black field with glowing eyes and a central spiked
black star with an eye at its heart. Measured:

| | concept | cast |
|---|--:|---|
| median luminance | **2.7** | 37–81 |
| dark share | 77.5% | 34–94 ✓ |
| saturation | 47.6% | 11–29 |

magenta `#D812CB` · violet `#3F06CC`

The saturation reads high only because the few non-black pixels are pure
neon. Structurally this is already the house rule — a dark mass with one or
two things that burn — so it needs less correction than the husk did.

## Clips

| | what |
|---|---|
| `idle` | the lens SHUT, the lesser eyes blinking out of sync, the mouth a frame late |
| `spec` | **THE EYE OPENS** — a one-shot, the fight's turning point |

Breaking THE LENS before it opens stops it READing, so the closed state is
mechanically real and the opening is a genuine beat, not decoration.

---

# DIRECTION CHANGE — the Guise is eyes, not a face

A face-version was generated and is kept at
`sprites/guise/ref/guise_face_version.png`. It is good art and may serve
later as a single Proxy. **It is not the sprite.**

The sprite represents **the Guise being present as a whole**, not one of
them. The bestiary backs that: `count: 3`, and

> *"The Guise do not come with the hound this time. They come alone, **in a
> ring**, and the whole room goes OVERWHELM until somebody breaks the ring."*
>
> *"THE EYE OPENS — Three bites, or under half. Everyone is READ. The Guise
> render — OVERWHELM ON for six turns."*

So: **a ring of floating eyes, with THE LENS shut at its centre.** The ring
is not decoration — breaking it is the written mechanic.

### How it keys cleanly

Each eye is a **dark almond lid with a glowing iris inside it**, the way the
face version drew them. That makes each eye its own opaque shape, so the
whole thing keys off plain white with no dark background needed.

---

# PROMPT 1 — base sprite (the eyes)

**New chat. Attach `guise_concept.jpg` as IMAGE A and
`sprites/CAST_STYLE_REFERENCE.png` as IMAGE B. Nothing else.**

```
Draw a game sprite on a plain white background. It is not a person or a
creature — it is a floating arrangement of EYES, and nothing else.

IMAGE A is concept art for the mood and the colours.
IMAGE B shows characters from the game it belongs to — match their LINEWORK,
their cel shading and their level of detail.

WHAT THIS IS

A presence rather than a body. Something is watching the room, and all you
can see of it is its eyes.

RULES:

1. NO FACE, NO HEAD, NO BODY, NO LIMBS. There is no figure here at all. Do
   not draw a person. Just eyes floating in the air.

2. THE RING. About twenty to twenty-five eyes arranged in a rough RING,
   wider than it is tall at the sides and open in the middle. The ring is
   uneven — some eyes crowd together, some sit alone, a few drift slightly
   out of formation. It should look like a circle of watchers, not a drawn
   circle.

3. EACH EYE is a pointed almond shape with a heavy dark lid above and below
   it, drawn in near-black. Inside sits a glowing iris with a small dark
   pupil. The lids are opaque and solid — each eye is its own object hanging
   in the air, not a hole cut in something.
   Vary them: some wide open, some half-lidded, some nearly shut, at
   different sizes and tilted at different angles. They look in DIFFERENT
   DIRECTIONS — no two agree.

4. THE LENS — at the centre of the ring, one much larger eye, CLOSED. A
   heavy shut lid with a single hard dark line. Around it, a black spiked
   star-burst radiating long thin points outward, like the one in IMAGE A.
   It is two or three times the size of any other eye and it is the only one
   not looking. This is the most important element in the image.

5. THE PEN. A thin black stylus about as long as the ring is wide floats
   upright to one side, point down. Nothing holds it.

6. COLOUR. Everything structural is near-black and very dark grey. The only
   bright things are the irises, glowing magenta #D812CB and violet #3F06CC
   — some magenta, some violet, a few dim and nearly dead. No other colour
   anywhere.

7. IT IS RENDERED, NOT REAL. A few hard-edged rectangular displacement tears
   where parts of eyes are shifted sideways from where they should be. Keep
   them few and subtle.

8. RENDERING. Clean cel shading, hard-edged shadows, light from the upper
   left. Detail means STRUCTURE — lid thickness, lash points, the spikes of
   the star, the curve of each iris. Not texture: no speckle, no grain.

9. COMPOSITION. Taller than it is wide. Straight on, flat camera.

10. Background plain flat WHITE and completely empty. The eyes float on
    white — do NOT fill the background with black.

CHECK: no face, no head, no body anywhere; twenty-plus eyes in an uneven
ring; each eye a solid dark almond with a glowing iris; the big central LENS
CLOSED inside a black spiked star; the floating stylus; only magenta and
violet glow; plain white background.
```

---

# BASE ACCEPTED

`sprites/guise/ref/ACCEPTED_guise_base.png` — first try.

| | value |
|---|--:|
| median luminance | 36.3 |
| dark share | 79.1% |
| aspect | 0.80 |
| edge density @90 | 27.81 |
| ink coverage | 26.8% |

Edge density reads over the 22 target, and should be ignored here. The metric
counts boundary contrast across the whole frame, and a ring is **73% empty
white** with many small hard-edged eyes scattered through it. Every eye is a
clean readable shape; there is no mush. Third time the acceptance tests have
flagged a sprite that is plainly right — they remain diagnostics, not gates.

---

# PROMPT 2 — the idle (16 frames, two 2×4 sheets)

**Run 1: new chat, attach `ACCEPTED_guise_base.png`. Run 2: same chat.**

The design problem: twenty-odd eyes cannot be tabled individually. So the
table works by **what the whole ring does at once**, and the frightening beat
is the difference between the two modes:

- **scattered** — every eye on its own, looking different ways, blinking out
  of sync. This is most frames.
- **SNAP** — every eye in the ring turns to look the same way in a single
  frame, together. Three of these, plus one on the last beat where they all
  turn and look at **the viewer**.

The unison snap is what reads at 90 px. Twenty independent eyelids barely
change a silhouette; twenty irises jumping to the same side is unmissable.

THE LENS STAYS SHUT throughout. That is the idle. Its opening is a separate
one-shot and the fight's turning point — the closed state is mechanically
real, because breaking it before it opens stops the Proxy READing.

## PROMPT 2A — frames 1 to 8

```
I am giving you an image of a ring of floating eyes. Draw an 8-frame idle
animation of this exact image, as a single picture: 2 rows of 4 frames, left
to right, top row first.

Same eyes, same ring, same positions, same sizes, same colours, same style in
every frame. Plain white background. Nothing moves position — the eyes stay
exactly where they are. What changes is what they are DOING.

They are watching a room and they are agitated.

=== THE MOTION TABLE — follow it frame by frame ===

FR | EYES SHUT | WHERE THEY LOOK        | GLOW      | GLITCH
 1 |     3     | scattered, all different| dim      | none
 2 |     5     | scattered, all different| dim      | 1 tear
 3 |     1     | ALL SNAP RIGHT together | FLARE    | none
 4 |     4     | all still right         | bright   | none
 5 |     6     | scattered again         | medium   | 2 tears
 6 |     2     | scattered, all different| medium   | 1 tear
 7 |     0     | ALL SNAP LEFT together  | FLARE    | none
 8 |     5     | all still left          | medium   | none

EYES SHUT is how many of the ring's eyes are closed in that frame. Choose
DIFFERENT ones each time — never the same eyes twice in a row. A closed eye
is just its dark lids pressed together, no iris showing.

WHERE THEY LOOK:
  "scattered" means every open eye's iris points a different way — up, down,
  left, right, corners. No two agree. This is the normal state.
  "ALL SNAP" means every single open iris jumps to the same side in one
  frame, together, as if something moved and they all caught it. This is the
  important beat. Make it unmistakable.

GLOW is how bright the irises burn. "FLARE" means much brighter than normal,
with the light spilling onto the lids around them — it happens on the snap
frames only.

GLITCH is hard-edged rectangular displacement tears, where part of an eye is
shifted sideways from where it should be. Put them on different eyes each
time.

=== THE LENS STAYS SHUT ===

The large eye at the centre, inside the black spiked star, stays CLOSED in
all eight frames. It does not open, not even slightly.

It may tighten — its lid pressing a little harder on frames 3 and 7, as
though it felt what the others saw. Nothing more.

=== WHAT MUST NOT CHANGE ===

The ring's shape, every eye's position and size, the black spiked star, the
floating stylus, the colours, the plain white background. The eyes do not
drift, rotate or move. Only lids, irises, glow and tears change.

=== FRAMES 1 AND 8 ===

Frame 8 runs into a second sheet continuing this, which loops back to frame
1. Frame 1 is a calm scattered frame.

Output: one image, 2 rows of 4, identical scale and layout in every frame,
plain white background.
```

## PROMPT 2B — frames 9 to 16

**Same chat, straight after 2A.**

```
Now frames 9 to 16 of the same animation, same format, 2 rows of 4.

FRAME 9 IS A REDRAW OF FRAME 8 from the sheet you just made — same eyes
shut, same leftward gaze, same glow. Copy it, then carry on.

FR | EYES SHUT | WHERE THEY LOOK            | GLOW       | GLITCH
 9 |     5     | all still left             | medium     | none
10 |     3     | scattered again            | dim        | 2 tears
11 |     1     | ALL SNAP UP together       | FLARE      | none
12 |     6     | all still up               | bright     | none
13 |     4     | scattered                  | medium     | 3 tears
14 |     7     | scattered, most of them shut| dim       | 1 tear
15 |     0     | ALL LOOK STRAIGHT AT THE VIEWER | BRIGHTEST | none
16 |     3     | scattered again            | dim        | none

FRAME 15 IS THE ONE THAT MATTERS. Every eye in the ring is open and every
iris is pointed straight out of the picture at whoever is looking. All of
them, at once, at you. It is the brightest frame in the animation.

Frame 16 is them going back to not caring.

=== THE LENS ===

Still CLOSED in every frame, including 15. It is the only thing in the
picture not looking at the viewer. That is the point.

=== THE LOOP ===

Frame 16 runs straight into frame 1 of the first sheet. Both are calm
scattered frames with three eyes shut and a dim glow. They must look like
neighbouring frames.

=== WHAT MUST NOT CHANGE ===

Ring shape, eye positions and sizes, the spiked star, the stylus, colours,
white background — identical to the first sheet.

Output: one image, 2 rows of 4, plain white background.
```

---

# PROMPT 3 — THE EYE OPENS (one-shot, 16 frames, two 2×4 sheets)

**Run 1: new chat, attach `ACCEPTED_guise_base.png`. Run 2: same chat.**

Packs as the **`spec`** role — a one-shot the feed already knows, which plays
through and hands back to the idle.

Canon this is built from:

> `organ THE_LENS { open(){ READ(field) -> STORM.render_rules; once_per_fight } }`
>
> **THE LENS — an Eye, closed.** *"opens once per fight. Broken before it
> opens, this Proxy cannot READ or INDUCE."*
>
> *"IMPRINT NODE — GUISE-FIRMWARE // ILLUM-EYE_v9.x (authored, not grown;
> **the wafer was a person once and the firmware overwrote the entry**)"*

So what is behind the Lens is **not an eye**. It is the thing that overwrote
the entry: the storm's render rules being written. The clip's payoff is that
the biggest eye in the picture opens and there is no eye in it.

## PROMPT 3A — frames 1 to 8

```
I am giving you an image of a ring of floating eyes with a large closed eye
at its centre. Draw the first half of a one-shot animation, as a single
picture: 2 rows of 4 frames, left to right, top row first.

Same ring, same eyes, same positions, same colours, same style throughout.
Plain white background. Nothing changes position. This is not a loop — it
runs once, and it builds.

The big closed eye at the centre is about to open. It has never opened
before.

=== THE BEATS ===

FRAME 1  Exactly the image I gave you. Calm. Small eyes looking different
         ways, the central LENS shut inside its black spiked star.
FRAME 2  Every small eye SNAPS open and turns to face straight forward, all
         at once. All of them. None blinking.
FRAME 3  They hold, wide and unblinking, and brighten. Not one of them moves
         again for the rest of this animation.
FRAME 4  The black spiked star around the Lens begins to RETRACT — its long
         points drawing back and shortening, like something unclenching.
FRAME 5  The points pull back further. A thin seam of white-hot light appears
         along the Lens's closed lid.
FRAME 6  The seam widens into a hard line. Light leaks from it across the
         lid and onto the spikes. The small eyes dim slightly as the centre
         takes over.
FRAME 7  The lid parts. A narrow slit of blinding white, too bright to see
         into.
FRAME 8  Open to a third. Inside there is NO IRIS and NO PUPIL — just white
         light, with faint hard-edged glyphs and lines of text scrolling
         across it, too fast and too small to read.

=== RULES ===

The small eyes never close again after frame 2 and never look anywhere but
forward. Their job is done — they are watching you while the centre works.

The light from the Lens is WHITE and much brighter than the magenta and
violet of the small eyes. By frame 8 it should be the only thing anyone
looks at.

Nothing moves position. The ring stays exactly as it is. The floating stylus
stays where it is.

Output: one image, 2 rows of 4, identical scale and layout in every frame,
plain white background.
```

## PROMPT 3B — frames 9 to 16

**Same chat, straight after 3A.**

```
Now frames 9 to 16 — the second half, same format, 2 rows of 4.

FRAME 9 IS A REDRAW OF FRAME 8 from the sheet you just made. Copy it, then
carry on. This animation ENDS on frame 16 and holds there.

=== THE BEATS ===

FRAME  9  Redraw of frame 8. Lens open a third, white light, glyphs
          scrolling.
FRAME 10  Open to half. The spiked star is fully retracted now, pulled back
          into a tight dark collar around the opening.
FRAME 11  Open to two thirds. The glyphs inside resolve into dense columns of
          text, still unreadable, scrolling fast.
FRAME 12  FULLY OPEN. A wide white aperture with no eye in it at all. The
          text fills it.
FRAME 13  The white floods outward, washing over the nearest small eyes and
          bleaching them pale.
FRAME 14  At its widest and brightest. Every small eye is washed out to a
          thin outline. The whole ring is lit from the centre.
FRAME 15  The flood pulls back in slightly and settles. The small eyes
          return, but their irises are now WHITE instead of magenta and
          violet — all of them, matched.
FRAME 16  Settled and holding. Lens wide open, white, text scrolling inside.
          Every small eye open, facing forward, white-irised. This is the
          last frame and the animation stays here.

=== RULES ===

There is NEVER an iris or a pupil inside the Lens. That is the point of this
animation — the biggest eye in the picture opens and there is no eye in it.

The colour change in frame 15 is permanent for the rest of the clip. Whatever
it just read, it wrote into them.

Nothing moves position. Plain white background throughout.

Output: one image, 2 rows of 4, plain white background.
```

---

## Clip summary

| role | what | behaviour |
|---|---|---|
| `idle` | ring watching, Lens shut | loops |
| `spec` | **THE EYE OPENS** | one-shot, hands back to idle |

Breaking THE LENS before it opens stops the Proxy READing, so the shut state
in the idle is mechanically real and this clip is the fight's turning point.

---

## THE EYE OPENS, built

```
python3.13 tools/guise_idle_build.py  spec
python3.13 tools/guise_idle_export.py spec
```

Both scripts now take the clip tag as `argv[1]` — `idle` or `spec`. Rerunning
`idle` reproduces its numbers exactly.

### Result

| | build stage |
|---|--:|
| silhouette median | 46.6 |
| max | **73.7** |
| CoV | 0.31 |
| interior median | 31.0 |
| sheet join | 73.1 |
| colours after lock | 68 |
| | 16 frames, 2640 ms |

The max sits just over the 70 ceiling, at frames 7→8 and 8→9. That is
**where the Lens cracks open**, and a one-shot transformation is exactly the
place a silhouette should spike — the ceiling was derived from looping idles,
where a step that large would read as a jump rather than as an event.

Timing builds and then holds: `200,160,140,130,120,120,120,120, 120,120,130,
140,160,200,260,400` ms. The feed hands a one-shot back to the resting clip
when it finishes, so the 400 ms tail is the beat before it returns to
watching.

### Keyed in

| role | clip | drawn |
|---|---|--:|
| `idle` | the ring watching, Lens shut, 2.08 s | 184.9 |
| `spec` | THE EYE OPENS, 2.64 s one-shot | 189.4 |

The two clips register to within 2.4% of each other, which is the Lens
opening making the ring marginally taller — not a seating error.

Content audit: idle 0.0160, spec 0.0221, both inside the 0.008–0.03 band.
