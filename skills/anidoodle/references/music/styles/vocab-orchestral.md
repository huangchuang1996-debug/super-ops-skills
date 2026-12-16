# Style detail: orchestral, cinematic, suspense, choral

Per-style voices, harmony, melody and arrangement for `cinematic`, `orchestral`, `suspense`, `choral`. Stem targets are advisory starting numbers from a neutral test signal until a human listens. See `vocabularies.md` for levels, grooves and section kinds.

## `cinematic`: cinematic / orchestral

wide and emotional: string swells, low ostinatos for tension, harp and bell colour, a low boom on the arrival. Tempo 60-120 bpm, meters 4/4, 3/4, 6/8, swing 0.5-0.5.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `strings` | -18.5 | - |
| lead | `strings` | -17 | piano (`piano`), bell (`fmBell`), celesta (`celesta`) |
| counter | `harp` | -16.4 | piano (`piano`) |
| bass | `strings` | -19.5 | - |
| arp | `strings` | -21.5 | - |
| kick | `kick` | -16.5 | - |
| snare | `snare` | -24 | - |
| ghost | `snare` | - | - |
| hat | `hat` | -32 | - |
| perc | `fmBell` | - | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: aeolian, harmonicMinor, lydian, major, phrygian, dorian. Qualities: open fifths, add9, sus2/sus4, minor with a major IV; chromatic mediants (C to E, C to Ab) for awe. Tendencies: slow harmonic rhythm (1-2 bars per chord); i-bVI-bVII-i for epic, i-iv-V for drama, lydian II for wonder, a pedal bass under moving chords for tension; big arrivals on chromatic mediants. Harmonic rhythm: one chord per 1-2 bars; tension sections hold one chord over an ostinato. Voicing: spread wide: bass octaves below C3, open fifths, the melody doubled an octave on the climax (stagger the bass to keep peaks musical). Tension and release: minor seconds against a pedal, a b6 leaning to 5, suspended 4ths held long, harmonic minor's raised 7th; release to a major chord or a picardy third.
- **Melody.** Range G3-C6 (strings), harp and bell above. Contour: long arcs over 4-8 bars, a big leap (6th, octave) then stepwise fall. Density: 0.5-2 notes per beat; tension ostinatos 2-4 per beat. Motif: a 3-4 note idea that returns transformed: augmented (slower) at the climax, in the bass for menace, in the harp for tenderness.
- **Arrangement.** intro (a colour, a drone) -> theme -> swell/build -> climax on the key picture beat -> release -> quiet coda. Transitions: crescendo over 4-8 bars; a breath of silence before the arrival; a low boom on the downbeat. Endings: a held chord ringing into the tail, or a hard-out on the cut.
- **Grooves:** pulse, tension, build, halfTime. **Avoid:** more than four families at once outside the climax; fast drums under a tender theme.

## `orchestral`: orchestral / epic

big and heroic: brass theme, string ostinato engine, choir, timpani. Tempo 70-140 bpm, meters 4/4, 3/4, 6/8, swing 0.5-0.5.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| lead | `brass` | -13 | strings (`strings`), horn (`brass`), flute (`woodwind`) |
| chords | `strings` | -19.5 | - |
| arp | `strings` | -21 | - |
| bass | `strings` | -20 | - |
| counter | `choir` | -23 | flute (`woodwind`), harp (`harp`) |
| perc | `timpani` | -17.5 | - |
| kick | `kick` | -17.5 | - |
| snare | `snare` | -23 | - |
| hat | `hat` | -32 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: major, aeolian, dorian, mixolydian, harmonicMinor. Qualities: triads and power 5ths, sus4 resolving, major IV in minor. Tendencies: i-bVI-bIII-bVII, I-bVII-IV-I (mixolydian heroism), chromatic mediants for arrivals, a pedal under the build. Harmonic rhythm: one chord per 1-2 bars, faster into cadences. Voicing: brass in the middle in 3rds and 5ths, strings octaves above, bass in octaves. Tension and release: a long dominant pedal with the ostinato rising, sus4 held; release to the tonic major with everything.
- **Melody.** Range brass G3-C5 (heroic), strings up to A6. Contour: a rising 4th or 5th then steps; big arcs. Density: long notes over a busy ostinato. Motif: a fanfare cell (rising 4th/5th + rhythm) developed: fragment it in the build, augment it at the climax.
- **Arrangement.** intro (ostinato alone) -> theme (strings) -> theme (brass) -> build -> tutti climax -> quiet coda. Transitions: timpani roll or snare build into downbeats; a bar of silence before the last statement. Endings: a big held chord with timpani, or a hard cut.
- **Grooves:** epic, build, tension, pulse. **Avoid:** all families at once all the time; a brass lead above C6.

## `suspense`: suspense / horror

unsettling, cold, withheld: low drones, heartbeat pulse, high bowed harmonics, stingers. Tempo 50-110 bpm, meters 4/4, 5/4, 3/4, swing 0.5-0.5.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `strings` | -21.5 | - |
| bass | `sub` | -20 | - |
| lead | `bowedSolo` | -19.5 | choir (`choir`), cello (`bowedSolo`) |
| counter | `celesta` | -19 | choir (`choir`), bell (`fmBell`) |
| arp | `strings` | -23 | - |
| kick | `kick` | -17.5 | - |
| ghost | `snare` | -27 | - |
| perc | `timpani` | -18.5 | - |
| hat | `hat` | -32 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: phrygian, locrian, harmonicMinor, wholeTone, aeolian. Qualities: clusters, minor 2nds, tritones, minor-major 7th, augmented triads. Tendencies: a pedal that never resolves, chromatic crawl up or down by semitone, i-bII (phrygian), sudden major chord a tritone away. Harmonic rhythm: static: one sound for 4-8 bars, then a jolt. Voicing: very low and very high with an empty middle. Tension and release: withhold resolution; a stinger (all voices, one hit) on the scare; silence right before it.
- **Melody.** Range extremes: below C3 or above C6. Contour: a 2-3 note cell, often a semitone. Density: sparse, irregular. Motif: a semitone sigh or a tritone leap, repeated slower each time.
- **Arrangement.** drone -> pulse enters -> rising ostinato -> stinger on the hit -> silence -> aftermath drone. Transitions: cut to silence; a slow crescendo that stops short. Endings: unresolved: a held cluster, or a single low hit.
- **Grooves:** pulse, tension, epic. **Avoid:** a major cadence, melody in the middle register, busy drums.

## `choral`: choral / sacred

vast, human, reverent: voices in parts, organ, bells, a slow swell. Tempo 50-90 bpm, meters 4/4, 3/4, swing 0.5-0.5.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `choir` | -20 | organ (`organ`), strings (`strings`) |
| lead | `choir` | -17 | bowed (`bowedSolo`), flute (`woodwind`) |
| bass | `organ` | -23 | - |
| counter | `fmBell` | -21.5 | - |
| arp | `harp` | -23.5 | - |
| perc | `timpani` | -20 | - |
| kick | `timpani` | - | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: major, aeolian, dorian, lydian. Qualities: triads in 4 parts, suspensions, the picardy third. Tendencies: chorale motion: I-IV-V-I, vi-IV-I-V, plagal amen (IV-I), deceptive V-vi before the final cadence. Harmonic rhythm: one chord per beat or per half bar (chorale), slower in swells. Voicing: SATB spacing: no gaps wider than an octave between upper voices, bass free; avoid parallel 5ths. Tension and release: 4-3 suspensions, a held dominant; release on a plagal amen.
- **Melody.** Range C4-G5 (singable). Contour: stepwise, phrase-shaped like breath. Density: 1 note per beat or slower. Motif: a hymn-like phrase whose cadence changes each time.
- **Arrangement.** a single voice -> full parts -> a swell -> a hush -> the final chord. Transitions: a fermata (breath) between phrases. Endings: a plagal amen or a picardy third, long tail.
- **Grooves:** pulse. **Avoid:** fast rhythms, drums, choir as a lead above G5.
