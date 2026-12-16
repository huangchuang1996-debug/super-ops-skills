# Script reference

Every script's `--help` lists all its flags; this file is the shared contract plus a one-line
index. Full per-tool semantics are in the detail files at the end — open the one for the tool you are about to run when behaviour matters beyond the index line.

## Shared flags

All scripts accept `--dry-run`, `--json`, `--json-brief` (the same JSON trimmed to `status`,
`output`, `dry_run`, `verified`, a compact output-probe `summary` — duration_s, width, height,
fps, vcodec, acodec, channels, lufs when measured — the tool's own keys, and a command count
instead of command lines; it implies `--json`, leaves `--json` output untouched, and failures
print the usual full failure document), `--fast`, `--progress`, `--timeout SECONDS`,
`--overwrite`, `--plan FILE` (the dry run written as a plan document that `render.py FILE`
executes later; `render.py` and `verify.py` refuse it), and `-o OUT` except `probe`, `check`,
`cropdetect`, `scenes`, `batch` and `verify`, which take none.

Every re-encoding tool and `export.py` also take `--hw`/`--no-hw` (h264/hevc/prores on Apple
VideoToolbox, Apple Silicon only, CRF mapped to `-q:v`; AV1 stays on the CPU). A job
VideoToolbox itself refuses (encoder cannot open, compression session fails) is re-encoded on
the CPU and reported in `hw.fallback`/`hw.notes`; any other failure is not retried. A GPU encode
adds a `notes` line that its quality is not CRF-equivalent. `FFMPEG_SKILL_HW=1` makes it the
default for every tool except `export.py`, whose delivery presets need `--hw` itself;
`render.py`/`batch.py --hw`/`--no-hw` apply to every stage, export included. Results name the
`encoder` that ran.

Every editing tool that re-encodes (not `export.py`, whose preset decides the codec) also takes
`--codec h264|hevc|av1|prores` (default x264 for SDR, x265 Main10 for HDR) and `--quality N`
(CRF scale, default 18, 30 for `proxy.py`, up to 63 for av1, ignored by prores). There is no
`--crf` on these tools; `export.py` keeps its own `--crf`, which is not an alias, and has
neither `--codec` nor `--quality`. A `render.py` project cannot choose a codec either.
`--codec hevc` on SDR writes 8-bit BT.709 HEVC (`hvc1`); `av1` uses SVT-AV1 (libaom fallback);
`prores` is 422 HQ and needs an explicit `-o NAME.mov` (or `.mkv`); `h264` refuses an HDR source
(`kind: input` — run `color.py --to-sdr` first). `--codec av1`/`prores` with no encoder for it
refuses `kind: missing_tool`, `error.reason: encoder_missing`; an unreadable encoder list is
`kind: ffmpeg`, `encoder_list_unreadable`.

Every tool refuses (`kind: input`, `error.reason: output_exists`, before anything runs) to
replace an existing output unless `--overwrite` is given. Refusals carry `error.reason` and
`error.details` (all reasons: `contract --json` → `json_output.error_reasons`). What a run decided on its own (stale lock taken over, odd frame scaled to even, subtitle
streams dropped on a retry, font substituted, measurement skipped under `--dry-run`, invalid
`FFMPEG_SKILL_TIMEOUT`, every `warning:` line, …) is in `diagnostics: {warnings, fallbacks,
skipped}` as well as on stderr (codes: `contract --json` → `json_output.diagnostic_codes`). Tools that draw text (`overlay.py --text`, `graphics.py`,
`caption.py`, `grid.py --label auto`) report `font_used: {asked, file, family, how, substituted}`.

`--dry-run` only guarantees nothing is written for writing tools. `probe` still runs ffprobe
(and with `--analyze`, ffmpeg to sample picture levels); `check`/`sync`/`multicam`/`scenes`/
`cropdetect`/`report`/`silence`/`loudness`/`stabilize` still run their ffmpeg/ffprobe
measurements (a dry-run plan rests on real numbers; they just don't write the final artifact);
`overlay` measures a multi-line `--text` on FFmpeg 8.0/8.0.1/8.1.0; `metadata --auto-chapters`
and `cut --snap beats` decode to measure; `render`/`batch` dry-run each stage/step; `verify`
ignores the flag (its document says `dry_run: false`). Exact per-tool
semantics: `contract --json`'s `dry_run` field (or `docs/contract.md`).

Recurring conventions: a subtitle/data track the container or retiming cannot carry is dropped
and reported (`dropped_non_av_streams: true`); `--keep-alpha`/`--drop-alpha` (`graphics.py`,
`overlay.py`, `color.py`, alpha export presets) keep an alpha source transparent or flatten it
deliberately (without either, used alpha going opaque fails the `alpha` step); a still picture
is refused by `cut.py`, `fit.py --duration`, `join.py` and `export.py` — `insert.py` clips it.

## File names and unusable inputs (every tool)

A still whose name holds a `%` (`a%20b.png`, `logo%d.png`) is read as that one file, never as a
numbered sequence. A relative path with a colon given to `--srt`, `--ass`, `--lut`, `--font-file`
or `--fonts-dir` works as written (`./a:b.srt`, `a:b.srt`). An input whose name starts with `-`
is read as a file: pass it after `--` or as `./-name.mp4`; an output starting with `-` is refused
(`output_looks_like_option`; pass `./NAME`). For the primary media input, before ffprobe runs:
`kind: input` with a hint, `input_is_directory`, `input_empty` (0 bytes) or
`input_permission_denied` (the file or a directory on the way to it is not readable; a path that
is not there is "input not found"); `input_not_media` comes after, when ffprobe cannot read it.
A side file (`--lut`, `--srt`, a font) is checked by its own flag, and a tool's own preflight
(`render.py`'s project and template inputs, `join.py --list`) runs before this one; either may
word the same problem differently, without these reasons. For the output, before ffmpeg runs:
`output_extension_missing` and `output_extension_unknown` (an extension the installed FFmpeg
has no muxer for, such as `out.xyz`; a command that names its format with `-f` is exempt).

## Time grammar (every time-taking flag)

One parser, `time_arg()`, behind every `--start`, `--end`, `--at`, `--from`, `--duration`,
`--segments`, cue file and project field: seconds (`12.5`), `mm:ss(.fff)` (`1:30`),
`hh:mm:ss(.fff)` (`00:01:30.250`; a comma also works, as in SRT). A four-part `hh:mm:ss:ff` is
SMPTE non-drop-frame timecode at the source's frame rate; append `@fps` (`00:01:02:15@29.97`)
to name the rate yourself, which is the only way for a tool with no input file (`caption.py
--text` without a video, and `--fps` there). A four-part value with no fps anywhere is
`kind: input` naming the flag. Nothing else about times differs between tools.

## Verdict thresholds (what passes)

The numbers behind `verified`, `check.py`'s PASS/WARN/FAIL rows and the cuts the tools make;
each `verification[]` step carries the `tolerance` it used. A test holds the table to the code
(`test_the_thresholds_table_matches_the_code`).

<!-- thresholds:start -->
| what | value | source | used by |
|---|---|---|---|
| true peak may exceed the dBTP ceiling by | 0.1 dB | `_platforms.TP_TOLERANCE_DB` | `loudness.py`, `check.py`, `export.py` |
| a normalised file is on its `-I` target within | 1.0 LU | `loudness.LUFS_TOLERANCE` | `loudness.py` |
| a levels pass keeps the sound's length to (or one AAC frame, 1024 samples, if longer) | 0.03 s | `loudness.AUDIO_LENGTH_TOLERANCE` | `loudness.py` |
| a joined picture is as long as the clips less the transitions, to (frames) | 1.5 | `join.DURATION_TOLERANCE_FRAMES` | `join.py` |
| ... and at least | 0.05 s | `join.DURATION_TOLERANCE_MIN` | `join.py` |
| the picture and the sound end together, beyond the gap the inputs had, to | 0.25 s | `_common.emit.STREAM_LENGTH_TOLERANCE` | `cut.py`, `join.py`, `export.py` (`stream_lengths`) |
| every kept stream decodes at least one frame in its first and its last | 1.0 s | `_common.emit.DECODE_WINDOW_SECONDS` | `cut.py`, `join.py`, `export.py` (`decode`) |
| a lossless cut may land this far from the asked time before it re-encodes | 0.5 s | `cut.py --tolerance` | `cut.py` |
| silence is sound at or below | -35 dBFS | `silence.py --threshold` | `silence.py` |
| ... lasting at least | 0.6 s | `silence.py --min-silence` | `silence.py` |
| a removed silence is digital silence when 99% of it sits at or below | -90 dBFS | `silence.DIGITAL_SILENCE_DB` | `silence.py` (`silence_kinds`) |
| a cut is flagged when the level around it is within this much of `--threshold` | 10 dB | `silence.CUT_SOUND_MARGIN_DB` | `silence.py` (`cut_warnings`) |
| a track is silent when its peak is at or below | -50 dBFS | `_common.probe.SILENT_PEAK_DBFS` | `check.py`; the `--silence-threshold` default of `join.py`, `audio.py`, `waveform.py` |
| a filler word longer than this is a held vowel, kept | 1.2 s | `_common.decision.FILLER_MAX_WORD` | `silence.py --filler` |
| a pause this long between two tokens of an unspaced script is a word boundary | 0.1 s | `_common.decision.FILLER_BOUNDARY_GAP` | `silence.py --filler` |
| `--content` black: WARN above this share of the duration | 0.10 | `check.BLACK_WARN` | `check.py --content` |
| `--content` black: FAIL at this share | 0.95 | `check.BLACK_FAIL` | `check.py --content` |
| `--content` black: a pixel is black below this share of the luma range | 0.10 | `_common.probe.CONTENT_BLACK_PIX_TH` | `check.py --content` |
| `--content` black: a black run shorter than this is not counted | 0.1 s | `_common.probe.CONTENT_MIN_SPAN` | `check.py --content` |
| `--content` frozen: WARN when the longest span is above this, or above 30% | 3.0 s | `check.FROZEN_WARN_S` | `check.py --content` |
| `--content` frozen: FAIL when one span covers this share | 0.95 | `check.FROZEN_FAIL` | `check.py --content` |
| `--content` frozen: a picture unchanged for at least this long is frozen | 0.5 s | `_common.probe.CONTENT_FREEZE_MIN` | `check.py --content` |
| `--content` frozen: frames this close count as unchanged (freezedetect noise) | -60 dB | `_common.probe.CONTENT_FREEZE_NOISE` | `check.py --content` |
| `--content` silence: WARN above this share below the silent level | 0.50 | `check.SILENCE_WARN` | `check.py --content` |
| `--content` silence: FAIL at this share | 0.95 | `check.SILENCE_FAIL` | `check.py --content` |
| `--content` silence: a silent run shorter than this is not counted | 0.5 s | `_common.probe.CONTENT_SILENCE_MIN` | `check.py --content` |
| `--content` dropout: a gap of sound at or below | -80 dBFS | `_common.probe.CONTENT_DROPOUT_DB` | `check.py --content` |
| ... between (s) and 1 s long, with sound on both sides | 0.02 s | `_common.probe.CONTENT_DROPOUT_MIN` | `check.py --content` |
| `--levels`: FAIL when one frame has more than this share of its luma (or of its chroma) samples out of the legal range | 1.0 % | `check.py --levels-tolerance` | `check.py --levels` |
| `--legalize`: the written file may keep this share of one frame's luma (or chroma) samples out of range (step `legal_levels`) | 1.0 % | `color.LEGALIZE_TOLERANCE_PCT` | `color.py --legalize` |
| a beat grid below this confidence is not snapped to | 0.5 | `_common.decision.BEAT_MIN_CONFIDENCE` | `cut.py --snap beats`, `scenes.py --beats` |
<!-- thresholds:end -->

Delivery targets per platform (`scripts/_platforms.py`): loudness within tolerance, true peak
at or below ceiling + 0.1 dB. Maximum length (and file size) is an upload limit as of
`_platforms.UPLOAD_LIMITS_AS_OF` — guidance, since platforms change it and the uploader checks
the current one. `check.py` WARNs over it; `export.py` trims to it unless `--allow-long`.

<!-- platforms:start -->
| platform | loudness | tolerance | true peak | max duration |
|---|---|---|---|---|
| `tiktok` | -14 LUFS | ±2 LU | -1 dBTP | 600 s |
| `reels` | -14 LUFS | ±2 LU | -1 dBTP | 90 s |
| `shorts` | -14 LUFS | ±2 LU | -1 dBTP | 180 s |
| `youtube` | -14 LUFS | ±2 LU | -1 dBTP | 43200 s |
| `youtube-hdr` | -14 LUFS | ±2 LU | -1 dBTP | 43200 s |
| `youtube-av1` | -14 LUFS | ±2 LU | -1 dBTP | 43200 s |
| `x` | -14 LUFS | ±3 LU | -1 dBTP | 140 s |
| `linkedin` | -14 LUFS | ±3 LU | -1 dBTP | 600 s |
| `facebook` | -14 LUFS | ±3 LU | -1 dBTP | 14400 s |
| `podcast` | -16 LUFS | ±1 LU | -1 dBTP | — |
| `broadcast` | -23 LUFS | ±1 LU | -1 dBTP | — |
| `custom` | — | ±2 LU | -1 dBTP | — |
<!-- platforms:end -->

## Tool index

### Editing and geometry — `references/scripts-editing.md`
- `probe.py` — inspect: duration, video/audio facts, HDR flags; `--compact`, `--field`, `--keyframes-near T` (where a stream copy can start).
- `cut.py` — cut/join segments: stream copy by default, re-encode past `--tolerance` (0.5 s); `--accurate`, `--smart`, `--segments`/`--remove`, `--snap beats`, VFR guard.
- `fit.py` — target `--duration` (speed/trim, `--smooth`) and/or `--aspect` (pad/crop/blur), `--rotate`/`--flip`, `--fps`; reports `picture`/`crop_check`.
- `crop.py` — crop to an exact pixel rectangle (even width/height, never rounded); `cropdetect.py` measures black bars / motion centre and reports the rectangle, writing nothing.
- `deinterlace.py` — yadif, frame/field mode; `denoise.py` — hqdn3d presets (picture only; audio is `audio.py --denoise`).
- `redact.py` — blur/pixelate/delogo an exact known rectangle; it does not locate faces or plates.
- `sphere.py` — flat viewport from 360 video (v360; projection must be told, aim is fixed); `straighten.py` — arbitrary-angle horizon fix, crop or pad the corners.
- `insert.py` — still image to a timed silent clip, Ken Burns `--zoom`/`--pan`; `background.py` — generated colour/gradient/transparent-alpha clip, no input.
- `reverse.py` — reverse playback (buffers whole clip; warns over ~2 GiB); `stabilize.py` — two-pass vidstab, needs libvidstab.
- `sequence.py` — numbered/globbed stills to video, frames pre-checked.

### Clips and compositing — `references/scripts-clips.md`
- `waveform.py` — waveform/spectrum video, audiogram (`--image`), cut-review PNGs.
- `freeze.py` — hold a frame (insert/extend); `pad.py` — black/silent timeline padding; `speedramp.py` — per-segment constant speeds; `loop.py` — repeat, seamless `--crossfade`, `--boomerang`.
- `broll.py` — cut away to B-roll windows and back, output exactly as long as A; `metadata.py` — chapters (file or `--auto-chapters` proposal) and tags, streams copied; `grid.py` — tile clips into a labelled grid.

### Silence and join — `references/scripts-assembly.md`
- `silence.py` — remove dead air (`--list`, `--edl`, `--timemap`, margins, sentence tails); `--filler` removes filler words only from measured word timings, never by heuristic.
- `join.py` — concatenate with xfade transitions, `--copy` stream-copy join for matching clips, `--list` with missing/silent handling, J/L-cut `--audio-lead`/`--audio-lag`.

### Render and templates — `references/scripts-render.md`
- `render.py` — whole edit in one project.json (clips → join → silence → fit → captions → graphics → overlays → audio → loudness → export → chapters → check), `--cache`, `--export-timeline`, executes `--plan` documents; unknown keys refused.
- Delivery templates — `render.py --template tiktok|reels|shorts|youtube|x|linkedin|facebook|podcast|audiogram|all`: one command per destination; aliases (`yt`, `ig`, `fb`, …) accepted everywhere a platform name is.

### Analysis, batch, transcription — `references/scripts-analysis.md`
- `scenes.py` — scene changes, `--highlights` (loudness-biased proposal), measured beat grid (`--beats`; `supported_beats` is what `cut.py --snap` may move onto), `--shots`/`--audio-peaks`/`--speech`; audio-only supported.
- `check.py` — pre-delivery PASS/WARN/FAIL per platform with the fixing script; `--content`, `--levels`, `--compare`/`--expect-changed`, `--expect-identity`. Final step before reporting a deliverable.
- `batch.py` — same recipe over a folder, cached, `--jobs`, `--watch`; a failed item is a row, not a dead run; `ok` ≠ `verified`.
- `caption.py --transcribe` — optional local speech-to-text (Parakeet for English, Whisper otherwise; nothing uploaded); transcript is a draft to review.
- MCP server — `python3 mcp/server.py` over stdio for other hosts; inside this skill call the scripts directly.

### Graphics and captions — `references/scripts-graphics-captions.md`
- `graphics.py` — lower-third/title/chapter/progress/countdown/bug/sticker/hook/meme templates, drawtext or libass by script, emoji handling, `--keep-alpha` element layers.
- `brand.json` — one file for font, colours, logo, safe margin, caption style; explicit flags win; unknown keys refused.
- `report.py` — self-contained HTML delivery report; a missing section makes it `verified: false`, never silently shorter.
- `multicam.py` — align cameras by audio, switch by list/`energy`/`--auto`, `--fix-drift`, `--edl`.
- `verify.py` — run the toolchain on the user's own files, PASS/FAIL per step; run first on footage from an unseen device.
- `look.py` — contact sheets, single frames, `--compare` side-by-side, `--safe PLATFORM` UI shading, `--guides`; judge the frame with the Read tool.
- `caption.py` — burn/mux subtitles (SRT/ASS/text, multi-language mux), wrap + `--fit-size` (text never rewritten), animate/karaoke, emoji, fonts by script; side files guarded like the video.

### Overlay, audio, delivery — `references/scripts-audio-delivery.md`
- `overlay.py` — logo/image/text/video PiP/chroma key, `--place` pieces of one layer, platform safe margins, fades; shaping scripts and colour emoji are refused toward `caption.py`/`graphics.py`.
- `sync.py` — offset detection by loudness cross-correlation, `--replace-audio`/`--trim-second`, `--fix-drift` (use past ~10 min), one reference to many sources; confidence below 0.3 is doubtful.
- `color.py` — HDR→SDR tone-map, `.cube` LUTs, `--correct` typed primary correction, `--legalize`, `--retag` (relabel only), `--strip-dovi`; run first on HDR/Log sources, everything else assumes SDR BT.709.
- `audio.py` — voice chains, denoise, gain, music/effects beds with ducking, widen/downmix/mono, fades, tempo, multi-track `--track`; video copied; `loudness.py` after for final levels.
- `loudness.py` — two-pass EBU R128 normalisation to `-I`/`--tp`/`--lra`, re-measures the written file and retries until it meets the ceiling; `--versions` writes one file per target.
- `export.py` — delivery presets (platform frames/loudness, prores/dnxhr masters, alpha presets, key-fill pair, gif, copy/`--repair`), `--max-mb` two-pass size fit, platform loudness auto-normalised unless `--no-normalize`.
- `proxy.py` — low-bitrate proxy for analysis/preview; keeps the source's dynamic range.

## Detail Files

- `references/scripts-editing.md` — probe, cut, fit, crop/cropdetect, deinterlace, denoise, redact, sphere, straighten, insert, background, reverse, stabilize, sequence in full. Open with `muse.read` before running any beyond a plain invocation.
- `references/scripts-clips.md` — waveform/audiogram, freeze, pad, speedramp, loop, broll, metadata, grid in full. Open with `muse.read` for those tools.
- `references/scripts-assembly.md` — silence/filler and join in full. Open with `muse.read` for a silence, filler or join job.
- `references/scripts-render.md` — render project.json (cache, plans, timeline export, work directory) and delivery templates in full. Open with `muse.read` for any multi-step edit or template pack.
- `references/scripts-analysis.md` — scenes/beats, check compliance rows, batch recipes/cache/watch, transcription engine routing and the MCP server. Open with `muse.read` when interpreting measurements, a check/batch result or a transcription refusal.
- `references/scripts-graphics-captions.md` — graphics templates and text rendering, brand.json, report, multicam, verify, look, and caption layout/wrap/fit-size/emoji/fonts/multi-track mux in full. Open with `muse.read` for any burned text, caption sizing question or non-Latin script.
- `references/scripts-audio-delivery.md` — overlay/PiP/chroma, sync/drift, colour/HDR/alpha, audio chains and beds, loudness retries, export presets and proxy in full. Open with `muse.read` for HDR, alpha, mixing, sync or delivery-preset work.
