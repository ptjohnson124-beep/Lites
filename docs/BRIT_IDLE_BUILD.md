# Brit's idle — built

16 frames, 2910 ms, 16 ANMF, 347x455, top gap 6.6%, loop join 28.30,
median step 23.65.

Brit's own position holds to **0.8px** across the clip while the echo arrives,
performs and leaves.

## The grid was not a grid

Sheet 2 came back with its figures at a **408px pitch inside a 1774px sheet**,
where an even quarter is 443. Cutting on an even four-way split walked the
figure 35px further left in every cell across a row — and the dark-mass
measurement showed it plainly, marching 277 → 241 → 205 → 168 twice, once per
row, while sheet 1 sat steady at ~272.

Left alone this would have been read as Brit sliding, and "correcting" it would
have shifted real content by a growing amount. So `cells()` now finds the
columns with no ink and cuts down the middle of them, falling back to an even
split when the gaps are not clean:

```
SRC_idle_s1.webp: cut on content gaps at [404, 852, 1295]  (even: 444, 887, 1330)
SRC_idle_s2.webp: cut on content gaps at [409, 818, 1226]  (even: 444, 887, 1330)
```

Gap-cut cells are not all the same width, so each is padded to the widest
before registration.

**Both sheets were off**, including the one that looked fine — sheet 1's cuts
are 40px from the even split too. It only read as stable because its pitch
happened to be near-constant.

## Anchoring on the only dark thing in the cell

Brit is the only object in frame with dark pixels: the echo is pale cyan
throughout and her boots are white. So her black hoodie and shorts give an
anchor the echo cannot pollute, where a bbox or a ground-line measure would
swing wildly as a second full figure appears and vanishes beside her.

## The two large steps are the content

Frame 1 → 2 is 132 and frame 13 → 14 is 98. Those are the Chronolite firing
and the echo tearing apart — both meant to be sudden, and both timed at 110 ms
so they snap rather than smear. The CoV of 0.88 is high for an idle and is
simply what a clip that alternates between one figure and two measures at.
