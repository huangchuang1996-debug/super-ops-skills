# Prompt Rules

Still/video prompt specifications: delivery gates, direction, combat routing, assets/references, sound, templates. Detail files at the end.

## Prompt Delivery Gate

No generation-ready still or video prompts unless the stage has a passing `knowledge_gate` and a passing or non-applicable `asset_gate`.

- Character-asset prompts must produce the full pack per core character: four-view, expression, marker/detail, close-up references. Scene-asset prompts must produce the full pack per core scene: 720-degree/multi-angle references, key camera positions, state variations, prop close-ups.
- Shot prompts must bind references by role and include start/end-frame logic, continuity state, physical-logic check, a frame phase plan separating starting, storyboard/reference, and ending frames by causal phase, and a sound layer when the route supports native dialogue/Foley.
- Compliance-check failure sets `allowed_output` to `blocked_report_only`; do not send the prompt to a model or present it as ready.
- Use `knowledge_compiled/prompt_rules.md` plus relevant compiled cache before raw teaching material; search raw/external only on cache miss, conflict, new material, user-requested relearning, or missing coverage.
- In `prompt_test_mode=true`, prompts are `draft_only_prompt_test`, never generation-ready or production deliverables until normal gates pass.

## Professional Production Gate

Never write generation-ready prompts from script and storyboard alone. Prompts inherit these episode artifacts: `series_engine`, `director_treatment`, `reference_board`, `theme_and_mise_en_scene`, `prop_and_evidence_ledger`, `coverage_plan`, `blocking_plan`, `performance_direction`, `lens_camera_language`, `cinematography_bible`, `light_color_script`, `production_design_texture`, `editing_rhythm_map`, `sound_director_layer`, `previs_animatic_plan`, `audience_comprehension_map`. Any required artifact missing on a serious run labels the package `not_professional_ready`; create it before prompt writing. Full field lists: `prompt-rules-production-gates.md` (same directory).

Check before prompt writing:

- **Narrative/audience clarity.** The shot serves the `viewing_promise` and episode payoff; secret/clue/evidence/prop matches `secret_evidence_payoff_ledger` and `03C_prop_and_evidence_ledger.md`; blocking, light, prop use, and composition express the `theme_and_mise_en_scene` rule; performance has a playable tactic and beat change when the character tries to win, hide, test, expose, seduce, threaten, protect, or escape; the shot has a clear information delta and viewer question from `04I_audience_comprehension_map.md`; it reads on silent autoplay via action, expression, prop close-up, staging, or post text/caption plan. Beauty that removes proof clarity, reverses prop state, breaks audience knowledge, hides the payoff object, or is unreadable without audio is not generation-ready.
- **Cinematography bible.** Create/inherit `04G_cinematography_bible.md` (aspect/framing, lens package, focal-length, camera-support, camera-height-power, depth-of-field, exposure/contrast-texture, movement-restriction, shot-family-continuity rules) instead of one-off lens phrases. "Cinematic lens", "slow push-in", "shallow depth of field", or "handheld" without this system is not professional-ready.
- **Previs/animatic.** Create/inherit `04H_previs_animatic_plan.md`, the rough-cut check before paying for generation (timeline, dialogue-picture fit, action continuity, edit rhythm, music/Foley cues, missing inserts, generation risk, decision). Dialogue too long for the picture, an action phase that cannot cut cleanly, abrupt music/Foley stop, or a high-risk shot without backup insert means do not generate; revise storyboard, timing, or structure first.

## Direction Gate (every shot, every genre)

Never fill `shot size`, `composition`, `camera movement`, or `screen time` mechanically. Define `dramatic_function`, `viewer_attention` (first/second/last), `camera_motivation`, `movement_design`, `transition_design`, `lighting_design`, `depth_design`, `rhythm` — plus `visual_intent`, `scale_class`, `composition_hierarchy`, `reveal_path`, `environment_response` for epic/fantasy/xianxia/Eastern/VFX shots. "Medium shot, character speaks, camera slowly pushes in" with no feeling/information change fails; so does a spectacle prompt where characters only stand left/right, pose, release energy, and collide center. High-impact VFX runs scale reveal, build-up, trajectory through depth, impact, aftermath, with negatives such as `no flat stage-like two-person duel, no static equal left-right composition, no simple beam collision, no medium-shot pose-only spell casting, no empty background, no ordinary standing face-off`. Vocabularies, genre examples (power reversal, suspense, romance, humiliation, comedy, luxury entrance), and Eastern-scale/colossal-form example language: `prompt-rules-production-gates.md` (same directory).

## Combat Routing

All combat (hand-to-hand, weapon, spell, supernatural, monster, chase, ambush, impact) needs dynamics, not labels. Use the Combat Pipeline before ordinary prompt writing: produce `combat_prompt_compiler_output.json` or equivalent validated against `schemas/combat_prompt_compiler_output.schema.json`, never "fight idea" to prose. Define `pressure`/`tension` as camera/composition/timing effects, plus `speed` cue, `power` transfer, `impact`, `resistance`, `aftermath`; structure wind-up/threat, acceleration/tension release, contact/clash/near-miss, recoil/environment/tactical change, reaction/next danger. Missing any element is not generation-ready.

Premium tiers add an artifact first: anime/donghua/xianxia/stylized fights create/inherit `04E_anime_battle_direction.md` (timing, key poses, combat style, combo chain, FX bible, editing grammar, space/meaning/continuity maps, layered plan); top-tier 3D 国漫/CG also `04F_3d_donghua_action_layout.md` (layout, trajectories, mechanics, contact/IK, FX-light compositing, asset states, readability QC). `fight_final` (final-level, key-contact, hero, complex supernatural, premium-expectation) is a compiler artifact separating `director_layer`, `action_graph_layer`, `execution_layer`, one primary camera behavior, auto-split above one tactical objective, two visible contacts, one major camera behavior, or one major VFX shift. If a model cannot carry all layers, split into layout/key-pose stills, short clips, impact inserts, reactions, FX plates; never hide unreadable action behind blur, shake, bright FX, or fast cutting, or compress combo + camera + pose + FX + dialogue + destruction into one short prompt.

A continuous combo (repeated slashes, rapid punches, chained parries, flurry) is one beat when objective, route, camera, and result stay unified; split only on target/location/tactic/power/prop/camera change. Prove the start state inherits from the previous shot and the end state can cause the next; behind/side relations persist absent a visible turn, cutaway, reset, or match-on-action transition. Fictional choreography only: no real fighting instruction, injury detail, gore, harm guidance, or direct IP/character/shot/line/style imitation — use original type language (`3d_guoman_cinematic`, `2d_ink_anime_high_impact`, `live_action_blockbuster_fight`). Full definitions, structures, `fight_final` fields, repair order: `prompt-rules-combat.md` (same directory).

## Still Image Prompt

Formula: `style + subject + character appearance/clothes/action + scene/background + shot/composition + light + quality`

Negative: `low resolution, deformed body, bad fingers, face collapse, wrong proportion, dirty background, text, watermark, subtitles, irrelevant modern elements, copyrighted character, celebrity likeness`

- Before submitting, run the compliance check against character DNA, scene anchors, reference binding, style consistency, physical logic, QC blockers (re-opening database/skill rules); revise on any failure. Repeat DNA, not just the name; scene details match the scene bible; no unscripted props/events; no subtitles, text, UI, watermark.
- Blocked/unusable still: retry with safer/compliant wording preserving story causality, DNA, scene anchors, prop facts, purpose label; record failed wording/problem, change, retry count, output file, QC result, and afterwards explain what went wrong and what changed.

Frame phases (plan before shot stills): starting, storyboard/reference, and ending prompts are separate unless intentionally static — pre-action setup (glass in hand, fingers loosening), representative middle (glass mid-fall, direction clear, hand above, target below), result/aftermath (shards, spilled liquid, reaction). Never use a mid-action frame as the video start or an ending frame as the start of its cause; large start-to-end gaps get intermediate frames or a split. A storyboard grid is for planning/review/selection only: never upload the whole grid for one generation — crop the panel or make a dedicated single-panel reference, generate panels/clips separately, stitch in editing. No upscale/repair route configured means do not block on upscale; use the cropped panel after basic QC.

Assets:

- Characters: four-view, expression, marker, close-up references. Six-view is an upgrade when supported, never below four-view; three-view + large face close-up is supplemental only, not a replacement without explicit user downgrade approval. Four-view: same character/outfit/hair/proportion, front/left/right/back. Expression: same character/outfit/hair, 6-8 expressions, face consistency. Base images front-standing, clean neutral/white background, no UI/text/unrelated props; action/story frames keep DNA but drop inapplicable constraints (white background, front view, standing, arms lowered). Side/back/detail/expression references only when the shot needs them; extras can reduce consistency.
- Scenes: 720-degree/multi-angle references before moving-camera shots; fixed anchors entrance, table, screen, windows/walls, floor material, light sources; state variations (before conflict, reversal, aftermath) generated separately.
- Props: repeated props get an independent image plus a character-bound reference fixing scale, grip, wearing position, or use state — never text size ("5cm", "small cup") alone. Base character references stay clean; story props enter via shot-bound references.

Reference binding: map every asset by order and purpose before action text (image 1 character A, image 2 character B, image 3 scene, image 4 prop; inline: `@image1 is character A`, `@video1 is action/camera reference only`, `@audio1 is authorized voice reference only`), same names throughout, never renamed mid-prompt. State each image's role (start/end/character/scene/prop/expression/storyboard reference) and action phase (pre-action, middle, result/aftermath, reference type). One main scene reference per video prompt; location change means split. Video references are trimmed short, preferably ≤15s, stating what to reference (action, camera, rhythm, pose, composition).

Motion and beats:

- Legal/user-authorized motion references only; no copyrighted film/TV/game/influencer/celebrity/music-video footage commercially without owned/cleared rights. Prefer a short motion reference for professional action/fight/dance/VFX/camera/impact shots; otherwise write an exact beat-timing motion plan first.
- Control layers by purpose: character = identity/costume, scene = space/light, prop = scale/handling, start/end frames = physical state, video reference = motion/camera rhythm, pose path, impact timing only, audio = authorized voice only. Decide route priority first; if it cannot combine first/end frames with a video reference or enough references, state the sacrificed layer and why.
- Density: 5s carries 2-3 beats, 8-10s 4-6; more needs longer duration, intermediates, or splitting. Each beat: wind-up/threat, acceleration/pressure, contact/near-miss/result, recovery/recoil/environment, carry-forward. Fight/action beats add meaning and opponent response (tactic, counter-pressure, viewer delta, power change, start/end facing and spatial relation); isolated action without reaction is not ready unless an intentional insert/aftermath. VFX attacks define source, charge-up, release, path, impact, environment response, sound cue, aftermath — never "epic attack" alone. Minimum-duration routes (e.g. ≥4s local) design one primary action and trim the best 1-3s in editing for shorter inserts.
- Preflight before expensive generation: roles, phases, timing density, physical transition, consistency, style, sound, QC blockers; failure means revise first. Negatives stay precise and subordinate, never removing needed motion/impact/expression/environment response.

Constrained-route compression: keep `director_layer` (meaning, comprehension, power logic, blocking, continuity) separate from `provider_execution_prompt` (visible, shootable only): opening frame relation, one core action chain, one primary camera movement, result state, ≤3 guardrails. Convert abstraction to visible evidence ("viewer understands her tactic" → gaze, posture, low body path, exposed object, enemy gun angle; "enemy loses tracking" → barrel close but cannot tilt low enough; "prop means counterattack" → hand grips it, its light/shape changes the frame). On 5-6s/low-control routes do not stack ≥3 dense phases + complex camera + sound + prop logic + negatives + audience intent; camera-test prompts put camera first and reduce action detail; text/one-image routes prefer a short prompt plus strong start frame. On failure change one variable per retry: composition, body action, camera, prop/result, sound.

Style under rejection: lock style at the style bible before assets. Repair/regenerate rejected references in the approved style unless the user approves a full migration; never convert one blocked realistic/CG reference to 2.5D/anime/pencil/sketch/oil while the rest stays. Identity-risk rejections (real person, celebrity, face imitation) are never bypassed by style conversion — redesign as an original fictional character in the approved style from the character bible/asset stage. Approved full migration regenerates character sheets, expression sheets, scene packs, prop references, storyboard frames, and prompt pack before video continues.

Physical logic: one still = one physical moment, not a grid, multiple beats, or cause + result. Split hand/prop actions into approach, contact/grip, release/impact, aftermath, reaction; generate start/end from the exact needed state. Story-critical visible hands specify left/right, contact point, object position, finger visibility, action; otherwise use sleeve/edge occlusion, over-shoulder, object close-up, reaction, silhouette, or crop. Bad hands, wrong grip, impossible contact, fused/floating objects, reversed left/right, or penetration never pass downstream — retry, redraw, repair, crop, or redesign the angle; complex actions prefer short shots (setup, motion, impact, result, reaction). For continuity, extract a clean stable frame from the previous clip as the next start unless it contains a physical/identity error.

## Video Prompt

Formula: `who + where + doing what + how moving + expression change + camera movement + dialogue/open-mouth state + diegetic sound + Foley cues + continuity state`

Before writing, read compiled cache and stage references and update `00_knowledge_read_audit.md` (files opened, artifacts reused, rules applied); raw `rg` only on cache miss/conflict/new material/relearning/missing coverage; never from chat memory alone. Before sending to a model, compliance-check style, continuity, binding, sound taxonomy, start/end logic, route constraints, QC blockers.

- No pronoun-only references, hallucinated plot, subtitles, UI, watermarks, BGM. One shot = one performable action/emotion turn (combo exception above); too dense means split. Constrained routes get the compressed execution prompt, not the director layer.
- First/end prompts describe camera movement and visible change; short durations only for small/natural transitions, longer/intermediates/splits for large background/environment/angle/pose/styling change. Never force incompatible transitions (outdoor-to-indoor, day-to-night, radical pose/clothing) without an intermediate chain.
- Multi-beat prompts write `shot size + camera movement + screen content` per beat; four beats usually need longer duration, intermediates, or separate clips.

## Sound

- **Voice:** named character, exact English line, emotion, pacing, open-mouth/lip-sync state. Final dialogue/dubbing requires line, speaker, language, emotion, open-mouth state in the prompt; closed-mouth shots do not sync in post.
- **Foreground Foley:** visible/story-focused sources only (glass breaking, cup impact, forced door, pen rolling/spinning, paper, chair scrape, footsteps, cloth/fabric friction, breath, door click, phone vibrating on table, hand hitting table), diegetic, source-clear, action-synced with timing (glass shatters on marble at 0.2s, pen rolls across table at 1.4s, forced door bursts at 0.5s). Visible physical action always gets matching sound in prompt and edit plan.
- **Deliberate silence:** reveals, humiliation, power reversal.
- **Post music:** BGM, hits, risers, transitions, broad atmosphere are editing additions unless a route explicitly tests native music.
- **Forbidden background bed:** banquet chatter, crowd murmur, indistinct party conversation, restaurant ambience, room tone, wind/air hum, generic atmosphere, soundtrack beds, songs, lyrics, generated BGM — abrupt cuts, worse editing. Many people on screen never means asking for their conversation; write `No background ambience, no room tone, no crowd chatter, no indistinct party conversation, no music`.

Confirmed native dialogue/Foley route: enable native audio/effects on every audio-capable model unless the user disables it; never write "Audio is disabled"/"No Native Audio". Each prompt generates the approved dialogue (speaker, exact line, language, emotion, timing, open-mouth/lip-sync) plus foreground Foley only, with a per-shot sound layer (voice tone, line timing, visible Foley, impacts, cloth, silence); never background ambience, room tone, crowd/party conversation, music/BGM/songs/lyrics/beds, subtitles, readable UI, logos, watermarks. Unusable native audio is marked failed/reference-only in the log and regenerated or replaced with post TTS/Foley — never duplicate generated + post voice. No local/hosted workflow is the default native route; text/one-image routes serve only approved text-only, single-reference, or emergency supplement shots.

## Templates

**6s:** shot information; still prompt; video prompt `0-2s`/`2-4s`/`4-6s`; ending state. Audio block per prompt: voice (speaker, language, emotion, volume, pacing, mouth sync), timed Foley, foreground-only sentence above, silence before reveals/after impacts, post-fallback sounds.

**10s:** compact conflict — `0-3s` open, `3-7s` progress, `7-10s` result/reversal; 3-4 shots if necessary.

**15s group:** unified style, quality, era, scene, light, aspect ratio, no text/subtitles/watermark; each shot: character state, position, action, expression, dialogue, camera, continuity, sound layer.

## Detail Files

- `~/workspace/custom-skills/short-drama-pipeline/references/prompt-rules-production-gates.md` — field lists for the 16 episode artifacts, narrative/audience check, cinematography bible, previs/animatic, cinematic-intent pass with Eastern-scale/colossal-form examples, direction vocabulary, genre examples. Open with `muse.read` when building/inheriting artifacts or directing a shot.
- `~/workspace/custom-skills/short-drama-pipeline/references/prompt-rules-combat.md` — pressure/tension/speed/power/impact/resistance/aftermath definitions and structure, anime battle (`04E`), 3D donghua (`04F`), `fight_final` layers/fields/split rule/repair order. Open with `muse.read` before writing any fight prompt.
