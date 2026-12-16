# Lighting: reference vs ours

Private study. Numbers come from 67 reference study frames (20 videos, 720x1280, captions masked), 539 frames
every 2 s for grade stats, and 36 of our stills (540x960, scaled to 720-wide equivalents for pixel widths).
Scripts, CSVs and crops are in `references/lighting/`. No stills were rendered and nothing in the Remotion
project was edited. Recipe values are starting points from a numerical model of our render path
(`scripts/model.py` — three r175 Lambert + hemisphere + directional, PBR-Neutral tone map, sRGB; it reproduces
our measured shadows, e.g. slab predicted #687175 vs measured #616868), tuned by the calibration loop below.
Full tables and code are in the detail files at the end.

## The gap

| What | Reference (measured) | Ours (measured) | Gap |
|---|---|---|---|
| Day shadow, same surface shade/lit | Y **0.49-0.52** on wood (0.37-0.65 overall); R .54-.56, G .46-.50, B .47-.50: slightly redder, **more** saturated (sat +.02-.13) | Y **0.25-0.38**; deck B ratio .11-.18 (muddy orange); paving goes grey (sat .17 → .07, hue 40° → 176°) | ~2x too dark, colour lost, grey/blue |
| Sunset shadow, shade/lit | Y **0.15-0.27**; R .08-.15, G .16-.30, **B 1.35-3.04**: violet-blue on orange ground (#db9044 → #5b5173). Impossible with additive light — a stylised shadow colour | Golden ground V .30-.47, sat .74-.95 dark olive/brown everywhere, no light/shadow pattern; model shade/lit ≈ (.55, .64, .81) | No golden shadows at all |
| Key vs camera | Day: 6/20 side-back from screen right (az ~50-70°), 7 frontal-soft (facades), 2 top. Sunset: **10/15 backlit** (az 0-40°, el ~3-15°), long shadows toward camera | 29/41 camera keys front-lit (sun 116-163° from view axis), 9 side, 3 back; all 6 golden keys 114-156°, **no backlight** | Flat front light; golden lit from behind camera |
| In-focus shadow edges (10-90%, px @720) | 3-12 px; foreground 16-124 px soft only from **DOF** | 3-10 px | Same range — DOF is the gap (depth.md), not edges |
| Contact / AO | No SSAO-like darkening; ink line + cast/blob shadow; small props a short ramp (bowl 25% darker, gone in 8 px) | None | Add only blobs under characters |
| Character ground shadow | Day: soft **blob** offset away from sun, Y .52-.74, edge 3-12 px. Sunset: long soft figure shadows | Hard full-silhouette card shadows (rifles, legs) in every light | Blobs by day, soft long shadows at golden |
| Heads | V **.97** (.86-1.0) in every light; sat .03 day → .23 sunset → .21 night; side gradient \|lr\| **.14** toward key; top brighter (tb −.11); rim 1.03 (none) | V .82 (.65-.92); shade heads grey #ae9786 (V .68); golden #bd7c48/#a46d41 (sat .61-.62, V .64-.74); gradient .008 (flat) | Grey in shade, orange-dark at golden, flat |
| Sky (day top) | #238bf4/#0a6beb/#377ff1/#5ca3e0 (sat .59-.96) over pale horizon (#b5d9fb-#f1e3d4) | #8bb5e6 top, #9abfe9 low (sat .34-.40, no gradient) | Washed out; fix in depth.md 6.5 |
| Grade (day) | L* p2 15.5, p98 95.3, vivid .28, dark hue 39° C 12 (warm darks) | L* p2 1.2, p98 79.6, vivid .05, dark C 4 (grey darks) | Darks crushed/grey, highlights dull |
| Specular | Only metal: copper pot, cannon, armour, iron ball | None (all Lambert) | Iron/steel could get one highlight |

Az is from the view axis: 0° = sun straight ahead (backlight), 90° = side, 180° = behind camera; estimates ±15°,
read from cast-shadow direction/length and lit/dark sides. Our current `LIGHTS.day.sun` (−0.45, 0.8, −0.4), el 53°,
is on screen right in 38/41 keys (exceptions: three golden keys, shots 11-12); front >115°: 29 (shots 1-3, 5-8,
10, 14, 15), side 87-115°: 9, back <60°: 3 (shot 4 only).

## Rules from the measurements

**Shadow colour** (same-surface pairs, per-channel linear ratios; full pair table in detail file).
- Day: shadow ≈ 0.5 × lit, keeping the surface hue with a little more saturation — warm on wood, green on
  grass, bluish only on grey metal (steel grating B .81).
- Sunset: a violet-blue replacement colour, blue up to 3x the lit blue. Interiors likewise: light patches are
  colour replacements (yellow patch on green wall, B x4.85). Night shade under warm lamp also lifts blue (B .91).
- These ratios need a shader mixing lit and shadow colours; light intensities alone cannot produce them.
- Why ours fail: shade is hemisphere + fill only, physically (0.28, 0.36, 0.50) of lit; the PBR-Neutral toe
  (`x − 6.25x²` when channel minimum < 0.08) crushes warm shadows' small blue channel and greys stone. At
  golden the 14.5° sun adds little to horizontal ground, so ground is shade-level everywhere.

**Edges, contact, ground shadows.** In-focus reference shadows are crisp (0.4-1.7% of frame width, 3-12 px
@720); every very soft shadow sits in DOF-blurred foreground (sunset foreground 16-124 px; dusty sun-shaft edge
48 px is volumetric). Keep a crisp shadow map; softness comes from depth.md's lens blur. No screen-space AO:
contact is ink line plus cast/blob shadow; only small props get an 8-11 px ramp, which is their cast shadow.
Day characters get an offset elliptical blob (Y .52-.74); sunset, long soft figure silhouettes; interiors often
no shadow at all. Do not add SSAO.

**Characters (flat cards).** Heads never below V .86, take the scene light colour as tint (day #f8f1ef,
sunset #fddeb6/#fde7d0, warm lamp #fcdfbd, moonlight #b1ace7/#edd9f7, window #d9b5e7), soft side gradient
~14% toward the key, slightly brighter top, receive shadows/light patterns (a window stripe crosses the face
in i08) but dim only a little, no rim line. characters.md adds a soft shadow-side crescent (0.88-0.89x,
lavender ×(0.92, 0.90, 0.96)) and stronger torso gradient (1.0 → 0.55-0.66). Ours are flat (emissive 0.36
pasted-on look), grey in shade, over-orange/dark at golden.

**Glow, specular, rim, haze, grade.** Only the golden sun is needed from the glow measurements: r50 ≈ 13-26%
of frame width at the frame edge (setting sun core 90 px, r50 188 px @720; depth.md 6.4 bloom). Specular is
one soft broad highlight on metal only; wood, ground, characters none. No rim: sunset backlight reads as bloom
and haze around silhouettes. Haze: day distance blue (hills #94cefe, cliffs lavender #a7a3af), sunset pink/peach
(#db9594, #d1a57c), night fog violet #877aea; exact sky/fog in depth.md 2.2/6.5. Grade: reference sunset
split_b (warm brights − darks) +26 vs our golden +4.2, dark band magenta-red 8°/C 15.4 vs our orange 57°/12.7 —
the two-tone shadow colours fix dark-band hue/chroma (warm by day, violet at sunset); exposure/highlights
belong to the grade report.

Method in brief: lit/shade patches on one material (hand boxes or Otsu 2-cluster split of log-luminance),
averaged in linear light; edges by logistic fit (10-90% = 4.394·σ); heads as pale blobs in a dark ring, 30
checked by eye, plane fit for gradients; radial median glow profiles; Lab grade percentiles. Scripts and check
crops are listed in the detail file.

## Recipe (three 0.175, postprocessing 6.37.2)

Every world material (Lambert from `lam()`/`toLambert()`) gets stylised **two-tone** shading:
`albedo × mix(shadeCol, litCol, sunTerm)`, where `sunTerm` = real shadow-map visibility × soft N·L terminator,
shadow colour per preset from the measured ratios. Character cards get their own light-colour tint with a
bright floor and side gradient, no emissive. The sun is placed **relative to each shot's camera** and frozen
for the shot. Shadow visibility is captured inside three's own light loop, so nothing is computed twice.
Full code (`lights.ts`, new `src/videos/bridge/shade.ts`, `world.ts`, `cast.ts`) is in the recipe detail file.

Preset headline values (linear RGB multipliers, may exceed 1; sky/fog fields are depth.md's, merged in code):

| | day | golden |
|---|---|---|
| az / el | 75 / 48 | 15 / 9 |
| lit | [1.54, 1.47, 1.35] | [1.42, 0.79, 0.48] |
| shade | [0.80, 0.71, 0.83] | [0.176, 0.206, 0.72] |
| lift | [0, 0, 0] | [0.035, 0.03, 0.075] |
| lambert / sideK / term | 0.35 / 0.82 / 0.2 | 0.35 / 0.82 / 0.07 |
| charTint / charShade / charGrad / bodyGrad | [1.0, 0.94, 0.92] / 0.86 / 0.07 / 0.2 | [1.0, 0.78, 0.56] / 0.88 / 0.1 / 0.25 |
| sideTint | [0.92, 0.90, 0.96] | [0.85, 0.80, 0.95] |
| blob / actorShadow | [0.62, 0.58, 0.58] / false | [0.75, 0.74, 0.9] / true |
| bias / normalBias | −0.00025 / 0.015 | −0.0006 / 0.03 |

- Per-shot `sunAz?`/`sunEl?` override in `SHOTS` when a facade must be front-lit (e.g. shot 2 town wide, az 120).
- Golden az 15/el 9 puts the sun just outside the right frame edge for every golden camera; halo enters frame,
  2 m cards cast ~13 m shadows toward camera, as in s01-s04.
- `charTint` is measured for white heads. If heads keep peach skin #f7d6b6, use golden [1.0, 0.88, 0.76] and
  day [1.0, 0.97, 0.96] so head saturation stays ≤ .37 instead of .46.
- Predicted (model, up-facing ground, Neutral tone map): day wood #db9349/#a76832 Y .50, sand #f2d291/#c7a57b
  .60, stone #efdfbf/#bfaba3 .57, grass #82c44f/#5d8f37 .50; golden sand **#dc9244/#565072** Y .25 (ref
  #db9044/#5b5173), stone #d49864/#515598 .28, grass #708213/#14483a .26, wood #bd6010/#45232e .14; brick wall
  in shade #973114 day, golden #450620 + lift → plum.
- Card shader with skin #f7d6b6: day lit head #ecc6a4 (V .93), in shadow #e2bb9c (V .89, vs the current #ae9786
  V .68); head gradient ~−14% at far edge, torso −20 to −25%. Head-zone split (v 0.55-0.62, centre 0.72)
  assumes the 600x1000 card, head in top third — adjust if characters.md proportions change.

**Applying it.** `lam()` and `toLambert()` wrap the Lambert in `twoTone()`; water material too, so the bridge
shadow on the river takes the shade colour. Metal only: `M.iron` Phong #2c2f36, specular #8a8a8a, shininess 60;
`M.steel` #9aa3b3, specular #b0b0b0, shininess 45, both through `twoTone()` (specular stays shadow-masked).
`world.ts`: camera-relative sun from the shot's first-frame camera, uniforms from the preset, fill intensity 0,
sun disc sprite at cam + sunDir*900 (depth.md 6.4). Contact blobs are one instanced multiply-decal (renderOrder
0.5, cards renderOrder 1): ellipse 0.7 × 1.1 m, offset 0.25 m away from sun, multiply `L.blob` (day Y ≈ .59),
soft rim outer 28% of radius ≈ 0.1 m (~10-14 px @720 medium shot); skip `crowd: "water"` and swing riders;
delete `a.mat.emissive.set(tint)`, set `a.mesh.castShadow = L.actorShadow`. By day cards do not cast (az 75 is
15° off the card plane — a thin sliver; reference shows blobs); at golden they cast long silhouettes plus a
light blob. This refines characters.md's "keep the cast shadow + blob". `cast.ts`: `cardShade()` Lambert,
alphaTest 0.5, DoubleSide, alphaToCoverage, receiveShadow (dims only to 0.86-0.88), no emissiveMap; the
customDepthMaterial (RGBADepthPacking, alphaTest 0.5) stays.

**Shadow map.** Keep PCFSoftShadowMap, mapSize 4096, focus-fitted frustum `Rr = clamp(dist·1.15 + 7, 12, 95)`
(texel 6 mm close-up, 4.6 cm wide); in-focus edges stay 3-10 px @720 as in the reference — no PCSS or big blur.
Bias day −0.00025, normalBias 0.015·Rr/12; golden −0.0006, 0.03·Rr/12 against grazing-ground acne (with two-tone
colours acne shows as violet speckles — check the swing shot first). Golden reach: a 2 m card at el 9° throws ~13 m, so keep `Rr ≥ 14` — the clamp of 12 is just enough near the
camera; use `Math.max(Rr, 16)` when `s.light === "golden"`. Only if edges still look too crisp after DOF: VSM
(`shadows="variance"`, radius 3, blurSamples 12), at a blur-pass cost; light bleed is fine at these ratios.

**AO.** Do not add SSAOEffect: the reference has none, and in postprocessing 6.37 it needs a NormalPass — a
second full render ignoring our alpha-tested cards — adding grime the reference lacks. Contact comes from
blobs, the ink line, and two-tone cast shadows. (Optional interior SSAO settings are in the recipe detail file.)

## Calibration loop (first render after implementing)

1. Render the same test stills (b_100, b_1810, b_1900, c_1450, b_1500, b_1680, c_1745).
2. In `references/lighting` run `python scripts/run_auto.py` (Q01/Q02), `python scripts/run_pairs.py`
   (P01/P02; boxes are pixel coordinates, re-pick if framing moved), `python scripts/heads_ours.py`,
   `python scripts/grade.py`.
3. Targets: day deck/paving shade/lit Y **.45-.55**, R ≥ G ≈ B, sat not below lit; golden ground lit V ≥ .75,
   hue 25-35°; golden shade B ratio ≥ 1.3 (aim 2-3), hue 240-260°; heads V ≥ .86, |grad_lr| .10-.17, grad_tb
   −.05 to −.13; day dark-band C ≥ 10, hue 20-60°; sunset split_b ≥ +15.
4. If a shade ratio misses, scale that `shade` channel by target/measured and repeat; the Neutral toe makes it
   slightly non-linear, so 2 rounds usually suffice.

## Top 5 changes by visual impact

1. **Two-tone shadow colours** (`shade.ts` + `twoTone()` + LIGHTS lit/shade) — every frame: day shadows from
   grey-muddy Y .25-.38 to warm Y .50 with saturation kept; golden shadows violet-blue (B ≈ 3x lit).
2. **Golden as backlight** (az 15°/el 9° + depth.md sunset sky/sun disc) — long shadows toward camera, lit
   ground V ≥ .75, violet shade, sun glow at frame edge; shots 11-13 stop being "dim orange day".
3. **Card shading** (no emissive, scene tint, floor .86, head ~14%/torso ~20-25% gradient, lavender far side)
   — heads stop going grey (V .68 → .89) or orange-dark (sat .62 → ~.3).
4. **Day key from the side, frozen per shot** (az 75/el 48) — shadows run across frame, facades get lit/shade
   sides instead of flat front light in 29/41 keys. (Sky/fog, depth.md 6.5, ranks beside this.)
5. **Character ground shadows** — offset soft multiply blobs (Y ~.6), card casting off by day, on at golden;
   replaces hard rifle-and-leg silhouettes.

Metal highlights are small by comparison.

## Detail Files

- `lighting-measurements.md` (same folder) — full method, per-frame key-direction table, same-surface shadow
  pairs, penumbra/contact measurements, head/glow/grade tables, comparison crops, script/CSV/crop inventory.
  Open with `muse.read` when checking a number or re-running a measurement.
- `lighting-recipe-code.md` (same folder) — implementation code: `lights.ts` presets with sky/fog and
  three-light fields, predicted results, `shade.ts` two-tone + card shaders, `build.ts`/`world.ts`/`cast.ts`
  changes including blob instancing, optional SSAO snippet. Open with `muse.read` when implementing the recipe.
