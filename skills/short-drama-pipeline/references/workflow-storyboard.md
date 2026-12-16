# Workflow Detail — Storyboard, Frame Phase, Shot-Type Route

Detail for `references/workflow.md`. Open when writing a storyboard, planning starting/storyboard/ending frames, or deciding single-shot vs multi-shot vs storyboard-sheet generation.

## Storyboard Fields

`shot id | shot type | duration | dramatic function | coverage role | visual intent | scale class | viewer attention | shot size | composition hierarchy | lens/camera language | camera motivation/movement | transition design | lighting design | color note | depth design | reveal path | scene id | character | screen position | body state | blocking movement | prop state | action phase | action | expression/performance note | environment/VFX response | dialogue/subtext | sound | frame phase plan | still prompt notes | video prompt notes | previous state | start/end frame rule | continuity`

## Storyboard Rules

- One shot equals one performable segment. Split dialogue, action, reaction, prop changes, and emotional turns.
- Add establishing shots for time/place changes. Avoid static reverse-shot overuse.
- Continuity fields are baseline control, not cinematic expression; left/right positions and hand poses are not a complete visual design.
- Every shot in every genre gets a professional direction pass: dramatic function, viewer attention, camera motivation, movement design, transition design, lighting design, depth design, rhythm.
- Every shot names its coverage role: master, clean single, over-shoulder, reaction, insert, proof/object, transition, atmosphere, VFX plate, or safety shot.
- Every performance-heavy shot includes subtext, pause/breath, gaze shift, micro-expression, reaction timing.
- Every scene has enough coverage to edit: at least one spatial/master or establishing reference, key close/reaction shots, needed inserts, and a transition or atmosphere option when the scene changes.
- No generic camera filler such as "medium shot, slow push-in, cinematic lighting" without a clear dramatic function that changes what the viewer feels or learns.
- Camera movement is motivated by reveal, concealment, pressure, intimacy, status shift, suspicion, comedy timing, impact, or emotional turn.
- Transitions are designed, not defaulted: action cut, eye-line cut, reaction cut, object wipe, foreground occlusion, match cut, sound bridge, J-cut, L-cut, smash cut, or deliberate hard cut.
- Lighting supports the beat: source, direction, contrast, color temperature, shadow, rim/back light, practical light, silhouette, reflection, or darkness reveal.
- Every spectacle, fantasy, Eastern-aesthetic, large-scene, or VFX battle shot includes `visual intent`, `scale class`, `composition hierarchy`, `camera motivation`, `reveal path`, `environment/VFX response`. If an epic shot reduces to "two characters stand facing each other and powers collide", split or redesign it before prompt writing.
- Every combat shot, any genre or scale, includes combat dynamics: pressure, tension, speed cue, power transfer, impact result, resistance, aftermath; notes show wind-up/threat, acceleration, contact or near-miss, recoil/environment response, reaction or next danger. "Fight fiercely", "attack each other", "powers collide", "moves quickly" are not complete combat design — specify force direction, speed evidence, contact point, target resistance, result.
- A continuous combo (repeated slashes, rapid punches, chained parries, flurry) can be one performable combat beat when it has one tactical objective, one spatial route, one camera design, and one result. Do not split a readable combo merely for containing several strikes; split only when it changes target, location, tactic, power relation, prop state, or required camera coverage.
- Before generating any starting, storyboard/reference, or ending frame, create a frame phase plan mapping each image to a distinct causal phase of the shot.
- Carry forward the previous shot's physical state when it matters: standing/seated/fallen/approaching, holding a prop, left/right/on screen, looking at whom.
- Do not paste next-shot guidance into the current model prompt; continuity notes are for the creator unless they describe the current shot's actual starting state.
- Every physical action has a plausible start state and end state before image or video generation.
- Every sound field separates character dialogue, visible-source foreground Foley, deliberate silence, post-production music, and forbidden background bed. Background bed stays out of generated clips: no banquet-hall chatter, crowd murmur, indistinct party conversation, room tone, generic ambience, or music.

## Frame Phase Rules

- Starting frame = pre-action setup, before the cause begins or at the exact first controllable state. Glass slipping: glass still in hand, fingers losing grip, not already in midair.
- Storyboard/reference frame = representative middle action or composition guide. Glass slipping: glass halfway through the fall, motion direction clear, hand above, floor below.
- Ending frame = result/aftermath state. Glass slipping: broken glass and spilled liquid on floor/table, with character reaction or aftermath if needed.
- Do not use a storyboard/reference or ending/result image as the starting frame for a cause-and-effect action.
- More than three important physical phases = create intermediate frames or split the shot before video generation.
- The plan lists: `starting_frame_phase`, `storyboard_reference_phase`, `ending_frame_phase`, `physical_transition`, `missing_intermediate_frames`, `invalid_frame_reuse_risk`.

## Shot-Type Route

- Single shot: missing inserts, object close-ups, reaction shots, facial expressions, hand slams, one look, one spoken line, one independent action.
- Multi-shot: only when the material shares one scene id, the same or few characters, and continuous small actions. Keep one generated clip focused on one shot or one continuous combo beat; generate multiple clips for multiple storyboard panels, then edit/stitch into the finished sequence.
- Storyboard sheet default: generating more than one panel for a sequence defaults to one full storyboard sheet/grid first so style, lighting, character placement, and shot order can be reviewed together. The sheet includes reading order, story beat, character relationship, target emotion, and panel boundaries when the image model can support it.
- Single-panel exception: standalone frame instead of a sheet only when the shot is a one-off, the image model repeatedly fails the sheet layout, a panel needs unusually high detail, or a confirmed video route needs a dedicated first frame rather than a storyboard reference.
- Video-reference crop rule: a full sheet/grid is for planning, review, and selecting panels only — never upload the whole multi-panel grid as a video reference for one generation. Crop the intended panel or create a dedicated single-panel/frame reference per clip.
- Arrow-guide rule: motion/camera/prop arrow guides are made from a duplicate of the cropped single panel or dedicated frame, never drawn on the full sheet for video generation. If arrow direction cannot be trusted or may confuse the model, omit it and use text/key-pose control.
- Split instead of merging when the scene changes, more than three characters must be tracked, a prop changes physical state, a body position changes, or dialogue and action compete for timing.
