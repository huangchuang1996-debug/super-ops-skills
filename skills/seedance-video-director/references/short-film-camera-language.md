# Short Film Camera Language and Cinematography

## Shot Size Reference

Define each shot type with its purpose and when to use:

| Shot Type | Abbreviation | What It Shows | When to Use |
|---|---|---|---|
| Extreme Wide Shot | EWS | Full environment, tiny characters | Establishing scale, landscapes, aftermath |
| Wide Shot | WS | Full characters in environment | Establishing scene, spatial relationships |
| Full Shot | FS | Character head-to-toe | Character introduction, full body action |
| Medium Wide / Cowboy | MWS | Waist-up with environment | Walking, standing confrontations |
| Medium Shot | MS | Chest-up | Dialogue, reactions, mid-action |
| Medium Close-Up | MCU | Shoulders-up | Intimate dialogue, subtle expressions |
| Close-Up | CU | Face fills frame | Emotion, critical reactions, detail |
| Extreme Close-Up | ECU | Single feature (eye, hand, object) | Tension, detail, macro textures |
| Over-the-Shoulder | OTS | Character A seen past Character B | Dialogue, confrontation |
| POV / First-Person | POV | Through character's eyes | Immersion, subjective experience |
| Top-Down / Bird's Eye | TD | Directly overhead | Scale reveal, action geography |
| Low Angle | LA | Camera below subject looking up | Power, scale, intimidation |
| Dutch Angle / Tilted | DA | Camera tilted on roll axis | Unease, chaos, instability |

## Lens Language

| Lens (mm equivalent) | Look | Use For |
|---|---|---|
| 16-24mm | Ultra-wide, environment dominates, barrel distortion | Establishing, immersive POV, action wide shots |
| 24-35mm | Wide, natural perspective, slight exaggeration | Tracking shots, medium-wides, ensemble scenes |
| 35-50mm | Standard, closest to human eye | Medium shots, dialogue, natural framing |
| 50-85mm | Shallow DOF, subject isolated, compressed depth | Close-ups, portraits, romantic moments |
| 85-200mm | Telephoto compression, flat depth, subject stacked against background | Tension, surveillance feel, crowd compression |

Rules:
- When user specifies a lens ("50mm medium shot"), use it exactly
- When not specified, choose based on genre and emotional intent
- Action: wider lenses (24-35mm) for spatial clarity
- Romance: longer lenses (50-85mm) for shallow DOF intimacy
- Horror: alternate between wide (vulnerability) and tight (claustrophobia)

## Camera Movement Types

| Movement | Description | When to Use |
|---|---|---|
| Static / Locked | No movement | Tension, contemplation, comedy timing |
| Handheld | Organic shake, breathing | Urgency, realism, chaos, documentary feel |
| Dolly | Camera moves on track, smooth | Following action, revealing information |
| Tracking / Lateral | Camera moves parallel to subject | Running, walking, chase sequences |
| Push-In | Camera moves toward subject | Increasing tension, revealing detail |
| Pull-Back / Reveal | Camera moves away from subject | Revealing scale, context, aftermath |
| Crane / Jib | Camera rises or descends | Establishing, revealing, ending shots |
| Orbit / Arc | Camera circles around subject | 360° of a moment, confrontation, spectacle |
| Steadicam / Smooth Track | Smooth following through spaces | One-take sequences, following characters |
| Whip Pan | Extremely fast horizontal pan | Energy, time jump, scene transition |
| Tilt | Camera pivots vertically | Revealing height, scale, character entrance |
| Zoom (not dolly) | Focal length change without moving | Emphasis, documentary style, Hitchcock vertigo |

## Camera Movement Rules
- Every camera movement must be MOTIVATED — it follows action, reveals information, or shifts emotional state
- Unmotivated movement (camera moves for no reason) is a failure
- Match movement intensity to scene: slow orbit for contemplation, fast handheld for chaos
- In action: camera moves WITH characters, not independently
- In drama: camera moves to reveal character reaction, not to create drama artificially

## Transition Types

| Transition | Description | When to Use |
|---|---|---|
| Hard Cut | Instant change between shots | Most common. Action, dialogue, scene changes |
| Match Cut | Cut where action/shape/movement continues across shots | Flashbacks, time jumps, thematic links (e.g., hand reaching → hand in memory) |
| Cut to Black | Fade to black, end | Endings, cliffhangers, dramatic pauses |
| Smash Cut | Jarring immediate cut from quiet to loud (or reverse) | Comedy, shock, genre shift |
| Physical Wipe | Object/pillar/shadow passes frame, scene changes behind it | One-take transitions, era shifts |
| Continuous Take | No cuts at all | Art films, biographical journeys, immersive sequences |

Rules:
- Default to hard cuts unless the genre or story demands otherwise
- Match cuts need explicit written connection: "match cut on the hand to..."
- Physical wipes for one-take films: "as the pillar passes, his robes change to..."
- No dissolves, crossfades, or montage effects in the prompt (Seedance doesn't do these well)
- Specify shot count at the top of the prompt when using hard cuts

## Depth of Field
- Shallow DOF: subject sharp, background blurred — for portraits, romance, isolation
- Deep focus: everything sharp — for environment, action geography, spectacle
- Rack focus: shift focus between planes — for revealing information, tension
- Rule: specify DOF when it matters emotionally; default to genre convention

## Film Look References
- "Arri Alexa" = clean, high dynamic range, subtle grain, natural color science
- "35mm anamorphic" = horizontal lens flare, oval bokeh, wide aspect ratio feel
- "IMAX" = extreme resolution, massive scale, deep focus
- "Vintage / film grain" = warm tones, visible grain, soft contrast
- These are STYLE descriptors for Seedance, not literal camera specifications

## Banned Camera Behaviors in Short Films
- Camera floating with no physical motivation
- Impossible camera positions that break immersion (unless genre allows, e.g., fantasy)
- Jump cuts within a single action (unless UGC/comedy style)
- Cinematic moves described with vlog language ("she turns the camera")
- Slow motion without explicit request
- Beauty filters, skin smoothing
