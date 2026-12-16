# Prompt Rules — Combat, Anime Battle, 3D Donghua, Fight Final (detail)

Detail for `prompt-rules.md`: full combat-dynamics definitions, anime-battle and 3D-donghua direction artifacts, and the `fight_final` compiler fields and repair order. Open before writing any fight prompt.

## Combat dynamics

Every combat scene needs combat dynamics, not only action labels — hand-to-hand, weapon, spell, supernatural, monster pressure, chase attacks, ambushes, impact shots.

Combat shots use the Combat Pipeline before ordinary video prompt writing. Produce `combat_prompt_compiler_output.json` or an equivalent object validated against `schemas/combat_prompt_compiler_output.schema.json`. Do not go directly from "fight idea" to a prose video prompt.

Before writing a combat prompt, define:

- `pressure`: how camera, composition, blocking, lens, scale, light, and screen space make a character oppressive or another visually crushed — not only "who is winning". Show it with low-angle dominance, foreground body blocking, frame compression, looming silhouettes, the weaker character squeezed to the edge/bottom of frame, negative space closing in, slow push-in, shadow falling over the target, or a dominant form occupying most of the frame.
- `tension`: how camera, composition, timing, and movement make an attack feel stretched, coiled, about to release — not only "what is about to break". Show it with held pause before impact, diagonal attack lines, weapon/hand entering extreme foreground, shallow-focus distance compression, frame-edge threat, occluded danger, slow push before sudden motion, whip-pan anticipation, body coiling, cloth/air pulling toward the force, or a near-contact gap the viewer can feel closing.
- `speed`: visual cue proving speed — motion blur, cloth snap, dust trail, delayed reaction, whip-pan, streaking debris, sudden stop, off-screen-to-on-screen entry.
- `power`: where the force comes from and how it travels through body, weapon, energy, ground, air, or object.
- `impact`: exact contact or result moment — body recoil, weapon spark, shield crack, ground fracture, splash, shockwave, stumble, slammed table, shattered glass, dust burst.
- `resistance`: how target or environment resists before failing; a hit without resistance feels weightless.
- `aftermath`: what changed — posture, distance, damage, silence, dust clearing, new fear, exposed weakness, reversal.

Combat prompt structure:

1. wind-up or threat reveal
2. acceleration, visual pressure increase, or visual tension release
3. contact / clash / near-miss
4. recoil, environmental response, or tactical change
5. reaction or next danger

- Close combat: body mechanics and camera rhythm — planted foot, shoulder rotation, hip turn, guarded face, blocked strike, delayed recoil, breath, cloth snap, handheld shake, fast cut to reaction.
- Weapon combat: reach, line of attack, parry angle, sparks, blade/weapon vibration, grip pressure, footwork, follow-through. Avoid vague "they fight fiercely".
- Supernatural/VFX combat: scale plus force transfer — energy compresses the air, ground cracks before release, clouds or smoke pulled toward the source, shield bends under pressure, impact shockwave and delayed debris fall.
- Chase/ambush: speed through occlusion and reveal — attacker crosses foreground, camera whip-pans, target enters frame late, background streaks, obstacle breaks, strike lands before the viewer fully catches up.

Safety and originality:

- Keep combat as fictional film/anime screen choreography.
- Do not output real-world fighting instruction, real injury detail, gore, or practical harm guidance.
- Do not request direct imitation of a specific IP, character, shot, line, or identifiable work style. Use original type language such as `3d_guoman_cinematic`, `2d_ink_anime_high_impact`, or `live_action_blockbuster_fight`.

## Anime battle direction (`04E_anime_battle_direction.md`)

For top-tier anime battle, donghua/anime-style combat, xianxia anime action, stylized 2D/2.5D/3D anime fights, or any fight targeting premium animation impact, do not write prompts from ordinary combat dynamics alone. Create or inherit `04E_anime_battle_direction.md` with:

- `animation_timing_chart`: anticipation, hold, acceleration, impact frame, recoil, follow-through, recovery, smear/impact-frame hold if used.
- `key_pose_sheet`: start, wind-up, burst, contact, hit-reaction, aftermath poses; readable silhouette, line of action, limb/weapon direction.
- `character_combat_style`: each fighter's movement personality, rhythm, range, attack route, defense habit, signature weapon/energy shape, weakness.
- `combo_chain`: where this shot sits in probe, evade, counter, guard break, chase, reversal, finisher, interruption, or cliffhanger.
- `anime_fx_bible`: fixed shape/color/edge/trail rules for aura, sword energy, magic circles, smoke, dust, debris, sparks, shockwave, speed lines, lightning, fire, water, environment response.
- `anime_editing_grammar`: stillness-to-burst, cut-in, reaction cut, impact frame, speed-line wipe, black-frame hit, match-on-action, foreground wipe, fast insert, silence hold, hold/release rhythm.
- `battle_space_map`: character position, distance, height, ground/air state, axis, camera side, attack direction, retreat path, obstacles, destructible terrain, terrain changes after the exchange.
- `action_meaning_map`: per action — tactical purpose, character intention, opponent counter-pressure, what the viewer learns or feels, how the power relation changes.
- `spatial_continuity_map`: fixed battlefield coordinates, start/end position, facing direction, screen direction, body state, prop state, camera side, 180-degree axis rule, carry-forward state from previous and next shot.
- `layered_generation_plan`: layout, key pose, action timing, FX, camera, impact, sound, continuity layers.

Anime battle prompt structure:

1. layout, battle-space state, facing direction, axis rule
2. key pose / silhouette target
3. animation timing chart
4. action beat, action meaning, combo-chain role
5. camera and anime editing grammar
6. FX layer and environment response
7. impact frame / recoil / aftermath
8. foreground Foley and silence/music handoff plan
9. continuity state for the next shot: position, body state, facing direction, screen direction, prop state, enemy reaction

## 3D donghua action layout (`04F_3d_donghua_action_layout.md`)

For top-tier 3D 国漫, 3D anime-style battle, cinematic xianxia 3D combat, stylized CG martial action, or any fight depending on 3D layout, animation mechanics, FX-light integration, and action readability, do not write prompts from `04E_anime_battle_direction.md` alone. Create or inherit `04F_3d_donghua_action_layout.md` with:

- `layout_blocking_map`: terrain coordinates, character start/end positions, height levels, camera side, screen direction, axis rule, reset points, safe spatial anchors.
- `camera_character_trajectory`: camera path, character path, parallax layers, foreground/midground/background crossing, occlusion/reveal points, speed changes, camera stop/readability points.
- `action_meaning_and_viewer_delta`: why each character moves, tactic expressed, opponent response, what the viewer understands, how the shot changes the power relation.
- `animation_mechanics`: center of gravity, root motion, foot planting, hip/shoulder rotation, weapon arc, landing buffer, recoil, follow-through, balance recovery, secondary motion.
- `contact_and_ik_notes`: hand/weapon grip, foot-ground contact, collision point, shield/weapon contact, body penetration risks, prop scale, left/right limb control, crop/occlusion plan for risky contact.
- `fx_light_compositing_binding`: how FX casts light, creates shadow, reflects on costume/skin/ground, obscures or reveals silhouette, layers in foreground/background.
- `battle_asset_state_pack`: combat outfit, weapon, energy form, damage/dirty states, facial strain, scene destruction, debris, before/mid/after environment variants.
- `action_readability_qc`: silhouette, attack line, anticipation, impact frame/hitstop, contact/result clarity, motion-blur limits, camera-shake limits, clear winner/loser state.

3D donghua prompt structure:

1. layout and spatial anchor
2. character/camera trajectory
3. animation mechanics and root motion
4. contact/IK and risky-body-part handling
5. FX-light-compositing interaction
6. battle asset state before and after
7. action readability QC and split/regenerate plan

## Fight final mode

Use `fight_final` for final-level battle shots, key contact shots, high-value hero moments, complex supernatural combat, or any fight where the user expects premium action rather than a draft.

`fight_final` output is a prompt compiler artifact, not a paragraph. It separates:

1. `director_layer`: story purpose, emotion, power relation, style profile, why this shot exists.
2. `action_graph_layer`: spatial setup, start pose, tactical objective, primary action, contact target, reaction, end state, prop states, VFX cues.
3. `execution_layer`: short provider execution prompt, negative constraints, asset bindings, API params, QC expectations.

Required fields:

- `style_route`: `3d_guoman_cinematic`, `2d_ink_anime_high_impact`, or `live_action_blockbuster_fight`
- `shot_intent`: what the viewer should understand or feel
- `spatial_setup`: screen position, depth, height, facing direction, distance, axis, anchors
- `start_pose`: body weight, grip, weapon/prop position, gaze, readiness
- `primary_action`: one tactical objective; repeated strikes count as one only when route, target, camera, and result stay unified
- `contact_target`: first visible contact point or near-miss relation
- `reaction`: opponent/environment response after contact, with force direction
- `end_state`: final posture, power relation, prop state, damage/destruction state, next-shot handoff
- `camera_behavior`: one primary camera behavior
- `lighting`: source, direction, color, reflection, shadow, VFX light logic
- `props_assets`: role/order bindings for character, scene, prop, start frame, end frame, reference video, reference audio
- `vfx_cues`: trigger, attachment, duration, synchronization, environment response, occlusion rule
- `negative_constraints`: short, failure-specific constraints
- `api_params`: provider-confirmed model, route, duration, ratio/aspect ratio, resolution, seed, audio, return_last_frame, watermark, callback, quality fields

Automatic split rule: split the shot before prompt writing if it has more than one tactical objective, more than two visible contact events, more than one major camera behavior, or more than one major VFX state shift.

Failure repair order:

1. `action_overload`
2. `missing_contact_visibility`
3. `unclear_spatial_axis`
4. `reaction_not_bound_to_contact`
5. `vfx_occludes_action`
6. `camera_competes_with_action`
7. `prop_binding_missing`
8. `style_conflict`
9. `model_route_too_weak`

A repair must output `failure_reason`, `what_to_remove`, `what_to_keep`, `revised_shot_graph`, `revised_provider_execution_prompt`, and `revised_api_params`. Preserve successful story, identity, scene, and control layers; change one primary variable per retry.
