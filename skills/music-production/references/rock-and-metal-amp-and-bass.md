# Rock and metal: the amplifier and bass in detail

Detail for [rock-and-metal.md](rock-and-metal.md). Open this when a `mix.amp` receipt, a mute, a tracking choice or a bass level needs the measured numbers behind the guide's starting points. The voices' numbers are this skill's own choices, not measurements of any amplifier, and are starting points to be changed by ear.

## The chain

The chain has the structure the literature gives for a guitar amplifier — gain stages with filters between them, a tone filter, a power stage and a filter for the loudspeaker (Pakarinen and Yeh 2009) — run at eight times the sample rate, as digital distortions usually are (Yeh, Abel and Smith 2007).

A guitar loudspeaker's stated range is about 75 Hz to 5 kHz (Celestion's specifications), and the chain's loudspeaker filter falls away from there: on `crunch`, 8 kHz comes out 18 dB under 2 kHz.

## Two players or four (Herbst 2017a)

Two rhythm guitar tracks panned to the sides are the standard of Herbst's tracks from the 1970s to the 1990s; in his death metal tracks of the 2000s and modern extreme metal tracks of the 2010s, four "seem required" (two parts a side here). The small differences of timing between the takes are "a crucial element" of the layered sound; like sounds on both sides give a balanced wall, unlike ones a wider image. Four tracks are less defined between 500 Hz and 5 kHz than two. Mynett (2017) compares double tracking with quad tracking, two takes per side, for the amplified banks.

## The receipt

`stem_receipts.json`, `amp`, gives `input_peak`: near 1 where the hardest chord drove the chain at its working level, and how much above or below for a part written louder or softer. A line of single notes reads well under 1 (0.37 and 0.45 on two leads rendered here) and needs no correction: for more distortion turn `drive`, not `input_db`.

## Mute damping, measured

The damping's times are this skill's choices, not measurements of a muted guitar. Set beside a published measurement of palm-muted against open playing through distorted amplifiers (Herbst 2017a), the mute on `high_gain` agrees with it within about 3 dB from 250 Hz up; on `crunch` and the cleaner voices it takes more from the top than his average, 4 dB more at 1 to 2 kHz and 15 to 20 dB more at 6 to 10 kHz (measured here on his passage; no published figure for a clean mute was read).

## The `review` line for a part by string

`review` prints one line for the part (`By string, ...`): the notes on each string, the frets used, the muted notes, and the widest stretch of frets between stopped notes that sound together (open strings and dead notes left out). It is a count of the score; nothing is asked, and no fingering is chosen.

## Bass through the amplifier, measured

- Measured here on an 82 Hz tone at the working level: at `drive` 0 the harmonics lie 26 dB under the fundamental, at 0.5 13 dB, at 1 9 dB.
- The levels of `bass_pick` 0:0, `bass_finger` 0:0 and `bass_darkblack` 0:33 into the chain are measured (their hardest single note at the working level), so velocity drives it as on the guitar. `bass_darkblack` has four dynamics: measured here, its notes at velocity 64 peak some 25 dB under those at 127, so they hardly drive the chain.
- Use `bass` for a bass, not a guitar voice: those lower what lies under a guitar's range (on `crunch`, measured here, a soft 41 Hz tone comes out 30 dB under one at 165 Hz).
- The banks' makers do not say whether the basses were recorded from the pickup or from a loudspeaker; the voice was not made for one or the other.

Full citations: [rock-and-metal-studies-and-sources.md](rock-and-metal-studies-and-sources.md).
