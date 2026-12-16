# Project schema: `music-production/v1`

All `on`, `duration`, CC times, tempo positions and mix automation positions use **quarter-note beats**, including compound meter. Bars in `sections.start_bar` are zero-based. Pitch and program are zero-based MIDI integers. Every count and MIDI value (bars, pitch, velocity, program, bank, CC values) is a JSON integer: `100`, not `100.0`, which validation refuses. Section ids are text of 1–64 characters and note ids of 1–120; neither may hold a control character (a tab too), a line or paragraph separator or a bidirectional formatting character, since both are printed in tables and messages. `validate` also lists, as warnings, any field it does not know with the nearest known name: a misspelt optional field would otherwise do nothing. The export uses 960 ticks per quarter.

This file holds the core every project needs. Field-by-field detail for the clock, mix, loops, track mix, strings and sound selection, performance, engines, and intent fields lives in the detail files listed at the end; open the one for the field you are writing.

## The project

```json
{
  "schema": "music-production/v1",
  "title": "Original piece",
  "version": "1.0.r1",
  "brief": "Musical direction and intended foreground",
  "clock": {
    "bars": 8,
    "meter": [4, 4],
    "tempo": [[0, 108]],
    "tail_seconds": 5
  },
  "sections": [{"id": "theme", "start_bar": 0, "bars": 8, "intent": "Question and answer"}],
  "tracks": [],
  "mix": {"chain": "bus", "rules": 2, "target_lufs": -14}
}
```

`clock.tempo` is a step map of [beat, quarter-note BPM] points starting at beat 0, strictly increasing in time, within 30–300 quarter-note BPM. For 6/8 with dotted-quarter pulse 66, use quarter-note BPM 99. Optional `clock.rubato` (with optional rubato `spans`) shapes the tempo as played — final and phrase ritardandi — while the project keeps the written map; MIDI export, audio and every measurement share the played map. Optional `clock.meters` changes the meter by bar; notes, controllers, tempo points and rubato spans stay in quarter-note beats from the start, and a project with `meters` cannot use `swing`. Both, with their exact shapes and builder forms, are in [schema-clock.md](schema-clock.md).

`clock.tail_seconds` (1–15) is the time kept after the last bar for note releases and reverb. The render's files and `validate`'s `seconds` include it, so a piece asked for at a length is that long in its bars and its files run the tail longer; a game loop folds the tail back onto its start. A master that still sounds at the tail's end fails a full render's `tail_quiet` (a draft says how much longer the tail would have to be: [outputs.md](outputs.md)).

`tracks` must contain 1–64 entries. Sections must cover the entire form without gaps. The fixed meter denominator may be 2, 4, 8 or 16. The bounds are 512 bars, 500,000 notes and 30 minutes; these are resource limits, not compositional targets.

Optional project fields beyond the skeleton: `loop` (below), `harmony`, `decisions`, `authorship`, `revision_history`, `association`, `plan`, `style` and `plugins` ([schema-intent.md](schema-intent.md), harmony in [schema-engines.md](schema-engines.md)).

## The mix

- `chain`: `"bus"` mixes through buses, four generated spaces, a master chain and a delivery limiter; `"room"` (the default, kept for older projects) sends every part dry into one shared room and limits once. See [performance-and-mix.md](performance-and-mix.md).
- `rules` (bus chain only), 1 or 2. Give a new piece 2; a project without the key keeps 1, so it is mixed as it was before 0.6. Version 2 changes the lead bus compressor's threshold, bus saturation, the master limiter, and allows `c80_db`.
- `target_lufs` (−30 to −10; −16 where the field is left out, while `Song` and `studio.py start` write −14): integrated loudness of the master. The bus chain reaches it within 0.3 LU with the true peak at or below −1 dBTP (−2 dBTP for a target louder than −14), where its limiter can; where more gain only goes to the limiter, the master stays under the target and the report says by how much.
- `dynamics` (bus chain only): `"glue"` (the default) or `"wide"` for orchestral and organ music, where no bus compresses or saturates and one gain brings the mix to `target_lufs`, held down rather than limited if the true peak would pass its ceiling.

Further project `mix` fields, all in [schema-mix.md](schema-mix.md): `headphones` (bus only; also writes `headphones.wav`/`.mp3`, parts placed around the listener's head; not for a looped piece), `loudness: "loud"` (bus only; soft clipper before the limiter, `target_lufs` to −8, not with `"wide"`), `mono_below_hz` (40–250), `wow_flutter`, `c80_db` (−5 to 25, with `rules: 2`; the mix's clarity, some part must send to a reverb), `range_lu` (3–30, with `"wide"`; not with `loop`), and the room chain's `peak_ceiling_db`, `max_limit_db` and `room_seconds`.

## Game loops

The optional project `loop`, for music that repeats in a game: `{"start_bar": 0}` loops from the start of that bar (zero-based, like sections) to the end of the last bar; bars before it play once as an intro. The render then also writes `loop.wav` (24-bit, loop points in a `smpl` chunk, a cue point at every section start), `loop.ogg` (Vorbis, `LOOPSTART`/`LOOPLENGTH` comments in samples) and `loop.json` (loop points in samples, seconds and bars). In all three, everything that sounds after the last bar, up to `tail_seconds`, is folded back from the loop start. Optional `loop.layers` (bus chain only) splits the loop into 2–8 layers for vertical layering, every track in exactly one layer, each also written as `layers/<id>.wav` and `.ogg`; together the layers add up to the mix before the master's compressor and limiters. Details, the seam checks and the no-fade-in rule for a loop from bar 1: [schema-loops.md](schema-loops.md) and [game-music.md](game-music.md).

## Tracks

A track:

```json
{
  "id": "piano",
  "name": "Piano foreground",
  "role": "melody",
  "engine": "soundfont",
  "program": 0,
  "bank": 0,
  "drums": false,
  "range": [48, 90],
  "notes": [
    {"id": "piano_b001_n000", "on": 0, "duration": 1.5, "pitch": 74,
     "phrase": "question", "articulation": "connected_line"}
  ],
  "performance": {
    "notes": {"piano_b001_n000": {"velocity": 82, "timing_ms": 0, "gate": 1.02}},
    "cc": [[0, 64, 0], [0.07, 64, 100], [3.97, 64, 0]]
  },
  "mix": {
    "level_dbfs": -25,
    "level_mode": "active_rms",
    "pan": -0.1,
    "highpass": 100,
    "lowpass": 15000,
    "eq": [[280, -1.5]],
    "reverb_db": -17,
    "delay_db": null,
    "automation": [[0, 0], [32, 0]]
  }
}
```

The example track illustrates fields, not a complete eight-bar composition. `studio.py start` writes into a piece's folder (made if missing; its brief and words may be there): a `compose.py` that builds the project with `musiclib.builder` (notes by bar and beat, ids and performance entries made with them) and the valid `song.json` it writes; the music-skill repository's `examples/` holds a complete piece and the script that wrote it.

- `id` is a safe filename token, lower-case letter followed by letters, digits or underscores, maximum 48 characters. Notes have unique stable IDs within a track. Performance keys must exactly match note IDs. Labels are metadata, not executable commands.
- `notes` is the score. `duration` is the intended notation duration. `performance.notes[id]` contains velocity 1–127, onset offset ±100 ms and key-release multiplier `gate` 0.05–1.6, and under version 2 `in`, the digests `expression.apply` writes of what it shaped the note from (`{"note": ..., "phrase": ...}`, 16 hex digits each), which its `keep` reads on the next revision ([performance-and-mix.md](performance-and-mix.md)). The renderer shares the MIDI-rounded tempo clock; it reports same-key retrigger trimming. It does not alter the score to conceal that trimming.
- `role` is a musical label such as `melody`, `countermelody`, `harmony`, `bass`, `rhythm`, `drums`, `texture`, `accent`, `effect`. Use it for review; no role automatically composes notes.
- `engine` is `soundfont`, `synth`, `surge`, `drum_synth`, `additive`, `noise`, `vst3` (0.14: a VST3 instrument the configuration names, `"vst3": {"plugin": "<name>", "state": "<sha256>", "sound": "<a label>"}`, its sound the state `studio.py vst3 setup` saved as `vst3/<sha256>.state` beside the project; the label names it and changes nothing) or `sfizz` (0.14: an SFZ instrument the configuration registered, `"sfizz": {"instrument": "<name>"}`, played by the sfizz_render the user installed; [setup.md](setup.md#sfz-instruments-sfizz)). SoundFont programs are MIDI 0–127. Drums use channel 10 (index 9), each drum part on its own port, so two kits keep their programs and controllers apart. Combined MIDI allocates additional ports after 15 melodic parts; DAW support for port metadata varies. Individual part MIDIs avoid that import ambiguity.
- `range` constrains note pitches for this authored part. It does not certify acoustic playability.
- `cc` holds `[beat, controller, value]`. The engines share the clock; the additive synth supports CC11 expression, CC1 delayed vibrato depth and CC74 brightness. SoundFont CC response depends on the preset. The compiler releases sustain at the end.
- Optional `strings` plays a sampled part by string, as a guitar or a bass is played: every note then names its `string` (1 is the highest), must lie on it, and is written no longer than to its string's next note. The full rules — frets, mutes, same-pitch-on-two-strings, exclusions, builder `fret`/`shape`, the stem receipt — are in [schema-strings-sound.md](schema-strings-sound.md).

### A track's mix

`level_dbfs` is the chosen pre-effect reference level, not a target loudness for each part. It is reached from how the part plays, so softening a part's loudest notes raises all the others (cellos came up about 5 dB in one piece): to change one passage, use `automation`. `level_mode` is `active_rms` or `peak`. Pan is −1 left to +1 right. Sends (`reverb_db`, `delay_db`) are dB relative to the processed part, or `null` to disable.

Everything else a track's `mix` can hold is in [schema-track-mix.md](schema-track-mix.md): `eq` bands (pair or typed object, incl. notch), `highpass`/`lowpass`; bus-chain `bus`, `space`, `depth_m` and `facing`; the production tools in order (`wow_flutter`, `filter_sweep`, `saturate`, `gate`, `delay`, `duck`), `effects` (chorus, phaser, bitcrush, tremolo, flanger), `noise_gate`, `surge_fx` and `vst3_fx` (one or the other, not both); `width`; the optional compressor (it acts after the gain `level_dbfs` sets, at a fixed threshold, so raising `level_dbfs` on a compressed part partly deepens its gain reduction — raise the threshold with the level, or move the other parts) and `delay_quarters`; `automation` (beat/dB pairs, linear in dB and time, sample by sample after the pan; sparse points make long ramps, so include a point near the end of a hold); `around` (the part's place in the headphone version; refused without `mix.headphones`); `move` (a `path` of pan places or a `swing` around `pan`; the part folds to one point, so not with `width` or `depth_m`, and in a loop it must stand in the same place at both ends of the seam); and `amp` (guitar/bass amplifier voices and `drive`, run first on the folded dry synthesis).

### Render-side sound selection

These fields choose recordings for synthesis only. `composition.mid`, `score.mid` and the part MIDIs keep the authored `program`, `bank`, channel and pitches, so the export stays General-MIDI readable: `soundfont` (a bank name from the configuration; SoundFont engine only), `patch` (`{"bank": b, "program": p}` used inside that bank instead of `program`/`bank`), `key_map` (render-time pitch map for non-GM kits), `reverse: true` (sampled parts; each note's recording played backwards into its span, swelling to the note's end), and `character` (0.13; a listed preset's takes rebuilt with another body, bow or breath noise and vibrato, by `seed`, `words`, `params` or a `makeover` with its `purpose`). Banks are addressed as CC0 = bank // 128, CC32 = bank % 128, and FluidSynth runs in MMA bank-select mode, so `bank: 17` really selects bank 17. Full rules and refusals: [schema-strings-sound.md](schema-strings-sound.md).

### Performance controls

Beyond per-note velocity, timing and gate, `performance` can hold `cc_mode` (`step` or `linear`; switch controllers 64–69 always step), `offset_ms` (−300…300, moves the whole performed part; per-note `timing_ms` applies on top), `swing`, `bend` with `bend_range`, `legato` (glide or `"mode": "crossfade"`, with `portamento_ms` and `bow_change_s`), `round_robin`, and `dynamics` with `dynamics_mode` (`"take"` or `"crossfade"`, played on the bank's recorded dynamics; exported MIDI carries the curve as CC1, so the part may not write CC1 itself). MuseScore "Expr." presets (banks 17/18 of MS Basic) are driven by CC2 and are near-silent until CC2 is written; `review` reports a missing CC2. Shapes, ranges, defaults and measured behaviour: [schema-performance.md](schema-performance.md).

### Harmony and the other engines

`harmony` may be a list of `{"bar": 1-based, "beat": 0-based quarter offset (optional), "symbol": "F#m7/A", "transpose_semitones": 0}` (the builder's `song.harmony(bar, beat, symbol)` writes it with beats counted from 1, as notes are). It is documentation for rendering, but `review` uses it to name notes outside the written chord as embellishing tones and to question those not resolved by step; unknown symbols are listed, not guessed, and older free-form harmony objects remain accepted and are not checked.

The engine-specific fields — `synth` (preset and/or patch; a field given beside a preset replaces the preset's whole field), `surge` (curated or catalog patch, `macros`, `fallback`, `tempo_bpm`, `glide_ms`, `velocity_to_cutoff`, `swell`), `drum_synth` (GM keys, optional `kit`), `additive` (`instrument` parameters; keep monophonic lead roles) and `noise` (a note's `articulation` selects `rise`, `impact`, `vinyl` or a decaying transition; pitch is retained for MIDI editing, not acoustic pitch) — are in [schema-engines.md](schema-engines.md).

### Intent fields

Optional `harmony`, `decisions`, `authorship` and `revision_history` retain compositional intent. The renderer never infers or enforces harmony; `review` only questions notes against it. You must author the notes. A decision that begins with a review question's identifier and a colon answers that question and it is not asked again while the question keeps that identifier. Optional `association` keeps what the piece started from beside the request (SKILL.md, step 2), or `{"none": "<why>"}` where the user asked for none. Optional `plan` is the piece's plan as data, written before the notes and kept; every field is optional and it has no form to fill, and `review` reads the score against each commitment. Optional `style` places the piece on the style maps ([style-maps.md](style-maps.md)); the renderer does not read it, `review` takes each check's limits from the governing entry, and `validate` refuses an entry the maps do not have. Optional `plugins` (0.14) pins the version of each plugin the project's references name; a pin is data and installs and enables nothing. Shapes, examples and how `review` reads each: [schema-intent.md](schema-intent.md).

## Revision and reproducibility

Change the score, performance or mix in a new JSON revision. Keep note IDs when the musical event survives. `revise` offers a narrow pitch/velocity/duration edit; complex edits can be made directly in JSON and validated. A render snapshot plus the exact runtime hashes identifies a result. Cross-platform or different binary versions may not produce identical samples. Raw synthesis cache keys include clock, note/performance/instrument settings, SoundFont/FluidSynth hashes and synthesis code. Mix changes intentionally reuse those raw stems.

## Detail Files

- [schema-clock.md](schema-clock.md) — `clock.rubato`, rubato `spans`, `clock.meters` and `tail_seconds` in full. Open when writing rubato or meter changes, or checking the tail.
- [schema-mix.md](schema-mix.md) — the project `mix` in full: `headphones`, `loudness`, `mono_below_hz`, `wow_flutter`, `target_lufs`, `dynamics`, `rules`, `c80_db`, `range_lu`, and the room chain's fields. Open when setting any of them.
- [schema-loops.md](schema-loops.md) — `loop` and `loop.layers`, the loop files, cue points, seam checks and layer sums. Open when writing a game loop.
- [schema-track-mix.md](schema-track-mix.md) — a track's `mix` in full: level, EQ, filters, `bus`/`space`/`depth_m`/`facing`, production tools, `effects`, `noise_gate`, `surge_fx`, `vst3_fx`, `width`, compressor, `automation`, `around`, `move`, `amp`. Open when setting any track mix field beyond level, pan and sends.
- [schema-strings-sound.md](schema-strings-sound.md) — playing a part by `strings`, and render-side sound selection (`soundfont`, `patch`, `key_map`, `reverse`, `character`). Open when writing a strung part or choosing its recording.
- [schema-performance.md](schema-performance.md) — `performance.cc_mode`, `offset_ms`, `swing`, `bend`, `legato` (glide and crossfade), `round_robin`, `dynamics` and `dynamics_mode`. Open when writing any of them.
- [schema-engines.md](schema-engines.md) — `harmony` for review, and the `synth`, `surge`, `drum_synth`, `additive` and `noise` engine fields. Open when writing one of those parts.
- [schema-intent.md](schema-intent.md) — `decisions`, `association`, `plan`, `style` and `plugins`, with examples and how `review` reads them. Open when writing any intent field.
