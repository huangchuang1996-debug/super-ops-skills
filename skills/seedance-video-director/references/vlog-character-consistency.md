# Vlog Character Consistency and Natural Behavior

## Identity Lock

Identity drift between shots is a critical failure. The character must be recognizably the exact same person at 0s and 30s.

*   **Reference Image Enforcement:** When a reference image is provided, preserve EXACT facial features, hairstyle, skin tone, body proportions, and overall appearance in EVERY shot.
*   **Prompt Syntax:** You MUST explicitly state in the prompt: "Use the woman/man from the reference image as the main character. Maintain exact facial identity, hairstyle, facial features, body proportions, and overall appearance throughout."
*   **Wardrobe Consistency:** Do NOT introduce wardrobe changes unless the vlog explicitly spans multiple days. If multiple days are requested, state the transition clearly (e.g., "Day 2: Character wears [new outfit]").

## Character Description Requirements

When no reference image exists, you MUST define the character with the following 7 parameters to prevent AI drift:

1.  **Age and Feel:** State the specific age range and visual feel (e.g., "early 20s", not just "young").
2.  **Ethnicity and Appearance:** Define specific ethnic backgrounds or strong physical markers.
3.  **Hair:** Specify color, length, style, and physics (e.g., "loose ponytail that bounces", not just "long hair").
4.  **Clothing:** Define specific items, colors, and fit (e.g., "oversized cream sweatshirt and faded straight-leg jeans", not "casual outfit").
5.  **Makeup Level:** Specify the exact level: "minimal makeup", "no makeup", or "natural everyday makeup". Do NOT allow full glam unless explicitly requested.
6.  **Personality Energy:** Define the vibe for the generation (e.g., "bright and energetic", "calm and relaxed", or "spontaneous and playful").
7.  **Physical Details:** Explicitly command realistic textures. State "skin texture must be realistic with visible pores, not airbrushed."

## Natural Behavior Rules

Vlog characters must act like real people, not actors in a commercial.

*   **No Posing:** Characters must NOT pose for the camera in boyfriend/POV vlogs. Do NOT use model-like posing, perfect posture, or theatrical gestures.
*   **Selfie Vlog Directing:** In solo selfie vlogs, the creator can address the camera directly, but expressions must remain natural and not exaggerated.
*   **Spontaneous Reactions:** Instruct the generator to include micro-expressions and unscripted reactions (e.g., "laughing when food is too hot", "genuine micro-surprise", "small clumsy mistakes").
*   **Camera Awareness:** For boyfriend/POV vlogs, explicitly prompt the character to act as if they are "sometimes forgetting the camera is there."
*   **Walking Physics:** Movement must reflect real physics. Specify: "natural walking physics with realistic weight shifts, arm swing, hair bounce, and bag movement."

## Interaction with Others

*   **Background People:** Background extras must walk naturally. They must NOT look at the camera and must NOT react to the main subject.
*   **Staff/Vendors:** Interactions with service staff must be brief and natural. Do NOT generate extended dialogue or overly enthusiastic reactions.
*   **The Operator:** The boyfriend/camera operator can laugh or speak short phrases but is NEVER to be seen on camera.
*   **Multiple Characters:** If multiple characters are in focus, lock ALL identities separately with distinct, non-overlapping visual markers.

## Continuity Checklist

Before finalizing any sequence of shots, verify:

*   Same face in every shot.
*   Same clothing in every shot (unless multi-day is explicitly stated).
*   Same accessories (bag, watch, earrings) remain present throughout.
*   Hair style remains consistent (e.g., same ponytail, same parting).
*   Skin tone remains consistent (no sudden tan/pale shifts).
*   Makeup level remains consistent.
*   No sudden appearance of items not previously established.

## Common Failures to Prevent

Explicitly guard against these common generation errors in your prompts:

*   **Identity Drift:** Face changes subtly between shots.
*   **Wardrobe Shifts:** Clothing color or style changes unexpectedly.
*   **Hair Inconsistency:** Hair suddenly changes from up to down or alters parting.
*   **Beauty Filters:** Skin becomes artificially smooth or airbrushed in some shots.
*   **Teleportation:** Character appears in a new location without a logical transition.
*   **Anatomy Glitches:** Hands, fingers, or body proportions distort or change unexpectedly.
