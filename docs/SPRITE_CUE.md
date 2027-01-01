# PASS 68 — The Sprite Cue

Play any sprite, any clip, on the stream, on demand. The GM picks; the
stream window shows it full-bleed.

## Using it

**GM console** — a `SPRITE CUE` panel, bottom right. Click the header to
collapse it.

1. Pick a character from the dropdown (all 33 that have sprites, with each
   one's clip count).
2. Click a clip. It plays immediately, in the preview *and* on the stream.
3. `LOOP` / `ONCE` sets the mode, `REPLAY` restarts it, `CLEAR` takes it
   off the stream.

The preview in the panel is drawn by the same code as the stream, so what
the GM sees is what the table sees.

**Stream window** (`#stream`) — a dimmed full-screen overlay fades in with
the figure centred and the name and clip underneath. `CLEAR` fades it out.

## Console

```js
__bb68Api.list()                    // every character with sprites
__bb68Api.clips("dahlia")           // that character's clips
__bb68Api.cue("dahlia","death","once")
__bb68Api.clear()
__bb68Api.read()                    // the current cue
__bb68            // figure sizes, fade, poll interval
```

`cue()` tells you when a clip does not exist and what it used instead:

```
cued vergil / attack  -> no 'attack' clip, fell back to 'idle'
```

## How it works

**Nothing is hooked.** No engine function is wrapped, and the unit does not
have to be fielded. Clips come straight out of the atlases the SPRITE FEED
has already loaded, via `spriteFeed.clipFor`. That call normally resolves a
fielded unit, but `forUnit` matches on an exact name first, so a stand-in
`{name: key}` reaches any cast entry — and `{g: tag}` reaches the faction
sprites. No second atlas loader, no extra memory.

**The channel** is `localStorage["bb_spritecue"]`. The stream already
re-syncs on any `bb_*` write, and this adds its own `storage` listener plus
a 300ms poll, because a storage event between two `file://` windows is not
guaranteed to fire.

**Scaling is by atlas `unit`, never by cell.** A cell is as wide and tall as
the widest and tallest clip packed into it, so fitting cells would draw
Dahlia (unit 73 in a 324px cell) tiny beside Yaviel (unit 108 in a 96px
cell). `unit` is what makes two characters comparable — the same lesson the
field screen learned.

But the unit scale alone overflows: Vergil's cell is 219px against a unit
of 122.5, so at 72% of viewport height his cell renders past the top of the
canvas and his head and axe get cut off. The scale is therefore clamped to
the smallest of the unit target, 92% of canvas height and 94% of width —
comparability when there is room, fit when there is not.

Clips in `once` mode, and any clip the feed marks hold-last (down, death,
ragdoll, ritualized, hearing), clamp on their final drawing instead of
looping.

## Verified

113/113 script blocks parse. GM console and `#stream` both boot with 0
console and 0 page errors. Driven across two live windows: the panel builds
with all 33 characters, a cue from the GM side reaches the stream and draws
241,318 opaque pixels at 1280x800, switching clips follows, and clear hides
the overlay. Crop-checked by ink bounding box on vergil/idle, dahlia/death,
kevanna/idle and yaviel/idle — all four fully inside the frame on every
edge.

## Note

Vergil has only two clips, `idle` and `paranosis`. Several of the cast are
thin like this; the dropdown shows each one's count, so it is visible before
you cue.
