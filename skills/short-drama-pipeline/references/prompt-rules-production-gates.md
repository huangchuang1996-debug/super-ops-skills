# Prompt Rules — Production Gates (detail)

Detail for `prompt-rules.md`: the full field lists behind the professional, narrative, cinematography, previs, cinematic-intent, and professional-direction gates, plus genre direction examples. Open when building or inheriting the episode artifacts, or when a shot's direction needs the full vocabulary.

## Episode artifacts prompts must inherit

Do not write generation-ready prompts from script and storyboard alone. For professional-level video, prompts inherit constraints from:

- `series_engine`: viewing promise, long-arc desire, per-episode payoff mechanism, pressure escalation, secret/evidence/payoff ledger, cluster reversal plan, audience knowledge state.
- `director_treatment`: overall visual promise, emotional curve, camera grammar, rhythm, color/light route, sound route.
- `reference_board`: selected reference directions and explicit non-copy rules.
- `theme_and_mise_en_scene`: theme statement, visual motifs, power-space grammar, psychology-to-space/light conversion, composition motif/reversal, forbidden cheap emotion shortcuts.
- `prop_and_evidence_ledger`: proof objects, repeated props, ownership/handler, first appearance, payoff shot, physical state changes, closeups, text/post plan, continuity risks.
- `coverage_plan`: master, clean singles, over-shoulders, reactions, inserts, proof/object shots, transitions, atmosphere, safety shots.
- `blocking_plan`: actor movement paths, power positions, distance changes, eye-lines, occlusion, prop handoff.
- `performance_direction`: subtext, line intention, pause, breath, gaze, micro-expression, restraint/explosion point, reaction timing, scene objective, obstacle, tactic, beat changes, playable action verbs, emotional temperature, reaction priority.
- `lens_camera_language`: camera height, distance, lens feeling, compression, handheld/stabilized/tracking/drone feeling, depth of field.
- `cinematography_bible`: see below.
- `light_color_script`: color arc, light source logic, contrast, warm/cold shift, shadow, rim/back light, reveal darkness.
- `production_design_texture`: costume, makeup, hair, material, wear, class/status symbols, prop symbolism, set dressing.
- `editing_rhythm_map`: cut rhythm, hold points, reaction duration, proof insert timing, transition logic, silence beats, ending hook cut.
- `sound_director_layer`: voice performance, Foley priority, silence, music entry/exit, riser/hit points, sound bridges, foreground-only native-audio rules.
- `previs_animatic_plan`: see below.
- `audience_comprehension_map`: every-3-second viewer knowledge, shot information delta, viewer question track, clue/emotion split, misdirection clarity, silent-watch readability, reversal setup/payoff.

## Narrative engine and audience clarity check

Before prompt writing, check:

- The shot serves the `viewing_promise` and current episode payoff mechanism.
- Any secret, clue, evidence, or prop matches the `secret_evidence_payoff_ledger` and `03C_prop_and_evidence_ledger.md`.
- Blocking, light, prop use, and composition express the current `theme_and_mise_en_scene` rule.
- The performance note contains a playable tactic and beat change when the character is actively trying to win, hide, test, expose, seduce, threaten, protect, or escape.
- The shot has a clear information delta and viewer question from `04I_audience_comprehension_map.md`.
- The shot remains understandable on silent autoplay through action, expression, prop close-up, staging, or post-production text/caption plan.

## Cinematography bible (`04G_cinematography_bible.md`)

Create or inherit before professional prompt writing; do not rely on one-off lens phrases inside individual prompts. The prompt pack must obey:

- `aspect_ratio_and_framing`: target frame, safe area, headroom, negative space, mobile readability.
- `lens_package`: which lens families exist in this episode and what each is for.
- `focal_length_rules`: how lens feeling changes by character status, power state, intimacy, scale, or story beat.
- `camera_support_rules`: when to use locked-off, handheld, stabilized, tracking, crane/drone-like, orbit, push/pull, or whip-pan, and when each is forbidden.
- `camera_height_power_rules`: how eye level, low angle, high angle, overhead, ground level, and shoulder level express pressure, vulnerability, scale, status, or intimacy.
- `depth_of_field_strategy`: when to use deep focus, shallow focus, rack focus, foreground occlusion, or reflection.
- `exposure_contrast_texture`: how source light, contrast, silhouette, rim/back light, shadow density, flare, reflection, and practical light support the scene.
- `movement_restrictions`: moves that must not be repeated mechanically.
- `shot_family_continuity`: recurring camera grammar for protagonist, antagonist, romance, humiliation, power entrance, action, proof inserts, and cliffhangers.

## Previs and animatic (`04H_previs_animatic_plan.md`)

Create or inherit before professional prompt writing; this is the rough-cut check before paying for image/video generation. The prompt pack must obey:

- `rough_timeline`: shot order, estimated duration, hold points, speed changes, total duration.
- `dialogue_picture_fit`: whether each line is on-screen, off-screen, over reaction, over insert, or split across shots.
- `action_continuity_check`: whether motion, screen direction, prop state, body position, eyeline, and aftermath carry across cuts.
- `edit_rhythm_map`: where the scene holds, cuts fast, uses reaction, insert, proof shot, silence, music hit, or hard cut.
- `music_foley_cue_map`: where dialogue, visible-source foreground Foley, silence, riser/hit, and music phrase points land.
- `missing_insert_list`: extra hands, objects, reactions, transition shots, atmosphere, proof shots, safety shots, cutaways needed before generation.
- `generation_risk_map`: high-risk shots, likely model failures, split/regenerate route, backup insert plan, max retry budget.
- `animatic_decision`: pass, revise storyboard, split shot, add insert, shorten dialogue, change camera, regenerate asset, or block.

## Cinematic intent pass

Do not fill `shot size`, `composition`, `camera movement`, or `screen time` mechanically. Before any generation-ready prompt, answer:

- `visual_intent`: what should the viewer feel — awe, pressure, humiliation, intimacy, danger, scale, revelation, speed, or impact?
- `scale_class`: intimate close-up, room-scale conflict, street-scale action, palace/sect-scale scene, mountain/cloud-sea spectacle, colossal-form/VFX spectacle, or battle-impact spectacle.
- `composition_hierarchy`: foreground, midground, background, dominant shape, negative space, light direction, where the eye travels.
- `camera_motivation`: why this camera moves; what new information, power relation, or emotional pressure the move reveals.
- `reveal_path`: near-to-far, low-to-high, behind-to-front, shadow-to-form, silence-to-impact, or small-human-to-colossal-scale.
- `environment_response`: clouds, robes, dust, water, floor cracks, mountain mist, banners, weapon light, particles, or shockwaves that prove the scale.

Large Eastern-aesthetic scale/reveal language, for example:

`宏大远景俯拍，镜头从角色衣袖和山巅石阶近处缓慢后拉并升高，由近到远逐渐展开云海、群峰、远处悬浮山门和天光，前景衣袖被风掀动，中景角色立于山巅边缘，背景云层翻涌形成巨大的空间纵深。`

Colossal-form pressure — make the human small and the form dominant:

`低机位仰拍推进，人物只占画面下方很小比例，身后巨大的半透明法相从云层和符文光柱中缓慢显形，法相肩部遮住半片天空，镜头轻微震颤并向上倾斜，阴影压过地面，碎石和衣摆被气浪向镜头方向卷起。`

High-impact VFX battles do not default to one flat two-person face-off. Design the beat as:

1. scale reveal: extreme wide or high-angle shot showing battlefield, distance, sky/ground layers, power imbalance
2. build-up: over-shoulder or low-angle shot with energy changing the environment
3. trajectory: wide shot with foreground objects streaking past lens and two forces moving through depth, not only left-to-right
4. impact: one clear collision moment with shockwave, parallax, debris, light falloff, character reaction
5. aftermath: silence, dust clearing, cracked ground, changed posture, or reveal hook

Negative direction when needed: `no flat stage-like two-person duel, no static equal left-right composition, no simple beam collision, no medium-shot pose-only spell casting, no empty background, no ordinary standing face-off`.

## Professional direction per shot (every genre)

Every shot needs professional camera, transition, and light design — not only combat, fantasy, spectacle, or VFX. Before any storyboard shot, still prompt, or video prompt, define:

- `dramatic_function`: reveal, conceal, pressure, intimacy, humiliation, suspicion, reversal, comedy beat, power shift, grief, temptation, proof, or cliffhanger.
- `viewer_attention`: where the eye goes first, second, and last.
- `camera_motivation`: why the camera moves or stays still; what information, emotion, or power relation changes because of it.
- `movement_design`: slow push-in, creeping lateral slide, handheld follow, locked-off pressure, rack focus, whip pan, pull-back reveal, orbit, over-shoulder drift, foreground wipe, or motivated cut.
- `transition_design`: match cut, action cut, eye-line cut, reaction cut, object wipe, sound bridge, light wipe, door/cloth/foreground occlusion, smash cut, J-cut, L-cut, or deliberate hard cut.
- `lighting_design`: source, direction, contrast, color temperature, shadow shape, practical lights, rim light, silhouette, reflection, flare, underlight, backlight, or darkness reveal.
- `depth_design`: foreground occlusion, midground action, background information, lens feeling, depth of field, reflection, window/door frame, corridor depth, crowd layer, or negative space.
- `rhythm`: how long the viewer sits in tension before the reveal, line, action, or reaction.

Genre direction examples:

- Power reversal / face-slap: aggressor dominates foreground or higher frame position, cut to protagonist in controlled stillness, slow push-in or locked-off frame as the room quiets, then reaction cut or object insert reveals proof.
- Suspense: partial occlusion, shallow focus, corridor depth, slow lateral slide, reflected information, off-screen sound bridge, low-key light, delayed reveal instead of showing everything plainly.
- Romance / emotional pull: close distance, soft side/back light, shallow depth, small hand/eye/breath details, slow orbit or micro push-in, held reaction before dialogue.
- Family or workplace humiliation: wider spatial shots showing social pressure, foreground backs/shoulders blocking the target, cold overhead or side light, then tighter reaction when the insult lands.
- Comedy or irony: static framing, delayed reaction, sudden rack focus, object insert, or smash cut; do not over-dramatize every beat.
- Luxury / power entrance: low-angle or backlit entrance, foreground silhouettes, practical lights, reflections, slow reveal through door/curtain/elevator, reaction cuts showing status changing in the room.
