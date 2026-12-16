# Failure Modes — Full Taxonomy F1–F19

Detail file for [failure-modes.md](failure-modes.md), which owns the F-code taxonomy, triage, and cost ladder. Open this file when a code is known and you need its ranked causes, mechanism, full fix list, or before/after prompt pair. Read only the one code you need.

## Failure taxonomy F1–F19

Each entry: the symptom in user language, causes ranked by likelihood with the mechanism, fixes ranked by cost, and a before/after prompt pair on the same intent.

### F1 — Identity drift（人物漂移）

Identity here covers anything the audience is asked to recognise as the same thing twice: a face, a garment, a product's colour, a brand mark.

- Symptom: "the face changed", "around second five it stops being the same person", "her coat went from grey to brown", "the shade is not our red", "the logo changed shape".
- Cause 1: clip length. The face holds early and degrades with frame index — nothing in the clip pulls a late frame back toward the anchor image, so error that appears at second three is still there, plus more, at second seven. Note that this is a function of frame index, not of motion: a clip that looks static still spends its full identity budget, which is why F1 and F2 co-occur routinely and why the shared fix is duration rather than motion strength.
- Cause 2: too much rotation or occlusion. Every degree of head turn past ~45° and every pass behind an object asks for geometry the anchor image never showed, and what comes back in those regions is invented.
- Cause 3: weak anchor image — subject small in frame, soft focus, low contrast, or a face under roughly 15% of frame height.
- Cause 4: the subject carries a brand-defined colour or mark — a specified hue, a logotype, a bottle silhouette. That is a discrete constraint handed to a continuous generator: what comes back is a plausible neighbour of the value, and a neighbour of the brand red is not the brand red. Under grade and compression it drifts again.
- Fix L1: restate the identity anchors as nouns, not adjectives — "same braid, same grey wool coat with the torn left cuff", not "same beautiful woman".
- Fix L2: cut duration to 3–5 s and lower motion strength.
- Fix L4: rebuild the keyframe closer (MCU or tighter) so the face occupies more pixels. See [image-model-adapters.md](image-model-adapters.md).
- Fix L5: split into two shots and let the cut absorb the drift.
- Fix L5, Cause 4 only: stop generating the product. Past a tolerance no prompt closes, composite the real pack shot or the real mark over a generated surround, or shoot it practically and generate the environment around it. Judge the hue against the swatch, never against the previous take, and never sign off a generated hue as the brand hue. A hand operating that product in the same clip is irreducible — see [failure-modes-worked-examples.md](failure-modes-worked-examples.md).

```text
BEFORE  A woman walks through the market and looks around. 10 seconds, camera follows her.
AFTER   From the first frame, she turns her head left over 2 seconds and stops, eyes fixed off-screen left. Camera locked, medium close-up. Same face, same braid, same grey wool coat with the torn left cuff, same stall behind her. 4 seconds.
```

### F2 — No motion / slideshow（PPT感）

- Symptom: "it looks like a slideshow", "it's just a photo with a zoom", "nothing happens".
- Cause 1: the prompt describes a picture, not an event. Adjectives and atmosphere give the model nothing to animate, so it defaults to a camera push over a static plate.
- Cause 2: the keyframe is a pose with no implied next instant — subject at rest, symmetrical, weight evenly distributed, nothing mid-gesture.
- Cause 3: the tool's motion control is turned down, or it is in a mode that preserves the input still. Check the control surface before rewriting the prompt.
- Fix L1: write three motion layers — body, cloth or hair, environment. Every clip needs at least two of the three.
- Fix L1: give the body a weight shift. A shift of weight reads as life even when nothing else happens.
- Fix L2: raise motion strength one step.
- Fix L4: rebuild the keyframe mid-gesture — hand already lifting, foot already off the ground, fabric already displaced.

```text
BEFORE  A man stands on a rooftop at dusk, moody atmosphere, wind, cinematic.
AFTER   His coat hem and collar lift and drop in gusts. He shifts his weight onto his right foot and lowers his chin. Steam from the vent behind him drifts right and thins. Camera locked. End with his chin down and shoulders dropped.
```

### F3 — Warping and morph mush

- Symptom: "everything melts", "it turns to soup", "the background is breathing", "her arm passes through her body".
- Cause 1: too many simultaneous motions. Subject motion plus camera motion plus environment motion demands a parallax that stays consistent from three moving sources at once; what comes back instead is a smear that splits the difference.
- Cause 2: fast or rotational motion. Rotation is the single most reliable way to produce mush: every degree of turn reveals surfaces the input never showed, and those regions come back invented rather than remembered.
- Cause 3: too many discrete objects in frame — a wide shot with 20 background elements gives 20 things to smear.
- Fix L1: remove the camera move, or remove the subject move. Keep one.
- Fix L2: lower motion strength, shorten to 3–4 s.
- Fix L5: push in one shot size. Fewer objects, fewer joints, fewer failures.
- Fix L6: if the melt starts at second 6 of an 8 s clip, use the first 5 s and cut.

```text
BEFORE  She spins around fast and throws her arms out, camera orbits her.
AFTER   Medium close-up, chest up. She turns 45 degrees to her left over 2 seconds, arms staying close to her body. Camera locked. End facing the window.
```

### F4 — Wrong or absent action

- Symptom: "she doesn't do it", "he just stands there", "it ignored my prompt".
- Cause 1: the action is a mental state, not a body mechanic. "Realizes", "remembers", "decides", "feels betrayed" have no pixels. The model animates nothing because nothing was described.
- Cause 2: two or more primary verbs competing. The model picks one, usually the first, or blends them into neither.
- Cause 3: the action contradicts the keyframe — the prompt says she sits down but the image already has her seated.
- Fix L1: rewrite the interior state as an observable mechanic. Ask "what would a camera see?"
- Fix L1: delete every verb but one.
- Fix L4: rebuild the keyframe so the action has somewhere to go.

```text
BEFORE  He realizes he has been betrayed and reacts emotionally.
AFTER   He stops chewing. He sets the glass down on the table without letting go of it. His jaw tightens. End with his hand still on the glass, eyes down.
```

### F5 — No end state

- Symptom: "it just stops in the middle", "she never finishes", "it ends nowhere".
- Cause 1: the prompt has no terminal pose. Without a specified last frame the model spends the whole duration on the middle of the action and the clip expires mid-gesture.
- Cause 2: duration too long for the action, so the model stretches the same motion and never resolves it.
- Cause 3: the action genuinely takes longer than the clip — a 6 s walk across a room in a 4 s slot.
- Fix L1: append an explicit terminal sentence. "End with [body part] in [position], [what has stopped moving]."
- Fix L2: match duration to the action, then add the hold you want at the end. A head turn is 1.5–2 s, three deliberate steps to a stop are about 3 s, a sit-down is 2.5 s; a held final pose is another 0.5–1 s.
- Fix L5: switch to first/last frame（首尾帧）where the tool exposes it — the end state stops being a request and becomes a constraint.
- Fix L6: trim to the last coherent frame and let the cut imply completion.

```text
BEFORE  She walks toward the door. 8 seconds.
AFTER   She takes three steps to the door and stops with her palm flat against it, not turning the handle. End on her palm on the wood, shoulders still, breath visible. 4 seconds: about 3 for the walk and the stop, the last second held.
```

### F6 — Camera chaos or unrequested move

- Symptom: "the camera goes crazy", "I said locked and it pushes in anyway", "it drifts the whole time".
- Cause 1: multiple camera verbs in one prompt. Pan, orbit, and push cannot be resolved together and the model improvises.
- Cause 2: no camera instruction at all. Where a tool has no explicit lock control, silence is commonly read as licence to drift or push rather than as a request to hold.
- Cause 3: the tool's camera-control widget is set separately from the text and contradicts it. Check the control surface in [ai-video-tool-adapters.md](ai-video-tool-adapters.md).
- Fix L1: one camera behavior per clip, named, with a magnitude. Add explicit negatives for the moves you do not want.
- Fix L2: set motion strength low; where a numeric camera-motion value exists, set it near zero for a lock.
- Fix L5: if the shot needs two moves, it needs two clips.

```text
BEFORE  Dynamic sweeping camera, dolly zoom, epic reveal, drone move.
AFTER   One camera behavior only: a continuous slow push-in（推镜）on the lens axis, roughly 20 cm over the full 4 seconds, starting at the first frame and ending at the last. No pan, no tilt, no roll, no zoom, no orbit, no handheld shake, no pause and restart.
```

Note that the AFTER holds to one behavior for the whole clip. "Locked for two seconds, then push in" is two behaviors and reproduces Cause 1; if you want a lock followed by a move, that is two clips joined on a cut.

### F7 — Continuity break across shots

- Symptom: "it doesn't match the last shot", "the cup jumped to her other hand", "she's suddenly on the wrong side".
- Cause 1: shot B was generated from a fresh keyframe rather than from shot A's last frame, so nothing carried over.
- Cause 2: the shots were generated in different sessions with different seeds, references, or prompt phrasing.
- Cause 3: a screen-direction or eyeline error in planning, not in generation — see coverage geometry in [cinematic-language.md](cinematic-language.md).
- Fix L1: state the inherited state explicitly at the top of shot B's prompt — position, hand state, prop, light direction, gaze.
- Fix L4: export shot A's last frame and use it as shot B's first frame.
- Fix L5: re-plan the pair with an intentional cut point — an eyeline match, an insert between them, or a match cut.
- Fix L6: place a 1 s cutaway between them; a mismatch the audience does not see side by side is not a mismatch.

```text
BEFORE  Interior of the same room, she sits at the table and lifts her cup.
AFTER   First frame is the last frame of the previous clip. She is already seated, both hands flat on the table, the green enamel cup at her right elbow, window light from camera-left. She lifts the cup 10 cm and stops. Camera locked, same MCU as before.
```

### F8 — Anachronism and era leak

- Symptom: "there's a car in my 1930s street", "modern signage in a period scene", "his shoes are wrong".
- Cause 1: the default dressing for a named location type is contemporary. Naming a decade shifts the output without clearing those defaults, so modern fixtures and materials keep arriving in frames whose costume and architecture are otherwise right.
- Cause 2: the era lived only in the prompt, not in the keyframe. Text-level era instructions are weak; pixel-level era instructions are strong.
- Cause 3: the negative list names categories ("no modern objects") the model cannot resolve into instances.
- Fix L1: replace category negatives with nameable ones — a material, a process, or a specific object. "No modern objects" is unresolvable; "no moulded plastic" is not. Keep it to the four-to-six-item budget in [prompt-lexicon.md](prompt-lexicon.md) and check that each item is actually anachronistic. Wristwatches and eyeglasses are wrong to exclude from a 1930s scene; moulded plastic frames and digital displays are right.
- Fix L1: specify light sources by period technology; lighting technology dates a frame faster than costume does.
- Fix L4: build the era into the keyframe with an image model, then animate. Text-level era instructions are the cheap attempt; this is the reliable one, so do not spend more than one prompt edit before coming here.

```text
BEFORE  1930s Shanghai street at night, crowded, period accurate.
AFTER   Night street, 1930s Shanghai. Light comes only from gas lamps, paper lanterns, and bare filament bulbs. Cars are pre-war: upright grilles, spoked wheels, painted steel. Signage is hand-lettered on wood and hanging cloth; the road is unmarked stone; shoes are leather or cloth. Negatives, five: no LED or fluorescent light, no moulded plastic, no printed or backlit signage, no nylon or synthetic fabric, no aluminium.
```

### F9 — Extra people or objects appearing

- Symptom: "a second person walked in", "there are two of her", "objects appear out of nothing".
- Cause 1: the background has open, walkable depth — a corridor, a concourse, a street receding — so there is somewhere for a body to be, and the model fills it. Depth plus ambiguity is the invitation; a flat surface close behind the subject is not, which is why the L4 fix below works.
- Cause 2: the prompt implies population — "busy station", "crowded market" — and the model keeps adding until the description is satisfied.
- Cause 3: camera motion reveals off-screen space, and off-screen space is generated fresh each time.
- Fix L1: state the count explicitly — "exactly one person in frame, no one enters frame".
- Fix L3: intermittent duplication often clears on one more pull.
- Fix L4: rebuild the keyframe with a near, occluding background — a wall, a curtain, a shallow-focus wash — so there is no readable depth to populate.
- Fix L4.5: where the intruder sits at the frame edge and the take is otherwise right, a v2v reframe crops it out without re-rolling the shot.
- Fix L5: tighten the frame so there is no room for a second body.

```text
BEFORE  In the busy station hall she waits for the train.
AFTER   Medium close-up. She occupies the left third of frame; behind her, a blank tiled wall and one out-of-focus pillar. Exactly one person in frame. No one enters or crosses frame. Camera locked.
```

### F10 — Anatomy failure (hands, limbs, eyes, teeth)

- Symptom: "the fingers are wrong", "three hands", "her eyes go dead", "the teeth merge when he smiles".
- Cause 1: hands and teeth are small, high-frequency, self-occluding structures, and nothing holds their shape from one frame to the next. A hand that is correct in frame 1 has usually drifted by frame 40, and it drifts further every time it closes or crosses itself.
- Cause 2: the failing part is small in frame. Below roughly 8% of frame height, a hand has too few pixels to stay coherent.
- Cause 3: the hand is doing precision work (irreducible; see [failure-modes-worked-examples.md](failure-modes-worked-examples.md)).
- Fix L1: keep hands together, closed, in contact with the body, or out of frame. "Hands stay clasped at his waist" prevents more failures than any negative prompt.
- Fix L3: intermittent anatomy failure is the one case where seed roulette is genuinely efficient, because the defect is stochastic rather than baked into the prompt. Two pulls.
- Fix L5: substitute an insert — cut to the object, not the hand operating it.
- Fix L6: trim before the smile, mask, or cut on the reaction.

```text
BEFORE  He counts the coins in his palm and pushes them across the counter.
AFTER   Extreme close-up on the counter surface. His hand enters frame from the right already closed around the coins, sets the fist down, opens flat. Fingers stay together. 2 seconds, camera locked.
```

### F11 — Text and watermark artifacts

- Symptom: "gibberish text on the sign", "a watermark appeared", "there are captions burned in".
- Cause 1: the keyframe contained text or a logo, so the video model perpetuates and degrades it.
- Cause 2: the scene type arrives with lettering attached whether or not you asked — storefronts, newspapers, screens, packaging.
- Cause 3: stock-like compositions — a centred subject, a clean gradient background, an obvious commercial framing — come back with stock furniture attached. Corner watermarks and logo blocks arrive with the look, not with anything you asked for.
- Fix L1: add explicit negatives for text, captions, subtitles, logos, watermarks, and UI overlays.
- Fix L4: rebuild the keyframe with text out of focus, occluded, at a raking angle, or removed entirely.
- Fix L5: if the story needs the words, deliver them by voice, by a designed title card in the edit, or by a composited still — not by generation.

```text
BEFORE  A newspaper headline announces the factory closure.
AFTER   Close-up of a folded newspaper on the table, headline block out of focus behind a coffee cup. Only the block shape of the type and the rhythm of the columns read; no individual letterform is legible. No captions, no watermark, no logo.
```

### F12 — Lighting or color drift

- Symptom: "the light flips to the other side", "it gets warmer as it goes", "the shadows swap".
- Cause 1: no named light source. With nothing in the prompt to hold it to, the lighting is free, and it comes back different between generations and drifts inside a single clip.
- Cause 2: subject rotation. As the head turns, the light turns with it — the key stays on the same side of the *face* instead of the same side of the *room*, which is the one thing a real lamp cannot do.
- Cause 3: nothing in the frame anchors exposure. With no visible source, no clipped highlight, and no true black in shot, overall level and colour wander across a long clip, because each frame matches its neighbour more closely than it matches frame 1.
- Fix L1: name the source, its side, its quality, and forbid change — "direct sun through the window camera-left, hard-edged shadows, right side of the face stays in shadow throughout". Name the quality that the source actually produces: an undressed window is a large soft source, so "hard window light" only makes sense as direct sun or a narrow slot. Ratios and motivation live in [lighting-and-color.md](lighting-and-color.md).
- Fix L2: shorten; drift is cumulative.
- Fix L4: rebuild the keyframe with unmistakable directional light — a visible practical in frame anchors the model far better than a described one.
- Fix L4.5: a v2v relight pass on the delivered clip imposes one key side and one colour temperature across its whole length; take it before L4 whenever the blocking and the performance are already right.
- Fix L6: stabilize small drift with a grade in the edit before regenerating.

```text
BEFORE  She sits by the window and turns toward camera.
AFTER   Direct sun through the window camera-left as the only key, hard-edged, roughly 4:1 lit side to shadow side measured on her face — two stops down on the shadow side; the right side of her face stays in shadow the whole clip. She turns 30 degrees toward camera and the shadow edge crosses her nose. Do not change light direction, color temperature, or exposure.
```

### F13 — Speed wrong (too fast, too slow, ramping)

- Symptom: "it's in slow motion and I didn't ask", "it speeds up at the end", "everything is rubbery".
- Cause 1: action-to-duration mismatch. A 2 s action in an 8 s clip comes back either as slow motion or as an action that finishes early and then coasts or ramps to fill the tail; a 6 s action in a 4 s clip comes back as a blur.
- Cause 2: no pace instruction. Left unstated, human motion returns slow and floaty far more often than brisk — the unspoken default is nearer a drift than a walk.
- Cause 3: the delivered frame rate was reached by interpolation rather than by generating every frame, which reads as glide — contact softens, footfalls stop landing, the whole clip feels retimed. Where the tool says what it generates versus what it delivers, check it before blaming the prompt.
- Fix L1: give the pace a number or a physical referent — "walking pace, one footfall roughly every 0.55 seconds", "constant speed, no ramp".
- Fix L2: adjust duration to the action, not the other way around.
- Fix L6: retime in the edit. A clip at 115% with a cut before the ramp usually beats a regeneration.

```text
BEFORE  He runs down the corridor.
AFTER   He runs down the corridor at a steady jog: one footfall roughly every 0.35 seconds, four footfalls, so the run lands inside 1.5 seconds. Camera tracking beside him, matching his speed. Constant speed. No slow motion, no speed ramp, no time-lapse. 2 seconds total.
```

### F14 — Physics violation (gravity, weight, collision, liquid)

- Symptom: "it feels weightless", "the glass falls but doesn't break", "he pushes the door and it opens by itself", "the water is jelly".
- Cause 1: nothing in the pipeline simulates physics. Motion comes back by resemblance to motion that looked right, and free fall, impact, fracture, splashing, and sustained load are exactly the cases where resemblance is not enough.
- Cause 2: the moment of contact is the failure point. Objects interpenetrate or re-separate at the instant they touch.
- Cause 3: the shot asks for a full event (approach, contact, consequence) inside one clip.
- Fix L1: describe the *anticipation* rather than the event — the tip past balance, the weight transfer, the flinch before impact.
- Fix L5: split at the moment of contact. Contact happens on the cut.
- Fix L5: move the event off-screen and show the consequence. This is the widest-applicability move here — it appears in the fix lists for F10, F14, and F15 — because it removes the thing being simulated instead of asking for it more precisely.
- Fix L6: sound sells the impact the picture failed to render. See [sound-and-dialogue.md](sound-and-dialogue.md).

```text
BEFORE         The vase falls off the table and shatters on the floor.
AFTER clip A   Locked on the table edge. The vase tips past its balance point and leaves frame at the bottom. 1.5 seconds.
AFTER clip B   Locked wide of the floor. Shards already scattered, dust settling in the light, one shard still rocking to a stop. 2 seconds.
```

### F15 — Audio and lip-sync mismatch

- Symptom: "the mouth doesn't match the words", "her lips move but there's no sound", "the room sounds wrong".
- Cause 1: mouth shapes and the audio track come back only loosely tied to each other. Sync that looks right on the first two words has usually slipped by the sixth, and the gap widens with line length. Where lip-sync is offered at all, plan for it to hold over short lines only.
- Cause 2: two speakers in one clip, or pronouns instead of labels, so the model cannot attribute lines.
- Cause 3: generated ambience does not match the visible space — an interior with exterior reverb.
- Fix L1: one speaker, one line, six words or fewer, mouth clearly visible, MCU or tighter, clip ≤ 4 s. Six words is the ceiling for a line you intend to lip-sync on camera, not the general dialogue limit — that lives in [sound-and-dialogue.md](sound-and-dialogue.md).
- Fix L5: hide the mouth. Three-quarters away, over-the-shoulder, hand at the face, or a cutaway to the listener — then the line is VO in the edit and always syncs.
- Fix L5: design the scene so the important lines land on listener shots. Reaction coverage is free insurance.
- Fix L6: replace generated ambience entirely in the edit; treat generated audio as a scratch track.

```text
BEFORE  He says "you were never really here, and we both know it" angrily.
AFTER   Medium close-up, he is turned three-quarters away, mouth not visible. His jaw tightens and he exhales once through the nose. Line delivered as voice-over in the edit; on-screen mouth movement is not required.
```

### F16 — Style drift

- Symptom: "it doesn't look like the rest of my film", "shot 6 is glossier than shot 5", "the grade changed".
- Cause 1: the style lives in adjectives ("moody", "arthouse") which every generation interprets differently.
- Cause 2: shots generated from keyframes made in different sessions, models, or aspect settings.
- Cause 3: a style lens was applied in planning but never translated into prompt-level mechanics.
- Fix L1: convert the style into measurable mechanics — focal length, depth of field, palette by name, contrast level, grain, key quality. Mechanics reproduce; moods do not.
- Fix L4: regenerate keyframes from one seed and one reference image so the film shares a source look.
- Fix L4.5: a v2v regrade or restyle pass pulls the delivered clip onto the film's look without regenerating the take under it.
- Fix L6: unify in the grade. A consistent LUT across shots hides more drift than any prompt.

```text
BEFORE  In the style of a moody arthouse film, beautiful cinematography, atmospheric.
AFTER   40 mm lens look at a wide stop: the subject sharp, the background soft but still readable as a place. Muted green and grey palette, soft overcast key, mid contrast, visible grain in the shadows. Exactly one saturated element in frame — a warm practical bulb; nothing else in frame is saturated.
```

### F17 — Framing and crop error

- Symptom: "his head is cut off", "she's too small", "it came out square", "the subject sits dead center and I asked for the left third".
- Cause 1: aspect mismatch between the keyframe and the video output — the tool crops or pads to fit, and neither preserves your composition.
- Cause 2: composition given as a feeling rather than as frame geography.
- Cause 3: camera motion reframes over the clip and ends outside the intended composition.
- Fix L1: state framing in frame-relative terms — "eyes on the upper third line, headroom about 10% of frame height, subject on the left third, hands inside frame". Headroom scales with size: roughly 10% of frame height on a medium or MCU, closer to 5% on a full-figure wide, near zero on a close-up where you are cropping the top of the head deliberately.
- Fix L2: set the output aspect to the delivery aspect where the tool exposes it, before spending a generation.
- Fix L4: rebuild the keyframe at the delivery aspect and the intended size, and let the video model inherit it. Never crop a 16:9 keyframe into 9:16 and expect the composition to survive.
- Fix L4.5: a v2v reframe pass to the delivery aspect, where the framing is the only error — it re-renders picture outside the crop instead of spending the resolution you have.
- Fix L6: reframe in the edit only if you have resolution to spare.

```text
BEFORE  Wide shot of the two of them talking at the table.
AFTER   16:9. Full-figure wide, both inside frame, headroom about 5% of frame height above the taller one, both sets of feet visible, table edge on the lower third line. Camera does not zoom or reframe; the composition at the last frame is the composition at the first.
```

### F18 — Seam or loop artifact on extend

- Symptom: "the extension has a visible jump", "there's a pulse where the clips join", "she resets to the starting pose".
- Cause 1: the extension behaves as though the last frame were a fresh still — motion restarts from rest instead of continuing, which reads as a stop-start pulse at the join.
- Cause 2: color or exposure differs slightly between segments, so the join flashes.
- Cause 3: the extend prompt repeats the original prompt, so the model replays the same action from the top.
- Fix L1: write the extension prompt as a *continuation* of a motion already in progress, naming the exact in-progress state.
- Fix L2: shorten each segment; short extends drift less.
- Fix L5: stop extending. Two designed shots joined on a cut beat one extended shot with a scar.
- Fix L6: hide the seam — cut away for 0.5 s, place a whip or an object wipe on the join, or lay a 4–6 frame dissolve across it. See [editing-and-assembly.md](editing-and-assembly.md) for which of these the cut can carry.

```text
BEFORE  Continue the scene, she keeps walking down the hall.
AFTER   The extension begins exactly where the previous clip ends: she is mid-step, right foot forward, weight still transferring, hand halfway to the rail. Complete that same step and take one more. Do not reset her pose. Do not restart the camera move. Same exposure and color.
```

### F19 — Object permanence break（对象消失）

- Symptom: "the envelope vanished", "the cup was gone after he turned", "it disappeared once his sleeve went over it", "it comes back but it's a different bottle", 「信封也消失了」.
- Cause 1: occlusion and re-reveal. Nothing in the pipeline carries a persistent object memory. A prop that passes behind a hand, a body, a doorframe, or the frame edge is not stored and restored — the covered region is regenerated when it uncovers, and the cheapest thing to regenerate there is the surface behind it. This is the dominant cause by a wide margin, and it fires even on short clips.
- Cause 2: the prop is small or low-contrast in frame. Below roughly 5% of frame height, or sitting on a surface of the same value, a prop has too few pixels to survive the frames in which nothing else in the description references it.
- Cause 3: clip length. Object identity decays with frame index the same way face identity does. Past about 5 s a prop that is handled, small, or repeatedly re-framed softens, shifts colour, changes its count of edges, or merges into what it rests on. A large, static, continuously visible object holds far longer — which is why the environmental and product band in [ai-video-tool-adapters.md](ai-video-tool-adapters.md), which owns duration strategy, still runs to 8–12 s.
- Cause 4: the prop leaves frame. Off-screen space is generated fresh every frame, so anything that exits and re-enters re-enters as a new object — usually a different size, a different colour, or a different orientation.
- Fix L1: keep the prop continuously in frame and unoccluded, and say so as a fact of the whole clip, not as a wish: "the cream envelope stays flat in the lower right of frame for the entire shot, never covered by his hand, never leaving frame".
- Fix L1: name the prop with the two or three nouns the keyframe gave it — colour, material, one edge condition — every time you mention it. A generator can hold "cream paper envelope, one corner creased"; it cannot hold "the envelope".
- Fix L2: cut duration to 4 s or less wherever the prop is handled, occluded, or small in frame. Every second past that is budget spent holding something nothing is anchoring.
- Fix L5: put the occlusion on a cut. The hand covers the prop at the end of clip A; clip B opens with the prop uncovered in the state you want. The transition the model cannot survive becomes an edit the audience never questions.
- Fix L5: switch to first/last frame（首尾帧）where the tool exposes it, with the prop specified and visible in both stills, so its final state is a constraint rather than a request.
- If the prop must be occluded, re-revealed, and legible inside one continuous clip, that shot is irreducible (see [failure-modes-worked-examples.md](failure-modes-worked-examples.md)). Re-stage it; do not buy more generations.

```text
BEFORE  He slips the envelope under his coat, then pulls it out again and holds it up. 8 seconds.
AFTER   Locked medium close-up on the tabletop. The cream paper envelope, one corner creased, lies flat in the lower right of frame and stays there for the whole clip — never covered, never leaving frame, never changing colour. His hand enters from frame left, presses two fingers onto its near edge, and stops. End with the fingers still on the paper and the envelope in the same place it started. 4 seconds.
```

## Detail Files

- [failure-modes.md](failure-modes.md) — triage, quick index, cost ladder, three-strike rule, prevention map. Open with `muse.read` first when the code is not yet known.
- [failure-modes-worked-examples.md](failure-modes-worked-examples.md) — repair-note examples, Off-screen stool example, irreducible failures in full. Open with `muse.read` when this file points to it.
