# Style detail: ambient, solo and small-ensemble styles

Per-style voices, harmony, melody and arrangement for `ambient`, `musicBox`, `nocturne`, `minimalist`, `lullaby`, `playful`. Stem targets are advisory starting numbers from a neutral test signal until a human listens. See `vocabularies.md` for levels, grooves and section kinds.

## `ambient`: airy ambient

floating, spacious, luminous: long pads, bells and plucks with space around them, a soft heartbeat at most. Tempo 50-80 bpm, meters 4/4, 3/4, swing 0.5-0.5.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `warmPad` | -20 | - |
| lead | `fmBell` | -17.5 | pluck (`softPluck`), vibes (`vibes`) |
| counter | `softPluck` | -26.5 | - |
| bass | `sub` | -22 | - |
| arp | `celesta` | -23.5 | - |
| kick | `kick` | -20.5 | - |
| ghost | `snare` | - | - |
| hat | `hat` | -32 | - |
| perc | `hat` | - | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: lydian, major, dorian, majorPentatonic, aeolian. Qualities: maj7, add9, maj7#11, sus2, quartal stacks (4ths). Tendencies: two-chord oscillations (I-II lydian, i-IV dorian), planing (the same shape moved by step), a pedal note held through changes. Harmonic rhythm: slow: one chord per 2-4 bars. Voicing: wide and open, high register, no thirds low; let voices ring. Tension and release: a #11 or a 9 against the root; release by the melody settling on the fifth or the root.
- **Melody.** Range C5-C7 bells, pluck echoes above. Contour: sparse, falling phrases of 2-5 notes; rests as long as the notes. Density: 0.25-1 note per beat, but a motif at least every 8 bars (the ghost guard). Motif: a 3-note bell figure that returns, echoed by the pluck at a new register.
- **Arrangement.** slow evolution: add one layer every 4-8 bars, take one away before the end. Transitions: crossfades; a pad change on a bar line. Endings: the motif once more, alone, into the tail.
- **Grooves:** pulse, brushes. **Avoid:** formlessness: sustained pads with no onsets and no cadence (the ghost failure); run the guards.

## `musicBox`: music box

small, bright, clockwork, innocent; plucked and never sustained. Tempo 100-132 bpm, meters 12/8, 3/4, 6/8, swing 0.5-0.5.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| lead | `musicBox` | -13.5 | celesta (`celesta`), bell (`fmBell`) |
| arp | `musicBox` | -25 | - |
| bass | `musicBox` | -26 | - |
| counter | `bell` | -19.5 | - |
| chords | `celesta` | -26.5 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: major, lydian, dorian, aeolian, majorPentatonic. Qualities: triads and sus2; a minor music box is a real (and uncanny) sound. Tendencies: any functional progression you write; plagal and deceptive turns read well; a whole-step lift for the payoff. Harmonic rhythm: one chord per bar. Voicing: melody C5-C7, bass C3-G3, arpeggio figures in between (you choose the figure). Tension and release: an unresolved 4th or a borrowed iv; release on a clean tonic.
- **Melody.** Range C5-C7. Contour: hooky, skipping. Density: more notes, never longer notes (no sustain). Motif: a 3-5 note hook with a distinctive rhythm; restate it, answer it.
- **Arrangement.** melody -> +bass -> +arpeggio -> +octave sparkle -> bell on the final downbeat. Transitions: add a layer each phrase. Endings: a bell or a single plucked tonic.
- **Grooves:** none. **Avoid:** sustained pads, long reverb tails, slow attacks (the ghost failure); see styles/music-box.md for the old recipe's numbers.

## `nocturne`: nocturne / solo piano

intimate, expressive, late-night: one piano, rubato, pedal. Tempo 50-76 bpm, meters 3/4, 6/8, 4/4, swing 0.5-0.5.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| lead | `piano` | -15 | - |
| chords | `piano` | -23.5 | - |
| bass | `piano` | -24.5 | - |
| counter | `strings` | -30.5 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: major, aeolian, harmonicMinor, dorian. Qualities: triads, 7ths, secondary dominants, borrowed iv, Neapolitan for grief. Tendencies: descending bass lines, circle-of-fifths sequences, deceptive V-vi before the last cadence. Harmonic rhythm: one chord per bar, two at cadences. Voicing: left hand broken chords spanning a 10th, no close thirds below C3. Tension and release: suspensions (4-3, 9-8), appoggiaturas on strong beats.
- **Melody.** Range C4-C6. Contour: arch per phrase, peak about 2/3 through. Density: 0.5-2 notes per beat. Motif: a leap then stepwise return; transform it (octave up, in the bass) at the climax.
- **Arrangement.** intro -> theme (question, answer) -> build -> hush -> coda. Transitions: a breath (caesura) before a sudden hush. Endings: a rolled tonic into the pedal.
- **Grooves:** none. **Avoid:** octaves in both hands on one downbeat (peaks); a compressor.

## `minimalist`: minimalist / pulse

hypnotic, curious, clean: interlocking ostinatos that change slowly. Tempo 96-144 bpm, meters 4/4, 12/8, 5/4, 7/8, swing 0.5-0.5.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| arp | `marimba` | -19 | piano (`piano`), pluck (`softPluck`) |
| lead | `marimba` | -14 | - |
| bass | `marimba` | -24 | - |
| counter | `vibes` | -21 | - |
| chords | `piano` | -30.1 | - |
| kick | `kick` | - | - |
| ghost | `snare` | - | - |
| perc | `hat` | - | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: dorian, lydian, aeolian, major, mixolydian. Qualities: open 5ths, add9, quartal stacks. Tendencies: a two-chord cycle for 8-16 bars, then one note changes. Harmonic rhythm: slow; the ostinato is the rhythm. Voicing: mid-register, interlocking; no doubled roots. Tension and release: phase shifts, added beats, a new bass note under the same pattern.
- **Melody.** Range C4-C6. Contour: cells, not tunes. Density: 2-4 onsets per beat in the ostinato. Motif: a 5-8 note cell; change ONE thing every 8-16 bars (add, drop, rotate).
- **Arrangement.** additive: one layer at a time. Transitions: a change at least every 16 bars. Endings: subtractive, or a hard stop.
- **Grooves:** pulse. **Avoid:** a big climax; a change more often than every 4 bars.

## `lullaby`: lullaby

soft, rocking, safe. Tempo 56-78 bpm, meters 3/4, 6/8, swing 0.5-0.5.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| lead | `celesta` | -15 | musicBox (`musicBox`), piano (`piano`), flute (`woodwind`) |
| arp | `harp` | -23.5 | - |
| bass | `harp` | -27 | - |
| counter | `musicBox` | -21.7 | - |
| chords | `strings` | -28.5 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: major, majorPentatonic, mixolydian. Qualities: triads, add9, sus2. Tendencies: I-IV-I rocking, plagal cadences, a gentle ii. Harmonic rhythm: one chord per bar. Voicing: close, mid-high. Tension and release: almost none; a minor lullaby is flagged for the human check (tips into eerie).
- **Melody.** Range C4-C6. Contour: rocking stepwise, falling phrase ends. Density: 1-2 notes per beat. Motif: a 2-bar rocking figure repeated with a changed ending.
- **Arrangement.** melody + gentle arpeggio, nothing percussive. Transitions: none needed. Endings: the tonic, soft, rolled.
- **Grooves:** none. **Avoid:** drums, surprise, bright highs.

## `playful`: playful / bouncy

light, cheeky, springy: marimba and pizzicato-like plucks, a bouncy bass, a skipping kit. Tempo 100-150 bpm, meters 4/4, 6/8, swing 0.5-0.6.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| lead | `marimba` | -13 | chip (`pulse`), pluck (`softPluck`), bell (`fmBell`) |
| chords | `vibes` | -21 | - |
| arp | `harp` | -20 | - |
| counter | `celesta` | -18.5 | - |
| bass | `bass` | -18 | tuba (`sub`) |
| kick | `kick` | -15.5 | - |
| snare | `snare` | -20 | - |
| ghost | `snare` | -26 | - |
| hat | `hat` | -24 | - |
| perc | `hat` | -29.5 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: major, mixolydian, majorPentatonic, lydian, blues. Qualities: triads and 6ths, dominant 7ths, chromatic passing chords (a diminished between I and ii). Tendencies: fast harmonic rhythm (2 chords a bar), I-vi-ii-V turnarounds, secondary dominants (V/V), a surprise bVI. Harmonic rhythm: two chords per bar, on-beat stabs. Voicing: close, mid-high; the bass bounces root-fifth (oom-pah) or walks. Tension and release: a chromatic approach note, a held dominant with a pause; release with a cheeky button.
- **Melody.** Range C4-C7 (mallets love the top). Contour: leaps and staccato repeated notes; zig-zags; grace-note slides. Density: 2-4 notes per beat, with sudden rests (comic timing). Motif: a 3-note staccato cell with a leap; answer it lower, then sequence it.
- **Arrangement.** short sections (4-8 bars), stop-time breaks, call and response between lead and counter. Transitions: a stop (all out for a beat), a drum fill, a key lift. Endings: a button: a short tutti hit on 1, sometimes after a comic pause.
- **Grooves:** skip, shuffle, bounce, fourFloor. **Avoid:** long pads, slow tempo, minor-key sustained melodies.
