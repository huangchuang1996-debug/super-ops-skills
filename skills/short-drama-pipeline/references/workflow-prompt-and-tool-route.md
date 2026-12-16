# Workflow Detail — Prompt Pack, Provider Route, Website Compiler, Tool Route, Final Render Check

Detail for `references/workflow.md`. Open when writing prompt packs, choosing/verifying a generation route, building the website/app compiler artifact, configuring model routes and credentials, using an external creative-agent platform, or verifying a final render.

## Prompt Pack Detail

Still-image blocks during photos, storyboard frames, character assets, scene assets, or prop assets are retryable. Retry with a compliant prompt preserving the approved story beat, character DNA, scene anchors, and asset purpose. Log the original problem, changed prompt/visual handling, retry count, output file, and QC result; explain the issue and change after the batch or shot is completed.

Model rejection is a QC event, not permission to drift style. Repair a rejected reference in the approved project style; do not switch only the rejected image or shot to 2.5D, anime, sketch, pencil, oil-painting, or another style while the rest stays realistic/live-action/CG. If the user approves a new style for cost, safety, or model acceptance, migrate the whole affected package: character sheets, expression sheets, scene packs, prop references, storyboard frames, prompts.

## Provider Route Capability

- Before choosing any generation route, verify current capability, cost, commercial terms, reference limits, duration limits, native-audio support, moderation limits, and output ownership. Do not hardcode tool claims.
- Seedance/Jimeng-style route: read `knowledge_compiled/seedance_rules.md`. If the host provides newer provider-specific source summaries, read the relevant sections and record them in the knowledge audit.
- Plain text-to-video or one random image-to-video pass is not the serious-series route when character and scene consistency matter. Prefer multi-reference, subject reference, all-purpose reference, or smart multi-frame when the tool/account supports it.
- Label every uploaded asset by role before writing the action: character reference, clothing reference, shoe/accessory reference, scene reference, prop reference, start frame, end frame, storyboard/action reference, authorized voice reference, or video-motion reference.
- Video reference: trim to a short segment, preferably 15 seconds or less, and state whether the model references action, camera, rhythm, or pose only.
- First/end frames must form a plausible physical transition: 5 seconds for small/natural changes, 10 seconds or intermediate frames for larger changes. Four short storyboard beats usually need about 10 seconds; 5 seconds is often too compressed for four distinct beats.
- Short/fast/low-control routes: separate the internal director layer (audience comprehension, action meaning, power-state logic, blocking, continuity) from the submitted execution prompt, compressed into visible, shootable instructions — opening frame relation, one core action chain, one primary camera movement, result state, no more than three critical guardrails. Do not submit abstract audience-intent sentences; convert to visible cues: gaze direction, body angle, low/high position, exposed prop location, gun angle, light reflection, physical contact, final posture.
- 5–6 second or otherwise constrained tests: do not combine three dense action phases, complex camera, long sound lists, many negative constraints, and narrative explanation. If camera is failing, the next retry is camera-first with reduced action detail.
- Iterate constrained-route prompts one variable at a time: composition, body action, camera movement, prop/result, then sound. Do not rewrite every layer in one retry.
- Finished action sequences: generate each storyboard panel or clip segment separately, then stitch in editing. Do not compress an entire multi-panel storyboard into one video generation call.
- Upscale/repair before video generation only when a suitable model/tool is available and selected; otherwise use the cropped single-panel reference directly after basic visual QC.

## Website/App Compiler

Treat this skill as a prompt compiler for production software, not a one-shot string generator.

- Every renderable shot outputs a structured compiler artifact: `prompt_human_readable_zh`, `prompt_canonical_en`, `provider_execution_prompt`, `negative_constraints`, `api_params`, `asset_bindings`, `qc_expectations`. A provider-specific alias such as `provider_execution_prompt` only when that provider is selected.
- Combat shots include the full Combat Pipeline artifact and validate against `schemas/combat_prompt_compiler_output.schema.json` or an equivalent app schema before generation (see `references/workflow-combat.md`).
- `api_params` carries provider-confirmed technical controls: model, route mode, duration, ratio/aspect_ratio, resolution, seed, generate_audio, return_last_frame, callback_url, watermark, camera_fixed, quality mode. Unconfirmed fields go in `unverified_provider_fields` and are not relied on.
- Prompt prose stays focused on visible content and motion; it is never the only place duration, ratio, resolution, seed, audio, return-last-frame, or watermark behavior is specified.
- `draft` mode for low-cost preview and A/B tests; `final` mode for higher-quality routes when available and approved.
- Route policy: ordinary draft shots may use the lowest-cost route passing asset and QC gates. Complex/final battle shots require enough reference, frame, duration, motion, and quality control. Escalate or switch routes after repeated failures from unclear space, invisible contact, VFX hiding action, false reaction, or prop drift.
- Production rendering goes through a backend Render Service, not direct browser/client calls. The service creates/retrieves/lists/cancels tasks, handles webhook or polling idempotently, archives expiring provider URLs into owned storage, records task metadata.
- Save for every generated clip: prompt hash, compiler version, skill version, model id, provider, seed, params, input asset ids, task id, status, usage tokens, retry count, storage keys, QC result.

## Tool Route and Credentials

Confirm the user's selected tools and models before choosing or using a route: image generation tool/model; video generation tool/model; audio or voice route/model, including whether every selected audio-capable video model has native dialogue/Foley enabled and foreground-only constraints set; editing/rendering route; resolution/cost mode; whether to use a project model-route config or only tools named in the chat.

A model-route config is optional and host-specific. Use the current project's documented config path when one exists; otherwise ask the user to confirm tools and models before generation. If the config exists with enabled defaults, present the selected route and ask for confirmation before generating assets or clips. If the user already named tools/models in the current request, restate those choices and confirm. Do not silently switch tools or models mid-project.

No image model is a built-in default. Use the best available user-approved image route for photos, still frames, starting frames, storyboard frames, character assets, scene assets, and prop assets. A deprecated video route does not automatically deprecate separate image-generation routes.

Never store raw API keys in project files, prompt packs, skills, or logs; use environment-variable names from the model route config. For all-project availability, prefer stable names chosen by the project:

- `SHORTDRAMA_IMAGE_PROVIDER`, `SHORTDRAMA_IMAGE_MODEL`, `SHORTDRAMA_IMAGE_BASE_URL`, `SHORTDRAMA_IMAGE_KEY`
- `SHORTDRAMA_VIDEO_PROVIDER`, `SHORTDRAMA_VIDEO_MODEL`, `SHORTDRAMA_VIDEO_BASE_URL`, `SHORTDRAMA_VIDEO_KEY`
- `SHORTDRAMA_AUDIO_PROVIDER`, `SHORTDRAMA_AUDIO_MODEL`, `SHORTDRAMA_AUDIO_BASE_URL`, `SHORTDRAMA_AUDIO_KEY`

Provider credentials live in the approved local secret store for the current host. Route labels describe capability, not brand preference: `image_asset_route`, `video_draft_route`, `video_final_route`, `audio_voice_route`, `editing_route`.

At project start, read the configured model route file for the current host when one exists, then check only whether the required credentials or manual-access route exist. Never print raw key values in chat, logs, project files, prompt packs, or release files. Do not ask the user to paste raw keys into chat unless there is no safer option; prefer environment variables, OS keychain, provider CLI auth, or another approved secret store.

Default principle: avoid text-to-video as the main workflow when consistency matters; prefer image-to-video, reference-to-video, multi-reference, character library, or subject library; do not default to any single provider or local workflow; if a shot needs multiple references, character plus scene references, prop references, first/end frames, video references, or audio references, choose a confirmed route with that capacity instead of forcing a weaker route.

## External Creative-Agent Route

小云雀 / xyq and similar creative-agent platforms are optional tool routes, not separate workflow authorities.

- Use only when the user explicitly selects the platform for the current run or the approved model-route config names it.
- Upload only assets that already passed the knowledge, asset, and QC gates.
- Submit the approved prompt package with exact reference-role labels. Do not let the platform rewrite, simplify, or bypass frame-phase, physical-logic, style, sound, and QC constraints unless the user approves a revised prompt.
- If the platform asks for intent confirmation, compare it against the approved prompt package before accepting.
- Poll/download results as needed, then run the same image/video/audio/final QC. A platform success status is not a pipeline QC pass.

## Final Render Verification

- Probe the release MP4 for resolution, duration, frame rate, video stream, audio stream.
- Extract or view sample frames from opening, middle, climax/action, caption-heavy moments, transitions, ending.
- Check blank frames, frozen tail padding, watermark/UI/text leftovers, face obstruction, caption drift, mobile unreadability, safe margins.
- Listen through scene boundaries and the ending: dialogue sync, foreground Foley, duplicate audio, abrupt cuts, music climax alignment, music fade/resolution.
- Captions follow actual rendered audio timing from TTS word boundaries, final audio transcription, or manual waveform review — not script-time estimates alone.
- Save the result in `07_qc_report.md` before presenting the release file as finished.
