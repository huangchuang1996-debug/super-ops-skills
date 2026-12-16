# WebGL inside the drawing

How to put a shader effect (fire, water, light, glow) inside an isometric figure so it reads as part of the same object, seen through the same camera. Two shipped examples do this: `examples/raptor-engine/` (plume, shock, splash and steam under a rocket engine) and `examples/ripple-tank/` (caustics, shadows and a rippled water surface). Read their `live.js` next to this page.

The bar: **nothing pops, nothing is cut, and everything sits in the drawing's perspective.** Every rule below came from a bug that broke that bar.

## When a shader earns its place

Use a shader for things lines can't draw: emitted light and glow, fire and exhaust, water surfaces, caustics, soft shadows from a real lamp, smoke and steam. Don't use one for solids (parts, edges, ticks and screws stay SVG), for decoration (shimmer, gradients, bloom on every edge, noise to look "rich" — if you could delete it and the explanation still holds, delete it), or for something the SVG already shows well (a glowing LED is a `lit` dot).

The SVG must still read on its own. The Raptor without WebGL still shows the engine, with a rim light and a CSS deck glow. The ripple tank draws its crests and nodal lines as SVG lines (`patternOf` in `model.mjs`), clipped to the drawn outline of the tank's shadow, and hides them once WebGL is running (`.rt-stage[data-gl] .rt-fallback { display: none }`).

## The layer stack

A shader can't be depth-tested against SVG, so you order layers instead: back SVG (what the effect covers), canvas (the effect), front SVG (what covers the effect), all with the same viewBox in one `position: relative` stage. For every part ask: is it ever covered by the effect, or does it cover the effect? Covered parts go in the back SVG, covering parts in the front SVG. If a part does both: split the art into pieces per layer, model the part in the shader as an occluder, or split the effect across two canvases with an analytic proxy. Full stacks for the Raptor and the ripple tank, proxy details and stack CSS are in `webgl-layers-api-details.md`.

Screen blending can only brighten. A canvas that must also darken what it covers (the ripple tank's water, which tints the paper seen through it) stays on normal premultiplied blending in dark too: only `.rt-paper-gl` is screen-blended. If the front SVG must take hover, give it `pointer-events: none` and its items `pointer-events: visiblePainted`.

## The camera contract

`kit/gl.mjs` prepends `GLSL_ISO` to your fragment, declaring the uniforms and functions that make the shader see the same camera as `iso()`: `uCanvas`, `uView`, `uOrigin`/`uK`, `uCam`, `uTime`, `viewOf`, `project`, `towardViewer()` (the 3D unit view direction — not the kit's JS 2D floor direction), `rayOf`, `pixelOf`, `lightDir`, `onFloor`, `onWallX`/`onWallY`, `hash12`/`hash13`/`noise2`/`noise3`/`fbm2`/`fbm3`, `window`, `tonemap`. `onFloor` and the wall functions round-trip exactly with `iso()`; that is what lets shader content register with SVG lines. Full table in `webgl-camera-ray-details.md`.

**Why world space.** Screen-space effects (an ellipse sized by eye, a glow column in pixels) float above the floor, run through the deck, or keep the same shape when the camera changes. Build everything from world points and world sizes; screen sizes come only from world units times `uK`. Soften registered edges by about `0.7 * px` (divided by sinE on the floor or cosE up a wall) so they come out one pixel soft. Where refraction stretches the image, widen softness by the `fwidth` ratio (exactly 1 at rest), guarded with `#ifdef GL_OES_standard_derivatives`.

## Ray-marching in the iso camera

The camera is orthographic with uniform scale, so every pixel is a straight ray `p(t) = p0 + t·V` with `V = towardViewer()` and `p0` any world point under the pixel (`onFloor(vb, h)` or `rayOf(vb)`); larger `t` is nearer the viewer. Screen distance divided by `uK` is the exact perpendicular distance from the ray to a world point, so spherical effects stay world-correct. To march a volume: find the first opaque hit (the floor plus any heightfield the SVG draws, built from the same numbers as the SVG), bound the march with a simple shape and window every term to exactly zero before that bound, sample with hash dither, and normalise each term by its chord so the centre pixel gets the intended brightness whatever the step count. A uniform cylinder looks softer than a flat drawing (sqrt profile): in dark add a limb shell; in light weight the body toward the axis instead. Thin discs and spherical shells have exact analytic forms — see `webgl-camera-ray-details.md`.

## Registering shader content to the SVG

Anything on a plane must line up exactly with that plane's SVG lines. Pass the SVG's plans and heights through `DATA` as `fixed` uniforms and test against the same shapes. Use the matching plane functions (`onFloor` for paper and water, `onWallX`/`onWallY` for glass walls); never use screen offsets. Content seen through an opening in a nearer plane is masked twice — by its own plane and by the opening's plane, the two soft masks multiplied — and the recess's inner walls are drawn in the front SVG. If an effect displaces what you see (refraction), apply only the deviation from the rest state, faded to zero near occluders the SVG draws over it. Heightfields must match the lathe profile in `build.mjs`. Check registration at 4×.

## API and a minimal page

Imports: `GLSL_ISO`, `glCamera`, `glLayer`, `smooth`, `burst`, `settle` from `kit/gl.mjs`; `kitScript`, `glScript` from `scripts/inline-kit.mjs`.

- `glCamera(P)` → `{ origin, k, cam }`; works in Node and the browser. Put it in page `DATA`.
- `glLayer({ canvas, fragment, view, camera, uniforms, fixed, extensions, maxRatio = 1.5, onError })` compiles `GLSL_ISO + fragment` as a premultiplied-alpha WebGL1 context. `fixed` sets uniforms once; `extensions` (e.g. `["GL_OES_standard_derivatives"]`) are enabled and prepended as `#extension` directives. Returns `{ gl, extensions, set, draw, clear }`, or `null` when WebGL is missing or the shader fails to compile.
- `draw(values, time)` resizes the canvas to its CSS box × `min(maxRatio, devicePixelRatio)`, sets camera uniforms and `uTime`, and draws one full-screen triangle. `clear()` clears to transparent.
- `smooth`, `burst`, `settle` are the JS envelopes every shader uniform should ride on; `settle` returns true while still moving.
- `glScript()` is `kit/gl.mjs` with `export` stripped, for inlining after `kitScript()`; live code must not redeclare its own `glLayer`/`smooth`/`burst`/`settle`.
- Uniform values: a number, an array of length 2–4 (`vec2`–`vec4`), or a longer array/`Float32Array` via `uniform1fv` (a 24-sample history is one `uH[24]`). No ints, matrices or samplers through these calls; for more data use a texture on `layer.gl` (the ripple tank packs a 32 × 2 history into RGBA8, 16 bits per value, one texture per layer). Unknown or optimised-away uniforms are skipped.
- Your fragment declares its own uniforms and a `main()` writing **premultiplied** `gl_FragColor`. The canvas must cover exactly the same box and aspect ratio as the SVGs.

The full minimal page (hot plate on a square deck) is in `webgl-layers-api-details.md`. Without `uTime` animation the loop stops once envelopes settle; with an animated field, keep running while the effect is above its activity threshold and visible.

## Craft rules

The full rule list, each with the bug that taught it, is in `webgl-craft-details.md`:

- **Nothing pops.** Every uniform moves on a smooth envelope with attack and decay; never set a value to 1 in one frame. One-shot events use `burst` (50–90 ms attack); keep whole-card flashes low (veil at `flash × 0.32`). Phase changes are crossfades driven by the physical quantity, with colour on its own slow `settle` envelope and brightness falling monotonically. On fade-out, brightness only falls. Changing a spring can kill a neighbouring leg — give it its own spring. One-shot flags belong to the event. Changes travel through the medium at group speed. Keep phase continuous (`θ = kE·r − uPhase + Ψ(age)`), or far crests race and alias. First light fades in and, in light, only brightens.
- **No hard spatial cut-offs.** Every term reaches zero before any boundary (`if`, bounding shape, plane, canvas edge); use `if` only as an optimisation where the term is provably about zero. Keep cell-noise features within half a cell (or test the 3 × 3 neighbours). Avoid `atan` radial seams — use `noise3` of the direction vector. CSS radial gradients use `circle closest-side`.
- **World space, in the camera.** Real spheres with soft ground hiding, torus occluders, opaque boxes in the shader — never 2D circles that paint over columns and decks.
- **Layering and blending.** Dark: emit-only canvases use `mix-blend-mode: screen` with alpha = largest channel; darkening canvases stay normal. Light: every canvas is normal-blended and its ink is solved from the colour the paper should show. Glow outlines go in their own screen-blended overlay SVG at the exact edge; in light the rim is part of the ink. Split steam across two canvases when it must pass in front of front-SVG parts.
- **Tonemap and dither.** Use `tonemap()`, never `clamp`. Dither after tonemap with about ±1 LSB of animated triangular noise, gated so empty pixels stay exactly 0, or large soft terms become 8-bit staircases. Band-limit fine detail (fade waves whose projected wavelength drops below 2.5–5 device pixels) or it turns to moiré.
- **Render only while it matters.** Cap the device ratio at 1.5, clear and stop when envelopes fall below 1e-3, stop offscreen via `IntersectionObserver`, redraw on resize. A never-resting effect keeps the shader drawing at idle but not the rest of the figure: split the loop. Gate costly terms with uniform checks.
- **Reduced motion.** Jump to a representative steady state, freeze `uTime` (the Raptor uses 0.8), zero every event envelope, redraw only when the JSON of the uniforms changes.
- **Fallback.** `glLayer` returns `null`, so guard every call. Mark the stage (`data-gl`) when WebGL runs so CSS can swap SVG fallback and shader. Test by stubbing WebGL.

## Light theme

Light is the shipping theme: design shaders for paper, not dark-plate glows converted at the end. Seven figures (pool reactor, foundry pour, afterburner, glory hole, tokamak, plasma cutter, forge) each took three review rounds to convert; the rules are in `webgl-light-theme-details.md`. The Raptor's light plume is the anti-example: hue × a fixed dark red with alpha = brightness makes the hottest gas darkest ("red ink smoke").

- **Ink on paper.** Over white the canvas is normal-blended premultiplied, never `screen` (screen over white is white). No pixel can be brighter than the paper, so light reads through saturation and local contrast: a glow is a saturated body, a pale near-white core and a coloured rim; light on a surface is a capped tint; the volume holding light is darker for a physical reason (soot, refractory, deep water, shadow).
- **Solve for the ink.** Design the colour the paper should show as a ramp from light energy, then invert normal compositing over white (`rgb + (1 − a)`): `inkFor(seen, cover)` in the details file. Give the hot end an alpha floor (`cover`) or a near-white core reads as a hole. One ink per kind of light (emission, surface tint, haze, sparks), composited back-to-front with `over()` — summing energies first loses the pale core. Clamp `rgb ≤ a`, dither the final value, keep canvas edges at exactly 0, tonemap before the ramp.
- **Ink grows with light.** Fade the finished ink once (scaling a premultiplied ink is an exact linear crossfade, monotonic in every pixel); build every ink from unfaded tones. Fade a glow by energy and alpha together, or it goes milky grey. Take hue at steady brightness, or the cavity gets darker as the fire goes out. Hand-offs are plain premultiplied mixes between gated copies. Freeze first-light growth while the effect is falling.
- **A ground for the light.** A glow on white with nothing around it reads as a stain. Give cavities a darker SVG token set (refractory, soot, deep water — all four shade tones stay), let the ground take the light's tint live via `color-mix` tokens, and make the shader's ground read the same token. Light around the source needs a long-tail wash. No bloom in empty air in light. Light only lands where the source can see: use the true occluder geometry.
- **Recipes by phenomenon.** Hot bodies run dull red → orange → yellow → near-white, in that order and no other (a red mixed toward white is salmon). Keep one stop table in the model, compiled to GLSL and shared with the fallback. Index by brightness temperature; the rim is cooler and darker; a cream core appears only in the hottest centre; a dark skin sits under the glow and grows as metal cools. Sparks: saturated head, darker cooler tail, ≥ ~1.25 device px wide, drowned over hotter emitters. Flame: saturated body weighted toward the axis, limb mantle cut, pale core at the nozzle. Smoke/steam: light grey with self-shadowed underside, warmed toward pale amber near a hot source. Full numbers in `webgl-light-theme-details.md`.
- **Fallback in light.** Read the theme once at build time and pass `uLight` as `fixed`; gate every light-only change on it so dark output stays as it was. No colour literals — convert CSS to tokens with dark overrides; shader constants matching a token come from a probe. Beware nested themes: `.iso:not([data-theme="dark"])` matches through a light page around a dark plate — order the dark rule last or key on the plate's own theme. Fallback blends: multiply saturated tints, normal-blend pale cores; fallback colours come from the same ramp as the shader. Shape changes crossfade between precomputed rings with weights summing to 1. Nothing with gaps goes under a translucent ink — fill the face. The handover is exact: fallback opacity `(1 − u)/(1 − u·α)`, α the canvas ink's alpha where it matters. Every body the shader draws has a fallback.
- **Where the ink meets a line.** The canvas lies over the back SVG's 0.6 px strokes. Ramp a face's ink to full under the stroke and end it at the stroke's inner edge (0.3 vb for 0.6 px lines; measure the computed width). Don't clear ink where nothing is stroked — draw an unstroked crease in the ink instead (×0.72, at least 0.8 canvas px wide). Supersample where neighbouring rays disagree.
- The reviewer symptom/cause/fix table (21 rows) is in `webgl-light-theme-details.md`.

## Shaders on a turning group

In a 3D figure (`references/3d.md`) parts move as rigid groups, so a shader follows them. Anchor to a part with `controller.anchor(group, restPoint, restDir)` or to a surface with `glslPose("Dial")` / `GLSL_TURN` plus `TURN.poseUniforms`, so `toDial(onFloor(vb, z))` is the point in the group's rest-world coordinates. World space stays world space: smoke, sparks after they leave the source and oil on the bench never touch a group transform. For occlusion by live parts, mask a front canvas with `TURN.cover(controller, [partName])` (`ink *= 1. - coverOf(vb, .7 * px)`; masks are exact convex silhouettes pushed out 0.3 vb; read `MAX_FRAGMENT_UNIFORM_VECTORS`, keep the SVG fallback below 128). A back canvas between live layers needs no masks. The SVG fallback on a moving part (`T.billboard`) is in viewBox px, so scale world sizes by `G.scaleOf(P)`. Details in `webgl-verify-perf-details.md`.

## Verify

Use `scripts/drive.mjs` for anything that moves; `capture.mjs` is fine for still shots. `references/verify.md` has the usage.

- **Contact sheet across every transition** (start, each phase change, steady state, stop). Headless capture takes 60–200 ms and blocks frames, so slow the clock first (`["slow", 0.05]`), take the sheet, then restore. For first-frame effects, `--preload` a file with `window.__driveSpeed=0.04`. Wait with `["until", ...]` on the readout text, not a guessed wait. Hold any idle tour off — its timer runs on the wall clock, not the slowed one.
- **Numbers, not just pictures.** Read uniforms and mean canvas RGB in the same `requestAnimationFrame` task as the draw (`preserveDrawingBuffer` is off). Log one row per frame; hue and mean luminance should move monotonically through a phase change, apart from deliberate bursts.
- **Edges read 0.** Read back the last 10 rows and columns during every phase; anything above 0 is a cut that shows under screen blending.
- **In light, log ink, not brightness** (`1 − lum(rgb + 1 − a)`) per region across first light, phase changes and fade-out; ink must follow the physical quantity with no hump or dip. Probe centre/rim colours along the ramp (dull red → orange → yellow → near-white, rim cooler, no salmon or grey); for a volume, check an edge-to-edge cross-section peaks on the axis. Check the dark path too.
- **2× and 4× crops** of every effect–SVG meet (rims, lips, deck edges, wall bands, paper corners, occluders, openings — does it stop at the rim on all four sides, recess wall showing below?). In light, also 8–16× crops wherever ink meets a stroke. Compare the same crop with the front SVG hidden and with the canvas hidden.
- **Fallback:** run with `--no-webgl`; `data-gl` must be absent and the SVG alone must read, in both themes, with every body the shader draws present. Film first light with `--preload` slowing from the first frame; the handover must not dip.
- **Reduced motion** (`--reduced`): one still, representative frame. **Console clean:** shader compile errors arrive as `console.error` from `onError`.

Full procedures and probe numbers are in `webgl-verify-perf-details.md`.

## Performance

Cost is roughly pixels × samples. The Raptor runs 28 volume samples (each with four shock-cell terms), a 28-step ground search with 7 bisections, an 8-sample halo, a 10-sample splash curtain and 6 steam samples per canvas, at up to 1.5× device ratio; it runs in SwiftShader but its frame time hasn't been measured on a real GPU. The ripple tank's paper shader measured about 1 ms per draw on a laptop GPU; phone cost is unmeasured. Know which GPU you measured — log `gl.getParameter(gl.RENDERER)` before trusting a frame time. Measure in a real browser before shipping something heavier; if too slow, cut samples first, then `maxRatio`. Spend samples only where they matter (bound the march, start at the ground hit, gate terms on uniforms). Two canvases cost two full-screen passes — clear the empty one. Don't animate `uTime` if nothing needs it. When idle, stop the loop: a shader page at 60 fps with nothing happening is a bug.

## Detail Files

- `~/workspace/custom-skills/anatomy/webgl-camera-ray-details.md` — full `GLSL_ISO` camera contract table, world-space/AA rules, ray-marching, registering shader content to the SVG. Open with `muse.read` when writing shader code that must align with the drawing.
- `~/workspace/custom-skills/anatomy/webgl-layers-api-details.md` — full layer stack with Raptor and ripple-tank worked cases, stack CSS, complete API table, uniform/texture rules, and the minimal page. Open with `muse.read` when splitting a figure across layers or writing a new shader page.
- `~/workspace/custom-skills/anatomy/webgl-craft-details.md` — every craft rule with the bug that taught it. Open with `muse.read` when an effect pops, cuts, bands or costs too much.
- `~/workspace/custom-skills/anatomy/webgl-light-theme-details.md` — the whole light-theme system: ink solving, fade rules, phenomenon recipes with exact numbers, fallback, ink-meets-line rules, and the 21-row reviewer symptom table. Open with `muse.read` for any light-theme shader work.
- `~/workspace/custom-skills/anatomy/webgl-verify-perf-details.md` — shaders on turning groups, full verify procedures with probe numbers, and performance notes. Open with `muse.read` when verifying a shader page, putting a shader on a moving part, or chasing frame time.
