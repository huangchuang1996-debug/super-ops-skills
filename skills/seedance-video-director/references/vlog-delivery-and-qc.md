# Vlog Delivery and Quality Control

This document establishes the mandatory quality control standards and delivery checklists for all Seedance 2.5 vlog content generation. Every prompt must pass this audit before delivery to ensure the output maintains the raw, authentic, and unfiltered aesthetic required for vlog formats.

## Pre-Delivery Checklist

Run every check before finalizing any vlog prompt. Do not deliver a prompt that fails any of these criteria.

### 1. Character Consistency Audit
- [ ] Same face maintained across all shots
- [ ] Same clothing maintained throughout
- [ ] Same hair style maintained throughout
- [ ] Same accessories maintained throughout
- [ ] Skin tone consistent across varying lighting conditions
- [ ] Body proportions consistent in all framing (wide, mid, close-up)
- [ ] Reference image identity strictly preserved (if provided)

### 2. Camera Realism Audit
- [ ] Primary camera persona (e.g., handheld smartphone, static phone) declared and maintained
- [ ] At least 5 smartphone realism signals present in prompt (e.g., slight hand shake, rolling shutter, auto-focus hunting, exposure shifts, high ISO noise)
- [ ] No cinematic camera moves present (e.g., no dolly, crane, or slider shots)
- [ ] No drone or aerial shots present
- [ ] No gimbal-perfect stabilization described
- [ ] Exposure transitions explicitly written for indoor/outdoor lighting changes
- [ ] Autofocus behavior specified for close-ups and dynamic movement

### 3. Scene Flow Audit
- [ ] Locations connect logically; zero teleportation between disparate environments
- [ ] Time-of-day progresses forward naturally, never backward
- [ ] Lighting matches stated time of day in each scene
- [ ] Entry and exit transitions written for location changes
- [ ] Weather consistent across adjacent scenes
- [ ] Background activity level appropriate for time and location

### 4. Dialogue and Audio Audit
- [ ] Dialogue sounds natural, spontaneous, and unscripted
- [ ] No voiceover narration present; all speech is in-world
- [ ] Ambient audio environment specified (e.g., street noise, cafe chatter, room tone)
- [ ] No background music included (unless explicitly requested by user)
- [ ] Dialogue volume and delivery realistic for phone microphone capture distances
- [ ] Zero commercial messaging, brand slogans, or product pitches

### 5. Pacing Audit
- [ ] Total duration matches user specification exactly
- [ ] No static shot exceeds 3 seconds without character speech or visible physical action
- [ ] New visual or narrative beat occurs every 4-6 seconds
- [ ] Opening establishes camera persona and character context within the first 3 seconds
- [ ] Closing features a natural vlog ending (e.g., sign-off, quiet moment, waving to lens)
- [ ] Total shot count appropriate for the format and duration

### 6. Food and Product Audit (if applicable)
- [ ] Food textures described as realistic and imperfect, avoiding CGI perfection
- [ ] Tasting reaction chronologically follows the actual bite, not simultaneous
- [ ] Product appearance matches reference image (if provided)
- [ ] Product obeys correct physical properties (weight, gravity, interaction)
- [ ] No distorted, melted, or anatomically incorrect hands interacting with product
- [ ] Zero reliance on readable text within the scene (due to Seedance limitations)

### 7. Prompt Technical Audit
- [ ] Format declaration explicitly includes duration, style, and aspect ratio
- [ ] Character lock section present and fully detailed
- [ ] Camera persona section present and fully detailed
- [ ] Shot-by-shot breakdown with precise timecodes present
- [ ] Visual requirements block present
- [ ] Negative prompt block present
- [ ] Prompt is compiled into one continuous text block for Seedance input
- [ ] Zero TVC-specific language (e.g., no "packshot", "endboard", "brand closure", or "USP")
- [ ] Zero internal analysis, rationale, or strategy notes leaked into the final prompt

### 8. Anti-Pattern Audit
- [ ] No TVC narrative structure imposed on vlog content
- [ ] No commercial propositions or brand messaging
- [ ] No beauty filters, skin smoothing, or artificial lighting enhancements described
- [ ] No text overlays or subtitles (unless specifying a freeze-frame ending in UGC)
- [ ] No exaggerated expressions, theatrical gestures, or over-acting
- [ ] No perfect symmetrical framing; embrace off-center, casual composition

## Common Rejection Triggers

The following failures are the primary reasons generated vlogs look artificial or "fake". Avoid them entirely.

1. **Character Morphing:** Character face or features changing between shots.
2. **Cinematic Moves:** Cinematic camera movements (dolly, crane, slider) appearing in a "smartphone" vlog.
3. **Studio Lighting:** Studio-quality, perfectly balanced lighting in a casual or chaotic setting.
4. **Plastic Skin:** Over-perfect skin with no texture, pores, or natural imperfections.
5. **Over-acting:** Exaggerated facial expressions or theatrical physical gestures.
6. **Ad Copy Dialogue:** Dialogue that sounds scripted, promotional, or like advertisement copy.
7. **Background Staring:** Background extras or people in public staring directly at the camera.
8. **Object Inconsistency:** Products or props appearing, disappearing, or changing state between shots.
9. **Time Warps:** Time-of-day inconsistency (e.g., day to night to day) without narrative justification.
10. **Dead Air:** Missing ambient audio descriptions, resulting in a sterile, lifeless environment.

## Post-Generation Review

When the user returns with a generated video, execute the following review process:

1. **Extract and Review:** Review frame-by-frame to check character consistency and physical continuity.
2. **Verify Camera Persona:** Confirm camera realism signals (shake, focus, exposure) are clearly visible.
3. **Check Transitions:** Review scene transitions for continuity breaks or illogical jumps.
4. **Audio Sync:** Verify dialogue lip-sync matches the rhythm of natural speech.
5. **Identity Check:** Identify any shots where the character's identity drifts from the reference.
6. **Spot Artifacts:** Note any cinematic artifacts or AI hallucinations that break the vlog realism.
7. **Actionable Output:** Deliver a report detailing preserved items, a single clear correction layer, and a revised retry prompt.
