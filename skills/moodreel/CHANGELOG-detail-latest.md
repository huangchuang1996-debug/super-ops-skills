# Changelog detail — latest unreleased work

Exact entries, newest first. Entries stand as written; a later entry wins over an earlier one, and this file is newer than `CHANGELOG-detail-remake-rounds.md` and `CHANGELOG-detail-foundations.md`. Current state is in `CHANGELOG-detail.md`; open this for a number, calibration, test bound, or reason.

## Unreleased · Documentation

- Both homepages now open with [three reference/remake comparisons](docs/assets/remakes/README.md), with animated previews, full films with sound and a 26-second highlights reel.

- The [English](README.md) and [Chinese](README.zh-CN.md) READMEs feature an original looping cover and excerpts from two example films. The quickstart walks through rendering and measuring *First Light*. The [workflow guide](docs/workflows.md) keeps the detailed production and evaluation instructions.

## Unreleased: compare reads the same frames from the same pictures

- `moodreel compare` (and `moodreel measure`'s shot reading) now take frame k of a window as the picture on screen at
  t0 + k / 30 (`moodreel.video.window`). They used ffmpeg's own seek and resampling (-ss before -i, -t, the fps
  filter's defaults), and where that resampling started depended on the file: the same pictures with and without an
  audio track came out one 30 fps step apart at 23 of 38 window starts tried, which moved a window's score (one window
  of a 77 s remake read 0.640 with its soundtrack and 0.587 without).
- Motion is measured on every pair of neighbouring frames, not every other one. At 30 fps a 24 fps film repeats a
  frame every fifth step and a drawing on twos changes every 2.5 steps, so every other pair caught a change or missed
  it whole by where the window began: a single jump read 0.12 or 0.00 from starts a frame apart. On eight windows of
  the same remake, starting a window a third of a frame later moved its score by up to 0.244 before and 0.045 now.
- Scores computed before this change are not comparable with new ones: recompute a previous pass before reading the
  difference (`--against`).

## Unreleased: 3DCodeVerse's showcase engine in kit/3dcv, non-commercial

- `kit/3dcv/`: the look engine and shot runtime of 3DCodeVerse's awesome showcase, ported from round r02 of its
  film's code and kept under the showcase's licence, CC BY-NC-SA 4.0.
  - **The modules.** `look.js`: a ramp material that follows the scene's first directional light, its stipple
    anchored to the surface, tuned presets, a graded sky dome and the env every material shares. `post.js`: `Post`,
    a supersampled HDR chain (tinted SSAO, depth of field, motion smear, bloom, lens, an optional Kuwahara pass,
    grain weighted by tone). `paint.js`: seeded painted textures. `text.js`: stroke lettering without fonts.
    `util.js`: seeded random numbers, eases, keyframe tracks, splines and camera rigs. Below a new header and the
    three.js import, `look.js`, `post.js`, `paint.js` and `util.js` are the source line for line; `text.js` also
    has neutral default words where a film's on-screen words were.
  - **The adapter**, `film({ width, height, ss, shots, extras, query })` in `stage.js`, in place of the showcase's
    page boot: shot modules (`{ id, frames, hold, ss, init(ctx), render(ctx, n) }`, global frames at 24 fps) mounted
    in `stage()` through `prepare` and `draw`, each with its own ctx, scene and camera, sharing one renderer on a
    canvas kept off the page and one `Post` per supersampling factor. The state a shot's init leaves in the look env
    and the renderer is kept and put back before each of its frames, and every init starts from the same first
    state. `hold: 2` draws on twos while the grain's `flicker` share moves on every output frame; a `render` that
    returns a Promise throws, since the stage renders synchronously; the page needs no import map.
    - Tested (tests/test_3dcv.py, on a throwaway film): a frame the same pixel for pixel rendered twice in a row,
      after a shot that changes the env and the renderer, and in a film without that shot; a shot's tone mapping,
      exposure, shadows, haze and tint not left to the next; on twos, frames 26 and 27 identical with `flicker: 0`,
      a held pair at `flicker: 0.3` between 0.02 and 2 levels apart on average with the subject in place, and the
      next drawing more than 8 px on; the grain's fine spread on mid-grey above 2 levels and over three times that
      on near-white; a painted texture the same for the same seed and different for another; one renderer, one
      `Post` per supersampling factor, and the stage's canvas still the only one on the page.
  - **The licence.** CC BY-NC-SA 4.0, as the showcase: non-commercial, credited, adaptations under the same terms.
    Each file's header names its source file, round, git blob and changes; `kit/3dcv/LICENSE` lists them all, and
    `kit/3dcv/README.md` (in Chinese) documents the API. The rest of the repository stays MIT and takes no code from
    kit/3dcv.
- `moodreel film new ... --with 3dcv`: kit/3dcv is now left out of new films unless asked for. With the option, the film
  gets the folder with its LICENSE (not its README), three.js beside it when the style has none, and a CREDITS line
  naming the source and CC BY-NC-SA 4.0 and saying the film is for non-commercial use only. `moodreel wall make`
  never includes it. An unknown part (`--with` takes `3dcv` only) stops before anything is written.
- `moodreel film check` and `film deliver` put a missing three.js back for a film that imports kit/3dcv, which
  reaches three.js through kit/three.js without naming it in the film's own files.
- The help of every `--shots` option (compare, origin, diff, review, camera, look, direct and the rest) now says it
  takes a JSON file of windows; it read "windows as JSON", and a JSON string passed there fails to open.
- Docs: the licence boundary and the acknowledgement in both READMEs, a 3DCodeVerse section in `NOTICE`, a `3dcv/`
  row in kit/README.md, and "The showcase's own engine: kit/3dcv" in drawing.md (when to use it rather than look3d
  and post3d, shots inside `stage()`, the shot module, one frame clock at 24 fps, on twos, the licence).

## Unreleased: an illustrated look for three.js, and characters carved from distance fields

- `kit/look3d.js`: a colour-ramp material for three.js, and the clock of the drawings.
  - **`ramp()`** reads no lights. A surface takes `shade`, `mid` or `lit` by how far it turns to a light direction,
    through wrapped diffuse: exactly `shade` at d = 0 and `lit` at d = 1, the steps `softness` wide, blended in
    gamma 2. On top: a terminator accent, a form shade on the side turned away, and a stipple on a lattice fixed in
    the object's rest-pose space, one output pixel across, each dot about one step along the ramp. A `boil` share of
    the dots is redrawn on each new drawing; `side` shades a sheet from both sides. Skinned and instanced meshes take
    it.
    - Measured: the lit pole and the shadow side within ΔE2000 0.33 and 0.00 of their colours; the shade-to-mid step
      18, 56 and 104 px wide at softness 0.1, 0.3 and 0.6 on the test sphere; under a pan of 12 px a frame the dots
      follow the surface (NCC 1.000 aligned with the motion, 0.001 aligned with the screen).
  - **`setFrame`, `frameOf`, `held`**: one frame number for every ramp material; `held(t, fps, hold)` is the time of
    the drawing on screen, for characters on twos under a camera on ones.
  - **`guard(renderer)`**: a shader that fails to compile throws, with its log and the lines it names, where three.js
    only logs it and draws black. A broken line of GLSL now fails `render.mjs still` with the compile log.
- `kit/post3d.js`: `chain(renderer, opts)`, the painterly finish in one call a frame.
  - Tinted occlusion from depth in two rings (`ao`, `aoTint`, `aoRadius`), thin-lens depth of field (`dof`), bloom in
    six levels that keeps its colour (`bloom`, `bloomThreshold`), a shoulder that keeps hue, a vignette, grain weighted
    by tone (`grain`, `grainSize`, `flicker`) and an airbrush mottle. With every pass off it is the plain render, pixel
    for pixel. It steps the ramps' stipple and its own grain on its `hold`; `draw.opts` regrades between frames (a
    shot's own grade), `draw.dispose()` frees its targets, and `POST3D` holds the defaults.
    - Measured: 1080p with every pass on, 7.7 ms a frame (median over 24 frames, 6.9 to 13.2, headless Chrome); with
      `hold: 2`, frames 2k and 2k + 1 of a still scene identical and the next drawing 4.46 levels off on average; the
      grain's spread 8.41 levels in the mid tones, 6.08 in the shadows, 1.37 in the highlights; the same frame rendered
      in two browsers identical.
- `moodreel.model3d` and `moodreel model build|check|sheet`: characters carved from signed distance fields (SDF).
  - **A spec** is a Python module: NAME, BONES, PARTS (each part a field from `sdf`: spheres, capsules, tapered limbs,
    ellipsoids, rounded boxes, cylinders, tori, placed and smooth-blended), POSES, COLLIDE, and optionally LANDMARKS,
    MATERIALS and EXPRESSIONS. The built-in `mannequin` (1.72 m, 33 parts; stand, walk and write) is the one to copy.
  - **`moodreel model build`**: surface nets with one vertex per piece of surface in each cell, so every mesh closes;
    the vertices pulled onto the surface by Newton steps and the normals taken from the field's gradient; skin weights
    per part, or handed across a joint (`along`); `<NAME>.json` beside `<NAME>.bin`.
    - Measured: a sphere's vertices within 1.03e-12 m of its surface and its normals exact; a sphere, a capsule and a
      smooth union each closed with an Euler characteristic of 2; the mannequin's 33 parts (146,540 vertices) in 0.48 s.
  - **`moodreel model check`**: JSON with each part closed or not, the floating parts (parts within 2 mm touch,
    measured in each other's fields; every part outside the biggest touching group floats) and, for each pose, the
    deepest penetration of each COLLIDE pair, read in the second part's field in its bone's rest frame.
    - Measured: the mannequin closed with nothing floating; its left hand moved 5 cm along the forearm names the hand
      and its five fingers; an arm turned 30 mm into the torso reads 30.0 mm; stand, walk and write read 0.0 mm.
  - **`moodreel model sheet`**: views across, poses down, labelled, rendered in headless Chrome in plain clay at one
    scale with a ground line, and `sheet.json` with each cell's box. 4 views by 3 poses in 1.11 s, the same pixel for
    pixel on two runs.
- `kit/figure.js`: a built model in three.js, read with plain fetch and typed arrays, one skinned mesh per part on one
  skeleton; `setPose`, `setExpression`, `reach` (two-bone IK), `aimHead`, `attach`, and `setMaterial` or
  `load(url, { material })` for any material per part or material name, with `fig.materials` holding the spec's
  MATERIALS.
  - Measured: the same 146,540 vertices and bounding box as the json (to 1.4e-17 m); posed in the browser it matches
    `moodreel.model3d.skin` to 4.4e-16 m over 5,879 vertices; `reach` lands the wrist on a point at 85 % of the arm's
    length to 0.00 mm.
- `drawing.md`, "An illustrated 3D film": the ramp, the finish, a grade per shot, on twos, SDF specs, the three model
  commands, proportions in units of one feature. `remaking.md`: a painted 3D film in order (the look engine, the
  characters, the shots). kit/README.md, SKILL.md and both READMEs. The look, the SDF figures and the spatial checks
  are ideas from 3DCodeVerse, credited in the README; none of its code.

## Unreleased: how it was made, and the remake frame by frame

- `moodreel origin <video>`: how each shot was made, before anything is rebuilt.
  - **Cuts to the frame** (`moodreel.check.cutlist`). A cut is a frame its predecessor can't predict through optical
    flow, standing out against its neighbours and against the steps two and three frames away (animation on twos
    changes as much there). A still that changes once, and a cut between two shots of one set under other light, count
    too; a change that comes back within two frames is a flash; fades and dissolves are kept apart.
    - Measured: 11 of 11 hard cuts in the motion bench's clean films, none extra; 10 of 11 in its degraded copies; 11
      of 12 in a 77 s painted 3D film (whose 21 scene windows held only 12 cuts), none extra; 3.6 s for that film.
  - **Each shot**: how much holds still; the camera's move and what moves on top of it, each on ones, twos or threes;
    texture read after a median; how smoothly the camera travels. From these a kind (graphics, render_3d, footage,
    still_pan, hold) and a route (canvas, three, three+assets, footage, still-pan, hold), in origin.json and ORIGIN.md
    with a strip per shot.
    - Measured on labelled films (code films, 3D renders, generated and filmed video): 92.6 % of the time right on the
      set the rules were read from, 86.3 % on a held-out set; it read 4 of 5 shots of the painted 3D film as a
      subject on twos, and none of our three.js remake's.
    - Filmed and generated footage look alike to numbers; the strips are there for the eye.
- `moodreel diff <reference> <remake>`: the remake frame by frame, as a list to fix.
  - Every cut matched on its frame (late, early, missed with what the remake does instead, or extra), both lengths,
    how late the sound runs (onset envelopes cross-correlated), black, flat or frozen stretches, and the six worst
    moments with the failing cell beside the reference's (DIFF.md, worst.jpg).
  - On a remake with five planted faults it named all five on their frames (a cut 12 frames late, a cut turned into a
    dissolve, ten black frames, the sound 120 ms late, half a second short) and nothing else.
  - `moodreel pass` writes it every pass.
- remaking.md: a first step (how was it made, and which renderer), the frame-exact rules (times as frames, graphics set
  on their frame, consecutive frames at every change, type sized from its ink, captions switched where their band is,
  motion blur, grain matched by look, one check at the end), and windows are not cuts. Ideas from rea-video and
  HyperFrames' reverse-any-video skill, credited in the README; none of their code.

## Unreleased: the social wall (社媒口碑墙)

- `moodreel wall search <product>`, `wall record <dir> --pick …`, `wall make <dir>`: a word-of-mouth wall, a product's
  real posts as cards on a 4K wall in perspective, made from one sentence.
  - **Search.** YouTube and Bilibili, which need no login. Only posts that name the product in their title, description
    or tags are kept. The search writes a numbered contact sheet and `CANDIDATES.md`, and flags the product's own
    account (官方), an uploader's no-reprint mark (禁止转载) and a post that says it is paid for (推广). It gets a Short's
    author through oEmbed.
  - **Pick and record.** Only the posts the user picks are recorded, each as its platform shows it, in a window sized
    for a 4K card (a video's page at a phone's width).
    - A failed page gets a second try, and each run's result is logged in `record.json`.
    - Recording a card again replaces it where it stands.
    - `--at` starts the video past an intro.
  - **Make.** Every card goes into `media/` and CREDITS with its author and link.
  - **Manners.** The browser loads one page at a time, never signs in, and stops at a bot check or a sign-in.
- `kit/wall.js`: the template, measured off a 5.5 s 4K template film.
  - **Look.** A black ground with a 96 px grid, and a condensed, slanted title line.
  - **Wall.** Rows of one height in CSS-like perspective (3000 px).
  - **Camera.** The wall turns 10.3° and comes round at 0.73° a second while it grows 0.66 % a second.
  - **Entrance.** A card every 35 ms, each fading in over 0.467 s (ease-out quart).
  - **Fit.** Checked against grey stand-ins of the reference's cards: every card within a few pixels through the clip,
    the title within 5 px, the grid exact, every fade frame for frame.
  - **Layout.** It picks the number of rows that makes the cards largest within a 3000 × 1389 box, which keeps the
    reference's margins.
- `references/produce/social-wall.md`: the flow, the rules, the template's values and how they were checked. SKILL.md
  now triggers on 口碑墙.

## Unreleased: open source

- The repository is public on GitHub ([gnipbao/moodreel](https://github.com/gnipbao/moodreel), MIT), with its full
  history.
- `CONTRIBUTING.md`: the setup, the ground rules (a film is a function of time, every number has a source, grammar
  not content, openly licensed assets, generated folders, no keys), and what a pull request carries. The READMEs link
  to it and start "Try it" from a clone.
- `pyproject.toml` and `package.json` name the repository; pyproject names the author.
- Signal Plates: its reference was another project's film (mexicat/pdoom-video, MIT), not the user's own work.
  - The intake and style.json now record it as `web`.
  - Its contact sheet leaves the pack, which keeps a reference sheet only for the user's own work.
  - Two evidence files no longer carry a local scratch path.

## Unreleased: Ink Chronicle, the third distilled pack

- `packs/east-asian-traditions/ink-chronicle`: Ink Chronicle · 墨字列传, distilled from the typography remake (Su Shi,
  定风波) through the three gates, the first style packed under the free-scenes rule: a kit of primitives only (type
  as matter, marks for any shape, a space to stage type in), a style frame of a gorge made of Tang verse, and a 26.7 s
  demo, 黄河, every scene invented for the river (scene-check: 25 of 26 frames new compositions, none copied).
- Fonts too large for the repository stay out of it: a pack names them in `kit/fonts/fetch.sh` (file, publisher's
  URL, sha256) and ignores them in `kit/fonts/.gitignore`; `demo/build.sh` fetches what is missing and refuses a file
  that isn't the approved one. The pack README names them, and `scripts/packs.py install` says when they are missing.
  Ink Chronicle's three CJK faces (74 MB) are fetched this way.
- `moodreel film new`: a style's fonts are credited from every `OFL*.txt` in its `kit/fonts` (one per family, or one
  OFL.txt), so a film in a style whose families each carry their own licence lists them all.
- `kit-and-scenes.md`, `writing-style-md.md`: the inventory includes the reference's closing image, and STYLE.md §11's
  example openings and endings are scenes too: none from the inventory.

## Unreleased: free scenes in distilled styles

- A distilled style carries its signature, not its reference's scenes. ANALYSIS.md inventories the reference's set
  pieces (what it staged to say its own things) as content; the kit holds primitives (materials, marks, type
  behaviours, the signature move, a staging space) and the set pieces go to `studies/`, which isn't packed; STYLE.md
  §6 and §8 are principles with the reference's uses as examples, and §10 lists the primitives. The demo and every film
  in the style invent their scenes. `references/distill/kit-and-scenes.md`; SKILL.md's distil and produce steps; the
  §6, §8 and §10 rows of `writing-style-md.md`.
- `moodreel scene-check <project> <film or stills>`: each frame's composition (its luma at 96×54, band-passed between
  blurs of 1.5 and 8 px) against every reference frame every 0.5 s; copies (0.70 and over) fail, close ones (0.55 to
  0.70) are leads to look at, near-blank frames aren't judged. Calibrated on the typography remake (42 % of frames
  copies) against its first demo (4 %), the voxel film and the ASCII glitch demo (none). It sees compositions, not
  ideas: the inventory is still read against the film.
- `moodreel motion-check`: a film's pace (holds, shot lengths, density) is its own, reported as advice and not failed;
  the style's character (durations, eases, overshoot, stagger, stepping, transitions) is still checked.
