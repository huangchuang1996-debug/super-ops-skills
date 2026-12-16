# Round and render outputs — full keys

Full key-by-key detail for `round.json`, `report.json`, the render-folder contract and `stem_receipts.json`. Start at [outputs.md](outputs.md) for the essentials.

## round.json

`studio.py round` writes `review/` and `render/` (a draft, with `analysis.json` and `compare_<previous>.json`) and
`round.json`, from the moment the round's folder is made (so the file's being there does not say the round is done:
until it is, `status` reads `FAIL` with `failed` null and there is no `runtime_seconds`; wait for the command itself
to end, or for `runtime_seconds`, which a round that failed has too: then `failed` says where): `kind` and `title` (what made the folder and of which piece),
`status` (the render's; `FAIL` if it did not finish), `failed` (null, or the `step` that stopped the round and its
`error`), `questions` (how many review questions), `new_questions` and `gone_questions` (with `--previous` a round
made by this version: the identifiers of the questions this round asks that the round before did not, and of those
it asked that are gone; a fix that raises another question shows in the first), `answered_moved` (where there are any:
the questions a decision answers whose figures or places moved since that round, as `id`, `was` and `now`, the two counts
where the question begins with one and more are counted now, else null; for a question that round neither asked nor
answered `was` is 0 and `now` its count, or null where it begins with no count; the decision still answers them, so check that it covers what is there), `project` and `previous` (relative
to the round's folder), the
relative paths `review`, `render`, `analysis`, `compare`, `seconds` per step and `runtime_seconds`. With `--clip`, the comparison's `clip` names the old-then-new MP3
(or why it was not made). A round's folder can stand for its render wherever a command takes a render folder;
`compare` of two rounds names its report after the first, and `analyze` of a round needs `--output` (the round wrote
its `analysis.json`).
With a `plan` in the project, the round also records `plan` (the plan as it stands in this round), `plan_first` (the
plan as first written, carried from round to round so that it outlives the earlier rounds' folders) and, where the
two differ, `plan_changed` (`identity`, `high_point`, `section <id>`). A round whose project has no plan any more
still carries `plan_first` on, and its `plan_changed` says the whole plan is gone.
Where a section of the plan gives an `intensity` (0.12), the round's last stage records `arc`, a description: `sections`
(each planned section's `intensity` beside the render's `rms_dbfs` for it), `high_point` (every section with the largest
intensity), `louder_than_high_point` (a section planned lower that measures at least `margin_db`, 1 dB, this skill's
margin, above the quietest high point, with `above_db`), `not_measured` and `not_in_piece` (a planned section the piece does not have yet, such as a staged piece's unwritten coda: ranked with the others, so a high point still to be written stays the high point); the summary prints it in one line. Never a question.

## report.json (render)

| Key | What it holds |
|---|---|
| `status` | `TECHNICAL_PASS_AUDITION_PENDING` (a full render), `DRAFT_PASS` (a draft: deliver a full render), `FAIL` |
| `failed` | only in a render that stopped before its report: `after_stage` (the last stage it finished, as in `stage_seconds`), `part` (the first part that stopped, or null) and `error`; such a report holds `status`, `title`, `draft`, `stage_seconds` and `runtime_seconds` besides. `--previous`, `compare` and `analyze --reference` refuse it |
| `draft`, `left_out` | whether it is a draft, and in a draft only, what it leaves out (master.flac, in a bus-chain render the MP3 check, a loop's Ogg copies and layers) |
| `earlier_delivery_removed` | only in a draft taken up (`--resume`) in a folder that held a full render: that render's `master.flac`, `loop.ogg` and layer files, which the draft removed as an earlier master's; a full render makes them again |
| `delivery_needs`, `tail` | where the master still sounds in its last 50 ms (the check `tail_quiet`, under −60 dBFS): `tail` gives `last_50ms_dbfs`, `falling_db_per_second` (a line through the last second's level), `rises_at_the_end` (the last fifth of a second rises by 3 dB a second or more: a note or an echo that begins there, or a level that is raised) and `more_seconds_estimated` (how much longer `clock.tail_seconds` would have to be, to the next half second; null where the level falls by less than 3 dB a second or rises at the end). A full render fails on it. A draft passes and lists `tail_quiet` in `delivery_needs`, and its summary says so at every draft until the tail is long enough |
| `checks` | every delivery check, true or false: finite audio, no clipping, the true-peak ceiling, the exact length, 48 kHz 24-bit stereo, a quiet tail, the MIDI note count and no stuck note, the tools' and banks' hashes, the MP3's loudness, the buses and returns adding up to the premix, the loop's points and cues |
| `master`, `premaster` | the delivered master and the mix before mastering: `integrated_lufs`, `true_peak_dbtp`, `lra_lu` (loudness range, EBU Tech 3342), `sample_peak_dbfs`, `clipped_samples`, `frames`, `seconds`, `sha256`; the master also `highest_sample`: where its highest sample lies (`seconds`, and `bar`, or `in_tail` past the last bar) |
| `silent_end_seconds`, `clock_tail_seconds` | how long the file ends under -60 dBFS, and the project's tail (not for a loop, which folds its tail); from 3 s, on a tail longer than the least of 1 s, the summary says a shorter `clock.tail_seconds` would end it sooner |
| `mastering` | the bus chain's record: `target_lufs`, `mixed` (after the master chain), `passes` (each delivery pass: gain, limiter ceiling, loudness, true peak), `limiting_db` (level the clipper and limiter took per section), `true_peak_ceiling_dbtp` (−1, or −2 above −14 LUFS), `limiter_dbfs`; where the master ends more than 0.3 LU from its target, `missed_target_lu` (master minus target) and, for one under it, `lufs_without_limiting` (the loudness one gain gives without limiting), with `gain_stopped` where a step of the gain stopped raising the loudness; the last pass holds `trim_db` where the passes left the true peak over the ceiling and one gain after the limiter brought it under; with `dynamics: "wide"` also `peak_held_db` and `lra_lu` and no `limiting_db`, and with `mix.range_lu` also `range`. With `mix.rules: 2` also `rules`. A wide master under version 2 has no limiter at all: its `limiter_dbfs` and its pass's `limit_dbfs` are `null`, and it has none of the fields that follow. A glue or loud master under version 2 has `limiter_dbtp` (the true peak the limiter aimed at) in place of `limiter_dbfs`, and `limiter`: `release_ms`, `lookahead_ms`, `share_of_time_pct` (how much of the piece it worked in) and `deepest_db`; each pass then holds `limit_dbtp` and `taken_db` (the level the clipper and limiter took, which the gain put back) |
| `buses` | `assignment` (part to bus), `spaces` (part to reverb), `returns` (the reverb and delay returns, file names in `returns/`; the `bus_*.wav` beside them are not listed), `level_change_db` (each bus against the sum of its stems, also in bus_level_change_db.json), `sum_minus_premix_peak_dbfs`. With `mix.rules: 2` also `rules`, what the mix set from the project, kept in `returns/mix_rules.json` too: `lead_threshold_dbfs` (the lead bus's compressor threshold, 6 dB over the loudest lead part's written level; `null` without a lead part and in a wide mix, where no bus compresses) and `reverb` (`null`, or with `mix.c80_db` the returns' `gain_db` and `c80_asked_db`, `c80_written_db`, `c80_db` and `c80_reached`) |
| `sections` | per section: `start_seconds`, `end_seconds`, `rms_dbfs`, `side_mid_db`, `active_tracks` |
| `mp3` | `mp3_lufs`, `mp3_true_peak_dbtp`, `matches` (within 0.2 LU of the master's loudness plus `gain_db`, the gain the encode took to meet the ceiling: a master at -0.85 LUFS encoded with -0.31 dB is matched against -1.16), `encodes` and `gain_db` (0.12: the MP3 is encoded again, at most three times, while its decoded true peak is over the ceiling), `ceiling_dbtp`, `ceiling_met`, `over_full_scale` (the decoded MP3's true peak above 0 dBTP, named in the summary); none in a draft |
| `headphones` | with `mix.headphones`: `file` (headphones.wav, beside it headphones.mp3), `integrated_lufs`, `true_peak_dbtp`, `reflections` (whether the room's first reflections are in), `responses` (the head responses' source and licence), `parts` (per part: `points`, 1 or 3, with `side_db` where its two channels differ; `by`, how its place is given; `lowest_degrees` and `highest_degrees`, clockwise from straight ahead and not wrapped at 360), `left_out` (what of the mix the headphone version does without), `limiting_db`. Its own stems, buses and returns are in `headphones/`; `process_seconds` has its FFmpeg runs under `headphone version`. `compare` compares `headphones.wav` where either render has one |
| `loop` | a game loop: `start_sample`, `end_sample`, `length_samples`, `bpm`, `bar_beats` and `beat_count` (null where the tempo changes), `sections` (cue points), `files`, `gain_db`, `seam` (meter, timbre, pitch, abruptness and volume across the loop point; `seam.abruptness.folded_tail_lufs` is every lap of the tail that lies over the loop's first second), `layers` |
| `surge_fx` | parts with `mix.surge_fx`: `applied` (part to `level_change_db`) and `bypassed` (part to the reason); a headphone version whose chain did otherwise than its part's is in either as "<part> (headphone version)", from the receipts, also where a stem came from the cache; `varies` (part to the effects and controls set to vary, where any is) and `headphones_own_take` (parts whose headphone version ran such a chain again, the stem's take not kept) |
| `direct_audio_listening_performed`, `perceptual_quality` | `false`, and the words `Not certified by numeric checks; user audition pending`: in every render that completes (a render that stopped has the fields `failed` names), as no render listens and its checks say nothing of how the piece sounds |
| `cache_hits`, `stems_reused`, `stem_count` | how many parts' raw synthesis, and processed stems, came from the cache, and how many stems (each part's own in its receipt) |
| `stage_seconds`, `process_seconds`, `runtime_seconds` | seconds per stage (with the moments between stages, which they do not count, they add up to the runtime) and in FFmpeg by kind |
| `validation`, `dependencies`, `project_sha256`, `renderer_sha256` | the project's validation (`project_sha256` is the SHA-256 of the project as compact JSON with sorted keys, UTF-8, not of the file's bytes), the tools and banks with their hashes and no local path; `dependencies.character_banks` names, by part, the small bank a part with a `character` played (its cache entry's `key`, its `sha256` and the configured bank it was `derived_from`); `dependencies.parts` (0.14), by part, what played it beside FluidSynth and the banks, by hash and with no path: `surge` (Surge XT's, pedalboard's, the patch's and the host's hashes, what `plays`: Surge XT or its fallback and why), `vst3` (the plugin's `binary`, its `component`, the `state`, the `host`'s and pedalboard's hashes, the rate, buffer and priming, the `events` digest), `sfizz` (the `program`'s hash and the `instrument`'s digest), and a part's effect chain as its stem's key takes it (`surge_fx`, `vst3_fx`) |

## The render folder as a contract (0.14)

A render's `report.json` says which of the files it guarantees it wrote, for a plugin or any other reader of the folder:
`"outputs_contract": 1` and `"outputs"`, `{"<file>": true|false}` for `report.json`, `master.wav`, `preview.mp3`,
`stem_receipts.json`, `project.json`, `master.flac`, `effective.json` and each `stems/<id>.wav`. A reader checks `status`, then
`outputs`, and opens only what `outputs` lists as written (`musiclib.contract.read(<render folder>)` does it: it returns `{"contract": 1 or null, "status", "interrupted", "failed_checks", "files": {name: written}}`, and raises where the folder has no report, where the report names a contract version this skill does not read, or where a version-1 `outputs` is not such a map). The contract covers those files alone: the render's other files (a loop's `loop.wav`, `loop.ogg` and `loop.json`, `composition.mid`, `midi/`, the `vst3/` states, logs) are its own record (the loop's files in [game-music.md](game-music.md#delivery), the others in [commands.md](commands.md#what-a-render-writes)) and may change between versions; a reader that needs one checks that it is there.

- `TECHNICAL_PASS_AUDITION_PENDING` or `DRAFT_PASS`: every file above is there but `master.flac` (only where `draft` is false)
  and `effective.json` (only a version-2 render with its performance record).
- `FAIL` with `failed` (`{"after_stage", "part", "error"}`): the render stopped; only what it wrote before it stopped (its
  `project.json`, written first, then each completed stage's files), each part's stem named (false where it was not written). A resumed render lists only the files it wrote itself: a file an
  earlier run of it left there unchanged is false.
- `FAIL` without `failed`: the render completed and a delivery check failed (`checks` names it); its files are those of the
  passing case. It can still be a previous round and a reference.
- No `outputs_contract` (a render before 0.14): read the regular files present. A report of another contract version, or
  whose `outputs` is not a map of those names to true or false, is refused by the reader; `compare` and `--reference` refuse
  a render whose report says it did not write the files they read.

Paths are relative to the render folder, with `/` (`processed_stem` in the receipts held a backslash on Windows before 0.14;
readers take both).

## stem_receipts.json (render)

One entry per part: `track`, `cache_key` (its cache entry), `cache_hit` (raw synthesis from the cache), `stem_key` (the
key of what its processed stem depends on: the same key and other audio is a part processed anew into other samples),
`stem_reused` (processed stem from the cache; such a part keeps the receipt of the stem's making, its `vst3_fx.take_reused` and `surge_fx` included), `gain_db` and `reference_level_dbfs` (the gain that set its level), `filter_chain`
(the FFmpeg processing), `raw_sha256`, `stem_sha256`, `same_pitch_retrigger_trims`, and where they apply `soundfont`,
`expressive` (crossfaded dynamics), `surge` (`rendered_with`, the fallback and why), `amp` (a part through `mix.amp`: `voice`, `drive`, `input_gain_db`, `bank_measured`, `input_peak` and `fold_loss_db`), `strung` (a part played by string: `passes`, `strings`, the counts `open`, `palm`, `dead` and `ended_by_next_stroke`, and `tail_seconds`), `automation_points` (the
automation, applied after the chain), `nearly_silent` (an audition's context part kept at its own level), `stage`
(depth and early reflections), `production` (what each production tool did), `surge_fx` (a part with `mix.surge_fx`: `state`, `applied` or `bypassed` with its `reason`; applied, `chain`, each effect with every parameter as the plugin showed it (an Airwindows effect with its `algorithm` and its knobs by the table's names), `level_change_db`, by how much the chain moved the part's level before it was brought back, and `repeat`: `exact` (the same samples each run), `rounding` (Tape last in its chain: within −120 dBFS) or `varies`, with `varies` naming the effects and controls (`tape (before another effect)` where an effect follows Tape, which can enlarge its difference) and, for a chain that is not exact, `take_reused` (whether the take kept in the part's cache entry played) and `take_key` (the take's key, which a later render checks before it uses the stem again); `cached` false where a run failed and the stem was not kept), `vst3` (a part of engine `vst3`: `repeat`, `exact` or `varying`, of the two runs this render made of its first take: a sound whose takes differ only slightly can show `exact` in one render and `varying` in another), `vst3_fx` (a part with `mix.vst3_fx`: `state` `applied`, `repeat`, `exact` or `varying` by two runs of the chain's first take, `take_reused`, `take_key` and `take_sha256`, `slots`, each slot's `reported_latency_samples`, `flushes` and `first_output_frame` (nothing is moved for an effect's own timing), and `level_change_db`; a slot that cannot run stops the render, so there is no bypass), `surge_fx_headphones` (where the headphone version's chain did otherwise than the stem's), `surge_fx_headphones_own_take` (where the headphone version ran a chain that is not exact again, the stem's take not kept or read), `unlocked_cache` (the cache's drive could
not lock the entry, or the entry's folder could not be made there for want of permission, so the part was made in the
render's own `unlocked_cache/` folder: none of the cache's files was read or written, and trying for the lock made at
most the entry's folder and its `entry.lock`; the folder is the render's own, which `clean` takes with the render by
its record, never as a cache), `cache_rejected` (`raw` or `stem`: why a cached take or processed stem was not used
and was made again; before one is used its own header must say float32 stereo at 48 kHz with its data inside the
file, and its length be the render's frames exactly, or for FluidSynth, layered and Surge XT takes, whose tails vary,
at most 31 minutes; only the render that found it says so) and `seconds`: `waiting` (for another render's hold on the same cache entry, or for
memory while other parts held it), `synthesis` and `processing`.

