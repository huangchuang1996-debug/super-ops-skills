# Prompt Lexicon

Load when writing the actual words of a keyframe/video prompt (Steps 8 and 10, Modes E and F) or when a failure looks like wording, not plan. Shot grammar: [cinematic-language.md](cinematic-language.md); triage: [failure-modes.md](failure-modes.md); tool controls and prompt shapes: [ai-video-tool-adapters.md](ai-video-tool-adapters.md) — this file owns words, that file shapes. Long banks/examples are in the detail files at the end.

## Thesis

1. A generative model renders what a camera could photograph. It cannot photograph intention, emotion, or quality.
2. "Struggles", "realizes", "is sad" carry zero pixel information; the model either ignores them or invents a cliché.
3. "Cinematic", "dramatic", "8K", "masterpiece" reliably return a generic, over-lit, over-graded average — the middle of everything labelled that way, and the middle is mush.
4. Every abstraction must be converted into a body part, a direction, a magnitude, and a duration before it enters the prompt.
5. If you cannot name what moves, you do not yet have a shot — you have a mood.

### The conversion procedure

Run this on every abstract word before it reaches the prompt:

1. Name the abstraction out loud ("she hesitates").
2. Ask: if a camera sat 1 m away with no sound, what would the frame record in 3 seconds?
3. Pick exactly one body part or object that changes state. One. Not the face and the hands and the shoulders.
4. Give it a verb, a direction, and a magnitude ("the raised hand lowers to her side, about 30 cm, over two beats").
5. Delete the abstraction. Do not keep it "for context" — it competes with the description you just wrote.

Test: if someone who has not read the script can act the line out, the model can render it; if they ask "how?", it is still intention. Step-4 verb banks (locomotion, hand/arm, head/gaze, torso, face, object, fall, breath, garment/hair, environment): [prompt-lexicon-verb-banks.md](prompt-lexicon-verb-banks.md). One dominant environmental element per shot; a second only if the first causes it (mist + its shafts, wind + lifted hem). Three unrelated elements average into shimmer.

## The replacement table (short form)

Left: do not put in a prompt. Right: what to write instead — examples of the right shape, not fixed substitutions; choose the physical line that matches your beat. The full ~40-row table is in [prompt-lexicon-replacement-table.md](prompt-lexicon-replacement-table.md).

| Low-yield word | Observable behaviour that replaces it |
|---|---|
| struggles / realizes / hesitates | knee gives, hand slips off wet ledge, catches himself and stops / eyes stop scanning, fix on one point, cup-hand lowers / raised hand stops 5 cm from door, lowers without touching |
| feels / experiences / reacts | delete; name body part that changes, event+reaction separately, or the verb (flinches, freezes mid-reach) |
| is scared / sad / angry | shoulders lift and stay, breath shallow/fast, no blink / head lowers ~15°, mouth closed, tear breaks and runs / jaw sets, fist closes till knuckles pale, no move |
| moves dramatically / dynamic / gracefully / powerfully | one move, speed+direction / continuous, decelerates to stop / rear foot plants, hip turns, shoulder drives |
| cinematic / dramatic / epic | name lens+frame+light (40mm, eye level, hard source camera-left) / contrast (one side lit, other to black) / scale referent (figure 1/12 frame height) |
| masterpiece / stunning / professional / beautifully / high quality / 8K | delete; describe light+material, or name format (35mm, grain). Resolution is a render setting |
| ultra-detailed / hyper-realistic / detailed face | name the detail (pores, stubble, coat weave); for faces frame closer |
| atmospheric / moody / ethereal / mysterious | name medium / source+ratio (single practical, ~8:1, beyond 2 m black) / physics (backlight through mist, silhouette) / what is hidden (face shadowed below brow) |
| intense / tension builds / mood shifts | framing tightens, nobody moves, gap 40 cm / name the change (practical off, fill to window only) |
| nervous / exhausted / chaos / somber / perfect anatomy | taps ring twice, hand under table / forearms on counter, head hanging / three named events or three shots / slow all motion, remove secondary / negatives + crop hands out |

## Camera vocabulary

Terminology and story function live in [cinematic-language.md](cinematic-language.md); this section fixes wording so a model executes what you meant. Full 14-move canonical table: [prompt-lexicon-camera-wording.md](prompt-lexicon-camera-wording.md).

Models collapse dolly-in and zoom-in into a centre crop. Perspective is set by camera distance alone: a dolly changes near/far relationships; a zoom magnifies equally, near/far untouched — "we approach her" vs "we look harder at her". Say what changes in the geometry:

| Move | Write this | Do not write |
|---|---|---|
| Dolly in / push-in（推镜） | "the camera moves forward through the space toward her; she grows faster than the wall behind her, which spreads out past the frame edges; focal length does not change" | "zoom in", "push closer" |
| Dolly out / pull-back（拉镜） | "the camera moves backward, revealing more of the room at the frame edges; focal length unchanged" | "zoom out" |
| Zoom in | "the camera stays put and the lens zooms in; every object magnifies by the same amount, so her size relative to the background does not change" | "camera moves in" |
| Truck / crab（横移） | "the camera slides left along a line parallel to the wall; foreground posts pass faster than the far wall" | "pan left" |
| Pan（摇镜）/ Tilt | "the camera stays in place and rotates left" / "rotates upward from her hands to her face" | "moves left" / "camera goes up" |
| Static / locked（固定镜头） | "the camera is locked on a tripod and does not move" | leaving camera unspecified |
| Rack focus（移焦） | "focus shifts from the glass in the foreground to her face behind it; framing does not change" | "focus on her" |

Also in the detail file: pedestal（升降， rises straight up ~1 m staying level, not "tilt up"), orbit/arc（环绕， circles ~30° keeping her centred), crane/boom（摇臂， not "drone shot" unless you want that look), handheld follow (level with shoulders, small instability, no whips — not "shaky cam"), dolly zoom（滑动变焦， forward while zooming out, she stays same size, background stretches — not "vertigo effect"), whip pan（甩镜， fast, blurring through, settling on the doorway).

### Speed qualifiers

Relative, not calibrated: within one tool and sequence, ordering holds ("very slow" < "slow" < "fast"); use comparatively, never as units. Percentages are intent on a roughly 5-second clip, not a promise about any model: almost imperceptible <5% frame change; very slow 5–10% (dread, realization); slow 10–20% (standard narrative push); steady/even 20–35%; brisk 35–50%; fast 50%+ (pursuit, impact, panic). Above "brisk", faces and hands commonly degrade; if the shot needs speed and a recognizable face, split it — one fast clip on the body, one slower on the face, cut between them.

### The one-dominant-move rule

One camera move per generated clip; two means the model blends or oscillates and the clip reads as drift. Name the one move and forbid the rest by name:

```text
Camera: one move only — a slow dolly in along the lens axis. The camera does not pan, tilt, zoom, orbit, roll, or shake.
```

A camera forbid-list is the one safe exception to the summoning risk under negatives: "does not pan" names an operation, not an object, so there is no noun to instantiate. Do not extend the trick to things — "no red umbrella" behaves differently. If the tool exposes numeric camera-motion strength or a camera-path widget, set the move there and delete all camera words from the text — text competing with a UI control causes drift. See [ai-video-tool-adapters.md](ai-video-tool-adapters.md).

## Material, light, and culturally specific nouns

A material word constrains reflectance, roughness, and light behaviour: "cinematic" returns an average; "wet asphalt" a specific specular response. Materials smuggle era, class, weather, wealth — "waxed cotton" says period, outdoor, money. Families: wet/weather, fabric, metal, glass/ceramic, wood/stone/earth, skin/hair, air (e.g. rain-slicked cobblestone, raw silk, blued gunmetal, crazed glaze, limewashed brick, stubble catching sidelight, dust in the light shaft). Full lists: [prompt-lexicon-material-and-noun-banks.md](prompt-lexicon-material-and-noun-banks.md).

Light is a material problem: name the source and the surface it lands on, never the mood — "a single gas-mantle lamp behind him throws a hard rim on his wet shoulders" beats "moody backlight". Full lighting design: [lighting-and-color.md](lighting-and-color.md).

Generic families are culturally neutral; place-and-period settings need their own nouns. "民国风"/"period accurate" label a task the model cannot resolve, so it defaults contemporary — 1930s costume, flush ceiling panel, lever handle (F8 cause 1, [failure-modes.md](failure-modes.md)). A specific noun arrives resolved: 石库门 (lintel, black-lacquered doors, brass ring, courtyard), 阴丹士林蓝布 (dye, weave, fade, class), 煤油灯 (colour temperature, fall-off, flicker, soot). Three named objects in the *positive* prompt lock an era harder than any adjective; category negatives are unresolvable (F8 cause 3).

Two working rules: lead with a light source — lighting technology dates a frame faster than costume and is what models most reliably default to the present day. And name the material with the object — the same cut in 香云纱 and 呢子 reads as southern summer versus northern winter, and two kinds of money. On language: where the tool takes Chinese, send the 中文 term; where English-first, send the English gloss plus one material, not the transliteration ("shikumen" is not reliably resolved; "stone-gate lane house doorway, black-lacquered timber doors, brass ring knocker" is). Per-tool language choice: [ai-video-tool-adapters.md](ai-video-tool-adapters.md).

The detail file holds: 民国/1930s urban banks （服装/面料/建筑/器物/光源/交通/街道， Shanghai-weighted, with English glosses) and contemporary Chinese urban banks （小区/城中村/夜市/地铁/便利店）. For 民国 never use 荧光灯/日光灯管， LED, 冷白光， 模压塑料， 尼龙， 铝合金型材， 印刷或背光招牌， 沥青划线路面， 塑胶鞋底； but 电木（胶木）, wristwatches, and eyeglasses are period-correct — name the instance, not the category. Use three or four bank nouns per prompt, not fifteen; a bank is a place to choose from, not a list to paste.

## Time, pace and duration

Do not write to a clock. Order words and end-state words are honoured far more often than seconds. Reliability is a working order of preference from repeated use, not a measurement; a tool with real timestamp syntax overrides it.

| Phrase | Reliability |
|---|---|
| "the motion decelerates to a stop" (end state to converge on) | high |
| "one continuous action, no repeats" (suppresses looping) | medium-high |
| "over the full length of the shot" (spreads one change) | medium-high |
| "in the last moment" / "at the very end" (back-loads) | medium |
| "holds still for a beat, then" (pause before action) | medium |
| "most of the change happens in the second half" | medium |
| "for two seconds" / "at 00:03" (asks the model to count) | low, unless explicit timestamp syntax |
| "quickly but not rushed" (self-contradicting; averages to nothing) | none |

Express duration through a complete physical action: "the door swings from fully closed to fully open and stops against the wall" fixes duration better than "over 4 seconds" because both endpoints are visible. Choose actions whose start and end states are both in-frame; let clip length do the timing. Multi-shot and timestamped syntaxes are the exception — [ai-video-tool-adapters.md](ai-video-tool-adapters.md).

## Why slot order changes the result

Shapes/slots: [ai-video-tool-adapters.md](ai-video-tool-adapters.md) (S1 motion-only, S2 full, S3 keyframe pair, S4 multi-shot). Order matters: pipelines truncate at fixed length and early clauses dominate in practice — an empirical regularity, not a mechanism; follow a tool that documents otherwise.

| Mistake | Symptom |
|---|---|
| Style/quality words first | camera and action get leftovers — pretty clip that barely moves |
| End state first | model tries to start there; frame one drifts off the input image |
| Negatives first | forbidden nouns take the strongest position — inverse of intent |
| Invariants first | "same, unchanged, maintain" outrank the action verb — locked still |
| Character re-described in a later shot | model recasts them at that boundary |

Three wording rules: on any shape with an input image (S1, S3), everything the image already fixes collapses into one short invariant clause — re-describing re-renders, and re-rendering drifts. On a keyframe pair (S3), never write anything not derivable from the two frames; if the transition needs an event in neither, build a middle keyframe and make two clips. On multi-shot (S4), repeat each character's permanent visual label in every segment; pronouns do not survive a shot boundary.

## Negative-prompt library

Long lists dilute: four to six items naming real risks beat thirty. With no separate negative field, "no X" joins the positive prompt and can summon the noun — phrase positively ("the street stays empty"). Every item names an **instance, never a category**: "no modern objects" suppresses nothing; "no moulded plastic, no printed signage, no fluorescent light" is three suppressible things (F8 mechanism).

Selection: only classes this shot actually invites — a locked wide of an empty room needs no identity negatives; a hand close-up needs no crowd negatives. Two or three classes, roughly 8–14 words, is the working budget.

| Class (invite when) | Minimal set |
|---|---|
| Identity drift (recurring character) | face change, different person, changing hairstyle, costume change |
| Anatomy (hands/limbs moving) | extra fingers, fused fingers, extra limbs, warped face |
| Motion artifacts (fast/high camera-strength) | jitter, flicker, morphing, stuttering |
| Environment (camera moves, repeatable geometry) | scene change, background swap, changing weather, new room |
| Generation artifacts (low light, straight lines) | ghosting, duplicated edges, warped straight lines, smearing |
| Era (period setting) | moulded plastic, printed/backlit signage, fluorescent/LED light, nylon, rubber soles |
| Framing (auto-reframe tools) | zoom, sudden reframe, aspect change, cut to another shot |
| Text (tool captioned before) | text, subtitles, watermark, logo |
| Extra entities (defined headcount) | extra people, second figure entering, animals |
| Style drift (photoreal/stylized) | illustration, anime, 3D render, plastic skin |

Era instances are per-period: wristwatch and eyeglasses belong in a 1930s frame; moulded plastic frames and a digital display do not. Choose from the era's noun bank and check each item is genuinely anachronistic. Worked selection — period close-up of a man's face in rain, from a keyframe: risks are identity, era, text, so `face change, costume change, moulded plastic, printed signage, watermark`. Five items; the tempting sixth, "modern objects", names a category and suppresses nothing.

## Token economy

Budgets: 40–80 words image-to-video, 60–120 text-to-video. When too long, cut in this order and stop as soon as it fits:

1. Style and quality adjectives — zero yield, compete with tokens that matter.
2. Anything the input image already shows; keep exactly one short invariant clause.
3. Secondary environmental motion beyond the single chosen element.
4. Negatives beyond the top-risk class.
5. Camera detail beyond one named move plus one speed word; delete the forbid-list last within this item.
6. Compound sentence structure — convert to short declaratives; subordinate clauses dilute verbs.
7. Emotional framing ("as if he had just remembered") — the physical description must survive it.

Never cut: the primary action verb, its direction, and the end state. No end state produces drift; no primary action produces a still. Worked 128→67-word cut, item by item: [prompt-lexicon-worked-examples.md](prompt-lexicon-worked-examples.md).

## EN to 中文 craft terms

Write native Chinese prompts, not word-by-word translation; send the first of paired terms in the detail file, recognise the second. Subject nouns come from the noun banks. Full tables （角度/运镜/灯光/镜头与构图/剪辑/动作） + bilingual example: [prompt-lexicon-zh-craft-terms.md](prompt-lexicon-zh-craft-terms.md) (editing/composition rows are translations only; craft in [editing-and-assembly.md](editing-and-assembly.md), [cinematic-language.md](cinematic-language.md), [blocking-and-staging.md](blocking-and-staging.md)).

景别 is a six-rung ladder (owned by [cinematic-language.md](cinematic-language.md), counted by the two-size-step cut rule): 大远景 EWS, 远景 WS, 中景 MS, 近景 MCU, 特写 CU, 大特写 ECU. 全景/中全景/中远景 are aliases *inside* the WS rung, never extra rungs — counting them as steps turns a two-step cut into a one-step stutter. 双人镜头 and 插入镜头/细节镜头 name what is in frame, not its size; pair each with a rung.

Traps: 摇镜头 names the family, not the axis — send 横摇 (pan) or 纵摇 (tilt), never bare 摇镜头. 长镜头 is a long *take*; the long lens is 长焦镜头. 推/拉 move the camera, 变焦 changes focal length — write 推镜 or 变焦推近， never bare 推近， which the model resolves at random. 光比 is lit side : shadow side measured on the face (convention and ranges in [lighting-and-color.md](lighting-and-color.md)); do not send a key-to-fill number under that label or the face returns a stop flatter than designed.

## Before and after — the one change that mattered

Eight full pairs in [prompt-lexicon-worked-examples.md](prompt-lexicon-worked-examples.md) (Afters inside 40–80 words except period 91/dialogue 89 — era negatives and spoken lines).

- Performance: "hesitates" became a raised hand that lowers without ever touching the door.
- Crowd: one direction for the crowd, anchored to one repeating foreground action (vendor ladling).
- Environment: mist got a direction and speed; light became a countable number of shafts.
- Product: the light moves instead of the camera — the travelling highlight is the whole shot.
- Period drama: "period clothes, film noir" became two material words (waxed cotton, wet cobblestone), one named light source, and four nameable era negatives instead of "no modern objects" — no ban on cars or neon, both period-correct in 1930s Shanghai.
- Action: one strike with a stated impact result, replacing "attacks powerfully".
- Dialogue: each speaker got a permanent visual label; each line got one body part that stops moving on it.
- Transition: named the shared graphic element carrying the morph (blind slats → surf lines), not a mood.

## Detail Files

Open with `muse.read` when the task needs them; paths are in this same `references/` directory.

- [prompt-lexicon-verb-banks.md](prompt-lexicon-verb-banks.md) — verb lists by body part/object + environmental table; open at conversion Step 4.
- [prompt-lexicon-replacement-table.md](prompt-lexicon-replacement-table.md) — full ~40-row replacement table; open for words missing above.
- [prompt-lexicon-camera-wording.md](prompt-lexicon-camera-wording.md) — all 14 moves, speed table, one-move rule; open for pedestal/orbit/crane/handheld/dolly-zoom/whip-pan.
- [prompt-lexicon-material-and-noun-banks.md](prompt-lexicon-material-and-noun-banks.md) — material families; 民国 and contemporary-Chinese banks with glosses; open when dressing a set.
- [prompt-lexicon-zh-craft-terms.md](prompt-lexicon-zh-craft-terms.md) — full EN→中文 tables + bilingual example; open for native Chinese prompts.
- [prompt-lexicon-worked-examples.md](prompt-lexicon-worked-examples.md) — worked token cut + eight before/after pairs; open when over budget or copying a genre model.
