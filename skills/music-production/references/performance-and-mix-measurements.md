# Performance and mix: measurements

Measured detail behind [performance-and-mix.md](performance-and-mix.md). Open when a number in that document needs its test piece, its table, or its limits — for example before quoting a piano's brightness, checking whether a bus moved more than this skill's test pieces did, or deciding whether a measured value is a bound. A number here is a measurement on the piece or signal named, not a norm for other pieces.

## Dynamics, legato, and deviation

- Sustained parts on a bank with dynamic layers (`vsco`, `vsco_extra`, `cello_bigcat`): in a selfcheck instrument with a soft sine take and a bright take, a `performance.dynamics` crescendo from velocity 40 to 127 took the spectral centroid from about 490 to 1550 Hz.
- Crossfade legato enters each slurred note past its recording's attack. On takes that swell in over 300 ms, the level at a slurred note change dipped at most 3–4 dB, against 11–16 dB when every note was attacked.
- `musiclib.expression` with `drift='time'` and with `drift='notes'`, measured on a steady sixteenth-note hi-hat, give the same statistics: timing deviation 2.9 ms; correlation +0.64 between neighbouring notes, +0.45 a beat apart and +0.27 two beats apart.

## Levels and the low end

- A kit, hats or a shaker levelled by `peak` instead of `active_rms` sat 15 to 30 dB too low in the pieces of 0.8.0 read for this,, because one crash or one hard hit took the level.
- In one test piece a near-sine additive sub (three harmonics, low-pass 120 Hz, following the bass line, folded into E1–D♯2) raised the chorus share below 60 Hz from about 1% to 12–15% of the power, where a mix-only revision had moved it by less than one point.

## A bright pop piano: the measured table

The same figure (a C5–E5–G5 chord and eighths up to C6) on every piano in the banks: spectral centroid and the share of energy above 2 kHz at velocity 110, and the centroid at velocity 50 and 110. The table is what each recording measured, not a choice among them: the piano to use is the Steinway ([piano-and-chamber.md](piano-and-chamber.md)), for what the brighter recordings carry beside their brightness.

| Piano | Centroid at velocity 110 | Above 2 kHz | Velocity 50 → 110 |
|---|---|---|---|
| FM piano (`vcsl_keys` 0:4, an electric piano) | 2253 Hz | 36% | 993 → 2253 Hz |
| Upright (`vsco_colors` 0:0) | 959 Hz | 7.6% | 709 → 959 Hz |
| Upright Yamaha (`vcsl_keys` 0:3) | 936 Hz | 6.7% | 713 → 936 Hz |
| Grand Kawai (`vcsl_keys` 0:1) | 820 Hz | 2.7% | 676 → 820 Hz |
| GM Bright Acoustic, Acoustic Grand (default 0:1, 0:0) | 762, 721 Hz | 0.8%, 0.3% | small |
| Grand Steinway B (`vcsl` 0:0) | 747 Hz | 1.1% | 707 → 747 Hz |
| Osiris, dampers down or pedal (`piano_osiris`) | 627–643 Hz | 0% | small |

Past the EQ in the main document, a further +3 dB at 12 kHz on the Kawai at velocity 110 added only 5 Hz of centroid: a piano has little energy that high (0.1% above 5 kHz).

## Brightness: filters, band names, and other engineers

- Genre top ends in Pestana et al. (2013) differed by more than 10 dB between genres, on the slopes the main document lists.
- A two-pole low-pass at 12 kHz takes 3 dB at 12 kHz, 8 dB at 15 kHz and 15 dB at 18 kHz. The sixteen 0.4.0 agent pieces low-passed 45 of their 163 parts at or under 12 kHz, and eight of them every part.
- The names of the bands, in the mixing books Moffat, De Man and Reiss (2022) list: air is 10–20 or 12–20 kHz in five of the nine ranges given (11–22.5, 12–16 and 12–15 kHz in three others, 5–8 kHz in one); clarity 2.5–4 or 2.5–5 kHz in two of four (3–12 and 4–16 kHz in the others); presence lies within 1.5–8 kHz in four of six. In their equalization data, "thin", "clean", "cut", "click" and "tin" went with boosts from 5 kHz up and less low end; "warm", "bass", "boom", "box" and "vocal" with a boost near 500 Hz and the top rolled off.
- No single right value: when eight songs were each mixed by eight engineers (two classes of eight, four songs a class), the mixes' spectral centroids differed strongly between engineers, and processing left every track but the bass guitar and the kick brighter than it was recorded (De Man et al. 2014).

## Stage depth (`mix.depth_m`)

For broadband noise at the centre of the modelled stage, from the first desks to 8 m back the early reflections grow from about 13 to about 6 dB under the direct sound and the reverb send rises about 4 dB; the two capsules receive different reflections (correlation about 0.1), which widens the part. `stage` in the stem receipt reports these numbers for the part as rendered.

## Mastering and the rules of version 2

- A −9 LUFS master at −1.13 dBTP decoded from its MP3 at +0.06 dBTP, which is why the ceiling is −2 dBTP for a master louder than −14 LUFS.
- Saturation at four times the sample rate (version 2): the folded part under three drum buses went from 53–80 dB down to 100 dB down or lower. It is lowered, not removed: a 19 kHz tone at 0.9 of full scale still leaves a fold at 17 kHz about 100 dB under it.
- The lead bus under version 1 took between 1.2 and 8.9 dB from the lead bus's loudness on this skill's test projects, and the lead bus came out between 4.8 dB quieter and 2.8 dB louder than the sum of its stems as they enter it (`buses.level_change_db`).
- Under version 2, on the 27 test projects rendered: of the 21 whose lead bus compresses, the lead bus ended within 0.4 dB of the sum of its parts on 20, and 1.1 dB under on one, a bell line. Those are this skill's test projects, not a bound: another piece can fall outside.
- The lead is compressed less under version 2 than version 1 compressed it on most pieces: its loudest peaks come down by a few decibels (2 to 6 dB on the four pieces where that was read) and the body of the line is left alone.
- The lead compressor's knee is soft, measured on a steady tone as the lead bus sets FFmpeg's compressor: a peak 4 dB or more under the threshold is left alone, one 2 dB under loses 0.1 dB and one 1 dB under 0.3 dB.
- The other buses under version 1: the rhythm and ensemble compressors took at most 1.4 dB on the test projects; the drum bus rises by what its parallel copy adds, up to 2.9 dB. In one finished piece (`bus_level_change_db.json`, each bus against the sum of its stems) the drums gained 2.0 dB from the parallel compression, a piano lead lost 3.3 dB to its compressor, and the other buses moved by less than 0.2 dB.
- The version 2 limiter keeps one steady gain over a low note instead of following the waveform: pushed 6 dB into limiting, a 50 Hz tone came out with its harmonics 115 dB down against 37 dB down from version 1's limiter, and the SMPTE intermodulation test (60 Hz with 7 kHz) read −93 dB against −39 dB.
- `mix.range_lu` lifts each passage under the 95th percentile of short-term loudness by one share of its distance from there; a passage under the 10th percentile rises as one at it. In a selfcheck signal with sections 14 and 8 dB under the loudest: a 14 LU range came down to 8 LU, the softest section rose 6 dB, the middle one 3.5 dB, and the loudest stayed within 0.2 dB.
