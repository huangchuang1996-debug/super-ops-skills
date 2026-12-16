# 30-Second Scene Progression and Anti-Repetition

## Scene Quantity Routing

First, select the number of scenes based on narrative needs. Do not mistakenly refer to different shot sizes as different scenes.

- `1 Scene`: The core is a continuous ritual, a single mechanism demonstration, or irreversible changes happening to the space itself.
- `2 Scenes`: Required to establish clear contrasts such as before/after use, private to social, or reality to brand metaphor.
- `3 Scenes`: Required to demonstrate multiple complementary use situations, the progression of character relationships, time progression, or when the user explicitly wants to prove a 30-second long-form narrative capability.

A scene change must alter at least one of the following: location, time, character relationships, action goals, or world rules. Simply changing camera position, shot size, lighting/color, or visual effects does not count as a new scene.

When the user explicitly requests "more richness" or "demonstrate 30-second capability," evaluate 2 to 3 scenes by default; only retain a single scene if it has a stronger causal chain, and state the reason.

## Multi-Scene Story Spine

Use the following sequence, equal distribution of duration is not required:

`0–3 seconds result/anomaly hook → Scene A introduces desire or problem → Scene B lets the product alter the action → Scene C expands experience or relationships → Emotional/functional fulfillment → packshot/endboard`

Every scene must answer the same core proposition while providing different new information. The product can be threaded through via the entity itself, usage actions, sound, results, or a unified visual symbol; there is no need to mechanically display the packaging in every scene.

## Narrative Modules and Effective Shots

Separate the `5 to 7 narrative modules` in the 30-second prompt from the actual number of shots:

- `Narrative modules` dictate the new information, causal events, and end states that must be completed within a time window;
- An `effective shot` is an independent photographic observation, usually beginning with a hard cut, a clear continuous photographic reframing, or a new subject relationship;
- A 30-second TVC typically uses 8 to 12 effective shots. Restrained, high-end pieces can reduce this to 5 to 8, but a long take must continuously develop; do not treat static expressions, hovering droplets, or minor lighting changes as complete progression;
- If a 4 to 6-second module consists mainly of micro-actions, character close-ups, or texture observations, default to arranging 2 to 3 complementary shots or two clear internal beats;
- Direct generation mode only locks in the module's new information, action sequence, and completion deadline, leaving specific cut points and camera movements within the module to Seedance. Do not write every module as a forced one-take.

Conduct a dwell-time check on low-movement shots before the packshot: shorten, merge, or change shots if a second visible state, effective subject movement, new commercial information, or a new sound event does not appear within roughly 2 seconds. Do not consecutively use two low-movement character shots with the same function, such as `reflection in front of the window → frontal gaze`, or `eyes closed feeling → smiling gaze`; they must be compressed into a single fulfillment shot or separated by new product/story proof.

## Action Completion States and Cut Points

Shot density only holds when the action remains readable. For every key action, simultaneously write the `trigger moment`, `decisive change`, and `readable end state`:

- Typically, hold for about 0.15 to 0.35 seconds after the action is completed before entering the next shot;
- When using a match on action, the first frame of the next shot must inherit the result. For example, if the laptop starts closing in the previous shot, the environment must already be clearly darkened in the next shot;
- If the cut point occurs earlier than the visible completion state of closing, contacting, dropping, entering the mouth, breaking, or a character's decision, it is classified as a truncated action and must not be considered a successful pacing acceleration;
- Incomplete actions are only allowed to remain if they create a clear suspense and the next shot immediately answers it.

## Hero Reveal and Packshot Budget

- A `hero reveal` uses movement, lighting, scale, or texture relationships to bring the product to a brand climax; a `packshot` uses a stable, complete frontal view to resolve product recognition. The two cannot consecutively undertake the same complete product display task;
- When adjacent, merge them into a single ending module: first use about 0.8 to 1.5 seconds to dynamically enter the full bottle, then stabilize for about 3.5 to 4.5 seconds; the dedicated product budget at the end of a 30-second TVC usually totals about 4.5 to 6 seconds;
- Explicitly state in the timeline: `the complete frontal full bottle must not appear earlier than X seconds`. Before this, handheld situations, bottle necks, glass sides, partial textures, or the product in motion may appear, but it cannot turn into a static packshot prematurely;
- The final brand voiceover can first enter during character fulfillment, product situations, or texture details; do not automatically bind the start of the voiceover to the complete packshot cut point;
- During the generated output review, measure the time when the first frame of the stable, complete full bottle appears. If it is more than roughly 0.5 seconds ahead of budget, first check whether the hero reveal and packshot have been merged by the model into an overly long freeze frame.

## Anti-Repetition Matrix

Fill in one entry for each paragraph before writing the prompt:

| Paragraph | New Information | Unique Subject Action | New Scene/State | Exclusive Shot Size | Transition Interface |
|---|---|---|---|---|---|

Rewrite if any of the following occur:

- Both paragraphs take on the same commercial task using the exact same action, such as lifting, pouring, smearing, rotating, entering the mouth, or gazing;
- The subject, action, shot size, and visual anomaly used in the hook reappear exactly the same way in the middle section;
- Three or more paragraphs remain on the same character, the same prop, or the same desktop relationship, only changing the camera distance;
- Visual effect color changes replace a new situation, new causality, or a new character relationship;
- Deleting a certain paragraph results in the audience losing no product or story information.

The ending is allowed to recycle the opening motif, but its meaning must change: the opening poses a problem, the ending provides the answer; the opening is an extreme result, the ending reveals the product's attribution. You must not simply reshoot the opening shot.

## Action Value and Pacing Valleys

First, categorize the actions in the timeline into:

- `Causal actions`: Trigger the story, change relationships, or fulfill product proof;
- `Sensory actions`: Visible product evidence such as breaking, wrapping, rebounding, or bubbling;
- `Reactionary actions`: Character decisions, emotional turns, or lingering aftertaste;
- `Logistical actions`: Pushing plates, passing bowls, placing objects, moving cups, moving the product to the center, or waiting for someone else to take it.

Logistical actions only receive a full shot when taking on the role of competition, rejection, etiquette, challenge, or relationship reversal. For ordinary logistical actions:

- A single action is usually kept to about 0.6 to 1.2 seconds;
- Do not consecutively occupy several seconds with another low-amplitude desktop action like pushing, taking, passing, or placing;
- If you can start from the end state, do not show the process—for example, have the plate already in the center when the scene is established;
- When sharing information is needed, prioritize `product is already in position → one clear taking of food → immediate character reaction`, rather than `push it over → wait → pick it up again`.

Perform a pacing valley check on the entire piece: if any roughly 2.5-second window lacks new story/product information, noticeable state changes, shot cuts, effective subject movement, and new sound events simultaneously, label it as a pacing valley. Deliberate silence, flavor observations, and packshots can be slow, but there must be continuous visual tension; logistical actions cannot occupy the only slow-pacing quota.

During the generated output review, align hard cut times, voiceover start/end, and high-frequency frame drops. If a low-movement shot happens to land between two voiceover lines, do not simply pad it with more voiceover; first delete, merge, or complete the logistical action early, then connect it with an action sound or a musical beat.

## Triggering and Fulfilling Reactions

Character reactions are not independent decorative shots, but part of the product's causal chain. Clearly write out the following for every character undertaking the role of result proof for the first time:

`Visible trigger → specific micro-reaction appearing within 0.5 to 1 second → character decision or relationship fulfillment`

- A `visible trigger` can be entering the mouth, skin contact, hearing the product sound, seeing a result, or being affected by an environmental change; merely having the character stand next to the product does not count as a trigger.
- A `specific micro-reaction` must point to the current theme. For spiciness, you can use eyes rapidly opening, a short sharp intake of breath, controlled exhalation, a slight purse of the lips, or a desire to continue despite the heat; eyes closed smiling, pausing with mouth open, vague surprise, or synchronized laughter cannot prove spiciness on their own.
- A standard single expression close-up defaults to about 0.8 to 1.2 seconds. When exceeding about 1.2 seconds, it must transition from a first state to a second state, e.g., `feeling the spice → holding it in → deciding to continue`; the character cannot hold one expression waiting for an edit point.
- If a new character is undertaking new product proof, it is acceptable for a brief entering-mouth or contact action to appear again; it provides new causal information and is not mechanical repetition. What is prohibited is repeating the exact same character, same shot size, same action, and same commercial task.
- Keep the trigger, reaction, and fulfillment adjacent. Do not insert a packshot immediately after the character produces a reaction, and then jump back to a friend's laughter, understanding, or choice; the product hero shot should be placed after the relationship fulfillment.
- For group shots of three or more people, prioritize having one new character become the action subject, while the remaining characters observe and complete the relationship reaction; do not have everyone make the exact same expression or complex hand movements simultaneously.

During the generated output review, answer step by step: Why does this character produce this expression at this moment? Can the audience see the cause within the preceding ~1 second? If the answer is no, delete the hanging expression or restore the minimum necessary trigger; do not merely add adjectives like "more natural, more infectious."

## Continuity and Transitions

Establish two layers of locks for the entire piece:

- `Global Lock`: Product appearance, core character identity, brand color, sound motif, and core proposition remain unchanged.
- `Scene Lock`: For each location, individually specify the time, light source, clothing state, product position, and action goal.

Connect scenes with a traceable interface: match on action, prop movement, shape match, sound bridge, or same-direction lighting. Use only one primary interface per transition, avoiding random montages.

### Transition Time Budget

Write the transition as a bridge with a deadline, not as an endless journey:

`Final state of the source scene → 0.2–0.8 second bridge action → Target scene is fully established`

- Ordinary commercial transition is controlled at 0.2 to 0.8 seconds; a unique hero transition is up to about 1.2 seconds at most.
- Total transitions in a 30-second piece generally do not exceed about 2.5 seconds combined; the rest of the time is given to the actions and information of the new scene.
- Write the completion moment of the target scene for each transition, such as "9.0 seconds start whip pan, 9.5 seconds the living room is fully visible."
- Use hard cuts, match on action, J-cuts (sound leading), or short whip pans as defaults; only use a morph when the concept itself relies on continuous transformation.
- Avoid deadline-less phrases like "camera follows and enters, slowly floating, traveling through a massive world, gradually evolving"; they easily swallow up the duration of the next scene.
- Blank or near-solid-color frames without a subject and effective light movement exceeding about 0.3 seconds are strictly forbidden during the transition bridge; before the bridging element disappears, the target scene should already be established.

If a flavor world, mechanism metaphor, or microscopic texture carries independent product information, define it as a formal scene with a beginning and an end, and allocate 2 to 4 seconds to it; do not call it a transition on one hand while giving it continuous floating, orbiting, or multiple transformations.

## 30-Second Multi-Scene Minimum Deliverables

- 0–3 second independent strong hook;
- 2 to 3 causally connected scenes or states;
- 5 to 7 narrative modules, typically 8 to 12 effective shots; if there are fewer shots, the long take must have continuous state development;
- New story or commercial information appears every 4 to 6 seconds;
- At least one product texture/mechanism proof;
- At least one fulfillment of character, relationship, or environmental state;
- Packshot and endboard stably completed in the last 4 to 5 seconds;
- The entire piece does not repeat already completed core actions;
- Each transition is completed within roughly 1 second, and the target scene appears punctually according to the timeline; there are no tunnels, floating, or slow morphs lasting several seconds.
