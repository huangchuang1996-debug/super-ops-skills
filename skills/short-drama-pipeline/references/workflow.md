# Workflow

Before each production stage, read the relevant compiled knowledge cache and skill reference for that stage, then update `00_knowledge_read_audit.md`. Do not proceed from chat memory alone.

Every stage output must be constrained by local source-backed rules. Use `knowledge_compiled/` first. Run raw teaching-database lookup with `rg` only when the compiled cache misses, conflicts, new teaching material exists, the user requests relearning, or the needed rule is not covered. If both cache evidence and required raw-source evidence are missing, the stage output is invalid and must not be produced.

Every stage passes a two-pass knowledge gate:

1. Stage-start read: before planning or writing, read the relevant compiled cache and skill references; search raw teaching material only on cache miss/conflict/new material/user-requested relearning.
2. Pre-output compliance check: immediately before outputting the artifact or calling any image/video/audio/editing tool, compare the current artifact, prompt, or generation call against the loaded cache rules, stage-cache artifacts, asset gates, and QC blockers.

If the pre-output check is missing or fails, revise the artifact/prompt first, repeat the check, and do not generate or deliver until it passes.

## 0. Delivery Gates

Every stage exposes three gates before its output is treated as usable:

- `knowledge_gate`: pass only when `00_knowledge_read_audit.md` records the stage-start cache read, opened local reference files, source-backed rules, stage-cache reuse decision if applicable, and `pre_output_compliance_check`. If cache miss or conflict required raw search, it also records `rg` search terms and opened teaching files.
- `asset_gate`: character stages pass only after every core character has four-view, expression, marker/detail, and close-up references; scene stages only after every core scene has 720-degree/multi-angle references, camera positions, state variations, and prop close-ups.
- `qc_gate`: pass only after the current artifact or generated output has been inspected against `references/qc-gates.md`.

No audit entry means no artifact. No asset gate means no serious video generation. No QC pass means no delivery.

If any gate is missing, failed, or unverified, set `allowed_output` to `blocked_report_only`. The only valid output is a blocker report naming the missing reads, missing assets, failed QC rule, and retry route. Do not present failed images, failed clips, or uninspected clips as results.

When a project package exists, run the local gate validator configured for the current host before user-facing delivery, when one exists. If no executable validator is configured, record `executable_gate: N/A` and rely on the documented gate evidence. Validator failure means stay in the current or nearest upstream stage until the missing reads, assets, or QC fixes are completed.

## 1. Idea Intake

Capture: original idea, target audience, target platform, duration, visual style, commercial target, forbidden zones.

Gate: the idea must have conflict, protagonist goal, and reversal potential.

## 2. Audience Route

Female-frequency: emotional value, relationship pull, male-lead aesthetic; eye contact, hesitation, hand contact, breath, fabric, wind, light, slow motion.

Male-frequency: 爽点, 打脸, 逆袭, power reversal, visible result, faster rhythm and harder impact.

Common: first 3 seconds need a hook, every episode needs conflict progression, ending needs reversal or next-episode hook.

## 3. Story Bible and Series Engine

Story bible must include: world and era, protagonist goal, core conflict, character relationships, episode outline, hooks and reversals, and the series engine handoff (repeatable viewing promise, long-arc desire, per-episode payoff mechanism, pressure escalation route, secret/evidence/payoff ledger, episode-cluster reversal plan).

If adapting text, do not add plot or change causality. Convert inner emotion into visible behavior.

For a repeatable series, create `01C_series_engine.md` before serious episode scripting. A single cliffhanger is not the whole engine; it must define desire, pressure, payoff, and information control, and generate new pressure without fresh random twists breaking causality. Missing engine = professional series packaging marked `series_engine_not_ready`. Fields and rules: `references/workflow-professional-layer.md`.

## 4. Professional Production Layer

Every serious episode creates these planning artifacts before storyboard or prompt generation: `series_engine`, `director_treatment`, `reference_board` (2–3 directions, what to borrow/not copy; no copyrighted characters, faces, music, or exact protected frames as commercial content), `theme_and_mise_en_scene` (`01D_theme_and_mise_en_scene.md`), `coverage_plan`, `blocking_plan`, `performance_direction`, `lens_camera_language`, `light_color_script`, `production_design_texture`, `prop_and_evidence_ledger` (`03C_prop_and_evidence_ledger.md` when repeated props/proof/clues trigger reversals), `editing_rhythm_map`, `sound_director_layer`, `cinematography_bible` (`04G_cinematography_bible.md`), `previs_animatic_plan` (`04H_previs_animatic_plan.md`), `audience_comprehension_map` (`04I_audience_comprehension_map.md`).

Absent artifacts = `not_professional_ready`; do not produce generation-ready prompts. For professional-level output, do not write generation-ready prompt packs before `04G` and `04H` exist and pass the delivery validator. Theme must change blocking, light, props, and composition — it is not a slogan, and the same neutral mise-en-scène does not serve romance, humiliation, suspense, grief, revenge, and power entrance (`theme_mise_en_scene_not_ready` if missing). A reversal must not depend on a prop the audience never clearly saw, and readable documents/phone UI/evidence text belong in post, not in model generation. Field-level requirements for all of these: `references/workflow-professional-layer.md`.

## 5. Script Package

Every episode needs: 0–3s hook, conflict progression, visible action, dialogue that carries relation or information, ending hook. Do not replace key conflict with narration.

## 6. Character Bible

Each core character needs: age, face and features, hair, body proportion, fixed outfit, marker, default expression, relationship role, audience aesthetic check. Use original characters only for commercial work.

Character asset pack, required before serious video generation:

- four-view sheet: front, left, right, back, same clothes, same hair, same body proportion
- expression sheet: neutral, restrained, angry, contempt, shocked, cold smile, hesitant/panicked as needed
- marker detail sheet: watch, cufflinks, earrings, brooch, pen, folder, or other identity anchors
- close-up reference: clear face and upper body for reaction shots

## 7. Scene Bible

Scene formula: `style + scene subject + time/weather + emotional atmosphere + details + camera/light`

The scene must be recognizable, spatially usable, and ready for reverse angles or state variations. Spatial asset pack, required before serious camera movement:

- 720-degree/multi-angle references: front, back, left, right, front-left, front-right, back-left, back-right
- key camera positions: entrance, screen, table, protagonist position, antagonist position, guest area
- state variations: before conflict, reversal moment, aftermath
- prop close-ups: papers, pen, phone, glass, screen blank, bags, weapons only if allowed

A single mood image cannot replace a spatial pack when reverse shots or moving cameras matter.

## 8. Storyboard

One shot equals one performable segment, with professional direction, frame phase plan, and lens/camera/light/color/sound/editing intent. Split dialogue, action, reaction, prop changes, and emotional turns; add establishing shots for time/place changes; avoid static reverse-shot overuse. Every shot names its coverage role and carries a direction pass (dramatic function, viewer attention, camera motivation, movement, transition, lighting, depth, rhythm) — no generic filler such as "medium shot, slow push-in, cinematic lighting" without a dramatic function. Camera movement and transitions are motivated/designed, not defaulted. Combat shots show pressure, contact or near-miss, recoil/environment response, and result — never "fight fiercely" or "powers collide" as complete design; a readable combo with one objective, route, camera design, and result stays one beat.

Before generating any starting, storyboard/reference, or ending frame, write a frame phase plan: starting frame is pre-action setup, storyboard frame is middle action/composition, ending frame is result/aftermath, and none substitutes for another in a cause-and-effect action. Sound fields separate dialogue, visible-source foreground Foley, deliberate silence, post music, and forbidden background bed (no chatter, crowd murmur, room tone, generic ambience, or music in generated clips).

Full field list, rules, frame phase definitions, and single/multi-shot, storyboard-sheet, crop, and arrow-guide routes: `references/workflow-storyboard.md`.

Combat requests additionally require the fight director layer and combat prompt compiler before prompt writing; top-tier anime battles require `04E_anime_battle_direction.md`, top-tier 3D 国漫 battles also `04F_3d_donghua_action_layout.md`, and `fight_final` shots must pass the combat QC scores (any score below 4 blocks render). Detail: `references/workflow-combat.md`.

## 9. Prompt Pack

Generate still prompts before video prompts; the still image sets the quality ceiling and reference consistency. Write the frame phase plan first, then separate, non-interchangeable prompts for starting frame (pre-action setup), storyboard/reference frame (middle action or composition), and ending frame (result/aftermath), each stating its image purpose and action phase before the visual description.

Label every generated image before use: starting frame, ending frame, character reference, expression reference, scene spatial reference, prop reference, or storyboard reference. Never use an ending frame as a starting frame for a process action; if only an ending frame exists, the video prompt may ask only for subtle settling or atmosphere, not the full cause-and-effect action.

Use 6s, 10s, or 15s group templates based on action density and tool capability. Prompt packs include an explicit foreground-only audio block when the selected video route supports native dialogue/Foley or generated sound effects: approved character dialogue and visible/source-clear Foley are allowed; banquet-hall background conversations, crowd murmur, room tone, generic ambience, and music are forbidden and written as `none`.

Model rejection is a QC event, not permission to drift style (see §11). Still-image blocks are retryable with a compliant prompt and a logged retry. Anime/3D battle prompt packs inherit `04E`/`04F` (see `references/workflow-combat.md`). Provider capability checks, reference labeling, low-control prompt compression, and the website/app compiler artifact: `references/workflow-prompt-and-tool-route.md`.

## 10. Tool Route

Do not hardcode tool claims. Verify current model ability, price, commercial terms, platform specs, and account limits, and confirm the user's selected image, video, audio/voice (including native dialogue/Foley enabled with foreground-only constraints on every audio-capable video model), and editing/rendering routes, resolution/cost mode, and whether to use a project model-route config or only tools named in the chat. A model-route config is optional and host-specific; present its enabled defaults and ask for confirmation before generating, restate user-named tools and confirm, and never silently switch tools or models mid-project. No image model is a built-in default, and a deprecated video route does not deprecate separate image routes.

Never store raw API keys in project files, prompt packs, skills, or logs, and never print them; credentials live in the approved local secret store and are referenced by environment-variable names. Default principle: avoid text-to-video as the main workflow when consistency matters; prefer image-to-video, reference-to-video, multi-reference, character library, or subject library; default to no single provider or local workflow; choose a confirmed route with the reference capacity the shot needs instead of forcing a weaker route. External creative-agent platforms (小云雀/xyq and similar) are optional tool routes, not workflow authorities, used only when the user or approved config selects them, with gate-passed assets and the approved prompt package unrewritten. Credential variable names, route labels, and external-platform rules: `references/workflow-prompt-and-tool-route.md`.

## 11. QC and Release

Run QC before release; generate the release package only after blockers are resolved. Only video generation blocks require stopping immediately and returning to the nearest upstream stage. Still-image QC failures are regenerated and logged unless they involve real-person/celebrity/IP identity risk or require a user-approved story, character, or scene change. Style drift created to bypass a rejection is a blocker, resolved by same-style repair, original-fictional-character redesign for identity-risk issues, or a user-approved full style migration with regenerated references.

Verify the final render (probe, sample frames, audio, captions from actual rendered timing) and save `07_qc_report.md` before presenting the release file as finished; checklist in `references/workflow-prompt-and-tool-route.md`.

Release package: titles, descriptions, tags, cover copy, pinned comments, A/B testing plan, compliance notes.

## Default Workflow

Run the stages in this order; the section named for each stage carries its requirements.

1. Idea intake (§1)
2. Audience route (§2)
3. Story bible and series engine `01C` (§3)
4. Director treatment, reference board, theme/mise-en-scène `01D` (§4)
5. Episode script (§5)
6. Character bible and asset packs (§6)
7. Scene bible and spatial packs (§7)
8. Prop/evidence ledger `03C`, coverage/blocking/performance plans, cinematography bible `04G` (§4)
9. Storyboard (§8), with anime battle `04E` / 3D donghua layout `04F` and the combat compiler when applicable
10. Previs/animatic plan `04H` and audience comprehension map `04I` (§4), before prompt writing
11. Prompt pack (§9)
12. Tool route (§10)
13. Generation log: inputs, assets, tools, results, failures, retry actions.
14. Edit, color, and sound bible: dialogue, performance timing, visible-source foreground Foley, deliberate silence, post-production music, color curve, rhythm map, transitions, explicit background-sound exclusions.
15. QC and release pack (§11)
16. Postmortem: retention, completion, comments, conversion, next iteration.

## Detail Files

- `~/workspace/custom-skills/short-drama-pipeline/references/workflow-professional-layer.md` — field-level requirements for the series engine (`01C`), professional production artifacts, theme/mise-en-scène (`01D`), prop/evidence ledger (`03C`), cinematography bible (`04G`), previs/animatic (`04H`), and audience comprehension map (`04I`). Open with `muse.read` when planning a serious/professional episode or creating any of those artifacts.
- `~/workspace/custom-skills/short-drama-pipeline/references/workflow-storyboard.md` — storyboard field list and rules, frame phase definitions and plan fields, and single/multi-shot, storyboard-sheet, crop, and arrow-guide routes. Open with `muse.read` when writing a storyboard or planning starting/storyboard/ending frames.
- `~/workspace/custom-skills/short-drama-pipeline/references/workflow-combat.md` — anime battle direction (`04E`), 3D donghua action layout (`04F`), fight-final mode, fight director layer, combat prompt compiler, provider route strategy, and combat QC scoring. Open with `muse.read` for any combat request before prompt writing.
- `~/workspace/custom-skills/short-drama-pipeline/references/workflow-prompt-and-tool-route.md` — still-image retry and style-drift rules, provider capability verification and reference labeling, low-control prompt compression, website/app compiler artifact and Render Service, tool-route confirmation, credential variable names and secret handling, external creative-agent platforms, and the final render verification checklist. Open with `muse.read` when writing prompt packs, choosing a generation route, or verifying a release.
