# Short Film Audio Design

## Audio Philosophy

Short film audio is CINEMATIC — it serves the story, creates atmosphere, and reinforces visual information. Unlike TVC (scripted voiceover) or Vlog (spontaneous speech), short film audio is a complete sound design layer.

## Seedance 2.5 Audio Format

Seedance 2.5 can generate visuals, voice, and sound effects synchronously. When using native audio generation:

### Dialogue
- Enclosed in double quotes: "Drop your sword!"
- Preceded by speaker identification: ASHA says: "Arjun, stay back!"
- Specify delivery: "in a deep, resolute voice", "whispering", "shouting"
- Specify language: "English dialogue in natural lip sync", "Mandarin dialogue, sync lip movements"
- Keep dialogue within Seedance capacity: approximately 40-50 characters per 30 seconds for Chinese, 15-25 words for English

### Sound Effects
- Marked with angle brackets: <Wind rustling through bamboo forest>
- Specific and descriptive: <metallic sword clash> not <fighting sounds>
- Layer multiple ambient sounds: <wind, rain, cable groan, cracking wood, river roar>
- Specify timing relative to visual events: <cable snaps with a sharp metallic crack>

### Background Music (when used)
- Marked with parentheses: (Distant guzheng melody, slow and deep)
- Specify instruments, tempo, and mood
- Music must be LOWER than dialogue in the mix
- Many short films work BETTER without music — ambient sound creates more tension

### Mixing Priority
1. Dialogue: clear and prominent
2. Sound effects: environmental layer
3. Music: lowest in the mix

## Dialogue Writing Rules

### Natural Dialogue vs. Narration
- In-scene dialogue: spoken by visible characters, with lip-sync
- Voiceover narration: spoken by unseen narrator, when specified
- Internal monologue: avoid in Seedance prompts (not reliably generated)

### Dialogue Guidelines
- Short and impactful: 2-8 words per line for action/tension
- Longer lines (10-20 words) only for calm/dramatic moments
- Specify exact dialogue in quotes
- Include delivery direction: tone, volume, emotion
- Language must match the character and setting
- Multiple languages in one film: specify which character speaks which language

### Dialogue Distribution
- 15s film: maximum 2-3 lines of dialogue
- 30s film: maximum 5-8 lines of dialogue
- Leave room for silence — the best moments often have no words
- Dialogue should REVEAL character or advance plot, never describe what's visible

## Sound Design by Genre

### Action/Thriller
- Footsteps on specific surfaces (wet asphalt, metal grating, gravel)
- Impact sounds: flesh, metal, glass, wood
- Environmental: rain, wind, traffic, sirens
- Breathing: escalating with exertion
- Vehicle: engine types, tire squeal, horn
- Destruction: glass shattering, metal bending, concrete crumbling

### Fantasy/Sci-Fi
- Magic: energy crackle, whoosh, resonance
- Creature: breathing, roaring, wing flapping, scale rustling
- Weapons: sword ring, energy hum, impact
- Environment: wind, water, fire, thunder
- Transformation: material change (flesh to armor, organic to metallic)

### Horror/Mystery
- Silence is the primary instrument
- Subtle sounds amplified: dripping water, distant footsteps, creaking
- Sudden loud sounds for jump scares (use sparingly)
- Atmospheric: low-frequency rumble, wind, breathing
- Absence of expected sound is terrifying

### Romance
- Heartbeat under tension
- Ambient warmth: café chatter, birdsong, gentle wind
- Fabric rustling during close moments
- Breathing changes with emotional intensity
- City ambience at a distance (creating intimate bubble)

### Historical/Period
- Period-appropriate sounds only
- No modern technology sounds
- Natural materials: wood, stone, metal of the era
- Animal sounds: horses, birds, livestock
- Human activity: market chatter, smithing, ceremonies

### War/Military
- Explosions at various distances (close = sharp, far = rumble)
- Gunfire, ricochets (for era-appropriate weapons)
- Aircraft engines, propellers
- Mud, water, debris under foot
- Radio static, commands

## Music Direction

### When to Use Music
- User explicitly requests it
- Genre demands it (dance/performance, animated comedy, romance)
- Emotional arc needs musical support

### When to AVOID Music
- User says "no music" — respect absolutely
- Realism-focused genres (thriller, horror, war documentary style)
- When ambient sound creates more tension than music would
- When dialogue is dense and music would compete

### Music Specification
- Instruments: name specific ones
- Tempo: BPM range or descriptive ("slow and contemplative", "driving and urgent")
- Build: when music enters, peaks, and exits
- Mood keywords: 2-3 emotional descriptors
- Cultural match: instrument choices match the setting's culture

## Audio Anti-Patterns
- Music drowning out dialogue or important sound effects
- Sound effects that don't match what's visible on screen
- Dialogue in a language that doesn't match the character/setting
- Missing ambient sound (dead silence when there should be environment)
- Overly dramatic risers/booms that feel like stock trailer music
- Sound effects playing before their visual trigger
- Echo/reverb that doesn't match the space

## No-Audio Short Films
Some prompts specify "no dialogue, no narration, no music." For these:
- Environmental sound design carries the entire audio layer
- Every surface interaction must have its sound specified
- Silence itself becomes a dramatic tool
- Breathing and body sounds become prominent
