# 3D orbit audit details

Open with muse.read when running or fixing the orbit audit. Companion to references/3d.md, "Orbit audit".

`node build.mjs --audit` runs kit audit, then `TA.orbitOrExit(T, R, P, options)`, prints one line per check and ends `turn audit passed` or `turn audit failed: n problems` (exit 1). Only full run ends `turn audit passed`: `only` ends `turn audit partial: no problems in what ran (n lines skipped by only)`, quick ends `turn audit quick: no problems in what ran (quick run, undersampled: the full run is the proof)`.

Options: `sweep: { at(x), from, to, frame }` (turn), `clips: [{ name, at(t), from, to, frame }]` (gestures, break-apart: every frame 60fps), `poses` (extra states), `crowd: [[route, part]…]` (pairs exempt from crowding, after looked), `cover`, `fittings: [[route, from, to]]` (stretches inside fitting, exempt from endon), `quick` (≈10× fewer states, iteration), `only: ["order","rigid","swept","posed","routes","coverage","continuity","depth"]` (unknown name throws), `log`. Example takes `--quick`, `--only=a,b`, `--verbose`. `only` runs: order→`unseparated,cycles,forced,swaps`; routes→`folds,self,crowding,endon`; depth→`depth,layers`; others own line. `separation` always runs. Line not run prints `skipped`.

## Time and iteration

Orbit audit slow, time grows parts × states. Measured 28-part desk fan (one turn, one hinge, one clip): `--quick` 85s, full 17 minutes. Example scene several minutes; budget ~30–40s per part full run. Past 10-minute shell timeout:
1. Iterate `--quick --only=…` on lines fixing.
2. `--quick` alone before final. Undersamples: checked 100 halving candidates vs 800 full and missed 20 continuity failures full found.
3. Final full run background (`node build.mjs --audit > audit.txt 2>&1 &`), read when ends. Only that run's `turn audit passed` counts.

## Lines

| Line | Fails on | Fix |
|---|---|---|
| `separation` | Same-group pair no plane (margin < −0.08) | Split, flat, or flush contact |
| `unseparated` | Cross-group pair interpenetrating while hulls overlap; framed plane state breaks | Fix contact/motion; add motion to `poses()` |
| `cycles` | Cycle among overlapping parts some state; prints parts, state range, split plane (cycle edge largest margin) | `T.split` that part on that plane |
| `forced` | Runtime forced pick | As cycles |
| `swaps` | Two overlapping parts swap order while overlapping >0.25px² (0.5px² pair built flush, margin <0.05: instant contact plane edge-on true overlap line, drawn curves leave sliver ~0.1px wide) | Look first: `drive.mjs page.html '[["orbit","swap.png",θ−0.3,θ+0.2,0.1,null,6,[x,y,w,h]]]'` (θ from line; region round pair CSS px plate, scale 6). Something appears/vanishes one step drawing bug, not order bug. Engines before 2026-10-06 drew round one `"dome"` end shorter than radius with wedge behind flat end, vanished when end edge-on: copy current `turn.mjs`. Clean swap sane order both sides (`__isoTurn.order`) wrong plane: report part pair and θ |
| `layers` | Static item wrong side live part (ray-cast) | Move or split (references/3d.md, "Static layers and shaders") |
| `rigid` | Kit clearances, terminals, supports, solid clearances at rest | As kit audit. `support loose` every part hinged group: nothing touches parent (knuckle disc, binding part rules). `terminal … from X`: route starts port face, not mount (T.tube row). `clearance … × stand.bench`: bench cable without `touch` (static layers) |
| `swept` | Static shape inside turn group's swept envelope | Move out cylinder |
| `posed` | Shapes different groups (and moving live × static) through each other sampled state | Motion or geometry |
| `folds`, `self`, `endon` | Live routes every angle and posed state | Binding part rules (bend radius with pitch range, hinge chains) |
| `crowding` | Live route end/bend lands outline slender solid (rod, post, stem) some angle | Line parallel turning rod crosses rod outline some angle whatever offset, can't design out. Look angles it names (`["turn",θ]` and 4× shot), if reads separate parts list pair `crowd: [["cable.a","yaw.stem"]]`, or route inside rod. Line not parallel: approach across rod |
| `coverage` | Part recorded shape <60% drawing | Record true shape |
| `depth` | Ray-cast oracle disagrees engine order | Report it |
| `continuity` | Per 0.05°: tone step >1/16 band, birth >2px², dot α step >0.01, faded α step >1/32+0.005, outline motion >1.5·ω·Δθ+0.05px; halving test | Detail stops: fade it. Part outline/face boundary jumps one step: find angle orbit sheet 0.1°; plain kit primitive engine bug, report part and θ. `--quick` undersamples: only full run counts |

Halving test re-emits each candidate step at ½,¼,⅛ itself exact coords, rasterises frames 4× (jittered samples 8 sub-scanlines), measures pixels change owner weighted tone. Smooth change halves with step; jump doesn't. Step discontinuity when stays >60% each halving and still ≥2 tone·px² at ⅛, measured 4× and again 16×: step fails 4× fails only if also fails 16×. Measured page rounded paths instead, every long edge floor ~length×0.01px never shrinks; floor flagged large flat faces before switch exact coords. Every line planted fault fails it (`3d/engine/plants.mjs` in build session: sunk pad, pinwheel three tilted sticks, vertical-plane fibre bend, tube at 30°, stopped rib row).
