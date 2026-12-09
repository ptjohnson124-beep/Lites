# Five new characters — canon anchors and build order

Image mapping, confirmed:

| image | character | reference file |
|---|---|---|
| 1 | **Justarr** (two states) | `sprites/justarr/ref/justarr_both_states.jpg` |
| 2 | **Mr. Stranger** | `sprites/stranger/ref/stranger_concept.png` |
| 3 | **Z** | `sprites/z/ref/z_concept.jpg` |
| 4 | **Mika** | `sprites/mika/ref/mika_concept.jpg` |
| 5 | **Rennik** | `sprites/rennik/ref/rennik_concept.png` |

---

## 1. Justarr — *The Incredible Starbound Seeker of Absolute Justice*

**New to the file**: 0 mentions of "Justarr" or "Starbound". But she attaches
to canon that is already deep, and those anchors should be used rather than
invented around:

- **Cannibals are an established faction.** 185 mentions. `Desert Shade
  Cannibals` carry *"shuttle scrap"* and *"scavenged shuttle tech"*; there is
  a `Proper Cannibal` with a Mirror-Clone spec; Burham has a cannibal bite
  option.
- **The Shuttle already has cannibal ranks.** There is a boss described as
  *"Domineral Merger Idol, **the highest rank among the shuttle, an object of
  cannibal worship and prayer**"* — Cyberpsychosis, elite, 470 integ. And
  *"The Space Man — Fell From The Shuttle — Half-Eaten, Barely Alive"*, who
  *"fell from the same shuttle wreck this desert keeps producing."*
  **So "once a high cannibal at the Shuttle" is a position that exists.**
- **The WINGS virus is established** — `WINGS_VIRUS_CARRIERS = ["Vergil",
  "Felana", "Mira", "Angi", "Yaviel", "Burham"]`. **Justarr should be added to
  that list**, since her delusions of law and justice *are* the virus.

Her two states and the trick of her: the virus produces the delusion of
justice, and the delusion is what lets her eat. She believes choosing only
villains is her own restraint. It is the virus choosing for her.

**Two sprites**: her regular state and her transformed state.

## 2. Mr. Stranger — the highest-value sprite in the file

Measured across the tracker: **14 stage-ally appearances, more than any
other character.** lvl 120.

```
role: "SPF — The Stranger. No Name On File, No Name Offered"
ENGINES["Mr. Stranger"] = IMPRINT NODE — CHOIR-CORE // CHOIR-CORE_v∅
  (the only Choir soul engine in the world — blade-born, storm-forged)
• Form: NO WAFER. The node IS THE BLADE the storms were swinging; it is
  seated in the Mechanical Frame and held at the throat by the Golden Brace.
  Coatings: Frame-lock (Mrs. Stranger), Canticle-Lock (brace).

state RITUAL_PRESSURE: 0..100   // brace holds semiRitualized; +7/round
passive SEMI_RITUALIZED(){ @pressure<70 ; can_be_spoken_to }
fault FULL_RITUALIZATION(){ @pressure>=100 ; brace.snap ; blade_state=redline ;
                            ally/foe_unfiltered }
passive RITUAL_BREAKER(){ vs(target.ritualized) dmg×1.45 }
```

The concept art's bundle of blades is the right read: **the blades are the
engine.** Two elements the art does not yet show and the record demands —
the **Mechanical Frame** and the **Golden Brace at the throat**, which is
what holds him at semi-ritualized and can snap.

## 3. Z — Cole's team

New to the file. An engineer, **tall for a kid**, and she carries a
**pyrelite** (79 mentions — Cole's weapon type).

## 4. Mika — already canon, and deliberately understated

93 mentions. `soulEngineType: "realitybreaking"`, role **"Shuttle Manager"**,
8 stage-ally appearances — second only to Mr. Stranger.

A developer note in her record is explicit that this is a disguise:

> *"Her real power is deliberately hidden, and it stays hidden HERE too... What
> she actually is can be read off the Axiomlite, the reality-breaking engine,
> 640 HP on a civilian."*

**Her sprite should look like a shuttle manager and nothing more.** The art
— hoodie, phone, a little drone — is correct precisely because it is
underwhelming. Do not make her look powerful.

## 5. Rennik — Dahlia's half-brother

He has **one real mention**, and it is a good one:

> `blurb: "A corridor of Fractals packed so tight it is a single rendering —
> a screen. Dahlia on a stage. The real Burham in a chair at the side.
> **Rennik cutting toward them.**"`

So he is already in a stage, cutting toward Dahlia. (A second apparent hit
for "RABBT" was inside base64 image data — a false positive. The codex is
genuinely new.)

What he is: a hardened, traumatised kid. He was **in the fetus of GIGA**
during the battle, in **Dr. GIGA's** attempt to merge the two codex — which
she achieved but never finished. He has been traded between mercenary
companies in search of his younger sister, who he was promised back. His
codex is the **Giga R.A.B.B.T.**

**Dr. GIGA is established**: she has her own spec list, a comms director, an
`Audited` status (*"has read this target's full spec sheet aloud — minus
hit/dodge, clinical and total"*), and a field warning banner: *"A signature
matching Dr. GIGA is on the field. Cuff telemetry is compromised."*

**R.A.B.B.T. is why the art has rabbit ears.** That is the codex showing.

## Build order

1. **Justarr** — two base sprites (regular, transformed), then idles
2. **Mr. Stranger** — base, then idle
3. **Z**
4. **Mika**
5. **Rennik**

Plus the **Cole + Mira paired idle**, which packs as a role on one of them —
precedent is `namesin/together_idle`, keyed as Mrs Namesin's `hearing`.

## Records that should be written when these land

- add **Justarr** to `WINGS_VIRUS_CARRIERS`
- unit records for Justarr, Z and Rennik (none exist)
- Rennik's `Giga R.A.B.B.T.` codex, and the two-codex merge, which appear
  nowhere in the file yet

---

# JUSTARR — PROMPT 1A: regular state

**New chat. Attach `justarr_both_states.jpg` as IMAGE A and
`sprites/CAST_STYLE_REFERENCE.png` as IMAGE B.**

Measured on the concept: transformed is median luminance **159** with only
**15% dark**, the brightest art handled so far; the regular state is 83 and
27.5%. Both need grading down, the transformed much further.

```
Draw a full-body game sprite, on a plain white background, of the character
on the RIGHT of IMAGE A — the girl in the school uniform.

IGNORE THE LEFT FIGURE completely. That is the same person transformed, and
it is a separate image.

IMAGE B shows four characters from the game she belongs to. Match their
STAGING, COLOUR GRADE, LINEWORK and level of detail.

WHO SHE IS

A schoolgirl. That is the whole point of this sprite — she should look
completely ordinary, and slightly tired. Nothing about her should look
powerful or dangerous.

RULES:

1. KEEP HER DESIGN FROM IMAGE A — short dark hair with a magenta streak
   through the fringe and one stray strand standing up, violet-pink eyes, a
   navy school blazer worn open, white shirt, dark red bow tie, navy pleated
   skirt, black knee socks, brown loafers.

2. A SMALL TEAL STAR PIN at her collar. It is the only bright thing on her.

3. SCRAPED KNEES. Both of them, scabbed and recent, and a graze on one shin.
   She has been in a fight and did not change out of her uniform afterwards.
   Draw these clearly — they are the one hint that this is not an ordinary
   schoolgirl.

4. ONE THING IS WRONG, AND IT IS SUBTLE. In her eyes, tiny points of teal
   light sit in the pupils, like small stars very far away. Easy to miss.
   Nothing else about her is strange.

5. POSE. Standing, straight on, eye level, weight on one hip, one hand resting
   on that hip, the other hanging loose. A small closed-mouth smile — pleasant
   and a bit blank, the expression of someone being polite.
   Do NOT draw a T-pose. Do NOT draw a heroic or action pose.

6. COLOUR. Dark and muted like IMAGE B. The blazer and skirt are a deep,
   desaturated navy, nearly black in shadow. The shirt is a dull off-white,
   not bright. The ONLY vivid things are the teal star pin, the magenta
   streak in her hair, and the teal points in her eyes.

7. RENDERING. Clean cel shading, hard-edged shadow shapes, light from the
   upper left. Detail means STRUCTURE — blazer seams and lapels, the pleats
   of the skirt, the ribbing of her socks, the stitching on her shoes. Not
   texture: no speckle, no grain.

8. Taller than wide. Plain flat WHITE background, completely empty. No text,
   no second figure, no arrows.

CHECK: ONE figure only, the school uniform one; no magical-girl elements
anywhere; scraped knees clearly drawn; tiny teal stars in the pupils; the
uniform deep and desaturated, not bright; plain white background.
```

# JUSTARR — PROMPT 1B: transformed state

**Same chat, straight after 1A.**

The key idea: **a starfield is dark with light in it.** Her hair is literally
a galaxy, and the concept draws it as bright pastel. Making it genuinely
dark both lands the cast grade and makes it read more like what it is
supposed to be — a dark figure with things burning on it, which is the house
rule exactly.

```
Now her TRANSFORMED state — the figure on the LEFT of the first image.

Same character, same height, same camera distance and the same floor line as
the sprite you just drew, so the two can be laid over each other.

RULES:

1. KEEP THE DESIGN FROM THE LEFT FIGURE — enormous twin tails, a white and
   magenta armoured jacket with a high collar worn off the shoulders, a dark
   crop top with a teal star across the chest, bare midriff, white shorts
   with a magenta star buckle, armoured plating on both thighs and shins,
   armoured gauntlets, and ROLLERBLADES with magenta wheels. A long ribbon
   trails from her back.

2. THE STARFIELD IS DARK. This is the biggest change from the reference.
   Her twin tails and her ribbon are made of actual night sky — a deep
   near-black indigo, with small bright magenta and teal stars scattered
   through it and a faint band of dust. NOT pastel pink and mint. A starfield
   is dark with light in it, and that is what makes the lights read.

3. COLOUR. Dark and muted like the other characters in this game. The armour
   is an off-white that is grey in shadow, not glowing white. The dark parts
   of her kit are near-black. The ONLY vivid things are the stars in her hair,
   the teal star on her chest, the magenta trim and the wheels.
   Roughly two thirds of her should sit in shadow.

4. IT IS SLIGHTLY TOO CLEAN. Her armour is unmarked and spotless while every
   other character in this game is scuffed and worn — keep it that way, it is
   deliberate. But her KNEES are still scraped, the same grazes as her other
   sprite, showing through gaps in the plating. The costume is perfect and
   the girl inside it is not.

5. HER FACE. Confident, chin slightly raised, a bright closed-mouth smile.
   Her eyes are the same violet-pink, but now the teal stars in her pupils
   are large and clearly visible. She believes she is the hero of this.

6. POSE. Standing on the rollerblades, straight on, eye level, one hand on
   her hip and the other raised with the fingers spread near her shoulder —
   a presenting gesture, like someone who has announced herself.
   Do NOT draw a T-pose. Do NOT draw her skating or in motion.

7. RENDERING. Clean cel shading, hard-edged shadows, light from the upper
   left. Structural detail — armour panel lines, the join of each plate, the
   wheel trucks, the weave of the ribbon. Not texture, no speckle.

8. Same size in frame as the previous sprite. Taller than wide. Plain flat
   WHITE background, completely empty. No text, no second figure, no arrows,
   no sparkle effects filling the background.

CHECK: her twin tails are DARK night sky with bright stars in them, not
pastel; the armour is off-white and grey-shadowed, not glowing; two thirds of
her in shadow; the knees still scraped under the plating; large teal stars in
her pupils; same height and camera as the school-uniform sprite; plain white
background.
```

## Why the knees are in both

They are the join between the two sprites and the tell for what she is. The
costume is immaculate and the girl wearing it is scraped up — the delusion
is tidy, the person underneath is not. It also gives the two sprites a
shared detail to register against.
