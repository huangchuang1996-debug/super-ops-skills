# Style map: electronic music

Dance music (drum machines, synths, samplers) house to drum and bass, plus listening styles: synthwave, chiptune,
ambient, IDM. Read [style-maps.md](style-maps.md) first for the axes and combining entries; craft in [electronic.md](electronic.md) (form, drums, production, techno, future bass, synthwave, chiptune),
sounds for each role in [electronic-sounds.md](electronic-sounds.md), hip-hop and lo-fi beats in [beats.md](beats.md).

Each entry: seven axes in order (tempo, harmony, melody, rhythm, timbre, form, mix), then skill use. Variants and
neighbours are in [style-map-electronic-variants.md](style-map-electronic-variants.md). Traits are Wikipedia (WP, read
9 November 2026, by article, with its citations) unless another source is named; "no source" marks an axis no source
here covers; Ableton is its Learning Music tempo lesson. Citations: [style-map-electronic-sources.md](style-map-electronic-sources.md).

## Shared by the dance styles

House to Electro share this construction, which differs from songs:

- **The loop is the unit** (Garcia 2005, after Butler 2006): a riff of set length expected to come round again,
  layered, added and taken away — an "ever-changing same", often built up from its parts (Spicer's accumulative form).
  Structural changes fall on multiples of four: beats, bars, eight bars or more.
- **Change by process.** Melody and harmony stay simple, where there are any, rhythms cycle in short loops, and
  variety comes from continuous processes — pitch slides, crescendos, fades, filter sweeps, timbre changes (Smith
  2021). Uplifters and downlifters sit right before and after the hypermetric downbeats where new sounds come in;
  automation gives "the desired balance between repetition and constant change" (Wright 2017, in Smith 2021). Garcia
  hears a techno loop whose clicks rise and fall in frequency over every four bars.
- **Build-up and drop** (Smith 2021, on 2010s trance, big room, progressive and electro house): about seven bars of
  crescendos, rising pitch slides, filter sweeps and snare roll in rhythmic diminution; often a break, nearly
  everything cut but a cue of one to four beats; then the drop, everything including drums and bass returning at the
  core section's start. Breakdowns, usually drumless, use continuous processes to disorient. Writing each part:
  [electronic.md](electronic.md), Form.
- **Two kinds of beat.** House and techno emphasise the main beats with a regular kick (Christodoulou 2020);
  breakbeats, sampled from soul and funk, "de-emphasize strong beats" and stress weak positions (Butler 2006, in
  Christodoulou 2020). Measured dance/electronic tempos and section lengths (Harmonix Set) are in the sources file.
- **Spectrum.** Electronic number ones have the flattest slope Pestana et al. (2013) measured, −0.75 over 100 Hz–10
  kHz (pop −0.94, jazz −1.29), with hip-hop and disco the most top, as electronic recordings "allow and benefit from bigger frequency
extensions". `analyze` sets the master beside it, except
  ambient, often beatless, where percussion's top is missing by design (Elowsson and Friberg 2017;
  [performance-and-mix.md](performance-and-mix.md), Brightness and air).

Family-wide, `review` does not ask about pushes — that rests on rock melodies (Tan, Lustig and Temperley 2019) and
these sources describe syncopation in drums, not melodic anticipations — except UK garage and dubstep, whose basslines
and rhythms are syncopated. For House to EDM trap and Electro it does not ask about short loops, and asks about
literal block repetition only where nothing moves the sound: no filter sweep, gain automation or controller curve on
any part (Smith 2021; Garcia 2005).

## House

Four-on-the-floor, off-beat hats, deep basslines, synth riffs, loops and samples, sparse. `electronic/house`

- Tempo: 115–130 BPM (Ableton); 4/4, 120–130 (WP). Harmony: bass-heavy loops/synth basslines on sampled funk,
  jazz-funk, soul or disco. Melody: synth riffs; vocals often simple repeated words/phrases. Rhythm: kick every beat,
  snare/claps/high percussion on 2 and 4, off-beat hats; claps, shakers, snare, hats syncopate; "poumtchak"
  kick/off-beat-hat alternation (Zeiner-Henriksen 2010). Timbre: TR-808/909/707, synth bass, sampled not session
  players. Form: layered loops; some no verse, one repeated cycle (Garcia 2005). Mix: sparse.
- **Skill**: `drum_synth` with `kit.style` `"909"` or `"808"`, or `blocks.drums` in the `dance` feel with
  `kick="four_floor"`, `pulse="offbeat"`, `backbeat_sound="clap"`, `programmed=True`
  ([building-blocks.md](building-blocks.md)); basses `studio.py sounds --role bass`/`sub_bass`; pianos for garage-house piano;
  pumping `mix.duck` ([electronic.md](electronic.md), Production).

## Techno

Repetitive sequences for a continuous DJ set; the loop's sound changes more than its notes. `electronic/techno`

- Tempo: typically 120–140 BPM (Ableton), common time; WP 120–150 unsourced. Harmony: often ignored for repetitive
  note sequences; melody: repeated sequences. Rhythm: four-on-the-floor; kick, open hat every off-beat
  (Zeiner-Henriksen 2010). Timbre: TR-808/909, sequencers, synths, distinctive synth timbres. Form: loops
  layered/added/removed; climax forecast by drum-loop filter, layers out before it (Garcia 2005). Mix: for continuous
  DJ set.
- **Skill**: [electronic.md](electronic.md), Techno — the pulse, the rumble, the acid line, polymeter, dub chords and
  repetition by process (`mix.filter_sweep`, `automation`, a delay that grows).

## Trance

Repeating melodic phrases over four-on-the-floor, tension to one or two peaks, melody-alone breakdown.
`electronic/trance`

- Tempo: 120–150 BPM, mostly 125–150, 4/4 (WP after Snoman 2009, Hewitt 2008); Ableton techno/trance typically
  120–140. Harmony: minor almost universal; British progressive chords. Melody: repeating phrases; lead motif first
  sliced/simplified before breakdown. Rhythm: kick each downbeat, often an open hat answering upbeat, kick softer than
  house/techno for bassline room; rapid arpeggios; snare rolls rising rate/velocity/loudness pre-transition. Timbre:
  synths; vocals mostly female solo. Form: 16/32-beat phrases, tension to 1–2 peaks/drops, mid climax, soft beatless
  breakdown (melody/atmospherics alone), new build (Smith 2021). Mix: builds/releases plainly announced.
- **Skill**: `supersaw_lead` or `sounds --role lead --character bright`, `trance_pad`, arpeggios on `pluck` or `sounds
  --role pluck` ([electronic-sounds.md](electronic-sounds.md)); bassline with kick room; snare rolls/risers
  ([electronic.md](electronic.md), Form); `mix.gate` for hard trance's gated pads.

## Festival EDM

Big room house: long build-ups, electro-style drop, simple supersaw melodies, large-hall reverb.
`electronic/festival-edm`

- Tempo: 126–132 BPM. Harmony: one bassline plus a high/low line or two sets the mood. Melody: simple, minimal, often
  supersaw. Rhythm: four-on-the-floor; minimal drums, at times kick/tom + two hats. Timbre: supersaw, kick. Form: two
  build-ups with breaks, two drops, 1–2 breakdowns, one build far longer (Smith 2021). Mix: minimalism enlarged by
  hall reverb.
- **Skill**: [electronic.md](electronic.md), Form (big room example), Production (pumping, loudness); `supersaw_lead`
  or a bright Surge lead; `reverb_db` with `space` `"hall"` on the lead.

## Hard dance

Hardstyle and hardcore: overdriven distorted kicks, the kick pitched into a bassline. `electronic/hard-dance`

- Tempo: hardstyle about 140–150 BPM early, 150–160 modern; hardcore 160–200 or more, gabber 140–190. Harmony:
  bassline on pitched kick. Melody: synth melodies; early dissonant "screeches". Rhythm: overdriven hard kicks, often
  offbeat "reverse bass" in same beat. Timbre: kick made bass by distortion/EQ/layering; vocal samples; hardcore
  distorted saw kick. Form: no source. Mix: saturation in hardcore.
- **Skill**: `drum_synth` kick, `mix.saturate` ≥0.5; pitched kick synth `bass_808` (sine, pitch punch), heavy
  `drive`/`saturate`, bassline on beats; reverse bass synth off-beats, `amp` `attack` swelling into next kick — skill
  approximations, not producers' methods. Supersaw/bright Surge leads.

## Drum and bass

Fast chopped syncopated breakbeats over deep sub-bass, pads and samples above. `electronic/drum-and-bass`

- Tempo: usually 160–180 BPM, mostly 170–180 since ~1996; jungle ~160 by 1993; ~140 same elements = breakbeat
  (Ableton; Christodoulou 2020). Harmony: atmospheric pads, light (ambient/jazz samples) or dark (dissonant/sci-fi
  samples). Melody: MCs older; melodic solos jazz-influenced. Rhythm: syncopated 1960s/70s soul/funk breaks — one
  crashing snare-cymbal break above all — sped, chopped smallest, reassembled intricate/asymmetrical ("choppage"),
  stressing weak positions; early jungle bass half breaks' tempo, ~80 (Christodoulou 2020 after Chapman 2003, Butler
  2006). Timbre: deep sub felt through system; reese; hand-played bass rarer. Form: build/breakdown before drop
  switching rhythm/bassline; drums fade to ambient intro, return complex, heavier bass. Mix: sparse, room for deeper
  bass; full range, sub felt > heard.
- **Skill**: no sampled breaks: write break as notes, `funk` feel of the drummers' statistics ([building-blocks.md](building-blocks.md)), 170–175
  BPM, sampled `rusty`/`drum_synth`, rearrange 16th cells bar by bar. `reese_bass`/`sub_bass`
  ([electronic-sounds.md](electronic-sounds.md)); Surge pads light/dark; high-pass `filter_sweep` intro teasing break
  without low end, then opening (ambient-jungle, Christodoulou 2020).

## UK garage

Shuffled syncopated hats and snares, four-on-the-floor or 2-step kicks, chopped pitched vocals. `electronic/uk-garage`

- Tempo: about 130 BPM. Harmony: sub lines; garage house/gospel/R&B influence. Melody: vocals
  chopped/time-stretched/pitch-shifted, phrases as instrument, syllables reversed/shifted. Rhythm: percussive
  shuffled; syncopated hats/cymbals/snares; house kicks or 2-step (kicks 2,4 removed, 3rd shifted); scattered off-beat
  snares/rimshots/woodblocks; syncopated bass. Timbre: synth bass; percussive pads/strings. Form, mix: no source.
- **Skill**: `performance.swing` `{"ratio": 0.6–0.67, "unit": 0.25}` hats/snares (skill starting ratio);
  `blocks.drums` `kick="syncopated"`/`"four_floor"`; short `vocal_ah`+`bend` as chop; `sub_bass`/Surge bass. `review`
  asks about pushes here: the bassline is syncopated.

## Dubstep

Half-time syncopation, snare on beat three, sub-bass or wobble bass, dark and minimal. `electronic/dubstep`

- Tempo: typically 135–145 BPM, mostly 140 (Ableton; WP after McKinnon 2007, CBC); WP 132–142 unsourced. Harmony: dark,
  often minor/Phrygian, tritone dissonance in riff. Melody: mostly instrumental riffs. Rhythm: snare/clap on beat
  three; syncopated, shuffled/tuplets; early closer to 2-step. Timbre: prominent sub; wobble bass, long note
  LFO-shaped on filter cutoff/distortion/volume. Form: intro/main bass-drop/middle/main-like-first/outro; drop often
  after bar 16/32, percussion pausing (often silence), resuming intenser, dominant sub. Mix: minimal vs garage,
  sub-focused.
- **Skill**: `blocks.drums` with `backbeat="half"`; `wobble_bass` (its `lfo` with `rate_beats` 0.5 or 0.25) or
  `sub_bass`/Surge filter-wobble bass ([electronic-sounds.md](electronic-sounds.md)); `mix.mono_below_hz` for the sub.
  `review` asks about pushes here: the rhythms are syncopated.

## Future bass

Warm chords swelling on the beat, risers and arpeggiated chords; dubstep/EDM trap, less abrasive. `electronic/future-bass`

- Tempo: 130–175 BPM, 4/4. Harmony: arpeggiated chords. Melody: vocal chops, vocoders. Rhythm: warmer, less abrasive
  than dubstep and EDM trap. Timbre: automation/LFO on filter cutoff/amplitude, wobbly; twinkly gradual pitch rise in
  pre-drop risers. Form: risers into drops. Mix: no source beyond pumping ([electronic.md](electronic.md)).
- **Skill**: [electronic.md](electronic.md), Future bass — `future_bass_chord` or `sounds --role chords --character
  wide`, ducked by the kick; an `lfo` on pitch or cutoff; `vocal_ah` chops with a dotted-eighth delay.

## EDM trap

Trap 808s and hi-hats with EDM build-ups, drops, breakdowns and rave synths. `electronic/edm-trap`

- Tempo: typically 140 BPM. Harmony: no source. Melody: dark; hip-hop-trap vocal samples. Rhythm: TR-808 as hip-hop
  trap ([beats.md](beats.md)). Timbre: dense rave synths; electro/dub/techno sounds, 808 samples. Form: build-ups,
  strong bass drops, breakdowns. Mix: dynamic and boisterous, against hip-hop trap.
- **Skill**: trap drums/`bass_808` ([beats.md](beats.md), `rolls` hats) + [electronic.md](electronic.md) build/drop;
  `brass_stab`/bright Surge rave leads.

## Electro

Mechanical syncopated TR-808 beats, programmed basslines, arpeggiated riffs, sci-fi effects. `electronic/electro`

- Tempo, form: no source. Harmony: programmed bass; eerie synth strings/pads. Melody: sequenced/arpeggiated synth
  riffs; mostly instrumental, vocoder/speech vocals. Rhythm: electronic breakbeat emulation, syncopated kick,
  snare/clap backbeat, mechanical vs sampled, staccato. Timbre: TR-808 deep kick/handclaps/open+closed
  hats/clave/cowbell; analogue synthesis; atonal FX. Mix: heavy reverb/delay/chorus/phaser.
- **Skill**: `drum_synth` with `kit.style` `"808"` (cowbell 56; no clave), `blocks.drums` with `kick="syncopated"` and
  `programmed=True`; `pluck` or Surge plucks with `arpeggio`; `pwm_strings` or a Surge string machine for the pads;
  `effects` `phaser` and `chorus`. No vocoder: the riff or a lead takes the vocal line.

## Eurobeat

Hi-NRG Italo disco from the early 1990s, popular in Japan: octave bass, thunderous synth riff, repeats rearranged.
`electronic/eurobeat`

- Tempo, mix: no source. Harmony: sequenced octave bass; IV–V–vi "Eurobeat progression" (Uehara et al. 2016 Table 1).
  Melody: very complex; "sabi" technical synth riff, may resemble chorus. Rhythm: tight background percussion. Timbre:
  energetic heavy synths, brass/harp, e-guitars from mid-1990s, riff up to 20 tracks. Form: intro = instrumental
  verse/bridge/chorus; three sections repeated, rearranged each time; riff after intro and chorus.
- **Skill**: `synthwave_bass`/Surge octave bass; `brass_stab`/Surge brass; `vcsl` harp; `fsbs_dist1`/`fsbs_clean`
  guitars; riff doubled on several synths; lead takes vocal line. `review`'s question on literal returns fits the
  style: each return is arranged anew.

## Synthwave

1980s film scores (sci-fi, horror, action) and synth-pop, revived with nostalgia. `electronic/synthwave`

- Tempo: 80–118 BPM; upbeat tracks 128–140. Harmony, melody, form: no source; this skill's four-chord loops are in
  [electronic.md](electronic.md). Rhythm: 1980s LM-1/TR-808, gated-reverb snares (Merlini 2023). Timbre: arpeggiated
  fat early-80s polysynth bass; synths; some 80s rock/metal traits (WP). Mix: thicker present-day EDM (Merlini 2023).
- **Skill**: [electronic.md](electronic.md), Synthwave; `fsbs_dist1` for the rock and metal elements.

## Chiptune

Old console/computer sound chips, or their manner: few voices, simple waves, quick arpeggios. `electronic/chiptune`

- Tempo: no source. Harmony: quick-arpeggio chords, few voices emulating polyphony. Melody: melody/harmony pulse
  channels, bass triangle (Collins 2007; Cook 2023; NESdev in [electronic.md](electronic.md)). Rhythm: noise-channel drums (NESdev). Timbre: pulse duty cycle sets timbre; square/triangle/saw/noise. Form: short loops, choice as much as limit
  (Collins 2007). Mix: dry, skill practice.
- **Skill**: [electronic.md](electronic.md), Chiptune — the NES's channels on `chip_pulse12`, `chip_pulse25`,
  `chip_square`, `chip_triangle`, `chip_noise` and `chip_arp`.

## Ambient

Tone and atmosphere over structure and rhythm; textural, often beatless, calm. `electronic/ambient`

- Tempo: often no beat. Harmony: held/repeated drone notes; minimalism-shared steady drones, consonant harmony.
  Melody: often unstructured. Rhythm: often beatless; repetitive patterns/pulses (minimalism). Timbre: textural
  layers, piano/strings/flute often synth, nature soundscapes. Form: atmosphere over structure. Mix: suits any
  attention, "as ignorable as it is interesting" (Eno in WP).
- **Skill**: slow pads (`sounds --role pad --character slow`, `warm_pad`); sampled pianos/strings/flutes; `noise` air;
  `vcsl_world` ocean drum waves; long reverb (`space` `"hall"`/`"church"`), ringing `tail_seconds`. `review`: no
  loop/static/alike/restatement questions — drones, repetition, structurelessness are the style.

## IDM

Listening music keeping dance's binary rhythms, repetition and forms, with complex rhythm and timbre. `electronic/idm`

- Tempo, harmony: no source. Melody: early melody/atmosphere/emotion (Reynolds). Rhythm: binary made complex;
  "microrhythmic sets", very quick clusters against/suggesting surrounding rhythm (Papavassiliou). Timbre: recorded
  sound as material — granular, slicing, time-stretch, "freezing"; recognisable machine timbres (Papavassiliou;
  Ramsay). Form: conventional, repetitive (Papavassiliou). Mix: reverb/echo space (Ramsay).
- **Skill**: `drum_synth` with rapid groups written as notes (thirty-seconds and finer, rolls); `effects` `bitcrush`,
  `mix.gate`, filter sweeps and delays. No granular synthesis, time-stretching or freezing.

## Treatments by role

Documented processing by role is in [style-map-electronic-treatments.md](style-map-electronic-treatments.md)
(`treatments` in style-maps.json; `studio.py effects --role <role> --style <entry>` lists the tools, these first).
Headline conventions: bass ducked in time with the beat is *usual* in festival EDM and house, *often* in dubstep;
saturation/distortion on 808s and subs is *often*, the lowest band driven far less; synthwave's gated-reverb snare is
*often*. 
## Detail Files

- [style-map-electronic-variants.md](style-map-electronic-variants.md) — each entry's variants and neighbours. Open
  with `muse.read` for a variant (deep house, psytrance, liquid, brostep, kawaii, dark ambient) or to choose between
  neighbouring entries.
- [style-map-electronic-treatments.md](style-map-electronic-treatments.md) — every documented treatment by role, with
  strength, what it was applied to, values and source. Open with `muse.read` when choosing a part's treatment.
- [style-map-electronic-sources.md](style-map-electronic-sources.md) — full bibliography, URLs, read dates, Wikipedia
  articles, works cited through another source, and the Harmonix measurements. Open with `muse.read` when a trait's
  evidence or a citation matters.
