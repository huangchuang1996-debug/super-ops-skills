# Style detail: electronic styles

Per-style voices, harmony, melody and arrangement for `lofiElectronic`, `drive`, `chiptune`, `lofi`, `house`, `synthwave`. Stem targets are advisory starting numbers from a neutral test signal until a human listens; `lofiElectronic` was calibrated on a listened score. See `vocabularies.md` for levels, grooves and section kinds.

## `lofiElectronic`: lo-fi electronic

warm, chill but upbeat, clean: a breathing pad, a plucked hook through ping-pong echoes, a round sub, a bouncy kit. Tempo 80-100 bpm, meters 4/4, swing 0.52-0.56.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `warmPad` | -22 | strings (`strings`), piano (`piano`) |
| lead | `softPluck` | -15.5 | bell (`fmBell`), mallet (`marimba`), guitar (`guitar`) |
| counter | `softPluck` | -20 | - |
| bass | `sub` | -18.5 | warm (`bass`) |
| kick | `kick` | -14.5 | - |
| snare | `snare` | -19 | - |
| ghost | `snare` | - | - |
| hat | `hat` | -24.5 | - |
| arp | `softPluck` | - | - |
| perc | `hat` | - | - |

Stem targets: calibrated on a listened score.

- **Harmony language.** Modes: major, dorian, lydian, aeolian, mixolydian. Qualities: 7ths, 9ths, 11ths and 13ths; add9; sus2/sus4 for air; avoid bare triads except on the landing. Tendencies: loops of 2, 4 or 8 bars; ii-V motion, IV-iii-vi drifts, modal vamps (i-IV in dorian, I-II in lydian), borrowed iv or bVII for a wistful turn; the home chord arrives on a structural beat. Harmonic rhythm: one chord per bar or two per bar; the change can anticipate the bar by an eighth. Voicing: rootless 3-4 note voicings between E3 and E4 moving by step (common tones held); the bass owns the root. Tension and release: sus4 and 13ths lean, maj7#11 floats, a dominant 7b9 or a borrowed iv aches; release by resolving the lean voice down a step.
- **Melody.** Range C4-A5 for the lead, the octave above for counter lines. Contour: short arches; the high point in the second half of a phrase; answer phrases end lower. Density: 1-3 notes per beat; leave rests so the echo answers. Motif: a 2-5 note cell with its own rhythm; repeat it, then vary it (shift it up a step, invert the last interval, displace it by an eighth); call and response between lead and counter.
- **Arrangement.** intro -> groove -> hook -> (half-time or breakdown) -> drop on home -> outro; add or remove one layer at a time. Transitions: a fill bar, a half-time bar, drums out for a breakdown, then everything back on a downbeat. Endings: home chord held with the motif's last note, or a clean button on 1.
- **Grooves:** bounce, halfTime, broken, skip, pulse, build. **Avoid:** synth ePiano, vinyl crackle, bit-crush, a dark master low-pass: that is dusty lo-fi hip-hop, not clean electronic.

## `drive`: driving electronic

forward, bright, confident: four-on-the-floor, a pumping supersaw bed, a gritty bass line, a plucked arp. Tempo 110-140 bpm, meters 4/4, swing 0.5-0.52.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `strings` | -23 | - |
| lead | `strings` | -16 | pluck (`softPluck`) |
| counter | `fmBell` | -19.5 | - |
| bass | `bass` | -16 | sub (`sub`) |
| kick | `kick` | -12.5 | - |
| snare | `snare` | -17 | - |
| ghost | `snare` | - | - |
| hat | `hat` | -26 | - |
| arp | `softPluck` | -20.5 | - |
| perc | `hat` | -26 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: aeolian, dorian, mixolydian, major. Qualities: triads and power voicings, sus2, add9; minor with a major IV (dorian) for lift. Tendencies: i-VI-III-VII, i-v-VI-IV, bVI-bVII-i climbs; long pedal tones under changing chords; a key lift of a step for the last chorus. Harmonic rhythm: one chord per bar or per two bars; stabs on off-beats. Voicing: wide: root-fifth-octave low, tight triads above C4; the bass line is 8ths or offbeat. Tension and release: a pedal under a moving chord, a build that withholds the kick, a riser into a drop; release on the downbeat with everything.
- **Melody.** Range A3-E6. Contour: repeated cells climbing by step; big leaps at the drop. Density: 8ths and 16ths; arps in 3-note cells across 4/4 (hemiola). Motif: a rhythmic riff of 3-6 notes, repeated with the last note changed; sequence it up the scale in the build.
- **Arrangement.** intro (filtered) -> build -> drop -> breakdown -> build -> bigger drop -> outro. Transitions: builds of 4-8 bars, a one-beat breath before the drop. Endings: a button on 1 or a filtered fade of the groove.
- **Grooves:** fourFloor, broken, build, halfTime, tension. **Avoid:** swing, soft attacks on the lead, more than 4 layers in the breakdown.

## `chiptune`: chiptune

8-bit, bright, game-like: two pulses, a triangle, noise drums. Tempo 110-170 bpm, meters 4/4, 6/8, swing 0.5-0.56.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| lead | `pulse` | -16 | square (`pulse`) |
| arp | `pulse` | -20 | - |
| bass | `triangle` | -18 | - |
| kick | `noiseDrum` | -17.5 | - |
| snare | `noiseDrum` | -20.5 | - |
| hat | `noiseDrum` | -28 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: major, aeolian, dorian, mixolydian. Qualities: triads; chords are faked by fast arpeggios. Tendencies: I-vi-IV-V, i-bVI-bVII, key changes up a step. Harmonic rhythm: one chord per bar. Voicing: arpeggio 16ths across an octave. Tension and release: a held dominant arpeggio, a pitch-bend-free chromatic climb.
- **Melody.** Range C4-C7. Contour: hooky, leaping. Density: 8ths and 16ths. Motif: a 1-bar hook, answered, sequenced.
- **Arrangement.** 4 voices max: lead, arp, triangle bass, noise. Transitions: a drum fill, a key change. Endings: a fanfare button.
- **Grooves:** fourFloor, bounce, shuffle, skip. **Avoid:** reverb, more than 4 voices, pads.

## `lofi`: dusty lo-fi hip-hop

hazy, nostalgic, crackly: FM e-piano, vinyl, a lazy swung beat (the dusty cousin of lo-fi electronic). Tempo 68-90 bpm, meters 4/4, swing 0.55-0.62.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `ePiano` | -19.5 | - |
| lead | `ePiano` | -16.5 | guitar (`guitar`), flute (`woodwind`) |
| bass | `bass` | -19 | - |
| counter | `fmBell` | -20.9 | - |
| kick | `kick` | -17.5 | - |
| snare | `snare` | -21 | - |
| ghost | `snare` | -22 | - |
| hat | `hat` | -32.8 | - |
| perc | `hat` | -29 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: major, dorian, aeolian. Qualities: maj9, m9, 13, m11. Tendencies: 2-4 chord loops, ii-V drifts. Harmonic rhythm: 1-2 chords a bar. Voicing: e-piano 4-note voicings. Tension and release: a borrowed iv.
- **Melody.** Range C4-C6. Contour: lazy, behind the beat. Density: sparse. Motif: a 2-bar sampled-sounding phrase.
- **Arrangement.** 4 or 8 bar loop with variations. Transitions: a filter or a drop-out. Endings: fade or tape stop.
- **Grooves:** bounce, halfTime, shuffle. **Avoid:** using it when the brief says clean or upbeat (then use lofiElectronic).

## `house`: house / EDM

euphoric, dancing, bright: four-on-the-floor, offbeat bass, stabs, a big pad. Tempo 118-128 bpm, meters 4/4, swing 0.5-0.54.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `organ` | -20 | pad (`warmPad`), piano (`piano`) |
| bass | `bass` | -16 | - |
| lead | `softPluck` | -16.5 | synth (`leadSynth`) |
| counter | `warmPad` | -23.5 | - |
| arp | `softPluck` | -22 | - |
| kick | `kick` | -12.5 | - |
| snare | `snare` | -17 | - |
| ghost | `snare` | -26 | - |
| hat | `hat` | -26 | - |
| perc | `hat` | -27 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: aeolian, dorian, major, mixolydian. Qualities: m7, m9, maj7 stabs; piano house triads. Tendencies: i-VI-III-VII, vi-IV-I-V, 2-chord dorian vamps; a long pedal in the build. Harmonic rhythm: one chord per bar or per 2 bars; stabs on offbeats. Voicing: stabs mid-register, the bass on the offbeat 8th. Tension and release: filter build + snare build + one beat of silence; release = the drop.
- **Melody.** Range C4-C6. Contour: repetitive riffs. Density: 8ths and 16ths. Motif: a 1-bar riff repeated 4-8 times with one change.
- **Arrangement.** intro (kick + hats) -> groove -> breakdown (pad + motif) -> build -> drop -> outro (kick). Transitions: 16- or 32-bar blocks; builds of 8. Endings: DJ-friendly: strip back to kick and hats.
- **Grooves:** fourFloor, build, broken. **Avoid:** swing, busy harmony, a quiet drop.

## `synthwave`: synthwave / retro

neon-nostalgic, cinematic 80s: big gated snare, pulsing 8th bass, lush pads, a soaring lead. Tempo 80-118 bpm, meters 4/4, swing 0.5-0.5.

| Slot | Voice | Stem target dB | Alternates (name, voice) |
|---|---|---|---|
| chords | `strings` | -22 | pad (`warmPad`) |
| bass | `bass` | -17 | - |
| lead | `leadSynth` | -16 | brass (`brass`) |
| arp | `softPluck` | -22 | - |
| counter | `fmBell` | -20.5 | - |
| kick | `kick` | -13.5 | - |
| snare | `snare` | -16.5 | - |
| ghost | `snare` | -26 | - |
| hat | `hat` | -28 | - |
| perc | `hat` | -29.5 | - |

Stem targets: starting numbers from a neutral test signal (advisory until a human listens).

- **Harmony language.** Modes: aeolian, dorian, major, lydian. Qualities: minor triads, add9, maj7, sus2. Tendencies: i-bVI-bIII-bVII, vi-IV-I-V, a lydian II for the neon lift. Harmonic rhythm: one chord per bar. Voicing: wide pads, bass in driving 8ths on the root. Tension and release: a long build on the V with the arp rising; release with the gated snare.
- **Melody.** Range A3-E6. Contour: soaring, long notes with glide. Density: long lead notes over a busy arp. Motif: a 2-bar singable lead phrase, stated then lifted an octave.
- **Arrangement.** pad intro -> bass + drums -> lead theme -> breakdown -> lead an octave up -> outro pad. Transitions: a tom-like fill (build), a drop-out bar. Endings: the pad alone, long tail.
- **Grooves:** fourFloor, halfTime, rock, build. **Avoid:** trap hats, acoustic instruments, a dry mix.
