# Angi — ritualized form

Her design is not being invented. Almost all of it is already written into
`tracker/BLACKBOX_MERC_OS.html`; this file is the extraction, so it stops
being re-derived.

## Her unit record

```
name: Angi          role: "Reversed Ritual"      cat: Angel / sub: Artificial
ico: halo           acc: #c9a6ff                 soulEngineType: voidnull
hp 210   pow 18  prec 18  soul 24  def 15  eva 34  atk 20
hz: min 15, max 400, stable 130-300, current 210
weapon: RAM-SPAWNER — Angi's own build (melee, slash)
downQuote: "(halo inverts)"
```

She is a **WINGS virus carrier**, and pairs with Vergil as the *Anomaly Pair*
("two carriers of impossible tech — Abel fragment, reversed ritual").

### The engine — why she is boss-adjacent

> IMPRINT NODE — ANGI/NP-00 "Unmade Engine" (**not a Lite**)
> Form: **no fixed shape. A scar with momentum, not a designed system.**
>
> standard Ritualization overwrites the soul and reshapes the body from the
> inside out. **Angi's reversal inverted this catastrophically** — in fighting
> the process off, her own body **consumed her Soul Engine** as the price of
> coming back. She won. She also doesn't have an engine anymore in any sense
> the rest of the team's engines mean the term.
>
> `fuel: HP, not MF — she spends herself, there is no pool to draw from`
> `active THE_PUSH()  passive DOESNT_STOP()  passive EROSION_PROOF()`
> `ultimate THE_UNMADE_HOUR()`

A fully ritualized Angi is **the thing she won against, finished**. That is the
whole design brief in one line.

### Her ritualized form, already specified

```
"Angi": { form: "Cantor (unimaginable raw power)",
          desc: "a Cantor built from nothing but overwhelming, undocumented force.",
          regenMult: 1.2,
          maskColor: "#e8b13a", maskGlow: "rgba(232,177,58,.5)" }
mask: "UNDOCUMENTED. UNCONTAINED. UNMAKE."
full: "ANGI OUTPUTS. NO RECORD OF WHAT SHE BECOMES EXISTS, OR EVER WILL."
```

**Cantor-Class** in the bestiary: 144Hz, "Seraphic Needle", group *Ritualized*,
level 18, crystal eye, Whisperlink micro-prayers, weakness Overstimulation
Collapse.

### Her two states in play

`angiAllOut` drives a bar in the unit card: **HOLDING BACK** at 35%, slate
`#5a6f85` — **ALL OUT** at 100%, red `#ff6b70`. Her barks are cheerful and
apologetic ("Oops. Sorry! Kind of.", "I did NOT mean to hit that hard—"), which
is the point: the ritualized form is her with nothing held back.

### Crowned

The bestiary already contains an **"Antenna-Crowned Cantor"**. The reference
mecha has exactly those trailing antennae, so the crowned state is named and
described before it is drawn.

## Measured palette

From `sprites/angi/ref/angi_prior_state.png`, magenta backdrop masked out:

| element | mean | dominant buckets |
|---|---|---|
| lime armour | **`#B4DC28`** (original) | filtered edit reads `#A0B43C` |
| gold arcs | `#DCCB6E` | `#C8C850` `#B4C850` |
| cream fur | `#E3D6C2` | `#C8B4A0` `#F0DCC8` `#DCC8B4` |
| dark skin | `#8C6B55` | `#78503C` `#A08C78` |
| black kit | `#201B17` | `#141414` `#000000` |

**CORRECTION.** An earlier version of this file claimed the gold arcs in her
art were the ritualization leaking out of her, on the grounds that they match
the ritualized `maskColor` `#E8B13A`. That does not hold. Those measurements
came from `angi_prior_state.png`, which is an **edited** version of the art
carrying a warm filter and added glitch fragments. Measured on the true
original (`angi_ORIGINAL_art.jpg`), there are **no gold arcs at all** — the
gold detector returns the lime green back at 32% — and the lime is a far more
saturated neon.

| | true original | the filtered edit |
|---|---|---|
| lime | **`#B4DC28`** | `#A0B43C` |
| gold arcs | none | `#C8C850`–`#DCCB6E` |

Use `#B4DC28`. It was a nice theory about somebody's filter.

Her tracker accent `#c9a6ff` is not missing from the art either — it is the
violet iridescence on the visor.

## The rule ritualization follows in this world

From the existing art, not from theory. **Evie idle** is a grey, dead-eyed
chibi; **Evie ritualized** is a formal black suit with vivid blue-magenta hair
and *a CRT television showing colour bars where her head should be*; **Evie
crowned** is the same with the screen torn to static and a doll in her arms.

Ritualization does not mean "the same character, glowing". It **overwrites the
person with a symbol**. That matches the engine text exactly — *reshapes the
body from the inside out*.

The **G:Wings Husk** shows the other end: a flat black de-featured silhouette,
red speckling, torn render-fragment wings, a red mark where a halo would be.
*"Barely holding a shape."*

So Angi's ritualized form keeps only what proves a person was there — her
cream-white hair, what is left of her fur coat, and her arcs — and replaces
everything else. Her inverted halo carries the meaning.

## Build order

1. ritualized base sprite ← current
2. ritualized idle
3. prior-state base + idle (**the transformation is gated on this**; she has no
   sprite at all yet and is not in CAST)
4. transformation clip — note `transform` is not one of the roles the feed
   knows, so it packs fine but needs wiring before it will play
5. crowned (Antenna-Crowned Cantor)

## Reference files

| file | what it is |
|---|---|
| `sprites/angi/ref/angi_ORIGINAL_art.jpg` | **the true original — use this for palette and detail** |
| `sprites/angi/ref/angi_prior_state.png` | a filtered edit of the above; warm cast, added glitch and gold arcs |
| `sprites/angi/ref/take1_prior_base.png` | first generated base sprite; rejected, see below |
| `sprites/angi/ref/ritual_form_reference_RED.jpg` | the silhouette to recolour; **red is wrong**, it recolours to lime + gold |


## What the original art actually shows

The source piece is titled 羊仙 / **SHEEP FAIRY** / 羊の神, subtitled
*Royal house Internet addiction syndrome* (御宅网瘾综合征). She is a sheep god
who became a gaming shut-in. Angi keeps all of it: **horns, sheep-wool hair,
wool coat.**

### The RAM-SPAWNER is a gaming rig, not a gun

This was got badly wrong on the first pass, which described "a melee striking
weapon on a heavy rectangular frame" and produced a generic sci-fi cannon. The
original shows:

- a **giant smartphone** chassis forming the main body — the triple camera
  array and flash are plainly visible on the back
- a **Nintendo Switch** docked into the left side, neon green and pink Joy-Cons
- **PC heatsink panels** in grey and silver
- a **console** at the base
- a lime roll-cage frame over the top with white stripe markings
- heavy black and green cables looping off it and pooling on the floor

The name stops being arbitrary once you see it: **RAM**-SPAWNER. So does her
whole kit — Rising Guard, Heavy Cancel, Guard Break, and *Meter Burn Finish,
"her own added flair, not copied from any game, a technique she wrote herself
once she understood the pattern language well enough."* Her pick quotes are
fighting-game quotes. She is a gamer and her weapon is her setup.

### She fights by playing

She does not swing the rig. She holds the **lime-green controller**; the rig
follows her, tethered by its cables. The fighting stance and the controller are
the same joke, and the mechanics already agree with it.

### The expression is not a grin

The first generated base had her grinning, because the prompt asked for one.
It should be **teeth gritted, jaw clenched** — tension, not delight. Her unit
card runs a bar between `HOLDING BACK` (35%, slate `#5a6f85`) and `ALL OUT`
(100%, red `#ff6b70`). The clenched jaw *is* the holding back. Her cheerful,
apologetic barks are what she sounds like with it held.
