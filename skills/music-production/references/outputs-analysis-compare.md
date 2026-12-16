# Analysis, compare, audition and profile outputs — full keys

Full key-by-key detail for `analysis.json`, `compare_<name>.json`, `audition.json` and `profile.json`. Start at [outputs.md](outputs.md) for the essentials.

## analysis.json (analyze)

| Key | What it holds |
|---|---|
| `sections`, and with `--span` `spans` | per section (per span) of the master: `level_lufs_ungated`, `peak_dbfs`, `crest_db`, `band_share_pct` (six bands), `lr_correlation`, `mono_sum_change_db` |
| `lead_presence` | per section and span: `lead_active_frames` (the analysis frames in which the lead sounds within 35 dB of its loudest; a frame is a window of 4096 samples, about 85 ms, one every 1024 samples, about 21 ms, counted in the section where its centre falls, so one near a section's edge hears up to 43 ms of the next), and where there are five or more `lead_minus_accompaniment_level_db`, its band-wise `_db_median` and `_db_p10`, `masked_share_pct`; a section where the lead rests (an instrumental intro, a break) has `lead_active_frames` alone, so read the others with a default; the list is empty where the render has no lead (no part on the lead bus or of role `melody`) or no other part to set it against |
| `lead_tracks`, `lead_source` | what `lead_presence` took as the lead: the lead bus (`buses`), or where no part is on it, and on the room chain, the stems of role `melody` (`stems`) |
| `lead_spans` | only where the plan hands the lead from part to part inside a section (`leads` as a list of spans, [schema.md](schema.md)): one row per span, `id` (`<section>.<n>`), `section`, the written `from` and `to`, `carrier`, and the figures of `lead_presence` for the carrier's stem against the sum of every other stem in the span, its frames counted against the carrier's loudest frame in the span; `unread` says why a span has none (a span review cannot place, a part the project does not have, a carrier silent on its stem there, or nothing else sounding). The sections keep their own `lead_presence` rows |
| `melody_groups` | per section and span: `melody_group` (the melody and the parts doubling it), `melody_group_minus_rest_db`, `balance` (parts close to it: `level_minus_melody_db`, `suggested_cut_db`) |
| `stem_levels_lufs_ungated` | each part's level per section and span |
| `tonal_balance` | `slope_db_per_octave_100hz_4khz`, `low_end_vs_line_db`, `top_end_vs_line_db`, `third_octaves_db`, the published range it is read against |
| `published_genre` | with a `style` whose mix axis has a published measurement: the `genre`, its mean `slope` (Pestana et al. 2013), `set_by` (the entry or family it comes from), the `master_slope` and their `difference`; null otherwise ([measuring.md](measuring.md)) |
| `top_end` | which parts carry the top: `band_hz` (6 to 16 kHz), `by_part` (each part's `share_pct` of the stems' power in the band, the largest first, with `drums` (a drum part: the `drums` flag, a drum machine, the role or a kit's patch, wherever the mix sends it), a `lowpass_hz` under the band's top and the `amp` voice it plays through, where it has them) and `drums_share_pct`. A stem's power is its two channels' power added; the shares are rounded, the order and the drums' share are the powers' own. From the stems, so before the buses, the shared reverbs and the master: where the top comes from, not how loud it is |
| `reference_comparison` | with `--reference`: the slope, low and top end, each octave, width, loudness, peak to loudness and loudness range minus the reference's |
| `reverb` | a bus-chain render with reverb, from the project and the spaces' impulse responses: `early_decay_time_s` (of the spaces in use, weighted by what the parts send into each), `clarity_c80_db` (the mix taken as one room; `analyze` needs the render's `project.json`) with `hall_c80_db` (the range Barron recommends for concert halls) and, where the project asks one, `c80_asked_db`, and `spaces` |
| `master`, `side_minus_mid_db`, `warnings` | `integrated_lufs`, `true_peak_dbtp`, `lra_lu`, `plr_db`; width per band; what the analysis flags |

How to read these is in [measuring.md](measuring.md). At its peak `analyze` holds about ten float64 copies of the
song (9.7 measured on songs of one to four minutes with 14 parts): about 0.46 GB a minute of music. `analyze` and
`compare` read a render folder's own files only and refuse one holding links, or one that is itself a link (the
render inside a round too); a report's bus names are the mix's six or it is refused; no WAV longer than 31 minutes, the
longest a render can be, is read, a reference included.

## `compare_<name>.json` (compare)

`summary` holds what the printed summary shows: `project` (the edits; a field holding a list or an object is named down to
what changed in it, `surge_fx[1].params.output_mix`, up to eight places), `synthesized_again`, `same_inputs_new_take`
(Surge XT and VST3 parts with unchanged inputs and a new take: a sound that varies), `changed_from_cache` (parts whose audio differs and that the later
render took from the cache, where an earlier render had put it: another version of the part, or an earlier take of a Surge XT part), `effects_played_anew` (parts whose later stem played a Surge XT Effects chain set to vary anew, no take kept from before, each with what makes it vary: part of a change there is the effect's own), `same_inputs_other_audio` (parts processed from the same inputs, their `stem_key` the same, into other samples), these two only where they name a part (`processing` holds both always), `changed` (one line per changed file) and `identical` (counts).
`files.<stems|buses|returns|premix|master>.<name>` (and `files.headphones.headphones` where either render has a headphone version; `{"added": true}` or `{"removed": true}` for a file only one render has) holds per file `identical`, or `level_db` (the one gain that
matches the two files; null where matching by it leaves more than half the file's power, as in a part rewritten), `passages` (each
`start_s`, `end_s`, `from`, `to` and, in a file that mixes parts, `follows_part_levels`), `difference_db` and `difference_peak_dbfs`;
`project_changes` the edits field by field (the decisions and the revision history are not among them: they change no sound), `processing` the summary's two lists of the processing, `synthesis` the parts in five lists (the summary's three, `reused` for
those the later render took from the cache, `same_audio_synthesized_again` for those it synthesized to the same audio), `master_lufs` both masters' loudness, and `clip`
the A/B clip (`levels_lufs`: the two excerpts' loudness as cut, before the louder is brought to the quieter's level). Where notes changed, both excerpts reach the change from one distance: the earliest changed note (`anchor`, bar:beat, each note's place read in its own project's bars; a removed one at its old place, a moved one at the earlier of its two; a change to `performance.notes[id].in`, the digests `keep` reads, is no change) less the larger of the spans of beats that 1.5 s covers before it in each render, so each has at least 1.5 s before the change; `written_start` is the start in the later render's bars, and `written_starts` in each render's own (one bar:beat unless a meter changed between the start and the change); `starts_s` gives each excerpt's start in its own render (a version-2 render's played tempo as effective.json records it). Where no note changed (a mix edit, a new part, a retake) both start 1.5 s before the master's first change, as before 0.12. `before`, `after` and the clip's `file` are relative to the report's folder.

## audition.json (audition)

`versions` in playing order: `sound`, `engine`, `master_lufs` (the version's render, its ring-out included),
`cut_lufs` (the cut the MP3 plays, before the versions are matched), `part_rms_dbfs`, `part_brightness` (`centroid_hz`,
`above_2k_pct`, `above_5k_pct`), and where they apply `surge_character`, `surge_controls` (what the mod wheel and
macros move), `rendered_with`, `fallback` and `reason`, `performance_left_out` (what the sound cannot take, and with
`--solo` a duck on a part left out), and `character_figures` (0.13), read on the part's longest held note that sounds
through its middle, in its raw take: `note` (the key played), `held_s`, `noise_db_vs_tone`, `vibrato_cents_spread` and
`vibrato_hz` (none for a swing under 5 cents), `distance_db_from_recording` (the mean absolute third-octave difference from
the version with no character), and for a part with a character its `params` and `past_measured` (what lies outside the ranges measured for its family, or has no measurement behind it); they describe,
and the note's figures are left out where no note holds a quarter second. Also `kind`, `title`, `project` (relative to the audition's folder), `track`,
`bars`, `solo`, `status` (`RUNNING` from the start, then `PASS`, or `FAIL` with `failed`: the `version` that stopped it
and its `error`), `each_seconds`, `gap_seconds`, `loudness_lufs` (the level every cut plays at: the quietest cut's,
lower where the peak guard turned them all down) and, only where a Surge XT sound played its fallback, `fallbacks`. Each version's render and its `cut.wav` are in its
numbered folder.

## profile.json (profile)

`studio.py profile` describes the written score, by part and by section: descriptors after Yang and Lerch (2020), which show what
changed and not what is better.

| Key | What it holds |
|---|---|
| `title`, `bars`, `meter`, `tempo`, `seconds`, `parts_with_notes`, `notes`, `notes_per_bar`, `melody_part`, `note` | the piece as a whole |
| `parts` | by part id: `role`, `notes` (0 and nothing more for a part without notes), `notes_per_bar`, `ioi_beats` and `lengths_beats` (the four commonest gaps between onsets and note lengths, in beats, each with its share in %), `offbeat_onsets_pct`, `downbeat_onsets_pct`, `rhythm_repeat_pct`, `polyphony_max`, `velocity` (`mean`, `sd`, `range`). A drum part adds `drum_keys`. A pitched part adds `register` (`low`, `high`, `median`, `span`), `pitch_classes_used`, `pitch_class_entropy_bits` and `top_line` (`notes`, `mean_abs_interval`, `repeats_pct`, `steps_pct`, `leaps_pct`, `largest_leap`, `direction_changes_pct`, `recurring_cells_pct`; null for a line under three notes) |
| `sections` | per section: `section`, `bars`, `notes_per_bar` (by part id), `onsets_per_second`, `melody_median`, `melody_high`, and `melody` (null under four notes): `phrases`, `longest_without_breath_beats`, `longest_without_breath_s`, `leaps`, `bars_restated`, `bars_compared`, `peak`, `peak_times`, `peak_first_at_pct`, `phrase_starts_beats` |

