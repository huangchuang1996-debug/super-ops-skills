# Style detail: acoustic, band and world styles

Per-style voices, harmony, melody and arrangement for `folk`, `jazz`, `rock`, `hipHop`, `world`. Stem targets are advisory starting numbers from a neutral test signal until a human listens. See `vocabularies.md` for levels, grooves and section kinds.

## `folk`: tender acoustic

intimate and warm: fingerpicked guitar, soft piano, a harp or celesta line, brushes. Tempo 60-110 bpm, meters 6/8, 3/4, 4/4, swing 0.5-0.54.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `piano` | -26 | strings (`strings`) |
| arp | `guitar` | -20.5 | - |
| lead | `harp` | -13 | piano (`piano`), guitar (`guitar`), strings (`strings`) |
| counter | `celesta` | -19.5 | - |
| bass | `bass` | -21 | - |
| kick | `kick` | -20.5 | - |
| snare | `snare` | -26 | - |
| ghost | `snare` | -24.5 | - |
| hat | `hat` | -30 | - |
| perc | `hat` | -30 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: major, mixolydian, dorian, majorPentatonic, aeolian. Qualities: triads, add9, sus2, slash chords with a walking bass (I - V/7 - vi). Tendencies: I-V/7-vi-IV descents, bVII-IV-I (mixolydian), plagal IV-I endings, a relative minor detour. Harmonic rhythm: one chord per bar in 6/8 or 3/4; two per bar in 4/4. Voicing: guitar-shaped: root-fifth-tenth, open strings ringing; piano in the middle, melody on top. Tension and release: a suspended 4th resolving, a IV minor (iv) borrowed for the ache; release plagal (IV-I).
- **Melody.** Range D4-G5, singable (a 10th at most). Contour: stepwise with one leap per phrase, rising question, falling answer. Density: 1-2 notes per beat, a held note at each phrase end. Motif: a singable 4-bar phrase; the answer repeats its start and changes its end.
- **Arrangement.** guitar alone -> + melody -> + piano and bass -> + counter line -> thin to guitar and melody for the end. Transitions: a pickup note into each phrase; a bar of guitar alone between verses. Endings: plagal cadence, a rolled final chord.
- **Grooves:** brushes, pulse, shuffle. **Avoid:** four-on-the-floor, heavy drums, synth pads, fast arpeggios that bury the melody.

## `jazz`: jazz / swing

loose, warm, clever: swing ride, walking bass, comping piano. Tempo 80-200 bpm, meters 4/4, 3/4, swing 0.6-0.67.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `piano` | -25.5 | - |
| lead | `vibes` | -13 | piano (`piano`), clarinet (`woodwind`), flute (`woodwind`), brass (`brass`) |
| bass | `bass` | -18 | - |
| counter | `woodwind` | -18.5 | - |
| kick | `kick` | -24.5 | - |
| snare | `snare` | -26 | - |
| ghost | `snare` | -24.5 | - |
| hat | `hat` | -23 | - |
| perc | `hat` | -30 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: major, dorian, mixolydian, melodicMinor, blues. Qualities: 7ths required; 9ths, 13ths, altered dominants (7b9, 7#11). Tendencies: ii-V-I, iii-VI-ii-V turnarounds, tritone substitutions, backdoor bVII7-I. Harmonic rhythm: two chords a bar at turnarounds. Voicing: rootless shell voicings (3-7, 7-3) in the middle; the walking bass owns roots. Tension and release: altered dominants, chromatic approach chords; release on a 6/9 or maj7.
- **Melody.** Range A3-C6. Contour: bebop lines: chord tones on beats, approach notes between. Density: swung 8ths with rests. Motif: a riff restated over changing chords (the chords change under it).
- **Arrangement.** head (theme) -> solos -> head out. Transitions: a 2-bar break, trading 4s. Endings: a tag (the last 2 bars three times) or a ritard on a 6/9.
- **Grooves:** swing, brushes, shuffle. **Avoid:** straight 8ths, triads only.

## `rock`: rock / band

live-band energy: driven guitars, bass locked to the kick, a tight kit, maybe organ. Tempo 90-160 bpm, meters 4/4, 6/8, swing 0.5-0.52.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `guitar` | -15.5 | strings (`strings`), organ (`organ`), piano (`piano`) |
| lead | `leadSynth` | -16 | guitar (`guitar`) |
| bass | `bass` | -17 | - |
| counter | `organ` | -27.1 | - |
| kick | `kick` | -13.5 | - |
| snare | `snare` | -16.5 | - |
| ghost | `snare` | -26 | - |
| hat | `hat` | -23.5 | - |
| perc | `hat` | -25.5 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: mixolydian, aeolian, major, blues, dorian. Qualities: power chords (root-5th-octave), triads, sus4. Tendencies: I-bVII-IV, i-bVI-bVII, riffs on the pentatonic, a chorus a 4th up. Harmonic rhythm: one chord per bar in verses, two in choruses. Voicing: power chords low (E2-E4), the bass doubling the root in 8ths. Tension and release: a riff held on the V, a stop before the chorus.
- **Melody.** Range E3-A5. Contour: riff-based, pentatonic, strong beats. Density: 8ths. Motif: a 1-2 bar riff that IS the song; the vocal-like lead answers it.
- **Arrangement.** riff intro -> verse -> pre -> chorus -> verse -> chorus -> bridge -> chorus x2. Transitions: a drum fill and a crash into every section. Endings: a big held last chord with a fill, or a stop on 1.
- **Grooves:** rock, halfTime, shuffle, fourFloor. **Avoid:** swing, soft attacks, long pads; the guitar tone here is an approximation: say so.

## `hipHop`: hip-hop / trap

head-nod or dark trap: heavy 808, crisp clap, rolling hats, a moody loop on top. Tempo 70-100 bpm, meters 4/4, swing 0.52-0.6.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| bass | `sub` | -15 | - |
| chords | `piano` | -30.9 | pad (`warmPad`) |
| lead | `softPluck` | -17.5 | bell (`fmBell`), flute (`woodwind`), choir (`choir`) |
| counter | `strings` | -25.5 | - |
| kick | `kick` | -13.5 | - |
| snare | `snare` | -17 | - |
| ghost | `snare` | -26 | - |
| hat | `hat` | -23 | - |
| perc | `hat` | -29.5 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: aeolian, phrygian, harmonicMinor, dorian. Qualities: minor triads, m7, dim, a single dark chord for 2 bars. Tendencies: 2-chord minor loops, i-bVI, i-bII (phrygian menace), a melody over one chord. Harmonic rhythm: one chord per 1-2 bars. Voicing: piano or bells high, the 808 low with nothing between. Tension and release: the 808 sliding or dropping out; a switch-up after 8 bars.
- **Melody.** Range C4-C6. Contour: short repeated figures. Density: sparse over busy hats. Motif: a 1-2 bar loop that repeats (the loop is the hook); vary it every 8 bars.
- **Arrangement.** intro (loop alone) -> 8-bar blocks with drops, switch-ups -> outro loop. Transitions: drop the drums for a bar, a hat roll into the downbeat. Endings: the loop alone, or a cut.
- **Grooves:** trap, bounce, halfTime, broken. **Avoid:** an 808 that owns everything below 150 Hz with no harmonics (phones): check stems.

## `world`: world / modal folk

rooted, spacious, rhythmic: a drone, a modal melody on plucked strings or a flute, hand percussion cycles (write your own melody; name the tradition you draw on). Tempo 60-150 bpm, meters 7/8, 9/8, 12/8, 6/8, 4/4, 5/4, swing 0.5-0.56.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| lead | `woodwind` | -14.5 | pluck (`guitar`), marimba (`marimba`), reed (`woodwind`), bowed (`bowedSolo`) |
| counter | `harp` | -18.2 | - |
| arp | `guitar` | -20.5 | - |
| chords | `warmPad` | -25.5 | - |
| bass | `sub` | -22 | - |
| kick | `timpani` | -17 | - |
| ghost | `snare` | -20 | - |
| perc | `hat` | -28 | - |
| hat | `hat` | -30 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: dorian, phrygian, mixolydian, aeolian, majorPentatonic, minorPentatonic, harmonicMinor. Qualities: a drone (tonic + 5th) more than chords; modal colour chords sparingly. Tendencies: modal: stay on the tonic drone, move the melody through the mode; a second drone a step away for contrast. Harmonic rhythm: the percussion cycle carries it; harmony changes rarely. Voicing: open 5ths, the drone low and wide. Tension and release: the mode's colour note held against the drone; release on the tonic.
- **Melody.** Range a 10th around the drone. Contour: ornamented steps (grace notes, turns), phrases that return to the drone note. Density: flowing 8ths and 16ths with long held notes. Motif: a modal phrase that grows by adding ornaments on repeats.
- **Arrangement.** drone alone -> melody free -> percussion enters -> faster, denser -> return to the drone. Transitions: an accelerando, a percussion break. Endings: the melody alone on the tonic over the drone.
- **Grooves:** hand, pulse, brushes. **Avoid:** copying a traditional melody; Western functional cadences everywhere.
