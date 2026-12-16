# ffmpeg-skill execution contract

`ffmpeg-skill contract --json` (or `python3 scripts/_contract.py --json`) prints a
machine-readable description of this skill: which tools exist, what each one needs,
takes and writes, how its result is verified, and what an agent may assume about
dry-run, input preservation and repeatability. It is the interface a planning agent
consumes instead of reading `SKILL.md`, which stays written for a coding agent that
follows the workflow by hand.

It is about 950 KB, almost all the 42 `tools` entries. `--tool NAME` (repeatable;
`cut` or `cut.py`) keeps only named tools, in order, other keys intact: 55–85 KB for
one. Unknown name: refused, exit 2, with the tool list; `doctor` takes no such flag.

The contract is derived from the code that runs: tools are `scripts/` files not
starting with `_`; `input_schema` comes from each script's `argparse` parser at print
time; parser-inexpressible facts (role, required components, verification policy)
live in one table in `scripts/_contract.py`, test-checked against scripts, MCP server
and installer. 
## Versions, requirements, stability (4.x)

`contract_version` is `2.0` (the document's shape; changes when a key is renamed,
removed or changes meaning — adding a tool or flag keeps it, a ToolSpec shape break
bumps it). `skill.version` is `4.7.0` (package.json; any release). Pin
`contract_version`, read `skill.version` for provenance, and pin `ffmpeg-skill` by npm
version or git tag, not `main`. Requirements: Python `>=3.10 (standard library only)`,
FFmpeg/ffprobe `>=6.1`. Every tool refuses a readable `ffmpeg`/`ffprobe` older than
6.1 (`kind: missing_tool`, exit 127, `error.reason: ffmpeg_unsupported`; an unreadable
git/vendor version is not refused); `doctor` lists a below-floor Python/FFmpeg in
`unsupported` with `ok: false`, and the `npx` installer skips Python <3.10. The prose
tool count here, in README, `SKILL.md` and `package.json` is checked by tests against
`scripts/` on every CI run.

Each tool's `stability` splits the 4.x promise. **`stable`**: the 12 core tools
(`render`, `look`, `caption`, `export`, `check`, `fit`, `cut`, `audio`, `loudness`,
`graphics`, `silence`, `probe`; MCP's default `tools/list`) — the promise below
holds all of 4.x. **`beta`**: the other 30 — same, except an argument or output key
may be removed, renamed or made required in a minor after one minor listed in
`deprecated`; tool/script names are never removed in 4.x. Beta becomes stable in a
minor with a CHANGELOG line; stable does not become beta before 5.0.

Promise: tool ids (`ffmpeg-skill/<name>`) and script names never removed/renamed; CLI
arguments never removed, renamed or made newly required (new optional ones may be
added); `--json` and `contract`/`doctor --json` keys never removed or retyped (new
keys may be added); exit codes unchanged (0 success, 1 failure incl. ffmpeg, 2
unknown/undecidable in `doctor`, 124 timeout, 127 missing tool, 128+signal
interrupted); `contract_version` unchanged; MCP names/`inputSchema` properties are
derived, so covered; behaviour for the same input/arguments changes only to fix a
defect or track an FFmpeg change, with a CHANGELOG line. Not covered: `--help`,
description, stderr and `details`/`notes` wording; `scripts/_*.py` internals; evals;
`.claude/` dev skills.

Deprecation is three steps: deprecate in a minor (old form works, stderr warning
naming the replacement, CHANGELOG "deprecated", `--help` marked); keep at least two
further minors or 90 days, whichever longer; remove only in the next major, listed
under "Removed" with the deprecating version. A defect fix is not a deprecation
(patch + CHANGELOG). Top-level `deprecated`/`removed` lists carry
`{what, since, replacement, removed_in, where: cli|json|mcp|behaviour}`;
`deprecated` is empty in 4.7.0. Full policy/waivers/change tables:
`contract-stability-history.md`.

4.0 behaviour a 3.x caller must not assume (none removes a tool, flag or key):
`export.py` single-file video delivery (not GIF) missing a required property exits 1,
`kind: verification`, file kept (loudness miss: exit 0, `verified: false` only);
`fit.py --duration` implicit factor >1.15 or <1/1.15 refused
(`fit_method_required`) unless `--method speed|trim` or `--smooth blend|interpolate`;
`render.py --template` also runs `check.py --content`, FAIL fails the render, file
kept (opt out: `--write-project`, `"check": {"content": false}`); `export.py` platform
presets correct loudness by default (`--no-normalize` reports only); `join.py --copy`
AAC drift >50 ms refused (`join_copy_mismatch`); `--transcribe --engine auto` with no
named/detectable language and only English-only Parakeet refused (`english_only`, or
`engine_failed` if Whisper ran and failed); empty/directory/non-media/unreadable
input or unknown output extension is `kind: input` with a stable `error.reason` —
match the reason, not the message.

## Skill

Top-level keys include `contract_version`, `deprecated`, `removed`, `skill`, `requirements`,
`execution`, `capabilities`, `provides`, `capability_map`, `tools`, plus invocation/
JSON-output descriptions. `skill` names id `ffmpeg-skill`, version, `execution_mode:
local`, entrypoints (cli/mcp/contract/doctor) and `not_provided` (AI reasoning,
decisions, production plans, project IR, approvals, network access, transcription
engine); `execution`: shell/arbitrary-executables/network/input-mutation false, plus
per-engine `model_downloads`. It measures/transforms/verifies media locally;
reasoning/planning belong to the calling agent.

## ToolSpec

One entry per tool under `tools`, sorted by id (`ffmpeg-skill/cut`, …): `id`/`name`/
`version`/`executable`; `examples[]` (`{prompts[], command}` from SKILL.md, ≥1/tool);
`role`; `capabilities.required`/`optional[]` (`{capability, when}`); `inputs`/
`outputs` kinds; `input_schema` from argparse (`properties` by dest, `required`,
`positional`, `mutually_exclusive`); `output_schema`; `supports_dry_run`/`dry_run`;
`supports_json`/`supports_json_brief` (brief: compact `summary` for `probe`,
`commands` as count, `verification` list dropped, verdict in `verified`; failures
identical); `mutates_input` (always `false`); `stability`; `produces_artifact`;
`verification` (`{required, tools}`); `requires_visual_verification`;
`unverified_properties` (= results' `unverified`); `reencodes_video`/`_audio`
(`always`/`never`/`conditional` when present; conditional tools `cut`, `export`,
`render`, `batch`, `verify`, `caption`, `color`, `join` carry a `reencode_note`;
`fit`/`overlay`/`graphics`/`multicam`/`silence` re-encode audio too — never `-c:v`
re-encode with `-c:a copy`); `audio_only`/`video_required` (`scenes`, `render`
podcast/audiogram, `join` accept audio-only within limits; `join` refuses mixed);
`deterministic_inputs`/`idempotency_hint`; `mcp`.

### Roles

One row per tool; parentheses are notes.

| Role | Tools |
|---|---|
| `analysis` | cropdetect, probe, scenes (`--sheet` PNG, `--edl` text list) |
| `analysis_and_execution` | loudness (`--measure-only`), silence (`--list`), sync (offset JSON without `-o`) |
| `execution` | audio, background, batch, broll, caption, color, crop, cut, deinterlace, denoise, export, fit, freeze, graphics, grid, insert, join, loop, metadata, multicam, overlay, pad, proxy, redact, render, reverse, sequence, speedramp, sphere, stabilize, straighten, waveform |
| `verification` | check, look, report, verify |

### Verification policy

"Probe first, verify last" (SKILL.md), stated per tool:

| Tool | After it wrote an artifact, run |
|---|---|
| audio, batch, cut, metadata, silence, sync | probe |
| export, loudness | probe, check |
| background, broll, caption, color, crop, deinterlace, denoise, fit, freeze, graphics, grid, insert, join, loop, multicam, overlay, pad, proxy, redact, reverse, sequence, speedramp, sphere, stabilize, straighten, waveform | probe, look |
| render | probe, check, look |
| check, cropdetect, look, probe, report, scenes, verify | nothing |

`requires_visual_verification` is true exactly for the `look` row, per tool not per
run (audio-only `join`, `render` audio templates: no `look`, `Look: not needed`).
`check` rows carry `kind: format|judgement`, `basis: requirement|guidance`: platform
upload limits are guidance (WARN, never FAIL), caller `--max-duration`/`--max-mb` a
requirement. `check --content`, `--compare`/`--expect-changed`, `--expect-identity`
and `--levels` add rows; thresholds in `contract-toolspec.md`.

### Dry run, common flags, plans, repeatability

`supports_dry_run` is measured by tests behind a fake `ffmpeg`, not declared. A dry
run prints the commands, reports `dry_run: true`, never an output probe. Exceptions
per tool in `dry_run`: `probe`/`check` read-only (ffprobe runs); `sync`, `multicam`,
`scenes`, `cropdetect`, `report`, `silence`, `loudness`, `stabilize` still measure
and skip only the artifact and side files; `overlay` may measure multi-line `--text`;
`metadata --auto-chapters`, `cut --snap beats` decode to measure; `render`/`batch`
dry-run each stage/step; `verify` has no dry run. Dry and real runs report the same
missing filter/encoder; staged tools (`render`, `waveform --title/--srt/--text`)
pre-flight with their own dry run. `cut --dry-run` of a planned copy lists
`possible_reencode_reason`.

`--codec h264|hevc|av1|prores` and `--quality N` (CRF, default 18, `proxy.py` 30) are
`common` on re-encoding tools: hevc keeps HDR Main10/tags, 8-bit BT.709 for SDR; av1
SVT-AV1/libaom; prores 422 HQ, `.mov`/`.mkv`; h264 refuses HDR. `export.py` refuses
`--codec` (presets decide), keeps its own `--crf` (removed elsewhere in 2.0). SDR is
tagged BT.709; BT.601/RGB/drawn colours are converted to match. `--hw`/`--no-hw`
(also `export.py`, forwarded by `render`/`batch`) select VideoToolbox on Apple
Silicon (AV1 stays CPU) or force CPU despite `FFMPEG_SKILL_HW=1`; a build lacking
`libx264`/`libx265` but with VideoToolbox uses it unasked. Result `encoder`/`hw` say
what ran. `--plan FILE` writes a dry-run plan (`plan_version: 1`, fingerprinted
inputs, `unbound_inputs`, verify steps); `verify`/`render` refuse it, `render.py
FILE` executes one, refusing `plan_inputs_changed` on size/hash drift. Detail:
`contract-dry-run-delivery.md`.

No tool keeps state or uses randomness; `deterministic_inputs` is false only for
`verify`/`cropdetect`. `idempotency_hint`: `bit_exact` (probe, check, scenes, look,
metadata, background), `content_equivalent` (encoding tools, cut, sync, report;
render without `--cache`), `cached` (batch; render with `--cache DIR`),
`environment_dependent` (verify, cropdetect). Under VideoToolbox treat any result as
`content_equivalent` at best.

## `provides`, `capability_map`, delivery

`provides` re-indexes the 42 tools by Capability id for
`kajisho5/AI-video-production-OS` (`ffmpeg-skill.<tool>`, `EXPERIMENTAL`,
`tool_id: ffmpeg-skill/<tool>`), additive and derived. `capability_map` is the short
hand-authored abstract-capability → tool table (`video.trim`, `audio.loudness`,
`subtitle.burn`, `media.proxy`, …) with fixed `params` where narrower than the tool
(`video.reframe` → `fit` `{"fit": "crop"}`). It never executes or picks for the
caller; entries only where resolution is mechanical (no `video.highlight`:
`scenes --highlights` ranks by proxy, not understood content).

`scripts/_platforms.py` is the one delivery table (tiktok, reels, shorts, youtube,
youtube-hdr, youtube-av1, x, linkedin, facebook, podcast; broadcast/custom
compliance), fields `frame`/`fps`/`spec`/`safe`/`caption`/`preset`/`check`.
`check` SPECS, `export` PRESETS/`PLATFORM_OF` derive from it, so loudness, frame, cap
and spec are one value (`youtube4k` 2160p and no youtube preset trimming at 12 h are
the stated exceptions). One alias map (`yt-shorts`=`shorts`, `yt`=`youtube`,
`ig`=`reels`, `twitter`=`x`, `fb`=`facebook`) serves check/export/caption/graphics/
overlay/look/render. `render.py --template NAME INPUT` fills `templates/<name>.json`;
`all`/comma list renders each destination plus `<stem>_pack.md`; shipped templates
set `check.content: true`. Detail: `contract-dry-run-delivery.md`.

## Capabilities and `doctor`

Names: `ffmpeg`, `ffprobe`, `encoder:`/`decoder:`/`filter:`/`bsf:<name>`,
`external:whisper`, `external:parakeet`; `capabilities.required`/`optional` are the
unions over tools. Detection (default) adds `available`/`missing`/`missing_optional`
from `doctor`; `--static` omits it. Only listings, versions, binary paths (possibly
under a home directory — read before posting) and font paths are printed, never
environment values.

Per capability: `available`, `missing`, or `unknown` (listing unreadable; never
folded into either other state). `doctor` exits 0 all required available, 1 missing/
below-floor (`unsupported`), 2 otherwise with a required `unknown`; `ok` only for 0.
Its `tools` field gives per-tool `usable: yes|no|unknown` (`missing`/`fix`/`unknown`/
`covered_by`) — overall `ok` does not mean every tool is usable. A missing
`libx264`/`libx265` covered by VideoToolbox sits in `covered_by`, in neither
`available` nor `missing`, blocking nothing. Also reported: binary actually run and
source (incl. macOS Homebrew `ffmpeg-full`), `ffmpeg_license`, `ffmpeg_security`
(offline CVE table, checked 2026-10-22), `gpu_encoders` (build, not proof a job
runs), `hw`, `fonts` (default, per-script incl. Vietnamese, emoji by render probe) —
informational for `ok`, except a `missing` script makes text jobs in it refuse rather
than render boxes (`unknown` runs with `font_coverage_unverified`).

`external:whisper`/`external:parakeet` are optional for `caption`/`silence
--transcribe` (a supplied transcript also works; Whisper is never a dependency).
`--engine auto` runs Parakeet for English, Whisper otherwise; `--model`/
`FFMPEG_SKILL_ASR_MODEL`/`FFMPEG_SKILL_ASR_ENGINE` rules are in
`contract-capabilities-doctor.md`. Transcription is local, audio never uploaded, the
skill opens no network connection — but an engine may fetch model weights first use,
faster-whisper in the skill's own process; `execution.model_downloads` states this
per engine for network sandboxing.

## Invocation

Structured arguments are canonical (CLI/MCP): positionals in `input_schema.positional`
order, `key` → `--key` (`_` → `-`), booleans bare, arrays repeated, `output` → `-o`,
`loudness.lufs` → `-I`; `--json` appended except `probe`/`look`. A `-`-starting value
goes as one `--flag=value`; if any positional starts with `-`, all follow `--`. MCP
`{"argv": [...]}` is compatibility only (`canonical: false`). No shell, no string
evaluation; only the named script, `ffmpeg`, `ffprobe` execute.

## JSON output

Success (exit 0): one `output_schema` document, `status: "completed"`, `output`,
`dry_run`, `commands`, output `probe` when a file was written (`probe` prints its own
document). `wrote` after `status` restates measured length/frame/rate/streams for
humans; programs read `probe`/`duration_error_ms`. Writing tools report
`verification` steps and `verified` (written, probed, every step met target; an
unmeasurable step fails with `reason`, never absent) plus `unverified` (pass it on
with any verdict). `lossless`: traced stream copy, no re-encode (copy may trim/
metadata/drop tracks). Dry runs: both false, unmeasured values absent/null. Success
is `verify_output`, not ffmpeg's exit (exists, non-empty, ffprobe stream, else
`kind: output`, 0-byte removed). Non-finite numbers: `"-inf"`/`"inf"` strings, NaN
`null`.

Failure (non-zero; 127 missing ffmpeg/ffprobe): stderr message, and with `--json` a
stdout document `status: "failed"`, `exit_code`, `error: {kind, message, code,
retryable, hint?, reason?, details?}`, `commands`. `kind`: `input | ffmpeg | output |
missing_tool | timeout | verification | interrupted`; `code` is a static relabelling
of `kind`; `retryable` is always `false` today. Refusals carry stable snake_case
`error.reason` (full list in `contract --json` → `json_output.error_reasons`, e.g.
`output_exists`, `input_not_media`, `output_extension_unknown`,
`join_copy_mismatch`, `plan_*`, `encoder_missing`, `english_only`) and
`error.details` facts, so callers never parse prose; `hint` names the flag change for
a meaningful retry, never a media diagnosis. Child tools' `reason`/`details` are
forwarded. Timeout/interrupted exits 124/130/143 and claims "nothing was written"
only when true; a kept deliverable is `output`. Writing tools report `source_carry`
(kept/dropped subtitles, chapters, cover art, surround, attachments, extra video,
`creation_time`, audio language, timecode; a report, not a check) and `diagnostics`
(warnings/fallbacks/skipped, codes in `json_output.diagnostic_codes`). Audit events
are JSON lines beside plan/output/cache, never under `--dry-run`; an unwritable audit
log never fails the run. Every per-tool key since 1.13 is in the
`contract-json-keys-*.md` detail files; failure detail in
`contract-json-failure.md`. Keys are additive within a major.

## MCP relationship

`mcp/server.py` is a transport with no table/schema of its own: argparse →
`ToolSpec.input_schema` → contract → `tools/list` `inputSchema` (built at start-up;
structured-arguments note once in `initialize` `instructions`). `tools/call` maps
structured arguments to argv; script changes change the surface with no `mcp/` edit.
No schema lists `json`/`progress` (transport-set; sending them is not refused).
`progressToken` opts into `notifications/progress` (≤2/s, no `total`). `tools/list`
is deterministic, identical to the contract translation. `readOnlyHint`:
`probe`/`check`/`cropdetect` only (MCP `--plan` refused for them); others
`destructiveHint: true`. Hints are not a security boundary. Default list: core 12;
all 42 callable and in the contract. `FFMPEG_SKILL_MCP_FULL=1` lists all;
`FFMPEG_SKILL_MCP_TOOLS=a,b` a subset (unknown: error; full wins). `prompts`: five
recipes (`reel`, `podcast`, `multicam`, `delivery_check`, `hdr`), filled without
guessing missing paths/platforms. Detail: `contract-mcp.md`.

## Consuming the contract; where things live

1. `ffmpeg-skill contract --json` once (`--tool NAME` to keep it small); register by
   `skill.id` and tool `id`.
2. Resolve `capabilities.required` against `capabilities.available` before planning.
3. Pick by `role`, `inputs`/`outputs`, `video_required`, `audio_only`.
4. Build the call from `input_schema` + mapping; plan with `--dry-run`.
5. Run, parse `output_schema`, run `verification.tools`, adding `look` when
   `requires_visual_verification` and output has video (skip audio-only runs).

Code: `scripts/_platforms.py`, `templates/*.json`, `scripts/_contract.py`,
`bin/install.js`, `tests/test_contract.py`, `evals/contract/`, `tests/release_check.sh`.

## Detail Files

Open with `muse.read` when needed, from `~/workspace/custom-skills/ffmpeg-skill/docs/`.

- `contract-stability-history.md` — promise/deprecation, waivers, What 2.0/3.0/4.0
  changed. Open when migrating across majors.
- `contract-toolspec.md` — skill shape, ToolSpec, role/verification tables. Open
  for exact contract fields.
- `contract-dry-run-delivery.md` — dry-run, codec/hw/colour/plan, repeatability,
  `provides`, `capability_map`, delivery. Open for those rules.
- `contract-capabilities-doctor.md` — capability states, every `doctor` field,
  transcription. Open for `doctor --json`/`--transcribe` refusals.
- `contract-json-keys-early.md` — invocation, common JSON, keys 1.13–1.18.
- `contract-json-keys-after-2-2-2.md` — encoder/hw, transcription, cut/batch keys
  after 2.2.2.
- `contract-json-keys-late.md` — keys 2.18 to after 2.22.1, silence maps, non-AV.
- `contract-json-keys-3-x.md` — keys after 3.1.8, alpha/picture/font, failures.
  Open these four for key shapes.
- `contract-json-failure.md` — success/failure shapes, full `error.reason` list,
  `source_carry`, `diagnostics`, audit log. Open on a failure document.
- `contract-mcp.md` — MCP derivation/progress/translation/annotations/surface/
  `prompts`/JSON-RPC, consuming. Open for MCP work.
