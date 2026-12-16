# Short Film Character Design and Consistency

## Character Design Specification

Every named character must be defined with ALL of the following:

### Physical Identity
1. **Name** — a short identifier used throughout the prompt (e.g., ASHA, ARJUN, PILOT).
2. **Gender and age** — exact age or tight range ("31" not "young adult").
3. **Ethnicity/appearance** — specific visual descriptor ("South Asian", "East Asian", "European").
4. **Build** — height, body type, physical condition ("slender and toned with athletic physique", "tall and muscular", "petite").
5. **Face** — specific features: brow shape, jaw, eyes, nose, skin texture, any distinguishing marks.
6. **Distinguishing marks** — scars, moles, birthmarks with EXACT location ("tiny crescent scar beside the left brow").
7. **Hair** — color, length, texture, style, how it moves ("dark wavy shoulder-length hair", "black collarbone-length hair tied in loose low ponytail").
8. **Skin** — tone, texture requirements ("warm brown skin", "real pores, fine texture, natural asymmetry").

### Wardrobe Specification
1. **Default outfit** — complete head-to-toe description with colors, materials, fit.
2. **Scene-specific changes** — when wardrobe changes, specify exactly which scene and what changes.
3. **Accessories** — bags, jewelry, weapons, tools with exact descriptions.
4. **Wardrobe change rules**: 
   - Changes ONLY across hard cuts into different scenes/timeframes.
   - NEVER within a continuous sequence.
   - When a character has multiple outfits, specify exactly which timecodes each outfit appears.

### Performance Direction
- **Emotional arc across the film**: "initial alertness → tense acceleration → brief panic → re-focusing".
- **How they express emotion**: through actions, not descriptions ("express tension through backward glances, rapid breathing, scanning" NOT "she looks scared").
- **What they DON'T do**: "no exaggerated bulging eyes, screaming, or emoji-like terror".

## Multi-Character Rules

When a film has 2+ characters:

### Identity Lock
- Each character gets a unique ID: "Character ID A", "Character ID B" or name-based.
- State explicitly: "Identities, faces, physiques, and clothing are non-interchangeable".
- For groups: "Count always [N], no duplicating, merging, disappearing, or adding new ones".
- Track spatial positions: who is screen-left, screen-right, leading, following.

### Differentiation Requirements
- At least 3 DISTINCT visual markers between any two characters.
- Markers should be: build, clothing color, hair, and one unique accessory/feature.

| Character | Build | Clothing | Accessory/Feature | Spatial Position |
| :--- | :--- | :--- | :--- | :--- |
| **Pursuer A** | Tall | Charcoal hoodie | Leading | Screen-right |
| **Pursuer B** | Burly | Denim jacket | Left-behind | Background |
| **Pursuer C** | Thin | Brown jacket | Beanie | Screen-left |

### Multi-Character Action Rules
- Maximum 2 characters as simultaneous action subjects in one shot.
- Background characters must not steal focus.
- Track who is where in every shot — no teleportation.
- When characters interact physically (fight, embrace, rescue), specify exact body mechanics.

## Reference Image Handling

### When Reference Images Are Provided
- **Format**: "@Image 1 locked to Character ID A: [role description]".
- **State what the reference IS responsible for**: face, hairstyle, body proportions.
- **State what it is NOT responsible for**: environment, lighting, wardrobe (unless specified).
- **Instruct**: "Maintain identical face, hairstyle, facial features, body proportions, and overall appearance throughout".

### When No Reference Images Exist
- Build the character from the physical identity checklist above.
- Include at least 6 physical descriptors.
- Avoid generic descriptions: "beautiful woman" = FAILURE, "25-year-old East Asian female with oval face, dark almond eyes, black long hair with white jade hairpin" = CORRECT.

## Character Aging and Transformation

For films where characters age or transform (e.g., biographical journeys):
- Changes must occur within the frame during movement.
- Use physical wipes: shadows sweep, pillars pass, doorways crossed.
- Specify what changes: face maturity, beard growth, hair style, clothing era.
- Specify what stays: same person, same eyes, same fundamental bone structure.
- Never allow abrupt jumps — each transition must have a physical cause.

## Creature and Non-Human Characters

For fantasy/sci-fi creatures (dragons, kaiju, etc.):
- **Physical design**: size (exact meters), materials (scales, armor, flesh), coloring, distinguishing features.
- **Movement**: physical realism (muscle, inertia, wingbeats), no floating.
- **Differentiate**: between mechanical (matte gunmetal, hydraulic joints) and organic (flesh, scales, blood).
- **State explicitly**: "Only ONE [creature] exists" if uniqueness matters.
- **Detail textures**: "thousands of individually layered opalescent scales with keratin texture, micro-wear and dirt seams".

## Consistency Failures to Prevent
- Face changes between shots (identity drift).
- Clothing changing within a continuous sequence.
- Scars, tattoos, or distinguishing marks appearing/disappearing.
- Hair changing style, length, or color unexpectedly.
- Characters duplicating, merging, or disappearing.
- Weapons or props switching between characters.
- Body proportions or build changing.
- Skin tone shifting between shots.

## Character Checklist
- [ ] Every named character has complete physical identity.
- [ ] Every character has explicit wardrobe specification.
- [ ] Multi-character scenes have spatial tracking.
- [ ] Reference images are properly locked to character IDs.
- [ ] Wardrobe changes are scene-specific with timecodes.
- [ ] Performance direction uses visible actions, not internal emotions.
- [ ] Distinguishing marks are specific and located.
- [ ] Creature designs have exact measurements and material descriptions.
