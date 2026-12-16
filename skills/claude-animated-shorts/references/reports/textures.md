# Textures: reference surface painting vs ours, and how to paint ours procedurally

Measured study: 91 reference frames from 14 videos (99 crops, 79 + 14 surface patches, 40 line profiles,
11 water regions, 17 sky spans, 11 cloud crops) against our 61 bridge test stills. All pixel numbers are at
1080x1920 (reference 720p scaled x1.5, our 540x960 previews x2, so our edge widths carry ~2 px of upscale blur).
Hex is sRGB; L*/C* are CIE Lab (D65); FWHM is a dark line's full width at half depth; "edge" is its 10-90 % ramp.
Full method, tables and per-frame numbers: `textures-measurements.md`.

Status: the recipe below is implemented in `templates/bridge/paint.ts` (`planksHD`, `beamHD`, `stoneHD`,
`cobbleHD`, `roofHD`, `grassHD`, `facadeHD`, `waterNear/Far`, `cloudHD`, `chainHD`), `world.ts` (water/sky
shaders, materials) and `build.ts` (facades, roofs), and has evolved there since. Templates are the current
code; this report is the measured targets and the reasoning. Do not paste the prototype over them. Stack at
study time: three.js 0.175, Lambert materials, CanvasTexture via `ctex`/`rng`, no images; prototype passed
`tsc --strict`.

## Bottom line

The reference paints every surface as a few flat colour fields. Painted lines (board gaps, mortar, tile joints)
are thin, about 3-5 px at 1080p. Sun and shade sit in a narrow, bright, saturated range, and only big shapes
vary in tone. Our surfaces missed in five ways:

1. **Too dark.** Deck L* 50 vs reference 72-80. Iron and side beams L* 3-7, where the reference never goes below L* 19.
2. **Too dull.** Sky C* 22-29 vs reference 40-89; golden sky a grey-mauve at C* 16-19.
3. **Lines too heavy and blurry.** Gaps and mortar 1.5-2.5x wider, edge ramps 4-6 px.
4. **Water wrong.** Ripple marks spread evenly at 4-12 % area, forming vertical streaks, no depth gradient.
5. **Flat clouds.** One flat tone vs the reference's three tones with a lavender underside.

Style rule throughout: hand-painted but flat — flat colour fields with gentle broad drift, thin dark lines,
no photographic grain (fine noise hf 0.5-0.8 both sides; keep it clean).

## Painted lines vs geometry ink

Painted texture lines are thinner and lighter than the ink outline: about 0.7-0.9x the ink width and half its
contrast, so surfaces never compete with silhouettes. At 1080p, reference FWHM / edge / ΔL*: plank gaps near
3.6-4.8 / 2.5-3.3 / 25-48; mortar 2.8-4.5 / 2.1-2.9 / 14-21; tile joints 3.3 / 2.7 / 10; clapboard 3.0-4.1 /
2.2-4.0 / 15-19. Geometry ink for scale: 4.1-5.8 / 2.7-3.8 / 23-55 (#32221f / #4c3234). Ours were 5.0-9.4 px
wide. Rule for tuning: painted lines 3-5 px at 1080, at most half the ink outline's contrast.

## Surfaces: measured reference and what to paint

- **Deck planks.** Sunlit boards e.g. #f8bb60 / #dea04b, #ffab49 / #fe983b; muted ship deck #cd9a66 / #bf8c5c;
  median L* 61-74, C* 35-68. Shade bands #7d4e1c / #875c27; porch under roof L* 45; golden dock L* 51, deck L* 35.
  Board-to-board L* std 1.2-4.2 (ours 5-6, a staircase of 4 fills); within-board grain std 1.3-2.6, broad and soft
  (our dark bezier strokes at alpha 0.35 read as extra gaps). Gap FWHM 4.6-5.5 % of pitch (core ~3.3 %), 3.6-4.8 px
  near, 3.3-3.5 mid/far (gaps fade rather than thin), 7.7 extreme close; gap colour #571e00-#6b2903, ΔL* 40-48 in
  sun, 17-37 in shade/golden/DOF (ours: ~12 % of pitch, ΔL* 16-21 — twice as wide, half the contrast). Board edges:
  sunlit lip +4..+7 L* one side, shaded lip -3..-6 the other (porch -6/-7 both). Small dark nails, rare knot
  rings, butt joints; not 2 fixed nails per board.
- **Wood walls, hulls, beams.** Painted clapboard aqua #a0c5c5, lines #72a0aa / #57797a, FWHM 3.0-3.1 px, ΔL* 15-19,
  every 23-28 px; purple #7a3c70, 4.1 px lines. Hull planks #d33414 / #b82e10, C* 77, almost no lines. Timber in
  shade/lamp light L* 27-30 (#692c1a / #883b1c, #642717 / #411513). Our deck side beam was #231001, L* 6.7, a flat
  black band with no plank structure — 20-25 L* darker than any reference timber.
- **Stone, brick, cobbles.** Blocks near-neutral, C* 5-16, L* 60-73: bridge wall #c2b2a5 / #9a8c7f + #f4e2c6
  highlights; castle #cdbdb0 / #9c908f, shade #533f47; flagstones #c4b6b3 family; plaza slabs #eadabc / #d7c5aa.
  Mortar FWHM 2.8-4.5 px, depth 14-21, edge 2.1-2.9 (ours #503f26, 5.4-9.4 px, darker and browner). Light top
  bevel ~+5 L*, dark bottom ~-3; speckles 2-4 px, hairline cracks, chipped corners. Brick #cf5e30 / #dca55f on
  light mortar #f6d9b1, L* 67, true size (our bricks were 1.2 m long). Reference has **no cobbles** — flat slabs
  or dirt with pebble dabs; our regular ellipse grid with dark rims (L* std 20) read as polka dots, so use
  staggered setts with sand joints and no rim.
- **Facades, windows, shutters.** Cream plaster #f3e6d2, salmon #e58e6e, red #df585d, timber #804937 / #785248;
  aqua clapboard #a3cdc7 / #b4dbd4 with trim #fceed5, L* 81. Trim white/cream, thin dark outline. Glass mid-tone
  blue-violet #7b7ea0 / #6670b0, reflections #a9c2d2 / #9ebacd, two diagonal glints — never near-black (our
  gradient rendered near-black in shade). Shutters louvred violet-blue #816e89 / #5a5f9a with slat lines;
  pink curtains #f0d5df / #f5c0c8 in some windows. Crisp trim lines ~3 px at 1080 (our 48 px/m was soft).
- **Roofs.** Terracotta #dc8872 / #c87563 / #ec9c87, L* 64, joints 3.3 px, ΔL* 10, no outline per tile (ours
  L* ~40, joints 9.4 px, ink outline on every tile). Slate from above #bdbfc6 / #dbe0e9, darks #9292a4 / #705960,
  L* 74. Thatch #d49934 / #f0bd59 with #80593d streaks. Sunset/night: snowy #fab8b8, cone roof #2e5ccd.
- **Grass.** Sun #71b038 / #7dbf3f / #588646, L* 66, C* 64; plaza #488e2e, L* 53. Our hue and level already matched in the study stills
  (#70b13b / #67a832, L* 64, C* 66). Difference is variation scale: reference broad (low-frequency variance
  5.7-10, autocorrelation 16-40 px), ours fine and uniform (1.6, 6 px). Shadow teal #305c54. Sparse flowers
  (white, yellow, orange) and short tuft strokes, not noise only.
- **Sand and dirt.** Flat, very low noise: western sand #b0937f (L* 63), town road #c58b43 / #cc9247, castle road
  #b99260, golden road #e3b46b / #ce9c5d. Ground shadows turn blue-violet (#4b3c5a) or warm mauve (#806154).
  Only detail is sparse cream pebble dabs. Our flat #e2c992 approach was fine, just too dark at golden hour
  (rendered #774f1c, L* 36).
- **Rocks.** Two flat planes, warm lit face and cool shade face, almost no lines (line fraction 0-0.04): sea
  cliffs #caae98 / #60737c; pillars #ddc0a6 / #868784; sunset mountain #feb682 / #a67f99; pebbles #bf9d7f /
  #745a55. No rocks in the bridge scene, so no rock recipe was written.
- **Metal and iron.** Painted like a matcap: blue-grey mids, a broad bright band on 25-30 % of the area, darks
  stopping at L* 19. Cannon #e8e7df (30 %) / #8790a6 / #586076 / darkest #282f41; riveted hull #596474, rivets
  #2d3442 with highlight #f1ddb2. Ours rendered chains/iron at L* 3, 16 L* below the reference's darkest iron.
  Fix: `M.iron` #2c2f36 -> #4b5468, painted highlight bands in `chainHD`.

## Water

Reference: a flat, saturated vertical gradient, lighter and more cyan towards the horizon, darker and deeper
near the camera (top-to-bottom drop 10-35 L*). Marks sparse and horizontal on screen, aspect 2-7, angle within
±9°, thinning towards the camera: crest area ~1.5-5 % far, 0-1.6 % mid, 0-0.9 % near (marks count at >6 L* from
local median). Each crest +8..+13 L* with a dark trough right under it (-8..-9 L*). A few long thin glints,
1-3 px by 30-100 px. No reflections or mirrored geometry; sunset lake only sky colour plus warm light blobs.
Saturated sunset water: blue #4482b3 or violet-navy #262246, not dull navy (ours golden #213b4e, C* 14).
Ours had no depth gradient, marks 2-10x too dense near camera, and vertical streaks (aspect 0.7) in side views
because 30-100 px strokes along u face the camera. Fix: depression-angle gradient in the shader plus two
data-texture bands (`waterNear` 8 m sparse, `waterFar` 40 m dense; R crest, G trough, B glint,
`colorSpace = NoColorSpace`), short deep randomly-turned arcs so foreshortening makes horizontal dashes from
any heading. Colours per light (near / mid / far / crest / trough / glint): day #0c5a8c / #1679ad / #2a9cc8 /
#5fcfe6 / #0a4774 / #e8fbff; golden #23306a / #3e5594 / #b98a9e / #d9a088 / #1a2350 / #ffe2b0. Shader code and
the 11-region table: detail files.

## Sky and clouds

Sky: reference day stops are saturated blues, C* 35-89 (e.g. #59abff-#66baff, #0b6ced-#1881fd, #0a4ce6-#4991fc);
golden turns hue through coral, pink and lilac at C* 31-67 (#d27472-#ffca83; #c18dde-#feb0c6; #312384-#ec5080);
dusk/night stays saturated (#1849b4-#1857c8, C* 66-69). Ours was half the chroma and 5-10 L* paler because
`mix(hor, top, pow(h, 0.55))` with h = sin(elevation): a level camera at vfov 36° sees elevations 0-18°, so the
frame top is only a 52 % mix and the saturated `top` never shows. Golden went grey because mixing blue #5a66b8
with orange #ffc48c passes through grey. Fix: 4 stops by elevation — day #d8ecf7 (0°), #8ccbf8 (3°), #4aa3f2
(12°), #2a7fe6 (30°+) — frame top then reads #3d95ee in day light; golden #ffd08a (0°), #ffad7e (4°), #e9849a (14°), #8c78c4 (32°+). Fog colour near the
horizon stop: day #d8ecf7, golden #ffd08a.

Clouds: chain of round lobes biggest in the middle, cauliflower crown, flat bottom, 100-640 px wide at 1080.
Three tones: lit crown #f1f6fc-#fbfafd (L* 97, warm #faedd7 in haze), mid #e5edf9 / #dadae9, lavender underside
#b6c1f2 / #c7cedf / #d1d4e1 concentrated in the bottom third. Edge ramp 8-20 px for big cumulus (3.3-8.4 bands,
1.9-2.1 small crisp). Nine of eleven have no outline; small far crisp clouds sometimes get a -13 L* ink rim.
Sunset #f99a84 / #ea827c / #cf727c; dusk #daa07e / #9e96ab / #7b88af. Ours was one flat tone (#f0f0f0, 83 %),
edge 4.3-4.8 px. Fix: `cloudHD` 1024x512, three blurred layers offset up-left, flat soft bottom; separate day
and golden palettes (a multiply tint cannot make the cool belly) — study values day #fbf8f1 / #e1e5f3 / #c3cbe9,
golden #ffd2a8 / #f2a08f / #a98fc4.

## Texel density

Screen density at vfov 36° on 1080x1920, surface facing camera: px/m = 1920 / (2 · D · tan(18°)) = **2954 / D**
(0.5 m: 5908; 1 m: 2954; 2 m: 1477; 5 m: 591; 10 m: 295; 20 m: 148; 50 m: 59; 100 m: 30). Along the depth axis
of a grazing surface multiply by sin(grazing angle). Reference magnification estimated from painted-edge ramps
(after removing 720p blur; ramp ≈ sqrt((0.8 M)² + 1.5²)): mortar/clapboard M ≈ 2-3, plank gaps near ≈ 3.7,
extreme close deck ≈ 5.7. **Target: M ≤ 6 at the closest lens, M ≤ 3 at working distances**;
required texels/m = px/m / M.

Recipe densities: deck top `planksHD` 2048 px / 2 m = 1024/m (M 5.8 at 0.5 m, 2.9 at 1 m; anisotropy 16);
deck side `beamHD` 341/m along, 512/m vertical; towers `stoneHD` 1024 / 2 m = 512/m (quay on 4 m tile = 256/m,
0.5 m blocks); cobbles and grass 1024 / 4 m = 256/m; roofs 256/m, no ink; facades 96 px/m capped at 2048 px a
side (72 px/m if house count makes them heavy — still halves the old blur); chain 512/m; water two bands
(1024 / 8 m near, 1024 / 40 m far) so marks keep constant on-screen size; clouds 1024x512, ~1 texel per px.
Memory RGBA + mips: planksHD 22 MB; each 1024² texture 5.6 MB (~75 MB for stone/cobble/grass/5 roofs/2 water);
beam + chain + 8 cloud sprites ~25 MB; facades ~4 MB per 10x10 m front. Per-surface now/target table: detail.

## Recipe notes that still bind

All painters tile seamlessly in x; scattered marks also wrap in y. Key parameters per painter (canvas, colours,
strokes) are in `textures-recipe.md`; the binding choices: deck gaps 8 px #66300f + 1 px rim (~4 % of pitch),
sunlit lip 3 px rgba(255,238,200,.35), shaded lip 18 px gradient; grain long, thin, low contrast, never as dark
as a gap; stone joint 7 px (5.5 % of course), top bevel 6 px, speckles, cracks on 15 % of blocks; roof joint
2 px at alpha 0.22 with course shadow carrying the pattern, **no per-tile ink**; facade glass #8d9cdb -> #5761a8,
curtains on 35 %, brick at true 0.25x0.085 m on #e9d3b4; grass broad patches (r 120-320) + 1400 V-tufts + 12
flowers per 4 m tile. Wiring cautions from the study: deck side gets its own `beamHD` material — do not swap
`M.wood` (posts, ribs, rails, sign use box UVs; the 7-timber layout would be wrong there), instead lift `beam()`
itself (base #6b4428 -> #a8743f, strokes to rgba(85,48,20,.16) lw 2-3) so any wood stays above L* 25 in shade.
Roof palette lifted towards reference: #b5503c -> #d27a62, #8a4a3a -> #b8644f, #a35a3a -> #c9775a, #6b5a7a ->
#8e7aa0, slate #5b6470 -> #8f97a8.

Shot-level rules for whoever tunes lights:
- **Sunlit deck L* 72-80 on screen.** Albedo-to-screen transfer measured on the deck is about **-8 L\* and +7 C\***,
  so under the study pipeline use lighter fills `["#fdd3a0", "#f7ca96", "#ffdaa8", "#f2c48e", "#fad09b"]`
  (L* 82-89) to land at L* 74-81; the prototype's default fills (L* 75-82) assume a neutral pipeline. If the deck
  is still short, raise the albedo before the sun.
- **Shade floors:** timber L* 27-35, deck shade ~45, iron no lower than L* 19. Only ink and gap cores go darker.

Prototype check (CPU preview, 540x960, 4x4 supersampled, camera 6 m above water): river gradient #2e9dc8 ->
#0c5a8c top to bottom, crest area 1.6 / 1.0 / 0.8 % far/mid/near, aspect 3-4, crest ΔL* +12.3-12.6 — inside
reference ranges; mark width at the low end, widen arcs ~20 % if they look small. Deck from the 0.36 m lens:
boards L* 74-76, gaps 2-4 % of pitch, gap depth 52 L* before lightening the core to #66300f (target ~45,
reference 40-48); gap FWHM ~24 px at 0.5-0.9 m, 3.2 % of pitch.

## Acceptance checks after a render

Re-measure new stills (study scripts `measure_patches.py` / `water.py` / `sky.py`, not shipped in the skill):
deck sunlit median L* 72-80, C* 35-55, hue 70-78°; deck gaps FWHM 3.5-5 px near, ΔL* 40-48, ≤ 5 % of pitch;
water gradient ≥ 10 L* drop over the whole water area, crest area far 1.5-5 %, mid ≤ 1.6 %, near ≤ 0.9 %, mark
aspect 3-6; day sky top-of-frame C* ≥ 45; golden sky C* ≥ 40 on every stop, no grey midband; clouds 3 tones,
underside L* 79-86, lavender hue 250-280°, edge ramp 8-20 px; iron/chains darkest 10 % at L* ≥ 18 with bright
band present; mortar and tile joints FWHM ≤ 4 px.

## Priority order (by visual impact)

The study's ranking of the fixes, now implemented; use it to order work in a new scene or if a surface regresses.

1. Sky gradient (20-35 % of wide frames; half the reference chroma, golden grey-mauve).
2. River water (20-40 % of river shots): depression-angle gradient, sparse horizontal marks thinning to camera,
   no vertical streaks, saturated golden.
3. Deck planks: L* 72-80, gaps half as wide and twice as dark (~4 % of pitch), lit/shaded lips, 1024 texels/m.
4. Stone and cobbles: neutral lighter blocks (C* ~10, L* ~75 in sun), mortar a third thinner and much lighter
   (ΔL* ~18), staggered setts instead of polka dots.
5. Iron and timber out of black: `M.iron` #4b5468, `chainHD`, `beamHD`, lighter `beam()`; painted highlight bands.
Then: 6. `facadeHD` 96 px/m, mid-tone glass, white trim, no heavy ink. 7. `roofHD` no per-tile ink, lighter
palette. 8. `cloudHD` three tones, lavender underside. 9. `grassHD` broad patches, sparse flowers.

## Caveats

- Our stills were 540p JPEG previews; our edge/line numbers carry ~2 px upscale blur, true 1080 renders are
  slightly sharper. Colour numbers unaffected.
- Screen colours combine albedo, lights and grade. Albedos were tuned to the study day light (flat deck under it
  ~x0.93-1.03 per channel, linear). If lighting/grade change exposure, keep the on-screen targets, re-tune albedos.
- Reference has no cobbles and no suspension chains; those recipes follow its general rules (flat tones, thin
  light joints, painted highlight bands), not a measured counterpart.
- CPU previews had no mipmaps or lighting; re-measure on real renders.
- The study was private: nothing uploaded, the Remotion project not edited or rendered at study time.

## Detail Files

- `references/reports/textures-measurements.md` — full method, study-folder file list, and every measurement
  table (deck, wood, stone, facades, roofs, grass, sand, rocks, metal, lines, 11 water regions, sky stops,
  clouds) with per-frame colours. Open with `muse.read` when you need a specific measured number.
- `references/reports/textures-recipe.md` — texel-density table, per-painter parameter table, study-time
  `world.ts`/`build.ts` changes with water and sky shader code, shot rules, acceptance checks, prototype numbers.
  Line numbers there are superseded by `templates/bridge/`; open for design values and shader logic.
- `references/reports/textures-paint-prototype.md` — the `paint_recipe.ts` prototype painters. Superseded
  as code by `templates/bridge/paint.ts`; open only for the measurement rationale in its comments.
