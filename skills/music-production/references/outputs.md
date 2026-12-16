# What the commands write

Read this when a summary points to a figure you need in full, or a script reads a command's output: take keys from here and the detail files, never guess one.

`review`, `render`, `analyze`, `compare` and `audition` print a short summary ending with the file and keys holding the full figures; `round` prints those of its steps (of its validation only the time: the result is `validation` in round.json). `validate` prints JSON, `sounds` one line a patch, `effects` one line a tool. `effects --json` search gives `count`, `rows` (each `id`, `kinds`, `where`, `needs`, `summary`, `why`; the last `nothing`), `treatments`, `style`, `borrowed_from` where the style's family borrows another's map, `note`, and with VST3 plugins configured `vst3_plugins`. `effects --describe` gives the catalog entry with `controls` (a Surge XT effect's or algorithm's, with unit, limits, default; `null` for the skill's own tools, whose `fields` names where schema.md gives them) and `sources`. `--json` prints the whole file instead (`round` its round.json, `clean` its report).

Levels are dB, loudness LUFS (ITU-R BS.1770), true peak dBTP, positions bar:beat counted from 1 unless a key says seconds or samples.

## round.json

`studio.py round` writes `review/` and `render/` (a draft, with `analysis.json` and `compare_<previous>.json`) and `round.json` from the moment the round's folder is made. The file being there does not say the round is done: until it is, `status` reads `FAIL` with `failed` null and there is no `runtime_seconds`. Wait for the command itself to end, or for `runtime_seconds`, which a round that failed has too; then `failed` says where (`step`, `error`).

It records `kind`, `title`, `status`, `questions`, and with `--previous` (a round made by this version), `new_questions`, `gone_questions` and `answered_moved` (decided questions whose figures moved — check the decision still covers them). Also `project`, `previous`, relative `review`/`render`/`analysis`/`compare` paths, `seconds` per step, `runtime_seconds`, and with `--clip` the old-then-new MP3 or why it was not made.

A round's folder can stand for its render wherever a command takes a render folder; `compare` of two rounds names its report after the first, and `analyze` of a round needs `--output` (the round wrote its `analysis.json`).

With a `plan`, the round records `plan` (as it stands), `plan_first` (as first written, carried round to round) and, where they differ, `plan_changed`; a project that lost its plan still carries `plan_first`, with `plan_changed` saying the whole plan is gone. Where a section gives an `intensity`, the last stage records `arc`: planned intensity beside measured `rms_dbfs`, `high_point`, any `louder_than_high_point` (at least `margin_db`, 1 dB, above the quietest high point), `not_measured`, `not_in_piece` (an unwritten section still ranks). One summary line; never a question.

Full keys: [outputs-round-render.md](outputs-round-render.md#roundjson).

## report.json (render)

`status` is `TECHNICAL_PASS_AUDITION_PENDING` (a full render), `DRAFT_PASS` (a draft: deliver a full render) or `FAIL`. `draft` says whether it is a draft, and `left_out`, in a draft only, what it leaves out (master.flac, in a bus-chain render the MP3 check, a loop's Ogg copies and layers). A draft taken up (`--resume`) in a folder that held a full render lists that render's removed files in `earlier_delivery_removed`; a full render makes them again.

A render that stopped before its report holds `failed` (`after_stage`, `part`, `error`) beside `status`, `title`, `draft`, `stage_seconds` and `runtime_seconds`; `--previous`, `compare` and `analyze --reference` refuse it. A completed render's `checks` give every delivery check true or false: finite audio, no clipping, the true-peak ceiling, the exact length, 48 kHz 24-bit stereo, a quiet tail, the MIDI note count and no stuck note, the tools' and banks' hashes, the MP3's loudness, the buses and returns adding up to the premix, the loop's points and cues.

Where the master still sounds in its last 50 ms (the `tail_quiet` check, under −60 dBFS), `tail` measures it and estimates `more_seconds_estimated` for `clock.tail_seconds`. A full render fails on it; a draft passes, lists `tail_quiet` in `delivery_needs`, and its summary says so at every draft until the tail is long enough. `silent_end_seconds` and `clock_tail_seconds` say how the file ends; from 3 s of silence on a tail longer than the least of 1 s, the summary says a shorter tail would end it sooner.

`master` and `premaster` each give `integrated_lufs`, `true_peak_dbtp`, `lra_lu`, `sample_peak_dbfs`, `clipped_samples`, `frames`, `seconds`, `sha256`; the master also `highest_sample`. `mastering` records the bus chain (`target_lufs`, `mixed`, `passes`, `limiting_db`, `true_peak_ceiling_dbtp` −1 or −2 above −14 LUFS, `limiter_dbfs`, plus missed-target, wide, range and `mix.rules: 2` variants; a wide version-2 master has no limiter, a glue or loud one records `limiter_dbtp`). `buses` gives `assignment`, `spaces`, `returns`, `level_change_db`, `sum_minus_premix_peak_dbfs` and, under rules 2, `rules`. `sections` gives timing, `rms_dbfs`, `side_mid_db`, `active_tracks`.

`mp3` (none in a draft) gives its loudness and true peak, whether it `matches` the master within 0.2 LU after `gain_db`, and the encode count and ceiling. With `mix.headphones`, `headphones` records that version's file, levels, reflections, responses, per-part placement and what it left out; `compare` compares `headphones.wav` where either render has one. A game loop's `loop` records its points, tempo, cues, files, gain, seam and layers. `surge_fx` records which parts' chains applied or were bypassed and why, which vary, and headphone-version differences.

Every completed render has `direct_audio_listening_performed: false` and `perceptual_quality`: `Not certified by numeric checks; user audition pending` — no render listens, and its checks say nothing of how the piece sounds. `cache_hits`, `stems_reused` and `stem_count` count cache reuse; `stage_seconds`, `process_seconds` and `runtime_seconds` time it. `validation`, `dependencies` (tools and banks by hash, no local path; `character_banks` by part, and `dependencies.parts` (0.14) naming by hash what played each part beside FluidSynth and the banks — Surge XT, VST3, sfizz, effect chains), `project_sha256` (of the project as compact JSON with sorted keys, UTF-8, not of the file's bytes) and `renderer_sha256` close it.

Full keys: [outputs-round-render.md](outputs-round-render.md#reportjson-render).

## The render folder as a contract (0.14)

`report.json` says which guaranteed files it wrote: `"outputs_contract": 1` and `"outputs"`, a `{"<file>": true|false}` map for `report.json`, `master.wav`, `preview.mp3`, `stem_receipts.json`, `project.json`, `master.flac`, `effective.json` and each `stems/<id>.wav`. A reader checks `status`, then `outputs`, and opens only what `outputs` lists as written. `musiclib.contract.read(<render folder>)` does it, returning `{"contract": 1 or null, "status", "interrupted", "failed_checks", "files": {name: written}}` and raising where the folder has no report, the contract version is one this skill does not read, or a version-1 `outputs` is not such a map.

The contract covers those files alone; other render files may change between versions. Passing/draft: all present but `master.flac` (full renders only) and `effective.json` (version-2 with performance record only). `FAIL` with `failed`: only pre-stop files, each stem named; a resumed render lists only its own. `FAIL` without: completed, a check failed, files as passing; still usable as previous/reference. No contract (pre-0.14): read regular files present. `compare`/`--reference` refuse a render that did not write what they read. Paths relative with `/` (pre-0.14 `processed_stem` may hold a backslash; readers take both).

Full detail: [outputs-round-render.md](outputs-round-render.md#the-render-folder-as-a-contract-014).

## stem_receipts.json (render)

One entry per part: `track`, `cache_key`, `cache_hit` (raw synthesis from the cache), `stem_key` (what its processed stem depends on: the same key and other audio is a part processed anew into other samples), `stem_reused` (such a part keeps the receipt of the stem's making), `gain_db`, `reference_level_dbfs`, `filter_chain`, `raw_sha256`, `stem_sha256`, `same_pitch_retrigger_trims`, and where they apply `soundfont`, `expressive`, `surge`, `amp`, `strung`, `automation_points`, `nearly_silent`, `stage`, `production`, `surge_fx` (state, chain with every parameter, `level_change_db`, and `repeat`: `exact`, `rounding` or `varies`, with take keys where the chain is not exact), `vst3` (`repeat` of two runs; a sound whose takes differ only slightly can show `exact` in one render and `varying` in another), `vst3_fx` (a part with `mix.vst3_fx`: `state`, `repeat`, take reuse and hash, each slot's reported latency, flushes and first output frame, `level_change_db`; a slot that cannot run stops the render, so there is no bypass), headphone-chain variants, `unlocked_cache` (made in the render's own folder when the cache could not be locked or written), `cache_rejected` (why a cached take or stem was remade; only the render that found it says so) and `seconds` (`waiting`, `synthesis`, `processing`).

Full keys: [outputs-round-render.md](outputs-round-render.md#stem_receiptsjson-render).

## score_review.json (review)

The summary opens with the score at a glance (parts by section, harmony pace, melody rhythm, each part's processing beside its style's documented practice), then questions, each with an identifier: association, plan departures, nothing changing, a chorus played as the verse, block movement, no pushes, unresolved notes outside the chord, parallels, close low intervals, `sound_attack`/`sound_decay`, and Surge-covered built-in presets. Each check's figures and examples sit under its own key; no top-level `examples`.

`prompts` holds every question as printed; `questions` the same with a wording-independent `id` (kind, then after a colon the part, parts or section) — rounds and versions are compared by these. `answered` holds questions a decision answers and that are therefore not asked, with the decision's `reason` and, where the question counts places, a `places` digest so a round can tell a fault that moved at the same count. Identifiers escape names (`%25`, `%2B`, `%20`) so no two questions about different names share one; a decision answers the identifier before its first colon and space, that one and no other.

`plan` is null without a plan, else the plan read against the score: identity, high point, commitment counts, and per section what is `kept`, what `differs`, what is `unread` and why, plus `lead_top_line` or `lead_spans` descriptions. `views` holds the glance: `parts_by_section`, `part_sets`, `harmony_pace`, `melody_rhythm`, `accompaniment` and `treatment` (0.11) — descriptions of the score, none a question or a mark. `tracks` and `sections` describe each part and section, including a synth part's `sound` figures, null where nothing gives them.

Checks: `vertical_minor_seconds_ninths`, `outside_chord` (read two ways in chordal parts from 0.12), `parallel_fifths_octaves`, `low_intervals`, `repetition`, `stiffness`, `melody_sections`. With `--config`: `transposed_samples`, `cannot_render`, `vst3_unchecked`, `vst3_unmeasured` (0.14; said, never asked), `one_recorded_dynamic` (never a question), `piano:<part>` where `vcsl` is installed. Fieldless questions: `bend:<part>`, `unchanging:<part>` (only where the style's sections differ in texture; riff-rock exception), `treatment:<part>+<kind>+<family>` (asked of no family in 0.11). `loop_seam` reads pitches as written, bends not read in.

`notes.csv` lists every note (its header alone for a score without a note); `arrangement.md` is the sections, authored decisions and questions as a page. Stems, `returns/` and `premix.wav` are 32-bit float WAV, which Python's `wave` module refuses: read them with `samples, info = musiclib.audio.read_wav(path)` (the rate is `info['sample_rate']`).

Full keys, thresholds and question rules: [outputs-review.md](outputs-review.md#score_reviewjson-review).

## analysis.json (analyze)

Per section/span: level, peak, crest, band shares, correlation, mono-sum change. `lead_presence` gives `lead_active_frames` and, at five or more, lead-vs-accompaniment level (median, p10, masked share). A section where the lead rests has `lead_active_frames` alone, so read the others with a default; the list is empty where the render has no lead (no part on the lead bus or of role `melody`) or no other part to set it against. `lead_tracks` and `lead_source` say what was taken as the lead; `lead_spans` covers a plan that hands the lead between parts inside a section. `melody_groups`, `stem_levels_lufs_ungated`, `tonal_balance`, `published_genre`, `top_end` (which parts carry 6 to 16 kHz, from the stems, before buses and master), `reference_comparison` (with `--reference`), `reverb` (decay and clarity C80), `master`, `side_minus_mid_db` and `warnings` complete it. How to read these is in [measuring.md](measuring.md).

At its peak `analyze` holds about ten float64 copies of the song: about 0.46 GB a minute of music. `analyze` and `compare` read a render folder's own files only and refuse one holding links, or one that is itself a link (the render inside a round too); a report's bus names are the mix's six or it is refused; no WAV longer than 31 minutes, the longest a render can be, is read, a reference included.

Full keys: [outputs-analysis-compare.md](outputs-analysis-compare.md#analysisjson-analyze).

## `compare_<name>.json` (compare)

`summary` holds `project` (the edits, down to inside a list/object, eight places), `synthesized_again`, `same_inputs_new_take`, `changed_from_cache`, `effects_played_anew` and `same_inputs_other_audio` — these two only where they name a part (`processing` holds both always) — `changed`, `identical`. Per file under `files.<stems|buses|returns|premix|master>.<name>` (and `files.headphones.headphones` where either render has a headphone version; `{"added": true}` or `{"removed": true}` for a file only one render has): `identical`, or `level_db` (the one gain matching the two; null where matching by it leaves more than half the file's power), `passages`, `difference_db` and `difference_peak_dbfs`. Also `project_changes` (decisions and revision history excluded: they change no sound), `processing`, `synthesis` (five lists), `master_lufs`, and `clip`, the A/B clip, whose excerpts both reach a note change with at least 1.5 s before it, or, where no note changed, start 1.5 s before the master's first change. `before`, `after` and the clip's `file` are relative to the report's folder.

Full keys and clip anchoring: [outputs-analysis-compare.md](outputs-analysis-compare.md#compare_namejson-compare).

## audition.json (audition)

`versions` in playing order, each with its sound, engine, render and cut loudness, part level and brightness, and where they apply Surge character and controls, fallback and reason, what the sound cannot take, and `character_figures` (0.13) read on the part's longest held note — descriptions, left out where no note holds a quarter second. Also `kind`, `title`, `project` (relative to the audition's folder), `track`, `bars`, `solo`, `status` (`RUNNING`, then `PASS`, or `FAIL` with the version that stopped it), `each_seconds`, `gap_seconds`, `loudness_lufs` (the level every cut plays at) and, only where a Surge XT sound played its fallback, `fallbacks`. Each version's render and `cut.wav` are in its numbered folder.

Full keys: [outputs-analysis-compare.md](outputs-analysis-compare.md#auditionjson-audition).

## profile.json (profile)

`studio.py profile` describes the written score, by part and by section: descriptors after Yang and Lerch (2020), which show what changed and not what is better. Whole-piece keys, per-part rhythm, register and top-line descriptors (a part without notes has `notes: 0` and nothing more), and per-section density and melody shape.

Full keys: [outputs-analysis-compare.md](outputs-analysis-compare.md#profilejson-profile).

## clean (its report)

`studio.py clean` writes nothing of its own; `--json` prints its report: `dry_run` (true unless `--remove`), `listed` (each folder it takes files from, or would, with what stays inside), `bytes`, `kept`, `cache_entries_kept`, `left_alone` (with `why`) and `not_removed`. A render, round or audition holds its folder's `work.lock` while it runs; `analyze` and `compare` hold the renders they read; clean takes the same lock before looking inside, and its dry run looks at each lock without creating any.

Full keys: [outputs-clean-files.md](outputs-clean-files.md#clean-its-report).

## files.json (every folder)

Every folder a command makes (render, round, review, audition, cache entry) holds `files.json`; a project's folder and `vst3 check`'s profile folder hold none, and `clean` takes nothing there that a record does not name. It has `kind` (`music-production files`) and `files`: each file written there (`files.json` itself apart) by relative path, with size, mtime and `st_ino`. `clean` removes a file only while listed unchanged; added, changed or copied-in files stay. A copied (not moved) folder is no longer the tools': `clean` leaves it, `--resume` refuses it. Installers replace only what they recorded, setting the rest aside as `<name>.replaced-<time>`.

While a render works, its folder and each cache entry it writes also hold `files.journal`, a write-ahead log proving which files are the render's, by file number. A killed render leaves only files its record or journal proves; `--resume` removes the half-written and takes up the rest, `clean` removes them with the recorded files. A name alone proves nothing: an unproven file is not removed for you. Copy elsewhere anything worth keeping from a stopped render's temporary files (`.<name>.<random part>`) before the next `--resume` or `clean`. The journal goes when the render ends and its record lists everything.

Full semantics, including orphan programs and pre-0.4.0 cache entries: [outputs-clean-files.md](outputs-clean-files.md#filesjson-every-folder).

## What stays local

The records meant to be shared name files relative to their folders: round.json, the comparisons, audition.json and the receipts. The logs (`logs/`, and each process's `*.process.json` with its command line) and the configuration hold the full local paths, which can include your user name: share a render folder without them. A failure's `error` (in `report.json` and `round.json`) quotes the message as printed, which can name a local path. Delivered audio carries no tags from the files it was made from (every FFmpeg output is written with `-map_metadata -1`), only FFmpeg's encoder tag and, in a loop's OGG, its `LOOPSTART` and `LOOPLENGTH`.

## Detail Files

- [outputs-round-render.md](outputs-round-render.md) — full keys for `round.json`, `report.json`, the contract and `stem_receipts.json`; open it for a render/round figure in full. Read it with `muse.read`.
- [outputs-review.md](outputs-review.md) — full keys, thresholds and question rules for `score_review.json`; open it when acting on a review question. Read it with `muse.read`.
- [outputs-analysis-compare.md](outputs-analysis-compare.md) — full keys for `analysis.json`, `compare_<name>.json`, `audition.json`, `profile.json`; open it for those figures in full. Read it with `muse.read`.
- [outputs-clean-files.md](outputs-clean-files.md) — full `clean` keys and `files.json`/`files.journal` semantics; open it before cleaning or resuming. Read it with `muse.read`.
