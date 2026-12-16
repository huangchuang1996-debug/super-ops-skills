# Characters: how the reference builds its 2D cast, and the spec for ours

Only general construction rules were taken from the reference; none of its characters (chef, cowboy, potato-heads and so on) is copied. The measurements behind this spec (96 frames from 20 reference videos, 38 head-contour fits, 15 full-body crops) are in `characters-measurements.md` beside this file. The spec below is implemented as construction v2 in `templates/bridge/toon.ts`, with light direction and texture caching in `templates/bridge/cast.ts`; where this file and the live code differ in detail, the live code wins.

**The diagnosis.** The user was right about the bodies, but the head problem was not "too round":

- **Heads.** Reference heads are rounder than our pre-v2 cast: slightly wider than tall (H/W 0.93) against our old tall ellipses (1.17). What makes them look hand-drawn is that the shape is not a perfect ellipse — a slightly pointed crown, a fuller jaw narrowing toward the chin, about 10% left/right asymmetry, a few degrees of tilt, a plum outline about 3× thicker on the bottom/shadow side than at the top, eyes and mouth shifted toward the side the character faces, and no blush and no catchlights in the eyes.
- **Bodies.** Reference adults are about 3.5 head-heights (HH) tall: a bean-shaped torso on long legs drawn as single thin ink strokes, with ink-dot hands. Our pre-v2 adults were 2.7 HH with limbs about 5× too thick, skin-coloured ball hands and big oval boots — kid proportions, which read as "chibi sticker".

Units used below: `W` = head width (face fill inside the outline), `HH` = head height, `u` = 1% of W (≈2.36 design units for adults), angles are canvas angles (0 = right, 90° = down).

## Measured reference rules (summary)

- **Head contour** (front view, median of 23): H/W 0.93, egg taper −0.125 (narrower at the chin), crown exponent 1.70 (slightly pointed), jaw exponent 2.26 (fuller), asymmetry +0.10 (one side wider), tilt a few degrees per character, contour wobble about 1% of W. The silhouette bulges on the side the face is turned to, and the eye pair shifts that way by +0.08 W on average. Three-quarter heads measure H/W 1.04 with about 19° tilt.
- **Outline:** median width 5.0% of W, thick/thin ratio 2.9–3.5 around one head, thinnest at the top (0.65× the head's median), thickest at the bottom-right (1.11×, median angle 64°) — the thick side sits away from the light and toward the ground, and flips when the light does. Ink is dark plum, core #201628–#2f1d28 (warm under orange light), never crushed to black. Inner detail lines run 0.6–0.9× the outline; clothing seams and pockets about 0.4×.
- **Face colour and shading:** fills are near-white or cream/skin, median luma 0.93. Shading is a soft crescent on the side away from the light — flat to r ≈ 0.6R, falling to 0.88–0.89× by 0.8R, about 150° wide — not a hard cel edge. The shadow tint is lavender on white heads (×[0.92, 0.90, 0.96]) and warm on skin (×[0.96, 0.86, 0.84]), and it follows the scene light. No measurable grain; faces are clean. Blush on 0 of ~40 faces (one character has freckle/stubble dots); catchlights on 0 of ~40.
- **Features:** eyes 0.26 W apart centre-to-centre, on the head's centre line. The default eye is a lidded half-disc (0.18-wide lid line, dark half-disc 0.18 × 0.10–0.12 below it) giving a deadpan look; also flat dashes and vertical-oval dots. Shock eyes are white sclera circles 0.21–0.24 W across, almost touching, with small pupils. Brows are 0.17–0.18 × 0.045–0.055 W, tapered, at y −0.20 W, often with one brow higher. Mouth at y +0.19 W, shifted to the facing side; neutral mouth a short tilted dash 0.09–0.14 W; grins show a white teeth box with ink dividers; mouth interior about #54212a. No nose or ears in front view; in 3/4 view a small nose tick on the facing side and hair wrapping the back.
- **Bodies** (adult median of 10 measured): 3.5 HH total (3.3–3.7), chin→torso bottom 1.1 HH, torso bottom→sole 1.4 HH, torso width 0.80 W. Kids are 2.7–3.0 HH with near-adult heads. Legs are one ink stroke 0.05–0.08 W with no knees and a slight curve, A-stance (feet ≈0.45 W apart, hips ≈0.3 W); arms are ink strokes ≈0.05 W starting inside the torso sides, no shoulders or elbows; hands are filled ink dots 0.08–0.15 W, no fingers, props held by the dot; feet are short round-capped strokes 0.15–0.25 W long pointing outward (front) or forward (side). No neck; the head overlaps the torso top.
- **Torso:** a vertical bean/capsule, top narrower and hidden under the head, widest at 60–70% of its height, bottom fully round, with the same thick-thin outline as the head. Torso shading is much stronger than faces: 1.0 → 0.55–0.66 from lit to shadow side as a smooth gradient, about half with a light rim just inside the shadow-side edge. At most about 5 clothing elements per torso (button dots 0.04–0.06 W, pocket, belt, tie, collar, stripes), flat fills with thin inner lines.
- **Hats, props, poses:** hats sit low, covering the top 25–40% of the head, base edge following the skull as a shallow "smile" curve (sag ≈0.05 W), tilting with the head, brim sticking out on the facing side. Props are held by dot hands on thin arms, outlined at 0.6–1.0× weight. Torso lean 3–8°, head tilt typically ±5°, one arm usually doing something while the other hangs, feet turned outward; bodies are rarely perfectly symmetric. Ground shadows are real 3D cast shadows plus a soft contact blob under the feet (0.5 W × 0.06 W, alpha 0.3, blurred) — a lighting topic; keep our cast shadow and add the blob.
- **Side and 3/4 views:** features slide 0.1–0.15 W toward the facing side, small nose tick, hair or hat wraps the back, torso becomes a narrower bean (≈0.6 W), legs still two thin strokes with the far one darker.

## Drawing spec for our cast (600×1000 design units, soles at y=975)

### Builds

`W = 2a` is the head's path width; `HH = 2b`. Kid heads are almost adult-sized; only the body is shorter. This replaces the old `head: 1.15` with a `build` flag.

| build | used for | head a / b (W × HH) | chin→torso bottom | legs (torso bottom→sole) | total | torso width |
|---|---|---|---|---|---|---|
| adult | riflemen, parent, townsfolk | 118 / 111 (236 × 222) | 1.10 HH = 244 | 1.40 HH = 311 | 3.5 HH; crown at y≈198 | 0.80 W = 189 |
| stout | officer | 118 / 111 | 1.15 HH = 255 | 1.32 HH = 293 | 3.47 HH | 0.92 W = 217, rounder belly |
| kid | kid | 112 / 108 (224 × 216) | 0.85 HH = 184 | 1.00 HH = 216 | 2.85 HH; crown at y≈359 | 0.72 W = 161 |

### Head contour (`blobPts` / `headBlob`)

A superellipse with separate crown/jaw exponents, egg taper and one-side bulge. Base values plus per-character variation from a seed (`who.i`):

| param | front base | per-character spread | side view | 3/4 view |
|---|---|---|---|---|
| b/a | 0.94 | ±0.04 | 0.94 | 1.02 |
| egg | −0.12 | ±0.03 | −0.10 | 0 |
| nTop | 1.75 | ±0.15 | 1.8 | 2.2 |
| nBot | 2.30 | ±0.15 | 2.3 | 1.9 |
| asym | +0.08 × facing (random sign when facing = 0) | 0.06–0.10 | +0.12 (jaw toward the front) | +0.08 |
| rot | ±4° random | — | +3° | ±12° toward the facing side |
| noise | 0.8% radius, harmonics 2–4, seeded phases | — | same | same |

### Line weights

| line | width | rule |
|---|---|---|
| head and torso outline | w0 = 5u ≈ 11.8 | `w(θ) = w0·(1 + 0.45·cos(θ − θthick))`, thin 6.5, thick 17.1. `θthick = atan2(−sin(light) + 0.8, −cos(light))`, 65° for upper-left light (measured 64°) |
| hats and props | 0.85 × w0 | uniform, round joins |
| legs | 5.8u ≈ 13.7, `mix(pants, INK, 0.55)` | no tube or rim; slight bow |
| feet | 7.5u ≈ 17.7 thick, 16u ≈ 38 long | outward in front view, forward in side view |
| arms | 5.2u ≈ 12.3, `mix(jacket, INK, 0.5)` | back arm before the torso, front arm after |
| hands | ink dot r = 5.5u ≈ 13 | — |
| brows | tapered 5u inner → 2.5u outer, 17u long | — |
| eye lid / dash / arcs | 3.8u | — |
| mouth line | 4u | — |
| clothing internal lines | 1.5–1.8u | belt rims, pockets |

Minimum width: at texture tier k=0.4, keep every line ≥ 1.5/k design units (≈4) so lines survive mip-mapping.

### Colours

| role | hex | note |
|---|---|---|
| INK | #241726 | dark plum; reference core #201628–#2f1d28 |
| skins | #ffe2c2, #f5c9a0, #ecd0b6, #c99067 | must land at luma ≥0.85 on screen |
| skin shadow | `mul(skin, [0.96, 0.86, 0.84])`, e.g. #ffe2c2 → #f5c2a3 | soft crescent only |
| optional pale "townsfolk white" head | #fbf8f4, shadow ×[0.92, 0.90, 0.96] = #e7dfea | lavender |
| rifle-green coatee | #357650 | shadow ×SH_CLOTH = #234e3b |
| cross belts | #f1efe6, rim INK 1.8u | white belts as briefed |
| buttons | rifleman #d9dde0 (pewter), officer #e8c45a (brass) | — |
| trousers / leg strokes | #3d4440 → stroke #2f2b32 | — |
| boots / feet | INK | kid: #f4f1ea with ink rim |
| shako | body #3a3d47, shadow #24262d, peak #16171b, badge #c9ccd2, tuft #2b7a4b; officer band #e8c45a | lighter than black so the plum outline reads |
| officer sash / moustache | #c0353a / #4a3020 | — |
| kid | jacket #f08a2c, pants #3b5b9a, cap #e2453c (brim ×0.8) | — |
| parent | coat #7b5ac9, hair #5a3b2a, shoes #5a3b2a | — |
| mouth / tongue / sclera / sweat | #5a1e28 / #e86e78 / #ffffff / #9fd4ff | — |
| blush (#f3aa98) | dropped | the reference has no blush |

### Face library

Layout: eyes at x = cx + 7u·facing ± 13u (shock: ±12u), y = cy; brows at y = cy − 20u (−17u under a brimmed hat, face drawn after the hat); mouth at x = cx + 8u·facing, y = cy + 20u. Brow numbers are [inner, outer] offsets in u, + = down. No blush, no catchlights in any expression. Optional per-character quirk: the facing-side brow sits 2u higher (skeptical).

| expr | eyes | brows | mouth |
|---|---|---|---|
| neutral | lidded half-disc (rx 7u, ry 6u under an 18u lid line) | [0, −1] | dash 11u, tilted 0.8u (smirk) |
| stern | lidded | [+3, −2] (V) | frown arc 13×3.5u |
| grin | happy ∩ arcs 16×6u | [−3, −3] | D 24×8u + white teeth band 3u |
| laugh | squeeze > < | [−4, −4] | open D 32×11u + tongue |
| whistle | closed dashes | [−2, −4] | small "o" 7×8u, shifted +4u |
| nervous | small ovals 6×9u | [−3, +2] (worried) | wave 18u, amplitude 1.5u; sweat drop |
| shock | white circles 22u almost touching, pupils r3u | raised arcs −7u | tall O 18×22u |
| relief | happy ∩ | [−2, +1] | wide smile arc 22×6u |
| relief_open | happy ∩ | [−2, +1] | D 24×8u |
| dazed | spirals r≈8u | [−3, +2] | small wave |
| pained | squeeze (back eye) + lidded (front eye) | [−3, +2] | teeth box 24×8u, 3 dividers |
| smile | dot ovals 7.6×11u | [0, −1] | smirk arc 14×4u |
| smile_closed | happy ∩ | [0, −1] | smile arc 16×4.5u |
| lick | dot ovals, look sideways | [0, −1] | smile + tongue 7×9u at the corner |

### Body, front view

Draw order: (1) legs and feet; (2) arms and dot hands, coming out from behind the bean — draw an arm after the torso only when the hand is in front of the body (holding a prop); (3) torso: shaded fill → clothing clipped to the torso → ink ring; (4) head: shaded fill → ink ring; (5) hat; (6) face last, so brows can overlap a brim.

Placement: hips at torsoBot − 0.12 HH, x ±15u; feet at x ±22u. Arms hang **outside** the bean (an early preview put them inside and they vanished behind it): shoulder at (±0.85·Ta, chin + 0.12 HH), elbow at ±(1.12·Ta + 4u), y + 0.48 HH, hand 3u further out at chin + 1.04 HH, where Ta is the torso blob's half-width. Torso blob: `a = (tw/2)·W/1.06, b = (torsoBot − (chin − 0.25 HH))/2, nTop 2.2, nBot 2.6, egg +0.12, asym 0.04·facing`. Body lean: rotate everything above the hips 3–6° (marchers alternate ±2° with the step).

### Side view (`bodySide`)

Head: same blob, asym +0.12, rot +3°. Face: one eye at hx + 27u, y = hy (lidded or dot); brow taper from [ex−7u, ey−20u] to [ex+8u, ey−21u]; mouth dash from [hx+26u, hy+21u] to [hx+36u, hy+20u]; optional nose tick [hx+44u, hy+4u] → [hx+47u, hy+9u] → [hx+43u, hy+10u] at 3u. No skin-bump nose, no ear. Torso bean a = 0.31 W, egg +0.10, asym +0.06 (belly forward), lean +4° when marching. Legs: thigh = shin = 0.72 HH (160), stroke 5.8u; far leg `mix(pants, INK, 0.75)`, near leg 0.55; feet 16u strokes pointing forward; march kinematics unchanged, only lengths and widths change. Arm: one 5.2u stroke, length 0.95 HH, swinging ±30°, ending in a dot hand. Shako: trapezoid, peak a forward wedge 16u long, tuft at the front-top.

### Shading

Head: flat fill, then a soft crescent — fill the shape with the shadow colour, then a copy shifted toward the light by 0.30R in the base colour with `blur(0.09R)`, clipped to the shape; full shadow only in the outer ~30% on the far side, fading by ±75–110°. Multipliers SH_SKIN [0.96, 0.86, 0.84], SH_WHITE [0.92, 0.90, 0.96]. Torso: same method, broader — shift 0.55R, blur 0.18R, SH_CLOTH [0.64, 0.66, 0.74]; optional rim light, a 2u sliver along the shadow-side edge in `mix(jacket, #ffffff, 0.45)` at 55% alpha. `light` is the canvas angle the key light comes from, worked out per shot in `cast.ts` and quantised to 45° (keeps the texture cache small); the outline's thick side follows `thickAngle(light)`. Grain: none measurable in the reference; at most 2% multiply noise clipped to the shapes, default off. Never a hard cel step. Faces must render light — luma ≥0.85 lit, ≈0.75 in shade; the pre-v2 material rendered them at 0.62–0.81, so check the card material in `cast.ts` against the lighting/grade reports before changing it.

### Fitting the cast into the rules

- **Riflemen (1831):** adult build; coatee bean #357650 with white cross belts — two 5.5u bands from the shoulder top (±0.75·Ta at chin − 0.05 HH) to the opposite hip (±0.8·Ta at torsoBot − 0.1 HH), clipped to the torso so they wrap the bean; optional 7u pewter plate where they cross. Four pewter buttons r 2.2u, spaced 0.2 HH, shifted 2u toward the facing side. Dark trouser leg strokes, ink foot strokes. Shako: base 0.25 HH below the crown, half-width 46u, base edge sagging 3u; bell top half-width 52u, height 0.56 HH (≈124); fill #3a3d47 with crescent shadow; peak a half-ellipse 34u × 0.045 HH, #16171b; badge a 6u bugle ring #c9ccd2; green tuft r 7u on top; tilts with the head ±2° extra. Rifle: wood band 5u (#7a4b2a, rim 1.5u) from (300+30u, torsoBot − 0.05 HH) up past the crown by 0.35 HH; steel band 2.4u (#8d949c) over the top 40%; front dot-hand on the stock at 45% of its height. Moustache variants (skins 1 and 3): two tapered commas 9u long each, 4u→1.5u, #4a3426 / #2a201a, total width ≈0.36 W (pre-v2 was 0.53 W).
- **Officer:** stout build, same face rules, stern default (lidded eyes, V brow). `shako_tall`: height 0.66 HH, gold band 0.06 HH at 0.07 HH below the top, brass badge. Crimson sash: 0.13 HH band at torsoBot − 0.32 HH, clipped to the bean, knot hanging on the facing side. Sword: 3u silver band (rim 1.2u) from the back hip, angled 25°. Handlebar moustache: two tapers of 10u each, 5u→1.5u, #4a3020.
- **Kid:** kid build (2.85 HH); orange bean torso 0.72 W, blue trouser strokes, white shoe strokes with 1.5u ink rim. Cap: dome = the head's own crown above 0.30 HH pushed out by 3%, #e2453c; front peak a half-ellipse 32u × 0.06 HH, ×0.8 shade, shifted 4u toward the facing side (a side wedge brim covered one eye in preview and was dropped). The swing seat offset must follow the kid build's hip height — see `swingKid` in the live `toon.ts`.
- **Parent:** adult build, purple coat bean, brown shoes. Hair: the head's crown above 0.42 HH pushed out by 3%, #5a3b2a, 3 scallops on the lower edge, 1–2 ink strands at 1.2u, part on the facing side.
- **Townsfolk:** adult build, coats as before, skins from the SKINS list. Top hat: base 0.31 W half-width, seated 0.22 HH below the crown, 0.8 HH tall with slight flare, brim ellipse 0.45 W × 0.05 HH, band = coat ×0.9. Bonnet: a blob 1.15× the head drawn behind it, 7u brim band arc over the forehead, 2u ribbon under the chin. Dress: a bell bean (egg +0.35, nBot 3) from chin − 0.2 HH to 0.35 HH above the soles, two short ink ankle strokes below.

## What mattered most (ranked by visual impact)

1. **Body build and limbs** — adults to 3.5 HH (head 1 : torso 1.1 : legs 1.4), kid to 2.85 HH; legs single 0.058 W strokes, arms 0.052 W, hands 0.055 W ink dots, feet short 0.16 W strokes; bean torso instead of a rounded box. The biggest silhouette change, and the "poor body structure" complaint.
2. **Head contour** — superellipse bean (H/W 0.94, egg −0.12, crown 1.75 / jaw 2.3, 8% facing-side bulge, ±4° tilt, seeded variation, 0.8% soft noise). The fix is not "less round"; it is taper plus asymmetry plus tilt.
3. **Thick-thin plum outline** — INK #241726, w0 = 5% W, thickness `1 + 0.45·cos(θ − θthick)` weighted away from the light and toward the ground; inner details 0.4–0.9×; on-screen ink lifted from near-black toward #2a1b28.
4. **Face library** — eyes 0.26 W apart on the centre line, lidded deadpan default, shock eyes 0.22 W and almost touching, no blush or catchlights, thicker tapered brows at −0.20 W, small mouths at +0.20 W, features slid 0.07–0.08 W toward the facing side.
5. **Value and shading** — faces rendering at luma ≥0.85 (was 0.62), soft head crescent (×0.89, lavender or warm tint), broad torso gradient (→ ×0.6) with optional shadow-edge rim, grain off or ≤2%.

## Detail Files

- `references/reports/characters-measurements.md` — the full measurement tables behind the summary above: head-contour fits with IQRs, outline octant widths, face colour/shading values, feature sizes, per-figure body measurements, the pre-v2 gap list, and the original study's crop/data/script inventory. Open it with `muse.read` when you need evidence for a number, are re-measuring the reference, or are checking whether a deviation from the spec is within the reference's own spread. Its "ours" column is the pre-v2 cast, not the current one.
- `references/reports/characters-implementation.md` — the original TypeScript recipe (helpers, `blobPts`/`headBlob`, `Pen` shading/ink-ring methods, face table, front-body and hat code, `light2D`) plus the file-by-file change map. Open it with `muse.read` when reimplementing the cast from scratch or porting it elsewhere; for the current cast, read `templates/bridge/toon.ts` and `templates/bridge/cast.ts` instead, since names and details evolved during implementation.
