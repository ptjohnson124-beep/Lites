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

---

# The idles

All six bases came back accepted. They are in `sprites/hostiles/base/`.

## Acceptance check on the bases

`CAST_PROPORTIONS.md` calls the colour count at 800px the cheapest test for a
new sprite, and two of the six tripped it:

| | all colours | above 0.05% area | above 0.2% area |
|---|--:|--:|--:|
| cantor_loom | **125** | 57 | 28 |
| cantor_bloom | 210 | 48 | 21 |
| cantor_hooked | 295 | 69 | 44 |
| cantor_spire | 317 | 38 | 17 |
| choir_husk | 349 | 38 | 19 |
| error | **1701** | 44 | **12** |

Both flags are false. `cantor_loom` at 125 is under the cast's 150 floor
because its own prompt told it to stay in a narrow olive band, so that is the
brief working rather than failing. `error` at 1701 is nearly three times the
cast's worst and looks alarming until the count is taken by AREA: it has 44
colours covering more than 0.05% of the sprite and only 12 above 0.2% — the
fewest meaningful colours of all six. The other 1650 are anti-aliasing fringe
along the boundaries between its flat blocks, and it has a great many such
boundaries by design. The raw count is the wrong measurement for a sprite
built out of high-contrast flat fills.

## Six movement vocabularies, deliberately sharing none

The brief was the same for all six — creepy, deranged, uncanny, glitch-filled
MECHANICAL movement, with an odd frequency around them — and a brief that
uniform is exactly how the base prompts collapsed into each other the first
time. So no two idles are allowed to be wrong in the same way:

| | what is deranged about it | the frequency around it |
|---|---|---|
| Error | parts refresh on different schedules — head every cell, arms every four, colour blocks reassigning | hard white rings stepping outward from the halo |
| Cantor, loom | the body is dead weight; the conduits breathe out of step and lift it | flat bands crawling down its body, stopping dead at its outline |
| Cantor, bloom | every petal has three openings and only cuts between them, each on its own count | red rings contracting **inward**, the one reversed direction |
| Cantor, spire | a mechanism ticking a count — head clicks, crown retracts in sequence, one hand counts | the red ring is a 40-segment dial ticking the other way |
| Cantor, hooked | strain, fail, reset, forever; the jaw runs separately | blue line-ends sweeping like gauge hands; the eye-slot scans |
| Choir Husk | the silhouette keeps being redrawn as a different person | the ray burst is a travelling wave, lengths only |

Measured over the movement, frequency and frame-by-frame sections — the
locked/refusal scaffolding is a pipeline requirement and is meant to be shared
— the worst overlap between any two is **0.17**, against 0.30 for the base
prompts, and each carries 44 to 61 words appearing in no other.

Two rules are in every one of the twelve because they are what "glitch" has to
mean here. Nothing eases or travels through intermediate positions: every
change is a hard cut between held poses. And no digital-glitch decoration —
no scanlines, RGB split, pixel-sorting, static or datamosh — because the
wrongness has to be in how the body behaves, not in the picture of it.
Decoration would also be unkeyable and would wreck the colour count.

Each one also gets something that pointedly does NOT move, so the motion has
something to read against: the loom's arms never lift, the bloom's strands are
identical in all sixteen cells, the spire's left arm is dead, the hooked one's
chain never swings.

Sheets are `docs/hostile_idle_<key>_SHEET1.txt` and `SHEET2.txt`, generated by
`tools/gen_idle.py` and its two companions so the shared skeleton is written
once. Sheet 2 takes sheet 1 back as IMAGE C — the lesson from Brit, whose two
halves were drawn in separate sessions and did not match, costing four bridge
cells to repair.

## Built

| | cell | unit | BODY | footprint | frames | length | loop join | median step |
|---|---|--:|--:|--:|--:|--:|--:|--:|
| Error | 77x199 | 90.0 | 178.0 | 182.5 | 16 | 2500 ms | 23.35 | 49.64 |
| Wire-Bound Cantor | 88x198 | 66.4 | 200.0 | 254.1 | 16 | 3240 ms | 11.55 | 18.43 |
| Ichor-Bound Cantor | 92x199 | 80.6 | 204.9 | 209.3 | 16 | 3800 ms | 4.63 | 7.58 |
| Crowned Cantor | 93x198 | 69.5 | 213.1 | 242.8 | 16 | 2880 ms | 26.89 | 43.16 |
| Cantor Husk | 114x197 | 62.3 | 195.9 | 269.4 | 16 | 3480 ms | 11.77 | 16.73 |
| Choir Husk | 89x198 | 75.9 | 185.1 | 222.3 | 16 | 3880 ms | 23.06 | 50.83 |

### The 25-45 band does not apply to these

Every other clip in the project is paced motion, so its silhouette step sits
in a band and a join outside that band is a pop. These are built from hard
cuts on purpose: a step of 50 is the brief, not a defect, and the Error and
the Choir Husk run medians near that with single steps over 100 where a limb
reassigns or the silhouette becomes somebody else.

So the test used here is whether the JOIN is an outlier **against the clip's
own motion**. By that test exactly one was wrong — the Error, joining at 99
against a median of 50, which was also its largest step anywhere. Nothing
about frame 1 is special in an idle that runs forever, so each clip was simply
cut somewhere quieter. All six now join below their own median:

    error  99.04 -> 23.35    spire 56.19 -> 26.89    husk  38.42 -> 23.06
    loom   21.51 -> 11.55    hooked 20.23 -> 11.77   bloom  7.69 ->  4.63

### Pinned by body, not by footprint

Four of the six carry a large effect field, so their ink bounding box is a bad
measure of how big the creature is: the Cantor Husk's chain runs off the top
of the frame, the Wire-Bound Cantor's conduits arc above its head, the Choir
Husk's rays reach past its skull. Measuring the rows that carry real mass
(at least 22% of that frame's widest row) separates creature from field —
73% of the bbox for the hooked Cantor, 83% for the husk, against 98% for the
Error, whose rings sit inside its own vertical span.

Each is pinned so that measured BODY hits its target, which is the convention
`CAST_PROPORTIONS.md` already sets for Vergil's axe. Their cells are
correspondingly tall and their ratios correspondingly high; that is expected
and is not a reason to shrink them.

The spire is pinned at **213, not the 222 proposed above**, so it stays under
Angi at 215.5 and the note that she is the tallest character stays true. That
was the user's call to make and they have not made it; 213 is the option that
breaks nothing, and the single number is trivial to raise.

### Which units these claim

Keys are matched against unit NAMES by the feed, longest key first, so the
keys are the mapping. Simulated over every name in the tracker that can become
a unit — 3151 of them, including the variants blocks, which are a different
record shape from the main roster and were missed by a first pass:

| sprite | key | claims |
|---|---|---|
| Error | `error` | Anchor / Cadence / Static / Verse Error, Char—Error, Zalir |
| Wire-Bound Cantor | `wire-bound cantor` | Wire-Bound Cantor Husk |
| Ichor-Bound Cantor | `ichor-bound` | Ichor-Bound Tendril Cantor |
| Crowned Cantor | `crowned cantor` | Scripture-Smith, Antenna-Crowned Cantor |
| Cantor Husk | `cantor husk` | Cantor Husk |
| Choir Husk | `choir husk` | Choir Husk — Turret Crew |

Three units moved off the generic Temper Husk art and onto Cantor or Choir
art, which is what they are. Nothing else changed hands.

**`g:angel` was considered and rejected.** As a category fallback it would
have handed one specific elite machine to 66 unrelated Angels, Cain among
them, who wears a child's body. A category key is only right when the art is
genuinely generic for that category, and a redesigned heavy Cantor is not.
