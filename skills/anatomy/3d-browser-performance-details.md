# 3D browser checks and performance details

Open with muse.read when verifying a turning figure in browser or tuning budget. Companion to references/3d.md, "Browser checks and performance".

## Browser checks

```sh
node examples/turning-dial/build.mjs --light --verify           # writes turning-dial-verify-light.html
node scripts/turn-check.mjs examples/turning-dial/build.mjs --fidelity
node scripts/turn-check.mjs page-verify.html --order --step 1
node scripts/turn-check.mjs page-verify.html --order --states clip.json
node scripts/turn-check.mjs page.html --pops --no-webgl --step 1 --out shots/pops
node scripts/turn-check.mjs page.html --lines                    # and dark page
node scripts/turn-check.mjs page.html --perf --width 1440
node scripts/turn-check.mjs page.html --perf --width 390 --throttle 4
node scripts/turn-bench.mjs examples/turning-dial/build.mjs
node scripts/drive.mjs page.html '[["turn", 37], ["shot", "a.png"], ["orbit", "orbit.png", 0, 345, 15]]'
```

- `--fidelity` (Node): prisms against `k.extrude`/`G.prismOf` (outline, top, faces each ≤0.06px), rounds/lathes against `G.lathe(…, smooth)` (outline ≤0.05px against kit drawn 10×, bands ≤0.5px; line also prints outline against kit own paths, round 0.1px, so 0.08–0.13px expected not judged), tubes against `tubePieces` (0.05px), at P′(θ). Control: one prism drawn 2° off must fail.
- `--order`: recorded shapes WebGL z-buffer against DOM painter fills, 2×; live pair 4+ interior pixels fails. Control: each live layer reversed ≥1000px. Static×live mismatches listed (static recorded shapes often stand-ins, slab plate window). `--part name` prints part footprint both images. `--step` sweeps first turn group only, every other group rest: hinge/slide/clip needs `--states`.
- `--pops`: first difference (θ→θ+0.02°, two erosions) and second difference (0.1°, |2b−a−c|>56, or >6 flat pixels, one erosion; core 6px fails). Control: largest part hidden one frame. `--out dir` saves first core frames. With `--states`, consecutive entries neighbouring frames only first difference runs, list must be one continuous path steps ~0.02°: 529 unrelated yaw×tilt poses gave 404 false failures; tilt sweep 1201 states 0.02° gave 0.
- `--states file.json`: list value objects instead angles. Write build module exports `follow` and clip functions:
  ```js
  import { writeFileSync } from "node:fs";
  import { follow, nodAt } from "./build.mjs";
  const at = (t) => follow({ yaw: 20 + 30 * t, tilt: nodAt(t) });
  writeFileSync("clip.json", JSON.stringify(Array.from({ length: 241 }, (_, i) => at(i / 60))));
  writeFileSync("tilt-path.json", JSON.stringify(Array.from({ length: 1201 }, (_, i) => follow({ yaw: 30, tilt: -12 + i * 0.02 }))));
  ```
  `clip.json` (every 60fps frame clip) for `--order`; `tilt-path.json` (one hinge swept 0.02°) for `--pops`. Run `--pops` one path per hinge, turn angle hinge parts overlap most.

## Performance

Measured `turn-bench` (Node CPU) and `turn-check --perf` (browser, 240 frames at 1.1°).

What part costs: `turn-bench` Node time per part kind. Prism units (one live prism ~0.03–0.04ms/frame build machine):

| Kind | Cost | Kind | Cost |
|---|---|---|---|
| `fixed` (vertical rounds, plain balls) | 0.5 | `round` | 2.5–4 |
| `prism` | 1 | `ball` with flats | 8–10 |
| tube chunk | 2–3 | `lathe` | ~25 |

Figure weight sum. Small ≤~50 (few dozen parts, mostly prisms/fixed); dense ≤~230. Desk fan (28 parts: 6 prisms,7 fixed,5 tube chunks,8 rounds,2 balls flats) weighs ~65, measured 1.6–1.9ms Node/frame and 6.0ms browser task 1440, over small line mostly balls. Turning dial (88 parts,42 rounds,one lathe) weighs ~225 measures 6.4–7.2ms. Ball flats right part domed end rim landing (binding part rules), costs nine prisms; plain ball/vertical round fixed nearly free. Times vary machine/load: compare kinds one run, measure own figure.

| Measure | Small (weight ≤50) | Dense (weight ≤230) |
|---|---|---|
| Node CPU/frame | ≤2ms | ≤7ms |
| Browser main-thread 1440 DPR2 | ≤6ms | ≤13ms (60fps) |
| Main thread 390 DPR3 4×CPU | ≤16ms | ≤33ms (30fps) |
| `data.turn` JSON | | ≤250KB |

Levers in order:
1. `fixed` every vertical-axis turned part and plain sphere (automatic).
2. Planes every set lines/text face; upright prism tops one matrix.
3. Small parts sample device pixels: rings/caps/domes part <30px round take 12–16 samples, never large-part minimums.
4. Framed planes and relative-pose cache (automatic): cross-group pairs cost nothing groups keep relative pose (pure turntable turn), pairs motion build sampled framed planes.
5. Adaptive half rate (figure loop): EMA `controller.set(...)` time; >14ms render live layers alternate frames (time motion unchanged), <9ms every frame again (`stress.mjs` loop).
6. Detail by speed (opt-in): `controller.set(values,{detail})` detail=`settle(1−smoothstep(120,240,|ω|°/s),0.25s)`: faded lines, ribs, dots scale skipped <0.01. Outlines/tones never reduced.

Authoring rules budget: ~150–250 live parts per moving group; small details as `details` (dots,rings,bolts) rather than parts; static clutter static art; one live layer per independently moving region; tubes chunked 6 few chunks bends allow. Measured example/stress skill build notes; 380-part flexing hand this machine 30fps figure 1440 half-rate lever, not 60fps.
