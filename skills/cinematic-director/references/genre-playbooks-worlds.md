# Genre Playbooks — Worlds and Modes

Full twelve-field playbooks for science fiction, fantasy, period and historical, war, documentary and verite, and animation-styled. Open from [genre-playbooks.md](genre-playbooks.md), which owns precedence, the field key, and the cross-genre table; read only the one genre named, then stop.

## Science fiction

- Engine: one changed rule, followed honestly to a human cost.
- Contract: the world will be internally consistent, and you will learn its rules by watching them used, not by being told.
- Camera: architectural for the system — wide, level, symmetrical; human framing for the person inside it. Lens bias 21–28mm for scale and single-point perspective, 75–100mm to isolate the person.
- Move: slow, mechanical, motorized. Constant velocity through the body of the move, with short symmetrical ramps at each end — a motion-control rig has to accelerate, but it does not ease the way a human operator does, and that flat middle is what reads as machine.
- Light: sourced from the technology itself — screens, light strips, indicator LEDs. Key ratio 6:1 with heavy negative fill.
- Palette: one cold system color plus one warm human color. Scarcity of hue *is* the world-building.
- ASL: 5–12 s for world, 2–4 s in crisis. Pacing signature: hold on the machine long enough for the audience to learn what it does before you need them to know.
- Sound: designed machines with a distinct pitch identity per system, so the audience can hear which thing is failing. Music textural and low.
- Blocking: person small inside a designed frame; let the architecture do the staging.
- Amateur mistake: panel-and-prop soup with no rule behind it. One changed rule beats twenty gadgets.
- AI risk: hardware and interface designs drift shot to shot, screen text garbles, and scale is inconsistent between clips. Mitigation: lock a reference plate per set (see [image-model-adapters.md](image-model-adapters.md)), describe geometry rather than brand ("a wall of matte grey panels, one amber strip at waist height"), and never request legible screen text.
- Seed: `21mm, level, static, single-point perspective down a corridor of matte grey panels with one amber light strip at waist height. A technician walks away from camera, stops at a wall unit, places a palm on it. The strip changes color along its length toward her. End as she lowers her hand.`

## Fantasy

- Engine: a world with a price. Every power costs something the audience can see.
- Contract: the impossible will be photographed as though it were ordinary.
- Camera: ground the fantastic — put a human eye level and a normal lens on it. Lens bias 32–50mm as standard; save 18–24mm for one scale reveal per act.
- Move: boom up or crane back for the reveal, then settle and hold. One large move per sequence, earned.
- Light: naturalistic sources scaled up — sun, fire, moon — at 4:1 outdoors and 2:1 to 3:1 in interior naturalism, plus one impossible source that obeys its own consistent rule every time it appears.
- Palette: earth base, so a single magic hue reads as an event rather than decoration.
- ASL: 4–10 s. Pacing signature: hold the reveal one beat past comfort so the audience concludes it exists rather than that it was shown.
- Sound: organic materials over synthesizers. Magic should have a material — stone, water, breath — not a whoosh.
- Blocking: physical labor. Climbing, carrying, hauling, riding. Weight is what makes an invented world real.
- Amateur mistake: everything is astonishing, so nothing is. Second offense: costume without weather.
- AI risk: creature anatomy, armor, and cloth detail mutate between clips, and scale between beings breaks. Mitigation: keep non-human elements partly occluded or at distance, derive scale from a human-height object in frame, and keep magic motion to one simple physical behavior.
- Seed: `35mm, eye level, static then slow tilt up. A woman in wet wool carries a full pail across a muddy yard at dusk; behind her the treeline is lit from inside by a single steady green source that does not flicker. She does not look at it. End with the tilt revealing how far the light extends.`

## Period and historical

- Engine: a person constrained by the rules of their time, which they cannot simply refuse.
- Contract: the world will be materially specific and will not wink at you.
- Camera: compose in the era's own image culture — its painting and photographic formats — and stage rather than cover. Lens bias 32–58mm; modern ultra-wide distortion reads as contemporary no matter what is in frame.
- Move: dolly and static only. Handheld reads as now.
- Light: period sources only — window, candle, oil, gas, early tungsten. Key ratio 3:1 to 4:1 at a window, 8:1 or steeper by candle, because a small source with no fill obeys inverse square: move a face from 0.5 m to 1 m off the flame and you lose 2 stops. Use that falloff, do not fight it.
- Palette: dye- and pigment-limited. Choose 5–7 colorants the period could actually produce and refuse the rest.
- ASL: 7–16 s. Pacing signature: let entrances and departures take their real duration.
- Sound: strip the modern floor first — no distant traffic hum, no fluorescent buzz — then add correct material weight (iron, wood, heavy cloth).
- Blocking: formal. Status decides who moves and who is moved toward.
- Amateur mistake: costume-shop accuracy worn with modern posture, modern haircuts, and clean teeth.
- AI risk: anachronism injection — zippers, modern eyewear, printed text, plastic, contemporary dentition. Mitigation: carry an explicit era negative list in every prompt, naming instances and never the category — "no modern objects" is unresolvable and is the mechanism behind F8 (see [prompt-lexicon.md](prompt-lexicon.md) and [failure-modes.md](failure-modes.md)) — and add a per-shot anachronism pass in QC.
- Seed: `50mm, chest height, locked. A woman in a high-collared dress writes at a table lit only by two candles at 1 m; falloff drops the back wall to near black. No plastic, no wristwatch, no printed labels, no electric fixture. She stops, holds the pen, does not write. End with her setting it down and pinching out one candle.`

## War

- Engine: a small task performed under fire, where the objective is minor and the cost is total.
- Contract: you will be shown consequence, not glory.
- Camera: from inside the unit — subjective height, restricted view, obstructed frames. Lens bias 24–35mm handheld at close proximity; long lens only for what the character cannot reach.
- Move: reactive handheld. The camera flinches and re-finds the subject half a second late; that lag is the point.
- Light: available only. Flat overcast, or hard sun at 6:1 with no fill. Flare is allowed.
- Palette: mud and ash, desaturated, one flesh tone. Fire is the only saturation in the film.
- ASL: 1.5–4 s under contact, 8–20 s in the waiting. Pacing signature: waiting is 80% of the runtime and contact is short. That ratio is the genre.
- Sound: dynamic range is the entire strategy — near-silence, then an impact 20–30 dB above it, then dampened ringing. Do not ride it flat, and do not let a loudness-normalized delivery target flatten it for you.
- Blocking: cover to cover. Never let a body stand in the open without a reason someone paid for.
- Amateur mistake: continuous action. Without the waiting, the contact has no scale.
- AI risk: as of writing, crowds, weapons, and pyro in one clip exceed what generative video reliably keeps coherent, and the three failures compound rather than average. Mitigation: one soldier and one action per clip; smoke, ash, and debris as the environmental motion; explosions rendered as an off-frame light change plus sound.
- Seed: `28mm handheld, low and close, reactive — the camera flinches and re-finds the subject half a second late. A soldier presses against a broken wall, breathing, waiting; ash drifts through frame. Off-frame light flashes once from camera-right and dims. He does not move. End as he begins to lean out.`

## Documentary and verite

- Engine: whatever actually happens while the camera is present.
- Contract: nothing has been staged for you. The frame will be imperfect, and the imperfection is the proof.
- Camera: operator-found. Reframe visibly, correct focus visibly, arrive a step behind the event. Lens bias 24–70mm — a single zoom range worked live, with the focal change itself left visible, because the zoom is testimony that someone was standing there deciding.
- Move: handheld with real body weight. Walk and follow, never glide.
- Light: available. Whatever the room gives — expect anything from 2:1 to 10:1 inside one scene and do not normalize it. Leave mixed color temperature uncorrected: tungsten and daylight in one frame is a truth claim.
- Palette: whatever is there. Grade for consistency only, never toward a look.
- ASL: 4–12 s, with deliberate over-long holds. Pacing signature: the truth arrives after the subject stops performing. Hold past the end of the answer.
- Sound: production sound with room, wind, and mic handling left in. No music under the hardest answer.
- Blocking: none. You choose a position, not a staging.
- Amateur mistake: treating "documentary style" as a filter — adding shake to a perfectly framed, perfectly lit shot. Verite is about imperfect *information*, not imperfect stabilization.
- AI risk: generated footage is too clean, too centered, and too well-exposed, which reads immediately as fake. Mitigation: prompt the operator error explicitly — "subject drifts off-center and the camera corrects late; a foreground shoulder crosses frame" — and leave one exposure or focus imperfection in every clip.
- Seed: `24-70mm handheld, operator-found. A woman answers a question at her kitchen table; she drifts off-center, the camera corrects late, focus is pulled visibly. Mixed daylight and tungsten, uncorrected. She finishes speaking and the shot keeps running. End four seconds after she stops.`

## Animation-styled

- Engine: whatever the story is; the medium is the multiplier. It licenses caricature of physics, scale, and time. If the scene would play identically in live action, you are paying for animation without using it — find the beat that only a drawn frame can hold.
- Contract: the rules are drawn, and they will stay consistent for the whole runtime.
- Camera: there is no camera, only a chosen frame. Pushes and pans are graphic moves, so make them deliberate and linear. Lens bias: emulate focal length through perspective construction — draw the vanishing points and the convergence a 35–50mm view would give, or the exaggerated convergence of a 24mm one — never through depth of field.
- Move: 2D-safe moves only unless the style genuinely supports parallax — pan, tilt, push, whip. Avoid orbits and arcs.
- Light: painted. Flat fills plus a hand-placed rim and one deliberate shadow shape. Ratios here are design choices, not measurements.
- Palette: strict, limited, and script-mapped — a fixed palette per sequence, changed only at emotional turns.
- ASL: 2–6 s, holding on key poses. Pacing signature: anticipation, action, settle. Every action gets its anticipation frames or it reads as a glitch.
- Sound: everything is foley; nothing is captured. Silence is total unless you design something into it.
- Blocking: silhouette first. If the pose does not read as a black shape, it is not a pose yet.
- Amateur mistake: applying live-action coverage logic — realistic shot/reverse with shallow depth of field — to a graphic medium that has no lens.
- AI risk: style drift between clips (line weight, shading model, proportion) and 3D-ish motion creeping into a 2D look. Mitigation: name the medium concretely ("flat cel shading, uniform line weight, two-tone shadows, no gradients"), lock a style reference image, and prefer flat lateral moves over anything with implied depth.
- Seed: `Flat cel-shaded 2D, uniform line weight, two-tone shading, no gradients. Locked graphic frame, lateral pan right at constant speed. A character stands in silhouette against a limited five-color sunset palette, then raises one arm with clear anticipation before the move. No depth of field, no orbit. End on the held pose.`
