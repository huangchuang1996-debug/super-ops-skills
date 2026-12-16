# Style map: rock and metal

Guitar bands, classic rock to post-rock, traditional heavy metal to its extreme forms. Read
[style-maps.md](style-maps.md) first (axes, combining); craft in [rock-and-metal.md](rock-and-metal.md),
[anime-opening.md](anime-opening.md) for a J-rock cue, [pop-and-ballad.md](pop-and-ballad.md) for the power ballad.

Each entry: seven axes (tempo, harmony, melody, rhythm, timbre, form, mix), then skill use. Variants and
neighbours are in [style-map-rock-variants.md](style-map-rock-variants.md). Source tags: WP is Wikipedia, by
article, read 9 November 2026 (6 November for the articles in [rock-and-metal.md](rock-and-metal.md)); other
sources are by author and year; an unnamed axis trait is from the entry's WP article. Citations/numbers:
[style-map-rock-sources.md](style-map-rock-sources.md).

## Shared by the family

- **Chords.** In 100 rock-canon songs, IV was commonest after I, especially before the tonic, ♭VII the
  commonest root outside the major scale (de Clercq and Temperley 2011). Classic rock modal patterns:
  double-plagal ♭VII–IV–I, Aeolian ♭VI–♭VII–i, pentatonic-built chords (Biamonte 2010).
- **Melody.** Non-chord tones often unresolved, mostly in pentatonic verses; choruses bring melody and chords
  closer (Temperley 2007).
- **Distortion.** It lowers sensory consonance, most with complex harmony (Herbst 2018); under it, power chords
  and major triads sound clearly pleasanter than minor triads and altered dominants, so more distorted styles
  rely more on power chords (Herbst 2019); it gives most chords a major quality (Lilja 2015).
- **The band.** Backbeat (OMT, Drumbeats); tight drums — small timing deviations did not improve a simple
  pattern's groove (Frühauf, Kopiez and Platz 2013); rhythm guitars at least twice, panned apart (Mynett 2017;
  decade counts in the sources file).
- **Form.** Since the mid-1960s, rock/pop default: verse–chorus rotation twice, contrasting bridge, rotation
  again, often shortened or altered (compound AABA: Covach 2005, Temperley 2018, in Hudson 2021; counts in the
  sources file).
- **Riffs.** Metal is riff modules: one riff repeated, often 2, 4 or 8 times, a new module where riff, texture
  or instrumentation changes, usually in unison (Pillsbury 2006, in Hudson 2021; Hudson 2021). Early American
  hardcore: the riff is every instrument's material (Easley 2015, four bands). Metal since 2000: the guitar riff
  goes with the drums' time feel (rock-and-metal.md, Writing the guitar part: Garza 2021).
- **Measured; spectrum.** Harmonix Set tempos and section lengths for songs labelled rock, metal and
  alternative are in the sources file (the set's labels, not this map's). Number ones tagged rock slope −0.98
  on Pestana et al. (2013)'s log-log measure over 100 Hz–10 kHz (pop −0.94), no split by sub-genre; `analyze`
  sets the master beside it ([performance-and-mix.md](performance-and-mix.md), Brightness and air).

Family-wide, `review` does not ask about parallel fifths/octaves: power chords move in parallel fifths by
design (Herbst 2019; Lilja 2015), guitars and bass play the same riff (WP Doom metal). The pushes question
stays (Tan, Lustig and Temperley 2019, on rock melodies).

## Classic and hard rock

Backbeat band, pentatonic riffs, bending lead. `rock/classic-hard`

- Tempo: no source read; from the brief. Harmony: IV and ♭VII; the double-plagal and Aeolian patterns; power
  chords and open chords (de Clercq and Temperley 2011; Biamonte 2010). Melody: minor-pentatonic
  riffs; a lead with bends; pentatonic verse melodies apart from the chords (Temperley 2007).
  Rhythm: the backbeat; eighths on the hi-hat or ride (OMT, Drumbeats). Timbre: electric guitars,
  aggressive and distorted, as rhythm instruments on repetitive riffs and as the solo lead; the bass with the
  drums behind them. Form: verse–chorus with a pre-chorus, a solo in the bridge's place
  (Summach 2011; rock-and-metal.md, Form). Mix: no source read beyond this skill's delivery
  at −14 LUFS (rock-and-metal.md, The mix).
- **Skill**: rock-and-metal.md: the direct guitar through `mix.amp`, played by string (the
  three amplified FSBS banks remain), `rusty`, the bass banks and the amplifier's `bass` voice; `blocks.drums`
  in the `rock` feel ([building-blocks.md](building-blocks.md)).

## Punk

Short, fast, riff-based. Axes Pearson (2019) on 1977 punk unless named; later forms are variants. `rock/punk`

- Tempo: usually under 200 BPM (about 150 and about 180 on its two best-known bands).
  Harmony: for the most part power chords (root, fifth, octave), which act more as timbre and line than as
  harmony; diatonic collections. Melody: short, simple, fast-moving riffs, the bass usually on the chords'
  roots; vocal lines mostly on the roots, in a small range; basic guitar breaks rather than long solos.
  Rhythm: a fast rock beat — snare on two and four, kick centred on one and three
  with variations; time on the hi-hat's edge once or twice a beat, crash or ride accents where the riff arrives.
  Timbre: a heavily distorted guitar, bass, drums and voice. Form: verse–chorus as in rock, intros and bridges
  by the song; tracks of two or three minutes. Mix: heavy, dry drums, against arena-rock overproduction (WP Punk rock).
- **Skill**: the punk row of rock-and-metal.md and its power-chord riffs (Writing the
  guitar part); `blocks.drums` with `pulse="eighth"`, the snare on every beat for a lift written by hand.

## Alternative and indie

Clean verse against a loud, distorted chorus. `rock/alternative`

- Tempo: measured here on 33 Harmonix Set songs labelled alternative: a median 96 BPM, the middle 80% between
  78 and 135 (Nieto et al. 2019; section lengths in the sources file). Harmony: power chords. Melody: chiming riffs; melodic guitar interplay (WP Indie rock). Rhythm: the backbeat; toms in the verse (rock-and-metal.md, the Brief's table). Timbre: guitars that
  "blast out power chords, pick out chiming riffs, buzz with fuzztone and squeal in feedback" (Jon Pareles,
  "A New Kind of Rock", *The New York Times*, 5 March 1989, quoted in WP Alternative rock; the article itself not
  read); in indie music timbre, more than harmony, is what sets a band apart from the mainstream (Blake 2012).
  Form: the clean, thin verse against a distorted chorus is this skill's (rock-and-metal.md,
  Form). Mix: no source read.
- **Skill**: a clean verse and a driven chorus on the direct guitar (`mix.amp`: `clean` with the `chorus`
  effect, then `crunch` on a second part), or `fsbs_clean` and the distorted banks.

## Shoegaze

A layered guitar wash; no instrument stands out. `rock/shoegaze`

- Tempo, harmony, rhythm: no source read. Melody: ethereal, swirling, obscured vocals. Timbre:
  long, droning guitar sounds; on the recording Blake (2012) studies, many takes of one riff layered with
  feedback into a dense wash of distortion that hides the pitches; layered guitars, distorted, flanged or
  pitch-bent; pedals for distortion, chorus, tremolo, delay and reverb. Form: extended forms
  (Blake 2012). Mix: one blended wash in which no single instrument stands out; the voices barely heard in the
  guitars (same recording; WP; Blake 2012).
- **Skill**: two or more distorted guitar parts with `bend` and `effects` `chorus` or `phaser`, long
  `reverb_db` and `mix.delay`; a lead set into the wash, not over it. `vocal_ah` for a wordless voice.

## Post-rock

Texture and atmosphere instead of songs, built to a climax. `rock/post-rock`

- Tempo: no source read. Harmony: a piece unified by one short progression, two chords in one example
  (Osborn 2011). Melody: a melodic theme, if any, on the lead guitar or keyboard; voices, when present, as one
  more layer (Osborn 2011). Rhythm: patterns and minimal arrangements. Timbre: rock
  instruments with electronics; the exploration of textures and timbres. Form: through-composed — often a single
  motive developed by texture, timbre and dynamics, a structural crescendo or decrescendo; a volume climax at
  the end a recognisable trope (Osborn 2011). Mix: atmosphere and mood over conventional rock technique.
- **Skill**: the clean and distorted guitars with delays and long reverbs, pads, the pianos; the crescendo
  written in layers entering and velocities rising, the climax saved for the end. `review` does not ask about a
  part's loop or a static texture here: one motive developed by texture, timbre and dynamics is the form
  (Osborn 2011).

## Progressive rock

Jazz, folk and classical techniques; extended, virtuosic. `rock/progressive`

- Tempo: no source read. Harmony: some harmonic language taken from jazz and from the classical music of the
  19th century; complex chord changes in the Canterbury scene. Melody: long solos. Rhythm:
  no source read for the style as a whole; math rock in the variants file. Timbre: the instrumentation of rock;
  wind instruments in the Canterbury scene; technology for new sounds. Form: extended pieces; non-recapitulating
  groups of sections (WP; Osborn 2011). Mix: the studio, not the stage, the focus: music for
  listening.
- **Skill**: the rock band with the keys row of rock-and-metal.md (organs, pianos), the
  winds of the orchestral banks; meters other than 4/4 in the clock.

## Surf

Instrumental, reverb-drenched guitars like waves. `rock/surf`

- Tempo: medium to fast. Harmony: no source read. Melody: the guitar carries the whole song in
  the voice's place; mostly minor and major pentatonics and modes such as Dorian and Mixolydian; Phrygian
  dominant over a major chord for a Spanish or Eastern colour; influences from Mexico and the Middle East in
  the founding style (Schmidt, in Sharma 2021). Rhythm: almost always straight 4/4; rapid
  alternate picking; tremolo picking and muted picking. Timbre: "sparkling, reverberated tones", almost clean
  yet with a distorted sound's force; the vibrato arm, at times to extremes; electric guitars through a "wet"
  spring reverb. Form: instrumental. Mix: the reverb as the sound.
- **Skill**: `fsbs_clean`, or the direct guitar on `clean` or `edge` (rock-and-metal.md),
  with a high `reverb_db` on the plate and fast repeated notes for the picking (`gate` short; on a part played
  by string, `"mute": "palm"` for the muted picking); `rusty` and `bass_pick`. The spring reverb: Surge XT's
  (`mix.surge_fx` `spring_reverb`, [processing.md](processing.md)), wet as the style has it; without Surge XT
  Effects the plate stands in.

## Heavy metal

Loud distorted guitars, gallop, twin leads, solos. `rock/heavy-metal`

- Tempo: slow in the early style, faster from the late 1970s (rock-and-metal.md, the
  Brief's table). Harmony: Aeolian and Phrygian riffs, modal progressions, the tritone and chromatic motion,
  pedal points; power chords (rock-and-metal.md: WP Heavy metal music, Walser 1993).
  Melody: one guitar solo or more, where the player shows virtuosity; twin leads in thirds (WP Heavy metal
  music; rock-and-metal.md). Rhythm: emphatic rhythms with less syncopation than hard rock;
  the gallop in guitars and bass, often doubled by the kick; palm-muted crunch. In metal since 2000, across its
  kinds: the pedal-tone riff, a repeated palm-muted low note under fretted notes played open, on the beat's
  division (Garza 2021). Timbre: distorted guitars at moderate gain played loud; a
  prominent bass in interplay with the guitar (1980s decade tracks in the sources file). Form: the family's
  rotation with a bridge is the default of Hudson's corpus, which begins nearly every song by building the riff
  up an instrument at a time (counts in the sources file). Mix: loudness; bass and drums packed dense.
- **Skill**: rock-and-metal.md: the gallop, the palm-muted chugs (`"mute": "palm"` on the
  direct guitar; a part of their own on the amplified banks), twin leads, the Aeolian and Phrygian riffs, the
  buildup of an intro, the mix.

## Thrash

Fast, aggressive, palm-muted, shredding. `rock/thrash`

- Tempo: fast. Harmony: chromatic steps, tritones and diminished intervals rather than one
  scale (rock-and-metal.md: WP Thrash metal). Melody: high-register solos, shredding: sweep
  picking, legato, alternate and tremolo picking, tapping. Rhythm: fast percussive beats; the
  thrash beat, kick and snare alternating on eighths; double kick. In metal since 2000, pedal-tone riffs above
  all here and in death metal: a repeated palm-muted note, typically the open low string, under fretted notes
  played open, in normal or double time (rock-and-metal.md; Garza 2021).
  Timbre: heavily distorted, often palm-muted power chords; scooped mids and a tightly compressed tone (1990s
  decade tracks in the sources file). Form: Hudson's corpus, whose
  default is the rotation with a bridge, includes thrash albums (no count for thrash alone); in thrash the
  intensity builds through each verse to its chorus (Pillsbury 2006); a few thrash bands seem to avoid compound
  AABA (Hudson 2021; Pillsbury 2006, in Hudson 2021). Mix: no source read beyond the tone above.
- **Skill**: the thrash row of rock-and-metal.md; `eq` cuts in the mids of the rhythm
  guitars for the scooped tone (this skill's reading of it).

## Power metal

Epic, anthemic, double-kick stream, neoclassical solos. `rock/power-metal`

- Tempo: mid to fast. Harmony: chords that change once a bar or slower under rapid streams of
  notes (rock-and-metal.md: WP Power metal). Melody: anthemic choruses; fast, neoclassical
  solos, natural and harmonic minor (rock-and-metal.md). Rhythm: a constant
  stream of sixteenths on the double kick, or thrash-style bursts. Timbre: keyboards; in the symphonic branch,
  orchestral elements. Form: anthemic choruses. Mix: heavy and epic in the traditional branch;
  lighter and uplifting in the symphonic one.
- **Skill**: the power-metal row of rock-and-metal.md; the orchestra row for the symphonic
  branch.

## Extreme metal

Death and black metal: blast beats, tremolo picking, harsh vocals. Axes WP Death/Black metal unless named.
`rock/extreme-metal`

- Tempo: fast, black metal's tempos sometimes near 300 BPM; abrupt changes of tempo, key and meter in death
  metal. Harmony: minor keys or atonality; chromatic chord progressions; in
  black metal, dissonance, scales and intervals chosen for dread. Melody: growled (death) or shrieked (black)
  vocals. Rhythm: blast beats and double kick; tremolo picking and palm muting. In metal since 2000, the
  tremolo riff (constant double picking at very fast tempos, single notes or chords) goes with feels faster
  than double time: in the traditional blast beat kick and snare alternate at four times normal time's rate. In
  black metal a cymbal on the beat's divisions at such speeds makes a wash producers of most genres avoid and
  black metal keeps (Garza 2021, technique after Hagen 2011). Timbre: heavily distorted, low-tuned guitars (death; tunings in the sources
  file); heavily distorted guitars playing power chords and tremolo picking with the strings unmuted, the bass
  following the riff (black); keyboards in some. Form: unconventional song structures (black). Given as
  tentative, from a handful of songs: some black metal repeats one riff for minutes, tempo and blast beats
  fixed even through a conventional form; technical death metal tends away from compound AABA (Dekovich),
  melodic death metal often verse–chorus (Smialek 2016) (Hudson 2021, reporting both). Mix: raw, lo-fi recording in black metal; an emphasis on atmosphere.
- **Skill**: the blast beat and the double kick on `rusty` (rock-and-metal.md, Metal
  figures); tremolo picking as fast repeated sixteenths or thirty-seconds on the distorted banks; the banks
  reach B1, so lower tunings cannot be played. No growled or shrieked voice: a lead or the riffs carry the line.

## Doom

Slow, low, thick, repetitive minor riffs. `rock/doom`

- Tempo: slow tempos throughout; slow time feels: half time, and slower still, the kick in one bar and the
  snare in the next (Garza 2021). Harmony: minor tonality, much dissonance, the tritone above all;
  harmonic progression counts for little. Melody: clean vocals sung with despair in the
  traditional style. Rhythm: repetitive rhythms; in metal since 2000, riffs of notes longer than a beat, which
  reinforce a slow feel's stasis and open space (Garza 2021). Timbre: guitars and bass tuned
  down, with much distortion: a thick, heavy tone; guitars and bass on the same riff. Form:
  little regard to musical structure. Mix: a wall of sound, loud and heavy in the bass.
- **Skill**: the distorted banks at their lowest (B1) with `bass_darkblack`'s low B; slow tempos; long notes
  that ring under `reverb_db`. `review` does not ask about a part's loop here: rhythms that repeat, with little
  attention to harmonic progression or to structure, are the style (WP Doom metal).

## Metalcore

Metal plus hardcore: melodic choruses, breakdowns. `rock/metalcore`

- Tempo: breakdowns slow and intense. Harmony: low-tuned power chords and open-string chugs
  (rock-and-metal.md). Melody: melodic choruses; clean singing against harsh
  shouting and screaming. Rhythm: double kick; in breakdowns a half-time snare with the kick in
  unison with the chugs. In metal since 2000, the breakdown riff: low notes in uneven rhythms, guitars and bass
  in unison and sometimes the kick, staccato with silence between the strokes, crash or China cymbals. In double
  time, riffs that leave weak beats out with rests or ties, played open, on the kick's and the snare's rhythm
  (rock-and-metal.md; Garza 2021). Timbre: guitar riffs tuned low and played
  percussively. Form: aggressive verse, melodic chorus, the breakdown as a section of its own, in
  virtually every song of the metalcore bands Hudson names; most breakdowns, not all, on a half-time backbeat
  (Gamble 2019, read and as Hudson 2021 reports it). Mix: a highly produced sound.
- **Skill**: the metalcore row and the breakdown of rock-and-metal.md.

## Nu metal

Down-tuned syncopated riffs, hip-hop voices, rarely a solo. `rock/nu-metal`

- Tempo: no source read. Harmony: down-tuned seven-string guitars for a heavier sound. Melody:
  rhythmic vocals from hip-hop: singing, rapping, screaming; rarely guitar solos. Rhythm: the instrumentation
  heavily syncopated; rhythm over technique. Timbre: seven-string guitars; at times a DJ's samples, scratching
  and electronic backgrounds. Form: shorter works, verse–chorus–middle-eight (Cope 2010, quoted in Hudson 2021,
  who finds that format mainstream metal's default too). Mix: intro riff on one guitar panned hard to a side,
  band entry filling the image (Smialek 2016, in Hudson 2021, tying the panning to late-1990s nu metal; Hudson
  finds building intros across metal).
- **Skill**: the distorted banks down to B1, the seven-string's low B; syncopated riffs with the kick;
  `drum_synth` or Surge textures for the electronic layer. No scratching: the banks hold no turntable.

## Treatments by role

In [style-map-rock-treatments.md](style-map-rock-treatments.md) (`treatments` in style-maps.json;
`studio.py effects --role <role> --style <entry>` lists the tools, these first). Headlines: distorted metal
rhythm guitars *often* uncompressed; bass compression 4:1+ *often* (metal: two in series, 8:1 or 10:1), ducked
on the kick rarely over 2–3 dB, 1 kHz brought out; surf *often* heavy reverb and tremolo; punk documented dry.

## Sources

Bibliography/evidence: [style-map-rock-sources.md](style-map-rock-sources.md).

## Detail Files

- [style-map-rock-variants.md](style-map-rock-variants.md) — variants and neighbours per entry. Open with
  `muse.read` for a variant or to choose between neighbouring entries.
- [style-map-rock-treatments.md](style-map-rock-treatments.md) — documented treatments by role. Open with
  `muse.read` when choosing a part's treatment.
- [style-map-rock-sources.md](style-map-rock-sources.md) — bibliography, URLs, read dates and measured
  evidence. Open with `muse.read` when evidence or a citation matters.
