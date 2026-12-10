# Nisal and Brit

Both were already in the tracker before any art existed, and the canon turned
out to describe exactly what the user asked for.

## Nisal Zethra — 166

Two records. As an ally: *"gutter drifter — cyber organs, toxic heart"*, moth
icon, **"Lungs, liver, kidneys and gut are all machine — only the heart is his,
and it is poison."** As a Runnā unit, *"Motel Regular — Good Salvage, Fair
Trades"*, pack icon:

> A scavenger with a schedule you could set a watch to: out at first light,
> back to the motel by evening, every day... **Spends most of his downtime
> rereading old messages from a girlfriend the Cache has no further file on —
> lost to something he can't, or won't, explain.**

So the phone is not a new idea, it is his file. His passive heals the lowest
ally 3% every round — *"reliable as ever"*.

**166** is the "wiry and worn down" option, level with Mika, and the point of
it is that he is not an imposing man. Six and a half heads, lean, narrow.

The cyber organs are deliberately almost invisible: a few ports below the
collarbone in the open collar and a seam on the neck. The shirt covers the
rest. A sprite that opened his torso would spend its whole silhouette on a
detail his own file keeps quiet.

**The blade's parts were corrected from a tight close-up** before sending.
Written from the full concept sheet, the prompt called the things strapped
across the blade "a short spike or rod jutting out sideways". Cropping the
rendered version out and enlarging it shows they are **short dark cylindrical
canisters clamped under four straps**, each strap with a yellow fitting, and
that the two items drawn floating beside the weapon are spare canisters of the
same kind rather than separate components. The haft also carries a pale ribbon
trailing in loose curls, and the receiver has a protruding cylinder, a hooked
lever and a trigger-guard loop. That crop goes in as its own reference image.

This is the Cole-arm lesson applied before it costs anything: describe what a
tight crop actually shows, not what a busy sheet suggests.

**The blade is mid-manifest**, the user's pick of four. Haft and receiver
solid, the lower blade solid, the upper blade fading translucent, the hooked
tip barely there, motes drifting inward. It is also the only light source on
him, which does useful work: a cold glow on a man lit by nothing else.

**The sack** is specified as wider than he is and too heavy to carry, sitting
on the ground behind him with the rope slung over his shoulder and worn into
the shirt. Explicitly not a rucksack — the dragging is the character.

## Brit — 152

*"Chronolite Carrier — Can Erase Time Itself, At A Real Cost"*, level 60,
clock icon:

> ...a Chronolite Soul Engine that's genuinely dangerous — capable, at full
> extension, of erasing her own time or the time of whole areas outright. That
> kind of power carries a real toll: repeated use... has left her mind fairly
> thoroughly scrambled. **Eyes are usually fixed on a time-flux-damaged phone
> rather than the person she's talking to.**

Her spec is called **BRAIN-ROTTED BY THE USE**. Her passive keeps *Time-Flux
Glimpse* on her permanently and rolls random *Disoriented* — *"Brit's eyes go
somewhere the room isn't for a second."*

So the doomscrolling brief needed no invention at all. The Chronolite rot and
the feed rot are the same condition wearing two faces, and the prompt treats
them as one: the phone is **time-damaged**, not cracked — ghosted and doubled,
overlapping clock faces at different angles, a smeared streak like a frame
that never finished. It is the only light on her face.

**152** is the "reads much younger than her level suggests" option, level with
Z. Six heads, so adult proportions on a short frame rather than chibi.

### The expression was mine to get wrong, and I got it wrong

The first prompt pinned her as *"not happy, not sad, not surprised — simply
gone"*, and that is what came back: flat brows, blank eyes, reading as
unamused. It contradicts the first line of her own record — **"a scavenger who
showed up at the motel in a genuinely good mood"**. I read "mind fairly
thoroughly scrambled" as vacant and dropped the good mood, which is the half of
her that makes the other half funny.

She is **cheerfully fried**: delighted by whatever is on the screen, completely
checked out of the room, having a nice time while she is gone. The repaint asks
for a small real smile, bright engaged eyes lit from below, and relaxed slightly
raised brows. The absorption stays — what changes is that she is absorbed in
something she *likes*.

## Nisal's base — take 1, accepted

`sprites/nisal/ref/ACCEPTED_base.webp`. Everything landed first time: the
blade solid at the receiver and fading translucent toward the hooked tip with
motes drifting inward, the four strapped canisters, the ribbon trailing off
the haft, the sack wider than he is with pipe and cable through the tears, and
the cracked screen carrying a blank chat thread.

### The facing question, settled again from the code

Asked whether he should face right, "aren't most sprites like that". He should
not, and the file says so rather than the convention: all four `drawImage`
calls in the tracker are straight blits, source rect to dest rect, and
`ctx.scale`, `ctx.translate`, `ctx.setTransform` and `ctx.save` appear **zero
times** in the whole document. The only `scaleX(-1)` is CSS on a viewport
corner decoration. There is no facing system to face the wrong way for.

It measures well too. His whole-sprite balance is **−0.4%** of width, dead
level, because the sack on one side and the blade on the other cancel. His
body alone leans **+7.2%**, which puts him beside Mr. Stranger at +7.1 and
Kevanna at +6.9, in a cast already spanning −3.6 to +7.1.

Facing right would only pay in a side-view game where sprites turn toward an
opponent. This tracker shows one subject at a time, head-on, with no opponent
in frame.

## Still to come

Idles. Brit's is the interesting one — the user wants trend hand motions, the
"6-7" gesture or similar, which is a two-handed beat and will want her free
hand doing it while the phone hand never moves.
