# Local Codex × Jianying entrypoint

Use this reference for the default local workflow. No Gemini/Doubao account, API key or media upload is required to compile/build/export a supported job.

## Runtime and job

Installed Python stdlib modules: `<HOME>/.codex/runtimes/codex-jianying-local/`.
Source checkout/schema/tests/example: `<HOME>/Documents/Codex/2026-10-06/ban/work/asvp-jianying-pilot/`.
Read the actual example/schema when creating a job; do not guess additional fields.

```sh
python3 -B <HOME>/.codex/runtimes/codex-jianying-local/pipeline.py /absolute/task/work/job.json --out /absolute/task/work/unique-new-job --export
```

The output directory must not exist. Omit `--export` for a frozen build only, not an automatically registered home project. The runner probes actual source files with the installed `ffmpeg-skill`, validates SHA/timing/capabilities, invokes the matched `<HOME>/.local/bin/jianying-headless`, retains commands/logs/build/export and writes `report.json`. Read the report AND failed command output; CLI existence is not success.

Job inputs contain original absolute paths and expected SHA, source observations with covering intervals, clips with independent source/output microseconds, and editorial roles/reasons/evidence_ids. The compiler does not pick shots. Write only observations actually made. Dialogue captions spanning removed words require word times; full retained cues can remain untimed at word level. Editorial titles explicitly use output time and `kind=editorial`.

## Operation routing

| Path | Operations / boundary |
| --- | --- |
| Local compiler → pinned native engine | trim/reorder, fixed speed, captions/titles, BGM/SFX, PIP transforms, restricted linear keyframes, static masks and captured dissolve; actual combinations still require native rendering |
| Native UI or new calibration | stabilization, grading/filter, tracking, beauty/body, curves/optical flow, text/video effects, cutout/noise reduction and other unrepresented operations |
| Not acceptance evidence | sparse frames, audio-stream presence, waveform/LUFS/ASR, an effect ID, native done-event, elapsed render time |

Declare requested capabilities explicitly. Unknown fields and required operations without actual data reject; this protects the user's request from disappearing. Do not remove the request to get a green compile. For keyframes preserve the engine's source-start=0/speed=1 restriction and consistent first static value. A needed nonzero-offset animation must use a separately verified native UI path, not weaken the guard.

Use current native resource bytes and verify identity. A native-cache BGM copied as local audio is still identified as such; availability and publication rights are separate. Do not use generated tones or external songs as a silent replacement.

## Saved-project and export boundaries

Bind native UI to `/Applications/VideoFusion-macOS.app`, not ambiguous helper bundle names. Read `yichen-jianying-edit` before live/native operations; preserve its signature/runtime fingerprints and closed-editor checks.

Standard headless `publish` can stop if macOS extended attributes cannot be preserved. Never strip `com.apple.macl`, weaken protections or rewrite the home index to force it. A task-owned new copy placed at its already-recorded intended target has been discovered by the native app, but this is not an automatic fallback CLI: require matching signed runtime, editor normally closed, target absent and unchanged owned copy; then verify actual native discovery and do not affect other drafts.

Native discovery/save may assign a new draft_id. Keep the original frozen build unchanged and preserve its strict identity-verification failure. Record the native saved identity and compare timeline/media/content independently; do not change old build metadata merely to pass `verify`. Frozen-build exports do not include later UI edits. After UI changes export that actual saved project, or build a separately identified validated snapshot.

For native GUI export: prefer the observed File→Export menu if the main button does not act. Inspect output path, resolution/frame rate, and cloud backup (off for local work); export only, not Publish/Share. Qt popup screenshots can refer to a different transient window: re-observe the current target and do not continue guessed coordinates. Preserve both MOV and MP4 identities if remuxing; a container conversion is not an editing-quality improvement.

`candidate` is technically checked, not artistically accepted. Review stages picture/audio/captions/narrative/native_reopen require current hash-bound full-scope evidence. `reviewed_candidate` still never implies `human_accepted=true`. Keep audio unverified when no real listening/calibrated route is available, while continuing useful local editing within observed source ranges.
