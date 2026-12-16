# Lighting and Color

Load this file when a scene needs a lighting design, a time-of-day decision, a palette or color script, grading direction, or when generated shots disagree about where the light is coming from.

Framing, lens, angle and move belong to [cinematic-language.md](cinematic-language.md). Exact word choices and their 中文 equivalents belong to [prompt-lexicon.md](prompt-lexicon.md). This file owns the reasoning: which light, why, and how to keep it.

## The core rule: name the source, not the mood

Mood words are the model's problem to interpret. Source words are physics the model has seen a million examples of. A named source implies direction, quality, color, falloff and era in four words; "moody" implies nothing and gets you the training-set average, resolving differently every generation.

Example: not "dramatic moody lighting, a man at a desk at night", but "single green-shaded desk lamp camera-left at head height, hard, shadow side about two stops under, tungsten warm, room falls to black within a metre, no other light source" — a form that also survives repetition across the scene's next eleven prompts.

## Setup vocabulary

| Role | What it does | Drop it and you get |
|---|---|---|
| Key | Sets direction, ratio and the shape of the face. The only light that must be motivated | No scene. Ambient only; subject flattens into the background |
| Fill | Controls the ratio, i.e. how much detail lives in the shadow | Ratio jumps to the practical maximum. Shadow side goes black. Reads noir whether or not you wanted noir |
| Back / rim | Separates subject from background; edge on hair and shoulder | Subject merges into a dark background. Models rarely add this unprompted — the single most common cause of "muddy" AI frames |
| Kicker (three-quarter back, opposite the key, hard) | Sculpted edge along jaw and cheek on the shadow side | Shadow side reads soft and unformed; face loses structure |
| Eye light | Small source near the lens axis; puts a catchlight in the eye | Dead eyes. The most common reason an AI face reads lifeless even when everything else is right |
| Background / separation | Sets background value relative to subject | Background sits at the same value as the subject; the frame reads flat and depthless |

Approaches, in order of usefulness for AI: **single-source naturalism** (one motivated source plus bounce, rest falloff — best default, one direction for continuity to hold); **available light** (what the location gives, control exposure and actor position — documentary/handheld/realism, hardest in AI because the model reinvents the whole environment every clip); **three-point** (key+fill+back, a teaching diagram not a location plan — interview/product/identical faces, slightly artificial, name the back light in every prompt or it is dropped).

## Lighting ratios

Ratios are lit side : shadow side on the subject's face — the same convention as the `lighting.key_ratio` field in the director style modules. Some departments quote key : fill instead, which gives a smaller number for the same face: a 4:1 lit-to-shadow face is 3:1 key-to-fill. The number alone is ambiguous, so always write the ratio in words as well.

| Ratio | Stops | Emotional read | Home genre | Say it in words |
|---|---|---|---|---|
| 1:1 | 0 | Nothing hidden; also nothing interior. Exposure without revelation | Comedy, sitcom, news, corporate, clinical horror | "Even light on both sides of the face, no shadow side" |
| 2:1 | 1 | Ordinary, warm, unremarkable. The everyday setting | Daytime drama, romance, most TV | "Shadow side one stop under; the shadow reads as tone, not darkness" |
| 4:1 | 2 | The character has an interior you are not being shown all of | Feature drama, thriller, period | "Shadow side clearly darker but still holds detail" |
| 8:1 | 3 | The character is withholding something | Noir, horror, interrogation, crime | "Shadow side nearly black, only the edge of the cheek catches light" |
| 16:1 | 4 | The character is barely present; the frame is a shape, not a person | Expressionist, horror climax, myth | "Only a sliver of the face is lit; everything else falls to black" |

Ratio is a continuous dial and the interesting work is moving it inside a scene: open at 2:1 and close at 8:1 as one character stops telling the truth. Generators drift back toward a mild 2:1 as the shot tightens and the source leaves frame, so restate the ratio in words on every close-up.

## Key direction

State per-shot direction relative to camera, never relative to the room — the model has no model of the room. (The scene invariant pasted into every prompt is world-space instead; see continuity below.) The same rule governs faces: write "the camera-left cheek", never "his left cheek". For a subject facing camera, anatomical left is screen right, and generators split on which you meant — naming the camera side removes a coin flip that costs a re-roll.

| Direction | What it does to a face | What it does to a lie |
|---|---|---|
| Frontal (on axis) | Erases texture, age, and modeling. Open, flat, unguarded | Undetectable. No shadow for the audience to project doubt into. Use when you want the audience deceived alongside the scene partner |
| 45° three-quarter front | Nose shadow, both eyes lit, a lit triangle on the shadow cheek. The narrative default | Legible. Enough shadow to suggest reserve, enough light to read intent |
| 90° side | Splits the face into a lit half and a dark half; one eye lit | Divided. A decision not yet made, or a person being two things |
| Three-quarter back | Face mostly in shadow with a rim on the far cheek and hair | Withheld. The audience knows something is being kept and cannot see what |
| Full back (silhouette) | Identity removed, shape retained | Irrelevant — no longer a person, an arrival or a threat |
| Top | Eye sockets go to pits, cheekbones catch, mouth in shadow | Judged. Institutional, hollowed, no interiority granted |
| Under | Inverts the shadow pattern of every face the audience has ever seen | Wrong on sight |

Under-lighting flips every shadow a lifetime of above-light (sun, sky, ceiling, streetlight) taught; the audience reads *wrong* before they can say why — campfire-ghost-story, monster, dashboard, phone-screen light. One note; once per project, on the beat that earns it.

## Quality and falloff

Hard versus soft is the apparent size of the source seen from the subject, not a fixture type. The sun is enormous and casts hard shadows because from here it is half a degree wide. A one-metre frame at half a metre is soft; the same frame at ten metres is hard. Working rule: apparent source width comparable to or larger than the subject reads soft; much smaller reads hard.

- To get hard, describe the shadow rather than the light: "single small source", "a sharp shadow line across the wall behind him", "direct unfiltered sun", "bare bulb", "hard-edged shadow of the window frame on the floor". Models render shadows more reliably than the abstract phrase "hard light".
- To get soft, remove the shadow: "overcast", "north-facing window", "light bounced off a white wall", "shadow edges indistinct", "no visible shadow line".

Falloff follows inverse-square for point-like sources; distance *ratios* matter, not absolute distance (candle face 0.5m→1m loses two stops; window 5m→6m about half a stop; very large sources fall off far more slowly at close range). Near a small source, movement is exposure — a character can hide one step back, background stays black. Far from the source or under a large one, movement changes nothing and there is no refuge. Choose by whether the scene should offer somewhere to hide, and say so: "one candle on the table; her face is bright and the wall two metres behind her is black" gives steep falloff; "candlelit room" gives an evenly amber room with none.

## Two faces in one frame

A two-hander is one lighting design, not two: one key direction in the room, true for both faces; what differs per face is the ratio. Give each actor an independently placed key and you get two people standing in different weather, and no reverse will reconcile them.

Matched ratios say equals; a two-stop spread says one is being read and the other is doing the reading. When the balance shifts mid-scene, move the spread, never the direction.

| Setup | Geometry (world space) | Per-face ratio | What it says | Will a model hold it |
|---|---|---|---|---|
| Cross-key | Two sources upstage of the line between them, one past each shoulder; each is a three-quarter front key on the far face and a kicker on the near one | Matched, usually about 3:1 on both | Equal standing; negotiation, interview, argument nobody is winning yet | Only from a keyframe. Text alone collapses it into one frontal source and flattens both faces |
| One shared key off the end of the line | A single source beyond one of them — window at her back, doorway past his shoulder | Fixed asymmetry: facing the source near-frontal about 2:1; back to it rimmed, about 6:1 on the camera side | Status, and it does not swap on the cut, so it reads as a fact about them | Medium. Name which body the source sits behind; drifts on tighter singles |
| Source between them | A practical on the axis — candle, table lamp, fire, laptop | Both keyed from inside the frame, shadow sides falling outward | Conspiracy, intimacy, a shared secret; the light belongs to the pair | High. The visible practical anchors the model. The most reliable two-hander light in AI |
| Split pool | One body inside a pooled source, the other at its edge or outside it | 2:1 against 8:1 or steeper | One available, one withholding; the frame has picked a side | Medium-high, if the boundary sits on a visible surface — the edge of light on table or floor between them |

On the reverse, nothing in the room changes and every camera-relative word does: a key that reads camera-left on her single reads camera-right on his. Write the invariant world-space and derive the phrasing per shot. Then check one thing on every reverse — whichever face was darker must still be darker. The ratio spread is the identity of the setup; if it swaps, the audience reads a scene change nobody wrote.

Generators light the frame, not the faces; their default two-shot is one soft frontal source, both faces mild 2:1. Text alone survives: a named visible practical, and big graphic contrast (pool vs outside, lit partner vs silhouette). Bake into the keyframe: cross-key, matched ratios, rim separating far face from dark background. Generate the two-shot first, approve it, derive both singles from that file — see [image-model-adapters.md](image-model-adapters.md). Worked split-pool kitchen: worked-examples detail file.

## Motivation, time of day, and contrast

Every practical locks an era — a production-design decision disguised as lighting (sodium: roughly 1960–2015, most Western cities). Visible in frame, it anchors the model; off-screen, name it plus one visible consequence. Full catalogue and time-of-day table: practicals-and-time detail file. Carry two traps: avoid "magic hour" (trade uses it for both blue and golden hour); call moonlight a convention ("cool blue-grey") or get daylight with a blue grade.

Contrast schemes — high-key (1:1–2:1, bright background; comedy/romance/corporate/clinical horror, break the advertising read with one dark object), low-key (8:1+, most of frame below middle grey; noir/thriller/secrecy, cure "generic moody" with one specific practical), chiaroscuro (high ratio, hard pool, shadows hold detail; period/moral weight, keep source modern or industrial to avoid baroque candle pastiche), flat/uniform (even ambient, no modeling; bureaucracy/surveillance/deadpan, reads accidental unless the space is designed to be looked at), silhouette (subject 4+ stops under bright background; arrival/anonymity/myth, ugly background not sunset, specify by stop difference and background material not the word "silhouette"), notan (two-value, midtones removed; animation/graphic thriller/titles, anchor with real material and grain or it collapses to vector art). Worked non-sunset silhouette: worked-examples detail file.

## Color

Palette systems (monochrome, analogous, complementary, split-complementary, triadic), five-beat color script, naming table, grading language: color-and-grading detail file. Reasoning to carry:

Teal-and-orange (warm side exactly skin, cool side exactly everything else) can be applied to any footage without a design decision, and destroys color as an information channel — color can no longer say where they are or how the character is doing. Alternatives keeping warm/cool separation: amber against deep green; warm-neutral skin against desaturated blue-grey (pull saturation out of the cool side, leave headroom for a saturated event later); magenta against cyan; monochrome plus one reserved accent hue belonging to a story object.

A color script moves the palette with the emotional arc instead of applying one look to everything. Two techniques make scripts survive AI generation:

- **Color as character state.** Assign each principal one hue and one material (rust-red wool, bottle-green enamel) and track both in the [continuity bible](continuity-bible.md). When the character changes, change what surrounds their hue — do not change the hue itself, because in image and video models a costume color change reads as an identity change and breaks face consistency with it.
- **Saturation strategy.** Pick one and hold it: global desaturation with a single saturated object per frame; saturation tracking emotional temperature scene by scene; or saturation as a period marker (older stock reads lower-saturation in the cools, higher in the warms). Mixing two looks like a grading accident.

Do not use hex, and do not use bare adjectives like "warm" or "cool" alone. Use light-source names and material names — sodium-vapour amber, tungsten warm, overcast blue-grey, phone-screen blue-white — which the model has seen in labeled photographs and which do not drift the way "moody blue" does. Full phrase table: detail file.

Grading: lift/gamma/gain are shadows/midtones/highlights (black point / middle / white point). Lifted milky blacks read photochemical/aged/nostalgic and cut perceived contrast — pair with a strong ratio. Crushed blacks read contemporary/hard and cost shadow detail, often the point. Rolled-off highlights read photographic; hard clipping reads video. Split tone standard warm highlights/cool shadows; reverse it to read as unwell.

Use at most two grading descriptors. Three or more get averaged into an undefined haze — "filter collapse", every shot the same beige soup. Grading words also compete with lighting words for the model's attention: if the shot's key decision is light direction, drop grading words from that prompt and put them in the scene-level style line. Never ship "low-contrast flat log look" in a final-render prompt; generators read it as a washed-out finished image, not a starting point for a later grade. Descriptor list (grain, halation, bleach-bypass, cross-process, etc. — verify against your own tool) is in the detail file.

## Lighting continuity for AI video

Lighting is lost between shots far more often than inside them. Symptom-first repairs live in [failure-modes.md](failure-modes.md); the preventive discipline is here.

Write one lighting invariant clause per scene and paste it verbatim into every prompt in that scene. Do not paraphrase between shots — paraphrase is how the key drifts. The clause is anchored in world space: the source, where it sits in the room, its height, quality, color and ratio — every field true of every camera position in the scene, which is what makes it pasteable unedited. The one field you may deliberately move is the stop difference, and only on shots where the ratio change is itself the beat; source, place, height, quality and color stay word for word.

Camera-relative landing is not in the clause. Derive it per shot from the world anchor, record it in the `Light dir` column of [shot-plan-template.md](../assets/shot-plan-template.md), add one extra sentence — "camera-left" is true of one setup and false of its reverse, and freezing it into the pasted string flips every reverse.

```text
Lighting: [source] [where it sits in the room] at [height], [hard|soft],
shadow side about [N] stops under, [color phrase], background [level].
This shot: key [direction relative to this camera], [one visible consequence in frame].
```

```text
Lighting: single green-shaded desk lamp on the far corner of the desk at head height, hard,
shadow side about two stops under, tungsten warm, background falling to black.
This shot: key from camera-left; the nose shadow falls across his camera-right cheek.
```

Reverses are then a one-line edit: clause unchanged, per-shot line rewritten (camera-relative direction inverts around the axis). Store the world fact once in the continuity bible ("lamp on the north wall, above head height") and derive each phrase; backwards, angles will not intercut — see axis/screen-direction in [cinematic-language.md](cinematic-language.md).

Shot size is the other silent breaker: wides show source and falloff, so the model gets it free; close-ups lose the source and revert to soft frontal 2:1, no rim. Name the off-screen source plus one visible consequence — "lamp out of frame camera-left; nose shadow across his camera-right cheek, that side nearly black." The consequence is drawable; the source alone is ignorable.

When a shot's key has flipped, in order of cost:

1. Restate direction with a visible consequence — which cheek is lit (camera-left or camera-right, never anatomically), which way the nose shadow falls, which wall carries the shadow. Re-roll. Cheapest and usually sufficient.
2. Mirror the source image (image-to-video only). Instant, but check text, signage, hair partings, scars, watches, wedding rings, and which hand the character uses. Any of those makes the mirror unusable.
3. Fix the light in the keyframe rather than the motion prompt, then feed it to the first-frame slot where the tool exposes one. The motion prompt inherits the light instead of arguing with it.
4. Accept the flip and flip the whole scene. Only viable early, and only after re-checking screen direction across every shot.

Flicker deserves its own rule. "Flicker", "flashing", "pulsing" typically produce whole-frame exposure pumping rather than a local source flicker. Localize it: "the candle flame wavers and the light on the wall behind her moves slightly; overall exposure stays constant."

Doorway control scene (shared with director modules and [genre-playbooks.md](genre-playbooks.md)) and before/after pairs: worked-examples detail file.

## Detail Files

- [lighting-practicals-and-time.md](lighting-practicals-and-time.md) — practicals catalogue (color, quality, falloff, era, prompt phrasing for each source) and time-of-day table (direction, quality, color, contrast, duration, register, AI note). Open with `muse.read` on `~/workspace/custom-skills/cinematic-director/references/lighting-practicals-and-time.md` when choosing a practical, locking an era, or deciding a time window.
- [lighting-color-and-grading.md](lighting-color-and-grading.md) — palette systems, teal-and-orange trap and alternatives, five-beat color script, naming-color phrase table, grading language and descriptors. Open with `muse.read` on `~/workspace/custom-skills/cinematic-director/references/lighting-color-and-grading.md` when building a palette/color script, choosing a color phrase, or writing grading direction.
- [lighting-worked-examples.md](lighting-worked-examples.md) — worked split-pool two-hander, non-sunset silhouette, doorway scene end to end, before/after prompt pairs. Open with `muse.read` on `~/workspace/custom-skills/cinematic-director/references/lighting-worked-examples.md` when a concrete example is needed rather than the rule.
