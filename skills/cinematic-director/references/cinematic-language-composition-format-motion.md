# Cinematic Language — Composition, Format and Motion Detail

Detail for [cinematic-language.md](cinematic-language.md). Open for structural composition patterns, the full aspect-ratio table, full vertical (9:16) direction with a worked framing, or frame-rate, shutter, and slow-motion detail.

## Structural patterns

| Pattern | Reads as | Fails when |
|---|---|---|
| Negative space | Absence, threat, loneliness | The empty area is textureless — then it is just underfilled |
| Frame within frame | Confinement, surveillance, social pressure | The inner frame is decorative and does not bound the subject |
| Symmetry / centered | Ritual, authority, absurdity, emotional deadness | The scene is about instability; symmetry contradicts it |
| Rule of thirds | Natural, dynamic, room to move | Applied reflexively — you get "correct" frames with no attitude |
| Off-center subject | Unease, imbalance, something missing | Off-center by so little it reads as a sloppy operator |
| Foreground obstruction | Secrecy, voyeurism, partial knowledge | The obstruction covers the beat we actually need to see |
| Deep staging / layering | Power layers, social hierarchy, memory | Only two planes exist; layering needs foreground, mid, and background |
| Leading lines | Inevitability, direction of attention, fate | The lines lead to nothing — the eye arrives and finds no subject |
| Balance of mass | Stability, or a stated instability | Both sides are equally heavy and equally uninteresting |

## Aspect ratio and format

| Ratio | What it does to blocking | What it does to the eye | Fails when |
|---|---|---|---|
| 2.39:1 | Lateral staging; two faces can share one CU-distance frame | Eye scans horizontally; landscape and confrontation both come free | Tall subjects, stairwells, standing figures — you get dead headroom and floor |
| 1.85:1 | Slightly more lateral room than 16:9, same instincts | Neutral theatrical; nothing announced | You expected scope's lateral pairing and did not get it |
| 16:9 (1.78) | The safe default; tolerates almost any staging | States nothing; the audience reads "video" | The format itself was supposed to mean something |
| 4:3 (1.33) | Vertical staging; one body fills the frame naturally | Faces and standing figures; the frame presses in from the sides | You need two people abreast, or landscape scale |
| 1:1 | Kills both lateral and vertical staging; forces centering | Object clarity, direct address, feed-native | Any scene with a relationship in it — there is nowhere to put the second person |
| 9:16 | Depth staging only; lateral pairing is impossible | Single subject, huge, close, present | You try to shoot a wide the way you would at 16:9 |
| 2:1 | Compromise; crops acceptably to both scope-ish and 16:9 | Mildly widescreen, delivery-flexible | You needed scope's real lateral extremity |

## Vertical (9:16) direction

Vertical is not 16:9 turned sideways. It is a different grammar and needs a different plan.

- Lateral blocking fails. At 9:16 a medium shot gives you barely more than one body-width of
  usable horizontal space; two people side by side become two slivers with no faces. Stage in
  depth instead: one person near camera occupying the lower half of the frame, the second
  further back and therefore higher in frame. The frame's long axis maps to depth, and vertical
  screen position becomes your distance cue. That cue lives in the ground plane, not in the
  heads: shoot from slightly above eye level and keep the floor visible, because at exact eye
  height both heads sit on the same horizon line and the depth reads only as a size difference.
  Fails when both figures are the same size in frame — then it just looks like a mistake.
- Scale the subject up. Whatever size you would have chosen at 16:9, go one step tighter: a
  wide becomes a medium, a medium becomes an MCU. Fails if you go tighter than CU by reflex —
  ECU in vertical loses all geography.
- Headroom shrinks. Put the eyes at roughly one-third from the top and let the body fill the
  rest. Fails when you keep 16:9 headroom habits — you get a floating head over a lot of torso.
- The wide-shot problem: an EWS in vertical wastes sky and floor and reduces the subject to a
  few pixels. Four fixes, in order of preference: (a) find a genuinely vertical subject —
  stairwell, tower, alley, escalator, elevator, waterfall; (b) fill the bottom third with a
  foreground element so the frame has three layers; (c) make it a tilt reveal rather than a
  static hold; (d) go high-angle so the ground plane, not sky, fills the frame.
- Safe zones (hedge and verify): most social platforms overlay UI across roughly the top
  10–12% and the bottom 18–25% of a 9:16 frame — captions, handles, buttons — and the exact
  numbers change per platform and per release. Keep faces and any burned-in text inside the
  middle ~60% of frame height, and check against the current spec before delivery.
- Native vertical vs shoot-16:9-and-reframe: compose native when the composition carries the
  meaning (depth staging, vertical architecture, headroom-driven power) and when 9:16 is the
  only delivery. Shoot 16:9 and reframe when the same content must ship to both, and when the
  action is single-subject and centrally staged. For AI specifically, generating natively at
  9:16 usually beats cropping a 16:9 generation, because the crop throws away resolution and
  slices through faces — but some models are visibly weaker at 9:16, so test one shot before
  committing a whole sequence.

## Vertical framing example

- Weak: "wide shot of a woman standing in a city street, vertical format".
- Strong: "9:16. Low angle, 35mm. She stands centered at mid-frame, head and shoulders in the
  upper third, eyes about one-third down from the top; a wet railing crosses the bottom quarter
  of frame in soft foreground; a lit tower recedes behind her filling the top of the frame.
  Nothing important in the outer 20% at top or bottom."

## Motion rendition

| Frame rate | Directing meaning | Fails when |
|---|---|---|
| 24 fps | Film. Slight strobe is part of the dream layer | Fast lateral pans and hard-edged detail — the strobe becomes a defect |
| 25 fps | Effectively identical to 24; broadcast territories | Mixed with 24 fps material without a plan; motion cadence fights itself |
| 30 fps | More present, more immediate, more "now" | You wanted the dream layer; 30 keeps waking the audience up |
| 48/50 fps | Hyper-real clarity; strips the veil off | Drama — the audience reads it as behind-the-scenes or live coverage |
| 60 fps | Motion-clear; intended to be retimed later | Delivered straight as narrative; it looks like a demo reel |

Shutter angle in plain terms: 180 degrees means the shutter is open for half of each frame's
duration, giving the amount of blur audiences read as normal. Narrow it to 45–90 degrees and
motion becomes crisp, staccato, and anxious — good for impact and combat, exhausting over a
scene. Open it to 270–360 degrees and motion smears — drunk, drugged, feverish, dissolving.
Choose the angle to state a nervous-system condition, not to fix an exposure problem.

Slow motion is an intentional beat, not a default. It should mark a change in whose time we are
in: a character's perception stretching, a physical consequence being examined, or a ritual
being given weight. Test: if you cannot say whose subjectivity the slow motion belongs to, cut
it. It fails when it is applied to everything, at which point the film reads as an advertisement
and the one moment that genuinely needed it has nothing left to escalate to.

AI note on motion: many video models render motion blur badly — either too little, giving a
game-engine crispness on fast movement, or a smeared soup that destroys hands and faces. Phrase
around it rather than into it. Keep motion slow and near frame center; ask for the blur
locally rather than globally ("natural motion blur on her sweeping hand; the background stays
sharp"); avoid fast lateral camera moves entirely, and if you need speed, generate a short whip
and cut on it rather than asking a model to sustain velocity. Few tools expose frame rate as a
control at all, so set it in the UI if it is there and otherwise do not prompt a number:
describe the behavior instead ("she raises the glass very slowly, water arcs hanging in the
air"). For true slow motion, prefer generating at normal speed and
retiming in the edit — cleaner, but budget for optical-flow interpolation, since retiming 24 fps
footage to 40% judders without it. Vocabulary for all of this lives in
[prompt-lexicon.md](prompt-lexicon.md).
