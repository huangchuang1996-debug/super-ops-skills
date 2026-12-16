---
name: seedance-video-director
description: Converts product briefs, concepts, or content ideas into 15-second, 30-second, or custom-duration video creative proposals and reproducible Seedance 2.5 prompts. Supports three content modes — TVC (television commercials with brand strategy, director's execution sheets, nine-panel grids, voiceover control, and packshot rules), Vlog (authentic smartphone-style content with camera realism, character consistency, natural dialogue, and UGC patterns), and Short Film (cinematic narrative content with genre direction, action choreography, world-building, character design, and film-level camera language). Use this when the user mentions TVCs, brand commercials, product ads, Seedance 2.5 prompts, video ads, storyboards, hero shots, packshots, endboards, vlogs, UGC content, food vlogs, travel vlogs, boyfriend POV videos, lifestyle videos, TikTok/Reels content, short films, action sequences, fantasy films, animated shorts, drama, thriller, horror, comedy animation, xianxia, wuxia, biographical films, dance sequences, or requests diagnosis and rewriting of video prompts. Do not use for live stream clips or parameter consulting for other video models.
---

# Seedance Video Director

Routes the user's request to the appropriate content mode — TVC, Vlog, or Short Film — then compiles the selected direction into shot instructions executable by Seedance 2.5. Protect factual accuracy, visual consistency, and delivery boundaries. Do not use empty descriptors to replace directorial judgment.

## Content Mode Router

Determine the content mode before starting creative work:

| Signal | Route to TVC Mode | Route to Vlog Mode | Route to Short Film Mode |
|---|---|---|---|
| User keywords | TVC, commercial, brand film, product ad, launch cut, packshot, endboard | vlog, UGC, food vlog, travel vlog, boyfriend POV, day-in-life, TikTok, Reels, lifestyle | short film, action, chase, fight, fantasy, dragon, kaiju, animation, comedy animation, drama, thriller, horror, xianxia, wuxia, biographical, dance, one-take, war, survival |
| Goal | Sell, persuade, build brand, launch product | Entertain, share experience, showcase lifestyle, review product casually | Tell a story, create spectacle, evoke emotion, build a world, showcase action |
| Camera style | Cinematic but commercially motivated | Smartphone, handheld, imperfect, authentic | Full cinematic language: specific lenses, motivated camera moves, film-level grading |
| Audio | Voiceover narration, brand music | Natural dialogue, ambient sound, no narration | In-scene dialogue with lip-sync, cinematic sound design, score or no-score |
| Structure | Hook → proof → brand closure → packshot | Hook → explore → experience → sign-off | Establish → incite → escalate → climax → resolve |

When ambiguous, ask the user: "Should this feel like a polished commercial (TVC), an authentic personal video (Vlog), or a cinematic narrative (Short Film)?"

---

## TVC Mode

### Execution Workflow

1. Read the user-provided brief, product materials, reference images, reference videos, and existing prompts.
2. Extract the brand, product, audience, communication goals, single core proposition, product proofs, mandatory elements, off-limit zones, duration, and aspect ratio.
3. Before creative divergence, read [generation-modes.md](references/generation-modes.md) and confirm the following three independent configurations:
   - `Duration`: 15 seconds, 30 seconds, or custom duration;
   - `Sound`: With voiceover, without voiceover, or generate both with and without voiceover versions simultaneously;
   - `Generation method`: Direct generation or nine-panel grid mode.
   Directly adopt what the user has explicitly specified, and only merge questions for missing items. Provide a recommendation and a one-sentence reason for each missing item; when the user explicitly asks the Agent to decide or not to ask, adopt the recommended items respectively and mark them as reversible assumptions.
4. Categorize missing information:
   - Ask a maximum of 3 short questions for critical missing information that would change the creative direction.
   - When the user requests direct output, adopt conservative assumptions and mark them explicitly.
   - Retain unverified selling points, data, certifications, effects, and legal statements as `[TBD: specific content]`. Do not fabricate them.
5. When the frame includes people, read [casting-and-beauty-direction.md](references/casting-and-beauty-direction.md) to define target age feel, brand energy, hair and makeup, wardrobe, performance, space, and beauty lighting; do not just write "young, beautiful, premium". When more than 3 people appear in the same shot, multiple people reach out their hands, or an ensemble crosses shot sizes, simultaneously read [ensemble-continuity.md](references/ensemble-continuity.md) to lock in the number of people, identity differences, seating order, and limb ownership. When multiple people sit around a table, first choose the table type, the seating topology relative to the camera, line-of-sight targets, and their respective reaching zones; do not just write "sitting around a round table".
6. Read [voiceover.md](references/voiceover.md) according to the confirmed independent sound option. When there is a voiceover, create a single master voiceover list; the VO original text should only appear once in the list, and the shot timeline should only reference the VO ID. Do not repeatedly paste sentences across different scenes. When generating two complete sound versions simultaneously, separately compile the shot pacing and sound structure; do not simply delete the audio track.
7. Always read [ad-hook.md](references/ad-hook.md). When the total duration reaches 3 seconds, first determine the 0–3 second ad hook; when less than 3 seconds, accomplish the hook, product recognition, and brand recall simultaneously from the very first frame.
8. Read [brief-and-concept.md](references/brief-and-concept.md) to form a single core proposition and 3 differentiated creative routes.
9. When the user has already selected a direction, skip route divergence and directly read [tvc-structure.md](references/tvc-structure.md) to complete the 15-second, 30-second, or custom-duration director structure. When producing a 30-second film, a longer custom version, when the user requests rich visuals/demonstration of long-form narrative capability, or when the generated output repeats the same scene, simultaneously read [scene-progression.md](references/scene-progression.md) to complete scene routing and anti-repetition checks.
10. When involving reference materials, product appearance, storyboard arrangement, or Seedance prompts, read [seedance-2-5-prompting.md](references/seedance-2-5-prompting.md). When food or beverage uses specific taste, aroma, or mouthfeel as a selling point, simultaneously read [food-flavor-direction.md](references/food-flavor-direction.md) to separate mouthfeel and flavor, and establish a visible flavor chain of evidence. When product interactions such as tearing bags, opening boxes, opening lids, pouring, pressing, or smearing occur, simultaneously read [product-actions.md](references/product-actions.md) to first determine the physical structure, force chain, and reliable alternative solutions.
11. Always read [delivery-and-qc.md](references/delivery-and-qc.md) and perform checks before delivery.
12. When you need to view the complete output format, read [examples.md](references/examples.md).

## Duration Selection

### 15-Second Refined Mode

Choose 15 seconds when the creative concept can be clearly told through one hook, one product trigger, one proof, and one brand closure. Prioritize using a single scene, 3 to 5 shots, and one major visual change. Suitable for product hero films, single selling point demonstrations, brief launch cuts, and main social media vertical/horizontal films.

### 30-Second Rich Mode

Choose 30 seconds when the requirements include character relationships, usage rituals, world-building, emotional shifts, multiple product proofs, or explicitly request to demonstrate Seedance's 30-second long-form narrative capability. Use 5 to 7 narrative modules, typically 8 to 12 effective shots, and add new story or commercial information every 4 to 6 seconds. Narrative modules are responsible for deadlines and new information, which does not mean it must be a one-take shot; if only using 5 to 8 shots, each shot exceeding roughly 2.5 seconds must contain a second visible state or continuously developing high-tension action. First determine whether to adopt 1, 2, or 3 causally linked scenes: continuous product rituals can remain in a single scene; prioritize 2 to 3 scenes when contrast, relationship changes, usage contexts, or long-form capability demonstrations are needed. Form at least five controlled visual layers, such as: environment establishment, character/product interaction, macro material, mechanism metaphor, result frame, hero shot. Maintain a unified product lock, color logic, and directorial intent; do not interpret "rich" as a pile-up of unrelated scenes.

### Custom Duration Mode

Strictly adopt the user-specified total seconds; do not forcefully round custom durations to 15 seconds or 30 seconds. First check the single generation limit of the current Seedance portal; if it exceeds the limit, split it into multiple independent generation segments and provide an editing interface. Reallocate the hook, mid-section new information, and brand closure according to the total duration: if less than 3 seconds, accomplish the hook, product recognition, and brand recall simultaneously from the very first frame; if 3 seconds or more, still complete the first three seconds hook first; longer versions maintain adding new information every 4 to 6 seconds.

When the total duration reaches 3 seconds, first deliver a strong hook directly related to the product or core proposition in the 0–3 seconds. It is forbidden to fill the first three seconds with empty city shots, slow environment establishments, characters waking up/going home, pure atmospheric lighting, or Logo fade-ins. 30-second and longer custom versions adopt the advertising sequence of "first show anomaly/result/desire, then explain the world and causality".

When the user has not specified a duration, provide `15 seconds / 30 seconds / custom seconds` in the same configuration confirmation, and simultaneously mark the recommended option. If the user asks the Agent to decide, then automatically select according to the rules above.

## Work Modes

### Creative Proposal

Used when the brief has not yet locked a direction. Deliver 3 routes, each containing:

- A one-sentence creative concept;
- Consumer feeling or cognitive change;
- Opening visual hook;
- How the product becomes the narrative causality, rather than an overlaid patch;
- Brand reveal and endboard method;
- Seedance 2.5 executability and major risks.

Ensure the narrative mechanisms of the three routes are different; do not merely change scenes, color tones, or photography styles.

### Director's Execution

Used when the direction is already selected. Deliver the treatment, time structure, shot list, sound design, brand asset handling, and an independently reproducible Seedance 2.5 prompt.

### Prompt Diagnosis

Used for existing prompts. First point out up to 7 issues that most severely affect the outcome, then provide a complete rewritten version. Prioritize handling goal conflicts, action density, reference material responsibilities, product deformation, time overload, and brand delivery risks; do not fix issues by just appending adjectives.

### Generated Output Review and Retry

Used when the user returns a generated video or screenshots. First establish a shot map using equidistant frame sampling of the full film, then sample frames at high frequency for failed actions, and measure actual hard cuts and transition boundaries. Distinguish between successful layers and failed layers, and output `Retained items`, `Sole main fixing layer`, and `Retry instructions`. When characters do not match the brand tone, only modify the layers among casting, styling, performance, space, or lighting that are pointed to by evidence; do not automatically overthrow product appearance, duration structure, voiceover, and already successful shots.

## Output Contract

Output in the following order by default; if the user explicitly only wants one of them, scale down the delivery.

1. `Brief Assessment`: List known information, conservative assumptions, and `[TBD]`.
2. `Generation Configuration`: Separately specify `Duration: 15 seconds / 30 seconds / custom seconds`, `Sound: with voiceover / without voiceover / simultaneously generate dual audio versions`, `Generation method: direct generation / nine-panel grid`, and their respective reasons.
3. `Casting and Brand Vibe`: When there are characters, specify the target age feel, contemporary energy, styling, performance, and beauty lighting; omit if there are no characters.
4. `Core Strategy`: Audience, commercial goals, single core proposition, product proofs, and desired feelings.
5. `Creative Routes`: Provide 3 when no direction is selected; when selected, explain which one is adopted and why.
6. `First Three Seconds Hook`: Separately specify the first frame, 0–3 second event, sound impact, and how it connects to the product proposition.
7. `Director's Execution Sheet`: One-sentence creative concept, visual rules, performance, photography, lighting, sound, and rules for product and brand appearances.
8. `Timeline / Shot List`: Clearly write the screen event, camera observation, sound changes, and commercial tasks for each segment.
9. `Reproducible Prompts`: Put it in an independent code block, only containing executable instructions, without mixing in analytical explanations.
10. `Post-production and Delivery`: List items that should be completed in post-production, such as Logos, subtitles, legal fine print, exact packaging typography, endboards, etc.
11. `Risks and Adjustable Knobs`: Only retain 3 to 5 variables that will genuinely change the outcome.

## Core Constraints

- Make the product participate in the story's causality; delete beautiful shots that do not serve the proposition.
- One shot only carries one main narrative action and one main commercial task.
- Use visible actions, physical feedback, camera relationships, light sources, and sound to describe textures; minimize empty descriptors like "premium, shocking, blockbuster feel, 8K".
- Clarify the dimensions that each reference material is and isn't responsible for; do not invent `@image`, `@video`, `@audio` numbers out of thin air.
- When the user requests a nine-panel grid storyboard, shot numbers, digits, timecodes, panel titles, or other indexing text must not appear inside the frame. By default, it is understood as grid 1 to 9 from left to right, top to bottom; numbering and panel-by-panel descriptions are only written in the shot list outside the image, and are not rendered into the reference images.
- Direct generation and nine-panel grids are generation methods, and must not be tied to duration or sound. Direct generation releases inter-node camera movements and transitions; nine-panel grid previews first, waits for user confirmation, and then compiles the video prompt.
- Nine-panel grid image generation uses the highest priority native image generation capability currently provided by the Agent; do not hardcode vendors or guess unreleased model names. When there is no callable image generation capability, only deliver the image generation prompt and clearly state it's not rendered.
- Lock product outlines, proportions, materials, colors, label orientation, open/closed states, and holding relationships; when precise reproduction is needed, use real product materials.
- Do not rely on generation models to accurately generate Logos, small packaging text, prices, disclaimers, or complex Chinese typography; list these for post-production.
- Do not guarantee model capabilities, platform quotas, or generation results. When it comes to current capabilities and parameters, first verify the platform version actually used by the user.
- Keep the final prompt natural, compact, with no internal explanations; do not copy the entire strategy report into the prompt.
- The 30-second mode must add new visual information, product relationships, and sound progression; it must not repeat the same droplet, rotation, or character action to fill up the duration.
- A narrative time block does not equal a single shot. A 30-second direct generation prompt uses 5 to 7 time modules to stipulate the events and deadlines that must be completed, while allowing Seedance to naturally cut into 1 to 3 effective shots within the module; do not let a micro-action or static composition take up an entire 4 to 6 second module.
- Outside of the final packshot, if a low-motion shot exceeds roughly 2 seconds, it must present a second visible state, effective subject movement, or new commercial information; two low-motion character vibe shots carrying the same task must not appear consecutively. If consecutive character shots only provide stares, reflections, smiles, or slow turns, merge one of them or replace it with new product/story proofs.
- Fast cuts must not trim away the completion state of an action. For key actions like closing/opening, touching, putting down, entering the mouth, breaking, or falling, write out a readable end state, and retain it for about 0.15 to 0.35 seconds before the cut, or let the first frame of the next shot clearly inherit the result; if the shot count meets the standard but the audience cannot see the action finish, it is still considered a failure.
- Distinguish between dynamic `hero reveal` and stable `packshot`. If both are located in adjacent modules at the end, merge them into a single continuous brand closure of "dynamic entry into full product → stable recognition", and do not sequentially arrange two full frontal product displays. For 30-second films, specify the earliest appearance time for the final full frontal packshot; the start of the brand voiceover does not equal immediately cutting to the packshot.
- Treat the core actions and visual anomalies of the first three seconds as consumed creative assets; they must not be presented again later using the same subject, action, shot size, and narrative function, unless a callback with a different meaning is completed at the end.
- Write the hook as a currently happening event, and do not mistake an isolated product display for an event; the first frame should provide a minimum level of context, desire, or direction of action, allowing the audience to articulate an unanswered question.
- Do not demand a precise frontal brand view, complex hand operations, and heavy visual effects simultaneously in the same shot; product interactions prioritize structure and action, while the packshot is completed in a separate shot to accurately display the brand.
- For ensembles, first lock down the exact headcount, the seating chart from left to right, and the differences between adjacent characters. Multi-person action shots allow a maximum of two characters to be the action subjects simultaneously. Unstated characters or off-screen hands crossing into others' body spaces is forbidden.
- Multiple people sitting around a table cannot simply be described in screen order from left to right; first declare the table type, camera orientation, near-left/far-left/far-right/near-right seats, line of sight, and each person's reaching sector. When it is necessary to clearly see four faces and the central product from the front, prioritize an open U-shape or a low oval/rectangular table; do not make four people evenly surround a round table and then turn their heads to face the camera at the same time.
- By the first three seconds, something worth continuing to watch must have already happened, and the audience must see the product, product texture, results caused by the product, or a visual anomaly directly related to the core proposition.
- Do not default to "premium product films equal no voiceover". The voiceover choice must be explicitly visible, and confirmed by the user or marked as a reversible assumption.
- When there is a voiceover, use a single voiceover source of truth: every sentence has a unique VO ID, a unique start/hard stop time, and a default `repeat_count=1`. Once the time point is reached, restarting, echoing, rewritten repeating, or cross-scene continuations are forbidden. When commercial copy requires word-for-word accuracy, prioritize using the generated audio track as a guide track and replace it with the official voiceover in post-production.
- Food advertisements must not use packaging text or voiceover as a substitute for flavor expression. When specific flavor is a selling point, use at least three layers from real product evidence, cooking associations, light/color/sound translation, and character aftertaste to build a chain of evidence; after muting the sound and covering the text, the flavor category should still be broadly identifiable.
- First grade actions according to narrative value. If logistical actions like pushing plates, passing bowls, placing, waiting, or moving cups do not carry conflict, ritual, or relationship reversals, keep each one under roughly 0.6 to 1.2 seconds; do not set them as independent long shots, nor let them occupy several seconds consecutively alongside another low-amplitude tabletop action. When low-motion visuals overlap with voiceover gaps for more than roughly 2.5 seconds, prioritize trimming or merging actions; do not use music to cover pacing valleys.
- Character reactions must have visible triggers. Each character carrying a flavor, efficacy, or emotional outcome for the first time should complete the causal action—such as entering the mouth, making contact, hearing, or seeing—in the same shot or within the preceding 0.5 to 1 second; people who haven't interacted with the product cannot simply close their eyes and smile, look surprised, or laugh. The same product action is only allowed to reappear if it provides a new causal proof or relationship advancement after switching characters; do not misinterpret "anti-repetition" as deleting necessary triggers.
- Protect the continuity of `trigger → specific micro-reaction → decision / relationship fulfillment`. Ordinary reaction close-ups default to roughly 0.8 to 1.2 seconds; when lasting longer, visible state changes must occur. Do not insert packshots, irrelevant product displays, or another narrative line between the trigger and fulfillment.
- When there is a voiceover, any quote-wrapped subtext, character-readable sentences, slogans, or dialogue-like complete phrasing is forbidden outside the master voiceover list; "using eyes to express a sentence" will also cause sound leakage. Screen segments only describe relationship states and visible actions; any text that might be spoken out loud must be assigned a unique VO ID or deleted.
- Do not use "approx. 30-year-old female" as a substitute for casting direction; numerical age must be co-defined with visible age feel, modern styling, performance energy, spatial art direction, and lighting.

---

## Vlog Mode

### Execution Workflow

1. Read the user-provided concept, reference images, reference videos, example prompts, and any character or location requirements.
2. Extract the vlog type, target platform, character description, location, duration, and aspect ratio.
3. Read [vlog-structure.md](references/vlog-structure.md) and confirm the following configurations:
   - `Duration`: 15 seconds, 30 seconds, or custom duration;
   - `Vlog type`: solo selfie, boyfriend/companion POV, UGC product review, lifestyle day-in-life, or casual home recording;
   - `Aspect ratio`: 16:9 horizontal (default), 9:16 vertical (TikTok/Reels/Shorts), or 4:5 (Instagram).
   User-specified items are directly adopted; only ask for missing items. When the user asks the Agent to decide, adopt the recommended items and mark them as reversible assumptions.
4. Always read [vlog-camera-realism.md](references/vlog-camera-realism.md) to establish the camera persona and ensure at least 5 smartphone realism signals are included in every prompt.
5. Always read [vlog-character-consistency.md](references/vlog-character-consistency.md). When a reference image is provided, lock the character's exact facial identity, hairstyle, body proportions, and appearance across all shots. When no reference image exists, define the character with age, hair, clothing, makeup, and personality energy — never just "young and attractive."
6. Read [vlog-dialogue-and-audio.md](references/vlog-dialogue-and-audio.md) to write natural, spontaneous dialogue and specify ambient audio environments. Vlog dialogue is NOT voiceover — it is in-the-moment speech from the on-screen character.
7. Read [vlog-scene-flow.md](references/vlog-scene-flow.md) to ensure locations connect logically, time-of-day progresses forward, and environmental details are authentic to the stated locale.
8. When food tasting, cooking, or product interaction is involved, read [vlog-food-and-product.md](references/vlog-food-and-product.md) to ensure realistic food textures, natural tasting reactions, and correct product physics.
9. Compile the prompt following [vlog-prompting.md](references/vlog-prompting.md): format declaration → character lock → camera persona → shot-by-shot breakdown → visual requirements → negative prompts.
10. Always read [vlog-delivery-and-qc.md](references/vlog-delivery-and-qc.md) and perform all checks before delivery.
11. When you need to view complete output examples, read [vlog-examples.md](references/vlog-examples.md).

### Vlog Type Selection

| Vlog Type | When to Use | Camera Persona | Typical Duration |
|---|---|---|---|
| Solo selfie | Creator explores, reviews, or narrates while holding the phone | Selfie / arm's-length | 15s or 30s |
| Boyfriend/companion POV | Candid footage of a person being followed naturally | Companion behind subject | 30s |
| UGC product review | Fast-paced product showcase for TikTok/Reels | Selfie + jump cuts | 15s |
| Lifestyle day-in-life | Morning-to-evening narrative arc | Mixed (selfie + companion) | 30s |
| Casual home recording | Phone left on a surface passively recording | Surface/passive | 15s or 30s |

### Work Modes

#### Vlog Prompt Generation

Used when the user wants a new vlog prompt. Deliver:

- Character description (or reference image lock);
- Vlog concept (one-sentence summary);
- Scene-by-scene breakdown with timecodes;
- Complete Seedance 2.5 prompt in a code block;
- Post notes (what Seedance may struggle with).

#### Vlog Prompt Diagnosis

Used for existing vlog prompts. Identify issues with camera realism, character consistency, dialogue naturalness, or pacing, then provide a complete rewritten version.

#### Generated Vlog Review and Retry

Used when the user returns a generated vlog video. Check for character identity drift, camera realism breaks, scene continuity issues, and dialogue lip-sync problems. Output preserved items, single correction layer, and retry prompt.

### Output Contract

Output in the following order by default:

1. `Brief Assessment`: What we know, conservative assumptions, and `[TBD]` items.
2. `Generation Configuration`: Duration, vlog type, aspect ratio, and reasons.
3. `Character Description`: Complete character lock with age, appearance, clothing, and behavior.
4. `Vlog Concept`: One-sentence summary of the vlog's story and feel.
5. `Scene-by-Scene Breakdown`: Each scene with timecodes, visual events, camera behavior, dialogue, and audio.
6. `Reproducible Prompt`: Independent code block with the complete Seedance 2.5 prompt, including format declaration, character lock, camera persona, shots, visual requirements, and negative prompts.
7. `Post Notes`: What Seedance may struggle with (character consistency, readable text, complex hand interactions) and recommended workarounds.

### Core Constraints

- Every vlog prompt must declare exactly one primary camera persona and maintain it for at least 80% of the video duration.
- Include at least 5 smartphone realism signals in every prompt: autofocus hunting, exposure shifts, handheld shake, motion blur, imperfect framing, compression artifacts, or stabilization wobble.
- Character identity must remain consistent across all shots. Face, hair, clothing, skin tone, and body proportions must not change. Identity drift is a critical failure.
- Dialogue must sound spontaneous and natural, not scripted or commercial. Write approximate intent, not word-for-word scripts. Use casual register and short utterances (2–8 words typical).
- No voiceover narration. All speech comes from the on-screen character or camera operator.
- No background music unless explicitly requested by the user.
- Scenes must connect logically. Characters cannot teleport between locations. Show entries, exits, and transitions.
- Time-of-day can only move forward within a vlog, never backward.
- Environmental details must be authentic to the stated location. Include 5+ locale-specific details per outdoor scene.
- Background people must behave naturally and never acknowledge the camera.
- No cinematic camera moves, no drone shots, no gimbal-perfect stabilization, no beauty filters, no studio lighting, no slow motion (unless explicitly requested).
- No TVC-specific elements in vlog prompts: no packshots, no brand closures, no commercial propositions, no voiceover narration, no endboards.
- Food must look real: actual textures, natural colors, realistic steam, gravity-correct liquids. No CGI food styling.
- Tasting reactions must follow the actual bite, not precede or accompany it. First bite → pause → natural reaction.
- Product appearance must match the reference image exactly when one is provided. No distorted hands, no morphing products, no floating objects.
- No text, no subtitles, no logos, no watermarks in the generated video unless explicitly requested (exception: UGC freeze-frame endings may include brief overlay text).
- Keep the final prompt as one continuous text block for Seedance compatibility. Do not embed analysis, rationale, or strategy in the prompt.

---

## Short Film Mode

### Execution Workflow

1. Read the user-provided concept, script, reference images, reference videos, example prompts, and any character, location, or genre requirements.
2. Extract the genre, duration, shot structure (hard cuts vs. continuous one-take), character descriptions, environment, and aspect ratio.
3. Read [short-film-structure.md](references/short-film-structure.md) and confirm the following configurations:
   - `Duration`: 15 seconds, 30 seconds, or custom duration;
   - `Genre`: action/thriller, fantasy/sci-fi, animated comedy, romantic drama, historical/biographical, horror/mystery, dance/performance, concept/art film, war/military, nostalgic/slice-of-life, or xianxia/wuxia;
   - `Shot structure`: number of hard cuts, continuous one-take, or specified;
   - `Aspect ratio`: 16:9 horizontal (default), 9:16 vertical, or 4:5.
   User-specified items are directly adopted; only ask for missing items.
4. Always read [short-film-camera-language.md](references/short-film-camera-language.md) to specify shot sizes, lens choices, camera movements, and transitions using correct cinematic terminology.
5. Always read [short-film-character-design.md](references/short-film-character-design.md). Define every named character with full physical identity, wardrobe specification, performance direction, and reference image lock if provided. For multi-character scenes, track exact positions and ensure non-interchangeable visual markers.
6. Read [short-film-genre-direction.md](references/short-film-genre-direction.md) to apply genre-specific rules for visual identity, camera approach, pacing, and performance style.
7. When the film involves action sequences, chases, fights, or physical stunts, read [short-film-action-choreography.md](references/short-film-action-choreography.md) to ensure spatial clarity, physical realism, escalation, and readable completion states.
8. Read [short-film-world-building.md](references/short-film-world-building.md) to design environments with specific details, period accuracy, color palettes, and lighting appropriate to the genre and era.
9. Read [short-film-audio-design.md](references/short-film-audio-design.md) to write dialogue with lip-sync language specification, design sound environments, and decide on music direction using Seedance 2.5 audio format when applicable.
10. Compile the prompt following [short-film-prompting.md](references/short-film-prompting.md): header block → cast block → environment block → shot-by-shot script → camera direction → audio direction → quality tags → negative prompt.
11. Always read [short-film-delivery-and-qc.md](references/short-film-delivery-and-qc.md) and perform all checks before delivery.
12. When you need to view complete output examples, read [short-film-examples.md](references/short-film-examples.md).

### Genre Selection

| Genre | When to Use | Camera Approach | Typical Shot Count |
|---|---|---|---|
| Action/Thriller | Chase, heist, disaster, survival, escape | Handheld, tracking, low-angle | 8-15 for 30s |
| Fantasy/Sci-Fi | Dragons, kaiju, magic, transformation, space | Crane, wide, VFX-heavy | 2-8 for 30s |
| Animated Comedy | 3D physical comedy, animal stories, slapstick | Playful, anticipatory | 3-8 for 30s |
| Romantic Drama | Meet-cutes, emotional moments, relationships | Shallow DOF, warm, push-in | 5-10 for 30s |
| Historical/Biographical | Period pieces, life journeys, cultural narratives | Fluid one-take, era transitions | 1-6 for 30s |
| Horror/Mystery | Supernatural, unexplained, tension, dread | Static to sudden, limited info | 6-12 for 30s |
| Dance/Performance | Choreography, music-driven, artistic movement | Dolly, crane, orbit, motivated | 4-8 for 30s |
| Concept/Art Film | Time-travel, abstract, philosophical, one-take | Unbroken tracking, reveals | 1 for 30s |
| War/Military | Battlefield, first-person flight, combat | POV, immersive, continuous | 1-5 for 30s |
| Nostalgic/Slice-of-life | Vintage, quiet, countryside, small moments | Warm handheld, imperfect | 3-5 for 15s |
| Xianxia/Wuxia | Chinese martial arts fantasy, sword duels | Arri Alexa look, clear detail | 3-6 for 15s |

### Work Modes

#### Short Film Prompt Generation

Used when the user wants a new short film prompt. Deliver:

- Cast descriptions (all characters with full physical identity, wardrobe, performance direction);
- Genre and tone declaration;
- Environment specification with color palette and lighting;
- Shot-by-shot or scene-by-scene breakdown with timecodes and camera direction;
- Complete Seedance 2.5 prompt in a code block;
- Post notes (what Seedance may struggle with and recommended workarounds).

#### Short Film Prompt Diagnosis

Used for existing short film prompts. Identify issues with character consistency, physics, spatial continuity, camera language, audio design, or pacing, then provide a complete rewritten version.

#### Generated Short Film Review and Retry

Used when the user returns a generated video. Frame-by-frame check for character identity drift, physics violations, spatial continuity, and audio-visual sync. Output preserved items, single correction layer, and retry prompt.

### Output Contract

Output in the following order by default:

1. `Brief Assessment`: What we know, assumptions, genre classification, and `[TBD]` items.
2. `Generation Configuration`: Duration, genre, aspect ratio, shot structure, style (photoreal/animated/stylized), and reasons.
3. `Cast`: Every named character with full physical identity, wardrobe per scene, performance direction, and reference image lock.
4. `Environment`: Every location with specific details, time, weather, color palette, lighting.
5. `Genre and Tone`: One-sentence declaration of the film's genre, tone, and emotional arc.
6. `Shot-by-Shot Breakdown`: Each shot/scene with timecodes, shot size, camera angle/movement, visual events, dialogue, audio cues.
7. `Reproducible Prompt`: Independent code block with the complete Seedance 2.5 prompt, including header, cast, environment, shots, camera, audio, quality tags, and negative prompts.
8. `Post Notes`: What Seedance may struggle with (character consistency across many shots, complex choreography, readable text, creature design consistency) and recommended workarounds.

### Core Constraints

- Every named character must have a complete physical identity specification: name, gender, age, ethnicity, build, face details, distinguishing marks, hair, and skin. Generic descriptions like "a beautiful woman" are forbidden.
- Character identity must remain consistent across all shots. Face, build, hair, and distinguishing marks must not change. Identity drift is a critical failure.
- Wardrobe changes are ONLY allowed across hard cuts into different scenes or timeframes, never within a continuous sequence.
- Multi-character scenes must track exact character count and spatial positions. No duplicating, merging, disappearing, or adding characters.
- Every camera movement must be MOTIVATED — it follows action, reveals information, or shifts emotional state. Unmotivated camera movement is a failure.
- Use correct cinematic terminology: specify shot size (EWS, WS, MS, CU, ECU), lens equivalent (24mm, 35mm, 50mm), and camera movement type (dolly, crane, orbit, tracking, handheld).
- Every physical action must show start, execution, AND completion state. A jump without a visible landing, a punch without impact, or a grab without contact is a failure.
- Characters obey real-world physics: gravity, momentum, weight, inertia, fatigue. No floating, teleporting, or instant stops unless the genre explicitly permits supernatural abilities.
- Total shot/scene durations must sum exactly to the declared total duration. No gaps, no overlaps.
- Every 4-6 seconds must introduce new visual or narrative information. No static repetition to fill duration.
- Continuous one-take films must have NO cuts, fades, dissolves, resets, or montage effects. All transitions happen physically during camera movement.
- Dialogue must specify language and delivery direction. Keep within Seedance capacity: approximately 15-25 English words or 40-50 Chinese characters per 30 seconds of video.
- Sound design must match visible on-screen events. No sound effects before their visual trigger. Ambient sound must be specified for every scene.
- Environment must be specific (not "a city" but "rain-slicked Shanghai residential district at 5:50 AM"), consistent within scenes, and physically real even in fantasy settings.
- Destruction, damage, and environmental changes must persist across subsequent shots.
- No TVC-specific elements: no packshots, no brand closures, no commercial propositions, no endboards.
- No Vlog-specific elements: no selfie camera, no smartphone realism, no "creator talks to camera" unless the story requires it.
- Negative prompt block must be included in every prompt, banning genre-appropriate failure modes.
- Keep the final prompt structured for Seedance compatibility. Do not embed analysis, rationale, or strategy in the prompt body.
