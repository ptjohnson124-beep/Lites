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

# PROMPT 1 — base sprite

**New chat. Attach `guise_concept.jpg` as IMAGE A and
`sprites/CAST_STYLE_REFERENCE.png` as IMAGE B. Nothing else.**

```
Draw a game sprite of a creature called the Guise, on a plain white
background.

IMAGE A is concept art for it — the mood, the colours and the eyes.
IMAGE B shows four characters from the game it belongs to. Match their
LINEWORK, their level of detail and their cel shading.

WHAT IT IS

An angel-thing that wears a human face it stole off somebody. It is only a
HEAD AND SHOULDERS, floating upright. No arms, no body below the chest.

RULES:

1. THE STOLEN FACE. A human face, and it is WRONG. It does not fit what it
   is on. Make it wrong in these specific ways:
     - the two halves do not line up — one eye sits higher than the other
     - there is a visible seam where the face meets what is underneath,
       lifting slightly at one edge like a mask coming loose
     - the mouth is set slightly off-centre from the nose above it
     - the skin is grey and waxy, like something taken rather than grown
   It should be unsettling because it is ALMOST right, not because it is
   monstrous.

2. THE EYES. Eyes open all over it — across the cheeks and forehead, down
   the neck, across the shoulders, and floating loose in the dark around the
   head. About fifteen to twenty of them, at different sizes. Each is a
   simple almond eye with a glowing iris. They look in different directions.
   None of them look the same way as the stolen face's own eyes.

3. THE LENS — CLOSED. At the centre of the forehead, one large eye, SHUT.
   A heavy closed lid with a hard dark line. Around it, a black spiked
   star-burst radiating outward in long thin points, like the one in IMAGE A.
   It is bigger than every other eye and it is the only one not looking.
   This is the most important element.

4. THE PEN. A thin black stylus about the length of a forearm floats
   upright beside the head, point down. Nothing holds it.

5. COLOUR. Almost everything is near-black and dark grey. The ONLY bright
   things are the eyes, which glow in magenta #D812CB and violet #3F06CC —
   some magenta, some violet, a few dim. The stolen face's skin is a dull
   desaturated grey. No other colours.

6. IT IS VIRTUALIZED — it is rendered, not real. Add a few hard-edged
   rectangular displacement tears at its edges, where part of it is shifted
   sideways from where it should be. Keep these subtle and few.

7. RENDERING. Clean cel shading, hard-edged shadow shapes, light from the
   upper left. Detail means STRUCTURE — the seam, the lids, the lash lines,
   the spikes of the star. Not texture: no speckle, no grain, no noise.

8. STAGING. Straight on, eye level, flat camera like IMAGE B. The head
   squared to the viewer. Taller than it is wide.

9. Background plain flat WHITE, completely empty.

CHECK: head and shoulders only; the stolen face misaligned with a visible
seam; fifteen to twenty glowing eyes looking different ways; the big forehead
LENS CLOSED inside a black spiked star; the floating stylus; everything
near-black except magenta and violet eyes; plain white background.
```
