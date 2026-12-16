# AI Video Per-Tool Adapters (detail)

Detail for [ai-video-tool-adapters.md](ai-video-tool-adapters.md). Open when the user names a tool (or a family with the same surfaces) and you need its language, surfaces, rules, typical failure, or budget ceiling. Snapshot 2026-08.

Each block has the same nine parts: Best for, Surfaces to exploit, Language, Aspect, Priority, Template, Rules, Typical failure and fix, Budget. The last is a motion-budget **ceiling** — a number on the shared scoring model in [ai-video-tool-adapters.md](ai-video-tool-adapters.md), read after the duration multiplier and the modifiers have been applied. Duration is already priced there, so never discount for it a second time in a per-tool rule.

Three rules run across every block, so they are stated once here instead of twelve times:

- Vendor names. Each heading names a capability **class**; the name is shorthand for the class, not a promise that the product is on sale. Products get renamed, folded into a suite, moved behind a different tier, or withdrawn between snapshots. Confirm the product is still offered on the surface the user actually has before you plan a shoot around a block — and if it is gone, the block still routes: find whichever product now exposes that set of surfaces and read the block against it.
- Negative field. Where the surface exposes one, put every exclusion in it and keep the positive prompt free of the word "no". Where no negative field is exposed, convert every exclusion into a positive fact about the frame — "the platform behind her is empty", not "no extra people". Each block's Rules line says which case that family is usually in. Where the matrix reads `part` or `varies` the answer differs by surface and tier, so look at the panel in front of you; if you cannot confirm a field, write the prompt as though there is none, because that version is safe on both.
- Aspect. On image-to-video the input still's ratio governs the output whatever the tool's aspect control says, so the aspect decision is really made at Step 8 and the video tool inherits it — see [image-model-adapters.md](image-model-adapters.md). Each block's Aspect line therefore covers the text-to-video path and names ratio *classes* (landscape / portrait / square), never a preset list, because preset lists change.

### Runway family

- Best for — single-shot image-to-video off a still you already like; motion confined to a region; camera moves set numerically rather than described.
- Surfaces to exploit — motion brush (paint only what moves), camera-control sliders, reference images for identity, seed.
- Language — English, in the positive prompt and in any negative field; the training and the documentation are English-first, and craft terms are more stable in English here than anywhere.
- Aspect — landscape, portrait, and square classes on the text path. On image-to-video the input still's ratio governs, so compose the delivery ratio in the keyframe.
- Priority — subject motion, environmental motion, camera (only if not set by slider), pace, identity lock.
- Template — S1, one sentence per moving element, nothing else.
- Rules — if a camera slider is set, remove every camera word from the text or you get two superimposed moves. The negative field is `varies` here, so unless you can see one on the surface in front of you, convert every exclusion into a positive fact about the frame: "the street behind her stays empty" beats "no extra people". Brush the smallest region that tells the story. Turning a subject around is the most reliable way to get mush (F3 in [failure-modes.md](failure-modes.md)) — a brush does not save a rotation, so restage the turn as two clips or start from a still already part-way through it.
- Typical failure and fix — the whole frame drifts when you only wanted a hand to move. Fix: brush the hand alone, zero the camera slider, delete all camera language.
- Budget — ceiling 5. One brushed region with the camera slider at zero is the cheapest configuration in these adapters; spend the savings on length, not on a second moving element.

### Veo family

- Best for — picture and sound in one pass; dialogue-carrying shots; prompts written as an actual shot description.
- Surfaces to exploit — native audio, prompt-level timestamps, negative prompt where the API exposes it, image input, reference "ingredients" where the surface offers them.
- Language — English throughout, including the audio sentence and any negative field.
- Aspect — landscape and portrait classes; generate native rather than cropping a landscape result, because this family composes headroom and lead room for the ratio it was told.
- Priority — shot description (size / angle / lens), subject action, camera, light source, audio, constraints.
- Template — S2 with an explicit audio sentence; S4 for multi-shot.
- Rules — write audio as its own sentence naming sources, or expect a score composed under your scene: "Audio: rain on a tin awning, one distant dog, no music." Say "no music" whenever you intend to score in the edit — that is the one licensed negation in a positive prompt on this family, because it lands as an audio instruction rather than as a visual noun. The negative field is `part`: it exists on some API surfaces and not in most consumer ones, so unless you can confirm it, convert every visual exclusion into a positive fact about the frame. One speaker per clip if you need clean lip-sync; see [sound-and-dialogue.md](sound-and-dialogue.md).
- Typical failure and fix — an unrequested orchestral bed plus a camera move you never asked for. Fix: add "no music, no score" and state stillness positively — "the camera is locked and does not move."
- Budget — ceiling 6, but a clip carrying spoken dialogue spends 2 of it before you stage anything, so plan the picture against 4.

### Kling 可灵 family

- Best for — physical action with weight, body mechanics, multi-stage beats, end-frame-controlled transformation.
- Surfaces to exploit — where the UI exposes them: 首尾帧 (first/last frame), 运镜 (camera presets), 运动笔刷 (motion brush), the negative-prompt field, 对口型 (lip-sync) as a second pass, 延长 (extend).
- Language — Chinese, the whole prompt including craft terms (固定镜头, 中景, 逆光硬光), and Chinese in the negative field too. This is a Chinese-UI family; an English prompt is a translation the model has to undo first. Keep an English mirror in the shot plan and mark which one was sent.
- Aspect — landscape, portrait, and square classes on the text path. The 首尾帧 and image-to-video paths inherit the stills you supply, so set 9:16 in the keyframe rather than in the video panel, and never feed a pair whose two frames are different ratios.
- Priority — action progression in order, body mechanics, camera reaction to the motion, end pose, identity lock.
- Template — S1 or S3, with the action written as ordered stages.
- Rules — the negative field is real on this family: put every exclusion there and keep the positive prompt clean. Where a surface or tier does not expose it, convert every exclusion into a positive fact about the frame. Generate silent, then run lip-sync as a separate pass; asking for speech and performance in one generation tends to cost you both. A camera preset plus camera words is a double move — pick one. A body rotation is the most reliable way to get mush (F3 in [failure-modes.md](failure-modes.md)); this family holds weight better than most, but a full turn-around still wants a first/last pair or two clips rather than one prompt.
- Typical failure and fix — the action completes in the first second and the subject then idles or loops. Fix: write three ordered stages with a named end pose ("…ends with his weight fully on the back foot, head still turned"), and shorten the clip.
- Budget — ceiling 6. Because the multiplier already prices length, staged action at length busts the ceiling on arithmetic alone; extend a short clean take rather than asking for one long take.

### Luma Dream Machine family

- Best for — keyframe-driven transitions, true loops, character-reference binding, chained extends.
- Surfaces to exploit — start and end keyframe slots, character reference binding (an `@`-style tag typed into the prompt, where the UI exposes it), visual style reference, loop toggle, extend.
- Language — English, prompt and reference tags alike.
- Aspect — landscape, portrait, and square classes on the text path; keyframe-driven and loop work inherits the frames you supply, and a first/last pair at two different ratios is a guaranteed morph.
- Priority — character reference, one action, camera tag, environment, endpoint.
- Template — S3.
- Rules — the negative field is `varies` here, so assume there is none unless you can see one and write every exclusion as a positive fact about the frame. Keep both keyframes in one lens family and one light state; what comes back reads as an interpolation between the two frames rather than a re-lit scene, so a light change across the pair usually returns as a cross-fade. A loop only closes if the last frame genuinely matches the first, so design a returning pose. Each extend inherits the previous clip's drift — re-anchor with a fresh keyframe every two or three extends.
- Typical failure and fix — the face morphs across the interpolation. Fix: shrink the gap between keyframes (promote the midpoint to its own clip) and keep head size within roughly 20% between the two frames.
- Budget — ceiling 5, and each extend is scored from scratch against the same 5, so never stack a camera move onto an extend.

### 即梦 Jimeng / Dreamina / Seedance family

- Best for — Chinese-language ideation, first/last-frame work, vertical short-form, fast iteration, period-Chinese subject matter.
- Surfaces to exploit, where the UI exposes them — 首尾帧 (first/last frame), 运动幅度 (motion amplitude), 运镜 (camera presets), 种子 (seed), reference images and 角色参考 (character reference), 负向提示 (negative prompt) on some surfaces, multi-shot on the Seedance side. These surfaces are renamed and reshuffled often; read the panel in front of you rather than this list.
- Language — Chinese, the whole prompt including craft terms (固定镜头, 机位齐腰高度, 逆光), and Chinese in the negative field where one is exposed. Culturally specific nouns are the main reason: 旗袍, 弄堂, 蓑衣 resolve here and their English paraphrases do not.
- Aspect — vertical is first-class on this family: landscape, portrait, and square classes on the text path. The 首尾帧 and image-to-video paths inherit the stills, so a native 9:16 short is composed at Step 8, not chosen here.
- Priority — 镜头 (camera), 主体起始状态 (subject start state), one action, environmental detail, end state, consistency lock.
- Templates — both language variants below.
- Rules — 负向提示 is `part` on this family: it appears on some surfaces and tiers and not on others, and the whole negative strategy inverts on that one fact, so check the panel before you write. **Where the field is exposed, put every exclusion in it as a plain comma-separated list and keep the positive prompt free of 不 and 没有** — the one exception is a withheld action that *is* the beat, as 不敲门 (she does not knock) is in the example below. **Where no negative field is exposed, convert every exclusion into a positive fact about the frame**: 门始终关着 (the door stays closed) rather than 不要开门, 走廊里只有她一个人 (she is the only person in the corridor) rather than 不要出现别人. A negation inside the positive prompt is unreliable here and often summons the noun it names. Concise Chinese generally outperforms verbose English on the Chinese UI; for the working length, see the two windows below. On 运动幅度, the number of steps and the default both change between builds, so do not plan against a specific value: whatever scale your build exposes, set it to the lowest setting that still produces the action, and treat the default as too high for any shot where a face fills more than a third of the frame. Same for length — pick the shortest offered option that fits the action rather than assuming 3s is on the menu. Once a take is close, lock the seed and change exactly one clause per retry.
- Typical failure and fix — the face shifts subtly at high motion amplitude. Fix: lower the amplitude to the lowest setting that still moves, pick the shortest duration option that fits the action, restate 保持同一张脸 (keep the same face).
- Budget — ceiling 5 with a legible face in frame, 8 without one.

Prompt length, as two numbers rather than one. Count every character including punctuation — that is what a character counter in the panel shows you — and treat both as budgets for legibility, not as documented input limits:

- **80–130 characters** when the surface exposes 负向提示 and the exclusions live there. The prompt then carries slots 1-6 of S1 only.
- **130–180 characters** when exclusions must be written inline as slot 7. The extra 50 characters are the exclusion clause and nothing else; if you are over 180, you are re-describing something the input still already proves.

The 中文变体 in [../assets/video-prompt-template.md](../assets/video-prompt-template.md) is 157 characters and carries its exclusions inline, which puts it in the second band; the example below is 91 and carries none, which puts it in the first.

Filled on the door scene, 中文, 91 characters counting punctuation (79 of them Han) — inside the first window above, with exclusions assumed to be living in the negative field (score 3):

```text
固定镜头。她正面对着关着的房门，双手抱着叠好的外套；随后缓慢放低到腰间，
头向左转开，不敲门。头顶灯管闪了一下。结尾停在下巴转向画左、外套仍在手中。
保持同一张脸、同一套衣服、同一光线。
```

The same prompt in English, for the shot plan and for English-first surfaces:

```text
The camera is locked. She stands square to the closed door, the folded coat held in both hands,
then lowers it slowly to waist height and turns her head left, away from the door, without
knocking. The overhead strip light flickers once. End with her chin turned off-frame left and the
coat still in her hands. Same face, same clothes, same light.
```

### 万相 Wanxiang family

- Best for — text-to-video with aesthetic controls, structured multi-shot descriptions, Chinese-language subject matter, and a working negative field.
- Surfaces to exploit, where the surface you are on exposes them — t2v and i2v, 首尾帧, negative prompt, seed, style/aesthetic controls, overall-plus-numbered-shots multi-shot input.
- Language — Chinese, the whole prompt including craft terms, and Chinese in the negative field. The multi-shot 整体描述 block is Chinese too; mixing an English identity lock into a Chinese overall block is the fastest way to have it ignored.
- Aspect — landscape and portrait classes on the text path; image-to-video and 首尾帧 inherit the stills.
- Priority — text-to-video: subject, scene, motion, aesthetic control, style. Image-to-video: motion and camera only.
- Templates — S2 for t2v; S4 for multi-shot.
- Rules — the negative field is real on this family: every exclusion goes there and the positive prompt stays clean. For image-to-video, strip every adjective describing something the image already shows; contradicting adjectives make it re-render the subject. In multi-shot, identity and palette locks belong in the overall block only, and so does the negative list — a per-segment exclusion is read as a segment topic.
- Typical failure and fix — shots 2 and 3 look like a different film. Fix: move identity, palette, and light into the overall block; reduce each shot line to action plus camera.
- Budget — ceiling 6 for a single shot. In a multi-shot prompt score each segment on its own against a ceiling of 3, because every segment is drawing on one shared generation pass.

Filled on the door scene. Note that every identity and lighting fact sits in 整体描述 and none of it repeats in the numbered shots:

```text
整体描述：夜晚，狭窄的公寓走廊，棕色地毯，头顶一支日光灯管。三十多岁女性，深色头发挽起，
炭灰色羊毛大衣，手里抱着一件叠好的灰外套。全片保持同一张脸、同一套衣服、同一走廊光线。只用硬切。
镜头 1 [0-3s]：中景 平视 她在门前停下，把叠好的外套微微抬起 固定镜头。
镜头 2 [3-6s]：特写 她空着的手抬向门板，又停住 固定镜头。
镜头 3 [6-10s]：远景 她转身背对镜头走开 缓慢推近。
```

English mirror for the shot plan (send the 中文 version to the tool):

```text
Overall: night, narrow apartment corridor, brown carpet, one overhead fluorescent strip. Woman in
her thirties, dark hair pinned up, charcoal wool coat, carrying a folded grey coat. Same face, same
clothes, same corridor light throughout. Hard cuts only.
Shot 1 [0-3s]: medium, eye level, she stops at the door and lifts the folded coat slightly, camera locked.
Shot 2 [3-6s]: close-up, her free hand rises toward the door and stops, camera locked.
Shot 3 [6-10s]: wide, she turns and walks away from camera, slow push in.
```

### Sora-class

- Best for — text-to-video with native sound and dense environmental detail, and concept exploration where you can tolerate the model directing itself.
- Surfaces to exploit — the prompt, image or cameo reference where exposed, aspect ratio, remix. Very few numeric knobs.
- Language — English, prompt and audio sentence alike.
- Aspect — landscape, portrait, and square classes, usually chosen before generation rather than exposed as a field you can revise; portrait is well supported, so generate native for vertical rather than cropping.
- Priority — single-shot instruction, shot description, action, camera, sound, what stays fixed.
- Template — S2, with the single-shot instruction in the first sentence.
- Rules — the negative field is `varies` and is absent on most consumer surfaces, so write every exclusion as a positive fact about the frame; this family in particular reads a bare negation as a topic and renders it. The behaviour to plan around, as of the 2026-08 snapshot, is a tendency to cut to new angles unbidden; a release can retire it, so before you spend the single-shot instruction across a whole shot list, generate one clip without it and see whether the model still cuts. While it does, if you need one continuous take, say so first: "One continuous shot. No cuts, no angle changes." Write the soundscape explicitly or it invents dialogue and music. With little or no seed control, reproducibility comes from prompt precision, not from re-rolling.
- Typical failure and fix — your one shot comes back as a three-shot mini-scene. Fix: single-shot instruction up front, exactly one action, and a duration sized to that one action.
- Budget — ceiling 5 if you want single-shot control. Whatever you leave unspent, the model spends on cuts you did not ask for.

### Hailuo / MiniMax family

- Best for — subject consistency from a single portrait; action that resolves in one beat; bracketed camera instructions where the director-style variant supports them.
- Surfaces to exploit — subject reference from one clean portrait, bracketed camera commands where available, image-to-video.
- Language — match the surface you are on: the domestic UI wants Chinese including craft terms, the international one wants English. Do not mix — a Chinese subject description inside an English prompt on the international surface binds weakly. Bracketed camera commands stay in whichever language the documentation for that surface writes them in.
- Aspect — often fixed by model and tier rather than chosen, so treat it as `part`: on image-to-video the input still decides, which is the reliable lever, and for a native vertical short that is the one you use.
- Priority — subject reference, camera bracket, action, environment, end state.
- Template — bracketed camera commands inline, at the sentence they govern.
- Rules — the negative field is `part`: unless you can see one on your surface, write every exclusion as a positive fact about the frame. Where bracketed commands are supported they tend to land more reliably than prose camera description; use at most two per clip. The subject reference wants a frontal portrait, even light, no occlusion, no extreme expression.
- Typical failure and fix — the face over-performs, cycling through exaggerated expressions. Fix: name an expression endpoint instead of an emotion — "ends on a small held half-smile", not "she looks happy".
- Budget — ceiling 5; two bracketed camera commands already spend 1-2 of it.

```text
[Push in] She stands at the counter, hands flat on the wood, and slowly raises her eyes to the door.
[Static shot] She holds the look. Steam drifts from the cup beside her. Ends with her jaw set.
```

### Pika family

- Best for — very short clips built on a single action, parameterized control, effect-driven shots, cheap iteration.
- Surfaces to exploit — parameter flags for motion strength, negative prompt, seed, aspect, camera; region modification; extend.
- Language — English, prose and flags alike.
- Aspect — an explicit aspect flag is exposed on the text path; set it rather than cropping. Image-to-video inherits the still.
- Priority — subject and action, camera parameter, motion strength, negatives.
- Template — a short prose sentence followed by flags; keep prose under about 25 words.
- Rules — the negative flag is real here: every exclusion goes in it and the 25-word prose sentence carries none. Parameters beat adjectives every time: set motion numerically rather than writing "subtle motion". Use the lowest motion setting for anything with a face. Extends compound artifacts, so extend at most once from a clean take.
- Typical failure and fix — the clip is three seconds and the action never completes. Fix: choose an action that genuinely fits three seconds — a look, a turn, a reach — and put the follow-through in the extend.
- Budget — ceiling 4.

### Vidu family

- Best for — binding several references at once (character, prop, and location from separate images) into one shot.
- Surfaces to exploit — multi-image reference binding, start and end frames, t2v and i2v.
- Language — the UI ships in both; write in the language of the surface you are on, and keep the reference-role labels in that same language so the binding phrase and the reference list match.
- Aspect — landscape and portrait classes on the text path; reference-bound and first/last work inherits the frames you supply, so bring every bound reference in at the delivery ratio.
- Priority — reference roles, the interaction between them, camera, end state.
- Template — S1 or S3 with each reference named by role.
- Rules — the negative field is `part`: where it is not exposed, convert every exclusion into a positive fact about the frame. Label references explicitly in the prompt ("the woman from reference 1 lifts the lantern from reference 2"). Background references tend to bind more weakly than subject references, so describe the location in words as well. Give bound characters clearly different hair, silhouette, and costume value.
- Typical failure and fix — two bound characters converge on one face. Fix: increase visual distinctness between the references and separate the characters in depth in the described blocking; see [blocking-and-staging.md](blocking-and-staging.md).
- Budget — ceiling 5. The global `+1 per bound reference beyond the first` modifier already prices the binding, so do not also lower the ceiling; three bound references leave almost nothing for camera.

### Midjourney Video

- Best for — animating a still whose look you want preserved above everything else.
- Surfaces to exploit — image-first animation, a low/high motion setting rather than a numeric one, extend.
- Language — English.
- Aspect — inherited from the still, and only from the still: this family has no meaningful aspect decision of its own, so the delivery ratio is composed at Step 8 and the animation pass follows it.
- Priority — what moves, how much, nothing else.
- Template — S1 with slots 3 and 4 only: one subject motion, one environmental motion. Leave the camera slot empty rather than filling it with words the tool will not honour.
- Rules — the negative field is `part` on the animation pass and should be assumed inert: put the exclusion in the still instead, where the image model does have one, and write the video prompt as positive facts only. Treat it as a look-preserver, not a director. Low motion for any shot containing a face; high motion only for environment, weather, or abstract texture. Prose camera direction tends to land weakly here, so do not plan camera-led shots on this surface; if the panel has grown a camera control since the 2026-08 snapshot, that is the first claim to retest — one clip — before you route a camera-led shot back to it. Assume you are budgeting a full sound pass in the edit, and check the current documentation before promising anyone a native audio track.
- Typical failure and fix — you ask for a dolly-in and get a generic slow drift. Fix: bake the camera position into the still (generate the framing you want) and use video only for micro-motion; or move that shot to a tool with camera control.
- Budget — ceiling 3.

### Open-source / ComfyUI class (Wan, HunyuanVideo, LTX)

- Best for — repeatability, exact seeds, LoRA-locked identity, first-last-frame nodes, and any control you are willing to build yourself.
- Surfaces to exploit — seed, CFG, sampler and steps, the flow-shift control where the model exposes one, LoRA strength, first-last-frame nodes, pose/depth/edge conditioning, masks, frame count and fps.
- Language — decided by the text encoder the graph loads, not by you: English for most, while Chinese-native bases (Wan, Hunyuan) take Chinese directly and lose less on culturally specific nouns. Check which encoder is in the graph before assuming, and never switch language mid-comparison.
- Aspect — you set width and height as numbers, so any ratio you want; stay near the base model's training resolutions, because composition degrades before motion does when you stray far from them.
- Priority — the conditioning graph first, the prompt second. Prompt wording matters less here than for any other family in these adapters.
- Template — S1 or S3 text, plus a recorded graph.
- Rules — negative conditioning is real and separately weighted here, so every exclusion goes in the negative node and the positive prompt carries none. Fix the seed and change one node per iteration; log the graph hash alongside the shot ID in the [continuity bible](continuity-bible.md). Duration is `frame_count / fps` — decide it as a number, not a wish. Pose or depth conditioning buys back motion budget that prompt words cannot.
- Typical failure and fix — frame 1 is excellent and quality degrades steadily past the midpoint. Fix: fewer frames per pass and chain them, or lower the motion conditioning strength.
- Budget — ceiling 6, raised to roughly 8 when motion is driven by pose or depth conditioning instead of by words: the conditioning supplies geometry the model would otherwise have to invent, which is what the budget was paying for.
