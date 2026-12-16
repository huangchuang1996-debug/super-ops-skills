# Workflow Detail — Combat: Anime Battle, 3D Donghua, Fight Director, Prompt Compiler

Detail for `references/workflow.md`. Open for any combat request before storyboard-to-video prompt writing, and for top-tier anime/3D-donghua battles. Combat prompt packs inherit the artifacts defined here.

## Anime Battle Direction Layer (`04E_anime_battle_direction.md`)

Required for top-tier anime battle, donghua/anime-style combat, xianxia anime action, stylized 2D/2.5D/3D anime fighting, or any fight whose quality depends on animation timing, key poses, combo design, and FX language. Create before prompt writing; it translates the fight into animation-industrial control and does not replace storyboard or frame phase planning.

- `animation_timing_chart`: anticipation, hold, acceleration, impact frame, recoil, follow-through, recovery, intentional smear/impact-frame hold.
- `key_pose_sheet`: start, wind-up, burst, contact, hit reaction, aftermath poses; readable silhouette, line of action, limb/weapon direction.
- `character_combat_style`: combat personality, movement rhythm, preferred distance, attack route, defense habit, signature weapon/energy shape, weakness.
- `combo_chain`: probe, evade, counter, guard break, chase, reversal, finisher, interruption, cliffhanger. Not every shot a disconnected single attack.
- `anime_fx_bible`: shape language, color, edge style, motion trail, speed lines, aura, sparks, smoke, dust, debris, shockwave, magic circle, lightning/fire/water/weapon energy behavior, and how FX affects clothes, hair, props, ground, sky, clouds.
- `anime_editing_grammar`: stillness-to-burst, cut-in, reaction cut, impact frame, speed-line wipe, black-frame hit, match-on-action, foreground wipe, fast insert, silence hold, rhythmic hold/release.
- `battle_space_map`: positions, distance, height, ground/air state, axis, camera side, attack direction, retreat path, obstacles, destructible terrain, terrain changes after each exchange.
- `action_meaning_map`: each action's tactical purpose, character intention, opponent counter-pressure, what the viewer learns or feels, how the power relation changes.
- `spatial_continuity_map`: fixed battlefield coordinates, start/end position, facing, screen direction, body state, prop state, camera side, axis rule, carry-forward state shot to shot.
- `layered_generation_plan`: layout, key-pose, action-timing, FX, camera, impact, sound, continuity layers.

Rules:

- A top-tier anime fight prompt is invalid if it only says characters attack, dodge, clash, or release energy without key poses, animation timing, combo continuity, FX language, and battle-space continuity.
- A fight prompt is invalid if it only describes motion without meaning: why the character moves, the opponent's response, what information changes, how the power relation shifts.
- A shot that cannot inherit position, posture, facing, or prop state from the previous shot returns to battle-space planning or adds a transition/reset shot before prompt writing.
- Every major attack has at least one readable silhouette or contact pose judgeable as a still frame.
- FX follows one consistent design rule; sword energy, magic circles, smoke, sparks, aura do not vary randomly shot to shot.
- Camera and editing serve animation timing: holds, sudden acceleration, impact frames, reaction cuts, aftermath silence used intentionally.
- If the video model cannot follow dense direction in one clip, split into layout/key-pose stills, short action clips, impact inserts, reaction shots, FX plates.

Prompt packs for these shots inherit `04E` and include per shot: animation timing chart; key pose/silhouette notes for start, burst, contact, hit reaction, aftermath; combo-chain position; FX bible binding (shape, color, trail, smoke/dust/debris, aura, sparks, shockwave, magic circle, environment response); battle-space state before and after; layered generation plan.

### Fight Final Mode

Use `fight_final` for final battle shots, key impact shots, xianxia/donghua hero moments, live-action-style melee, or any shot where premium fight quality is expected rather than a rough idea.

- Build three layers before the provider prompt: `director_layer` (story meaning, power relation), `action_graph_layer` (spatial/contact/VFX/prop logic), `execution_layer` (compressed provider prompt plus API params).
- Required combat compiler fields: `style_route`, `fight_director`, `combat_beat`, `impact_system`, `vfx_power`, `camera_coverage`, `provider_route_strategy`, `provider_execution_prompt`, `negative_constraints`, `asset_bindings`, `qc_expectations`, `combat_qc_score`, `qc_evidence`.
- Split if the shot contains more than one tactical objective, more than two visible contact events, more than one major camera behavior, or more than one major VFX state shift.
- Not final-ready until first visible contact point, opponent reaction, force direction, prop state change, VFX attachment, end state, and next-shot carry-forward are all readable as visible evidence.

## 3D Donghua Action Layout Layer (`04F_3d_donghua_action_layout.md`)

Required for top-tier 3D 国漫, 3D anime-style battle, cinematic xianxia 3D combat, stylized CG martial action, or any fight whose quality depends on 3D layout, animation mechanics, FX-light integration, and action readability. Create after `04E`, before prompt writing; converts the fight into 3D animation production control without replacing anime battle direction.

- `layout_blocking_map`: terrain coordinates, start/end positions, height levels, camera side, screen direction, axis rule, reset points, safe spatial anchors.
- `camera_character_trajectory`: camera path, character path, parallax layers, foreground/midground/background crossing, occlusion/reveal points, speed changes, where the camera must stop so the action reads.
- `action_meaning_and_viewer_delta`: each movement's tactic, emotional/strategic meaning, opponent response, viewer knowledge change, power-state change.
- `animation_mechanics`: center of gravity, root motion, foot planting, hip/shoulder rotation, weapon arc, landing buffer, recoil, follow-through, balance recovery, secondary motion for hair, cloth, sleeves, ribbons, armor, accessories.
- `contact_and_ik_notes`: hand/weapon grip, foot-ground contact, collision point, shield/weapon contact, body penetration risks, prop scale, left/right limb control, when to crop/occlude to avoid bad contact.
- `fx_light_compositing_binding`: how energy, sparks, smoke, dust, shockwave, aura, magic circles, debris, weapon trails cast light, create shadows, reflect on skin/costume/ground, obscure or reveal silhouettes, layer in foreground/background.
- `battle_asset_state_pack`: combat outfit state, weapon states, energy-form turnarounds, damage/dirty states, facial strain, scene destruction states, debris assets, before/mid/after environment variants.
- `action_readability_qc`: readable silhouette, clear attack line, visible anticipation, impact frame/hitstop, contact/result clarity, no motion blur over key pose, no camera shake hiding the strike, clear winner/loser state after the exchange.

Rules:

- Invalid with only pretty key poses and FX but no layout, root motion, contact, camera trajectory, compositing logic.
- Camera movement must not compete with the attack line; if who moved where cannot be read, split the shot or lock the camera for the impact.
- Every major strike has a visible body-mechanics source, contact/near-miss relation, target resistance, impact frame or hitstop, changed physical state.
- FX interacts with the 3D scene: light spill, shadow, reflections, cloth/hair response, dust/debris, atmospheric occlusion, aftermath state.
- If a video model cannot carry 3D layout and mechanics in one clip, split into layout stills, key-pose sheets, short action clips, FX plates, impact inserts, aftermath/reaction shots.

Prompt packs for these shots also inherit `04F` and include: layout blocking map and safe spatial anchors; camera/character trajectory with parallax, occlusion/reveal, readability stop points; animation mechanics; contact/IK notes; FX-light-compositing binding; battle asset state pack before/during/after; action readability QC.

## Fight Director Layer

Use for every combat request before storyboard-to-video prompt writing: fights, duels, weapon clashes, hand-to-hand exchanges, magic collisions, avatar/dharma-body, suppression, domain expansion, burst attacks, reversals, dominance, 3D guoman battles, 2D high-dynamic combat, live-action blockbuster-style fight coverage.

Fight Map first:

- `battlefield_layout`: terrain, obstacles, height, foreground/midground/background, safe spatial anchors.
- `combatant_positions`: start/end side, distance, height, facing, screen direction, body state, weapon/prop state.
- `power_scale`: human-readable action, enhanced physicality, weapon/skill reveal, VFX collision, avatar/domain, aftermath scale.
- `rhythm_map`: stillness, acceleration, contact, hitstop, recoil, reaction, aftermath hold, cut point.
- `escalation_map`: how each shot raises or lowers pressure without jumping straight to full-screen effects.
- `coverage_plan`: layout, approach, exchange, contact insert, reaction, environment impact, power reveal, aftermath, transition hook.

Then a Combat Beat per shot:

- `tactic`: what the active character tries to accomplish.
- `counter_pressure`: what the opponent does to resist or make the move difficult.
- `contact_or_collision`: first readable contact point, clash, near-miss, or force boundary.
- `impact_feedback`: recoil, sparks, dust, air ripple, floor marks, water, cloth, prop vibration, light spill.
- `reaction`: body, weapon, environment, power-state response after contact.
- `result_state`: who has advantage; how the next shot inherits position, body state, facing, prop state, VFX state.

Rules: never generate a normal video prompt directly from a combat idea — structured combat compiler artifact first. A large set piece is split across shots; one prompt cannot generate a complete battle. No real-world fighting instruction, gore, or real injury detail; fictional screen choreography, PG-13 impact language. No specific IP names, character names, or direct style imitation; use original type language such as `3d_guoman_cinematic`, `2d_ink_anime_high_impact`, `live_action_blockbuster_fight`.

## Combat Prompt Compiler Layer

Per combat shot, create `combat_prompt_compiler_output.json` or equivalent validated against `schemas/combat_prompt_compiler_output.schema.json`.

- `fight_director`: fight intent, combatants, tactical objective, opponent counter-pressure, spatial map, action chain, result state, risk level, readability plan.
- `combat_beat`: beat type, screen action, tactical meaning, anticipation, contact/collision, impact feedback, reaction, aftermath, camera logic, VFX logic, continuity out.
- `impact_system`: impact level, pre-impact, contact frame, hitstop, recoil, environment feedback, sound hint, aftermath pose.
- `vfx_power`: VFX type, source, shape, behavior, color, body/environment interaction, visibility rule, start/peak/end states.
- `camera_coverage`: shot type, distance, lens feel, motion, screen direction, subject priority, cut point, continuity in/out.
- `provider_route_strategy`: selected provider route label, route class, duration, complexity, references, first/end frame plan, compression rule, unsupported controls, fallback route.
- `prompt_human_readable_zh`, `prompt_canonical_en`, `provider_execution_prompt`, `negative_constraints`, `asset_bindings`, `qc_expectations`, `combat_qc_score`.

Provider route strategy:

- `high_control_final`: confirmed route supports the controls complex contact, avatar, domain, suppression, magic collision, layered VFX, final shots, or multi-reference continuity need. Prefer first frame, key pose, end frame, character/scene/prop references, VFX style reference when supported.
- `fast_draft`: short draft tests, one action chain, one contact, one result. No rigid timecodes by default; soft beat order. On overload failure: key-pose stills and retry image-to-video, escalate to a higher-control route, or split the shot.
- `manual_upload` / `other_confirmed_route`: user-provided web UI, local tool, hosted gateway, or custom provider. Record unsupported controls; do not pretend missing features exist.
- `package_only_dry_run`: generation tools unavailable. Produce the package/prompt pack, mark generation blocked, do not claim media was generated.

Combat QC: score `action_readability`, `tactical_clarity`, `contact_believability`, `impact_feedback`, `spatial_continuity`, `vfx_readability`, `style_consistency`, `cutability` from 0–5. Any score below 4 blocks render and requires rewrite.
