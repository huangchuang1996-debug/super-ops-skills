# Installed Doubao desktop route

Verified installation: `/Applications/Doubao.app`. The display-name lookup `豆包` failed in the observed environment; the full path worked. The visible app is `豆包 企业版`, standard plan / Feishu personal edition, in `工作任务 Auto` mode. Do not generalize its capabilities to every Doubao product or account.

## Native interaction

Use `cua_repl` native app control. The app did not expose its chat controls in the accessibility tree. Fresh screenshots and observed coordinates were required for chat and attachment interactions; macOS file dialogs remained accessible by element IDs.

The first app screenshot can be a minimized/animated thumbnail. Inspect the known task window, restore it through native window controls and verify a full screenshot. In the observed clean chat window, clicking the standard-window element activated and exposed the full UI after Raise alone did not. Do not use that as a blind click on a credential, consent or other unknown modal.

Open a new work task for the job. Use its plus menu → `上传文件或图片`. For the native file picker, open Go to Folder, inspect the path text-field ID, set the explicit absolute file path and read back the chosen filename. Check the attachment's ready state (`Video · size`), not only file-picker navigation or an upload-progress chip. Paste the prompt into the observed input area and submit; inspect the actual output.

## Actual calibration and limits

A 4-second H.264/AAC construction sample uploaded and returned source-matching observations: red-hard-hat overhead work, a bald man lowering an arm, a man looking at a phone then upward, and a continuous lightly handheld shot. The actual route probed metadata, extracted frames every 0.5 seconds, inspected images and called ASR.

The app explicitly said it had no tool to directly hear/classify environmental sound or music. Keep that limitation visible. ASR provides a speech-recognition result, not a full music or sound-design review. A sample with no ASR segments cannot calibrate transcription accuracy.

For full material selection, supply explicit source IDs and source-relative timecodes. Small jobs can use separate files; a labeled continuous reel from `scripts/build_review_reel.py` reduces repetitive uploads while retaining a time map and complete source coverage. Use its actual recorded durations, not rounded assumed boundaries. Request source-relative useful and discarded ranges, a reason for each selection and comparison of duplicate angles. Cross-check questionable selected intervals in the original-resolution footage.

Ask for coarse whole-timeline coverage first, then denser inspection of proposed cuts or ambiguous motion. A single very large contact sheet may hide detail; do not accept precise timing or small-action judgments without targeted inspection. The method is frame-based visual analysis plus ASR, not verified real-time playback or direct sound listening.

## Structured handoff

After reading the substantive result, ask the app to provide a downloadable JSON artifact when its code/file tools can do so. Useful fields are `coverage`, `keep`, `discard`, `sequence`, and `audio_limitations`; ranges use `source_id`, `in_seconds`, `out_seconds`, `content`, `reason`, and `confidence`. Validate source IDs and durations locally before compiling a Jianying timeline. Keep user acceptance, final visual QA and audio-semantic QA separate.
