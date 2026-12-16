# 3D shaders and static-layer details

Open with muse.read when adding WebGL content that follows motion, or dense static clutter around a turntable. Companion to references/3d.md, "Static layers and shaders".

## Static layers

Every static item carries `layer` (`R.put({ …, layer: "back" })`) and build proves constant relation with every live layer over all reachable states, first rule holds: horizontal plane (item wholly under/over layer z range), cylinder rule (item wholly behind/in front of turn group's swept cylinder along view floor direction), never overlap screen, or swept-envelope plane. Otherwise: `static S interleaves live layer Λ: split S at z = …, or move it`.

Dense workshop (`examples/turning-dial/stress.mjs` proves 450 relations: bench, turntable base, power unit, tool rack, cable reel, tray, wrench, three bench cables):
- Keep clutter outside swept cylinder or under turntable plane. Tall things (power units, racks, lamps) behind/in front of cylinder radius R (live layer reach from axis) along view floor direction (cos a, sin a). Beside it, neither behind nor in front, must be low.
- Anything under turntable lowest live z behind live layer, even sits in front on bench. Belongs layer under live (`back`), not `front`: build says so.
- Cable reach turning part runs bench to stationary base, climbs inside it, reaches turning part through slip ring/rotary joint at hub. Draw static run to port on base, start live cables from terminal block on turning platter. No route spans static ground and turning group.
- Static cables lie flat bench (bends bench plane, R ≥ 8r) never fold, end port/reel/free end marked `free`. Cable resting bench (centre bench top+r) touches it, kit clearance fails (`close stand.feed × stand.bench clearance 0.00 < 0.40`) unless route says: `R.route(name, route, r, { owner: name, limp: true, touch: ["stand.bench"] })`.
- `stress.mjs` performance/layer-proof scene, not audit-clean: bench cables no `touch`, hand loose links, kit audit fails it. Copy authoring patterns from `build.mjs`.

## Shaders that follow turn and groups

`kit/gl.mjs` gains (both opt-in; old fragments see nothing):
- `GLSL_TURN`: `uGroupX/Y/Z/T`, `toGroup(p)`, `toWorld(g)`, `dirToGroup(d)`, `dirToWorld(d)`, cover masks `uCoverEdge[60]`, `uCoverCount[6]`, `coverOf(vb, soft)`.
- `glslPose(Name, prefix="uName")`: same four functions any group (`toDial`, `fromDial`, `dirToDial`, `dirFromDial`), one shader follow several groups.
- `glLayer` sends arrays >4 to vec2/vec3/vec4 uniform arrays declared type (float arrays unchanged).

How shader follows motion:
1. Content on moving part (LED fingertip, flame ruptured line end, oil jetting pipe end): anchor every frame `controller.anchor(group, restPoint, restDir)`, pass world/screen/direction uniforms. Draw front canvas (over live layer) occlude parts painted after: `const c = TURN.cover(controller, [partName]); layer.draw({ ...c, … })` and `ink *= 1. - coverOf(vb, .7 * px)`. Every live part convex, hull exact silhouette; cover pushed out 0.3vb so ink stops occluder stroke, never in it. Several targets share six polygons: `TURN.cover(controller, [["hand.f2.p3"], ["hand.pod.socket"]])`.
2. Content fixed turning surface (oil pooling turntable, texture revealed light dial): pass `TURN.poseUniforms(controller, "dial", "uDial")`, evaluate rest-world: `vec3 q = toDial(onFloor(vb, FACE_Z));` Pool turns dial.
3. Content world space (smoke rising, sparks after leave source, oil pooling bench outside turntable): never touch group transform. Emit particles anchor world position birth, integrate world (example sparks): turn doesn't drag.
4. Back canvas (light falling surface under parts cover): canvas between two live layers. Example splits dial own live layer `dial` under `hand`, LED pool lands dial face, hand covers no masks.

Every webgl.md rule holds: envelopes, windows to 0 before bound, light-theme inks (saturated bodies, pale cores, tinted ground, ink only grows light), dither, canvas edges 0, SVG fallback (`T.billboard` owning part, hidden under `[data-gl]`, handed over `(1 − u)/(1 − u·α)`). Cover chunk uses 70 uniform vectors: read `MAX_FRAGMENT_UNIFORM_VECTORS`, keep SVG fallback below 128. `GLSL_TURN` defines `toWorld`: don't prepend fragment declares own.
