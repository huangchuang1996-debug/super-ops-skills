# Rock and metal: banks, instruments and symptoms in detail

Detail for [rock-and-metal.md](rock-and-metal.md). Open this when writing on the amplified banks, choosing a preset or drum note, using `vocabulary`, or diagnosing a mix symptom; the guide carries the summary.

## The amplified banks

One recording each, B1–D6, kept for their own recorded sounds: `fsbs_dist1` (a Fender through amp and effects, darker), `fsbs_dist2` (brighter), `fsbs_clean`. No palm-muted, harmonic or slide samples; write those effects around the recordings.

- **Power chords:** root, fifth and octave in the low octave, B1–B2, for rhythm (D2–A2–D3 in drop D); a voicing an octave higher on the other side (octave and fifth above it) thickens a chorus.
- **Two players, panned apart:** rhythm guitar is recorded at least twice as separate performances (Mynett 2017 compares double with quad tracking). Write two parts, `fsbs_dist1` and `fsbs_dist2`, panned −0.9 and +0.9 or wider, each with its own expression seed and `feel`. A copy of one part only moves the image; it does not double.
- **Palm-muted chugs:** with the picking hand damping the strings, notes come out shorter and duller. Put them on a part of their own: root and fifth or root alone, short notes (`gate` about 0.4), velocities 12–16 below the open chords with accents on the beat, `lowpass` 6–8 kHz, `highpass` about 90 Hz. Open accented chords stay on the other parts at full length.
- **Strumming:** `musiclib.expression` `{"strum": 4–6}` for chords on and between beats. Chugs and gallops are picked down on every note; strum spread hardly matters on two or three strings.
- **Clean guitars:** `fsbs_clean` for arpeggios and full chords, `chorus` depth 0.3–0.5 and a delay for space.
- **The lead:** `fsbs_dist2`, centred or slightly off: `performance.legato` (hammer-ons/pull-offs), bends into long notes, vibrato on held notes, slides between positions (`bend_range` 12), a dotted-eighth (0.75-beat) `delay` about 18 dB down, and the plate.
- **Twin leads:** traditional heavy metal harmonises its guitars and melodic death metal makes harmonised riffs its melody — write the second lead a diatonic third or sixth from the first, panned apart.
- **Scales:** minor pentatonic and blues for rock leads and traditional-metal solos over Aeolian/Phrygian riffs; chromatic, tritone-heavy lines for thrash; natural and harmonic minor with neoclassical arpeggios for power and melodic metal, whose fast technical solos are close to a rule.

## Instruments

Probe a preset before building a part on it ([soundbank-measurements.md](soundbank-measurements.md) has what each bank measured).

| Role | Bank and preset |
|---|---|
| Drums | `rusty`, preset at `"patch": {"bank": 0, "program": 0}` (not bank 128). Kick 36 (35 open); snare 38, edge 39, rimshot 40, side stick 37; toms 41, 43, 45, 47 (48 and 50 replay the 14-inch two and four semitones up); hi-hat closed 42, pedal 44, open 46; crash 49, sizzle crash 57; ride 51, bell 53, sizzle ride 59; china 52 |
| Bass | `bass_pick` (picked); `bass_darkblack` 0:33 (fingers, five strings), 1:33 staccato |
| Rhythm guitars | `fsbs_direct` through `mix.amp` (any voice), or `fsbs_dist1`/`fsbs_dist2` (distorted), `fsbs_clean` |
| Lead | `fsbs_direct` through `mix.amp` `lead`, or `fsbs_dist2`, with legato and bends; for a different lead, `vsco` solo violin 0:40 or trumpet 0:56 |
| Keys | Steinway grand `vcsl` 0:0; a Surge organ for rock organ (`studio.py sounds --role keys --name organ --seed <piece seed>`, then `audition`) |
| Orchestra, choir (symphonic metal) | `vsco_strings` sections, `vsco` brass, `vocal_ah` (B♭1–C4), `vcsl` timpani 0:47 ([orchestration.md](orchestration.md)) |

## Vocabulary

`studio.py vocabulary --style <the project's style> --seed <the piece's seed>` lists progressions, cadences and devices this family's sources document (modal shuttles and cadences, the lament, the double plagal and its longer chains, chords on pentatonic roots, the fragile tonic, half and double time) and the riffs in the guide (Easley's schemes and every part on the riff, Garza's six types with their time feels: open divisions, breakdown, long durations, pedal tone, weak-beat syncopation, tremolo), each with what it does, when it fits, ways to turn it, and the source and sections it rests on, in a seed-drawn order spread over what they do. Record a device used as `vocab:<id>` in a decision. A baseline, not a limit.

## Symptoms and causes

| Symptom | Likely causes | What to check or change |
|---|---|---|
| Small guitars | one rhythm part; a copied part; thirds in distorted chords | two parts played separately, panned hard; power chords |
| Muddy low end | guitars, bass and kick all below 150 Hz; too much guitar reverb | guitars high-passed; one octave for bass; dry rhythm guitars |
| Mushy chugs | long gates; chugs on the open-chord part; reverb | on amplified banks, a muted part of its own, short gates, lower `lowpass`; no reverb |
| Machine-gun double kick | one velocity; no click | alternating velocities; kick's 2–8 kHz |
| Riffs that do not hit | guitars, bass and kick not in unison; loose timing | same rhythm in all three; small deviation |
| Lead disappears | lead in rhythm guitars' register; too little level | lead an octave higher; delay and plate; `lead_presence` in `analyze` (`lead_minus_accompaniment_level_db`, where the lead sounds in five analysis frames or more) |
| Generic | same chug and backbeat throughout | a riff of its own as hook; a breakdown or half-time section; a chord change on an unexpected beat |

