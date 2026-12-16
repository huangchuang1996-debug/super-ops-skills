# 15-Second, 30-Second, and Custom Duration TVC Structures

## Duration Decision Table

| Condition | Select 15 Seconds | Select 30 Seconds |
|---|---|---|
| Core message | One proposition, one proof | One proposition, two complementary proofs, or one emotional arc |
| Scene | Single space preferred | 1 to 3 interconnected spaces or visual states |
| Characters | No characters or one simple action | Character relationships, usage rituals, or distinct transitions |
| Product | hero shot, single-function action | Usage process, material, mechanism metaphor, result, and hero shot |
| Shots | 3 to 5 shots | Usually 8 to 12 shots; restrained long-take version 5 to 8 shots, but internal shot development must be continuous |
| User phrasing | Fast, refined, single USP, short version | Complete, rich, story-driven, world-building, emotional progression |

Do not override the user's choice when a duration is explicitly specified. When unspecified, provide 15-second, 30-second, and custom duration options in the configuration confirmation, and recommend based on requirements: recommend 30 seconds if at least two 30-second conditions are met; otherwise, recommend 15 seconds. Directly apply the recommendation only when the user requests the Agent to decide.

## 15 Seconds

Control within 3 to 5 shots. Prioritize the following:

| Time | Narrative Task | Commercial Task |
|---|---|---|
| 0–3s | Strong visual hook and visible change | Immediately connect to the product, pain point, or proposition |
| 3–7s | Expand context and product trigger | Bring the product into the cause-and-effect chain |
| 7–11s | Result and proof | Provide the clearest product experience or evidence visual |
| 11–15s | Closure, packshot, endboard | Recall brand, proposition, and action information |

Do not compress a 30-second story into a dozen jump cuts. If the product proof requires observation time, reduce the number of scenes rather than speeding up all actions.

## 30 Seconds

Use 5 to 7 narrative modules, typically forming 8 to 12 effective shots. Restrained premium films can use 5 to 8 shots, but any shot longer than approximately 2.5 seconds before the packshot must contain a second visible state or continuous high-tension action; it cannot merely hold an expression, posture, droplet, or slight lighting change. Prioritize the following:

| Time | Narrative Task | Commercial Task |
|---|---|---|
| 0–3s | Strong visual hook and first change | Capture attention and embed the product proposition |
| 3–8s | Unfold the world or character behind the hook | Lock onto the audience's context and desires |
| 8–14s | Product trigger | Bring the product into the cause-and-effect chain |
| 14–21s | Material, mechanism, or experience proof | Give the product sufficient observation time |
| 21–26s | Emotional/functional fulfillment | Answer the question posed in the first three seconds |
| 26–30s | hero shot, packshot, endboard | Proposition, packaging, Logo, CTA |

Allow unequal lengths for front and back segments. When complex actions, multi-character dialogue, or cross-scene continuity are unstable, split them into multiple generated segments and assemble them into the 30-second final cut during editing.

First, read [scene-progression.md](scene-progression.md) to select 1, 2, or 3 scenes. When the user wants to demonstrate long-form narrative capability over 30 seconds or explicitly requests richer visuals, prioritize 2 to 3 causally linked scenes so changes arise from new contexts, character relationships, or action goals, rather than merely red lights, particles, and camera angle changes within the same space.

### 30-Second Richness Rules

30 seconds is not an extended packshot. Ensure the visuals transition through at least five of the following six layers:

1. `Visual hook`: A visual problem or desire that cannot be replaced by a generic product appears in the first three seconds.
2. `World-building`: Establish time, space, audience context, or brand world rules after hooking the viewer.
3. `Product trigger`: The product enters the cause-and-effect chain through usage, texture, sound, or physical change.
4. `Mechanism/material proof`: Use macro shots, movement, lighting, or real feedback to give the product observation time.
5. `Emotional/functional fulfillment`: Show the altered state rather than announcing the effect via voiceover.
6. `Brand closure`: The hero shot, packshot, and endboard each perform their respective roles.

Use controlled changes to increase richness:

- Framing transitions from environment to character/product, then to material macro shots, and finally returns to the hero shot;
- Lighting or color follows a single, clear evolutionary curve;
- Sound progresses layer by layer from environment to product trigger, musical development, and finally the brand endnote;
- Transitions are triggered by the action, lighting, shape, or sound of the previous shot; avoid non-causal random montages;
- New story or commercial information must appear every 4 to 6 seconds; do not repeat the same action.
- Each 4 to 6-second narrative module can contain 1 to 3 natural shots; the module is an information cutoff point, not a mandatory one-take shot.
- Excluding the final packshot, low-motion compositions without a second state within approximately 2 seconds should switch shots or be compressed; two character atmosphere shots with the same function must not appear consecutively.
- The primary action used in the first three seconds' hook must not reappear with the same framing and function between 3–26 seconds; assign a unique action and new information that cannot be substituted by other segments to each segment.

For tasks with only one product image, prioritize establishing "changes in the world around the product" and avoid repeatedly making the product rotate, open/close, or float. Enrich the visuals through environmental scale, material macro shots, light trails, liquid motion, and camera framing changes while keeping the product itself stable.

## Shot List Fields

Specify clearly for each shot:

1. Time range;
2. Framing and camera angle;
3. Starting state;
4. Unique primary action;
5. How the camera observes the action;
6. Environmental or material feedback;
7. Sound;
8. Product/brand task;
9. Ending state and transition to the next shot.

## Packshot and endboard

Differentiate between the two:

- `Hero reveal`: Brings the product into the brand climax through movement, lighting, scale, or material relationships, resolving "how the product is seen."
- `Packshot`: A clear display of the real product or packaging, resolving "what is being sold."
- `Endboard`: A graphic delivery of the Logo, proposition, CTA, and legal information, resolving "who to remember and what to do next."

If the hero reveal and packshot are adjacent at the end, prioritize merging them into a continuous brand closure: approximately 0.8 to 1.5 seconds transitioning from a detail or moving state into the full bottle/product, then stabilizing for about 3.5 to 4.5 seconds. Do not arrange a full product hero module followed by another nearly identical full frontal packshot; the model may easily merge the two into an excessively long freeze frame.

For the 30-second timeline, specify the earliest appearance of the full frontal bottle/product, which typically is no earlier than the last 4.5 to 6 seconds. The brand voiceover can start earlier during character fulfillment, handheld contexts, or product details; do not prematurely enter the full packshot just because the voiceover mentions the brand name.

Seedance can generate packshot atmosphere and camera movement, but precise packaging text, Logos, and layouts are deferred to post-production by default. If there is only a generated product without real product reference, explicitly state: "Concept pre-visualization; appearance cannot serve as the final commercial delivery."

## Sound Structure

Retain only sound layers that serve the proposition:

- Dialogue/Voiceover: Carries key information that cannot be expressed visually alone;
- Ambient sound: Establishes realistic spaces;
- Product sound: Reinforces proofs like tactile feel, speed, opening/closing, pouring, spraying, or clicking;
- Music: Controls the emotional arc, does not replace action rhythm descriptions;
- Silence: Used for reveals, reversals, or the product hero moment.

Avoid cramming long voiceovers, multiple dialogues, complex lyrics, and heavy sound effects into a 15-second frame.

## Custom Duration

Do not proportionally stretch the 15-second or 30-second templates. First, confirm the exact total seconds and the current platform's single-generation limit, then re-budget:

- Less than 3 seconds: Enter the product event immediately in the first frame, completing product and brand recognition simultaneously before ending;
- 3 to 14 seconds: Retain the first three-second hook, selecting only one proposition and one primary proof;
- 16 to 29 seconds: Add genuine new contexts, proofs, or relationship changes to the 15-second skeleton; do not repeat actions just to fill time;
- Over 30 seconds: Split into multiple continuous segments based on the core proposition, each with clear starting and ending states, and provide post-production connection methods; if the current platform supports longer single generations, it can be adjusted to a single prompt based on tested capabilities.

Any custom duration must maintain a single core proposition. Long versions add new information every 4 to 6 seconds. The brand closure duration is allocated based on total video length and delivery complexity; the product cannot merely flash in the final frame.
