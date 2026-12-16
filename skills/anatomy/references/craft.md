# Craft

How a figure comes to read as a crafted object rather than a diagram. Every rule here came from a figure that was rejected or approved by a demanding reviewer. Full recipes and proofs live in the detail files listed at the end; open them with `muse.read` when the short rule below is not enough.

## 1. What "crafted" means

The approved figures share five qualities.

1. **A real object you could build.** The reader names it at a glance: a test rig, a dial indicator, a chest of drawers, a gantry plotter, a lock. It is invented for the subject, never traced from a reference.
2. **Many small, precise parts.** A good inline figure has 30–60 solids and 300–500 paths. A hero subject can carry far more: the desk computer has about 85 solids, and the Raptor about 270 solids in 478 depth-sorted items. Every part rests on another part, aligns to its neighbours and has a job. Density comes from structure, not from texture.
3. **Volume.** Parts have real thickness, sides shaded in four tones, lighter tops, bevels that catch light, and a soft halo underneath.
4. **Calm.** Thin 0.6 px lines and a restrained palette. One lit accent tells the eye where to look. Motion is eased and slow enough to follow.
5. **Truth.** The readout shows live, correct numbers, and the motion follows the real model: springs with real stiffness, true sizes and thresholds.

## 2. Anti-patterns

Reviewers rejected each of these, so don't do them:

- **Abstract stacks.** Floating plates, slabs or tiles standing for "layers" are too abstract to read as anything. If you need layers, make them drawers, trays in a rack, plates on guide pillars, or cards in a holder.
- **One big plain slab.** A large surface with a few lines is too flat and bland. Break it into a base, a carriage and parts; add a groove, screws, a ruler and a label plate.
- **Blueprint furniture.** Leader lines, balloons with numbers, dimension arrows, hatching, dashed hidden edges and floating labels belong in the legend and caption, not the drawing.
- **Lines that stop in mid-air.** Guide fans, connectors that end short of a part, or a crease that stops before the silhouette corner. Every line must land on something.
- **Wireframes.** See-through boxes where the back edges show.
- **Colour everywhere.** Keep it monochrome unless colour is the subject: one lit accent plus true RGB only for colour channels. A fluid is not colour by default: oil in a sight glass, water in a tank and coolant in a pipe are tints of the figure's own inks, and the `--no-webgl` fallback draws the same tint the shader does.
- **Text in the drawing.** Allow at most one tiny engraved label (`FaceText` on a face). Everything else goes in the card corners, legend or caption.
- **Copying a reference.** Take mood and finish from a reference, then invent the object.
- **Raw pointer jumps.** Parts that snap to the cursor. Ease everything.
- **Pipes through pipes.** On the first Raptor the owner zoomed in and found cables and lines passing through the main ducts and through each other, "which makes no sense". Every pipe and cable keeps clear of everything but its own connection, every crossing is drawn in true depth order, and `kit/audit.mjs` proves both (section 8, "Clearance and crossings").
- **Textures that stop.** Rows of bolt dots stopped dead in the middle of the surface, and the bell and throat were shaded as a staircase of flat tone blocks. The owner's words: if a texture has to end, "we'd rather fade them out at the end than an instant stop". Shade curved surfaces smoothly, and make a texture end on a real edge or fade out (section 8, "Shading and textures on curved surfaces").
- **Shaders that pop or are cut.** The first Raptor plume changed colour instantly between its phases, "as if cut out", and a glow ended in a straight line at the canvas edge. Every shader term rides an envelope and reaches zero before any bound (`webgl.md`, section 7).
- **Textures that stop, on flat faces too.** A tank's weld seam inset 6 units from each rounded corner, a manifold face line inset 4, ticks floating on a bare bedplate with no ruler under them, cooling ribs that stopped 2 units short of the seam arcs at both ends, and a hose braid drawn as a dashed stroke down the centreline that ended in two straight hard edges along the hose and broke at every chunk joint. A seam on a box runs edge to edge round the visible corners (`k.sideSeam`), ribs end on seams at the same `s` (`ribsOf(…, { seams: true })`), ticks hang from a ruler strip's edge, and a texture on a pipe comes from `tubePieces(…, { rings })`. `node scripts/lines.mjs page.html` fails every line end that touches nothing (`verify.md`, "Line ends").
- **Stand-in shapes.** A builder recorded a 0.45-thick disc at the tip of each of five overlapping rod copies, and a sliver for a second rod drawn sunk into its cylinder head. Record the true shape of what you draw; the audit's stand-in check fails an item whose recorded shapes cover less than 60% of its drawing. A rod that slides out of a gland is one rod (section 3, "Rod out of a gland").
- **Dark-theme glows pasted on white.** Light is the shipping theme for every site figure. Taking a dark glow and darkening it gave "red ink smoke" (the Raptor's light plume), flames drawn as outlines, sparks that looked like dirt, salmon-coloured cooling glass, grey fades and cavities that got heavier as the fire went out. On paper, light reads through saturation and a darker physical ground (section 7, and `webgl.md`, section 8).
- **Fixing one close-up by eye.** Tuning a painter's key or nudging a waypoint until one screenshot looks right breaks another frame or another theme. The Raptor's hand-set keys had 323 depth-order problems. Measure (section 8, "Clearance and crossings"), then look.

## 3. Parts vocabulary, with recipes

`P` is the projection and `k` is the kit, as in `import * as k from "./iso-kit"`. Heights are in world units, with z up. Draw each recipe's solids in the order listed. Full code recipes are in `~/workspace/custom-skills/anatomy/craft-parts-details.md`.

Vocabulary: base plate on feet; ruler strip and label plate; seams, welds and trim lines on a box; rod out of a gland; rails, end stops and a carriage; post, collar, clamp and thumb screw; knurled knob with a pointer; coil spring around a rod; dial gauge face up; drawer with a pull and label holder; turntable with degree ticks; perforations, vents and a pulsing dot grid; lamp, probe and finger. Full code recipes are in `~/workspace/custom-skills/anatomy/craft-parts-details.md`.

Key invariants: ticks only live on a ruler strip or dial face, rooted on its edge (`topTicks` grows from `edge`; `sideTicks` hangs from `top`). A row of marks on a bare plate floats at both ends. The label plate's rule lines are the one place a line may stop on a bare face: pass `free: true`.

## 4. Tones

| Element | Tone |
|---|---|
| Base, feet, floors | `lo` |
| Structure: posts, rails, frame, carriage, case | `mid` |
| The subject: the thing being explained | `hi` |
| The part the reader should watch now | `lit` (one only) |
| Grooves, inset outlines, floor grid | `faint` |
| Minor ticks | `lo` |
| Major ticks | `mid` |
| Zero mark, pointer line | `hi` |
| Screws and rivets | dots `mid` at 0.4–0.55 |
| Crease (top/side join) | `faint` (default), `lo` on hi parts |

A `Solid` with `lit` gets a white edge and a lighter top. Use it for the moving subject, the plunger or a picked drawer.

## 5. Painter's order

- Draw the base first, then everything resting on it. Within a level, sort by `depthOf(centre, P)`, ascending: far before near.
- **Split wrapping parts.** For a spring or a frame around a carriage, draw the back half, then the inner part, then the front half. Test rig order: back frame bars → rods with back coil halves → carriage → glass → front coil halves → front bars → dial.
- **Moving parts** are drawn at their slot in the order, inside a moving `<g>`. If a moving part can pass in front of and behind the same neighbour, split the neighbour or bound the motion so the order never changes.
- **Stepped surfaces:** order taller steps further back, so a probe on a lower step can't be hidden by a taller one in front.
- Vertical parts through a horizontal one are drawn in two segments, below and above, around the horizontal part.
- **A clip cut is an edge.** Make the clip's section flush with the joint plane, and draw a stroked edge along the cut that moves with the clip (`data-clip`).
- **Dense figures settle keys from geometry.** Give every item its true shape and let `kit/audit.mjs` measure which surface is nearer wherever two items overlap, then `orderKeys` raises each key just enough to satisfy every pair (`kit.md`, section 12). Unsatisfied pairs interlock and need a split. The first Raptor's hand-set keys left 190 pairs wrong assembled and 133 apart; measured keys took both to zero.
- **Crossings sort per chunk.** `tubePieces` chunks are each their own item at their own depth; the chunk nearer the camera is drawn later. Break long chunks at a crossing (`breaks`).

Full detail: `~/workspace/custom-skills/anatomy/craft-views-themes-details.md`.

## 6. Camera and composition

- Default camera: azimuth 45°, elevation 30°. Rotate the azimuth (35–60°) so the face that carries the mechanism points at the viewer. The test rig uses 57° to show the long side. Raise the elevation to look into something open (ripple tank uses 44°).
- Fit with `fitProjection(boxCorners(...) ∪ tallest points, width, height, { pad: 24–34, azimuth })`. Typical viewBoxes are 600 × 340–380.
- The object fills about 55–65% of the card. Leave air around it, don't let it touch the corner labels, and keep sizes consistent across a set of figures.
- On phones (390 px), check it still reads. If parts get too small, scale the SVG up to about 110–118% inside a card with `overflow: hidden` and a negative margin, as `stretch.css` does in the test-rig example.

## 7. Themes

`ISO_CSS` defines tokens on `.iso`, with dark as the default and `.iso[data-theme="light"]` for light. Every fill and stroke reads a token, so a theme is just a token set.

- **Paper** (`--anatomy-paper`) equals the card colour, so fills hide what is behind without showing as patches.
- **Shades.** Four steps from darkest (0, facing away from the light) to lightest (3). Keep them close: about 3% apart in luminance.
- **Lines.** In dark mode, `hi` is near-white and `faint` barely above the paper. Light mode inverts this.
- **Halo.** A blurred dark fill under the base: strong in dark mode, about 30% in light.

**Light ships.** Every figure on the isometrics site is light, and that includes its shaders. Design light first and keep dark working where that is cheap. Lessons from the seven shader conversions:
- **Every colour is a token.** A colour typed into a figure's CSS or its shader is a theme bug waiting to happen. Give it a light value and a dark override. Where the shader needs the same colour, read it from the token (`webgl.md`, section 8.3).
- **Cavities get their own token set.** Furnace mouths, ladles, cutaways, water columns and duct windows are darker for a reason: soot, refractory, depth, shadow. Redefine paper/face/top, the four shades and the line tones to darker, warmer or bluer greys; keep all the tones so it still has form, mix toward the light's hue by a live variable, and set the tokens to `inherit` in dark.
- **Mind nested themes.** A dark plate can sit on a light page. A rule written `.iso:not([data-theme="dark"]) .x` also matches through the page around it. Order the dark rule after the light one, or key on the plate's own theme.
- **Opacity fades a pale colour to grey.** Anything that fades by opacity in light (a fallback glow, a lit accent) gets a saturated token, and its tints are multiply-blended so the lines under them stay visible.

## 8. Round parts and pipes

Full detail is in `~/workspace/custom-skills/anatomy/craft-round-pipes-details.md`. Open it with `muse.read` before building any turned part, pipe, cable, valve or saddle pad, and when the audit reports clearance, crowding, folds, wobble or depth-order failures. `kit/lathe.mjs` and `kit/tube.mjs` build these along any axis (`references/kit.md`, sections 10 and 11); `examples/raptor-engine/build.mjs` has every recipe in working form.

**Turned parts** are half-sections `[s, r]` turned with `G.solidOf`. Steps/shoulders are radius jumps at one `s`. Curves are smooth points (`[s, r, 1]`); the kit shades smooth vertices smoothly (`smooth: "auto"`). A waisted body is never hulled: `lathe` fills the true silhouette (`fill: "auto"` / `"surface"`). Seams/welds are `G.arcOf(F, s, r, P, { slope })`, drawn `faint` as the solid's `inner`, ending exactly at the limb. A long body is cut into bands with `G.bandsOf(..., { radius, slope })` so each band depth-sorts against wrapping pipes; the bands share one `steps`/normal field/surface and `sidesOf` draws one continuous outline. A ring around a band splits it: band, ring, band. An open end is a `ringBand` lip with a filled void and inside arc; bolt dots go around the lip.

**Parts on a round body.** Flanges sit back-face on the route end (`centre = end − tangent · t/2`), with a bolt circle on the viewer-facing face; skip bolts when edge-on (`|dot(a, V)| < 0.12`). Bosses/ports are short `disc`s along the outward normal, at least as wide as the flange landing on them. A flat flange on a curved body leaves a sagitta gap (`R − √(R² − a²)`); where it exceeds about 0.15, seat it on a saddle pad (`G.saddleOf`, recorded as a disc `cut` by its host and marked `seated`), kept inside one band of the host and off its silhouette. **A saddle belongs to its host's assembly.** An igniter plug carries either the igniter line or the exciter cable, never both. A valve is a bulged `lathe` on `frameAlong(point, tangent)` with `smooth: true`, bolt dots on both ends, a round neck and an actuator box; it sits on a straight leg, the pipe is gapped under its body, and the actuator stands perpendicular to the pipe. A volute is `spiral(F, s, r0, r1, a0, a1)` fed to `tubePieces`, centreline at housing radius plus tube radius plus 0.3. Ball joints and tees are spheres (`sphereOf`). Knurls/ribs/fins on a tilted axis use `ribsOf`; vanes on a face use `spokesOf` with a `sweep`.

**Pipes.** Lay out a route as a few straight legs between real ports, then `fillet` it with a bend of about 2.6 × the pipe radius; pipes bend, they don't kink. End every pipe on a port with a flange, or on a block with a terminal dot. Add real line parts: bands where clamped/welded (`bands: [0.5]`), a bellows where it must flex (`bellows: [from, to, count]`), and a valve where flow is controlled. Use few sizes, all big enough to tell apart: main ducts (r 5–8), feed lines (r 2–4), sense lines (r 0.9–1.5), cables (r 0.5–0.65).

**Choosing waypoints, contacts, clearance, shading and harness routing** are covered in full in the detail file. Key rules: route big lines first, then feed lines, then sense lines, then cables; start on the port's normal; follow structure; stay on your side of the subject; prefer legs across the screen; leave room for fittings; don't land on a rod; cross deliberately on straights; split, don't overlap. Every place two parts meet is either a flat face on a flat face, a tangent contact, or a rim landing on a round body; nothing is sunk into anything. A pipe keeps about 1.5 radii between its centreline and anything but its own connection; prove it with `A.recorder`, `A.settle` and `A.auditOrExit` (`node build.mjs --audit` until every failing line prints zero). Lines don't double back on screen and no bend pinches to a point on screen (`folds`); crossings happen on straights, clearly, with a visible gap of at least a pixel (two for a clamp). Smooth shading on every curved surface; a texture ends on an edge or fades; a texture on a pipe follows its cross-section via `tubePieces(..., { rings })`. Cables run in parallel lanes on a ring around the body, enter and leave in order, follow structure, take short branches, are held by clamps gapped at each crossing, end on a plug/sensor/valve/bulkhead (never on a clamp or in the air), and are counted from the route list (`CABLES`).

## 9. Exploded views
Earns its place when parts are the explanation. Choose real disassembly assemblies (Raptor: 11), move each along its real direction far enough that its silhouette clears neighbours. Every part keeps a home: bridging parts go with the one they stay attached to, and when apart still end on something of their own (flange, coupling nut, connector shell). Strut ends are ball studs on hosts with rod leaving with its assembly, saddle pads stay on hosts. Mark ends that come off when apart (`free: [true, false]`); the audit's `looseEnds` fails every other end that touches nothing of another owner apart. Highlight and motion are separate: a sensor bolted to the chamber highlights with the plumbing but rides the chamber's spring (`ride`, `data-ride`). Choose explode vectors and stagger so nothing passes through anything, in any frame (`references/motion.md`, "Order the stagger so nothing has to pass through"); the audit replays every frame of the real springs and fails on any pass-through. List assemblies in the legend as numbered buttons that select, the same as hovering. Springs, staggering and per-frame depth re-sorting are in `references/motion.md`.

## 10. Screens and things on faces
A screen, dial face or display is drawn in the plane of the face it sits on (`examples/desk-computer/`). **Face plane:** `sideMatrix([0, y], 0, P, "left")` maps local `(x, −z)` onto the vertical face at `y`; draw everything on the screen in those flat coordinates inside that `<g transform>`. **Recess:** clip the screen to its rounded outline with a `clipPath` in the same plane, and draw the recess's inner sides as quads between the face and the face moved `depth` back, shaded by facing; draw the outline `lo` on the face and `faint` at the back. **Motion on the face** is a transform in face coordinates (CRT power-off scales the picture about the screen centre to a line, then to a dot, with a beam line and a fading dot). **Text the machine displays** is part of the object, not a label, so the one-label rule doesn't apply; keep it in the screen's own type and size, and fit it: cap height about 0.55 of the window's height and the widest string you will ever show (`8.88`, the longest unit) must fit its width with a margin of about a tenth of the height; clip it to the window like any screen. **Content seen through an opening** sits behind the face, so draw the opening's inner walls between the face and the back plane, shaded by facing, and clip the content to the opening in the face plane as well as its own; a strip of bare face inside the opening reads as a hole drawn on the surface. For a shader behind an opening, `webgl.md`, section 5.

## 11. Shaders
Some subjects can't be drawn with lines: fire, exhaust, water, caustics, real lamp light, steam. These go in a WebGL layer *inside* the drawing, in world space and in the same camera, between a back SVG and a front SVG. `references/webgl.md` has the layer stack, the camera contract, the craft rules (nothing pops, no hard cut-offs, tonemap and dither, blending per theme) and how to verify them. Everything in this page still applies to the SVG around the effect. Its section 8 covers the light theme, which ships: inks solved from the colour the paper should show, ink that grows with the light, a dark physical ground for every glow, recipes for hot metal, glass, sparks, flame, steam, plasma and Cherenkov light, and a no-WebGL fallback that matches the shader.

## Detail Files

- `~/workspace/custom-skills/anatomy/craft-parts-details.md` — full parts vocabulary code recipes (section 3). Open with `muse.read` when building any part in section 3.
- `~/workspace/custom-skills/anatomy/craft-round-pipes-details.md` — full round parts, pipes, contacts, clearance and crossings, shading/textures and harness routing (section 8). Open with `muse.read` when building turned parts, pipes, cables, valves or saddle pads, or when the audit reports clearance, crowding, folds, wobble or depth-order failures.
- `~/workspace/custom-skills/anatomy/craft-views-themes-details.md` — full painter's order, camera/composition, themes, exploded views, screens on faces and shaders detail (sections 5–7 and 9–11). Open with `muse.read` when tuning painter's keys, camera fit, light/dark themes, exploded stagger, screen recesses or shader integration.
