# Case evidence: the 64 s one-take 3D voxel film, rounds 8-13

Evidence behind the detail, colour, desk-hop, lens, renderer and speed rules in `remaking.md`, where the
reusable rules are stated once; rounds 1-7 are in `remaking-case-3d-voxel.md`. Scores and "still off" lists are
that round's state; the thirteen-round summary at the end is the final state.

## Detail, and the making acted (the eighth round of the 3D film)

The maker asked for the landing's mound ("the slope did not come out; there is not that much grass"), trees and keys as
fine as the reference's, and the critter's making acted out with the camera. Side by side, the reference's detail is a
grain of its own at every scale, and its making is a string of beats; the remake had neither.

- **Detail is the reference's grain, at its size.** Its turf is spikes about a tenth of a unit tall, a few hundred to
  the square unit, dark at the foot and sunlit at the tip; the remake's blades, three to five times taller and sparse,
  read as weeds and hid the ground's shape. Draw the grain where the camera comes close (instanced tufts) and carry it
  further off in the surface's shader (a speckle that fades out before it would shimmer).
- **A shape reads through its surface and what stands behind it.** The mound showed once its turf was fine (the
  texture shrinks over its curve) and the floor behind its crest was smooth and lower in haze; a valley floor of
  1-unit columns read as terraced plateaus at the crest's height. One smooth lawn over the whole floor, a third of a
  unit over the columns.
- **What is made should be cut into what is there.** The river is cut into the lawn when it is carved: an earth scar
  runs out from the critter's feet and the water follows it, as the reference's; a ribbon of water appearing over an
  open channel shows a timer.
- **Where a thing stands is part of its detail.** The reference's forest climbs a terraced slope that rises over the
  crest; the remake's, as dense, stood on the floor beyond the crest, which hid it. A rise of green-topped earth steps
  behind where the critter divides, and the forest grown on it in a breath as the critter jumps. Its trees read as
  voxel trees by greens that differ cube by cube (a checker of light and dark), not one green to a tier.
- **Keys read by their light.** A dark room, the legends lit from below, amber leaking at every key's foot, the lens
  open so the keys before and behind the critter melt; the glass caps' dioramas on a slab of sand over a red switch,
  in themes (a lake round an island, a pyramid, a castle, a hedge maze, a snowy hamlet, fields in rows); white filling
  each cap as it turns, kept low, or the whole board blooms.
- **Every making is a beat the subject acts and the camera answers** (`directing.md`). The remake's critter walked away
  with its back turned through the whole build. The reference's stays on the crest, turned as Jev read it (`facing`),
  and hops: a jump and a stomp, and the camera pulls up and back fast as the mountains rise, easing into a wide hold; a
  skip at the tick and a push back in; a push toward the river; a jump as the forest rises, the camera turning with it;
  two hops along the crest, where it divides (it is the first of the crowd, not one more beside it). Each hop has a
  crouch before it and a squash after it, and the camera is keyed at the same beats.
- **An interface keeps the reference's clock.** Each task starts and is ticked at the reference's times (read off its
  frames), counts its own seconds and tokens from zero, bursts when ticked and is struck through; nothing is in hand
  before the first or between tasks, and the panel is shorter then.
- **Each grain at its own scale, by night too.** Dark fine turf has less edge than the tall blades it replaced: the
  night windows read softer (night grass 0.58 to 0.49) until the night's blades were made longer, their tips catching
  the moon; and lit legends Jev reads sharply (0.92) where the reference's melt into its lens (0.20) made the desk hop
  busier (0.53 to 0.48). Check `detail` per window after a change of grain.

Over the round (passes p35 to p37): compare 0.645 to 0.648, Jev's likeness 0.406 to 0.418; mountains 0.72 to 0.78,
river 0.55 to 0.70, flowers 0.66 to 0.71, crowd 0.52 to 0.58, lights on 0.64 to 0.69. Jev's director's notes 79 to 77,
the clones row now reading as the reference's; what remains in the build is the critter walking toward the camera
after the stomp (the reference's "walks"), and elsewhere still motion's shape (speeds up, slows into holds).

## Colour, scenes in the keys, moves with a shape (the ninth round of the 3D film)

The maker named the trees' and the houses' colours paler than the reference's, the 3D models first, the hero set apart
from its clones (it should not be), every key a small staged scene as the reference's, and the speed curves.

- **Measure colour where it is, as saturation and value.** The reference's forest read (22, 79, 22), saturation 0.82,
  value 0.31; the remake's (102, 118, 52), 0.56, 0.46: olive. Its roofs (148, 47, 8) at 0.94 against 0.65, its river
  (34, 104, 131) against a cyan (54, 188, 233). The cause was the whole frame, not the trees: a halation that tints
  every green with the frame's brightness, a sky fill that greys the shadows, a fill on the houses' sides. Lower those
  first (here halation 0.08 to 0.025 in the world, the sky fill 2.1 to 1.45), then deepen the colours that are still
  pale, then a little saturation in the post (`post({ saturation })`, kit/gl.js).
- **One character, one material.** The hero and its 128 clones are the same critter: one colour, the light makes the
  difference (deep orange in a side light, salmon on tops in the high sun, as the reference's).
- **A key is a staged scene.** Each cap: a switch, a slab, a ground of its own (grass, sand, snow, water, terracotta,
  marble, dark rock) shaped in cubes fourteen to the key (terraces, a pond, an island, a river, a crater) and set
  with things big enough to read (round crowns of three cubes, houses with roofs, crop rows, a pyramid, a castle). A
  green tile with a tree on it reads as a pattern; a ground, a shape and a centrepiece read as a world.
- **A move's shape is measured, then paced.** Jev's ease from three frames barely moved when the anchors' speeds were
  set (9 notes to 10), and twice the measured picture said the opposite of Jev (lights on speeds up; Jev read it
  slowing). `moodreel camera` now reads each window's shape off the picture, its speed by thirds, and names a remake's
  that differs; `follow(..., { pace: true })` covers the path between anchors in step with the reference's measured
  speed, so the camera waits where the reference holds and rushes where it rushes. Pace only where the picture's
  motion is the camera's: paced through the whip, the sunset and dusk (the sun's glare, the light changing) and the
  night keyboard (dark frames), those fell (sunset 0.68 to 0.61, night keyboard 0.57 to 0.43); `pace: [[t0, t1], ...]`
  keeps it to the spans where it helped. Hand speeds stay for what the measurement cannot see: a camera thrown back by
  the stomp `[0.3, 1.7]`, slowing into the wide hold 0.25; a push that rushes in and stops at the tick `[1.4, 0.3]`.
- **Act the reading's verbs.** Jev read the reference's critter as walking after the stomp; it now walks toward the
  camera while the camera holds, before the push.

Over the round (passes p38 to p41): compare 0.648 to 0.649; the move shapes that agree with the reference's 20 to 22
of 36; the aerial build 0.65 to 0.68, the town rising 0.55 to 0.62, the swoop 0.47 to 0.51, white 0.62 to 0.71; Jev's
director's notes 77 to 75; its likeness 0.418 to 0.416. The low flight is still off (0.57 to 0.49, unpaced: its camera
is the anchors' alone) and so are the march, the desk hop and the night grass.

## The desk hop, the night hill, colour in the light (the tenth round of the 3D film)

The maker named the desk hop and the night grass first, and the trees' and the houses' colour still weak beside the
reference's.

- **A lock needs subjects that pin it.** Over the desk hop the reference's boxes hold only the critter (the keyboard,
  the monitor and the plant absent till 9.15 s); solving onto that, the lock lifted the camera 10 units and slid the
  critter back to keep the absent keyboard out. Start the lock where the boxes constrain it, and key the simple framing
  before it by hand.
- **Streaks are a camera move.** The horizontal streaks over the reference's desk were the camera circling the critter
  on a long lens from the side along the gap; the keyboard comes in under it only as it comes round to the front.
- **Light what the reference lights.** A fill from the camera's direction lit the keyboard and the desk round the
  critter, which the reference leaves dark; a narrow spot on the critter lights its face and nothing else.
- **A night shot is a slope, a brow and a line.** The reference looks down a rounded hill whose brow arcs across the
  frame, critters sitting along it, the lit town beyond, low lanterns along the river leading in; ours stood low on a
  flat rise under tall lamp posts (Jev: eye level and "a field of repeated things" against its high, leading line).
- **Colour is in the light as much as in the paint.** The forest's greens were deep and its render olive: the sky
  light's ground colour was olive and lit every side face. A bright blue sky fill greyed every colour and flattened
  the light; the reference's sun carries it, its shadows deep and saturated. Measure colour by place, not only by hue:
  "red roof" pixels in a town full of critters were critters.
- **When the judges disagree, look.** Keyed to the reading, the night grass drew no director's notes and Jev's
  likeness rose (0.45 to 0.47), while compare scored it lower (0.49 to 0.44: its picture moved faster than the
  reference's); without the hero's lock compare rose back and Jev fell to 0.38. Keep the version the frames side by
  side agree with, and say what the other judge saw.

Over the round (passes p42 to p44): the desk hop 0.48 to 0.68 (Jev 0.25 to 0.29), the night lamps 0.58 to 0.59 (Jev
0.29 to 0.36), the night grass read as the reference's by the director; compare 0.649 over all, Jev's likeness 0.416
to 0.417, its notes 75 to 74. The keyboard after the hop went down (0.64 to 0.59), and the low flight, the march and
the swoop are still the weakest.

## A lens that carried on (the eleventh round of the 3D film)

Re-keying the desk hop in the tenth round put a 30-degree lens on its last anchor; `follow`'s lens carries on to the
next anchor that sets one, so the keyboard and the close-up after it (9.8 to 14.4 s) were filmed tighter than before
and fell (0.64 to 0.59, 0.59 to 0.55) while the hop itself rose. Setting the lens back (36) on that anchor brought
them back (the keyboard 0.62, the close-up 0.60, above the ninth round's 0.59) and kept the hop (0.68); compare 0.651,
Jev's likeness 0.418, both the best yet. Putting the ninth round's camera back at that anchor as well made the
keyboard worse (0.57): what had broken it was the lens, not the path.

- **A re-keyed span ends where it found the camera.** Lens, roll and blur carry past the anchors you touched: close a
  re-keyed span with the values the next span had.
- **Diff a round against the last one, not only against the reference.** The film's own history (its local git) checks
  out the last round beside this one (`git worktree add`; copy the untracked `kit/vendor`); stills of both at the
  windows that fell show what moved. Measure before believing an impression: the reference's critter "read orange" in
  a downscaled preview and measured (196, 31, 4), as ours already did.

## The renderer's share, measured (an experiment after the eleventh round)

The reference was made by the same model; its frames look like an offline renderer's (hair-particle grass, contact
shadows, refraction in the glass, a filmic tone curve), the remake's are WebGL. To learn how much of the gap that is,
the forest window (27.4 to 29.2 s) was exported as data (the film's `export.js`: instances with their transforms,
colours and growth times, the lawn and the water as meshes, the hero's parts, the camera and the light per frame) and
rebuilt in Blender (`blender/build_world.py`: geometry-node instances growing on the same clock, three.js's y-up
turned to z-up, EEVEE with ray-traced light and AgX), the same layout, camera and critter. Two values were tuned (the
grass tip's brightness, half a stop of exposure).

| | WebGL | EEVEE |
|---|---|---|
| compare | 0.659 | 0.679 |
| tone error | 21.2 | 8.2 |
| detail (1 is the reference's) | 0.78 | 0.84 |
| structure | 0.26 | 0.25 |
| Jev's likeness | 0.54 | 0.49 |
| a frame | 0.016 s | 3.0 s |

- **The renderer owns the colour, not the picture.** The tone error fell by more than half and compare's "softer"
  and "brighter or darker" went; the forest read green and the river deep where WebGL's read olive and cyan. The
  structure did not move, nor the director's notes (composition, action, where the eye goes): those are the layout
  and the camera, which no renderer changes.
- **Iterate fast, finish slow, or bring the look back.** The whole world part (the town, 128 critters, the night) ran
  at 4.2 s a frame in EEVEE: about 2.4 hours a render against WebGL's minutes, too slow for the loop and stopped two
  thirds through (the overlay spliced over it from two renders of the film's own 2D layer, over black and over grey,
  which give its alpha exactly). A slow renderer is a colour reference: render a window in it, and bring what it does
  to the fast one (its tone curve, its occlusion, its sky light), measured window by window against it.

## Blender's look in WebGL (the twelfth round of the 3D film)

The slow renderer as a reference, not the renderer: the Blender frames of the world (the same scene and camera as
the WebGL film's, so the two line up pixel for pixel) set the target, and WebGL was brought to them window by window
(the film's `blender/colour_check.py`: per window the mean colour difference, dE in Lab, the bias in lightness and
chroma, the contrast ratio, the overlay masked out). The mean dE went 20.0 to 6.4 at WebGL's speed; against the
reference, `compare` went 0.651 to 0.640 with that, then to 0.657 (the best of the twelve rounds) once local contrast
gave the detail back.

| step | mean dE | what it did |
|---|---|---|
| the film as it was | 20.0 | brighter early, darker in the town, more saturated, 1.37 times the contrast |
| AgX in the post (`post({ agx: 1 })`, kit/gl.js; three.js's curve, Blender's) | 12.7 | the contrast and the neon greens |
| the sky as environment light (a prefiltered map of the dome each frame) and a ground bounce | 10.9 | the shaded sides lit by the sky; greens kept by the bounce Blender traces |
| ambient occlusion from depth | 10.7 | creases and contact |
| a shader-cache key per voxel variant | 6.5 | the trees olive and the walls grey since the voxel trees went in |
| exposure and occlusion trimmed | 6.4 | the contrast ratio 0.93: softer than Blender's |
| local contrast (the difference from a small blur, 0.7, added back) | 7.1 | the contrast ratio 0.99; against the reference detail back (forest 0.63 to 0.78, low fly 0.59 to 0.81), `compare` 0.640 to 0.657 |

- **three.js caches a shader by the text of `onBeforeCompile`.** Every `voxels()` built its shader in a closure whose
  text was the same, so every variant ran the first one compiled: the trees and the walls ran the terrain's, which
  mixes earth into every side face. They read olive and grey for four rounds while their colours were deepened again
  and again. Give a material built in a closure `customProgramCacheKey` naming its variant. When a colour will not
  move however its paint changes, render the object unlit, then with a plain material: if those are right, the shader
  is wrong, not the light.
- **Compare renders of one scene before comparing to the reference.** Against the reference every difference mixes
  layout, camera and look; against another render of the same scene only the look is left, so each step is measured.
- **Then check the reference again: a matched colour can cost detail.** AgX's curve and the sky's fill flatten the
  light between a cube's faces; the Blender frames kept more of it, the WebGL ones lost it. The colour was closer to
  Blender's and `compare` fell (0.651 to 0.640), most where detail fell (the forest 0.78 to 0.63).
  Watch the contrast ratio next to dE: below about 0.95 the picture reads soft, and a local contrast pass after the
  look brings it back at a small cost in dE. Too much over a smooth sky oversharpens (the sunset's detail 0.66 to 1.37).
  The film still renders in about a minute (FrameVelo 72 s for the 64 s against 55 s before, the sky map, occlusion
  and contrast included; Blender took 4.2 s a frame).

## Speed, window by window (the thirteenth round of the 3D film)

Eleven windows moved at under 0.7 or over 1.4 times the reference's picture speed. Each was read with
`moodreel compare --motion <window>`, which shows when and which way each picture moves (the speed every 0.2 s and each
4 x 4 cell's mean flow), and with the film's own camera as filmed, locks included (a `{"cams": [t, ...]}` variant of
its `REPORT`). Five rounds of a quick pass (render and compare, about two minutes) took `compare` from 0.657 to 0.673
and Jev from 0.418 to 0.420, the best of the thirteen rounds. Eight windows are still outside 0.7 to 1.4 (from eleven):
six of them within 0.07 of it, the pour (1.91) and the march (1.57) well outside.

| window | speed before | after | score before | after |
|---|---|---|---|---|
| march | 2.55 | 1.57 | 0.454 | 0.640 |
| crowd | 0.55 | 0.81 | 0.552 | 0.715 |
| swoop | 1.64 | 1.28 | 0.532 | 0.637 |
| night grass | 1.94 | 1.41 | 0.440 | 0.517 |
| low fly | 0.55 | 0.88 | 0.546 | 0.605 |
| town grows | 1.11 | 1.07 | 0.656 | 0.686 |
| bank and whip | 0.93 | 1.21 | 0.677 | 0.652 |
| aerial build | 0.89 | 0.79 | 0.678 | 0.644 |
| pour | 1.91 | 1.91 | 0.516 | 0.516 |

- **A picture's speed is set by where the camera is as much as by how fast it goes.** The march and the swoop dove
  toward the ground where the reference rises and pulls out: the near cells' speed climbed to 7 and 8 px a frame
  against its 2 to 4, and the camera fit read the dive as the same move. Rising and pulling back brought both near the
  reference's speed. The low flight was the other way round: high above the town, it moved at a fifth of the
  reference's speed for its first half second. Flying at the eaves between the rows from the first frame gave 0.88.
- **Read the direction cell by cell.** The crowd's camera fit said "still"; its cells said the far forest runs right
  and the near slope left, an orbit, slowing. The remake had tilted down onto the crowd. Circling it the same way took
  speed 0.55 to 0.81 and flow agreement 0.35 to 0.76. Dusk's cells show the same orbit to the left where the remake
  turns right: its composition is mirrored, and its speed can't be fixed without staging it again.
- **A lock that lets go throws the camera.** Night grass's critter lock released at 52.2 s and the camera jumped 4
  units in 0.3 s back to its anchor (a spike of 2.8 px a frame against 0.5). Put the anchor at the end of a lock's span
  where the lock holds the camera.
- **A paced camera stops where the measurement does.** Paced, the camera covers each stretch at the reference's
  measured camera speed. Two rows of the river's measurement had dropped to 9 px/s between 96 and 134, so the camera
  all but stopped there while the reference's picture kept moving. Fill a dropout from its neighbours. Where the
  measurement reads the subject rather than the camera (the water being cut), pacing slows the camera however true the
  anchors are.
- **A lock couples the shots it spans.** Through the pour, the desk's lock swung the camera 60 degrees a second to keep
  the monitor where the reference's is, and then whipped round to the critter. Every change of the pour's anchors moved
  one window up and its neighbour down by the same amount: the pull back gained 0.05 when the assemble lost 0.05.
  Smoothing the lock's camera cost the assemble 0.09. The pour was left as it was; it needs staging again, not
  retiming.

## The 3D film, in sum (thirteen rounds)

The test ended at `compare` 0.673 and Jev 0.420 after thirteen rounds, from 0.53 and 0.33. Each round was one round of
the user's notes on the side-by-side.

| round | compare | Jev | what moved it |
|---|---|---|---|
| 1 | 0.53 to 0.586 | | the three sets built, the subject sized and placed as the reference's |
| 2 | 0.607 | | the camera driven by the reference's measured track (`moodreel camera`, `kit/follow.js`) |
| 3 | 0.608 | | the landing, the debris, the town built house by house |
| 4 | 0.614 | 0.33 | the night set; the pass in one command, Jev ranking what to fix |
| 5 | 0.637 | 0.38 | Jev's tracks and the locks (`kit/lock.js`); the name and the logo as the reference has them |
| 6 | 0.635 | 0.39 | the moments the user named; a lock on the town measured and dropped |
| 7 | 0.645 | 0.41 | the director's reading (`moodreel direct`); the town in rows along the river |
| 8 | 0.648 | 0.42 | detail; the making acted with the camera |
| 9 | 0.649 | 0.42 | colour, the keys as scenes, moves with a shape (`speed`, `pace`) |
| 10 | 0.649 | 0.42 | the desk hop keyed by hand (0.48 to 0.68) |
| 11 | 0.651 | 0.42 | a lens that carried on past its key |
| 12 | 0.657 | 0.42 | Blender's look in WebGL, and the shader cache behind four rounds of olive trees |
| 13 | 0.673 | 0.42 | speed, window by window |

At the end the score's parts are structure 0.40 (0.32 over the world), detail 0.82, flow 0.69 and speed 0.75. The
terminal's windows, drawn flat, score 0.92 and 0.96; the world's, 0.66.

- **The camera made most of the gain; materials and the renderer made little.** The big steps were the subject placed
  and sized as the reference's (round 1), the reference's measured camera (round 2), the director's reading (round 7)
  and each picture moving at the reference's speed (round 13). A slower renderer owned the colour, not the picture
  (Blender: tone 21 to 8, structure unchanged, 4.2 s a frame).
- **The ceiling is the layout.** Structure compares where things are: a world built by rules puts its houses, trees and
  river elsewhere than the reference's, and over the world it stayed between 0.27 and 0.33 from round 4 on. Raising
  it means rebuilding the reference's layout piece by piece, at several times a round's cost, for a small change to
  the eye.
- **Late rounds are won by finding a fault, not by tuning.** From round 8 each round moved the mean by under 0.01, and
  Jev stayed between 0.415 and 0.42, except where a fault was found: a lens carried past its key (round 11), a shader
  cache that gave every voxel variant the terrain's shader (round 12), a lock that threw the camera when it let go,
  and a dropout in the measurement (round 13). When two rounds in a row move the mean by under 0.005, look for a fault
  with the measures (`compare --motion`, the film's camera as filmed, a render of the same scene in another renderer)
  or stop.
- **Two speeds of loop.** A quick pass (render and compare, about two minutes) to try a change; the full pass with Jev
  (looks, notes) to close a round. Tune with the quick pass; judge with the full one.
- **Left as it is:** the pour (the desk's lock couples it to the pull back and the assemble; it needs staging again),
  dusk (its composition is the reference's mirrored), and the layout of the town and the crowd.
