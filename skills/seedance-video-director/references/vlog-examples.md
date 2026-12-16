# Vlog Output Examples

This document provides complete, ready-to-use example outputs for the Vlog/UGC branch of the TVC Director skill. It demonstrates the expected formatting, tone, and prompt density for various vlog styles.

## Example 1: 30-Second Tokyo Food Vlog (Solo Selfie)

### Brief Judgment
*   **What we know**: The user wants a 30-second solo selfie vlog of a woman exploring Tokyo evening streets, discovering a dessert café, and tasting food.
*   **Assumptions**: The style should be casual, hand-held, with natural ambient sound and direct-to-camera dialogue. No high-end cinematic lighting; it should feel like a smartphone capture.

### Generation Config
*   **Duration**: 30 seconds
*   **Format**: Direct generation (no separate voiceover track needed; dialogue and ambient audio are generated in-scene).
*   **Audio**: Natural street ambience, café sounds, direct-to-camera speech.

### Character Description
A 25-year-old Asian woman, casual streetwear (oversized vintage jacket, white tee), natural makeup, hair slightly messy from the wind. Expressive and energetic.

### Vlog Concept
A spontaneous evening street walk in Tokyo that turns into a joyful dessert discovery, capturing the authentic excitement of a food adventure.

### Scene-By-Scene Breakdown
*   **0:00-0:05**: Walking down a neon-lit Tokyo street, talking to the camera (selfie view).
*   **0:05-0:10**: Stopping excitedly in front of a small, cozy dessert café window.
*   **0:10-0:15**: Point-of-view (POV) shot of ordering at the counter, showing the menu.
*   **0:15-0:20**: Extreme close-up of a vibrant matcha parfait being served.
*   **0:20-0:25**: Selfie view taking the first bite, eyes widening in reaction.
*   **0:25-0:30**: Walking away from the café, waving goodbye to the camera.

### Complete Seedance 2.5 Prompt
```text
Create a 30-second continuous solo selfie vlog in a realistic, hand-held smartphone style. The video follows a 25-year-old Asian woman with natural makeup, wearing an oversized vintage jacket and white tee, exploring Tokyo at night. 
The camera is held at arm's length (selfie perspective), displaying slight natural camera shake, occasional autofocus hunting, and minor exposure shifts characteristic of smartphone recording.
Scene 1 (0-5s): The woman walks down a busy, neon-lit Tokyo alleyway. She talks animatedly directly into the lens. Audio: bustling street ambience, faint traffic, clear but unpolished vocal audio.
Scene 2 (5-10s): She suddenly stops, her face lighting up as she points the camera toward a warmly lit, cozy dessert café window displaying intricate pastries. The camera pans quickly to follow her gaze.
Scene 3 (10-15s): The angle shifts to a first-person POV shot as she stands at the wooden counter, pointing at a menu item. Ambient audio shifts to quiet café murmurs and clinking cups.
Scene 4 (15-20s): An extreme close-up, slightly shaky shot of a tall, vibrant matcha parfait being placed on the table by a server. Focus pulls from the background to the dessert.
Scene 5 (20-25s): Cut back to the selfie perspective. She takes a bite of the parfait, her eyes widening in delight, and she nods enthusiastically while chewing.
Scene 6 (25-30s): She is back on the street, walking away from the café. She gives a bright smile, waves goodbye to the camera, and reaches forward to cut the recording.
The lighting is entirely practical and available light, featuring deep shadows and bright neon reflections. Do not use cinematic lighting or beauty filters. Keep the pacing natural and the audio deeply integrated with the environment.
```

### Post Notes
*   **Potential issues**: Seedance may try to "beautify" the lighting or smooth out the camera shake. The prompt specifically counters this by demanding autofocus hunting and smartphone characteristics.
*   **Audio note**: Ensure the transition from street noise to café ambience feels abrupt, like a real vlog cut.

## Example 2: 15-Second UGC Burger Review (Selfie + Jump Cuts)

### Brief Judgment
*   **What we know**: Fast-paced 15-second product review of a burger. TikTok/Reels style.
*   **Assumptions**: High energy, rapid jump cuts (1.5-2 seconds each), close-ups of the product, and a strong reaction.

### Generation Config
*   **Duration**: 15 seconds
*   **Format**: Direct generation (fast cuts, high-energy pacing).
*   **Audio**: Punchy dialogue cuts, exaggerated eating sounds, no background music.

### Character Description
A 20-something male creator, wearing a simple black hoodie, sitting in a bright kitchen. 
*(Note: Maintain consistent facial features across all jump cuts if a reference image is used).*

### Vlog Concept
A hyper-energetic, rapid-fire taste test of a massive burger, designed for maximum viewer retention on short-form platforms.

### Scene-By-Scene Breakdown
*   **0:00-0:02**: Hook: Holding up a branded burger box, speaking excitedly.
*   **0:02-0:04**: Jump cut: Ripping the box open.
*   **0:04-0:06**: Extreme close-up of the burger being squeezed, juices flowing.
*   **0:06-0:09**: Jump cut: Taking a massive bite.
*   **0:09-0:12**: Jump cut: Chewing with an exaggerated nod of approval.
*   **0:12-0:15**: Pointing at the camera, giving a thumbs up.

### Complete Seedance 2.5 Prompt
```text
Create a hyper-fast 15-second UGC-style product review vlog featuring rapid jump cuts. The video features a 20-something male creator wearing a black hoodie in a brightly lit, normal home kitchen. The camera is stationary, likely resting on a table or tripod, with a slightly wide-angle smartphone lens distortion.
Scene 1 (0-2s): The creator forcefully holds up a generic cardboard burger box to the camera, speaking with high energy. 
Scene 2 (2-4s): Hard jump cut. He aggressively rips the box open to reveal a massive, messy double cheeseburger.
Scene 3 (4-6s): Hard jump cut to an extreme macro close-up of the burger. Two hands squeeze the bun, causing melted cheese and juices to drip down. Focus is razor-sharp on the texture of the meat.
Scene 4 (6-9s): Hard jump cut back to the creator taking a massive, messy bite of the burger. 
Scene 5 (9-12s): Hard jump cut. He is chewing rapidly, eyes closed in exaggerated satisfaction, nodding his head vigorously.
Scene 6 (12-15s): Hard jump cut. He points directly at the camera lens with one hand while giving a strong thumbs-up with the other.
The editing must feel like a native TikTok or Reels video, with zero transitions between cuts. Lighting is bright, flat, overhead kitchen light. Audio consists of punchy, clipped dialogue fragments and pronounced, ASMR-like rustling and eating sounds.
```

### Post Notes
*   **Potential issues**: Seedance might add smooth transitions between cuts. The prompt emphasizes "hard jump cut" repeatedly to enforce the UGC aesthetic.
*   **Consistency**: Watch for the burger changing size or shape between the macro shot and the eating shot.

## Example 3: 30-Second Boyfriend Travel Vlog (Companion POV)

### Brief Judgment
*   **What we know**: 30-second travel montage from the perspective of a boyfriend following his girlfriend.
*   **Assumptions**: Intimate, handheld, continuous flow feeling (even with cuts), focusing on the subject interacting with the camera operator.

### Generation Config
*   **Duration**: 30 seconds
*   **Format**: Direct generation.
*   **Audio**: Natural environmental sounds, off-camera male voice, on-camera female voice laughing/responding.

### Character Description
A young woman in her late 20s, wearing comfortable travel clothes (sundress, sneakers, crossbody bag), hair blowing in the breeze. She looks back at the camera frequently.

### Vlog Concept
A romantic, documentary-style travel diary capturing authentic, unposed moments of a couple exploring a city, filmed entirely from the companion's perspective.

### Scene-By-Scene Breakdown
*   **0:00-0:05**: Morning: Walking out of a hotel room, she looks back and smiles.
*   **0:05-0:12**: Midday: Walking through crowded streets, holding hands with the camera operator.
*   **0:12-0:18**: Afternoon: Sitting at an outdoor café, she laughs at something said off-camera.
*   **0:18-0:24**: Late afternoon: Running ahead on a scenic path, gesturing to follow.
*   **0:24-0:30**: Evening: Sitting together on a train, resting her head near the camera.

### Complete Seedance 2.5 Prompt
```text
Create a 30-second intimate travel vlog shot entirely from a "companion POV" (first-person perspective of a boyfriend holding a camera). The subject is a woman in her late 20s wearing a light sundress, white sneakers, and a crossbody bag. The camera movement is distinctly handheld, swaying naturally with walking motion, capturing imperfect framing and spontaneous moments.
Scene 1 (0-5s): Morning. The woman walks out of a bright hotel room into a hallway. She glances over shoulder directly at the camera, smiles softly, and continues walking. Audio: quiet footsteps, off-camera male chuckle.
Scene 2 (5-12s): Midday. A bustling European city street. The camera is held low. We see the camera operator's arm extending into the frame, holding the woman's hand as she leads the way through a crowd. She occasionally turns her head back to check on the camera. Audio: lively street chatter, distant church bells.
Scene 3 (12-18s): Afternoon. She is sitting across a small table at an outdoor café, drinking a cappuccino. She throws her head back in genuine, unposed laughter, reacting to an unheard joke from behind the camera. 
Scene 4 (18-24s): Late afternoon. She jogs a few steps ahead on a dirt path overlooking the ocean. The camera shakes as the operator jogs to catch up. She turns, walking backward, and waves her hand excitedly urging the camera forward.
Scene 5 (24-30s): Evening. The interior of a moving train. The camera is held very close as she leans her head affectionately toward the lens, looking sleepy but happy as city lights blur past the window in the background. Audio: rhythmic train clattering.
The style must completely avoid commercial polish. Use natural, available light exclusively, allowing for mild underexposure or blown-out skies typical of amateur travel footage. The connection between the subject and the unseen camera operator must feel genuine and unbroken.
```

### Post Notes
*   **Potential issues**: Keeping the "companion POV" consistent. Sometimes AI attempts to show the camera operator or switch to a third-person view. The prompt strictly enforces "first-person perspective".
*   **Actionability**: The physical interaction (holding hands, looking at lens) helps anchor the POV perspective.
