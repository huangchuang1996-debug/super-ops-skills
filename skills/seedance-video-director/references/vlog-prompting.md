# Vlog Prompt Compilation for Seedance 2.5

This reference details how to structure, write, and format prompts for Seedance 2.5 to generate authentic vlog and UGC-style content. Vlog generation requires a completely different approach from TVC generation—prioritizing realism, imperfect camera behavior, and natural character action over cinematic perfection.

## Prompt Architecture

A vlog prompt for Seedance 2.5 must follow this exact sequential structure:

1. **Format declaration** — Duration, aspect ratio, and core style declaration.
2. **Character lock** — Detailed character description or reference image instruction to ensure consistency.
3. **Camera persona** — Who holds the camera and how it behaves (selfie, companion, fixed).
4. **Shot-by-shot breakdown** — Sequential timeline of scenes with timecodes, visual events, and dialogue.
5. **Visual requirements** — Realism signals, lighting, environmental details, and camera artifacts.
6. **Negative prompt** — Banned visual behaviors (typically anti-cinematic constraints).

## Format Declaration Template

Start every prompt with the format declaration. This sets the base model behavior before specific details are processed.

```text
[Duration]-second ultra-realistic [style] vlog filmed entirely like genuine [device] footage with natural handheld movement, [3-5 realism signals]. [Aspect ratio].
```

**Variables:**
- **Styles:** `smartphone food vlog`, `travel vlog`, `boyfriend vlog`, `UGC product review`, `casual home recording`
- **Devices:** `smartphone`, `modern flagship phone`, `small mirrorless camera`, `phone`
- **Aspect Ratios:** `16:9 horizontal` (default), `9:16 vertical` (TikTok/Reels/Shorts), `4:5` (Instagram)

## Character Lock Templates

Character consistency is critical. Use the following templates based on whether you are using an image prompt.

### With Reference Image
```text
Use the [person] from the reference image as the main character. Maintain exact facial identity, hairstyle, facial features, body proportions, and overall appearance throughout the entire video. [He/She] must remain clearly the same person in every moment.
```

### Without Reference Image
```text
A [age] [ethnicity descriptor] [gender] with [hair details], [clothing details], [makeup level], [personality energy]. Natural skin texture with realistic pores, natural hair movement, authentic body proportions, completely natural expressions.
```

## Camera Persona Templates

Define the "operator" of the camera. The model needs to know *why* the camera is moving.

### Selfie (Front-Facing Camera)
```text
[She] holds [her] smartphone at arm's length and casually talks to the camera. Natural handheld movement and slight framing imperfections.
```

### Boyfriend / Companion POV
```text
The camera feels like a real boyfriend holding a small mirrorless camera or phone, not a professional production. Natural handheld movement, imperfect framing, occasional camera shake, spontaneous reactions. [She] does not pose for the camera.
```

### Surface / Fixed Recording
```text
As if a friend casually left a phone recording on the counter. Camera remains several feet away at [surface] height.
```

## Shot-by-Shot Writing Rules

Structure the narrative using clear time blocks.

- **Use timecodes:** "0–5s:", "5–10s:", etc.
- **Shot anatomy:** Each shot must specify what happens visually, the camera behavior, the character action, and any dialogue.
- **Tense:** Write in the present tense, active voice.
- **Camera-specific details:** Explicitly mention camera behaviors like "the camera naturally adjusts exposure" or "autofocus subtly shifts."
- **Dialogue formatting:** Write dialogue realistically: `'She says, "Okay, this is so good!"'` or `'She naturally says something like: "Let's go!"'`

## Visual Requirements Block

Append this block after the shot breakdown to reinforce the vlog aesthetic. Copy or adapt this per generation:

```text
Authentic [locale] environment, realistic human behavior, natural walking physics, real-looking food textures, accurate skin texture, natural hair movement, realistic reflections, imperfect smartphone framing, subtle autofocus hunting, automatic exposure adjustments, slight handheld shake, natural motion blur, realistic low-light smartphone noise, true-to-life colors, detailed background activity, genuine vlog energy, high-resolution smartphone footage, photorealistic, documentary realism.
```

## Negative Prompt Block

Always include a negative block to suppress the model's bias toward high-end commercial aesthetics.

```text
No cinematic camera moves, no drone shots, no artificial slow motion, no CGI appearance, no text, no subtitles, no beauty filter, no commercial look, no exaggerated acting, no perfect stabilization, no studio lighting, no dramatic transitions, no logos, no watermarks.
```

## Continuous Take vs Multi-Shot

Specify the editing structure clearly:

- **Boyfriend / Day-in-life:** Write as "single unbroken handheld take" or "continuous footage".
- **UGC / Selfie review:** Write individual shots separated by "fast jump cuts".
- **Home recording:** Write as "continuous recording from fixed position".

## Reference Image Handling

When using reference images in Seedance, be explicit about their boundaries:

- **Face references (`@image1`):** State "Use person from @image1, preserve exact identity."
- **Product references (`@image2`):** State "Use product from @image2, preserve exact appearance."
- **Boundaries:** Never claim reference images provide things they don't (e.g., environment, lighting).
- **Clarity:** State what each reference IS and IS NOT responsible for.

## Prompt Length Guidelines

- **15s vlog:** 150-300 words. (Typically 5-8 fast cuts or 1-2 continuous scenes).
- **30s vlog:** 300-600 words. (Typically 5-8 scenes of 3-6 seconds each).
- **Balance:** Include both positive and negative visual requirements.
- **Formatting:** Keep the prompt as one continuous text block (or clearly separated paragraphs) for Seedance compatibility. Do not use deeply nested lists in the final output passed to the model.

## Common Mistakes to Avoid

- **Writing TVC-style product placement into a vlog:** Real vlogs do not have perfect product lighting or hero shots.
- **Adding brand messaging or commercial propositions:** Keep dialogue natural and casual.
- **Using cinematic terminology:** Do not use terms like "dolly", "tracking shot", or "rack focus". Use "handheld pan", "walking forward", "autofocus shifts".
- **Over-scripting dialogue:** Keep speaking parts brief and natural.
- **Forgetting to include negative prompts:** This is the #1 cause of vlog prompts turning into glossy commercials.
- **Not specifying camera persona:** The model will default to a floating cinematic camera if not told a human is holding it.
- **Not locking character identity:** Essential for multi-shot vlogs to prevent the subject from morphing.
