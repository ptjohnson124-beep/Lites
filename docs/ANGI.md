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
| lime armour | `#A3AC42` | `#A0B43C` `#B4B43C` `#B4C83C` |
| gold arcs | `#DCCB6E` | `#C8C850` `#B4C850` |
| cream fur | `#E3D6C2` | `#C8B4A0` `#F0DCC8` `#DCC8B4` |
| dark skin | `#8C6B55` | `#78503C` `#A08C78` |
| black kit | `#201B17` | `#141414` `#000000` |

**The gold already in her art is the ritualization leaking out.** Her arcs
measure `#C8C850`–`#DCCB6E`; her ritualized `maskColor` is `#E8B13A`. Same
family. The art drawn for her normal state already shows the process she
reversed pushing back through. The sprite is built on that, not on a new idea.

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
| `sprites/angi/ref/angi_prior_state.png` | her normal state, the palette source |
| `sprites/angi/ref/ritual_form_reference_RED.jpg` | the silhouette to recolour; **red is wrong**, it recolours to lime + gold |
