# Vlog Camera Realism and POV

This document defines the strict rules for simulating authentic smartphone camera behavior and POV styles in Seedance 2.5 vlog generations. You must adhere to these physical constraints to prevent the output from looking like a high-budget commercial.

## Camera Persona Types

Every vlog MUST have exactly one primary camera persona defined at the start.

1. **Selfie / Arm's-Length**
   - **Action**: Creator holds phone facing self, one arm extended.
   - **Framing**: Face fills 40-60% of frame, background visible behind.
   - **Physics**: Slight arm fatigue shake; perspective shifts slightly as arm moves.
   - **Use Case**: Solo vlogs (travel, food, updates).

2. **Boyfriend / Companion POV**
   - **Action**: Another person holds the camera following the subject.
   - **Framing**: Camera at chest-to-eye height, 1-3 meters behind or beside the subject.
   - **Physics**: Walking motion shake. Subject sometimes looks back or interacts with the lens.
   - **Use Case**: Travel/lifestyle vlogs.

3. **Surface / Passive**
   - **Action**: Phone placed on a counter, table, or propped against an object.
   - **Framing**: Static angle with slight imperfections. Define exact placement (e.g., "counter left", "table center").
   - **Physics**: Static, with occasional slight wobble if the surface is bumped. Subject moves in and out of frame.
   - **Use Case**: Home/cooking vlogs, get-ready-with-me (GRWM).

4. **POV / First-Person**
   - **Action**: Camera represents the creator's own eyes.
   - **Framing**: Shows hands, objects, and environment. No face visible.
   - **Physics**: Head-turn mechanics, tracking hands.
   - **Use Case**: B-roll, product unboxing, transition moments.

## Camera Persona Rules

- **DO** lock ONE primary persona per vlog.
- **DO** restrict secondary personas to a maximum of 20% of the total duration.
- **DO** explicitly write the camera turn moment for selfie ↔ rear camera switches, including mandatory exposure adjustment.
- **DO** treat the Boyfriend POV operator as a character — they can laugh (camera shake), react, or accidentally bump the camera.
- **DO** define exact physical placement for Surface shots and explicitly state what is in frame.

## Smartphone Realism Signals (MANDATORY)

Every vlog prompt MUST include at least 5 of the following realism signals:

1. **Autofocus hunting**: Focus visibly shifts between foreground and subject, especially during close-ups or entering new spaces.
2. **Exposure adjustment**: Visible brightness change/stepping when moving between indoor/outdoor, or shadow/sunlight.
3. **Handheld shake**: Subtle, continuous micro-shake from hand/arm. NOT stabilized gimbal.
4. **Motion blur**: Appears heavily during quick pans, walking, or turning.
5. **Imperfect framing**: Subject not perfectly centered, headroom varies, occasional partial face crop.
6. **Compression artifacts**: Subtle digital noise in low light, slight color banding in flat gradients.
7. **Stabilization artifacts**: Slight digital wobble correction typical of phone OIS (Optical Image Stabilization); it should not look perfectly smooth.
8. **Depth of field**: Shallow DOF only in close-ups (simulating smartphone portrait mode); deep DOF in wide shots.
9. **Lens flare**: Occasional digital smudging or flare when facing light sources.
10. **Rolling shutter**: Subtle jello effect during fast horizontal pans.

## Banned Camera Behaviors

To maintain the UGC aesthetic, the following are strictly prohibited:

- **DO NOT** use drone shots or aerial angles.
- **DO NOT** use dolly/tracking shots on rails.
- **DO NOT** use gimbal-perfect stabilization.
- **DO NOT** use slow motion (unless explicitly requested by the user).
- **DO NOT** use cinematic rack focus (use abrupt autofocus hunting instead).
- **DO NOT** use studio lighting setups (no softboxes, rim lights, or perfect three-point lighting).
- **DO NOT** use beauty/skin-smoothing filters.
- **DO NOT** use perfect symmetrical framing.
- **DO NOT** use dramatic angle changes (e.g., dutch angles, extreme low/high angles).

## Camera Transitions

Write transitions as physical, in-world events rather than post-production effects.

- **Selfie to rear switch**: Write "she turns the camera" followed by an exposure shift.
- **Entering buildings**: Write "exposure adjusts from bright exterior to warm interior."
- **Exiting buildings**: Write "exposure adjusts from warm interior to blown-out bright exterior."
- **Close-up to wide**: Write "abrupt autofocus shift," do not use cinematic zoom.
- **Scene cuts in UGC**: Use hard jump cuts. No dissolves, no wipes, no crossfades.

## Low-Light Rules

When generating scenes in low light (evening, dark rooms, night streets):

- **DO** increase digital noise/grain significantly.
- **DO** specify slower, less accurate autofocus.
- **DO** ensure warm artificial light dominates the scene.
- **DO** enforce slightly lower detail and crushed shadows.
- **DO** allow the phone screen to illuminate the subject's face slightly.

## Failure Modes and Prevention

- **Failure**: Video looks too perfect/cinematic.
  - **Prevention**: Inject at least 3 Smartphone Realism Signals per prompt. Ensure framing is explicitly described as imperfect.
- **Failure**: Inconsistent perspective.
  - **Prevention**: Stick to one primary Camera Persona for 80% of the video. Do not float the camera.
- **Failure**: Unnatural lighting.
  - **Prevention**: Remove any mention of "softbox", "key light", or "studio lighting". Rely exclusively on natural light, room lights, or street lamps.
