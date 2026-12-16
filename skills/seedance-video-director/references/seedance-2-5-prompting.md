# Seedance 2.5 Prompting Compilation

## 1. Select Generation Unit First

- One space, one core action, achievable with continuous cinematography: Write as a single-segment generation.
- Multiple locations, parallel multi-person actions, precise packshot close-ups, and complex endboards: Split into multiple shots or generation segments.
- Each segment must be independently reproducible. Do not reference "same as above" or undefined descriptions from previous segments.

## 15-Second, 30-Second, and Custom Duration Compilation Modes

### 15 Seconds

- Use around 4 time segments.
- The first segment is fixed as a 0–3 second strong hook, containing at least one visible change.
- Retain only one core action chain and one primary camera movement.
- Prioritize a single scene, a single product proof, and a clear ending composition.
- Prompts must first ensure action completion before supplementing with texture and sound.

### 30 Seconds

- Use 5 to 7 narrative modules, typically 8 to 12 effective shots. Modules are responsible for new information and deadlines, and are not equivalent to a single shot.
- The first segment independently utilizes 0–3 seconds and is not merged with environmental buildup. From the first frame, introduce visual anomalies, product texture, result moments, or character turning points.
- After 3 seconds, expand the world, characters, and causality, ensuring subsequent shots continuously answer the questions posed in the opening.
- Write the complete story spine first, then allocate new information to each segment. Do not duplicate actions from the previous segment.
- If a 4 to 6-second module features only micro-actions, character close-ups, or material observation, use 2 to 3 complementary shots or at least two clear internal beats. Do not let dropper hovering, single smearing, static gazing, or slight lighting changes occupy the entire module.
- Outside the final packshot, a low-movement composition must introduce a second state, effective subject movement, new commercial information, or a shot change within approximately 2 seconds. Two consecutive character atmosphere shots serving the same purpose must be merged or replaced.
- Critical actions must exhibit a readable completed state before cutting and hold for approximately 0.15 to 0.35 seconds, or clearly inherit the result in the first frame of the next shot. Do not sacrifice shot count by truncating closures, contacts, drops, or character decisions.
- When the user requests richness or demonstration of 30-second capabilities, read [scene-progression.md](scene-progression.md) and explicitly write out the location/time, action goals, new information, and transition interfaces for 2 to 3 scenes. Merely changing the camera angle or adding effects does not count as a scene change.
- Include at least five types of shots: environment/situation, product trigger, texture/mechanism observation, state fulfillment, and hero shot.
- Connect shots using match on action, graphic match, continuous lighting, or sound bridges.
- Write the start time, completion time, and the first frame of the target scene for each transition. Use 0.2 to 0.8 seconds for normal transitions, preventing "following, crossing, floating, morphing" from swallowing the next segment.
- Establish continuity locks across the entire cut for characters, products, props, light direction, and color state.
- Multiple shots are permitted, but each shot must still bear only one primary action and one commercial task.
- Reserve the final 4 to 5 seconds for stable observation of the product and brand. Do not introduce new plot elements at the end.
- When the ending includes both a hero reveal and a packshot, merge them into a single module and specify the earliest moment the full front bottle appears. Prior to this, only situational products, partial textures, or motion states are allowed. The final brand VO may start earlier, but must not automatically trigger a premature packshot.
- Perform action deduplication after completing the timeline: Core actions like scooping, pouring, smearing, ingesting, gazing, and rotating should each serve a primary commercial task only once. By default, hook actions should not be replayed in the middle segments.
- Direct generation mode only dictates the necessary action sequence, completion deadlines, and rhythm guardrails for each module. Allow Seedance to naturally determine the cut points, camera movements, and short transitions within a module. Do not mistake "natural generation" for writing each time module as a continuous single shot.

When the user requests a single 30-second generation, output a single prompt containing a complete segmented timeline. Only recommend segmented generation and post-composition if the current entry point cannot stably achieve the action density or if a precise commercial packshot is required.

### Custom Duration

- Write the exact total seconds on the first line of the prompt. The sum of all time segments must be consistent.
- For durations under 3 seconds, do not mechanically use the 0–3 second template. Achieve the hook, product recognition, and brand recall simultaneously from the first frame.
- For durations of 3 seconds and above, still fulfill the first three seconds of the ad hook first, then allocate the middle segments based on one new information node every 4 to 6 seconds.
- First, verify the single-generation limit of the current entry point. If exceeded, output multiple independent, complete prompts and explicit editing interfaces.
- Do not write custom versions as uniformly stretched or cropped 15-second or 30-second prompts.

## 2. Assign Reference Material Responsibilities

Declare item by item the dimensions the materials are responsible and not responsible for:

```text
@Image1: Only responsible for product appearance, texture, and packaging proportions; do not inherit the background and on-screen text.
@Image2: Only responsible for character identity and hairstyle; clothing follows text instructions.
@Video1: Only responsible for camera trajectory and action rhythm; do not inherit characters, products, or scenes.
@Audio1: Only responsible for beats and segment structure; do not copy lyric content.
```

There can only be one highest-priority source for the same dimension. Do not fabricate numbers when there are no actual attachments.

### Numbering Rules for Nine-Panel Storyboards

When the user requests a nine-panel storyboard generation:

- Default to a 3×3 layout. The reading order is fixed from left to right, top to bottom, corresponding to panels 1 through 9.
- Inside the image, retain only the storyboard frames. Do not draw `1–9`, `01–09`, `Shot 01`, timecodes, panel titles, subtitles, arrows, legends, watermarks, or other index markers.
- When discussing a single panel, write "Panel 1" through "Panel 9" in the storyboard table outside the image following the default order, or use positional terms like "top-left, top-center, top-right".
- Explicitly write "pure image nine-panel grid, no numbers, no text, no labels" in the generation instructions for the image model. Before delivery, zoom in to check the four corners of the nine panels and the negative space.
- When the nine-panel grid will be used as a Seedance reference material, do not rely on in-frame numbering to convey chronology. Separately declare "understand the story sequence from left to right, top to bottom" in the video prompt, and forbid inheriting typographic markers from the reference image.

If older storyboards already contain numbers or labels, do not use them directly as input for a new model iteration; first, regenerate an unmarked version or export clean single frames.

## 3. Lock Commercial Assets

The product lock must cover at least:

- Outline and proportions.
- Primary colors and textures.
- Orientation of labels/screens/openings.
- Initial position and holding relationship.
- State changes before and after use.
- Prohibited deformations, duplications, color changes, and addition/removal of parts.

The character lock must cover at least identity, age group, hairstyle, clothing, posture, and initial standing position. Do not pollute the target scene with the background of the reference character.

When 3 or more people appear in the same shot or multiple people touch the product together, read [ensemble-continuity.md](ensemble-continuity.md) to establish an ID, differentiation signals, a left-to-right seating chart, and hand ownership for each person. When multiple people sit around a table, further declare the table shape, camera clock position, near-left/far-left/far-right/near-right seats, line of sight, and reaching sectors. Do not simply write "a diverse group of young friends" or "four people sitting around a round table".

## 4. Write Timelines Based on Visible Events

Each segment should adopt:

`Start State → Trigger Action → Decisive Change → Physical/Emotional Feedback → End State`

Simultaneously specify which of these stages the shot actually covers. Describe the movements of the characters, product, camera, and environment separately to avoid confusing action ownership.

Additionally, clearly specify the `cut permission point` for critical actions: Which completed state the audience must have seen before a cut is allowed. Use action result inheritance for rapid transitions rather than premature truncation.

When the product undergoes opening/closing, tearing, pressing, pouring, or smearing, read [product-actions.md](product-actions.md) to write the structure and force chain as continuous visible events. If the reference material cannot confirm the structure, switch to a pre-completed state, sound bridge, or post-production live-action shooting; do not guess blindly.

When small objects are in a container, first check if they are genuinely visible from the specified camera angle. If they must rely on standing upright, levitating, or violating gravity to be seen, switch to a high-angle insert shot, a shallow container, or split the shot.

When the specific flavor of food or beverage is the core selling point, read [food-flavor-direction.md](food-flavor-direction.md). First, separate the physical mouthfeel from taste/aroma, and then ensure the flavor presents at least three layers of progressive evidence in a real product macro shot, a 2 to 4-second independent flavor shot, a character's aftertaste, or a packshot environment. The flavor shot is a formal scene, not an endless slow transition.

After completing the timeline, read [scene-progression.md](scene-progression.md) to annotate actions with causal, sensory, reactive, or logistical value. Actions with no additional narrative value, such as pushing, handing over, placing, laying down, or waiting, must not occupy a long time independently; start from the action's completed state or compress it to about 0.6 to 1.2 seconds. Do not allow two low-amplitude desktop actions to consecutively form a rhythm valley lasting several seconds.

## 5. Write Cinematography and Lighting

Specify only the cinematography information useful for the narrative:

- Shot size and camera placement.
- One primary camera movement.
- Focus subject and necessary focus changes.
- Explainable real light sources.
- How textures respond to light.
- Intentionally retained slight handheld motion, motion blur, or exposure variations.

Do not simultaneously demand documentary handheld style, absolute robotic arm stability, rapid orbiting, and macro product close-ups.

## 6. Organize Final Prompts

Use the following order as needed, and do not leave empty headers:

1. Generated output specifications and generation method.
2. One-sentence director's intent.
3. Reference material responsibilities.
4. Subject, product, and scene locks.
5. Shots/actions in chronological order.
6. Cinematography, lighting, and performance.
7. Sound.
8. Continuity and necessary negative constraints.
9. End state or packshot goals.

Keep strategy explanations, audience analysis, and reasons for choices outside the code blocks.

When there is a VO, only place one master VO list in the "Sound" section, with each original sentence appearing exactly once. The visual timeline should only reference IDs like `VO-01`. Write a unique start, hard stop, and `repeat_count=1` for each VO, and clearly state that it must not restart, echo, repeat, or bleed across scenes after the hard stop. When commercial copy requires word-for-word accuracy, mark the model-generated audio track as a guide VO and list it for post-production replacement.

## 7. Negative Constraints

Write only constraints related to the high risks of the current shot, such as:

- Product does not deform, duplicate, or change colors.
- Characters do not change faces, change outfits, or teleport.
- Do not add unprovided logos, packaging text, or subtitles.
- Do not introduce extra characters, extra fingers, or incorrect holding relationships.
- Do not repeat completed actions.

Do not pile up generic negative words. When positive actions are unclear, negative constraints cannot salvage them.

## 8. Capability Boundaries

Seedance 2.5's entry points, durations, resolutions, multimodal quantities, and editing capabilities may vary by platform and API version. When the user inquires about current parameters or actual execution, first verify which platform or API endpoint they are using. If it cannot be verified, label it as a platform snapshot, not an established fact.
