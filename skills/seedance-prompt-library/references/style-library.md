# Seedance Prompt Style Library

Reference data for the seedance-prompt-library Agent Skill: 27 prompt templates distilled from published cases on goodcase.ai (corpus of 207 cases; per-template counts and shares are in the detail files). This file is the index and the cross-template rules. Each template's full text — English then 中文： summary, use-when, guidance, example case links, structure, pitfalls, and a copy-ready lead-in — lives in one of the five detail files listed at the end. Open the detail file for the chosen template with `muse.read` and fill its structure block by block; do not work from this index alone.

Source data: `data/style-library.json`, rendered by `node scripts/generate-skill-reference.mjs`. Do not regenerate over this index-plus-detail layout; if the source data is refreshed, re-split the regenerated file into the same detail files.

## How to choose

Pick the one template whose use-when matches the shot. Three templates are cross-cutting and combine with any genre template: `timeline-shot-script` for anything over about 8 seconds or where something must happen at a specific moment, `character-reference-lock` whenever a face, outfit, product or UI layout must survive across shots, and `dialogue-performance-beats` for any template with heard lines. If no template matches closely, say so and build from first principles rather than forcing a mismatched one.

## Rules that recur across templates

- **Segment time, and make it sum.** Split into contiguous closed intervals (`0-4s`, `4-8s`) totalling the stated duration; un-segmented prompts drift after roughly six seconds, and a shortfall makes the model stretch the last beat. Segments run 2–5s (documentary 2s, ads 3s); under about 1s per shot the model stops resolving actions. Without an audio input, timing finer than ~0.5s is noise.
- **Lock identity once, by enumeration.** Name each reference with a stable token (`@image1`, `@location1`), list what to inherit item by item (face shape, hair, proportions, each garment and accessory — never "same outfit" or "keep consistent"), and separately list what not to inherit (background, pose, framing, lighting, text). Restating wardrobe every segment triggers appearance mutation; state it in a fixed block plus a whole-clip lock line. The one exception is high-drift stretches — the second half of a clip over 30 seconds, high-energy dance segments, each new scene of a 3D cartoon — where restating just the same-face requirement or the identifying item (blue scarf, oversized chef hat) holds the lock. Exact counts too: exactly one animal, exactly N cuts, dancers two to six.
- **One thing per beat.** One shot type, one main action, one camera position, one physical effect, one speaker per segment. Liquid, smoke and powder each get their own shot; a second speaker in a beat splits the lip-sync budget — give the other person a physical reaction.
- **Pick one light logic.** Handheld phone/DV defects (shake, focus hunting, exposure breathing) buy realism; cinematic polish (4K, anamorphic, volumetric light, film grain) buys production value. Mixing them lands in plastic. Name a device era or a render parameter list instead of asking for "realistic" or "anime style".
- **Dialogue is short and placed.** Declare the language before the line, tag the speaker, put the line inline at the beat where it is spoken, keep it under roughly eight words per three-second beat. Proper nouns, brand names and digits are the least reliable part of a generated line — move them to post. Continuous dialogue needs an explicit `no silent moments and no voice-over`. With an uploaded audio track (Seedance 2.5), state that lip sync follows the actual vocal, lips stay closed in instrumental passages, and only one performer lip-syncs.
- **Generated text garbles.** Logos, slogans, labels, HUD sentences, signage and end cards come out wrong. Keep tight shots off printed text, keep any on-screen words to one or two short lines, and reserve a clean tail frame to composite type in post.
- **Negatives go in one tail block.** Hard limits, exclusions and the negative list sit after the timeline so they apply to the whole clip, not buried inside a segment. Style locks need an exclusion list of neighbouring styles, or the look collapses to a generic average.
- **End on an action, not a fade.** Write a hard cut to black, no fade, no extended tail, and state what the final frame holds; "fade out" burns the last two seconds.

## Template index

Core structure:

- `timeline-shot-script` 逐秒时间轴分镜脚本 — any clip over ~8s, or a moment that must land on time.
- `character-reference-lock` 参考图身份锁定 — a face, outfit, product or UI must survive across shots (2.0 and 2.5; 2.5 also takes audio/video references).
- `dialogue-performance-beats` 对白与表演节拍 — lines that must be heard, with lip sync.
- `storyboard-grid-to-video` 分镜网格转视频 — numbered panel sheet first, then video from the sheet.

UGC and realism:

- `handheld-ugc-vlog` 手持 UGC vlog — personal daily/travel/gym/cooking footage that looks really filmed.
- `pov-continuous-take` 第一人称一镜到底 — bodycam, GoPro, FPV, handlebar POV; viewer is the operator.
- `ugc-creator-review` UGC 口播测评带货 — creator unboxes, handles and endorses a product on camera.
- `retro-found-footage` 早年 DV 家庭录像 — early-2000s consumer DV home video.
- `travel-city-walk` 电影感旅行漫游 — one traveller across six to eight locations, film grain and golden hour.
- `pet-animal` 宠物动物当主角 — cat, dog or wild animal hijacks a phone selfie/vlog.

Commercial:

- `product-commercial-shotlist` 电影级产品广告分镜 — polished 8–20s beauty/beverage/jewellery/auto/fragrance spot.
- `fashion-lookbook` 时尚 lookbook 与人像写真片 — one person, one look, a handful of places.
- `food-asmr` 美食特写与吃播 ASMR — cooking close-ups, mukbang, eating vlogs.
- `car-vehicle` 汽车与载具速度片 — car/motorcycle ads, speed runs, chases, vehicle transformation.

Narrative and genre:

- `cinematic-narrative-short` 电影级叙事短片 — 15–60s multi-act trailer, mini-drama, romance or sci-fi short.
- `meme-comedy` 反转结尾搞笑短片 — skit built backwards from one visible punchline.
- `horror-suspense` 恐怖悬疑短片 — outbreak, possession, corridor chase, ritual; a body changing on a clock.
- `epic-fantasy-scifi` 奇幻科幻大场面 — kaiju, dragons, world reveals; one blockbuster-scale spectacle.
- `game-ui-livestream` 游戏实机录屏与直播叠层 — fake gameplay capture, streamer facecam, HUD/desktop recording.

Animation, action, process and music:

- `anime-style-lock` 动漫与风格化画风固定 — cel action, Ghibli slice of life, 3D toon, 2D hand-drawn.
- `stop-motion-cadence` 定格动画与步进节奏 — clay, paper-cut, moving oil painting, collage, tabletop.
- `process-transformation-montage` 流程与变换蒙太奇 — recipes, builds, renovation, before-and-after.
- `combat-choreography` 打斗编排 — martial arts, swordplay, street fights, stunts.
- `music-beat-sync-mv` 音乐卡点 MV — K-pop MV, dance cover, beat-cut edits (audio-anchored variant is 2.5 only).
- `time-freeze-rewind` 时间冻结与倒放奇观 — five-beat freeze/orbit/rewind set piece, one character exempt.
- `3d-cartoon` 3D 卡通角色短片 — Pixar-flavoured short with one cute anthropomorphic lead.
- `sports-extreme` 体育与极限运动 — snowboard, MTB, parkour, basketball, stunt clips under gravity.

## Detail Files

- `~/workspace/custom-skills/seedance-prompt-library/references/style-core-structure.md` — full text of `timeline-shot-script`, `character-reference-lock`, `dialogue-performance-beats`, `storyboard-grid-to-video`. Open for any long, identity-critical, dialogue or storyboard-first prompt.
- `~/workspace/custom-skills/seedance-prompt-library/references/style-ugc-realism.md` — full text of `handheld-ugc-vlog`, `pov-continuous-take`, `ugc-creator-review`, `retro-found-footage`, `travel-city-walk`, `pet-animal`. Open for creator, POV, retro, travel or pet footage.
- `~/workspace/custom-skills/seedance-prompt-library/references/style-commercial.md` — full text of `product-commercial-shotlist`, `fashion-lookbook`, `food-asmr`, `car-vehicle`. Open for product, fashion, food or vehicle spots.
- `~/workspace/custom-skills/seedance-prompt-library/references/style-narrative-genre.md` — full text of `cinematic-narrative-short`, `meme-comedy`, `horror-suspense`, `epic-fantasy-scifi`, `game-ui-livestream`. Open for story, comedy, horror, spectacle or game-UI clips.
- `~/workspace/custom-skills/seedance-prompt-library/references/style-animation-action.md` — full text of `anime-style-lock`, `stop-motion-cadence`, `process-transformation-montage`, `combat-choreography`, `music-beat-sync-mv`, `time-freeze-rewind`, `3d-cartoon`, `sports-extreme`. Open for animation, fights, process, MV, freeze, cartoon or sports clips.
