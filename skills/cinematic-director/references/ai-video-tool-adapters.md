# AI Video Tool Adapters

Load this file at Step 9 (tool adapter selection) or Step 10 (AI video prompt construction), when the user names a video model or says "I'm generating in X", or when a clip has failed and the tool is part of the diagnosis.

**Staleness warning.** The capability matrix and per-tool blocks in the detail files describe capability *classes*, snapshot **2026-08**, not a live feature list. Vendors ship, rename, and remove controls constantly, and surfaces of one product expose different ones. Nothing here is a fact you can quote to a client — re-check current documentation and read the panel in front of you before promising a control. Anything older than about two release cycles is a prior, not a fact.

## The capability-first rule

Do not memorize tools; what is stable is the **set of control surfaces** a tool exposes.

1. Ask or infer the surfaces: first frame? last frame? character reference? an existing clip as driver? camera slider, motion-strength number, negative field, native audio?
2. Map them to one of the four prompt shapes below. Video-to-video is not a shape; it is chosen at this adapter step (see below).
3. Write in that shape's slot order. Move any instruction into a UI control if one exists — a slider always beats an adjective.
4. Only then apply the tool-specific notes (routing table below; full blocks in the per-tool detail file).

Never put the same instruction in two places: camera slider set means delete the camera sentence; negative field present means the positive prompt carries zero exclusions. Duplicated instructions produce doubled motion.

## The four prompt shapes

### S1 — Motion-only (image-to-video, strong first frame)

Default for character work: the still already fixes identity, costume, set, light, framing, so the text writes time, not appearance. Slots: 1 camera behavior (or "the camera does not move"), 2 subject start state visible in frame, 3 one primary action with pace and direction, 4 one environmental motion, 5 end state (a nameable pose/composition), 6 continuity lock (a stability instruction, never a description), 7 exclusions only if no negative field.

Describe change, not appearance: "she wears a red coat" re-renders the coat; "the coat does not change" holds it. Anything the still fixes gets a lock clause at most.

### S2 — Full description (text-to-video)

No input image; the prompt carries the whole frame. Slots: 1 format register (aspect + one grounded look reference, e.g. "shot on 35mm anamorphic", not "cinematic"), 2 subject with specific repeatable identity details, 3 location/time/weather/atmosphere, 4 primary action, 5 shot size/angle/focal length, 6 one camera move, 7 lighting (name the source, not the mood), 8 audio if generated, 9 constraints. Slots 5–7 are where mood words creep in; write geometry and hardware. Vocabulary: [cinematic-language.md](cinematic-language.md); source-naming: [lighting-and-color.md](lighting-and-color.md).

### S3 — Keyframe pair (first + last frame)

For controlled transformation, a guaranteed endpoint, or a designed transition. Slots: 1 bridge ("Starting from the first image and ending on the second image…"), 2 the single transformation, 3 camera path between framings, 4 timing/easing (steady, decelerating into the last frame), 5 what must not change, 6 exclusions only if no negative field. The emittable skeleton is the S3 block in SKILL.md Step 10 and Template 2 in [../assets/video-prompt-template.md](../assets/video-prompt-template.md), in exactly this order.

The model interpolates, it does not reason: if the frames differ in more than one of {subject pose, camera position, light state}, it morphs rather than moves. Too far apart, build a middle keyframe and make two clips.

### S4 — Multi-shot timestamped

Only on tools that respect timestamped segments; otherwise you get one shot ignoring your structure, or three shots from three films. Slots: 1 global block (style, aspect, palette, per-character identity locks, continuity rules, cut rule), 2 per segment `[mm:ss-mm:ss]` shot size + angle | action | camera | light or sound cue, 3 global exclusions. Every identity, palette, and lighting fact lives in the global block; segment lines carry action, camera, and at most one light/sound cue — never an identity, wardrobe, palette, or lighting restatement, never an emotion word. Re-describing a character in segment 2 recasts them.

One beat written all four ways (door hesitation scene, with scores) is in the worked-examples detail file. Pick the cheapest shape your tool supports: S1 spends nothing on appearance, S2 spends over half its words there, S3 buys a guaranteed endpoint with exactly one change, S4 buys three shots by giving up per-shot control.

## Video-to-video: the fifth control surface

An existing clip is the driving input instead of a still or a sentence. Chosen at the adapter step — there is no S5. Write whichever of S1–S4 the shot wanted, plus one line naming what is held from the source and what is replaced. Two surfaces share the name, and a family often exposes only one:

- **Restyle / relight / regrade / reframe** — source supplies motion, blocking, timing; model replaces the look. Take right, picture wrong.
- **Performance transfer** — driving clip supplies motion, a separate reference supplies the subject. Performance right, person wrong.

It cannot invent a new angle (a restyled wide is still a wide), and it inherits blocking and timing exactly, including the beat landing half a second late. Identity risk moves to conform: the face is re-rendered frame by frame, so drift arrives as flicker and boil on a clip you already approved. Check the identity landmark on first, middle, and last frames, never a thumbnail. Whether a v2v pass beats rebuilding the keyframe is repair economics — the cost ladder in [failure-modes.md](failure-modes.md).

## Choosing a tool

The full 19-capability matrix for twelve families is in the capability-matrix detail file. If the user's tool is not in it, three questions route it: does it take an input image? a last-frame slot? a negative field or a motion number?

Per-tool routing (full nine-part blocks — surfaces, aspect, priority, rules, typical failure, filled examples — in the per-tool detail file). Budget is a motion-budget ceiling after the duration multiplier and modifiers; duration is already priced there, never discount it twice. Each name is shorthand for a capability class: confirm the product is still offered on the user's surface, and if it is gone, route by surfaces. On image-to-video the still's ratio governs output whatever the aspect control says, so aspect is decided at Step 8 ([image-model-adapters.md](image-model-adapters.md)); never feed a first/last pair at two ratios.

| Family | Best for | Language | Template | Ceiling | Negative field |
|---|---|---|---|---|---|
| Runway | single-shot i2v, brushed region, numeric camera | English | S1, one sentence per moving element | 5 | varies — assume none |
| Veo | picture + sound, dialogue in one pass | English incl. audio | S2 + audio sentence; S4 | 6 (dialogue spends 2, plan picture vs 4) | part (some API) |
| Kling 可灵 | physical weight, multi-stage beats, end frame | Chinese whole prompt incl. negative | S1/S3, ordered stages | 6 | real |
| Luma | keyframe transitions, true loops, character ref | English | S3 | 5, each extend rescored | varies — assume none |
| 即梦/Seedance | Chinese ideation, first/last, vertical, period-Chinese | Chinese whole prompt | S1, 80–130 chars with negative field, 130–180 inline | 5 with face, 8 without | part — check panel |
| 万相 Wanxiang | t2v aesthetic controls, structured multi-shot | Chinese whole prompt | S2; S4 multi-shot | 6; multi-shot segment 3 | real |
| Sora-class | t2v native sound, dense environment, concept | English | S2, single-shot line first | 5 for single-shot control | varies, absent on most consumer |
| Hailuo/MiniMax | subject consistency from one portrait, one beat | match surface, never mix | bracketed camera commands inline, ≤2 | 5 | part |
| Pika | very short single action, parameters, cheap iteration | English | prose <~25 words + flags | 4 | real |
| Vidu | binding character + prop + location references | language of surface incl. role labels | S1/S3, references named by role | 5 | part |
| Midjourney Video | animating a still, look preserved above all | English | S1 slots 3–4 only, camera slot empty | 3 | part, assume inert |
| OSS/ComfyUI (Wan, Hunyuan, LTX) | repeatability, seeds, LoRA identity, own graph | by text encoder; Wan/Hunyuan take Chinese | S1/S3 text + recorded graph | 6, ~8 with pose/depth conditioning | real, separately weighted |

## Night exteriors get beautified

A cross-tool behaviour, not one vendor's bug: models return a nicer night than asked — blacks lifted to grey, every source pulled to one white balance, wet reflective pavement nobody wrote, fog/haze, volumetric beams off every practical. It happens in the still and again in the clip, so suppress it in both prompts or the video model re-beautifies an approved keyframe. Counter positively:

- Name every source separately, own colour, own side: "sodium vapour from camera-left, cold mercury from camera-right, mixed colour temperatures, never balanced to each other."
- State the ground if dry: "dry pavement", "matte asphalt, no standing water" — wet street is the most-added element.
- Ask for noise: "deep black shadows with visible grain in them" stops crushed blacks being "fixed".
- Give a darkness budget: say which part of frame may be unreadable, or all of it is made readable.

With a negative field, six targeted items suppress most of it — `fog`, `volumetric light beams`, `lens flare`, `wet reflective pavement`, `unified colour grade`, `warm cozy lighting` — taking only what this frame could produce ([prompt-lexicon.md](prompt-lexicon.md) owns selection). Without a field, write the positive facts above, never "no fog, no flare": naming the noun is how you get it. Night-register lenses add their own: `negative_prompt_adds` in [19_michael_mann.md](director_styles/19_michael_mann.md) extends this set.

## The motion budget

Subject, camera, environment, and duration draw on one finite pool; exceed it and the model spends coherence — faces warp, hands multiply, costumes change, geometry slides. Score before generating:

| Component | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Subject motion | none | breath, blink, head turn | walk in frame, reach, sit/stand | run, fall, fight, full turn |
| Camera motion | locked | slow single axis (push, pan ≤15°) | dolly with reframe, handheld follow | orbit, crane, whip, multi-axis |
| Environment motion | still | one element (rain, hair, curtain) | two elements or a small crowd | fire + smoke + crowd + water |

Apply in this order only, or scores stop being comparable: 1) sum the three rows, charging every motion once (a scattering crowd is the environment row, not also extra people); 2) multiply by duration — ×1.0 ≤5s, ×1.3 for 6–10s, ×1.6 >10s; 3) add modifiers: +1 per additional person with an independent action, +1 if a face occupies over a third of frame (once, however many faces), +1 for fine hand manipulation, +1 per bound reference beyond the first.

Ceilings on the final number: **4** close character work, **6** medium/wide with people, **8** environment, product, or no legible face. A per-tool ceiling above wins. A director lens's `motion_budget` field is the camera row only (`none`=0, `low`=1, `medium`=2, `high`=3), so a high-motion lens has spent 3 before staging and must buy it back from subject or environment. Worked scores (over-budget qipao alley rebalanced into two clips; two-hander split into singles) are in the worked-examples detail file.

## Duration strategy

- Identity error accumulates with frame index; earliest seconds are cleanest. Face-carrying shot: generate 3–5s. Specific hand work: 3–4s. Generating 10s to use 4 costs more in retries, not less ([production-workflow.md](production-workflow.md)).
- Longer is safe (8–12s) with no legible face, one dominant environmental motion, locked/very slow camera: product, landscape, weather, abstract texture, slow reveal.
- Split one action at the **pivot**, the instant of commitment: clip A ends *at* the pivot, motion in progress; B starts *just after*, already moving. Change angle ≥30°, or on the same axis shot size by ≥2 steps, so the cut reads as coverage not glitch (30-degree rule: [cinematic-language.md](cinematic-language.md); one size step on an unchanged axis stutters). Same angle, different size: build B's first frame by cropping and re-rendering A's last frame. Genuinely new angle: fresh still, carry identity/costume/light from the [continuity bible](continuity-bible.md). Worked latch split in the detail file.
- Extend when the last frame is clean and continuation is low-motion; regenerate from a new keyframe when it already drifts — extends inherit and amplify artifacts.

## Language choice

- Chinese when the tool's UI/documentation are Chinese （即梦/Dreamina, 可灵, 万相, most domestic tools), especially culturally specific subjects: 旗袍, 弄堂, 灯笼, 蓑衣, 皮影 resolve in Chinese and not through English paraphrase; Chinese is also compact under a length cap.
- English when training/documentation are English-first (Runway, Veo, Luma, Sora-class, Pika, Midjourney), and for camera/lighting terms inside an English or mixed prompt — focal lengths, `dolly in`, `rack focus`, `key light`, `f/2` are stable in English.
- Mixed prompts: on an English-first tool with culturally specific subject matter, subject/costume/set/untranslatable nouns in Chinese, camera and lighting in English. On a Chinese-UI tool never mix — the whole prompt is Chinese, craft terms included （固定镜头, 逆光硬光, 中景, 机位齐腰高度）, written as native Chinese, not word-by-word translation ([prompt-lexicon.md](prompt-lexicon.md)).
- Never write the prompt twice in one field; keep the other-language mirror in the shot plan and mark which was sent.
- Retries: never switch language between them (every token changes, comparison invalid). One clause, same language, keep the seed.

## Negative constraints

The negative-prompt library, EN/中文 pairs, and banned words are owned by [prompt-lexicon.md](prompt-lexicon.md) — read them there, do not duplicate from memory.

- Real negative field (snapshot: Kling, 万相, Pika, open-source graphs; Veo/Vidu on some surfaces — confirm on your surface): every exclusion goes there, positive prompt free of "no". Four to six targeted items beat thirty; a bloated field dilutes each term.
- No field, or unconfirmable (Runway, Luma, most consumer surfaces, Sora-class depending on surface): convert each exclusion to a positive fact — "no extra people" → "the platform behind her is empty"; "no text" → "the shop signage is blank cloth". Negation in a positive prompt is unreliable and sometimes summons the thing. This version is safe on both, so when in doubt write it.
- Never negate what the image already prevents: on i2v, costume/era/set exclusions waste tokens. Reserve exclusions for temporal failures — identity change, extra limbs, camera behaviour, scene cuts.

## Decision table — user statement to route

| The user says | Route |
|---|---|
| "I have a keyframe I like, make it move" | S1 |
| "No images yet, generate from text" | S2 |
| "I have a start and end image" | S3 |
| Names a tool and a shot, nothing about assets | S1 by default for any shot with a person (say so in one line, append a two-line S2 variant); S2 only for plates, inserts, no legible face |
| "It supports timestamps / a sequence in one go" | S4 |
| "My tool has a camera slider" | S1 with camera slot empty; set move in UI, delete camera words |
| "My tool has a motion brush" | S1 restricted: brush only the moving region, zero global motion |
| "My tool has a negative field" | any shape; exclusions move out of the positive prompt |
| "My tool has no negative field" | any shape; each exclusion rewritten as a positive fact |
| "It generates audio" | S2 or S4; audio sentence naming sources, "no music" if scoring later |
| "Character must look the same across shots" | S1 or S3; bind reference, lock seed, log both in continuity bible |
| "It keeps cutting to other angles" | S2; "one continuous shot, no cuts" first, drop to one action |
| "Clip too short for my action" | S1 twice, split at pivot; angle ≥30° or two size steps on same axis |
| "I have the clip, the look is wrong" | no shape change; v2v at adapter step, check identity first/middle/last frames |
| "It came out warped / melty" | rescore the motion budget; cut the highest component first |
| "It looks like a slideshow" | S1; regenerate keyframe mid-action ([image-model-adapters.md](image-model-adapters.md)) |
| "I don't know what my tool supports" | ask: input image? last-frame slot? negative field or motion number? |

Symptom-driven repair beyond this table: [failure-modes.md](failure-modes.md). Finished prompt-pack format: [../assets/video-prompt-template.md](../assets/video-prompt-template.md).

## Detail Files

- `~/workspace/custom-skills/cinematic-director/references/ai-video-capability-matrix.md` — the two 19-capability matrices for twelve families, legend (`yes`/`part`/`no`/`varies`), and length classes. Open with `muse.read` when choosing a tool or checking which surfaces a family usually exposes.
- `~/workspace/custom-skills/cinematic-director/references/ai-video-per-tool-adapters.md` — full nine-part block per family (best for, surfaces, language, aspect, priority, template, rules, typical failure and fix, budget), including 即梦 prompt-length windows and filled Chinese/English examples. Open with `muse.read` when the user names a tool and you need its specific rules before writing the prompt.
- `~/workspace/custom-skills/cinematic-director/references/ai-video-worked-examples.md` — the door scene in all four shapes, the v2v beautified-clip instance, motion-budget worked scores (qipao alley, two-hander), and the latch pivot split. Open with `muse.read` when you want a filled example to copy the shape of, or to check a score.
