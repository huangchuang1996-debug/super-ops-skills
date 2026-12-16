# The Bridge That Fell for a Song — SFX event list and loudness cross-check

Detail for `cues.md` in this directory. This file indexes the exact 358-event SFX list and keeps the loudness cross-check; the event rows themselves live in the five detail files at the end, split by story section so each opens whole. Open a detail file when you need an exact event time, frame, naive/applied level, mix LUFS, or pan, or when regenerating or auditing the mix. The main cue sheet (`cues.md`) keeps the level convention, the ambience beds, the story-beat cues, and the repetitive patterns in summary.

Naive, applied and mix LUFS follow the level convention in `cues.md` under `## SFX`. Frame is on the 30 fps grid, as listed per event in the detail files.

## Loudness cross-check

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -15.0 LUFS
    Threshold: -25.0 LUFS
  Loudness range:
    LRA:         2.6 LU
    Threshold: -35.0 LUFS
    LRA low:   -16.2 LUFS
    LRA high:  -13.6 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Shape of the list

358 events, 0.000–67.413 s, in 36 cue types. Three repeating patterns carry 281 of them: `stroll_step` ×147, `stomp` ×78 and `deck_flex` ×56. Five ambience beds (`amb_day`, `amb_water`, `amb_golden`, `amb_bank`, `amb_town`) are integrated levels, listed with the one-off cues below. The loudest events are `bolt_snap`, then `splash_big` (exact levels in the one-off table below).

Multi-event cues (applied range across the cue's events; exact per-event time, frame, description, levels and pan are in the detail files):

| cue | count | time s | naive LU | applied LU | pan |
|---|---|---|---|---|---|
| `stroll_step` | 147 | 62.021–67.413 | −9 | −25.0 to −20.9 | −0.38 to +0.64, by stroller position |
| `stomp` | 78 | 0.000–57.500 | −8 | −27.0 to −11.5 | +0.00 |
| `deck_flex` | 56 | 0.000–57.500 | −10 | −29.7 to −17.1 | +0.00 |
| `whoosh_cam` | 14 | 1.600–65.400 | −12 / −11 | −18.0 to −17.0 | +0.00 |
| `swing_squeak` | 9 | 47.628–53.828 | −12 | −25.4 to −18.0 | +0.15 |
| `whoosh_xfade` | 5 | 43.433–62.100 | −12 | −18.0 | +0.00 |
| `sway_creak` | 5 | 43.757–46.614 | −12 | −18.0 | −0.20 / +0.20 alternating |
| `bolt_strain` | 4 | 33.000–34.500 | −12 / −11 / −10 / −9 | −18.0 to −15.0 | −0.15 |
| `swing_push` | 4 | 48.790–53.440 | −14 | −20.0 | +0.10 |
| `bolt_tick` | 3 | 34.310–34.570 | −14 | −20.0 | −0.15 |
| `groans` | 3 | 40.420–42.700 | −12, then −18 / −18 | −18.0, then −24.0 | +0.00 |
| `hammer_swish` | 3 | 59.700–61.600 | −20 | −26.0 | +0.30 |
| `hammer` | 3 | 59.790–61.690 | −5 / −5 / −4 | −11.0 / −11.0 / −10.0 | +0.30 |
| `bolt_land` | 2 | 35.550–35.670 | −16 | −22.0 | −0.50, then +0.10 |

One-off cues and beds, exact (descriptions are in the detail files; beds marked integrated):

| time s | cue | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|
| 0.000 | `amb_day` (bed, integrated) | −30 | −30.0 | −45.4 | +0.00 |
| 0.000 | `chain_groan_hook` | −10 | −16.0 | −31.4 | −0.30 |
| 4.333 | `crowd_murmur` | −10 | −16.0 | −31.5 | +0.00 |
| 4.333 | `flash_whoosh` | −5 | −11.0 | −26.4 | +0.00 |
| 7.600 | `crowd_cheer` | −6 | −12.0 | −27.5 | +0.00 |
| 16.000 | `bounce_first` | −10 | −20.0 | −35.4 | +0.00 |
| 28.900 | `chain_groan` | −6 | −12.0 | −27.4 | −0.35 |
| 29.950 | `chain_groan_swell` | −4 | −10.0 | −25.4 | −0.35 |
| 34.620 | `bolt_snap` | +0 | −6.0 | −21.4 | −0.20 |
| 34.620 | `chain_whip` | −4 | −10.0 | −25.4 | −0.40 |
| 34.870 | `column_halt` | −16 | −22.0 | −37.5 | +0.00 |
| 35.800 | `timber_tear` | −6 | −12.0 | −27.4 | +0.10 |
| 36.950 | `amb_water` (bed, integrated) | −19 | −19.0 | −34.4 | +0.00 |
| 36.950 | `fall_air` | −8 | −14.0 | −29.4 | +0.00 |
| 36.950 | `splash_big` | −2 | −8.0 | −23.4 | +0.00 |
| 36.950 | `wood_crack` | −4 | −10.0 | −25.4 | +0.00 |
| 36.970 | `oofs` | −4 | −10.0 | −25.4 | +0.00 |
| 37.050 | `debris` | −12 | −18.0 | −33.4 | +0.00 |
| 43.300 | `amb_golden` (bed, integrated) | −29 | −29.0 | −44.4 | +0.00 |
| 57.700 | `amb_bank` (bed, integrated) | −26 | −26.0 | −41.4 | +0.00 |
| 61.950 | `amb_town` (bed, integrated) | −29 | −29.0 | −44.4 | +0.00 |
| 62.000 | `town_murmur` | −11 | −17.0 | −32.6 | +0.00 |

## Detail Files

All five are in this directory (`templates/audio/`); open the one covering your time range with `muse.read`:

- `cues-sfx-events-01-hook-town-march.md` — events 1–48, 0.000–14.800 s: hook, town and march, including `amb_day`, `chain_groan_hook`, `flash_whoosh`, `crowd_murmur` and `crowd_cheer`.
- `cues-sfx-events-02-bounce-groan-bolt.md` — events 49–142, 15.000–34.570 s: bounce, groan and bolt strain, including `bounce_first`, `chain_groan`, `chain_groan_swell`, `bolt_strain` ×4 and `bolt_tick` ×3.
- `cues-sfx-events-03-snap-water-sway-swing-rule.md` — events 143–208, 34.620–62.000 s: snap, fall, water, sway, swing, golden march2 and the sign-nailing rule, including `bolt_snap`, `splash_big`, the `amb_water` / `amb_golden` / `amb_bank` / `amb_town` beds and `hammer` ×3.
- `cues-sfx-events-04-stroll-steps-a.md` — events 209–283, 62.021–64.654 s: first half of the tourist `stroll_step` events, plus the 62.100 s crossfade and 63.500 s camera whoosh.
- `cues-sfx-events-05-stroll-steps-b.md` — events 284–358, 64.756–67.413 s: second half of the tourist `stroll_step` events, plus the 65.400 s ending camera whoosh.
