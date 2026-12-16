# Remaking a film shot by shot

Match the remake to its reference shot by shot, measure, then fix where it is furthest off; a first pass drawn from
what the eye reads is a different film. Rules from three remakes — a 16 s ASCII teaser (0.49 to 0.65), a 64 s
one-take 3D voxel film (0.53 to 0.673), an 83 s typography film (0.529 to 0.695); their tables and scores are in
the detail files at the end. Read `reading-shots.md` first (tools that read a shot as code), `directing.md` for a
shot's purpose.

## The loop

0. **How was it made?** `moodreel origin <reference> --out origin`: kind and route per shot, before drawing.
   Drawn frames are canvas; 3D renders three.js; 3D dressed as drawing (subject twos, camera ones, painted)
   wants stepped 3D assets in three layers (below). Filmed/generated footage: timing only. Pick the renderer
   from this table — painterly 3D from primitives in a real-time renderer keeps layout, loses look (77 s brand
   film: 0.526 to 0.533 in three passes).
1. **Read it as its director and motion designer first** (`directing.md`; `moodreel direct` asks Jev): what each shot
   is for, where the eye goes, why the camera moves and how it eases. Build to the reading, not the pixels.
2. **Cut to the frame.** A mean-luma/colour timeline at the video's own frame rate gives every cut, flash and phase
   exactly. Write the scene table; `compare --shots` scores the same windows. A window is not a cut (reading
   changes vs picture changes — 9 of 21 edges in one painted film were camera/light, not cuts); `origin` lists
   real cuts, flash/dissolve apart. One-take films have phases: write windows from
   time-labelled frames every 0.5–2 s (an `fps=0.5` sheet shows t = 1, 3, 5 …, not 0, 2, 4).
3. **Build every scene once**, then `moodreel compare <reference> <remake> --shots scenes.json --json pass.json`.
   Work the lowest windows and what the user names — named faults often sit in windows that score well; a score is
   a distance, not a list of what is wrong.
4. **Measure before redrawing**: `moodreel probe <reference> --at t1,t2,... --against <remake>` per window fixed
   (a film folder renders its stills; a video is read directly).
   Move the numbers toward the reference's, probe again, render only when they agree. Two or three probes settle a
   shot; renders and contact sheets alone do not.
5. **Render, score, compare with the last pass in one command**:
   `moodreel pass <reference> <film> --shots scenes.json --name p21 --against passes/p20` — parallel scores, camera
   read, contact sheet (<2 min for 64 s), DIFF.md/worst.jpg (`moodreel diff`): cuts met/late/early/missed
   (dissolved?), cuts added, lengths, sound lag, black/flat/frozen stretches, six worst moments outlined.
   `--jev --allow-text-upload` (opt-in, `TYPESAFE_API_KEY`): Jev ranks windows, names fix kind (camera, framing,
   light, motion, detail) in ~4 s from numbers only — look at top windows' pictures first. `--vision --spec
   look.json --allow-image-upload` (`moodreel look`): subject px positions, disagreeing checks, likeness. Keep a
   change only if its window rose (`compare --against pass1.json --sheet pairs.jpg`, worst first). Side-by-side
   video (reference above remake, its audio) for the user. Quick pass to try, full Jev pass to close a round.
6. **Review before showing** (`moodreel review <reference> <remake> --shots scenes.json --out review-N`). Producer:
   every window full size beside the reference, not only the weakest; ground/ink/accent audited (dE > 6 flagged,
   invisible in the mean). Motion designer: every sudden change met on time, eased to a fade, or missed; every
   0.6 s picture movement (motion.md); flagged moments in frame strips (motion-N.jpg) — stills cannot show arrival
   (slam and fade match at 40 % and 80 %). Fault list window by window before fixing; fix from the shot's purpose.
   Faults the user names cost more than the review. Each large step was a new way of looking; when fixes move
   means ~0.01, review another way.

First cut: build, render, `diff`, fix what it names that you can see, render/diff once more, show it. Later
rounds go on what the person names.

## Measure, don't eyeball

- **Brightness is a share.** Match lit share and mean colour, then mark sizes (run lengths of lit pixels), then
  colour across the frame. "More intense" by eye lit 54 % where the reference lit 19 %.
- **Often the whole frame is cells.** `probe` reads period/phase from row/column profiles; same origin (GPU y from
  the bottom: offset height mod cell); glyph ramp per scene. Scorer reads 320 x 180 — a 12 px grid is at Nyquist,
  1 px phase shift cost 0.84 to 0.55: align to `probe`'s phase, try neighbours, keep best.
- **Masks hide where the picture seems empty** (glyph screen at a tenth of its light): region mean frame by frame,
  zoom plateaus. Screens recur.
- **Type from its ink.** `probe --region` reports `type` (ink box, height, stroke); sizes off 240 px strips were
  wrong 1.4–2.8x. Size, then tracking, within a few px. Tell families by differing glyphs (thin/heavy 〇,
  upright/slanted Kai, dotted zero); try 2–3 same-build faces before a named stand-in (wrong family: 0.92 to
  0.79). The reference's own open fonts, with leave to download, close the rest.
- **Slow moves are curves.** Read angle/length/box every 0.1 s, fit smoothstep/ease-out with its span; turn what
  turns, don't scale it. Flow sign says when a move runs backwards. Time a fall, not its ends (hang, cubic fall,
  stretch with speed, one white impact frame).
- **Fit a camera when things move in depth**: objects at two times, least squares (14 card centres fit a cylinder
  camera to 3 px rms; cards need vertical strips on projected corners — one affine shows no foreshortening).
  Equal fits: nearest object's taper decides. Compose 3D cameras from layout (horizon = pitch, row height =
  camera height; 4 points + horizon searched over position/target/roll beat eye-keying by a twelfth of frame).
- **Whole-film textures, per scene**: scan lines (4 px rhythm), lens falloff (elliptical gradient fitted at
  32 x 18), grain — levels/phase differ per scene, forcing phase cost score. Grain: size, strength, hold-or-boil
  (`probe`'s `still`), constant seed if it holds, stop there. White needs exposure (tone shoulder greys it):
  centre matched, corners checked. No added texture; ground measured per scene (one grainy shot: 0.44 to 0.89).
- **Alpha layers are added, not stacked.** Soft-under-sharp halos unless cut by the inverse mask; masked-by-(1−m)
  over masked-by-m lets ground through. Add on their own canvas ('lighter'), lay the sum down. Homography tiles
  need a few px overlap or seams speckle.
- **A still window's flow is noise** (0.5/0.33/0.0, unchanged). Don't chase it or impressions.

## Camera, set and layout

Where the camera stands decides most windows. Big gains: subject placed/sized as the reference's (size gives
distance: width / (share x 2 tan(fov/2) x aspect)), measured camera, director's reading, picture speed — not
materials. Read layout first: frame-filler, foreground, background. What the camera must not show can place it
exactly (no keys before a landing = one camera, along the gap; Jev's "not seen" + size settle it). Setting is
part of the camera: find where the reference films from, build that. Crowds from a crest, hero close.

- **Picture motion to camera motion**: x px right (1920 wide) = camera turning left atan(x / f),
  f = 540 / tan(fov / 2); growth = moving along the view. `moodreel camera` prints both per window and names the
  error ("pans the other way", "doesn't roll"); re-measure after every change. Flat films have cameras too: apply
  pushes/pulls/pans as 2D transforms.
- **Drive by the track, anchor sparsely.** `follow(MOTION, anchors, end, { own })`: each anchor adds its own turn —
  print it, anchor where the path already goes (one fighting it reversed a pan). Integrate push along the path.
  Never sum roll (whip = a turn never undone; 96 degrees summed, horizon level); roll from anchors. Aim change
  is not a push: only measured growth moves the camera.
- **Let the measurement place the world** (sunset west, through a mountain notch); lay the subject along the
  measured camera at its size's distance — moving the camera to it adds your turns. Place sets for what moves reveal.
- **What the fit can't see, key by hand**: centred-subject cranes, dark falling pieces, tracked subjects on dark
  ground ("still" through a 17-degree turn; keep backgrounds sharp enough for the fit). Judge pictures side by
  side. Desk streaks were a circling long-lens camera, not an effect.
- **Keys bend neighbours**; near-to-horizon look jumps overshoot before them — hold the key. Score `--against`,
  keep where the sum rose. Check between keys (path through houses = black frames). Re-keyed spans end where they
  found the camera: lens/roll/blur carry past anchors, close with the next span's values. Diff rounds against
  each other (`git worktree add`, copy untracked `kit/vendor`).
- **Build as the reference builds** (scaffold, rising walls, stepped roof, critters on it — finished houses dropped
  in read wrong). One schedule drives story numbers (128 clones, houses rising on arrival). Made things are cut
  into what is there (carved river, earth scar; a ribbon shows a timer). Night set = day set, lights changed.
  Match darkenings by curve at several moments.
- **The ceiling is the layout.** Structure over a rule-built world stayed 0.27–0.33 from round 4; raising it costs
  several rounds for a small change to the eye. Read before laying out: "a leading line where yours is a pattern"
  is fixable. Packed four deep a town read as "a field of repeated things"; rows along a river read right.

## Locks, tracks and Jev

- **Relative questions.** "Same shot?" — no to 34 of 36. With medians/quartiles Jev ranked windows, named fixes the
  eye agreed with. Numbers, not pictures: it points, pictures decide. Cached per request. Ask eyes/heading frame
  by frame (partial turn ≈ 17 degrees).
- **Box subjects, solve onto them.** `moodreel track --spec look.json --js track-data.js` (8x/s, face, heading);
  `kit/lock.js` moves camera (5 numbers) and subjects along axes, least move, per moment. Read the error report
  before rendering. Clip boxes to frame; push out what Jev doesn't see. Scattered subjects are clouds
  (`{ cloud: … }`).
- **A lock follows layout, never leads.** Lock only what is laid out like the reference; locked to a misplaced town,
  the swoop lost its motion (0.31x — lock held the town still while the reference flies). Rebuild layout, then
  lock; tracks diagnose layout meanwhile. A lock needs pinning subjects: critter-only boxes lifted the camera 10
  units to exclude an absent keyboard — start where boxes constrain, key simple framing before. Base camera near
  the reference's first; from 30 units off, the lock found a camera looking down at the desk.
- **A lock must not add motion.** Smoothing 0.12 s swam; 0.3 s, moments held near the last, holds. Camera/subject
  trade-offs solved alone flew the subject 31 units/s. Subjects stand on surfaces (x/z; height only airborne) —
  free matching floated, once 12 units under the desk. Releasing locks throw the camera to its anchor: anchor at
  the span's end. Locks couple spanned shots (±0.05 trades): restage, don't retime.
- **Boxes don't see a mirror**: two asymmetric keys (space, Esc) give the turn, only where keyboards agree.
- **Judges disagree: look.** Jev up + `compare` down (picture too fast): keep what side-by-side frames support,
  report the other judge. Eye up, pixels down: read the parts (fog, detail, flow).

## Motion: arrival, shape, speed

- **Arrival grammar, built once** (lines land in 3 frames from ~2x, RGB split: one `slam` option everywhere).
  Full size on frame one; opacity ramps halve the measured change. Motion keeps details stills miss (crows,
  2-frame lightning, 1-frame negative). Colour from stills can break motion: check strips.
- **Motion has a shape** (accelerations into reveals, decelerations into holds; one anchor curve glides at one
  pace). Measure before keying. `moodreel camera` reads speed by thirds; `follow(..., { pace: true })` steps at
  the reference's measured speed — only where picture motion is the camera's (whip/glare/dark fell;
  `pace: [[t0, t1], ...]` restricts). Fill measurement dropouts from neighbours. Hand speeds for the unmeasurable
  (stomp `[0.3, 1.7]` into 0.25 hold).
- **Picture speed is set by camera position as much as velocity.** Outside 0.7–1.4x: `compare --motion <window>`
  (speed every 0.2 s, 4 x 4 flow) plus camera-as-filmed, locks included. Diving where the reference rises: near
  cells 7–8 vs 2–4 px/frame, fit read the same move. Direction cell by cell ("still" hid an orbit; circling took
  flow 0.35 to 0.76). Mirrored compositions restage. Falling cameras zoom ground: tune by measured speed. Turning
  centres are where speed crosses zero.
- **Making is a beat the subject acts and the camera answers** (`directing.md`): facing as Jev read it, hops
  (crouch, squash) keyed with the camera. Act the verbs. Figures walk with weight (staff ahead, cape flaring,
  footfall rings moving with the floor). Interfaces keep the reference's clock: tasks start/tick at its times,
  count from zero, burst, strike through; nothing in hand between tasks.

## Detail, colour, light, renderer

- **Detail is the reference's grain at its size** (turf spikes 0.1 unit, hundreds per square unit; 3–5x taller
  sparse blades read as weeds, hid the ground). Instanced close, shader speckle far. Shapes read through surface
  and backdrop. 1-unit columns terrace: smooth surface a third of a unit over them. Where a thing stands is
  detail (forest beyond a crest was hidden by it). Voxel greens differ cube by cube. Recheck `detail` per window
  after grain changes, night too.
- **Particles/scenes at full size, side by side**: density, size spread, shape, direction, source/becoming. Text
  particles sampled off the type; clouds from normal deviates; ink grit `source-atop`. Pull-backs are fields, not
  scatters. A key is a staged scene (switch, slab, own ground, centrepiece); tile-plus-tree is a pattern. Keys
  read by light (legends from below, amber at feet, lens melting fore/aft, white fill low); hidden legends need
  render order. Draw subjects as their makers would (bamboo stalks/nodes/twigs/leaf clusters in fog, not bars).
  Water: perspective waves, lit crests, moon-path glints, no unmeasured white-out.
- **Colour where it is, saturation/value, inside the subject's box.** One object, one colour per light; one
  character, one material (hero = clones). Pale colours are usually the frame (halation, sky/wall fills, sky
  ground colour on side faces): lower those, deepen the rest, then post saturation. Measure by place ("red roof"
  pixels were critters). Hemisphere light greys walls: albedo x 0.22 fill. Light what the reference lights;
  broad directional "screen light", not a spotlight, matched a blue desk.
- **The renderer owns colour, not the picture.** Same scene in Blender EEVEE: tone error 21.2 to 8.2, structure
  unmoved. At 4.2 s/frame it is a colour reference: render a window, bring its look to the fast renderer (AgX,
  sky environment + ground bounce, depth AO), per-window dE/contrast (20.0 to 6.4 at WebGL speed). Same-scene
  renders first (look only), then the reference — matched colour can cost detail (`compare` 0.651 to 0.640);
  local contrast restored it. Contrast ratio < ~0.95 reads soft; excess oversharpens smooth sky.
- **Colour that won't move: suspect the shader.** three.js caches by `onBeforeCompile` text; closure-built variants
  all ran the first (terrain) shader — olive trees, grey walls for four rounds of deepening paint. Set
  `customProgramCacheKey` per variant. Test unlit, then plain material: right there means shader, not light.
- **three.js traps**: shadow pass ignores vertex code — `onBeforeCompile`-grown instances cast full shadows without
  matching `customDepthMaterial`. Zero on one axis leaves a footprint: collapse unstarted instances to a point.
- **Late rounds: find a fault, don't tune.** Past round 8, means moved <0.01 except faults (carried lens, shader
  cache, throwing lock, measurement dropout). Two rounds under 0.005: hunt with `compare --motion`, camera-as-filmed,
  another renderer's same scene — or stop.

## A painted 3D film, in order

Three layers, each finished and measured before the next (`references/produce/drawing.md`).

1. **Look engine, on a test scene** (sphere, ground, mannequin; `look3d.ramp`, `post3d.chain`): `lit`/`mid`/`shade`
   on 2+ frames, terminator/form shade, occlusion tint, grain, hold-or-move (`probe`'s `still`). Set once;
   per-shot grade in chain `opts`, never materials. Measure colour difference, stipple.
2. **Characters**: SDF specs in units of one reference feature (ratios within 15 %), `model build`, `model check`
   (closed, nothing floating, sinks < a few mm), `model sheet` in used poses beside reference frames. Later
   character changes move every framing.
3. **Shots** through the loop: camera on ones from the measured track (`moodreel camera`, `kit/follow.js`),
   characters on twos (`look3d.held(t, 24, 2)`, chain `hold` 2), `compare` and `diff` every pass.

## Frame-exact rules

Ideas from HyperFrames' reverse-any-video skill and rea-video (README credits); wording/tools moodreel's.

- **A time is a frame**: frame/rate, rounded down (30 fps frame 83 = 2.766 s; 2.767 is frame 84). `diff` counts in
  reference frames.
- **Graphics land on an exact frame**, whole, never faded up; ease only watched travel; one-frame camera jumps are
  set, not tweened.
- **Consecutive frames at every change** (cut, entrance, exit, transition; `probe`, review strips). Quarter-second
  sheets hide 1–3-frame timing, direction, cut blur/blend, one-frame flashes. Weakest windows at 640 px, not
  192 px strips.
- **Captions switch where their band does** — timing off the band's pixels frame by frame; captions run ahead of or
  behind the voice.
- **Fast moves are smeared**: directional motion blur while fast; sharp reads wrong.
- **Names/characters as the reference's, with makers' leave** (renamed titles read as another film). Without
  leave: same-size/colour/layout stand-ins. Reference audio: timing and side-by-side only.

## Editing the film's code

- Whole-function replacements drop what sits between functions; inline comments end declaration lists and once hid
  a night scene's lights. End at the function's brace, read edited lines back, render a still per affected scene.
- Canvas `filter` over thousands of leaves stalls: paint sharp, blur the layer once.
- Version-control the remake: a truncating write once emptied the main script.

## Detail Files

- `remaking-case-teaser.md` — 16 s ASCII teaser's measured tables (card-wall cylinder fit, ring, ASCII beam, slash,
  type weight, perspective card, glyph masks, lens halo, ring speed, scan lines) with score changes. Open with
  `muse.read` when a similar shot needs the numbers behind a rule.
- `remaking-case-3d-voxel.md` — 64 s voxel film rounds 1-7: camera track, set, night, Jev tracks/locks,
  opening/dive/fall/meadow, director's reading. Open with `muse.read` for evidence behind a camera or lock rule.
- `remaking-case-3d-voxel-2.md` — rounds 8-13: detail, colour, desk hop, carried lens, Blender experiment and
  look transfer, speed per window, final summary. Open with `muse.read` for colour/renderer evidence.
- `remaking-case-typography.md` — 83 s Su Shi （定风波） typography film, eight rounds: type families/ink sizes,
  particles, producer's and motion designer's reviews, night set and sea, summary and left-as-is. Open with
  `muse.read` for evidence behind a type, particle or review rule, or before reworking a similar flat film.
