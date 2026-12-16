# Short Film Prompt Compilation for Seedance 2.5

## Prompt Architecture

A short film prompt for Seedance 2.5 follows this structure:

1. **Header Block** — duration, resolution, aspect ratio, style declaration, shot count
2. **Cast Block** — all character descriptions with identity locks
3. **Environment Block** — setting descriptions, per-scene if multiple
4. **Shot-by-Shot Script** — each shot with timecodes, visual events, camera, dialogue, audio
5. **Camera Direction** — overall cinematography rules
6. **Audio Direction** — dialogue language, sound design, music (or no music)
7. **Quality Tags** — positive visual quality descriptors
8. **Negative Prompt** — banned visual/audio behaviors

## Header Block Template
```
[Duration]-second [resolution] [style] [genre] short film, [shot count] [transition type] shots.
```
Examples:
- "15 second 16x9 photoreal survival drama 13 hard cut shots"
- "30-second cinematic animated short"
- "30-second ultra-realistic cinematic disaster sequence"
- "30-second continuous one-take shot, no cuts"

Elements:
- Duration: exact seconds
- Resolution: 720p, 1080p, 4K UHD, or unspecified
- Aspect ratio: 16:9, 9:16, 4:5
- Style: photoreal / ultra-realistic / cinematic / animated / 3D animated / stylized
- Genre: survival drama, action thriller, fantasy, comedy, romance, horror, etc.
- Shot structure: "[N] hard cut shots" or "continuous one-take" or "[N] shots"
- Frame rate: 24fps (default cinematic) or specified

## Cast Block Template

### Named Characters
```
CAST
[NAME] [gender] [age] [ethnicity] [physical description] [distinguishing marks]
```
Example:
```
ASHA female 31 South Asian warm brown skin dark wavy shoulder length hair thick brows tiny crescent scar beside the left brow
```

### Wardrobe (separate from cast)
```
[SCENE NAME]
[NAME] [complete outfit description from outer layer to shoes]
```
Example:
```
PRESENT storm gorge
ASHA rust orange shell jacket charcoal thermal olive climbing trousers harness one torn glove dark red scarf soaked hair
```

### Consistency Lock
```
faces ages and builds stay identical in every shot wardrobe changes only across a hard cut into a [scene type]
```

### Reference Image Lock
```
Reference Character: Use the [nth] image as [character role]. Maintain identical face, hairstyle, [outfit], and identity throughout all shots.
@Image [N] locked to Character ID [letter]: [role description]
```

## Environment Block Template
```
[SCENE NAME] [specific location], [time/weather], [color palette]
[5+ environmental details]
```
Example:
```
PRESENT storm gorge in the Himalaya old plank and cable bridge one cable snapped gray blue river far below cold rain low cloud steel blue palette
```

### Reference Location Lock
```
Reference Location: Use the [nth] image as [location]. Maintain identical architecture, [specific elements], and lighting throughout every scene.
```

## Shot-by-Shot Script Template

### Numbered Shot Format (Hard Cuts)
```
[shot number] [camera angle/movement] [shot size] [visual description] [dialogue if any]
```
Example:
```
1 tilted handheld extreme close up of Asha hanging from a wet plank shouting "Arjun stay back"
```

### Timecoded Scene Format
```
[START]-[END]s: [Camera]. [Visual description]. [Dialogue]. [Audio cue].
```
Example:
```
00:00–00:04 → Courier rides an electric scooter through nearly empty Shanghai streets, checking the delivery address at a red light.
```

### Timecoded with Scene Title
```
[START]–[END] | [Shot Type] | [Scene Title]
[Detailed description]
```
Example:
```
[00:00–00:02.5 | Establishing Wide | Spotting Pursuers]
```

## Camera Direction Block
```
CAMERA [overall style description]
[specific rules for different scene types]
```
Example:
```
CAMERA unstable handheld dutch tilts and fast push ins in the present smoother controlled moves inside memories instability snapping back on every cut real motion blur believable body weight
```

## Audio Direction Block
```
AUDIO [language] dialogue in natural lip sync [list of environmental sounds] and nothing else
[what to exclude]
```
Example:
```
AUDIO English dialogue in natural lip sync wind rain cable groan cracking wood river roar breathing gasps hand impact falling debris city rain surf cooling engine and nothing else
no music no score no risers no booms no narration no subtitles
```

## Quality Tags Block
Positive descriptors appended to reinforce quality:
```
ultra realistic, cinematic [genre] masterpiece, physically based rendering, realistic [specific physics], HDR, [resolution], [specific textures], consistent character identity, [specific quality], no music, no text, no logo, no watermark
```

## Negative Prompt Block
Explicitly ban failure modes:
```
NEGATIVE no [list of things to avoid]
```
Common items:
- Identity: no face changes, no identity drift, no character morphing
- Quality: no blurry, no bad quality, no jpeg artifacts
- Anatomy: no deformed, no mutated, no bad anatomy, no poorly drawn hands
- Continuity: no changing clothes, no background shift, no disappearing props
- Branding: no text, no logos, no watermarks, no subtitles
- Style: no CGI appearance, no anime style (for live-action), no beauty filter

## Prompt Length Guidelines
- 15s film: 200-500 words
- 30s film: 400-1000 words
- Complex 30s (multi-character, detailed choreography): 800-1500 words
- One-take concept films: 600-1200 words

## Format Rules
- Keep as one continuous text block for Seedance compatibility OR clearly structured sections
- Do not embed analysis, rationale, or strategy in the prompt
- Timecodes must be exact and non-overlapping
- Total shot durations must sum to the declared total duration
- Every character mentioned must be defined in the cast block
- Every location must be specified in the environment block

## Common Mistakes
- Writing a screenplay instead of visual instructions
- Describing internal emotions instead of visible actions
- Forgetting the negative prompt block
- Shot durations not summing to total duration
- Character descriptions that are too vague
- Missing camera direction for individual shots
- Using TVC language (packshot, USP, brand closure) in a film prompt
- Using Vlog language (selfie, smartphone, creator) in a cinematic prompt
- Forgetting to specify dialogue language
- Including music when "no music" is the right choice
