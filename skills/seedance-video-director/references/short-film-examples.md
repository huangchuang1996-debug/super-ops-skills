# Short Film Output Examples

## Example 1: 15-Second Survival Drama (Photoreal, Hard Cuts)

### Brief Assessment
- **Genre/Style**: Survival Drama / Photorealistic, Cinematic, Gritty
- **Pacing**: Rapid, frantic (13 hard cuts in 15 seconds)
- **Key Challenges**: Matching wardrobe across timelines (present disaster vs. flashbacks), coordinating physical interaction (rescue grab), high shot count in limited time.
- **Audio Strategy**: Heavy breathing, snapping wood SFX, orchestral crescendo, sudden silence on cut to black.

### Generation Config
- **Duration**: 15s
- **Aspect Ratio**: 16:9
- **Style**: Photoreal, 35mm anamorphic, Alexa 65
- **Structure**: 13 hard cuts, match cuts, flashback intercuts

### Cast & Environment
- **[A] Elena**: 30s, athletic build, messy brown hair. 
  - **Scene 1 (Present)**: Dirt-smudged face, wearing a bright yellow climbing jacket, ripped shoulder.
  - **Scene 2 (Flashback)**: Clean, wearing a cozy oversized grey sweater.
- **[B] Marcus**: 30s, broad shoulders, short black hair. 
  - **Scene 1 (Present)**: Sweaty, wearing a blue carabiner harness over a black thermal shirt.
  - **Scene 2 (Flashback)**: Clean, wearing a crisp white linen shirt.
- **Environment 1 (Bridge)**: Dilapidated wooden suspension bridge over a misty Himalayan chasm. Blizzard conditions, steel blue color grading.
- **Environment 2 (Flashback)**: Warm, sunlit Parisian cafe interior. Golden hour lighting, sepia undertones.

### Scene Breakdown
- **0-3s**: The bridge collapses. Elena falls, grabs a rope.
- **3-6s**: Rapid intercutting between Elena's face and cafe flashbacks.
- **6-11s**: Marcus lunges, reaching down. Elena reaches up.
- **11-14s**: The hands clasp. The rope snaps.
- **14-15s**: Cut to black.

### Seedance 2.5 Prompt

```text
CAST & ENVIRONMENT
[A] Elena: 30s, athletic build, messy brown hair. Scene 1 Wardrobe: Dirt-smudged face, bright yellow climbing jacket, ripped shoulder. Scene 2 Wardrobe: Clean, cozy oversized grey sweater.
[B] Marcus: 30s, broad shoulders, short black hair. Scene 1 Wardrobe: Sweaty, blue carabiner harness over a black thermal shirt. Scene 2 Wardrobe: Clean, crisp white linen shirt.
[Env 1] Present: Dilapidated wooden suspension bridge over a misty Himalayan chasm. Blizzard conditions, heavy snow. Steel blue color palette.
[Env 2] Flashback: Warm, sunlit Parisian cafe interior. Golden hour lighting.

STYLE & SPECS
Photorealistic, cinematic, Arri Alexa 65, 35mm anamorphic lens, film grain. Fast-paced survival drama.

SHOT 1 [00:00-00:01]
[Env 1] 24mm WS. A wooden suspension bridge violently snaps in half amidst a roaring blizzard.

SHOT 2 [00:01-00:02]
[Env 1] 50mm MS. [A] Elena, wearing her bright yellow climbing jacket, falls backward into the chasm, her eyes wide with terror. 

SHOT 3 [00:02-00:03]
[Env 1] 85mm ECU. [A] Elena's gloved hands desperately grab a fraying manila rope.

SHOT 4 [00:03-00:03.5]
[Env 2] 50mm MS. Match cut. [A] Elena, now clean and wearing a grey sweater, laughs playfully across a cafe table.

SHOT 5 [00:03.5-00:04.5]
[Env 1] 85mm ECU. [A] Elena's dirt-smudged face, screaming in the blizzard.

SHOT 6 [00:04.5-00:05]
[Env 2] 50mm MS. Match cut. [B] Marcus, wearing a white linen shirt, smiles back at Elena in the warm cafe.

SHOT 7 [00:05-00:06]
[Env 1] 35mm MS. [B] Marcus, in his blue harness and black thermal, lunges forward over the broken edge of the bridge, reaching his arm down.

SHOT 8 [00:06-00:08]
[Env 1] 50mm High Angle POV. Looking down at [A] Elena dangling over the infinite misty chasm, the blizzard whipping around her yellow jacket. She reaches her hand upward.

SHOT 9 [00:08-00:11]
[Env 1] 85mm ECU. Slow motion. The gap between [A] Elena's dirt-covered hand and [B] Marcus's reaching hand closes. Their hands clasp tightly, locking together.

SHOT 10 [00:11-00:12]
[Env 1] 24mm Low Angle. [B] Marcus straining, muscles tense, holding Elena's weight against the storm.

SHOT 11 [00:12-00:13]
[Env 1] 100mm ECU. The fraying manila rope snaps completely.

SHOT 12 [00:13-00:14]
[Env 1] 50mm MS. [B] Marcus is violently yanked forward towards the edge by the sudden dead weight.

SHOT 13 [00:14-00:15]
HARD CUT TO BLACK.

[AUDIO]
SFX: Howling blizzard wind, violently cracking wood, snapping ropes.
SFX: Heavy, panicked breathing.
MUSIC: Intense orchestral strings building to a frantic crescendo.
00:14: Abrupt silence on the cut to black.
```

### Post Notes
- **Watch out for**: Seedance might blend the wardrobe between the flashback and present timelines. The prompt uses explicit Scene 1 / Scene 2 tags to prevent this.
- **Interaction**: Hand-holding (Shot 9) is notoriously difficult. Specifying "hands clasp tightly, locking together" helps force the engine to render the connection rather than clipping.


## Example 2: 30-Second Fantasy Dragon Flight (Continuous POV)

### Brief Assessment
- **Genre/Style**: Fantasy Sci-Fi / Epic, Immersive Realism
- **Pacing**: Deliberate start, leading into thrilling continuous motion (2 shots)
- **Key Challenges**: Maintaining creature design consistency, generating high-speed forward momentum without motion blur destroying detail, maintaining POV illusion.
- **Audio Strategy**: Creature vocalization, rushing wind, soaring brass score.

### Generation Config
- **Duration**: 30s
- **Aspect Ratio**: 9:16 (Vertical for immersive mobile format)
- **Style**: Fantasy realism, hyper-detailed textures, HDR
- **Structure**: 2 shots. Shot A (6s) Setup, Shot B (24s) Continuous POV flight.

### Cast & Environment
- **[A] Kael**: 20s, pale skin, sharp cheekbones, silver hair tied back. Wearing worn leather aviator goggles and a dark green scaled tunic.
- **[B] Ignis (Dragon)**: Massive creature. Crimson scales with obsidian ridges. Golden, slit-pupil eyes. Leather-like wings.
- **Environment**: High-altitude fantasy mountain range. Jagged peaks piercing through a sea of thick, rolling white clouds. Golden hour sunlight, creating deep orange hues.

### Scene Breakdown
- **0-6s**: Intimate moment. Kael calms the dragon.
- **6-30s**: First-person POV of the dragon diving off the cliff and soaring through the clouds.

### Seedance 2.5 Prompt

```text
CAST & ENVIRONMENT
[A] Kael: 20s male, pale skin, sharp cheekbones, silver hair tied back. Wardrobe: Worn leather aviator goggles resting on his forehead, dark green scaled tunic.
[B] Ignis (Dragon): Massive fantasy dragon. Crimson scales with obsidian ridges along its spine. Golden, slit-pupil eyes. Detailed reptilian textures.
[Env 1] High-altitude fantasy mountain range. Jagged slate peaks piercing through a sea of thick, rolling white clouds. Golden hour sunlight, deep orange hues.

STYLE & SPECS
Fantasy realism, epic cinematic, hyper-detailed textures, HDR, 9:16 vertical aspect ratio.

SHOT 1 [00:00-00:06]
[Env 1] 50mm CU. [A] Kael stands face-to-face with [B] Ignis the dragon on a rocky cliff edge. Kael gently places his hand on the dragon's snout. The dragon's golden eye blinks slowly. Kael pulls his leather goggles down over his eyes and nods.

SHOT 2 [00:06-00:30]
[Env 1] 14mm Ultra-Wide POV. First-person Point of View. Continuous unbroken shot.
The camera acts as Kael's eyes riding atop the dragon. We look down past the dragon's massive crimson neck and obsidian ridges. 
The dragon steps off the cliff edge and enters a sheer, terrifying vertical dive. The wind rushes past. 
At [00:12], the dragon violently snaps its leather-like wings open, arresting the fall. The camera banks hard to the right. 
From [00:15-00:30], the camera hurtles forward at extreme speed, skimming just inches above the sea of rolling white clouds. Jagged mountain peaks whip past on the left and right. The golden hour sun flares across the lens. The dragon's crimson wings rhythmically beat up and down in the periphery of the frame. 

[AUDIO]
00:00-00:06: Deep, rumbling, reptilian purring from the dragon.
00:06: A massive WHOOSH as they drop.
00:06-00:30: Intense, rushing wind. The heavy, rhythmic THWAP of massive leather wings beating the air.
MUSIC: A soaring, triumphant orchestral track with heavy brass and driving percussion, kicking in at 00:12.
```

### Post Notes
- **What Seedance may struggle with**: Continuous high-speed motion for 24 seconds (Shot 2) can sometimes result in the environment becoming a blurry smear or the engine losing spatial coherence. Using words like "skimming just inches above" and "mountain peaks whip past" forces the AI to maintain relative objects in the foreground.
- **POV Physics**: Ensuring the dragon's neck and wings stay visible in the periphery is crucial to selling the POV.


## Example 3: 30-Second 3D Animated Comedy

### Brief Assessment
- **Genre/Style**: Animated Comedy / Polished 3D, Pixar-style
- **Pacing**: Slow setup, instantaneous escalation, abrupt resolution (5 shots)
- **Key Challenges**: Comedic timing, extreme squash-and-stretch exaggeration, avoiding uncanny valley by using stylized 3D.
- **Audio Strategy**: Ticking clock, cartoon scurry sounds, a crash, innocent meow.

### Generation Config
- **Duration**: 30s
- **Aspect Ratio**: 16:9
- **Style**: Polished 3D animation, stylized, vibrant colors, soft lighting
- **Structure**: 5 shots. Setup -> Beat -> Escalation -> Punchline -> Reaction.

### Cast & Environment
- **[A] Barnaby (Cat)**: Exceptionally fluffy, round, orange tabby cat. Exaggerated, expressive green eyes.
- **[B] The Owner**: Just a pair of human legs wearing fuzzy blue slippers and plaid pajama pants (face never seen).
- **Environment**: A tidy, moonlit suburban living room. A digital alarm clock on a side table.

### Scene Breakdown
- **0-6s**: Peaceful sleeping.
- **6-10s**: The clock changes. Eyes snap open.
- **10-20s**: Utter chaos and destruction (zoomies).
- **20-25s**: The owner arrives.
- **25-30s**: Innocent sleeping again.

### Seedance 2.5 Prompt

```text
CAST & ENVIRONMENT
[A] Barnaby: Exceptionally fluffy, round, orange tabby cat. Exaggerated, expressive green eyes. Stylized 3D character design.
[B] The Owner: Only visible from the knees down. Wearing fuzzy blue slippers and plaid pajama pants.
[Env 1] A tidy, moonlit suburban living room. A plush rug, a modern sofa, and a side table with a glowing red digital alarm clock. Soft, cool blue moonlight.

STYLE & SPECS
Polished 3D animation, Pixar-style, vibrant colors, expressive squash-and-stretch physics. Comedic timing.

SHOT 1 [00:00-00:06]
[Env 1] 50mm MS. [A] Barnaby the fluffy orange cat is curled into a perfect, peaceful ball on the plush rug. He is breathing softly. The living room is quiet.

SHOT 2 [00:06-00:10]
[Env 1] 85mm CU. A glowing red digital alarm clock on the side table flips from "2:59 AM" to "3:00 AM". Match cut to Barnaby's face. His massive green eyes snap wide open. His pupils dilate to the size of saucers.

SHOT 3 [00:10-00:20]
[Env 1] 24mm WS. Pure cartoon chaos. [A] Barnaby engages in intense "zoomies". He ricochets off the modern sofa, scrambles mid-air, drifts across the hardwood floor with his legs spinning uselessly, and knocks a stack of books off a coffee table. Exaggerated, high-speed movement.

SHOT 4 [00:20-00:25]
[Env 1] 50mm Low Angle. The living room door swings open. [B] The Owner's legs step into the room, wearing plaid pajama pants and fuzzy blue slippers. They stop, taking in the mess.

SHOT 5 [00:25-00:30]
[Env 1] 50mm MS. Back on the rug, amidst the scattered books, [A] Barnaby is curled back into a perfect ball, eyes closed, pretending to sleep peacefully. He lets out a single, tiny, innocent meow.

[AUDIO]
00:00-00:06: Gentle snoring, quiet room tone.
00:06: A distinct *click* of the clock. Absolute silence for 2 seconds.
00:10-00:20: Frantic cartoon scuttling, bongo drum fill, sliding tires SFX, objects crashing.
00:20: Door creaking open.
00:25-00:30: Silence. A single, high-pitched, cute "Meow".
```

### Post Notes
- **Comedy Timing**: Seedance handles action well, but comedy requires explicit stage directions. The "Absolute silence for 2 seconds" beat before the chaos is essential.
- **Character constraints**: Keeping the owner as "legs only" simplifies generation and keeps focus on the cat.


## Example 4: 30-Second Urban Action Chase (Photoreal)

### Brief Assessment
- **Genre/Style**: Action / Gritty Photorealism, High Contrast
- **Pacing**: Relentless, kinetic, handheld camera feel (8 shots)
- **Key Challenges**: Tracking 4 distinct characters, complex obstacle navigation (vaulting, sliding), maintaining spatial logic in a chase.
- **Audio Strategy**: Rain, splashing footsteps, heavy breathing, synth-wave tension track.

### Generation Config
- **Duration**: 30s
- **Aspect Ratio**: 16:9
- **Style**: 4K Photoreal, neon-noir, shaky cam, high contrast
- **Structure**: 8 shots. Chase choreography -> Obstacle -> Dead end -> Escape.

### Cast & Environment
- **[A] Maya (Protagonist)**: 20s, athletic, wearing a bright red bomber jacket, black cargo pants. Short dyed-blue hair.
- **[B] Pursuer 1 (Heavy)**: Massive build, bald, wearing a dark grey trench coat.
- **[C] Pursuer 2 (Agile)**: Lean, wearing a white motorcycle helmet with a dark visor.
- **[D] Pursuer 3 (Tech)**: Wearing a glowing neon green mask and a black tactical vest.
- **Environment**: Narrow, rain-slicked alleyways in a cyberpunk-adjacent metropolis. Puddles reflecting neon pink and blue signs. Chainlink fences, dumpsters.

### Scene Breakdown
- **0-5s**: Sprinting through rain.
- **5-12s**: Obstacle vaulting (Maya vs. Pursuers).
- **12-18s**: The dead end.
- **18-25s**: The vertical escape (fire escape).
- **25-30s**: Looking down at the frustrated pursuers.

### Seedance 2.5 Prompt

```text
CAST & ENVIRONMENT
[A] Maya: 20s, athletic female. Wardrobe: Bright red bomber jacket, black cargo pants. Short dyed-blue hair.
[B] Pursuer Heavy: Massive male build, bald. Wardrobe: Dark grey trench coat.
[C] Pursuer Agile: Lean build. Wardrobe: White motorcycle helmet with dark visor, black leather jacket.
[D] Pursuer Tech: Wardrobe: Glowing neon green face mask, black tactical vest.
[Env 1] Narrow, rain-slicked urban alleyway. Trash cans, chainlink fences. Puddles reflecting overhead neon pink and blue signs. Heavy, relentless rain.

STYLE & SPECS
4K Photoreal, action-thriller, high contrast neon-noir lighting. Kinetic handheld camera movement, "shaky cam" feel. Fast pacing.

SHOT 1 [00:00-00:05]
[Env 1] 35mm Tracking Shot. [A] Maya sprints frantically down the rain-slicked alleyway, her red bomber jacket popping against the dark background. The camera runs directly in front of her, looking back at her determined face. 

SHOT 2 [00:05-00:08]
[Env 1] 24mm Low Angle. [A] Maya flawlessly vaults over a chainlink fence, sliding into a puddle on the other side and keeping her momentum.

SHOT 3 [00:08-00:12]
[Env 1] 50mm MS. [B] Pursuer Heavy simply smashes through the chainlink fence. [C] Pursuer Agile leaps over it gracefully right behind him.

SHOT 4 [00:12-00:15]
[Env 1] 85mm Over-the-shoulder. Camera looks past Maya's shoulder. She screeches to a halt. In front of her is a towering, dead-end brick wall.

SHOT 5 [00:15-00:18]
[Env 1] 35mm WS. [B] Pursuer Heavy, [C] Pursuer Agile, and [D] Pursuer Tech slowly step out of the shadows, blocking the only exit. Rain pounds on their shoulders.

SHOT 6 [00:18-00:21]
[Env 1] 50mm MS. [A] Maya looks left, sees a rusted fire escape ladder dangling 10 feet off the ground. She sprints at the wall.

SHOT 7 [00:21-00:25]
[Env 1] 24mm Low Angle Tracking. [A] Maya parkour-steps off a nearby dumpster, launches herself into the air, and grabs the bottom rung of the rusted fire escape ladder. She scrambles upward frantically.

SHOT 8 [00:25-00:30]
[Env 1] 50mm High Angle POV. Looking straight down from the fire escape. [B], [C], and [D] stand in the alleyway below, looking up angrily as the rain washes over them. 

[AUDIO]
SFX: Heavy, pounding rain.
SFX: Rapid, splashing footsteps in puddles.
SFX: Chainlink fence rattling and breaking. Metal clanging.
MUSIC: Driving, high-BPM synth-wave track with a deep, pulsing bassline.
```

### Post Notes
- **Obstacle Choreography**: Action models need precise descriptions of *how* obstacles are cleared. Specifying "parkour-steps off a nearby dumpster" (Shot 7) gives the engine a mechanical logic to follow, preventing floating or teleporting.
- **Pursuer Differentiation**: In a multi-character scene, assigning distinct visual markers (helmet, bald head, glowing mask) is the only way to prevent the AI from merging the characters into a homogeneous blob during fast action.
