# Generation Configuration and Cross-Agent Adaptation

## Three Independent Configuration Axes

Before proceeding with the creative concepts and prompt compilation, confirm the following three options respectively. Never infer one option from another; for example, 30 seconds does not automatically equal having a voiceover or using the nine-panel grid mode.

1. `Duration`: 15 seconds, 30 seconds, or custom seconds;
2. `Audio`: With voiceover, without voiceover, or generating both voiceover and non-voiceover versions simultaneously;
3. `Generation Mode`: Direct generation mode or nine-panel grid mode.

If the user has already specified an option for the project, use it directly and only ask for the missing ones. When multiple items are missing, combine them into a single, brief configuration confirmation; provide a single-sentence recommendation rationale for each item first, avoiding consecutive follow-up questions. If the user explicitly requests the Agent to decide or asks not to be questioned, select the recommended options respectively and mark them as reversible assumptions.

Recommended inquiry format:

```text
Before we start, let's confirm three independent options:
1. Duration: 15 seconds / 30 seconds / Custom (please specify the seconds);
2. Audio: With voiceover / Without voiceover / Generate both complete versions simultaneously;
3. Generation Mode: Direct generation / Nine-panel grid. Direct generation emphasizes natural camera movement and model performance; the nine-panel grid will first generate a storyboard preview, and after confirmation, compile the video prompt, offering stronger control but also more constraints.
```

## Duration Selection

- `15 seconds`: One claim, one proof, a single action chain, and a compact brand closure;
- `30 seconds`: Character relationships, usage rituals, multiple complementary proofs, world-building, or emotional progression;
- `Custom seconds`: Strictly reallocate the hook, mid-section information, and brand closure based on the user's specified total duration, without rigidly applying the 15-second or 30-second timeline.

For custom durations, first verify the single-generation upper limit of the current Seedance entry point:

- Within single-generation capability: Output a complete prompt with an accurate total duration;
- Exceeding single-generation capability: Split into multiple independently generatable segments and provide editing interfaces; do not claim the ability to do a single direct generation;
- Unable to verify platform limits: Explicitly mark the platform capabilities as [TBD], and simultaneously provide a single-attempt plan and a safe segmented plan.

When the duration is less than 3 seconds, complete the hook, product identification, and brand recall directly from the first frame, rather than mechanically preserving the full 0–3 second structure. When the duration reaches 3 seconds or more, still use the first three seconds as the ad hook; for longer videos, add new information every 4 to 6 seconds. Arrange the brand closure time proportionally to the total duration while ensuring the product can be stably recognized.

## Audio Selection

- `With voiceover`: Deliver a complete set of prompts containing a single main voiceover list;
- `Without voiceover`: Deliver a complete set of prompts using product sounds, ambient sounds, music, and silence to carry the rhythm;
- `Generate both complete versions simultaneously`: Deliver both the voiceover and non-voiceover versions at once. Both versions share the core creative and commercial claims, but respectively adjust the shot duration, audio hooks, and rhythm; you cannot simply delete the audio track from the voiceover version.

These three options are independent of each other: any duration and any generation mode can be paired with any of the above audio selections.

## Direct Generation Mode

Direct generation mode does not generate a visual storyboard first; it directly uses product images, texture images, character references, and the commercial brief to compile the video prompt.

- Lock in the core claim, the first three-second hook, product identity, key causality, necessary continuity, and brand closure;
- Use a small number of must-happen story nodes; do not repeatedly write every node as precise composition, frame-by-frame camera movement, and forced transitions;
- For a 30-second video, write the timeline as 5 to 7 narrative modules, and explicitly state that each module can naturally contain 1 to 3 effective shots; nodes only specify the event deadline, which does not mean requiring one composition to continuously fill the entire node;
- Prioritize leaving the number of shots, specific camera movements, natural acting, and transitions between nodes for Seedance to perform;
- While releasing specific cut points, provide rhythm guardrails: outside the final packshot, low-movement compositions should not last more than approximately 2 seconds without a second state; do not consecutively arrange two atmospheric shots of the same function that only serve as gazing, reflections, smiling, or slow turning;
- Allow natural shot cutting, but require key actions to show a readable completed state before the cut, or be clearly inherited as a result by the first frame of the next shot; do not mistakenly write "faster camera" as an action being truncated;
- When both a hero reveal and a packshot are needed at the end, compile them into one brand closure module, and specify the earliest entry time for the complete frontal packshot to prevent the model from entering a static product shot several seconds early due to the brand voiceover starting;
- Suitable for creative exploration, single product, single character, simple action chains, and tasks where the user values natural cinematic language more;
- Explicitly state risks: composition, shot sequence, and character/product continuity might be more prone to drifting compared to the nine-panel grid mode.

Direct generation does not mean having no structure, nor does it mean having no product lock. It only releases the dimensions in the director's execution that can be naturally completed by the model.

## Nine-Panel Grid Mode

The nine-panel grid mode uses a two-stage process:

1. Generate a 3×3 storyboard preview and frame-by-frame descriptions outside the images based on the confirmed script;
2. After the user confirms or proposes modifications, compile the approved storyboard, real product assets, and necessary constraints into the Seedance video prompt.

Unless the user explicitly requests to complete it all at once, pause after delivering the nine-panel grid preview, and do not generate the final video prompt prematurely. The nine-panel grid images must adhere to the no-number, no-text, and no-label rules of [seedance-2-5-prompting.md](seedance-2-5-prompting.md).

To avoid stiff transitions:

- Treat the storyboard as a frame state that must be passed through; do not simultaneously and repeatedly write each panel as precise camera movement and complex transitions;
- Only lock the compositions, character relationships, product states, and causal nodes that must be commercially accurate;
- Allow Seedance to naturally supplement camera movements and transitions between adjacent visual states;
- Only add constraints when strict shot-by-shot reproduction is needed, and explicitly state that natural camera movement might decrease.

The nine-panel grid mode is suitable for multi-person relationships, complex product actions, strict causality, client reviews, brand visuals that must align, and partial reshoots.

## Image Generation Capability Routing

When the nine-panel grid requires actual rendering, use the highest-priority native image generation capability already provided by the current Agent or host environment:

1. Prioritize the image generation tool explicitly specified by the user and currently available;
2. When the user hasn't specified one, follow the current Agent's native tool priority; do not hardcode GPT Image, Cola, DuMate, or other vendors in the Skill;
3. When the host hasn't publicly disclosed the underlying model name, refer to it only as "the image generation capability available to the current Agent"; do not guess or fabricate a model name;
4. If there are multiple capabilities of the same level and one must be chosen, prioritize the tool that can read product reference images, maintain subject consistency, and support image editing;
5. When the current Agent has no callable image generation capabilities, output a complete and copyable nine-panel grid image generation prompt and asset list, and explicitly state that images were not actually rendered in this round;
6. Do not automatically install plugins, register for external services, or switch vendors for the sake of image generation, unless explicitly requested by the user.

Regardless of which image generation capability is used, keep the delivery standards consistent: product reference responsibilities are clear, the nine-panel sequence is clear, there are no index markers within the frames, and user confirmation is completed before generating the video.
