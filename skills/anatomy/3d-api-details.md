# 3D API details

Open with muse.read when authoring constructors, details, runtime calls, or a React page. Companion to references/3d.md.

## Minimal page skeleton

`examples/turning-dial/` is the reference scene: a dial with knurl, ticks and numerals, a second turn group (index wheel under a window), a hinge (pawl riding the knurl), a hand of about 80 parts with materials, a three-hinge finger that lifts, a hex pod that breaks off as a free group, and a WebGL LED, light pool and sparks. `examples/turning-dial/stress.mjs` is the performance scene (dense hand on turntable in cluttered workshop); it is not audit-clean, take patterns from `build.mjs`.

```js
import * as k from "../../kit/iso-kit.mjs";
import * as A from "../../kit/audit.mjs";
import { turning } from "../../kit/turn-build.mjs";
import * as TA from "../../kit/turn-audit.mjs";
import { turnScript, glScript } from "../../scripts/inline-kit.mjs";

export const P = k.fitProjection(points, W, H, { pad: 22, azimuth: 40, elevation: 31 });
export const R = A.recorder(P);
export const T = turning(P, { recorder: R });
const dial = T.group("dial", { turn: { pivot: [0, 0] } });
const lift = T.group("f2.mcp", { parent: dial, hinge: { point: C1, axis: w, range: [-22, 0] } });
const hand = T.layer("hand");
T.stack(["back", "hand", "front"]);
export const follow = (values) => ({ ...values, "f2.mcp": -22 * (values.lift ?? 0) });
export const poses = () => Array.from({ length: 720 }, (_, i) => follow({ dial: i * 0.5, lift: (i % 90) / 90 }));

T.round({ name: "dial.body", group: dial, layer: hand, F: VERT(0, 0), s0: 10, s1: 14.4, r: 50, material: "steel", details: { ribs: { s0: 10.9, s1: 13.7, count: 150, seams: true, tone: "lo" } } });
T.prism({ name: "hand.palm", group: dial, layer: hand, plan: PALM, z: 19.4, h: 8, bevel: 0.9, material: "gold" });
T.tube({ name: "cable.red", group: dial, layer: hand, route, r: 0.7, hue: "red", material: "rubber", gaps });
// static kit art: R.put({ name, layer: "back", svg, shapes }) as usual

const out = T.build({ statics: R.items, poses, verify: argv.includes("--verify") });
A.settle(R, P);
if (argv.includes("--audit")) {
  A.auditOrExit(R, P);
  TA.orbitOrExit(T, R, P, { sweep: { at: (x) => follow({ dial: x }), from: 0, to: 360, frame: 0.3 }, clips: [{ name: "tap", at: (t) => follow({ dial: 40 + 12 * t, lift: tapAt(t) }), from: 0, to: 4, frame: 1 / 60 }] });
}
const stage = `<div class="iso-stage iso-turn" tabindex="0" role="slider" …>${backSvg}${out.layerSvg("hand", { width: W, height: H })}${frontSvg}</div>`;
const page = k.pageHtml({ title, theme, body: k.plateHtml({ …, body: `<style>${out.css}</style>${stage}` }), script: turnScript() + LIVE });
```

live.js:
```js
const controller = TURN.mount(stage, DATA.turn, { follow, onHold: () => (touring = false), onFrame: () => paint() });
function tick(now) {
  controller.set({ dial: angle, lift });
  frame = visible && moving ? requestAnimationFrame(tick) : 0;
}
```
The figure owns the loop (motion.md); controller never runs its own requestAnimationFrame. `out.css` is `TURN_CSS` (face band rules, materials, hue tubes, `.iso-turn` stacking): include once.

## React / Next.js

See references/react.md: copy `turn.mjs`, `turn-build.mjs`, `turn-audit.mjs` beside kit with imports rewritten (`./iso-kit.mjs` → `./kit`, etc.), and `TURN_CSS` as `turn.css` imported once. Server geometry module runs `turning(…)` and `T.build(…)` and returns stage markup (`out.layerSvg(name, { width, height })` per live layer, in stack order between static SVGs/canvases) plus `out.data` in figure data. Client mount calls `TURN.mount(stageElement, data.turn, { follow, onHold, onFrame })` and drives `controller.set(...)` from own loop; return `controller.destroy` from effect cleanup. Verify build can put `out.verify` in data and mount assign `window.__isoVerify` for `turn-check --order`.

## Scene API

| Call | What it does |
|---|---|
| `turning(P, { recorder, scale = 1 })` | Builder `T`. Pass kit recorder so every live shape is recorded for kit audit too. |
| `T.group(name, { parent?, turn: { pivot: [x, y] } })` | Rotation about vertical through pivot, degrees. |
| `T.group(name, { parent?, slide: { direction, travel } })` | Translation, value `0…travel` world units. |
| `T.group(name, { parent?, hinge: { point, axis, range: [lo, hi] } })` | Rotation about axis through point, degrees within range. |
| `T.group(name, { parent?, free: { origin } })` | Free rigid body (references/3d.md, "Free groups and hinge chains"). Value `{ R: [9] \| q: [x,y,z,w] \| axis, angle, t: [3], world? }` or `null` rest. |
| `T.layer(name)`, `T.stack([…])` | Live layers and full stack back to front. |
| `T.build({ statics, poses, verify = false, strict = true })` | Solves every pair, proves every static item's layer, packs page data. `poses` reachable states (list or function): every motion clip sampled. Throws readable error on any pair with no separating plane, static that can't be proved, non-convex part. `strict: false` keeps interlocked pairs (planted fault reaches audit). |

`T.build` returns `out = { svg, data, css, report, layerSvg(name,{width,height}), verify }`. `out.data` to page (`DATA.turn`). `out.report` has `parts`, `layers` (per layer: planar/framed/dynamic/skip counts), `tight`, `margins`, `proofs`, `seconds`.

## Constructors

Common: `{ name, group, layer, tone = "hi", crease = "faint", lit = false, material, owner, details = {} }`.

| Constructor | Part |
|---|---|
| `T.prism({ plan, z, h, steps, bevel })` | Upright kit slab (kit `extrude` rule). |
| `T.prism({ F, polygon, s0, s1, round = 0, steps = 4, bevel = 0 })` | Convex polygon in frame `F = { o, a, u, v }` extruded along `F.a` from s0 to s1, any axis (`prismOf` rule). |
| `T.round({ F, s0, s1, r \| [r0, r1], ends = ["flat","flat"], fixed })` | Cylinder or cone frustum; each end `"flat"`, `"dome"` (radius must equal side's: capsule) or `"open"`. One dome+one flat = half-capsule, any length even < radius (nose cone on motor). Vertical round in upright group becomes `fixed` automatically (`fixed:false` stops). |
| `T.lathe({ F, profile, slope, radius })` | General convex smooth body (r(s) concave). Costly; prefer rounds. |
| `T.ball({ c, r, flats: [{ n, d }] })` | Sphere; each flat keeps n·(p−c) ≤ d and draws rim as cap, n is flat outward normal. Without flats is `fixed` picture, takes no details. Costliest kind to draw. |
| `T.tube({ route, r, chunk = 6, turn = 20, gaps, breaks, caps, rings, hue, material, bundle, owner, touch })` | Kit `tubePieces` semantics chunked; hue `"red"\|"green"\|"blue"`; records `R.route`. Route mount surface to mount surface. Port/gland/clamp at each end separate part with owner = tube name, span along route in `gaps`. Route starting at port outer face fails `terminals`. |
| `T.fixed({ svg, anchor, shapes, hull, F })` | Any kit markup picture never changes under group motion, moved by translate. |
| `T.plane({ part, o, u, v, svg, fade = [0.04, 0.3], normal })` | Line/text markup in plane of part (ticks, numerals, label plates), one matrix, faded by facing. |
| `T.billboard({ part, at, normal, svg, fade })` | Screen-aligned markup at projected point (SVG fallback shader glow), faded by facing. svg in viewBox px centred on projected point, not world units: multiply world sizes by `G.scaleOf(P)` (`<circle r="${(1.1 * G.scaleOf(P)).toFixed(2)}"/>` fills lens radius 1.1). |
| `T.split(part, { n, d })` | Two parts cut by plane (prism: any plane through it along/across axis; round: across). Cut edges not stroked. Use break genuine cycle. |

## Joints: trunnion example

```js
T.round({ name: "yaw.arm+", group: yaw, layer, F: VERT(0, 11.7), s0: 40, s1: 61, r: 1 });
T.round({ name: "head.can", group: tilt, layer, F: frameOf([0, 0, 56], [1, 0, 0], [0, 0, 1]), s0: -12, s1: 8, r: 9 });
T.round({ name: "head.trunnion+", group: tilt, layer, F: frameOf([0, 9, 56], [0, 1, 0], [0, 0, 1]), s0: 0, s1: 1.7, r: 4.5 });
```
`tilt` hinges about y through `[0, 0, 56]`. Can reaches y=9, arm starts y=10.7, links 1.7 apart. Trunnion runs 9 to 10.7: sits on can, end face tangent to arm. Ending it at 10.5, 0.2 gap to arm, fails `rigid` for whole head.

## Details

Frames `[s,x,y]`; each constructor its own frame/kinds. Anything else ignored without warning.

| Constructor | Frame | Takes |
|---|---|---|
| `T.round`, `T.lathe` | `F`: s along F.a, x F.u, y F.v | seams, ribs, bolts, dots, rings, rules |
| `T.prism({F,polygon})` | F | dots, seams, bevel |
| `T.prism({plan,z,h})` | World: s=z, x/y world x/y | dots, seams (z values), bevel |
| `T.ball` with flats | Origin c, a=first flat n, u/v from `G.frameAlong(c,n)`. Flat at s=d, far pole s=−r | bolts, dots, rings, rules |
| `T.ball` without flats | None: fixed picture | Nothing |
| `T.fixed({F})` | F (no F: no details) | bolts, dots, rings, rules |

Centre dot on domed spinner `T.ball({ c, r: 4.5, flats: [{ n: [-1,0,0], d: 0 }] })` (flat −x, dome +x) sits at `at: [-4.5,0,0], normal: [1,0,0]`: s=−r pole. `[4.5,0,0]` lands 4.5 behind flat inside mount. Ring/rule on prism face use `T.plane`.

```js
details: {
  seams: [s…], // rings on rounds, ring seams on prisms
  ribs: { s0, s1, count, phase, twist, fade: [0.1,0.55], seams: true, tone }, // knurl rows on rounds
  bolts: [{ s, r, count, phase, size: 0.5, tone: "mid", fade: [0.04,0.42] }], // bolt circles
  dots: [{ at: [s,x,y], normal, size, tone }],
  rings: [{ at: [s,x,y], normal, r, tone }], // become planes
  rules: [{ points: [[s,x,y]…], tone, free }], // become planes
  bevel: 0.4…1.6, // prism cap bevel (faded slots)
}
```
Every detail fades with facing: dots/bolts `smoothstep(0.04,0.42,n·V)`, ribs per rib, bevel per edge, planes on group opacity. No texture stops at full strength.

## Runtime (kit/turn.mjs, inlined with turnScript())

| Call | What it does |
|---|---|
| `TURN.mount(stage, data, { onHold, onFrame, follow })` | Binds every live layer in stage, renders rest pose, installs `window.__isoTurn`. `follow(values)` maps figure values to group values on every set (one input drives coupled groups). `onFrame(controller)` after each render (draw shaders). `onHold()` when tool calls hook. |
| `controller.set(values \| θ, { detail })` | Sets group values (number sets first turn group), renders sync, returns stats. `detail` 0…1 scales faded lines, ribs, dots. |
| `controller.angleAt(clientX, clientY, z, group)` | Pointer as unwrapped angle about group pivot on plane height z (drag dial). |
| `controller.pose(name)` | Group world pose `{ R, t }`. |
| `controller.detach(name)` | `{ world:true, R, t }` continuing free group's current pose world frame (no jump). |
| `controller.anchor(group, restPoint, restDir?)` | Where rest-world point (and direction) now: `{ world, screen, direction }`. Spark sources, flame roots, LED positions. |
| `controller.cover(names, options)`, `order(layer)`, `orderIndex(layer)`, `events()`, `stats()`, `frames()`, `cams()`, `scene()`, `values`, `destroy()` | Cover masks, paint order, order-change events, `{ ms, writes, moved, forced, refined, unseparated, emitted }`. |
| `TURN.cover(controller, names \| [names,names…], { polygons=6, edges=10, pad=0.3, layers })` | `{ uCoverEdge, uCoverCount, dropped, parts }` for `coverOf`. |
| `TURN.poseUniforms(controller, group, prefix="uGroup")` | `{ prefixX, prefixY, prefixZ, prefixT }` such that `toGroup(p)` gives group's rest-world coords. |
| `TURN.materials`, `TURN.materialCss()` | Material names; material CSS alone (already in TURN_CSS). |
| `TURN.exact(on)` | Write path coords unrounded (6 decimals) instead 0.01px. Orbit audit on for continuity line; page never needs. |
| `TURN.rotation(axis, degrees)`, `TURN.quat(q)`, `TURN.compose(A,B)` | 3×3 rotations arrays, free poses. |
| `TURN.floorOf(scene, group, R)` | Lowest z of group's parts under rotation R (relative origin): set piece down flush. |
| `window.__isoTurn` | `{ controller, set, get, order, events, stats, layers }`; every call holds figure (`onHold`). set number or values object. |
