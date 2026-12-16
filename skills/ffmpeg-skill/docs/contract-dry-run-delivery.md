# ffmpeg-skill contract detail: Dry run, repeatability, provides, capability_map and delivery

Detail file for `docs/contract.md`. Open for dry-run exceptions, codec/hw/colour/plan rules, repeatability, capability ids/map and delivery templates.

## ToolSpec (continued)

### Dry run

`supports_dry_run` is measured, not declared: `tests/test_contract.py` runs every tool whose
`dry_run.ffmpeg_execution` is `none` (and `cut` and `metadata` without their measuring flags)
with `--dry-run` behind a fake `ffmpeg` that records any call, and asserts that no
call happened and no file appeared; the `analysis_only` tools in that test run with the real
ffmpeg and are checked for files only. Under `--dry-run` a tool prints the command lines
it would run, reports `dry_run: true`, and never reports an output probe. The
exceptions are stated per tool in the contract's `dry_run` field: `probe` and `check` are
read-only (ffprobe still runs; `probe` decodes with ffmpeg only with `--analyze`, to sample
picture levels); `sync`, `multicam`, `scenes`, `cropdetect`, `report`, `silence`,
`loudness` and `stabilize` still run their ffmpeg/ffprobe measurements (the analysis is the
tool's job; only the artifact is skipped, including side files such as `--edl`, `--sheet` or a
generated `.ass`), `overlay` measures the lines of a multi-line `--text` with one drawtext on a
generated frame on FFmpeg 8.0, 8.0.1 and 8.1.0 (it draws them one by one there), `metadata`
with `--auto-chapters` and `cut` with `--snap beats` decode the input for their measurement,
`render` and `batch` run each stage or step as its own dry run (a measuring stage measures an
input that exists), and `verify` does not support dry-run (its steps run, and its document says
`dry_run: false`). `tests/test_contract.py` runs the dry run of every tool that supports one
behind an ffmpeg that logs each decode and asserts that every tool that decoded is in
`DRY_RUN_ANALYSIS`. `SKILL.md`, `README.md`, `references/scripts.md` and `references/flags.md`
repeat the same list (a test checks each names every tool in it); the contract is the authority.

A dry run and a real run report the same missing filter or encoder. `render.py`, and `waveform.py`
with `--title`, `--srt` or `--text`, run their work as stages, and a stage finds a component the
build lacks only when it runs; so a real run of either first runs its own dry run (the same
command line with `--dry-run`) and, when that is refused with `filter_missing` or
`encoder_missing`, is refused with the same document (kind, message, `reason`, `details`, hint,
`stage`) before the first stage encodes. Any other outcome of that dry run is left to the real
run (#510).

`cut.py --dry-run` does not write the cut, so it does not know where a single stream copy lands:
a plan of `mode: copy` (or `smart`) names in `possible_reencode_reason` the `reencode_reason`
values a real run may still add, and a `notes` line says the same: `tolerance` when the copy is
judged by its written length (a copy that lands `--tolerance` or more from the requested cut is
re-encoded, `mode: hybrid`), `copy_failed` and `stream_lost` on every copy, `concat_fallback` on a
`--segments` copy join, `smart_fallback` for `--smart`. It is `[]` in a real run and for a plan
that already re-encodes. `batch.py --dry-run`'s `cut_stream_copy` counts those plans, and the calls
of a row a real run serves from the cache (`cached: true`, served by the dry run too) as the run that
stored it measured them; its summary line says the two apart (#540).

`--codec h264|hevc|av1|prores` and `--quality N` (1.8) are on every tool that re-encodes,
marked `common`. They are resolved in one place
(`_common.encoder_args()`): hevc keeps an HDR source Main10 with its tags and writes 8-bit
BT.709 for SDR; av1 is SVT-AV1 with libaom as the fallback; prores is 422 HQ and needs a
`.mov`/`.mkv` output; h264 refuses an HDR source (`kind: input`). `--quality` is the CRF scale;
its default is the tool's own (18, `proxy.py` 30). 1.x also accepted `--crf` as an alias; 2.0
removed it (`export.py` keeps its own `--crf`). Without `--codec` the encoder is what it always was (x264 for SDR, x265
Main10 for HDR), so the flags add no behaviour to a caller that does not pass them.
Every SDR line except prores is tagged BT.709; a source whose matrix is BT.601 (`smpte170m`,
`bt470bg`, or `fcc`/`smpte240m`) is converted to it in the filter graph (`colorspace`, matrix
only; `_common.bt709_matrix_filter()`), so the label and the pixels agree. An untagged or BT.709
source adds no filter, and the tags themselves never convert (`bt709_tag_args()`). An RGB picture
(a PNG or JPEG still, a PNG sequence, a qtrle clip, an `overlay --image` logo, an emoji PNG,
`waveform --image`) is converted to BT.709 YUV explicitly (`scale=out_color_matrix=bt709`; a JPEG is
a `bt470bg` source); `grid.py` converts each cell by its own tags. An RGB source that probes HDR
or BT.2020 keeps the 10-bit line, and its YUV is made with the matrix that line tags
(`scale=out_color_matrix=bt2020`, tagged `bt2020nc`; `_common.color.hdr_rgb_matrix_filter()`, #544);
an 8-bit BT.709 line given such a source (an `export.py` fixed preset, `grid.py`) and an alpha line
do not convert it. Where a converted picture meets an
untagged one in a mixing filter, the untagged one is labelled BT.709 (`setparams`, tags only), so
FFmpeg 7.1+'s colourspace negotiation converts neither (`join`, `multicam`, `broll` and `overlay --video`
too, beside a converted clip). A colour a tool draws from a hex or named value (a pad, `tpad` or
`rotate` fill, `drawtext` and libass text and boxes, a `graphics.py` box or bar, `background.py`'s
`color`/`gradients`, `waveform.py`'s plate and waves) lands in the same BT.709: from FFmpeg 7.1
an untagged picture is labelled for the drawing filters, before 7.1 the drawing runs on an RGB copy
and only the pixels it touched are taken from it (`_common.drawn_chain()`); a grey changes nothing.
`cut.py` re-encodes an SDR HEVC source as x265 8-bit BT.709 (the default since 3.0.0, `--keep-hevc`;
`--no-keep-hevc` uses x264 as 2.x did); an HDR or BT.2020 source keeps the Main10 line with its own
colour tags either way. The
encoder each value needs is listed under the tool's optional capabilities (`--codec hevc` and
so on). `export.py` refuses `--codec`: its presets decide the codec.

`--hw` / `--no-hw` are on the same tools and on `export.py`, marked `common`;
`render.py` and `batch.py` take them for every stage they run. They are two booleans in the
input schema (`hw`, `no_hw`; MCP sends `--hw` for `hw: true` and `--no-hw` for `no_hw: true`),
mutually exclusive. `--hw` moves an h264/hevc/prores encode to Apple VideoToolbox (Apple Silicon
only; AV1 stays on the CPU); `--no-hw` keeps it on the CPU even when `FFMPEG_SKILL_HW=1` makes the
GPU this machine's default. Neither changes anything for a caller that passes neither on a
machine without the variable, with one exception: on a build whose `ffmpeg -encoders` has no
`libx264` (or no `libx265`) but has the matching VideoToolbox encoder, on Apple Silicon, an H.264
(or HEVC) encode takes VideoToolbox without `--hw` -- `export.py`'s presets too, which
`FFMPEG_SKILL_HW` never moves -- because there is no CPU encoder to choose instead; `--no-hw` still
asks for the CPU and gets what ffmpeg says about it. What ran is in the result's `encoder` and `hw`
(see `contract-json-keys-after-2-2-2.md`, and `doctor`'s `gpu_encoders` and `covered_by` in `contract-capabilities-doctor.md`).

`--plan FILE` (1.6) is a dry run that also writes a plan document: `{"plan_version": 1,
"tool", "argv", "cwd", "inputs": [{"path", "size", "sha256_head_tail"}], "commands",
"unbound_inputs", "output", "verify": [{"tool": "probe"}, {"tool": "check", "platform"}], "notes"}`. It
implies `--dry-run`, so the same execution rules apply; `inputs` covers the `-i` files of the
planned commands, existing file arguments and the media, text, JSON, subtitle, LUT or font
inputs the tool registers as it reads them. Both `--flag FILE` and `--flag=FILE` bind the same
registered input. `unbound_inputs` (absolute paths, additive to version 1)
names the inputs that did not exist yet when the plan was made (an earlier step's output), which
therefore carry no fingerprint. Tools that print their document without `--json`
(`probe`, the analysis tools) still write the plan at exit; `verify.py` and `render.py`
refuse `--plan` (their steps run for real; a project file is already a plan). `render.py FILE` executes a plan:
it refuses (`kind: input`, `error.reason: plan_inputs_changed`) when an input's size or head/tail
hash differs from the plan, with every input's `{path, status, expected, actual}` in
`error.details.inputs` (`actual` is `"missing"` for a file that is gone) beside `plan_sha256` and
`checked_at`, and appends one record to the audit log (`contract-json-failure.md`); a wrong `plan_version`, an unknown
tool, a vanished `cwd` or a malformed `argv` is refused the same way under its own reason. It then
runs the tool with the planned `argv`, then the verify steps (a `check` step may also carry
`"content": true`, added by hand, for `check.py --content`), and reports `plan`, `plan_sha256`,
`tool`, `tool_result`, `check` and `unbound_inputs` (each one also a `diagnostics.warnings` entry:
nothing checked that file). `plan_version` is bumped when the execution document's shape changes.

With `fit.py --duration`, dry-run JSON, saved plans and completed results include a `timing`
object with `method`, `source_duration`, `target_duration`, `speed_factor` and `retimed`. Durations
are in seconds. The speed factor is the computed source/target ratio for `speed`, and 1 for
`trim`. `retimed` says whether the command includes a speed change. A ratio within 0.0001 of 1
leaves the speed unchanged. A dry run without a usable input length reports a null source
duration, factor and retime decision for `speed`. Saving a plan checks that its input still
matches the fingerprint taken before measuring it. Plan execution uses `argv` and measures
the output duration separately.

New `sequence` plans add a complete-file `sha256_full` fingerprint for each selected frame
in `inputs`. The additive `sequence_frames_sha256` field binds their order and contents.
The tool checks the same fingerprints again before saving the plan. Replay, including replay with
`--dry-run`, refuses a changed selection as `plan_inputs_changed`. For printf patterns the
selection ends at the first gap. Older plans without the field still run and warn
with `plan_sequence_unbound`; regenerate the plan to check the selection.

### Repeatability

No tool keeps state or uses randomness. `deterministic_inputs` is `false` only for
`verify` and `cropdetect`, whose output includes timings or machine state. `idempotency_hint` says what "same inputs"
gives you:

| Hint | Tools |
|---|---|
| `bit_exact` | probe, check, scenes, look, metadata, background |
| `content_equivalent` (same media, bytes may differ between encoder builds) | every encoding tool, cut, sync, report |
| `cached` | batch (content-hash cache, re-runs skip unchanged inputs); render **when `--cache DIR` is given** — the hint stays `content_equivalent` because that is what render is without the flag, and the cache is opt-in |
| `environment_dependent` | verify, cropdetect |

The hints describe the CPU encoders. Under `--hw`, or `FFMPEG_SKILL_HW=1` on the machine, a tool
that encodes video runs VideoToolbox, whose bytes are not promised identical from run to run:
treat such a result as `content_equivalent` at best. That includes `background`, whose hint stays
`bit_exact` within 2.x. The variable belongs to the machine, so the same flags can give x264 bytes
on one machine and VideoToolbox bytes on another; `encoder` in the result says which.

## `provides`

`provides` lists these 42 tools by a cross-repository Capability id, for
`kajisho5/AI-video-production-OS`'s `CapabilityContract.provides`
(`docs/SPEC.md` there), matching the ids already assigned to this Skill in
that project's own `docs/CAPABILITY_MATRIX.md` section 9 ("ffmpeg-skill's
21 raw tools ... are Capabilities in their own right, independent of the
higher-level Skills that delegate to them"): `[{"id": "ffmpeg-skill.<tool>",
"lifecycle": "EXPERIMENTAL", "tool_id": "ffmpeg-skill/<tool>"}, ...]`, one
entry per tool, sorted by id. The Capability id uses a dot
(`ffmpeg-skill.cut`) - the `<domain>.<verb>` shape every other Skill's
Capability ids use elsewhere in that project (`video.trim`, `audio.gain`,
...), with `ffmpeg-skill` as the domain - while `tool_id` carries this
contract's own slash-shaped `id` (`ffmpeg-skill/cut`) unchanged. It is
purely additive: derived from `public_tools()`, saying nothing `tools[]`
doesn't already say, only indexed by Capability id instead of tool name.

## `capability_map`

`provides` re-indexes each tool by an id shaped like the tool name
(`ffmpeg-skill.cut`); it doesn't tell a caller that "I need to trim a
video" resolves to `cut`. `capability_map` is the small, hand-authored
table that closes that gap: `[{"capability": "<domain>.<verb>", "tool_id":
"ffmpeg-skill/<tool>", "params": {...}}, ...]`. A planner that only knows
an abstract goal (`video.trim`, `audio.loudness`, `subtitle.burn`,
`media.stream.inspect`, `media.frames.extract`, `media.proxy`) looks it up here to find
the tool, then builds and runs that tool's own call from its
`input_schema` exactly as it would have if it already knew the tool name -
`capability_map` never executes anything itself, and this skill never
picks a capability on the caller's behalf.

Some entries also fix one or more `params` where the capability names a
*specific* behaviour narrower than the whole tool: `video.reframe` maps
to `fit` with `params: {"fit": "crop"}`, because `fit.py` also does
duration-fit and letterbox padding, and only the crop mode is a
"reframe". A caller resolving `video.reframe` should treat those params
as fixed inputs to that tool's own schema, not as optional defaults.

This list is deliberately short and will stay short: a capability is only
added when resolving it is a mechanical, no-judgment lookup. There is no
`video.highlight` entry, for instance, because `scenes.py --highlights`
ranks candidates by a measured proxy (audio energy or duration), never by
understood content - offering it as a blindly-delegable capability would
misrepresent what it does (see SKILL.md, "What this skill does and does
not decide"). `media.proxy` (a low-bitrate, fast-decode proxy for
downstream analysis/preview, distinct from `export.py`'s delivery
presets) resolves to `proxy` - itself a mechanical resize + re-encode
with no opinion on which asset should be proxied or what for.

## Delivery table and templates

`scripts/_platforms.py` is the one table every delivery tool reads. Per destination
(`tiktok`, `reels`, `shorts`, `youtube`, `youtube-hdr`, `youtube-av1`, `x`, `linkedin`,
`facebook`, `podcast`, plus the `broadcast` / `custom` compliance targets):

| field | meaning |
|---|---|
| `frame` | `{w, h, aspect}` the destination is delivered at, or `null` for an audio-only one |
| `fps` | the frame rate a delivery is conformed to (`null`: leave the source's alone) |
| `spec` | `check.py`'s row values: `max_duration`, `aspects`, `min_height`, `fps_max`, `codecs`, `max_bytes`, `lufs`, `lufs_tol`, `tp`, `sdr_only` |
| `safe` | the fraction of the frame the app's own UI covers, per edge (`top`, `bottom`, `left`, `right`) |
| `caption` | caption defaults a template uses: `size` (fraction of frame height), `position`, `box`, `outline`, `animate` |
| `preset` | the `export.py` preset that writes this destination |
| `check` | the `check.py` platform a delivery is verified against |

It is an internal module (leading underscore), not a tool: the public tool count is unchanged.
`check.py`'s `SPECS`, `export.py`'s `PRESETS` (each platform preset's frame and duration cap)
and `export.py`'s `PLATFORM_OF` are all built from it, so the loudness `export.py --normalize`
targets, the frame it writes, the cap it trims at and the spec `check.py` enforces are one
value. Two presets deliberately differ from their destination's row and say so in the code:
`youtube4k` delivers to YouTube at 2160p, and no `youtube*` preset trims at YouTube's 12-hour
limit (`check.py` reports it instead). `_platforms.resolve()` is the one alias map -- 
`youtube-shorts`/`yt-shorts` = `shorts`, `yt` = `youtube`, `instagram`/`ig` = `reels`,
`twitter` = `x`, `fb` = `facebook` -- and `check.py --platform`, `export.py --preset`,
`caption.py`/`graphics.py`/`overlay.py --platform`, `look.py --safe` and
`render.py --template` all accept those spellings.

Added in 1.14, all additive: `export.py --preset tiktok|shorts|linkedin|facebook`
(real presets, not aliases of `reels`/`youtube`), `--preset youtube-hdr` (HEVC Main10 keeping
the source's HDR tags; `kind: input` on an SDR source) and `--preset youtube-av1`
(`kind: missing_tool`, `error.reason: encoder_missing`, when the build has neither SVT-AV1 nor
libaom; `kind: ffmpeg`, `encoder_list_unreadable`, when its encoder list could not be read at all,
which says nothing about the build); `caption.py --platform`
and `graphics.py --platform` / `--margin` and `overlay.py --platform` (margins from the safe
zone, an explicit `--margin`/`--position` wins); `look.py --safe NAME`; `fit.py --fit blur`; `report.py --pack`;
`graphics.py --template sticker|hook|meme`; and `render.py --template NAME INPUT`
(`--cues/--srt/--logo/--title/--brand/--chapters/--fit/-o/--write-project/--list-templates`),
which fills a `templates/<name>.json` project shipped with the skill. `--template all` or a
comma-separated list renders every named destination and writes a `<stem>_pack.md` table.
A project may carry `"template"` (the name it was filled from) and `"frame": {"fit": ...}`.

Shipped delivery templates set `check.content: true`. When the render reaches the check stage,
it runs `check.py --content`
on the written file in addition to its platform checks. Content rows only apply to present
streams. A FAIL verdict keeps the written file and returns `kind: verification` with the check
report. A template dry run that reaches the check stage reports `check_dry_run` and leaves
`check` null. To run only the
platform checks, use `--write-project` and set `check.content` to false before rendering.
When retrying after a failed content check, choose a new output or pass `--overwrite`
to intentionally replace the retained file.
Ordinary projects still enable content checks with their own `check.content` setting.

A `fit.py --aspect 9:16 --fit crop` result uses source-derived dimensions unless
width or height was requested. The Reels preset delivers 1080×1920. When a platform export returns
`loudness`, `loudness.normalized` records whether export ran the correction pass,
and `loudness.ok` records whether the delivered audio meets the target. An unreadable or
too-short reading has `loudness.ok: null`. A silent track is reported with `silent: true`
and receives no correction.
