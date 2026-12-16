---
name: video-editing-director
description: Use when editing local footage or a script into an editable Jianying project and a reviewed video, especially when shots need within-file selection, native BGM, subtitles, pacing or audiovisual polish.
---

# Video Editing Director

Codex owns shot selection, storytelling, execution and revision. **Default to Codex + local Jianying; an external analysis account is not a prerequisite.** Use the local compiler/native engine for verified operations, and Codex native computer control for Jianying's remaining UI operations. Do not redirect a local task to Gemini, Doubao or another provider because an earlier workflow used it. Full cinematic quality is a creative target, not an installed capability or guarantee.

## Local runtime

Read `references/local-pipeline.md` for the installed entrypoint, supported native operations, source/output timing and save/reopen boundaries. For native build/export read the available `yichen-jianying-edit` skill and the references needed for the operation. For source probes/frame extraction/audio measurements use `ffmpeg-skill`; these support perception but do not prove good editing. Use `jianying-editor` only when its wrapper is the selected, verified backend, not as a substitute for the headless entrypoint.

Keep job artifacts under the current task's `work/`, finished deliveries in `outputs/`, and use unique project/job names. Preserve originals, existing drafts, backups and failed outputs. The optional existing `scripts/prepare_job.py` can prepare named analysis copies; it does not itself analyze anything and is not mandatory for native jobs.

## Source understanding

Inspect actual source ranges locally: actions, continuity, useful sound, exposure, shake, occlusion, repeated work and pauses. Begin with overview frames/probes to find candidates, then inspect the selected ranges densely or continuously through the native editor. Record source timecoded usable/rejected intervals and what was actually observed. Sparse sheets cannot certify a whole file. Missing full audiovisual evidence stays missing; it does not require a cloud login before local editing can progress.

Choose useful subclips within files, not arbitrary first seconds or round-robin file concatenation. When dialogue is present, obtain and check the transcript before claiming accurate subtitles. Distinguish actual speech from editorial titles; do not invent speech from visual context. ASR, silence detection, waveforms and loudness are not semantic hearing. Empty ASR is not proof of no dialogue; an audio model needs a successful known positive control before it can supply review evidence.

If the user explicitly chooses an external analysis provider, read the matching `gemini-analysis.md`/`gemini-review.md` or `doubao-analysis.md`; calibrate it on actual media and honor account/upload/fee boundaries. Do not silently enable these routes.

## Edit and Jianying resources

Establish the viewer's reason to stay: a clear action/question, progression and payoff grounded in the footage/script. Match treatment to the genre and audience rather than impose one flashy template. Make each cut, crop, speed change, text cue, sound accent or effect serve attention, clarity, continuity or emotion. Remove dead starts, repeated actions and empty camera moves without breaking cause/effect. Preserve source/output timings independently.

Use Jianying's native BGM/effect library by default; read `references/jianying-native.md` when selecting resources. Verify the selected title/ID and playable local bytes, not merely a catalog entry. Choose a coherent musical phrase and align meaningful actions/emphasis to it; do not impose cuts on every beat. Keep speech intelligible, retain useful ambience and avoid abrupt music endings. Confirm sound by real listening when available; measurements alone leave subjective audio unverified.

Produce a deterministic, source-bound job and inspect the resulting source in/out, tracks, text, resources, transforms and timing. Treat requested stabilization, grading, masks, PIP, tracking, speed curves and beauty as explicit operations with a reason and evidence. A compiler rejection is a routing decision: perform a supported native UI operation and verify it, or report it pending. Never omit the request while calling the result complete. Avoid beautifying documentary work or piling effects on a weak cut.

## Render → review → revise

Export a new candidate using the matched native engine or Jianying UI, verify the actual file and bind review to the current plan/render hashes. A native completion event is not enough: verify expected frames/duration, decode, final image, text and audible content. Preserve a failed partial export; do not fill missing frames, loosen the guard or silently retry until it looks green.

Review the actual edit for story/action/rhythm first, then polish: caption reading time and safe placement, exposure/color match, stabilization artifacts/crop, effect restraint, musical phrase and voice/BGM balance. Turn observed issues into timecoded changes and re-render. Save/normal-quit/cold-reopen the editable project and verify it separately from the frozen export. No fixed number of passes or model score substitutes for resolved issues; do not upload a candidate for review by default.

## Delivery

Deliver a playable video and editable Jianying project, with a concise distinction between completed work and pending checks. The local pipeline returns a candidate when review is missing, never automatic human acceptance. A technical preview is not an excellent finished work; unsupported requested operations, unreviewed speech/audio or narrative problems remain visible. Measure end-to-end time on real jobs; a fast render is not a fast complete edit. Keep task editing scripts outside installed skill folders.
