# Genre Playbooks — Narrative Genres

Full twelve-field playbooks for horror, psychological thriller, crime and noir, drama, romance, comedy, and action. Open from [genre-playbooks.md](genre-playbooks.md), which owns precedence, the field key, and the cross-genre table; read only the one genre named, then stop.

## Horror

- Engine: withheld information plus a violated safe space. Scenes come from the gap between what the frame knows and what the character knows.
- Contract: you will be made to wait, and the wait will be paid at least once early. Pay it, or the audience stops waiting.
- Camera: locked wide with a load-bearing area of dead space kept deliberately empty. Lens bias 24–35mm — you need depth that can hide things behind the actor. 85mm+ compresses that depth away.
- Move: none, then one slow push（推镜）that tightens the frame 15–25% over 6–10 s — which makes it one of the long shots in the build, not an average one — or an unmotivated pan that reveals.
- Light: single-source low-key, key ratio 8:1 to 16:1, motivated by a visible practical (lamp, TV, phone, moon through blinds). Subject 2 stops above background; steep falloff is the whole effect.
- Palette: desaturated blue-green base, one warm practical, blood or rust as the only saturated accent.
- ASL: 3–8 s in the build, 0.5–1.5 s in the burst. Pacing signature: long, long, longer, then divide shot length by about five on the strike (6 s becomes 1.2 s).
- Sound: sound leads picture. Low bed at 30–60 Hz, room tone that stops just before the reveal. Silence is the loudest cue you have. If the deliverable will be watched on phone or laptop speakers, carry the same cue an octave up (60–120 Hz) as well, or the dread is inaudible on the device most people use.
- Blocking: keep the actor off-center, near an exit that is blocked, with their back to open space.
- Amateur mistake: showing the threat in the first minute, and scoring the scare instead of scoring the dread.
- AI risk: models resolve ambiguity — they fill dark regions with detail and put the thing in frame uninvited. Mitigation: describe the empty part of the frame explicitly ("the hallway behind her is empty and unlit"), negative-prompt the creature out of every build shot, and generate the dark plate and the reveal as separate clips.
- Seed: `Locked wide, 28mm, eye level, kitchen at night. A woman washes dishes with her back to an unlit hallway occupying the right third of frame, which stays empty. Only the range-hood light is on. She stops and holds still. No camera move. End on her head starting to turn.`

## Psychological thriller

- Engine: an unreliable interior. Scenes come from the mismatch between a character's account and the evidence visible in frame.
- Contract: you will be given enough to suspect and never enough to be sure, until one late confirmation.
- Camera: eye level, slightly tight, subject just off geometric center; repeat framings exactly so any change registers. Lens bias 40–75mm, one fixed focal per recurring location so a change of distance reads as a change of state.
- Move: drift, not moves — 5–10% of frame over the whole shot. The audience should not be able to name what moved.
- Light: soft key at 3:1 with one hard practical inside the frame; keep faces half-lit at decision points.
- Palette: near-monochrome and narrow, with one recurring object color that carries meaning.
- ASL: 5–12 s. Pacing signature: even and slightly too long. The discomfort is that nothing cuts away.
- Sound: dialogue dry and close; ambience thinner than the location deserves, so the audience feels the missing sound without locating it.
- Blocking: reflections, glass, doorways; two characters in one frame at unequal depths (one at 1.2 m, one at 4 m).
- Amateur mistake: staging paranoia with Dutch angles and stingers. Paranoia reads as repetition and asymmetry, not tilt.
- AI risk: a 5% drift sits below the effective motion floor of many current tools — "very slow push" comes back either static or as a snap. Mitigation: state displacement in executable terms ("dolly forward about half a meter across the shot"), and if the tool exposes a numeric motion-strength control, use its lowest non-zero setting; otherwise generate a static plate and add the move in post.
- Seed: `40mm, eye level, dolly forward roughly half a meter across the shot. A man re-reads a note at a kitchen table while his reflection sits in the dark window behind him. Desk lamp camera-left, face half in shadow. End with him setting the note face-down.`

## Crime and noir

- Engine: a transaction that goes wrong. Every scene is somebody trying to get paid, get told, or get out.
- Contract: the world is corrupt and competence is the only virtue; you will be shown the procedure in detail.
- Camera: observer positions — across the room, through a doorway, from inside a car. Lens bias 35mm for the room, 100mm+ for surveillance; the focal states whether you are present or watching.
- Move: motivated dolly with a walking character, then a hard stop. No float, no drift.
- Light: hard sidelight at 8:1, one hard source plus a legible shadow shape (blinds, signage, streetlight). Blacks go true black.
- Palette: sodium amber against blue-green night; skin allowed to run warm.
- ASL: 4–9 s on dialogue, 2–4 s on procedure. Pacing signature: dialogue in twos, action in threes.
- Sound: a city bed that never fully stops; music sparse and instrument-specific (upright bass, one horn); gunshots short and dry, no tail.
- Blocking: power by height and door control — who stands, who sits, who is between the other and the exit.
- Amateur mistake: rain, neon, and a trench coat standing in for a plot with money in it. Second offense: voice-over narrating what the picture already said.
- AI risk: hard venetian-blind shadows render as mush, and neon signage generates garbled text. Mitigation: put the shadow source off-frame and describe the shadow shape as geometry ("horizontal bars of shadow across his chest, about 8 cm apart"); keep all signage out of focus or out of frame.
- Seed: `35mm, waist level, framed through an open doorway from the next room. Two men count money at a table under one hanging bulb; the doorframe cuts the foreground to black. Camera holds and does not enter. End when one man stops counting and looks up at the door.`

## Drama

- Engine: an unresolvable want between two people who both have a case.
- Contract: nothing will be explained to you; you will read faces and infer.
- Camera: shoulder height, patient, coverage that lets the scene play in two or three sizes. Lens bias 40–50mm at 1.5–2.5 m — ordinary human distance.
- Move: reframing only. The camera follows the performance; it never leads it.
- Light: soft key at 2:1 to 3:1, window-motivated, consistent with the hour across the whole scene.
- Palette: real-world, low saturation, no signature color. Costume carries what color there is.
- ASL: 6–15 s. Pacing signature: hold two beats past the line.
- Sound: no score under dialogue on the first pass. Ambience full and specific to that room, including its refrigerator, its street, its clock.
- Blocking: give people a task to do while they talk. The task is the subtext meter — when the hands stop, the line landed.
- Amateur mistake: cutting on every line. The scene lives in the shot where nobody speaks.
- AI risk: sustained naturalistic performance is the hardest thing to generate — identity drift grows with clip length and lip-sync degrades faster than anything else in frame. Mitigation: build 3–5 s units around one physical action, keep dialogue off-frame or on the listener, and let the edit carry the scene length rather than the clip.
- Seed: `50mm, shoulder height, 2 m from subject, framed head to hands, static with a small reframe. A woman peels potatoes at a sink while someone speaks off-frame; window light camera-right at 2:1. She does not stop working. End with her hands going still for two seconds.`

## Romance

- Engine: the obstacle between two people who want to be closer. Scenes come from proximity denied.
- Contract: you will be paid in closeness — physical distance must shrink measurably across the film.
- Camera: matched shot/reverse, slightly past the shoulder, camera close to the axis so eyelines nearly hit lens. Lens bias 50–85mm at T1.8–2.8, focus on the eyes, background rendered as light rather than information.
- Move: a gentle arc, or a slow push on the person **listening**, not the person speaking.
- Light: soft wraparound key at 2:1, hair backlight, warm practicals defocused behind.
- Palette: warm skin against a desaturated surround, plus one shared accent color both characters end up wearing.
- ASL: 5–10 s, and longer on the reaction than on the line. Pacing signature: the reverse arrives one beat late. The delay is the feeling.
- Sound: intimate room tone with audible breath; music enters late and stays under.
- Blocking: measure proxemics in centimeters and write them down — 120 cm at the top of the scene, 40 cm at the turn. That number is the scene's plot.
- Amateur mistake: playing romance with the score and the sunset instead of with the blocking distance.
- AI risk: two-person interaction is the top failure class — hands, contact, and face stability across a reverse all break. Mitigation: single-character clips with the other person implied off-frame; place any physical contact at the cut point, never inside a clip.
- Seed: `85mm at T2.0, eye level, 1.5 m from subject for a close-up, arc left about 0.5 m across the shot on a 1.5 m radius. A man listens while someone off-frame finishes a sentence; warm defocused practicals behind him, soft key camera-left with hair backlight. End with him looking down, then back up.`

## Comedy

- Engine: a person fully committed to a plan the situation will not support.
- Contract: the frame will be honest with you — you will be shown the whole joke, not told where it is.
- Camera: wider than feels right, and locked. The frame is the container the joke happens inside. Lens bias 27–40mm, stopped down far enough that the reactor at the back of the room is as sharp as the speaker: a 32mm at T8 focused at 3 m holds roughly 1.8 m to 10 m. Shallow depth of field is a comedy killer, because it decides for the audience where to look.
- Move: none during the joke. A move steals the timing.
- Light: fairly flat at 2:1, high base level. You must be able to see every face at once.
- Palette: saturated, clean, high key. Production design does joke work; let it be legible.
- ASL: 2–5 s across the scene, but the joke shot itself is held long. Pacing signature: set-up, cut, hold, hold past comfortable, then cut. Leaving 4–8 frames early puts the audience slightly ahead of you and buys the bigger laugh; leaving half a second late buys the awkward one. Choose which you want and cut it twice to compare.
- Sound: no score under the punchline, and an ambience that does not pre-announce that something funny is coming.
- Blocking: put the reactor in the same frame as the actor. Two-shots, not singles.
- Amateur mistake: cutting to the reaction by default. A cut points at the joke and tells the audience when to laugh; keeping the reactor in the same frame lets them find it. Cut to the reaction only when the reaction *is* the joke.
- AI risk: comic timing lives in the cut, which the model does not control, and physical gags break physics in ways that read as error rather than joke. Mitigation: generate the wide as one clip and build the timing in the edit; never ask a model for a pratfall.
- Seed: `32mm, locked, eye level, wide enough to hold both people and the door. A man delivers a confident explanation while, in the same frame behind him, the thing he is describing quietly fails. Flat even light. No camera move. End with the second person's face doing nothing at all.`

## Action

- Engine: a physical objective with a clock and a geography.
- Contract: you will always know where everything is and what happens if it fails.
- Camera: establish geography in a wide before any coverage, then hold screen direction (see [cinematic-language.md](cinematic-language.md)). Lens bias 21–35mm inside the fight for impact, 85–135mm for the threat approaching.
- Move: whip pan, track at subject speed, or lock. Handheld shake is not a substitute for choreography.
- Light: high contrast but bright enough to read silhouettes — hard key at 4:1 with separation on **both** bodies, not just the hero.
- Palette: two-team color coding, environment desaturated so bodies read at speed.
- ASL: 0.8–2.5 s inside the sequence, 4–8 s at the geography beats. Pacing signature: shot lengths accelerate into the beat, then one long shot holds on the win or the loss.
- Sound: impacts carry the cut; music is rhythmic and cuts with picture, not under it.
- Blocking: choreograph in beats of three moves. Each shot shows one beat and ends in a pose the next shot starts from.
- Amateur mistake: shake plus fast cutting to hide that no choreography exists. If it cannot be cut slow, it does not exist.
- AI risk: multi-body contact, weapon continuity, and high speed each fail independently and compound. Mitigation: one body per clip, contact placed at the cut rather than inside a clip, and impact sound selling the frame you never generated.
- Seed: `24mm, chest height, tracking laterally at the runner's speed, screen left to right. A woman sprints along a loading dock, vaults one low barrier, lands and keeps running out of frame right. Hard low sun behind her at 4:1. One vault only. End as she clears frame.`
