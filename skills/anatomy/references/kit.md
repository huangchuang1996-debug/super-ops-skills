# Kit API

Everything is in `kit/iso-kit.ts`, with the same API in `kit/iso-kit.mjs`. World coordinates are `[x, y, z]`, with x and y on the floor and z up, in units of about 1 px. Screen coordinates are `[sx, sy]` in the SVG viewBox. Paths come back as SVG `d` strings, rounded to 0.1.

## Contents
1. Types
2. Camera
3. Solids
4. Lines on faces
5. Parts library
6. Moving things
7. SVG strings (framework-free)
8. Card and page
9. React components
10. Round parts on any axis (`kit/lathe.mjs`)
11. Pipes, tubes and cables (`kit/tube.mjs`)
12. The audit (`kit/audit.mjs`)
13. The WebGL layer (`kit/gl.mjs`)
14. Tools
15. Turning groups (`kit/turn.mjs`, `turn-build.mjs`, `turn-audit.mjs`)

## 1. Types
```ts
type Flat = [number, number];            // screen point
type Point3 = [number, number, number];  // world point
type Plane = [number, number];           // floor point (x, y)
interface Plan { x: number; y: number; w: number; d: number; r: number }   // rounded rectangle on the floor
interface Projection { origin: Flat; scale: number; azimuth?: number; elevation?: number }
interface SolidPaths { fill; outline; crease; top; shades: string[4]; bevel?; seamless? }
type Tone = "hi" | "mid" | "lo" | "faint";
type LineTone = Tone | "lit" | "red" | "green" | "blue";
```

## 2. Camera
| Function | What it does |
|---|---|
| `fitProjection(points: Point3[], width, height, { pad = 24, headroom = 0, azimuth = 45, elevation = 30 })` | A projection that centres and fits these points in the viewBox. Pass every extreme point, such as `boxCorners(plan, z0, z1)` and the tallest tip. |
| `iso(point, P)` | World to screen. |
| `depthOf(point, P)` | Larger means nearer the viewer. Sort ascending to paint back to front. |
| `towardViewer(P)` | The floor direction pointing at the viewer, `[cos a, sin a]`. Faces whose normal points this way are visible. |
| `screenRise(h, P)` | How many screen px a height of `h` covers. |
| `cameraOf(P)` | The raw sines and cosines. |

## 3. Solids
All solids are prisms: a floor outline extruded straight up.

| Function | What it does |
|---|---|
| `slabOf(plan, z, h, P, steps = 8, bevel = 0)` | A rounded box. `steps` is the points per corner (2–4 for small parts, 8–10 for large rounded ones). `bevel` (0.3–1.6) adds a highlight line inset on the top along the visible edges, running into the silhouette corners. |
| `cylinder(cx, cy, r, z, h, P, steps = 32, bevel = 0)` | A round post, puck, foot, knob or pad. Use 16–20 steps for small ones and 56–72 for big discs. |
| `extrude(ring: Plane[], z, h, P, { convex = true, bevel })` | Any floor outline. For concave outlines pass `convex: false` (the fill becomes faces rather than a hull). |
| `ringOf(plan, steps)` | A rounded-rectangle outline as points. |
| `roundedPlan(plan, steps)` | The same thing. |
| `circleRing(cx, cy, r, steps)` | A circle outline as points. |
| `insetPlan(plan, by)` | Shrinks a plan (use a negative `by` to grow it). Keeps the radius sensible. |
| `corners(plan, inset)` | Four floor points inset from the corners, for feet and screws. |
| `boxCorners(plan, z0, z1)` | The eight corners, for `fitProjection`. |
| `haloOf(plan, z, h, P)` | A fill path for a soft shadow: `<path class="iso-halo" d=…>`. |

What a `SolidPaths` contains:
- `fill`: paper-coloured, it hides whatever is behind.
- `shades[0..3]`: visible sides, bucketed by how they face the light.
- `top`: the top face, lighter.
- `crease`: where top meets the visible sides.
- `bevel`: optional.
- `outline`: the silhouette.

`solidSvg` and `<Solid>` paint them in that order.

## 4. Lines on faces
| Function | What it draws |
|---|---|
| `onTop(points: Plane[], z, P, closed?)` | A polyline on a horizontal face. |
| `lineOnTop(a, b, z, P)` | One segment on a horizontal face. |
| `planOutline(plan, z, P, steps)` | A rounded-rectangle outline on a face, used for grooves and inlays (`insetPlan`). |
| `ring(cx, cy, r, z, P, steps)` | A circle on a face, used for screw rings, bezels and seats. |
| `segment(a, b, P)` | Any 3D segment. |
| `rise(at, z0, z1, P)` | A vertical segment. |
| `pointsAt(points, P)` | Projects a list of points, for screw and rivet dots. |
| `dotGrid(x, y, cols, rows, gap, z, P)` | Projected perforations. |
| `topMatrix(at, z, P, along = "x")` | A transform that lays text flat on a top face, for `faceTextSvg`/`FaceText`. |
| `sideMatrix(at, z, P, "left" \| "right")` | The same, on a vertical face. |

## 5. Parts library
| Function | Returns |
|---|---|
| `knurl(cx, cy, r, z0, z1, count, P, inset = 0.4)` | Vertical lines on the visible half of a cylinder. |
| `sideArc(cx, cy, r, z, P, steps)` | The visible front half of a horizontal circle on a cylinder side: seams and bands. |
| `sideSeam(plan, z, P, steps = 8)` | The visible near half of the rounded plan at height `z`, wrapping its corners and ending exactly on the slab's vertical silhouette edges. Pass the slab's own `steps`, and draw it as the slab's `inner`. For weld beads, bands, lid seams or trim lines on a box: never a `segment` inset from the corners. |
| `ringSeam(ring, z, P)` | `sideSeam` for any floor outline (the ring you gave `extrude`). |
| `sideRing(center: Point3, r, "x" \| "y", P)` | A circle on a vertical face: bores, rod ends, lenses. |
| `coil(from, to, [cy, cz], r, turns, "x" \| "y", P)` | `{ back, front }` spring halves, so you can paint back → rod → front. |
| `topTicks(from, to, step, every, edge, z, [minor, major], P, axis)` | `{ minor, major }` ruler ticks on a top face, growing from the line `edge` in +y (or +x). |
| `sideTicks(from, to, step, every, face, top, [minor, major], P, axis)` | Ticks hanging down a vertical face. |
| `radialTicks(cx, cy, r, count, every, z, [minor, major], P, from = 0, span = 2π)` | Dial and turntable ticks. Angle 0 points to −y, increasing clockwise as seen from above. |

## 6. Moving things
| Function | What it does |
|---|---|
| `translateAlong(P, [dx, dy, dz])` | A `"translate(x y)"` string that moves a pre-built group by a world offset. Use it for carriages, drawers, plungers and lifts. |
| `holdStill(element, [dx, dy])` | Gives every `[data-hold]` element inside `element` the opposite translate, so a clip stays put while the group moves. Call with the same offset whenever you move an item holding a `G.rodOut` clip. |
| `axisVector(P, [1, 0, 0])` | The screen vector of one world unit. Use it to turn pointer movement into world movement. |

Rotations about z can't be done with a screen transform: rebuild the rotating paths for each frame or step. That is cheap for a needle, a pointer or a small part.

## 7. SVG strings (framework-free)
| Function | Notes |
|---|---|
| `solidSvg(paths, { tone = "hi", crease = "faint", halo, lit, flat, className, inner })` | When `paths.seamless` is set (smooth lathe shading, `sphereOf`), the group gets `data-seamless` and `ISO_CSS` strokes each tone region in its own colour, 0.4 wide, so abutting tone sheets show no hairline seams. `inner` is extra line markup placed just before the outline (`iso-edge`), for seams, weld lines and band lines that must sit under the silhouette stroke. |
| `lineSvg(d, { tone = "lo", dotted, dashed, flow, className, free })` | `flow` animates dashes; use it for things moving along a path. `free: true` (or `"start"`, `"end"`) writes `data-free`, telling `scripts/lines.mjs` an end is meant to stop on a bare face (printed-text rules, needle tails, pointer tips). Every other line end must land on something. |
| `dotsSvg(points, { size = 0.5, tone = "mid", pulse })` | A point may carry a third value, its opacity (`[x, y, 0.4]`), which is how `dotsOf(..., { fade })` fades a bolt circle out instead of stopping it. |
| `fadedSvg(list, style)` | Draws a set of lines that each carry an opacity, `[{ d, alpha }]` or `[d, alpha]`, as returned by `ribsOf(..., { fade })`. Lines are grouped by opacity in steps of 0.05, each group in one `<g opacity>`, and lines under 0.02 are dropped. Use it for any texture whose members fade one by one toward a limb: ribs, fins, knurls, rule lines. |
| `fadeLineSvg(points, { fade = [start, end], tone = "lo", className, stops = 6 })` | One line (screen points) that fades out over its first `start` and last `end` px instead of stopping (each ramp carries `data-free` on its faded end). Each ramp uses a `userSpaceOnUse` linear gradient along its chord (smoothstep in `stops` steps, colour from `var(--anatomy-<tone>)`); the middle is plain `lineSvg`. Use for texture lines ending mid-face: grooves running out, weld lines stopping short of a corner, rules on curved plates. Keep a ramp shorter than a quarter turn (gradient follows the chord). Gradient ids are a hash of the path, so the same line drawn twice shares one. |
| `wireSvg(from, to, { via = [], tone = "lo", dotted, dashed, flow, ends: "both" \| "from" \| "to" \| "none", size = 1.2 })` | A connector with terminal dots. |
| `faceTextSvg(transform, text, { size = 3, tone = "mid", anchor })` | |
| `groupSvg(children, { class, transform, "data-part": … })` | |
| `figureSvg({ width, height, label, body, standalone: false \| "dark" \| "light", className })` | The `<svg>`. `label` is the accessible description: say what the object is and what it shows. `className` is added to its class, which helps when you stack it under a canvas (`rt-back`, `rp-back`). |

## 8. Card and page
| Function | Notes |
|---|---|
| `plateHtml({ fig, title, hint, readout, keys: [{ mark, label }], caption, body })` | The card. `mark` is one of `raised`, `flat`, `lit`, `edge`, `dim`, `dotted`, `dashed`, `red`, `green`, `blue`. The readout element carries `data-readout`, so live code writes to it. |
| `pageHtml({ title, theme = "dark", body, script, width = 650 })` | A standalone document with `ISO_CSS` inlined. |
| `kitScript()` | From `scripts/inline-kit.mjs`. Prepend it to `script` so the page can call kit functions such as `lineOnTop` and `translateAlong` while animating. |
| `glScript()` | From `scripts/inline-kit.mjs`. The source of `kit/gl.mjs` (`GLSL_ISO`, `glCamera`, `glLayer`, `smooth`, `burst`, `settle`), to inline after `kitScript()` on a page with a shader: `script: kitScript() + glScript() + live`. It doesn't depend on the kit, so a page calling no kit function can inline it alone (the Raptor uses `glScript() + LIVE`). Everything is one module script, so live code must not redeclare `smooth`, `burst` or `settle`. |
| `turnScript()` | From `scripts/inline-kit.mjs`. The 3D runtime (`TURN`, `TURN_CSS`) with `export` stripped, for a page with live parts: `script: turnScript() + glScript() + live`. Internals are prefixed `t3`/`T3_`, so it inlines beside the kit and the WebGL layer. |
| `ISO_CSS` | All the styles. `kit/iso.css` is the same text. |

## 9. React components
From `kit/react/draw.tsx`, which is server-safe:

- `<Solid paths tone crease halo lit flat className inner />` (`inner` is line markup placed under the outline, as for `solidSvg`)
- `<Line d tone dotted dashed flow free />`
- `<Wire from to via tone dotted dashed flow ends size />`
- `<Dots points size tone pulse />` (a point may carry opacity as `[x, y, alpha]`, as for `dotsSvg`)
- `<FaceText transform size tone anchor>text</FaceText>`
- `<IsoFigure width height label>` …svg children… `</IsoFigure>`
- `<Plate fig title hint readout keys caption>` …figure… `</Plate>`

From `kit/react/live.tsx`, which is `"use client"`:

- `useReadout()` returns `{ anchor, say }`. Put `anchor` on your root element; `say(text)` writes the card's readout.
- `useLoop(tick: (dt, calm) => keepGoing, running)` runs a frame loop while `running` and while `tick` returns true. It returns `kick()` to restart it.
- `follow(current, target, dt, seconds, calm)` is exponential easing.
- `spring(state, target, dt, stiffness, damping, calm)` is a sub-stepped spring. It returns true when settled.
- `useEased(target, seconds)` returns an eased number as React state. Fine for small figures.
- `useInView(ref)`, `useStillness()`, `asksForStillness()`.
- `Stage` is the wrapper `IsoFigure` uses. It adds `data-inview` for CSS animations.

## 10. Round parts on any axis (`kit/lathe.mjs`)
Turns a profile around **any** axis; returns `SolidPaths`. Import: `import * as G from "../../kit/lathe.mjs"`. Frame `{ o, a, u, v }`: origin, unit axis, two unit radial directions. Point is `(s, r, angle)`. Meridian: `[s, r]` along axis; `[s, r, 1]` smooth ring. Rules in `kit-lathe-details.md`.

- `lathe(meridian, F, P, { steps, fill = "auto", hole, bevel, rims = "all", smooth = "auto", waist = 0.5 })` — solid of revolution.
- `solidOf(profile, F, P, options)` — closes profile to axis.
- `bandsOf(profile, cuts, F, P, { slope, radius, steps, rows = 6, rims = "none", fill = "auto", samples = 72 })` — curved body in bands.
- `disc(s0, s1, r, F, P, options)` — short cylinder.
- `ringBand(s0, s1, rIn, rOut, F, P, options)` — annulus.
- `sphereOf(centre, r, P, { steps = 48 })` — ball.
- `silhouetteOf(profile, F, P, { samples = 72, slope, radius })` — side edges.

Lines/dots: `arcOf`, `circleOf`, `ribsOf`, `rodOut`, `spokesOf`, `dotsOf`, `fadeOf`/`facingOf`. Paths: `fillet`, `resample`, `pathLength`, `cut`, `pointAlong`, `tangentAlong`, `spiral`, `arcPoints`. Vectors: `viewOf`, `lightOf`, `scaleOf`, `toneOf`, `bandOf`, `hullOf`, `runsOf`, `dot3`, `add3`, `sub3`, `mul3`, `len3`, `unit3`, `cross3`, `lerp3`. Other: `bandOfProfile`, `profileCurve`, `outlineOf`, `softOf`, `stepsFor`, `saddleOf`, `prismOf`/`stadium`, `frameAlong`/`frameOf`/`pointOf`/`radialOf`/`tangentOf`/`angleToward`, `silhouettePoints`. Signatures in `kit-lathe-details.md`.

**Bands**: use `bandsOf` for long curved bodies. Example in `kit-lathe-details.md`.

## 11. Pipes, tubes and cables (`kit/tube.mjs`)
```js
import { tubePieces, tubeSvg, runsOf, crossingsOf } from "../../kit/tube.mjs";
```

- `tubePieces(points3, radius, P, { maxLength = 30, spacing = 2.2, closed = false, breaks = [], gaps = [], caps = true, stripes = "auto", rings })` — splits route into chunks.
- `tubeSvg(piece, { tone = "hi" })` — one piece as `<g class="tb">`.
- `tubePieces(…, { rings: { pitch = 3, twist = 0, cross = false, fade = [0.1, 0.55], phase = 0, steps = 16, tone = "lo" } })` — braid/corrugation/tape texture.
- `runsOf(total, gaps)` — drawn `[from, to]` spans after gaps removed.
- `crossingsOf(points, centre, axis, radius)` — arc lengths where route crosses a clamp/collar disc.

Fills for `.tb-body`/`.tb-shine`/`.tb-shade` in `ISO_CSS`.

**Depth-sorting**: key each piece by `G.dot3(piece.mid, G.viewOf(P))`. Short pieces (`maxLength` 6–18) where pipe weaves; long (400) for flat rings. Examples in `kit-tubes-details.md`.

**Gap rule**: anything wrapping a pipe must gap it: `gaps: [[at - t/2, at + t/2]]`. Raptor's `pipe()` does this for flanges/bands/bellows/valve; `cable()` for clamps via `crossingsOf`. Pattern in `kit-tubes-details.md`.

## 12. The audit (`kit/audit.mjs`)
```js
import * as A from "../../kit/audit.mjs";
```
Hook: `recorder` → `put`/`route`/`solid` → `settle` → sort → `auditOrExit`. `node build.mjs --audit` exits non-zero on failure.

- `recorder(P, { order = [], spring = {}, ground = grounded })` → `{ items, solids, tubes, routes, put, solid, route, nameFor }`.
- `explodeStates(order, spring, { uniform = 10, stride = 4 })` → `{ depth, frames, apart }`.
- `settle(R, P, { states, skip = sameRun, ... })` runs `overlapsOf` + `orderKeys`, writes keys.
- `audit(R, P, { allow, crowd, cover, ground, frames, apart })` runs all checks.
- `auditOrExit(R, P, { flag = "--audit", argv, ... })` — with flag: audit, print, exit 1 on failure.

Checks: pipe through something, floating flange, part in air/sunk, route doubling back, bend on outline, dangling cable, wrong draw order. Raptor: 478 items, 1,119 states. Mechanics in `kit-audit-details.md`.
## 13. The WebGL layer (`kit/gl.mjs`)
Exports: `GLSL_ISO`, `GLSL_TURN`, `rayOf(vb)`, `pixelOf()`, `glCamera(P)`, `glLayer({ canvas, fragment, view, camera, uniforms = [], fixed = {}, extensions = [], maxRatio = 1.5, onError })`, `smooth(a, b, x)`, `burst(age, rise, fall)`, `settle(state, target, dt, seconds, calm = false)`. Table in `kit-gl-details.md`. `references/webgl.md` has full contract.
## 14. Tools
- `scripts/capture.mjs` — screenshots: desktop, phone, hover, keys, timed shots, 4× zooms, reduced motion, console check.
- `scripts/drive.mjs` — scripted sessions in headless Chrome: scroll, move, click, key, slow, until, eval, shots, contact sheets. `--no-webgl` checks SVG fallback. See `references/verify.md`.
- `scripts/lines.mjs` — line-end check: every texture line must end on stroke, dot, outline, or under later fill. `--out` rings failures; exits 1. See `references/verify.md`, "Line ends".
- `scripts/inline-kit.mjs` — `kitScript()`, `glScript()`, `turnScript()` return kit, WebGL layer, 3D runtime as script to inline.
- `scripts/drive.mjs` `["turn", value, group?]` — 3D: sets first turn group through `window.__isoTurn`, waits two frames.
- `scripts/drive.mjs` `["orbit", out.png, from, to, step, sel?, scale?, [x,y,w,h]?, columns?]` — 3D: contact sheet across angles, each frame labelled θ°. 15° full turn; 0.1° across order change; 1° across fold-prone bend.
- `scripts/turn-check.mjs` — 3D. `build.mjs --fidelity` (Node: prisms, rounds, lathes, tubes vs kit builders at P′(θ)); `page.html --order` (needs `--verify` build), `--pops`, `--lines`, `--perf`, `--states file.json`, `--part name`, `--out dir`. `references/3d.md`, section 14.
- `scripts/turn-bench.mjs` — 3D: `emit` and `order` CPU time in Node over 360 angles, per part kind (median of 7).

Table in `kit-tools-details.md`.

## 15. Turning groups (`kit/turn.mjs`, `turn-build.mjs`, `turn-audit.mjs`)
Optional 3D mode. `references/3d.md` is the guide; this is the reference.
```js
import { turning, separate, gjk } from "../../kit/turn-build.mjs";
import { TURN, TURN_CSS } from "../../kit/turn.mjs";
import * as TA from "../../kit/turn-audit.mjs";
```

`turning(P, { recorder, scale = 1 })` → `T` with `T.group`, `T.layer`, `T.prism`/`T.round`/`T.lathe`/`T.ball`/`T.tube`/`T.fixed`/`T.plane`/`T.billboard`/`T.split`, `T.build`. `TURN.mount` for runtime. `orbitOrExit` for audit. Tables in `kit-turn-details.md`.
## Detail Files

- `kit-lathe-details.md` — smooth-shading rules (Hermite slopes, analytic profiles, row splitting, the hand-typed-knot warning), the worked `bandsOf` example with the Raptor bell, and the full function tables for solids, lines/dots, paths and camera/vectors. Open it with `muse.read` when a turned part shows a staircase of tone blocks, a kinked outline at band joints, a `wobble` warning, or you need a full lathe signature.
- `kit-tubes-details.md` — full `tubePieces` chunk mechanics (stripe overhangs, cap stripes, closed-route wrap), depth-sorting by `piece.mid` with layer-splitting examples, and the Raptor `pipe()`/`cable()` patterns. Open it when a tube seam or notch shows at a joint, when a pipe weaves between parts and won't depth-sort, or when you build those helpers.
- `kit-audit-details.md` — audit internals: explode-state construction, `overlapsOf`/`orderKeys`/`depthOrder` mechanics, the exact rule behind every check (`clearances`, `mountsOf`, `looseEnds`, `supports`, `solidClearances`, `seats`, `selfOverlaps`, `wobble`, `folds`, `crowding`, `slenderOf`, `coverage`), the full recorder/shapes tables and the Raptor wiring. Open it when an audit check fails and you need to know exactly what it measures.
- `kit-gl-details.md` — the full WebGL export table and uniform value encoding for `fixed`/`set`/`draw` (numbers, vec arrays, uniform arrays, the sampler2D/texture-unit-0 rule). Open it when you write a shader or a uniform value doesn't reach it.
- `kit-tools-details.md` — the full tools table with flags and actions. Open it when you run a capture, drive, line-check or turn-check script and need its flags.
- `kit-turn-details.md` — full tables for `turning()`/`T`, `TURN` and the orbit audit. Open it when you build or audit a 3D turning figure and need the full member signatures.
