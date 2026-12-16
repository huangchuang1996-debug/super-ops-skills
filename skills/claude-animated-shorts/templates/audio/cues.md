# The Bridge That Fell for a Song - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

This sheet is the worked example for the audio templates in this directory: how loud the voice sits over the bed, how the music is mapped to the story, and how SFX levels are set. The exact 358-event SFX list is in the detail file below.

## Files

| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 3,240,000 samples = 67.500 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)

- Integrated **-15.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.6 LU, max momentary -9.0 LUFS, max short-term -12.5 LUFS
- Stems: voice -15.4 LUFS, music -25.8 LUFS, sfx -29.1 LUFS (voice gain +1.20 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 1.45 dB, active (>0.1 dB) on 3.53 % of samples, >0.5 dB on 0.63 %
- An ffmpeg ebur128 cross-check agrees: integrated -15.0 LUFS, LRA 2.6 LU (low -16.2, high -13.6), true peak -1.2 dBFS. Full output is in the detail file.

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)

bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

The voice stays 8.2-11.6 LU over the bed in every section except water (18.1 LU, where the music has stopped), and the speech median margin is 7.5 LU or more everywhere.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook (1) | 0.00-4.33 | -15.4 | -25.2 | -28.7 | -23.6 | 8.2 | 8.4 | 0.7 |
| town (2) | 4.33-9.43 | -15.5 | -25.7 | -29.6 | -24.2 | 8.7 | 9.6 | 2.5 |
| march (3) | 9.43-14.80 | -15.8 | -25.9 | -31.2 | -24.8 | 9.0 | 7.5 | 2.4 |
| bounce (4-5) | 14.80-21.43 | -15.4 | -25.6 | -32.0 | -24.7 | 9.2 | 8.7 | 4.6 |
| whistle (6) | 21.43-27.43 | -16.0 | -25.5 | -30.7 | -24.3 | 8.4 | 9.0 | 2.6 |
| groan (7) | 27.43-32.90 | -14.0 | -24.6 | -27.2 | -22.7 | 8.7 | 9.9 | 2.3 |
| snap+fall (8) | 32.90-37.80 | -15.1 | -29.0 | -24.3 | -24.2 | 9.1 | 9.0 | 2.6 |
| water (9-10) | 37.80-43.43 | -15.6 | -59.7 | -33.7 | -33.7 | 18.1 | 17.2 | 12.1 |
| sway (11) | 43.43-47.03 | -15.3 | -27.5 | -35.8 | -26.9 | 11.6 | 11.1 | 7.4 |
| swing (12) | 47.03-54.00 | -15.7 | -27.3 | -36.1 | -26.7 | 11.0 | 10.5 | 5.1 |
| march2 (13) | 54.00-57.83 | -15.2 | -25.7 | -31.8 | -24.8 | 9.6 | 9.8 | 5.9 |
| rule (14) | 57.83-62.10 | -14.3 | -26.5 | -28.7 | -25.0 | 10.7 | 10.3 | 1.1 |
| tourists (15) | 62.10-67.50 | -15.4 | -26.3 | -26.8 | -23.6 | 8.2 | 7.5 | 1.0 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)

Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, town -10.5, march -10.0, bounce -10.0, whistle -9.5, tension -10.0, sway -12.0, swing -11.5, march2 -10.5, rule -11.5, tourists -11.0. Applied section gains (dB): hook -7.6, town -3.2, march -6.8, bounce -7.1, whistle -6.0, tension -6.2, sway -7.2, swing -6.5, march2 -4.9, rule -3.4, tourists -7.2, dropout -6.2.

Rides (music only, dB): 3.65-4.30 s -3.0, 26.95-27.36 s -2.0, 32.20-32.77 s -4.0, 61.25-61.98 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them. The hook's last two footfalls (3.5, 4.0) are also 3 dB lower in the SFX for '...walking across it.'

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-4.3 under 'across it.' |
| 4.33 | 130 | Bb button + light clash exactly on the white flash (frame 130), then the band is gone |
| 5.00 | 150 | story: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 9.00 | 270 | full band: theme A3-A8 (cymbal), boots are the bass drum |
| 15.00 | 450 | tuba switches to bouncing octaves as the bridge starts bouncing |
| 21.00 | 630 | vamp bar, no melody: room for 'Somebody starts whistling' |
| 22.25 | 668 | solo whistler: 3-note pickup D-Eb-F into theme A on 23.0 (in Bb, on the beat) |
| 23.75 | 712 | the column joins the whistling (8 more whistlers by 24.75) |
| 29.22 | 877 | whistlers falter one by one (pitch droops, 29.2-29.7): faces turn nervous |
| 29.50 | 885 | tension: F7 pedal, tuba eighths, snare drive |
| 31.00 | 930 | chromatic climb F7 - F#dim7 - Gm - G#dim7, glock ticking 16ths, snare roll crescendo |
| 33.00 | 990 | DEAD STOP on 'Then,' - music silent through the bolt, the drop and the two-feet-deep joke |
| 43.43 | 1303 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes pendulum on each sway extreme (84 bpm) |
| 47.24 | 1417 | music-box waltz (116 bpm, 3/4): one bar per swing cycle, pizzicato oom-pah-pah |
| 48.79 | 1464 | pushes 48.79 / 50.34 / 51.89 / 53.44 = downbeats (tiny triangle ting), melody climbs each bar |
| 53.62 | 1609 | music-box run up 'higher and higher' into the march |
| 54.00 | 1620 | march returns soft and golden, 6 whistlers, theme A1-A2 |
| 58.85 | 1766 | snare roll pp-mf into the rule |
| 59.79 | 1794 | brass stab Bb + timpani on hammer blow 1 ('rule'), F on blow 2 ('Never'), Bb + cymbal on blow 3 ('step') |
| 62.00 | 1860 | relaxed tourist version: swung, laid-back vibes melody, walking pizzicato bass, brushes |
| 67.00 | 2010 | final Bb chord on 'tourists' (66.72-67.24), rings out, faded to silence at 67.5 |

## SFX

Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -15.4 LUFS integrated). Column sounds also get the camera-distance low-pass and more valley reverb.

358 events in all, 281 of them in three repeating patterns. Exact time, frame, naive/applied level, mix LUFS and pan for every event are in the detail file.

Repeating patterns:

- `stomp` x78 (0.00-57.50 s, on the 0.5 s footfall grid): 74 boots in step, naive -8 LU. Applied level follows camera distance and a stomp multiplier that grows with the bounce (x1.00 in the town/march, up to x1.50 by the snap; hook starts at x1.41). Far town shots (51-80 m) sit at applied -27.0 LU; the closest shots reach -11.5 LU. The hook's last two footfalls (3.5, 4.0 s) are 3 dB lower, for '...walking across it.'
- `deck_flex` x56 (0.00-57.50 s, paired with footfalls once bouncing): deck flex whump + plank creak + hangers, naive -10 LU, scaled by bounce amplitude (0.02 at 15.5 s growing to 0.54 at 34.5 s; hook 0.34-0.49; march2 0.16-0.24).
- `stroll_step` x147 (62.021-67.413 s): tourist footsteps, out of step, 24 strollers at their own pace each, naive -9 LU, applied about -21 to -25 LU, panned with each stroller's position.
- `whoosh_cam` x14 (1.60-65.40 s, naive -11 or -12 LU, applied -17.0 LU, the two hook push-ins -18.0) and `whoosh_xfade` x5 (43.433-62.100 s, naive -12 LU, applied -18.0 LU): camera moves and crossfades.
- `sway_creak` x5 (43.757-46.614 s): the bridge sways by itself at 0.7 Hz, a long soft creak at each extreme, pan alternating -0.20 / +0.20.
- Swing: `swing_push` x4 at 48.79 / 50.34 / 51.89 / 53.44 s (hands on the back + chain jingle, naive -14 LU) and `swing_squeak` x9 (47.628-53.828 s, naive -12 LU), louder as the arc grows from 6 to 50 degrees.

Ambience beds (integrated, not reduced):

- `amb_day` at 0.00 s, -30 LU: daytime valley air - breeze, river below, sparrows, tower flags (shots 1-8).
- `amb_water` at 36.95 s, -19 LU: river right around the soldiers sitting in it - flow, babble, lapping, sloshes, drips (shots 9-10).
- `amb_golden` at 43.30 s, -29 LU: golden-hour calm - soft breeze, blackbird phrases, faint crickets, distant river (shots 11-13).
- `amb_bank` at 57.70 s, -26 LU: river bank - river close by, breeze, sparrows (shot 14).
- `amb_town` at 61.95 s, -29 LU: town day air on the rebuilt bridge - breeze, sparrows, flags, river (shot 15).

Story beats (naive LU in brackets):

- Hook and town: `chain_groan_hook` at 0.00 s (-10, pan -0.30), chains groaning under the bouncing column; `flash_whoosh` at 4.333 s (-5), reverse swell into the white flash (frame 130) + soft low whoomp; `crowd_murmur` at 4.333 s (-10), townsfolk on both banks, ~22 voices with a few early hurrahs; `crowd_cheer` at 7.60 s (-6) on 'pride of the whole town' - hurrahs, kids, applause swell.
- Bounce and groan: `bounce_first` at 16.00 s (-10), first big flex 'boing' + long plank groan as the bridge starts bouncing (faces react 16.17); `chain_groan` at 28.90 s (-6, pan -0.35), suspension chains groaning, rising in pitch and strength with each footfall until the snap; `chain_groan_swell` at 29.95 s (-4, pan -0.35), chains groan out loud right after the word 'groaning,' swelling on footfalls 30.0 + 30.5.
- Snap and fall: `bolt_strain` x4 at 33.0 / 33.5 / 34.0 / 34.5 s (-12 / -11 / -10 / -9, pan -0.15), the bolt jerks with each footfall in close-up; `bolt_tick` x3 at 34.310 / 34.470 / 34.570 s (-14), metal fatigue ticks; `bolt_snap` at 34.620 s (0, the loudest event, applied -6.0 LU, mix -21.4 LUFS, pan -0.20) - crack + two halves ringing as they fly (Doppler drop) + release thunk + chain jolt; `chain_whip` at 34.620 s (-4, pan -0.40), snapped backstay whips up; `column_halt` at 34.870 s (-16), column stops dead, boots scuff and shuffle; `bolt_land` x2 at 35.550 s (-16, pan -0.50) and 35.670 s (-16, pan +0.10), bolt halves land on the bank, tink, tink-tink; `timber_tear` at 35.80 s (-6), near half tears loose, huge timber creak + splintering peaking as it lets go (DROP0 36.35).
- Splash and water: at 36.95 s, `fall_air` (-8, air rush of the falling deck, accelerating DROP0 36.35 -> DROP1 36.95), `splash_big` (-2, thump, slap, water body, bubble cloud, spray raining back, 6 sources along the deck) and `wood_crack` (-4, deck slams the water, splintering crack + timber boom); `oofs` at 36.970 s (-4), 74 men landing in two feet of water, a dozen 'oof' / 'ugh' / 'oh' / 'ow'; `debris` at 37.050 s (-12), planks and kit clattering into the shallows; `groans` at 40.420 s (-12) and 41.950 / 42.700 s (-18), hurt soldiers sitting in the shallows.
- Rule and tourists: `hammer_swish` + `hammer` x3 at 59.700/59.790, 60.240/60.330 and 61.600/61.690 s (swish -20, blows -5 / -5 / -4, pan +0.30), nailing the sign - steel 'tink' + board 'thock' + post; `town_murmur` at 62.00 s (-11), townsfolk chatting on the banks (shot 15).

## Detail Files

- `cues-sfx-events.md` (same directory as this file): the full 358-event SFX table - exact time, frame, cue, description, naive LU, applied LU, mix LUFS and pan for every event - plus the full ffmpeg ebur128 loudness cross-check output. Open it with `muse.read` when regenerating or auditing the mix, checking one event's exact level or timing, or reusing a cue's numbers in a new short.
