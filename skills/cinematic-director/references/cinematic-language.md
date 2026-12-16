# Cinematic Language Reference

Load for shot design, lens choice, camera geometry, coverage, composition, aspect ratio, or director-level visual reasoning — pipeline Steps 5–8, every Mode D shot row, Mode E keyframe needing a defensible size/lens/angle/move. Shot grammar only: light lives in [lighting-and-color.md](lighting-and-color.md), actor movement in [blocking-and-staging.md](blocking-and-staging.md), cut logic in [editing-and-assembly.md](editing-and-assembly.md).

All focal lengths here — and in every `lens_kit_mm` field in the style modules — are **35mm full-frame equivalent**. To convert a real camera's marked focal length, multiply by its crop factor: Super-35 ≈ ×1.4, APS-C ≈ ×1.5, MFT ×2, phone main cameras roughly ×4–7 depending on sensor size. Write the full-frame number in prompts whatever camera you have in mind: caption data is overwhelmingly full-frame, so models appear to read "85mm" as a look rather than as optics, and a Super-35 number will be taken literally.

Decide in this order: function, size, height, lens, angle, move.

## Shot functions

Function first, size second. If you cannot name the function, you do not have a shot. The nine functions: **establishing** (location/scale; fails as a postcard once geography is clear), **relation** (power between bodies; cannot show a private thought), **close-up** (decision/fear/realization; devalues if used on every line), **insert/detail** (object carries story; otherwise B-roll), **reaction** (consequence; dead air if it repeats the emotion just seen), **transition** (time/place/register; a stall if only pretty), **aftermath** (let the audience process; loses nerve if urgency is needed), **point-of-view** (binds us to one character's knowledge; needs a preceding look-shot), **reveal** (changes what the audience knows; fails if already visible). Full table in the shot-tables detail file below.

## Shot sizes

This file owns the size ladder: six rungs, EWS 1 · WS 2 · MS 3 · MCU 4 · CU 5 · ECU 6. Every "two size steps" rule in this package is counted on these six rungs and no others — other files cite the ladder rather than restating it. Sizes are psychological distance; moving two rungs at a cut is a statement (see the 30-degree rule under Continuity).

| Size | Frame content | Reads as | Fails when |
|---|---|---|---|
| EWS / extreme wide | Figure ≤ 1/8 frame height | Geography, fate, human smallness | The audience cannot find the subject in 1 second |
| WS / wide | Full body plus environment | Body-to-space relationship, blocking | Faces must carry the beat |
| MS / medium | Waist up | Readable action and dialogue | You need the room or the thought; MS gives neither fully |
| MCU / medium close | Chest up | Performance with context | Lazy default; flattens into television |
| CU / close-up | Head and shoulders | Thought, judgment, fear, decision | Cut to before the character has decided — you show a blank |
| ECU / extreme close | Eyes, mouth, hands, object | Obsession, clue, bodily pressure | Geography unestablished; audience is lost |

AI note: models are most reliable in the MS–CU band. EWS invites mangled distant faces and extra people; ECU melted teeth, eyes, finger counts. Keep hardest shots away from both extremes, or generate stills and animate minimally.

## Camera angles

Eye level is realism/neutrality (fails with no stated attitude when one is needed); low angle is threat/authority/myth (parody if the subject is not actually powerful); high angle is weakness/vulnerability/judgment (wrong for a strong identification beat); overhead is system/fate/ritual/surveillance (nobody has a face from above); Dutch is instability/dream (meaningless more than twice a sequence); over-the-shoulder is confrontation/subjectivity (fails when the shoulder blocks the beat); profile withholds (wrong when you need eye contact). Full table in the shot-tables detail file below.

## Camera height

Height changes meaning more cheaply than angle: a tilted-up low angle announces a directorial gesture, while the same camera at 0.9 m with a level axis reads as truth about status. Set height first, angle second, usually leave the axis level. Bands (lens axis, against a standing adult, eyes ~1.6 m): floor 0–0.3 m looms/dread/POV; knee/waist 0.6–1.0 m monumental authority; chest 1.2–1.4 m quiet status gain; eye 1.5–1.7 m peer/neutral; above eye 1.8–2.2 m observed/diminished (keep axis level, not a high angle); overhead diagram/fate. What registers is height relative to the **subject's** eyes, never the absolute number: 1.2 m is a mild low angle standing, dead eye level seated; drop every figure ~0.4 m for a seated scene, more for a child. In shot-reverse-shot, set height at the **off-screen** character's eyes — shoot the seated character from the standing one's eyes and vice versa; both singles at neutral 1.6 m is technically correct and emotionally dead. Full table in the shot-tables detail file below.

AI note: models rarely honor a numeric height. State the consequence: "camera low, near floor level, the table edge cuts across the bottom of frame, we see the ceiling behind him". Visible geometry survives generation; measurements do not.

## Camera movement

Locked = control/dread/ritual (a still, not a choice, without internal motion); slow push-in (推镜) = pressure/realization (promises a turn the performance must deliver); slow pull-back (拉镜) = abandonment/aftermath (do not start before the beat resolves); pan (摇镜) = reveal/scan/link (a frame-width in under about 5 s at 24 fps strobes, hard-edged backgrounds sooner); tilt = vertical scale (not to reveal what the wide showed); tracking/follow (跟镜) = journey/pursuit (speed must match the subject); handheld = instability/immediacy (contradicts a scene about control); orbit/arc (环绕) = transformation/seduction (makes static conversation nervous); crane/boom = scale/release (only when earned); whip pan = violent link (needs a designed departure and arrival); dolly zoom = perceptual rupture (more than once per film is a party trick). Full table in the shot-tables detail file below.

AI video rule: **one dominant camera move per generated clip**, unless the tool exposes an explicit camera-control UI for combined moves. See [ai-video-tool-adapters.md](ai-video-tool-adapters.md) for per-tool control surfaces.

## Lens psychology

Focal length does not change perspective. **Distance does.** Long lenses force distance, where 30 m vs 40 m barely differs, so planes stack and the background looms: compression. Wide lenses allow closeness, where 1 m vs 3 m is enormous, so planes fly apart and approach accelerates: expansion. Trap a character: go long, solid background a few metres behind, pasted to their back. Give them agency: wide, close, large in frame, space opening behind. Let the room swallow them: wide but backed off, subject small, architecture biggest. Wide+large = agency; wide+small = insignificance. Without moving the camera, changing lens only changes crop.

| Story intent | Focal length | Why |
|---|---|---|
| Inside their panic | 18–24, close, handheld | Expansion: gestures huge, room unstable |
| With them, not judging them | 35–40 | Near-human perspective; the frame stops editorializing |
| Sympathy, confession | 85 | Kind face, melted background |
| Trapped by their situation | 100–200 | Compression pastes the background onto their back |
| Being watched, or watching | 135–200, from a hiding place | The distance itself is the point of view |
| Room has power over person | 14–24, subject small, ceiling visible | Architecture largest; do not drop camera low — that re-inflates them |
| Irreconcilably apart | 85–135 singles, no two-shot | Singles refuse to share space |
| Two people actually together | 28–40 two-shot, shared focus | Both faces in one plane, one lens, one truth |
| Ritual, institutional weight | 24–35 symmetrical, centered | Geometry talks |
| Comic grotesque | 12–18, very close, low | The distortion is the joke; commit or do not do it |

Prompt: not "close-up, shallow depth of field, cinematic lens" but "85mm close-up, camera 1.5 m from her face, corridor compressed into soft vertical bands, eyes sharp, far wall unreadable."

The full focal-length table (12–200mm: face, space, plane separation, edge behavior, failure) is in the lens detail file below.

## Focus as direction

Deep focus (small aperture, wider lens, farther subject) keeps all planes legible, hands the audience the choice of where to look, and stages in depth instead of cutting ([blocking-and-staging.md](blocking-and-staging.md)); it fails on an unshaped background — everything sharp, nothing composed, is clutter. Shallow focus makes the choice for them; automatic f/1.4 everywhere spends the isolation you will need later.

A rack focus is a cut you did not make: use it when two planes are one continuous thought, land it **on a beat** (start on a line/sound, finish before the reaction), never decorative, slow, or between already-readable planes.

AI note: "bokeh" alone fails — caption data ties it to round highlight balls, giving glowing circles and a pasted-on subject. Describe cause and result: "85mm at f/1.8 from 1.5 m; eyelashes and cup rim sharp; bookshelf 4 m behind dissolves into soft vertical shapes; no circular highlights." Bake defocus into the keyframe; a video model will not invent it. Request a rack as a timed **event** with named start/end targets, expect a low hit rate, budget retries ([failure-modes.md](failure-modes.md)). Depth-of-field arithmetic and split-diopter: lens detail file below.

## Continuity geometry

A video model has no idea where the previous shot put the camera. Every rule below therefore gets two answers: what the rule is, and how you encode it in a keyframe or prompt so a stateless generator obeys it.

**Axis of action (180-degree rule).** Line through the two people (or along travel); camera stays one side all sequence — A screen-left looking right, B screen-right looking left. Anywhere on that side is legal, including past B. With 3+ people the axis belongs to the dominant pair; redrawing it is a shot (wide holding all three) or a move (arc onto the new line), never a silent cut. Name the pair in every three-hander row — `axis: ANNA–MARCO` ([blocking-and-staging.md](blocking-and-staging.md)). Ranked crossing methods and plan-view diagram: continuity detail below.

AI note: record the axis in the [continuity bible](continuity-bible.md) per scene ("ANNA always screen-left facing right; MARCO screen-right facing left") and enforce it in **keyframes**, the pipeline's only memory. Every keyframe prompt names screen position and gaze: "Anna, left third, three-quarter profile, looking off-screen right." Never let a model decide facing.

**30-degree rule.** Consecutive shots of the same subject differ by ≥30 degrees of camera angle or ~two size steps, in practice both, staying on the same side of the axis. MS→MCU on the same axis reads as a glitch. AI: specify the new angle as visible content ("now from her other side, the window behind her left shoulder instead of her right") and change size in the same instruction.

**Screen direction.** Travel survives the cut: exit screen-right, keep moving screen-right next shot until something turns them; toward each other = opposing directions, together = same. AI: always write "she walks from frame-left toward frame-right, exiting right", never "she walks away".

**Eyeline match.** Direction (A looks right, reverse B looks **left**), **height** (standing B: A up, B down — the most common amateur error), and distance must agree. Reverse geometry: behind the partner's shoulder, 20–35° off the eyeline, mirrored exactly; same lens, distance, headroom unless power imbalance is intended; foreground shoulders mirror corners or you crossed the line. AI: name target side and height ("he looks slightly up and off-screen to the left"), check the pair side by side, or crop two singles from one two-shot to guarantee geometry.

**Enter/exit.** Exit right → enter next frame from left. Toward/away from camera resets direction; a foreground body-wipe hides a cut and resets. Exit-right matched with enter-right reads as doubling back. AI: specify exit as clip end state and entrance as next clip's opening state; a body wipe is the most forgiving AI seam. Staging entrances/exits: [blocking-and-staging.md](blocking-and-staging.md). Full continuity geometry in the detail file below.

## Coverage

Two-person dialogue: one wide, two singles, one two-shot, two inserts — six **setups**, expect to cut with four. Setups ≠ generations; cost attempts by difficulty ([production-workflow.md](production-workflow.md)). Pattern table (master+singles, triangle, oner, walk-and-talk, OTS pair, insert cluster): continuity detail below.

## Composition

- Headroom: at MS, roughly 5–10% of frame height above the head. At CU, eyes on the upper-third line and let the top of the skull leave frame. Too much headroom sinks the subject into accidental defeat; none at all only when the shot is meant to feel cramped.
- Lookroom/noseroom scales with head turn. Frontal — none needed, centre them. Three-quarter — roughly 60/40 in favor of the side they face. Full profile — up to two-thirds of frame width in front of the nose, one-third behind the head. Pressed against the edge they look toward reads as an error, not pressure, unless the scene has established that grammar. Reversing lookroom deliberately (nose to the near edge) is legitimate for suffocation and a character with no future in this room; it fails used once, out of nowhere.

Centered: direct address, ritual/institutional order, single subject with no off-screen relationship, 9:16, no room to move. Wrong: unequal-power two-handers, subjects pulled toward off-frame.

Framing encodes power without dialogue. In any two-person frame the audience reads whoever has: more frame area, greater height in frame, sharper focus, more lookroom, and fewer obstructions. Change one of those five and the power changes; change three and it is a scene.

Prompt it concretely: "He fills the left half, waist up, sharp; she sits behind him right, half his height in frame, partly hidden by his shoulder, slightly soft, empty wall above her head, no room in front of her face." Invert one variable ("she is sharp and he is soft") to hand her the scene.

Structural patterns (negative space, frame within frame, symmetry, thirds, off-center, obstruction, deep staging, leading lines, balance of mass) are in the composition detail file below.

## Aspect ratio and vertical

2.39:1 stages laterally (two faces, one CU-distance frame; fails on tall subjects); 1.85:1 neutral theatrical; 16:9 the safe default stating nothing; 4:3 vertical staging, one body, no two abreast; 1:1 forces centering, kills relationships; 9:16 depth only; 2:1 crops to scope-ish and 16:9. Full table below.

AI note: as of writing most video tools offer few ratios, 16:9 and 9:16 reliably; check current options before planning. Reach other ratios by letterboxing/cropping in the edit, never by prompting "anamorphic black bars" — that paints bars into a smaller picture.

Vertical (9:16) is not 16:9 turned sideways. Stage in depth, not laterally (one body-width per medium shot): near figure lower frame, far figure higher, floor visible and camera slightly above eye level so depth reads from the ground plane, not just size. Go one size tighter than at 16:9, but not past CU by reflex. Eyes about one-third from the top. For a vertical wide: a genuinely vertical subject, a foreground layer in the bottom third, a tilt reveal, or high angle on the ground plane. Safe zones (hedge and verify — they change per platform/release): UI covers roughly the top 10–12% and bottom 18–25%; keep faces and burned-in text in the middle ~60%. Compose native when composition carries meaning or 9:16 is the only delivery; shoot 16:9 and reframe for dual delivery of central single-subject action. For AI, native 9:16 usually beats cropping (resolution, sliced faces), but some models are weaker at 9:16 — test one shot first. Full vertical direction in the composition detail file below.

## Motion rendition

24 fps is film (slight strobe is the dream layer); 25 is effectively identical and fights 24 if mixed unplanned; 30 is more present; 48/50 hyper-real, reads as behind-the-scenes in drama; 60 is for retiming, a demo reel delivered straight. Shutter: 180° is normal blur; 45–90° crisp/staccato/anxious (impact, combat; exhausting over a scene); 270–360° smears (drunk, feverish). Choose shutter to state a nervous-system condition, not to fix exposure. Slow motion marks whose time we are in — perception, consequence, ritual; if you cannot name the subjectivity, cut it, and applied to everything it leaves the real moment nothing to escalate to.

AI note: models render motion blur badly (game-crisp or soup that destroys hands/faces). Keep motion slow and near center, ask for blur locally ("natural motion blur on her sweeping hand; the background stays sharp"), avoid fast lateral camera moves, and cut on a short whip for speed. Few tools expose frame rate — set it in the UI or describe behavior, never prompt a number. True slow motion: generate normal speed, retime in the edit with optical-flow interpolation (24 fps to 40% judders without it). Vocabulary in [prompt-lexicon.md](prompt-lexicon.md); full motion detail below.

## Worked example

Every director style module directs the same beat, diffable against a neutral baseline: *a person stands at a closed apartment door holding something they intend to give away, hesitates, and leaves without knocking.* The four-shot plan, geometry checks, and finished prompt are in the worked-example detail file below.

## Adjacent grammar owned elsewhere

Use these, do not restate them here.

- Light as meaning — low-key, hard sidelight, backlight/silhouette, practicals, soft overcast, flicker, ratios, motivation, palette: [lighting-and-color.md](lighting-and-color.md).
- Actor movement, proxemics, power blocking, entrances and exits, blocking notation: [blocking-and-staging.md](blocking-and-staging.md).
- Cut logic and rhythm — long holds, hard cuts, match cuts, dissolves, jump cuts, average shot length, transition engineering: [editing-and-assembly.md](editing-and-assembly.md).
- Per-genre defaults for all of the above: [genre-playbooks.md](genre-playbooks.md).

## Director's rule

Every camera decision must answer: "What should the audience feel or understand now that they could not feel or understand before?"

## Detail Files

- [cinematic-language-shot-tables.md](cinematic-language-shot-tables.md) — shot-function, camera-angle, camera-height, and camera-movement tables with reads-as and fails-when for each option. Open when choosing among them with `muse.read`.
- [cinematic-language-lens-and-focus.md](cinematic-language-lens-and-focus.md) — full 12–200mm focal-length table, depth-of-field arithmetic with worked numbers, split-diopter rules. Open when choosing between adjacent focal lengths or reasoning about focus numerically with `muse.read`.
- [cinematic-language-continuity-and-coverage.md](cinematic-language-continuity-and-coverage.md) — axis plan-view diagram, ranked ways to cross the line, full 30-degree/screen-direction/eyeline/enter-exit geometry, coverage-pattern table with AI adaptations. Open when planning axis positions, three-handers, or a coverage pattern with `muse.read`.
- [cinematic-language-composition-format-motion.md](cinematic-language-composition-format-motion.md) — structural composition patterns, full aspect-ratio table, full vertical (9:16) direction and worked framing, frame-rate/shutter/slow-motion detail. Open for those tables with `muse.read`.
- [cinematic-language-worked-example.md](cinematic-language-worked-example.md) — the shared control scene: four-shot plan, cut geometry checks, finished image-to-video prompt. Open to diff a style module against the neutral baseline with `muse.read`.
