# Generic hostile sprites

Category sprites, each standing in for any hostile of that type that has no
sprite of its own — the same role `wingshusk` and `verdant echo` already play.
Prompts are `docs/hostile_*_prompt.txt`, references in `sprites/hostiles/ref/`.

## One prompt per reference image, each in its own chat

The first pass wrote FOUR prompts for SIX references, because two references
were wire-bound Cantors and two were elites, and bundling each pair under one
prompt looked like the economical reading. It was the wrong one twice over.

A prompt that attaches two references asks the model to average them, and that
is what came back: siblings that were supposed to be two different hostiles
arrived looking like the same hostile drawn twice. The references themselves
are nothing alike — `cantor_wired_a` is a matte olive hunch inside a loom of
arm-thick ribbed conduit, `cantor_wired_b` is a black lacquer bloom with red
filament cores over a white fluted lower body — so averaging them threw away
most of what each one was for.

So: SIX prompts, one per image, each sent in a chat of its own with only its
own reference attached. Each opens by naming its sibling and stating what it
must NOT look like, and each carries a `WHAT MAKES THIS ONE ITSELF` block of
five structural commitments given as structure rather than as impression.

| reference | prompt | the one-line difference |
|---|---|---|
| `error_forms.png` | `hostile_ERROR_prompt.txt` | a failed render of a person |
| `cantor_wired_a.jpg` | `hostile_CANTOR_WIRED_LOOM_prompt.txt` | matte olive, broad, hangs in a conduit loom |
| `cantor_wired_b.jpg` | `hostile_CANTOR_WIRED_BLOOM_prompt.txt` | black lacquer bloom, red cores, white fluted base |
| `cantor_elite_a.jpg` | `hostile_CANTOR_ELITE_SPIRE_prompt.txt` | stands tall, bladed plate, broken-ring crown |
| `cantor_elite_b.jpg` | `hostile_CANTOR_ELITE_HOOKED_prompt.txt` | kneels under a hook, olive plate, blue conduits |
| `choir_husk.jpg` | `hostile_CHOIR_HUSK_prompt.txt` | flat black absence, acid-green ray burst |

Measured on the design sections only — the framing and background boilerplate
is meant to be shared — the worst vocabulary overlap between any two of the
six is 0.30, and it falls on exactly the two sibling pairs, where the family
words (conduit, halo, husk, Cantor) *should* be shared. Every prompt carries
between 54 and 79 words that appear in no other.

## Angelic features, and the rendered state of being

Both were missing from the first pass, and both are in the tracker's own
records rather than being invented here. Errors and Cantor Husks are
`cat:"Angel"`, with `ico:"halo"`; the Error elites are `sub:"Error Phantom —
Cadence / Verse / Static"`, `virtualized:true`, carrying an `exoName` of
`"Borrowed Wavelength"`; and `Char—Error….Try Again` is described as

> *"A presence the Cache can only half-render, the same way it half-renders
> itself."*

So every one of the six now gets an ANGELIC block and a RENDERED STATE OF
BEING block, and neither is the same twice — a shared paragraph would have
reintroduced exactly the sameness the split was for:

| | the angelic part | what does not finish rendering |
|---|---|---|
| Error | halo rendered as flat white spike geometry; wing stubs with no wings | a limb stops on a clean flat edge; placeholder colour blocks; bar-ribs |
| Cantor, loom | the two heaviest conduit arcs ARE the wings; a halo of bolted collars | below mid-shin the legs drop to bare silhouette |
| Cantor, bloom | four petals as two wing pairs; halo displaced to a red circle on the sternum | the white fluted lower body is placeholder geometry, cut square |
| Elite, spire | crown is a halo snapped apart and splayed; six wing-frames, no membrane | the spars continue as dashed line and stop |
| Elite, hooked | the halo ring is what the hook lifts it by; four folded plate wings | conduits end as a flat line in open air |
| Choir Husk | the ray burst is the corona; one whole green circle inside it | the body is never rendered at all — outline only |

The Choir Husk is the one figure allowed to break the cast's flat-cel rule,
and only in one direction: flat colour with NO interior line work, because a
person-shaped absence that shows a single mark inside the black stops being an
absence.

## What the tracker already says they are

Each prompt is written off the unit's own record rather than off the reference
image alone:

**Error** — `Fractal`, lvl 12, mass deployment, icon `prism`:
> *"a torn-off piece of the Choir Storm, rendering wrong where a body should
> hold shape"* … *"A shard of choir-static given just enough shape to stand —
> limbs that don't finish rendering."*

That last clause is drawn literally: **at least one limb ends in an unrendered
stump.** The elites in the same family are `Cadence Error` (lvl 25, *"gets the
rhythm right and the person wrong"*) and `Anchor Error` (lvl 35, *"the one that
already found the real one, and has been hauling since before anyone
noticed"*), so the generic has to read as a failed render of a *person*, not as
a creature.

**Wire-Bound Cantor Husk** — lvl 24, icon `halo`:
> *"a Cantor husk grown through the scrap barricade — summoned when somebody
> touches the wire"* … *"The wiring the barricade absorbed finished the
> sentence the husk was started on."*

So the cables are not restraints, they are **what finished it**, and the prompt
says so: they plug into hard couplings set in its shoulders and ribs, and they
hold it up — feet barely weighted, heels lifted.

**Choir Husk** — from the variants block:
> *"what a storm leaves where a person was standing: the shape of them,
> rendered out of choir-static."*

Hence a flat black silhouette with ragged edges and no interior detail at all:
a person-shaped **absence**, with the signal bursting out of where the head
should be. The related `Glitch Husk` line — *"the signal keeps trying to finish
a sentence it started decades ago"* — is what the loose curling strands among
the rays are for.

## The elites are redesigns, not copies

Both elite references are organic and painted, and the instruction for both
was to **redesign them machine-like**. Each prompt therefore takes only
silhouette and attitude from its image and refuses the rest by name: no bone,
no chitin, no horns, no spines growing from flesh, no veins, no sinew, no
weapon. What both keep is the **conduits** from the plain Wire-Bound Cantor,
which is what makes them read as that family's heavy versions rather than as
unrelated monsters.

They are then pushed apart along every axis that survives at sprite size:

| | SPIRE (`cantor_elite_a`) | HOOKED (`cantor_elite_b`) |
|---|---|---|
| stance | stands, reaching up | kneels on one knee |
| silhouette | narrow vertical spike | low and wide, wings dragging |
| palette | graphite + red filament | olive plate + blue conduits, no red |
| head | bladed mask, one red slot | long jaw, milled teeth, one green eye |
| wings | six bare frames, no membrane | four folded plate wings, slack |
| halo | a ring snapped apart into the crown | a whole ring, used as a lifting point |

The hook pays off the plain version's "the cables hold it up" at a larger
scale: the halo is the thing it gets hung by.

## Heights — proposals, set at pack time

The hostile band currently runs Wings Husk 181.4, Guise 185.4, Ralkis 190.6,
Neven 194.2, Husk 200.1, Angi 215.5, M.C.P. 228.5.

| | proposed | why |
|---|---|---|
| Error | 178 | six heads, emaciated — the smallest of the six |
| Wire-Bound Cantor, loom | 200 | seven heads counting the conduit arcs |
| Wire-Bound Cantor, bloom | 205 | seven and a half heads, and a deliberately small head |
| Elite Cantor, spire | 222 | nine heads; meant to be the tallest thing on the field |
| Elite Cantor, hooked | 196 | kneeling at four and a half heads, but heavy with it |
| Choir Husk | 185 | an ordinary adult build, six and a half heads |

These are **drawn body heights**, not ratios — see `CAST_PROPORTIONS.md` for
why the two are not interchangeable. Four of the six carry a lot of cell
headroom (conduit arcs, a crown, a ray burst two body-heights wide), so their
ratios will come out high while they draw no larger than the numbers above.
They are set by overriding `unit` after packing and cost nothing to change.

One tension to settle rather than discover: `CAST_PROPORTIONS.md` records
Angi at 215.5 as *"deliberately above every other character and still below
M.C.P."*. A spire elite at 222 sits between them and breaks that sentence as
written. Either the spire comes down to about 213, or the Angi note is
narrowed to the playable cast and the spire is allowed to tower. The second
reads better on the field screen — it is supposed to be a boss silhouette —
but it is the user's call, not one to make silently at pack time.
