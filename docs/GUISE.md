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

# PROMPT 2 — the idle

Written once the base lands. The motion is **blinking out of sync** — each
eye on its own rhythm, so no two blink together and the ring never settles.
The LENS stays shut throughout. A few eyes drift slowly around the ring.

Silhouette step will be naturally low here (eyelids barely change an
outline), so the life has to come from interior motion, which costs nothing
against the acceptance metric — the same bet that worked on Angi's
ritualized idle, where a rotating halo carried a body that drifted 12 px.

# PROMPT 3 — THE EYE OPENS

A one-shot, and the fight's turning point. Every lesser eye snaps to face
front at once, then the central LENS opens.

Canon: *"opens once per fight. Broken before it opens, this Proxy cannot
READ or INDUCE."* So the closed state is mechanically real and this clip is
the moment the encounter changes.
