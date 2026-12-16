# Genre Playbooks

Load this file when the project has a genre or format but no named director style lens, or when you need to check a genre's default before deviating from it. This file owns the rules for using a playbook and the cross-genre table; the full twelve-field block for each genre lives in the detail files listed at the end. Read the rules here, then open the one genre named and stop.

## How to use a playbook

A playbook is a set of pre-decided defaults for one genre. It fires at **Step 5 (Director's book)**, is written into Mode C, and carries through Step 6 (blocking), Step 7 (shot list), Step 10 (video prompts), Step 11 (sound), and Step 12 (edit). It does not replace craft reasoning — it pre-decides the twelve items every block carries, so you argue them once per project instead of once per scene.

Precedence, highest wins:

1. Explicit user instruction ("shoot it flat, no push-ins").
2. Director style lens chosen at Step 4 (`director_styles/`). **A lens outranks a genre on every field it defines.** If the lens sets `lighting.key_ratio: "2:1"` and the horror playbook says 8:1–16:1, you shoot 2:1. The genre still supplies what the style parameter schema does not carry at all — the dramatic engine and the audience contract — plus any dimension the lens leaves unopinionated. All twenty packaged modules fill all thirteen keys of the schema, so a packaged lens never leaves one; the unopinionated case is a lens improvised for this project from a user's reference images or a one-line brief.
3. The genre defaults in the detail files.
4. Skill-level defaults in `SKILL.md`.

Four axes set the fields, and each owns different ones. Settle this before you argue any individual default:

- **Delivery format owns the container.** Aspect ratio, safe margins, clip duration, the **ASL floor** — the shortest shot the format permits, never the ASL target — and the beat **structure**: hook / demonstration / claim / end card for a commercial, hook / change / change / payoff for a social vertical, premise / escalation / barrage / button for a trailer. Where a format and a genre both propose a structure, the format's blocks win and the genre fills them.
- **The director lens owns the craft.** Camera and lens, movement, lighting, palette, blocking, sound, and pacing — including the **ASL target**, which is the number the format's floor constrains from below and nothing constrains from above. These are the seven craft dials.
- **The genre owns the dramaturgy.** Dramatic engine and audience contract, always — no lens carries them, and no format replaces them. The seven craft dials come from the genre only when no lens is loaded, or on a dimension an improvised lens left unopinionated.
- **Delivery format outranks the lens on aspect and clip duration only.** It does not outrank the lens on composition. Where a lens's composition rules assume the aspect in its `aspect_bias` field, the lens is neither ignored nor pasted through unchanged: it owes a **restated** composition rule for the delivery aspect. Log the restatement in the director's book as `lens rule at <aspect_bias> → restated as <rule> at <delivery aspect>`, so every later shot inherits the restatement rather than re-deciding it.
- **A genre is a starting position, not a cage.** Deviate freely, but log it in the director's book as `genre default X → chosen Y because Z`. If you have overridden more than three of the seven craft dials, you are not deviating — you have chosen a different genre or a hybrid. Say which, and re-derive from that playbook instead of drifting.

Worked, format × genre. Horror delivered vertically keeps horror's 8:1–16:1 key and its silence; takes vertical's 9:16 frame, its safe margins and its top-third face placement; and takes vertical's **0.7 s ASL floor**, which is a minimum and not a range. The ASL target stays horror's 3–8 s build, because the format forbids a shot shorter than the floor and obliges nothing else. A vertical horror piece cutting at an average of 4 s is correct; one cutting at 0.4 s is out of spec.

Worked, format × lens. A lens whose signature is a standing figure at 8–15% of frame height with the camera 12–22 m back ([19_michael_mann.md](director_styles/19_michael_mann.md), `aspect_bias: "2.39:1 / 1.85:1"`) cannot hold that number at 9:16. Frame-height fraction is a function of vertical field of view, so at native vertical the same figure at the same distance on the same focal reads at roughly half the fraction, and [cinematic-language.md](cinematic-language.md) is explicit that an extreme wide in vertical wastes sky and floor and leaves the subject a few pixels tall. The lens survives as a restatement, not as an abandonment: at 9:16 produce the smallness by **depth down a subject that is itself vertical** — stair core, ramp, parking-deck run, alley — and by glass-reflection layering that puts the city over the face, never by lateral distance. The 8–15% height target holds only in those genuinely vertical subjects; everywhere else the figure goes one size step tighter, per the vertical direction rules in `cinematic-language.md`. What the signature was ever about is a person small against a bright field, and vertical can still deliver that in depth — so restate it, do not drop it and do not crop to it.

Field key, in the order every block uses it: **dramatic engine** (what mechanically generates scenes) · **audience contract** (what the viewer is owed) · **camera** (default framing register, plus **lens bias** in mm) · **movement bias** · **lighting** (quality, motivation, and **key ratio**（布光比）) · **palette** · **pacing** (**ASL**, the average-shot-length range, and the **pacing signature**, kept on one line because they are read together; the arithmetic lives in [editing-and-assembly.md](editing-and-assembly.md)) · **sound** · **blocking bias** · **classic amateur mistake** · **AI risk + mitigation** · **seed prompt** to start Step 10 from.

Twelve bullets, nine of which are settings. Two are dramaturgical — engine and contract — and are held whenever you re-register a scene. Seven are the craft dials the tone-dial rules below turn: **camera, movement, lighting, palette, pacing, sound, blocking**. The remaining three (mistake, risk, seed) are notes, not settings. Count moved dials against that seven whenever you deviate. Social vertical carries two extra lines — `contract under a lens`, because it is the genre most often requested with a lens attached and the one whose contract a lens most often breaks, and `platform grammar`, because the Chinese-platform vocabulary has no equivalent elsewhere in these playbooks.

Focal lengths here are full-frame (35mm-format) equivalents; convert for your capture format, and remember an AI model reads "28mm" as a look, not as optics — pair the number with the effect you want (see [prompt-lexicon.md](prompt-lexicon.md)). Seeds are English; for a Chinese-UI tool keep the same slot order and translate, e.g. the horror seed becomes `固定广角，28mm，视平线，夜晚厨房。女子背对未点灯的走廊洗碗，走廊占画面右侧三分之一，始终空无一人。只有抽油烟机灯亮着。她停下不动。镜头不动。结束于她开始转头。`

Shot sizes, angles, moves and coverage geometry are defined in [cinematic-language.md](cinematic-language.md); staging terms in [blocking-and-staging.md](blocking-and-staging.md); light setups in [lighting-and-color.md](lighting-and-color.md); sound craft in [sound-and-dialogue.md](sound-and-dialogue.md). Word-level prompt vocabulary and negative lists live in [prompt-lexicon.md](prompt-lexicon.md).

## Cross-genre comparison

One row per genre. Read the columns down to see the landscape; read across to load a genre.

| Genre | ASL | Dominant camera | Key ratio | Palette | Sound lead |
|---|---|---|---|---|---|
| Horror | 3–8 s / 0.5–1.5 s burst | Locked wide with empty dead space | 8:1–16:1 | Desat blue-green + one blood accent | Low bed and silence |
| Psychological thriller | 5–12 s | Static eye level, imperceptible drift | 3:1 | Near-monochrome + one object color | Dry close dialogue, thin ambience |
| Crime / noir | 4–9 s / 2–4 s procedure | Observer position through doorways | 8:1 | Sodium amber vs blue-green night | City bed, sparse instruments |
| Drama | 6–15 s | Shoulder height, reframe only | 2:1–3:1 | Real-world low saturation | Full specific ambience, no score |
| Romance | 5–10 s | Matched near-axis shot/reverse | 2:1 | Warm skin, desat surround | Room tone and breath |
| Comedy | 2–5 s | Locked wide two-shot | 2:1 | Saturated high key | Clean, no score on the punchline |
| Action | 0.8–2.5 s | Track at subject speed | 4:1 | Two-team coding, desat ground | Impacts on the cut |
| Science fiction | 5–12 s | Symmetrical wide, motorized move | 6:1 | One cold system + one warm human | Machine pitch identity |
| Fantasy | 4–10 s | Human eye level, one earned boom | 4:1 sun or fire, 2:1–3:1 interior | Earth base + single magic hue | Organic materials |
| Period / historical | 7–16 s | Staged static and dolly | 3:1–4:1 window, 8:1+ candle | 5–7 period colorants | Material weight, no modern floor |
| War | 1.5–4 s / 8–20 s waiting | Reactive handheld, obstructed | 6:1 no fill | Mud and ash, fire only | Dynamic range, 20–30 dB swings |
| Documentary / verite | 4–12 s | Operator-found handheld | Available, 2:1–10:1 uncorrected | Uncorrected mixed temperature | Production sound with room |
| Music video | 0.5–8 s by section | One repeated idea, on-beat | Design choice, often 8:1+ hard | 2–3 saturated hues per section | The track's tempo map |
| Commercial / product | 0.8–2 s | Static; the light moves, slider if any | 3:1 skin, shaped specular | Brand palette on a value | Texture design + logo hit |
| Fashion | 1–3 s vs 8–15 s holds | Locked full figure, slow lateral | 6:1 hard, or large soft on black | Garment-led, neutral surround | Rhythmic, fabric pushed up |
| Corporate / explainer | 3–6 s, 8–20 s interview | Static, 5–10% push | 3:1 | Brand + neutral, natural skin | Voice-over spine |
| Trailer | 3–6 s → 0.4–1 s | The feature's, one size tighter | Feature's, +contrast | Feature's, +separation | Hits, risers, one silence |
| Social vertical | 0.7–2 s | Close 9:16, snap transitions | 2:1 front-biased | High saturation, high contrast | Captions first, audio second |
| Animation-styled | 2–6 s | Graphic frame, linear moves | Painted, not measured | Fixed per-sequence palette | Total foley |

## Tone dial: change three dials, change the genre

Genre is not a subject; it is a configuration. The fastest way to re-register a scene is to move exactly three of the seven craft dials — camera, movement, lighting, palette, pacing, sound, blocking — and hold the other four. Moving one is a nudge; moving three is a genre change; moving five or more is a different film that no longer matches your script. Engine and contract are held: register is carried by craft, not by content, and the same event supports several genres without one word of the action changing.

Working method: write the three moved dials into the director's book as `dial: from → to` lines before you generate anything. If a clip comes back in the wrong register, one of those three is at fault, and you can re-prompt it without rewriting the scene. If you find yourself wanting a fourth, stop and check whether you have actually chosen a different genre — the precedence rules at the top of this file apply to you too.

Four worked shifts on the control scene the director style modules share — *a person stands at a closed apartment door holding something they intend to give away, hesitates, and leaves without knocking* — are in [genre-playbooks-tone-and-hybrid.md](genre-playbooks-tone-and-hybrid.md): drama to horror, comedy to tragedy, commercial to verite, thriller to romance.

## Hybrid and subverted genre

A hybrid is not an average. Averaging two playbooks produces a scene with no contract, which audiences experience as incompetence rather than as originality. Two rules:

- **Split by domain, not by shot.** Assign each of the seven craft dials to one parent genre and write the assignment down. Pacing ownership is never shared — a scene can only have one rhythm.
- **Subvert exactly one dial.** A subversion only registers as intentional against an otherwise correct baseline. Run the genre straight on six of the seven craft dials and break the last one hard.

Failure signature to watch for in review: if you cannot name which genre the scene is subverting, you did not subvert one dial, you abandoned the playbook — re-derive from the block, restore the other six dials, and try again. For how genre defaults interact with per-shot retry budgets and version tracking, see [production-workflow.md](production-workflow.md); for diagnosing a clip that came back in the wrong register, see [failure-modes.md](failure-modes.md).

The worked crime-horror hybrid assignment and four worked subversions (horror lit like a commercial, comedy at drama's pacing, action with documentary movement, period with contemporary sound) are in [genre-playbooks-tone-and-hybrid.md](genre-playbooks-tone-and-hybrid.md).

## Detail Files

- `references/genre-playbooks-narrative.md` — full twelve-field blocks for Horror, Psychological thriller, Crime and noir, Drama, Romance, Comedy, Action. Open with `muse.read` when the project names one of these genres; read that genre's block, then stop.
- `references/genre-playbooks-worlds.md` — full twelve-field blocks for Science fiction, Fantasy, Period and historical, War, Documentary and verite, Animation-styled. Open with `muse.read` when the project names one of these genres; read that genre's block, then stop.
- `references/genre-playbooks-formats.md` — full twelve-field blocks for Music video, Commercial and product, Fashion, Corporate and explainer, Trailer, Social vertical short-form (the last with its extra `contract under a lens` and `platform grammar` lines). Open with `muse.read` when the project names one of these formats; read that block, then stop.
- `references/genre-playbooks-tone-and-hybrid.md` — the four worked tone shifts on the shared control scene, the worked crime-horror hybrid, and four worked one-dial subversions. Open with `muse.read` when re-registering a scene, building a hybrid, or subverting a genre and you need a worked case rather than the rule above.
