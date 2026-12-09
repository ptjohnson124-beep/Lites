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
