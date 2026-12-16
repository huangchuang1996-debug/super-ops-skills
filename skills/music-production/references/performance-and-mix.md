# Performance and sound decisions

Performance (touch, timing, player-like deviation) and the mix (levels by role, the bus chain). Reading `analyze`/`compare` is in [measuring.md](measuring.md); detail files are listed at the end.

**Numbers here.** A number with no source beside it is a fact of the skill's own banks and tools, measured here or read from their files, or this skill's starting value, to be judged by ear and with `analyze`. Sources give the sound and the practice; a starting value is no norm of the style.

## Tested baseline and its boundaries

Pinned baseline: FluidSynth 2.6.3, FFmpeg 9.0.2 and the MuseScore MS Basic SF3 on Windows x64. Linux/macOS use system FluidSynth and FFmpeg (6.0 or newer), selfcheck in CI; other binary versions can differ slightly in samples. The engine imports NumPy only; no DAW, account, plugin GUI or audio library.

Default-bank probes: velocity changes the MS Basic piano's sound and level; CC64 at 64 or above is a sustain switch, no continuous half-pedalling; string CC11 mainly changes gain, with no multisampled dynamic crossfade or sampled legato — do not present a volume swell as bowing realism. A preset that renders notes is not certified for every register or articulation: probe range, velocity and CC for an essential instrument before writing around it. FluidSynth runs in MMA bank-select mode, so a project `bank` below 128 selects that bank; MS Basic "Expr." presets (banks 17/18) follow CC2 and are near-silent without it. Dedicated recordings: [soundbanks.md](soundbanks.md); measured attacks and quirks: [soundbank-measurements.md](soundbank-measurements.md).

## Touch and timing

Shape by phrase, role and metric accent: KTH arches grow toward the phrase and relax at its end (Friberg et al. 2006); pianists sound a chord's melody note louder and slightly ahead (Goebl 2001, [piano-and-chamber.md](piano-and-chamber.md)), not striking/releasing chord notes together. Rubato is a shared tempo change with small deliberate placements around it, preserving large groove pulses; sixteenth-grid deviation mixes swing, tuplets and click offsets, not all jitter. Short gates detached, connection singing, a breath between phrases (Perricone 2000); trimmed same-key retriggers are hygiene, not phrasing. Pedal changes with harmony, release exported at the ending; envelopes cannot add articulations samples lack. SoundFont `cc` steps unless `performance.cc_mode` is `linear` (crescendos: two or three linear breakpoints). Start slow parts early with measured `performance.offset_ms` (e.g. −90 ms section strings), not every `timing_ms`.

In the performance detail file, with starting values: guitar `performance.bend` (vibrato on held notes, never below the note, Grimes 2014), strums via `{"strum": 6}` alternating on `strum_grid`, `performance.legato` slurring a sustaining sampled lead instead of re-attacking, piano overlap/voicing, and `performance.dynamics`/crossfade legato on dynamic-layer banks (`vsco`, `vsco_extra`, `cello_bigcat`). The additive voice is intentionally synthetic, editable in `instrument`, not an acoustic emulator; MIDI export carries notes, not timbre.

## Player-like deviation: `musiclib.expression`

`expression.apply(project, overrides, seed, drift='time')` writes player-like deviation over the authored performance, deterministic for a seed: a timing line per player (a few ms; linear phase correction, Repp 2005; skill correction 0.4), independent motor delay per onset (shared by notes struck together), wandering loudness (Räsänen et al. 2015), fixed feel, phrase arches and louder high notes (KTH; Jones and Friberg 2023), spread chord attacks/releases, a two-bar hat/ride accent cycle, CC11 swells in held chords. Profiles come from role; `overrides` changes values per track or is `None` to leave a part as written (keys in the `expression.py` docstring). Keep deviations small on tight grooves: exaggerated microtiming rated worse than expert or quantized (Senn et al. 2016, [development-and-groove.md](development-and-groove.md)).

Pass `drift='time'` for a new piece: lines run in time, so adding/removing a note leaves other notes' draws unchanged (neighbour-shaped chord leader/strum/high-loud still follow); default `drift='notes'` moves every note when a part gains one; a longer piece redraws its lines. `keep=` (0.12, version 2) keeps velocity/timing/gate where written-note and phrase digests match the previous song, reshapes the rest, checks kept neighbours for order/spacing, and never touches later edits. Scripts written for 0.5 or before write a different same-size performance under 0.6 and may flip a recorded-dynamics take; existing project files keep theirs. Mechanics: performance detail file.

## The performance by default (`performance.version: 2`)

`"performance": {"version": 2}` (what `studio.py start` writes from 0.12) plays from a render copy with the defaults below; the project keeps what you wrote, `effective.json` says what was applied/skipped and why. `performance.off` disables a default (`tempo`, `swells`, `piano`, `strum`, `drums`); a part's `performance.defaults` disables its own. Pre-0.12 projects should rerun their script so expression records `performance.shaped`, or switch `strum` off where already strummed; own pedal/dynamics/`clock.rubato` are kept.

- **Tempo**: one conductor line — final ritard, easing before boundaries and at lead-phrase ends, a lean into high notes (KTH shapes; sizes this skill's, scaled by depth). Not over own `clock.rubato`, in loops, or in grid styles (electronic but ambient, beats) unless a section says `"feel": "free"`; `"grid"` holds any section. Withdrawn if it would invalidate the copy. No tempo point is written: score MIDI/Surge sync keep written tempo; composition MIDI, audio, `analyze`, piano roll follow the line.
- **Swells**: sustained parts with two or more recorded dynamics move through them along performed velocities, unless own dynamics/CC1/crossfade legato, reversed, `key_map`, or played by string.
- **Piano** (by preset name in its bank, never program number elsewhere): legato pedal at harmony changes; melody/lead top chord note voiced above the others.
- **Drums** (GM-map kits): backbeat behind the beat in rock/pop/funk, off-beat closed hats lowered where hats share one velocity; accents and other styles/meters as written.
- **Strum**: guitar chords of 3+ notes, down on the beat, up off it, unless already strummed.
- **Section feel**: grid sections get no strum/delay/hat-lowering/melody-raising; "free" gets each 1.3×, same bounds.

Amounts, preset/kit lists and exclusions: performance detail file.

## Mix from musical roles

Each part has a chosen reference level (`level_dbfs`); `active_rms` is the 70th percentile of non-silent half-second blocks. `peak` (loudest sample) suits single alike hits on their own part (crashes) or one long sound (riser, noise bed); a kit, hats or shaker stay `active_rms`, or one hard hit takes the level and the rest lies far under (`review` asks about such a drum part playing more than once a bar on average). Normalization is reproducible, not a balance oracle: a rare accent should not equal the melody.

Build from the most important part down, cutting a new part where it masks a more important one (Senior 2009; rock/dance from rhythm, pop from lead). Check sustained background, not only attacks — mute others one at a time (Senior 2018). Clear bass by controlling overlapping lows (pad below ~200 Hz, Senior 2010) before raising the lead; a bass sample with little fundamental (MS Basic picked D2, ~2%) cannot be EQ-fixed, an additive sub can (measurements file).

`highpass` falls 12 dB/octave: an octave under the lowest note keeps its fundamental within 0.3 dB; a major third under takes 1.5 dB and `review` names it (this skill's threshold). Reaching into fundamentals varies their balance note to note (80 Hz can end 24 dB+ down vs the octave above, Senior 2020). Identify noise/hiss and its part before treating it ([noise.md](noise.md)); most belongs to the instruments, the banks' recordings carry little. Pan with a stable centre — prominent parts and bass centred, others spread (Flint 2005) — and check mono (Senior 2010). A diffuse spaced-mic lead (near-zero L/R correlation) comes forward at `mix.width` 0.3–0.5.

## A bright pop piano

Measured on one figure across every piano in the banks, the recording and the touch changed brightness more than EQ. Use the Steinway ([piano-and-chamber.md](piano-and-chamber.md)) — for what brighter recordings carry beside brightness — and brighten it by touch and EQ. Full table in the measurements file: Kawai brightest grand, uprights brighter, Osiris darkest, Steinway near the dark end (747 Hz centroid, 1.1% above 2 kHz at velocity 110). Brighter layers sound at higher velocities (Kawai centroid +51 Hz from velocity 80 to 110). EQ that worked on the Kawai at 110: −2 dB at 300 Hz, +1.5 dB at 1.6 kHz, +2.5 dB at 4 kHz (`mix.eq` [[300, -2], [1600, 1.5], [4000, 2.5]]), centroid +77 Hz, about 9%; +3 dB at 12 kHz added almost nothing and, per Senior, brings out hammer hardness. Senior's pop-piano treatment: broad 1 dB cut at 255 Hz and lift at 1.6 kHz, a couple of dB cut in the 200–400 Hz "danger zone". Compression evens the part (4:1, "more chiming") but slightly darkens it here — set it for evenness, not brightness. 

## Brightness and air

- **Genre top.** US/UK number ones, 1950–2010, fall ~5 dB/octave 100 Hz–4 kHz, faster above. Log-log slope 100 Hz–10 kHz: electronic −0.75, disco −0.80, hip-hop −0.81, pop −0.94, rock −0.98, soul/R&B −1.03, folk −1.18, jazz −1.29 (Pestana et al. 2013); steeper, less top. `analyze` asks about a master over 0.3 steeper than its genre mean (`published_genre`, from style-maps.json; margin this skill's). Those songs have vocals; these pieces do not.
- **Percussion** (hats, shakers, tambourine, cymbals) carries most top and much of the genre difference (Elowsson and Friberg 2017); level and density first. Without it, steeper is expected.
- **Register/dynamics**: higher parts and louder recorded dynamics are brighter ([orchestration.md](orchestration.md)); a soft sampled part stays dark whatever its EQ. `studio.py sounds --character bright` lists bright patches; front parts brighter/drier than behind (White 2009, [sound-selection.md](sound-selection.md)).
- **Low-passes** everywhere seldom help and easily dull (Senior 2012); case by case only, e.g. amplified-guitar noise in the top two octaves. `review` asks when most non-bass parts are at/under 12 kHz, except lo-fi. No single right brightness: engineers differ strongly (De Man et al. 2014); band names in measurements file.
- **Reverb** moves parts back (White 2009); returns low-passed at 13 kHz, so wetter is darker. **Chain**: parts pass 18 kHz low-pass unless set otherwise (−0.6 dB at 15 kHz, −3 dB at 18 kHz); master adds 2.5 dB above 10 kHz, 0.8 dB at 3.2 kHz (this skill's EQ, no source) — a default part leaves 1.3–1.7 dB brighter at 10–15 kHz.

## The bus chain (`mix.chain: "bus"`)

| Bus | Default members | Processing | Reverb send |
|---|---|---|---|
| drums | drum parts | hard-compressed copy 20 dB under the dry kit, light tanh saturation | room |
| bass | role `bass` | light tanh saturation | room |
| rhythm | role `rhythm` | 2:1 compression, light saturation | room |
| ensemble | every other role | gentle 1.5:1 compression | hall |
| lead | role `melody` | 3:1 compression with makeup | plate |
| fx | role `effect`, noise parts | none | hall |

Override per track with `mix.bus`/`mix.space` (clean comping guitar to rhythm, string ostinato to ensemble). Spaces are generated noise responses decaying faster at high frequencies — room 0.45 s, plate 1.7 s, hall 2.2 s, church 4.2 s at 1 kHz, early reflections in room/hall/church; church is chosen by organ parts, no bus default ([organ.md](organ.md)). Delay send is shared, filtered as in the room chain. `mix.depth_m` stands a part on a modelled stage (24 × 40 × 16 m, main pair 4 m in front, 3.5 m up): pan on the direct sound, second-order reflections darkened per wall and high-passed at 250 Hz, energy kept, send up by half the distance loss; `stage` in the stem receipt reports it.

Premix −18 LUFS, glue compression (~2 dB loudest), air/presence EQ, then gain to `target_lufs` into a limiter half a dB under the ceiling: −1 dBTP, −2 dBTP above −14 LUFS as Spotify asks ([Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/)). Version 1 limits sample peaks (bright transients can overshoot between samples), lowering its ceiling by overshoot plus margin, up to four passes (`mastering.passes`). Render fails if true peak still exceeds `mastering.true_peak_ceiling_dbtp` or the MP3 decodes at another loudness; summary names an MP3 above full scale.

`mix.dynamics: "wide"` (orchestral/organ, [orchestration.md](orchestration.md)): buses unchanged, master gain+EQ only, gain held down (`mastering.peak_held_db`) rather than pass 0.2 dB under the ceiling (−1.2 dBTP, −2.2 above −14 LUFS). Version 1 keeps a guard limiter; version 2 wide has none. `mastering.lra_lu`/`mixed.lra_lu`: loudness range (EBU Tech 3342).

### The rules of version 2 (`mix.rules: 2`)

Version 2 keeps the chain and changes four things, none set from measuring the piece's audio — each from what the project writes and the tool's reverbs. Version 1's measurements still happen (part levels, loudness target, wide `range_lu`). No `rules` key stays version 1, mixed as it was.

| What | Version 1 | Version 2 |
|---|---|---|
| Lead compressor threshold | −22 dBFS for every piece, 4 dB make-up | 6 dB over the loudest lead part's written `level_dbfs`, 0.4 dB make-up — threshold matched to signal, make-up restores level (White, Inglis et al. 2003); distance and make-up are this skill's |
| Drum/bass/rhythm saturation | tanh at sample rate | same curve at 4× rate between resamplers; folded harmonics far lower, not removed (measurements file) |
| Limiter | FFmpeg sample peaks, half a dB low, lowered pass by pass | one true-peak limiter aimed 0.1 dB under the ceiling (Hämäläinen 2002; ITU-R BS.1770-4) |
| Nearness | not set | `mix.c80_db` clarity from one gain on the spaces' returns, worked out from project and impulse responses (C80, Barron 2013; [orchestration.md](orchestration.md#how-near-the-orchestra-is-heard)) |

Other thresholds, ratios, times, make-ups, knee, saturation amounts and master EQ are unchanged skill starting values; no source read gives others — judge by ear.

**Lead level.** Version 2 compresses quiet and loud leads equally deep; the lead bus stayed within 0.4 dB of its stems' sum on nearly all test projects (`buses.level_change_db`; measurements file). Short hard notes peak far over their level — check `level_change_db`, answer with `level_dbfs`. Peaks fall a few dB, the body is left alone; a denser lead takes its own `mix.compressor` ([schema.md](schema.md#tracks)). Soft knee begins under the threshold: a peak-written lead stands 6 dB under it, clear of the knee, unless later EQ/effects/automation or several leads lift it over. Where any bus moved too much, answer with its parts' `level_dbfs`.

**Reverb** stays as written: in 80 mixes of ten vocal pop/rock songs, reverb 9 LU under dry or nearer was always too reverberant, ~14 LU under lay between too much and too dry (De Man, McNally and Reiss 2017). Not measured here; set by ear, dry styles lower. Orchestral pieces set `mix.c80_db`, computed from written levels, note times, sends and responses — same before rendering, whatever the sounds do.

**Limiter/range.** True-peak limiting reaches the ceiling in one pass, no delay (version 1 trails ~10 ms), steady gain over low notes; release 60 ms, reported in `mastering.limiter`. `mix.range_lu` lifts quieter passages (3 s short-term, Tech 3342, smoothed 1.5 s) to narrow a wide master; `mastering.range` reports it. A bus far outside measured `bus_level_change_db.json` values: check members' levels. The room chain may finish below requested loudness rather than crush dynamics.

## A part that moves (`mix.move`)

`path` places or a `swing` around `pan` ([schema.md](schema.md)) cross the stereo image; the part folds to one point and takes each place's two pan gains, level only. Delay repeats keep the place where they sounded (echo trails the part), reverb takes the placed part, the room stays still. Check the receipt's `move`: `fold_loss_db` before moving a wide piano/pad/kit (opposite-polarity content cancels), and `mono_dip_db` (3 dB lower summed to mono at a hard side than centre). Kick, snare, bass and lead conventionally stay centred (Flint 2005); `review` asks about a moving bass or kick-bearing drum part. Movement suits decoration — arpeggio, pad, percussion, riser, answer to the lead. No rate is called wrong (Carlile and Leung 2016 measure detection, not need); this skill starts from a sweep of a bar or more, a swing of 2–8 beats. Loops must return to the loop-start place or rest across the seam. Full rendering, examples and refusals: spatial detail file.

## A headphone version (`mix.headphones`)

`"headphones": true` also writes `headphones.wav`/`.mp3`: parts at directions around the head through dummy-head ear responses, with room reflections and reverb field. The master is unchanged and stays the delivery (loudspeakers: changed tone, no surround). Use when the brief asks headphone/surround/binaural/"8D". Left/right are plain; front/back often reversed or unclear, sounds may stay inside/close to the head, nothing above/below ear height, image turns with the head — describe parts standing/moving around the head, not more. Default `pan` maps to a 140-degree stage ahead, `mix.move` crosses it; `mix.around` places anywhere (degrees clockwise from ahead), standing, turning or on a path. Kick/bass/lead ahead; decoration side/behind/move, but behind is vague and many movers blur. Differing channels keep width around their place; `depth_m` unused; saturation and `mono_below_hz` left out; dynamics/EQ, loudness and ceiling as the master. Bus chain only, not loops; audition renders the ordinary mix. SADIE II D1 (Neumann KU100), 72 directions, licence in [sources-and-rights.md](sources-and-rights.md#head-responses). Numbers/room/costs: spatial detail file.

## Detail Files

- [performance-and-mix-performance.md](performance-and-mix-performance.md) — touch/timing, expression and version-2 defaults in full. Open with `muse.read` when writing performance, guitar/strum/legato, profiles, `drift`/`keep`, or whether a default applies.
- [performance-and-mix-spatial.md](performance-and-mix-spatial.md) — `mix.move`/`mix.headphones` in full. Open with `muse.read` when moving a part or making a headphone version.
- [performance-and-mix-measurements.md](performance-and-mix-measurements.md) — measured tables/test-piece numbers. Open with `muse.read` before quoting a number or treating it as a bound.
- [performance-and-mix-sources.md](performance-and-mix-sources.md) — full bibliography. Open with `muse.read` to check or follow a citation.
