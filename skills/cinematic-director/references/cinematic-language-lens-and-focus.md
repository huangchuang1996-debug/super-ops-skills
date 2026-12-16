# Cinematic Language — Lens and Focus Detail

Detail for [cinematic-language.md](cinematic-language.md). Open when choosing between adjacent focal lengths, reasoning about depth of field numerically, or planning a split-diopter frame. All focal lengths are 35mm full-frame equivalent.

## The focal-length table

| mm | On a face | On a space | Distance between planes | Edge behavior | Typical use | The failure it invites |
|---|---|---|---|---|---|---|
| 12–14 | Unusable close: nose balloons, ears vanish, forehead stretches | Whole room from one corner; walls race away | Wildly expanded — a 1 m gap between two people reads several times deeper than it would at 50mm | Severe stretch; corner heads go egg-shaped | Dislocation POV, cramped interiors made vast, in-car action, grotesque comedy | The subject shrinks to nothing and the frame becomes an empty architectural photo |
| 18 | Distorted at CU, acceptable from chest down | Aggressive space; ceilings and floors both present | Strongly expanded | Visible stretch in the outer 20% | Wide with attitude; a room that presses on people | Actors freeze because the camera is 40 cm from their face |
| 24 | Slight nose enlargement at MCU; fine at MS | The "walk into the room with them" wide | Expanded | Mild edge stretch; keep faces off the corners | Handheld interiors, moving masters, environment-as-character | Everything looks bigger than the scene deserves; intimacy is impossible |
| 28 | Reportage face — honest but broad | Room plus person, both readable | Moderately expanded | Slight; usable for faces near center | News/verité register, kitchen-sink drama | Reads as unstyled by default; you get "footage", not a shot |
| 35 | Truthful, unflattering-in-a-good-way | Person and place in equal weight | Near-neutral, mildly expanded | Clean | The workhorse for "we are in the scene with them" | Chosen by default rather than by decision; the film has no lens opinion |
| 40 | Closest to how one eye reads a face | The space you would actually notice standing there | Neutral | Clean | Invisible, honest coverage; scenes that must not feel authored | Nothing goes wrong — which means nothing is stated either |
| 50 | Neutral to mildly intimate | Fragment of the room, not the room | Neutral | Clean | Dialogue singles, the default "no comment" lens | It flatters nobody and separates nothing; scenes go inert |
| 85 | Flattering; jaw and nose settle; skin smooths | Background becomes texture, not geography | Compressed | Clean | Portrait CU, the lens of sympathy | Space disappears; the audience forgets where the scene is happening |
| 100 | Flattened, clinical, slightly cold | Background is a color field | Strongly compressed | Clean | Inserts, hands, objects, macro detail | Focus falls off so fast that a 3 cm sway ruins the take |
| 135 | Observed; the subject does not know we are here | Layers stack like cut-out cards | Strongly compressed | Clean | Surveillance register, isolation-in-a-crowd, the follow at distance | Reads as sports coverage if the camera hunts for the subject |
| 200 | Pinned to the background, unable to escape it | Depth collapses; crowds become a wall | Extremely compressed | Clean | Fate, entrapment, heat shimmer, the long approach that never arrives | Any camera or subject movement becomes unreadable jitter |

## The depth-of-field arithmetic a director needs

Total depth of field scales roughly as `(distance² × f-number) / focal-length²`. Three usable
consequences:

- Double the subject distance → about **4×** more depth of field.
- Double the focal length → about **1/4** the depth of field.
- Open up one stop (f/2.8 → f/2) → about **0.7×** the depth of field.

Concrete, full-frame, subject at 2 m: a 24mm at f/2 gives roughly 0.85 m of depth; a 50mm at
f/2 gives roughly 0.19 m; an 85mm at f/2 gives roughly 0.07 m — less than the depth of a human
head, which is why a portrait at f/2 has sharp eyes and a soft ear. At 85mm f/2, a 3 cm sway
loses the eye. If the performance needs freedom to move, either stop down to f/4 or move back.

The proportionality only holds while the subject sits well inside the hyperfocal distance
(roughly `focal-length² / (f-number × 0.03mm)` on full frame — about 9.6 m for a 24mm at f/2).
Past that the far limit runs to infinity and no amount of extra distance buys you anything, so
do not use the doubling rule to reason about wide lenses on exteriors.

## Split diopter

The split-diopter look — a half lens that holds a very near and a very far plane sharp at once,
with a visible soft seam between them — buys you a rack-free two-plane frame. It fails if the
seam is not hidden along a vertical edge (a door frame, a pillar, a wall join), and it breaks
outright if either subject moves across the seam.
