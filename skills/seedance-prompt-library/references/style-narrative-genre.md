# Seedance Style Library — Narrative and genre — cinematic short, comedy, horror, epic, game UI

Detail file for `style-library.md`: templates in full, English then 中文 — summary, use-when, guidance, example cases, structure, pitfalls, copy-ready lead-in.

## cinematic-narrative-short

### English

#### Cinematic narrative short

Multi-act storytelling in 15 to 60 seconds. Titled acts, a character card ahead of the acts, and a reveal written as a concrete image rather than as a promise of surprise.

**Use when:** Trailers, mini-dramas, disaster set pieces, sci-fi mysteries and romance shorts — anything where the viewer should follow a plot rather than admire a look.

**Guidance:**

- Title each act. The romance trailer labels its acts The Message and Running Through the City, and the title itself constrains how much information that act carries.
- Keep the character card to five slots — hair, top, bottom, shoes, carried object. That is enough for the model to recognise the person without overloading the identity budget.

**Examples:** [#1](https://goodcase.ai/cases/caden-flux-seedance-ai-8ffb5f062951) [#2](https://goodcase.ai/cases/sci-fi-mystery-message-from-2100) [#3](https://goodcase.ai/cases/mermaid-rescue-cinematic-story)

**Structure:**
1. Genre and visual key: reference aesthetic, grading, lens behaviour, editing tempo
1. Character cards ahead of the acts, one short block per person
1. Acts, each with a title and a time window
1. Shots inside each act, varying in count between acts
1. Music and sound trajectory
1. Ending instruction, stated as a cut rather than as a feeling

**Pitfalls:**
- Even pacing. If every act gets the same number of shots, the story reads as a montage; vary shot counts deliberately.
- Leaving the dialogue to the model. Generated lines drift off-genre; write them, even if only one per act.
- Single-generation clips over 30 seconds show a marked rise in identity drift. Restate the identity lock at the start of the second half or split the generation.
- Writing fade out at the end. The model really fades and burns the last two seconds; write a hard cut to black, no fade, no extended tail.

**Copy-ready lead-in:** I want a cinematic narrative short. [The story: an astronaut in an abandoned space station receives a message from the year 2100.] [Genre and mood: sci-fi mystery, cold palette.] [15 seconds.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 电影级叙事短片

15 到 60 秒的多幕叙事。每幕带标题，角色卡写在幕之前，反转写成具体画面而不是一句会让人震惊。

**适用场景:** 预告片、迷你剧、灾难段落、科幻悬念、爱情短片——观众要跟剧情而不是看质感的场合。

**要点:**

- 给每一幕起标题。浪漫预告那条把幕命名为 The Message 和 Running Through the City，标题本身就约束了这一幕能装多少信息。
- 角色卡控制在五格——发型、上衣、下装、鞋、随身物。够模型认人，又不会吃光身份预算。

**示例:** [#1](https://goodcase.ai/cases/caden-flux-seedance-ai-8ffb5f062951) [#2](https://goodcase.ai/cases/sci-fi-mystery-message-from-2100) [#3](https://goodcase.ai/cases/mermaid-rescue-cinematic-story)

**结构:**
1. 类型与视觉基调：参照美学、调色、镜头行为、剪辑节奏
1. 角色卡写在分幕之前，每人一小块
1. 分幕，每幕带标题和时间窗
1. 幕内镜头，各幕镜头数量不要一样
1. 音乐与音效走向
1. 收尾指令，写成一个剪辑动作而不是一种感觉

**常见坑:**
- 节奏平均。每幕镜头数一样，故事就读成蒙太奇了，要刻意给不同数量。
- 把台词交给模型。生成的台词会偏离类型，自己写，哪怕每幕只写一句。
- 单条生成超过 30 秒，身份漂移概率明显上升。在后半段开头重申身份锁，或者干脆拆开生成。
- 结尾写 fade out。模型会真的淡出，白白烧掉最后两秒，应该写 hard cut to black、不淡出、不延长尾音。

**可复制引导语:** 我要做一条电影感的叙事短片，【故事是：宇航员在废弃空间站里收到一条来自 2100 年的讯息】，【想要的类型和气质：科幻悬疑，冷色调】，【时长 15 秒】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## meme-comedy

### English

#### Twist-ending comedy skit

A short skit where every beat is laid down to serve one punchline. The joke has to land on something visible, and the absurdity only works when the camera and the physics stay dead serious.

**Use when:** Meme clips, prank and revenge skits, absurd scale gags, family comedy — anything whose payload is one laugh at the end.

**Guidance:**

- Fix where the laugh lands first, then work backwards. The duck wizard case names its sections `Hook`, `The Spell`, `Countdown`, `Twist`, `Reaction`, `Punchline` and puts the payoff in the 26–30 second slot.
- Make the twist a visible object. The whole FIVE MORE MINUTES skit pays off on a close-up of `one black sneaker and one grey sneaker`.

**Examples:** [#1](https://goodcase.ai/cases/seedance-create-a-30-second-1080p-ultra-realistic-korean-subway-action-comedy-scene-usi-93b40e9db5b1) [#2](https://goodcase.ai/cases/aiwithnatalia-seedance-ai-7597faa7285f) [#3](https://goodcase.ai/cases/case-142119be6421) [#4](https://goodcase.ai/cases/seharshinwari-seedance-ai-fef37a593d87)

**Structure:**
1. Opening line: duration, look (ultra-realistic or photorealistic absurd), the genre named as comedy, and whether there are reference images
1. Character cards: appearance plus a personality written as an emotional arc, such as playful then shocked and embarrassed
1. Location: an ordinary low-budget real place, described plainly
1. Timecoded beats with headings, running from hook to punchline
1. Spoken lines written into the beat where they are said, one sentence each
1. Bystander reactions and the closing expression as their own beat
1. Negative list: no gore, no teleportation, no duplicated people, no subtitles or on-screen text

**Pitfalls:**
- Describing the joke with adjectives like funny or hilarious. The model has nothing to act on; replace them with one concrete action or object.
- Firing the twist with no pause before it. FIVE MORE MINUTES holds `one silent second` on the two of them before they both start laughing.
- Asking the model to render end text. The duck wizard case closes on `Never rush a spell` plus emoji, which comes out garbled — leave a clean tail frame and add the text in post.
- Letting a character's mood flip without a written trigger. The subway skit spells out the man's arc as `playful, then shocked and embarrassed` and gives each stage its own on-screen cause.

**Copy-ready lead-in:** I want a short comedy clip with a twist ending. [Setup: a man quietly stuffing food into his bag at a buffet.] [Twist: he opens the bag at home and the restaurant owner's cat climbs out.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 反转结尾搞笑短片

所有节拍都为一个笑点服务的短剧。笑点得落在一个看得见的东西上，荒诞设定要配一本正经的相机和物理才立得住。

**适用场景:** 玩梗片、整蛊和复仇小剧场、荒诞比例梗、家庭喜剧，任何有效载荷就是结尾那一下笑的片子。

**要点:**

- 先钉死笑点落在哪一秒，再往回铺。女巫变鸭那条直接把段落命名成 `Hook`、`The Spell`、`Countdown`、`Twist`、`Reaction`、`Punchline`，兑现放在 26–30 秒那一槽。
- 反转得是一个看得见的东西。FIVE MORE MINUTES 整条片子押在脚部特写 `one black sneaker and one grey sneaker` 上。

**示例:** [#1](https://goodcase.ai/cases/seedance-create-a-30-second-1080p-ultra-realistic-korean-subway-action-comedy-scene-usi-93b40e9db5b1) [#2](https://goodcase.ai/cases/aiwithnatalia-seedance-ai-7597faa7285f) [#3](https://goodcase.ai/cases/case-142119be6421) [#4](https://goodcase.ai/cases/seharshinwari-seedance-ai-fef37a593d87)

**结构:**
1. 开场一句：时长、画风（ultra-realistic 或 photorealistic absurd）、片种写明是 comedy、有没有参考图
1. 角色卡：外貌加一句性格，性格写成情绪弧，比如 playful, then shocked and embarrassed
1. 场景：一个普通的、便宜的真实地方，平铺直叙写
1. 带小标题的时间码分段，从 hook 一路推到 punchline
1. 台词写进它被说出的那一拍，每句一句话
1. 旁人反应和收尾表情单独占一拍
1. 负面清单：禁血腥、禁瞬移、禁复制人、禁字幕和上屏文字

**常见坑:**
- 用 funny、hilarious 这类形容词描述笑点。模型没东西可演，要换成一个具体动作或物件。
- 反转前不留停顿就直接炸。FIVE MORE MINUTES 在两个人笑出来之前先停了 `one silent second`。
- 让模型画结尾文字。女巫变鸭那条收在 `Never rush a spell` 加表情符号，生成出来大概率是乱码，应该留干净收尾画面，文字后期加。
- 角色情绪没有写明触发就翻转。地铁那条把男生的弧线写成 `playful, then shocked and embarrassed`，每一段都在画面里给了起因。

**可复制引导语:** 我要做一条有反转的搞笑短片，【设定是一个人在自助餐厅偷偷往包里塞食物】，【反转是他回家打开包，钻出来一只餐厅老板的猫】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## horror-suspense

### English

#### Horror and suspense

Every shot carries its own timecode and shows one visible change on a body. The dread comes from the chain — a look, veins, a bite, the next person — and the ending seals a door without settling anything.

**Use when:** Outbreak and possession clips, corridor chases, ritual scenes — anything where the fear comes from a body changing on a clock.

**Guidance:**

- Give every shot a timecode and exactly one change. The sleeper-train case fits 26 shots into 30 seconds, where Shot 2 is only `dark veins emerging beneath the skin` and Shot 3 is only `Her eyes cloud milky white`.
- Lock the face in the very first shot, before anything happens. The sleeper train opens with `<<<image_1>>>, face and outfit matching reference`; the zombie-train case uses `Character A, matching reference face/outfit`; the ritual case uses `Keep the Word character's face and outfit consistent throughout`.

**Examples:** [#1](https://goodcase.ai/cases/seedance-shot-1-0-0-1-2s-image-1-face-and-outfit-matching-reference-lying-in-b6d9ef0e370e) [#2](https://goodcase.ai/cases/case-3b1796c66ab4) [#3](https://goodcase.ai/cases/case-b529ffbdfd9a) [#4](https://goodcase.ai/cases/seedance-30-sec-cinematic-korean-folk-horror-ritual-78323fedb479)

**Structure:**
1. Header: runtime, the genre named, and the reference lock on whoever turns first
1. Shot 1 with a timecode: patient zero in an ordinary seat or bunk, already carrying one symptom
1. Escalation shots, each adding exactly one visible change: veins, milky eyes, a stiff head tilt
1. The trigger shot: the attack itself, written as slow motion with impact
1. Transmission: the bitten person runs the same escalation on a shorter clock
1. Crowd panic and the barricade: the door, the luggage, hands clawing through glass
1. Closing shot: a sealed door still shuddering, or a wide exterior, with nothing resolved

**Pitfalls:**
- Cramming a whole transformation into one shot. Split it across four or five: eyes cloud, veins branch, body convulses, inhuman scream, head snaps forward.
- Buying the horror with gore volume. The hardest beats in the top cases are a single blood drop landing on a forehead, held as extreme close-up in slow motion.
- Letting the middle collapse into a brawl where nobody can tell who bit whom. Even the chaos shots name a subject and a target, like `The infected turns and lunges at nearby passengers`.
- Putting the consistency lock at the end with the style notes. By then the face has already drifted; the lock belongs in Shot 1, and the infected version still has to be the same face.

**Copy-ready lead-in:** I want a horror-suspense clip. [The setting is an underground car park late at night, a young woman looking for her car.] [The first to turn is the security guard; I am sending you his reference photo.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 恐怖悬疑短片

每一镜都带自己的时间码，身上只发生一个看得见的变化。吓人的地方在于这些变化一环扣一环：一个眼神、浮起的血管、一口咬下去、下一个人。结尾把门关上，事情不了结。

**适用场景:** 感染爆发、附身、走廊追逐、驱邪仪式，任何靠一具身体按秒变化来吓人的片子。

**要点:**

- 每一镜给时间码，而且只放一个变化。卧铺列车那条把 26 个镜头排进 30 秒，Shot 2 只有 `dark veins emerging beneath the skin`，Shot 3 只有 `Her eyes cloud milky white`。
- 第一镜就把脸锁死，别等事情发生。卧铺列车开头写 `<<<image_1>>>, face and outfit matching reference`；丧尸列车那条写 `Character A, matching reference face/outfit`；韩屋仪式那条写 `Keep the Word character's face and outfit consistent throughout`。

**示例:** [#1](https://goodcase.ai/cases/seedance-shot-1-0-0-1-2s-image-1-face-and-outfit-matching-reference-lying-in-b6d9ef0e370e) [#2](https://goodcase.ai/cases/case-3b1796c66ab4) [#3](https://goodcase.ai/cases/case-b529ffbdfd9a) [#4](https://goodcase.ai/cases/seedance-30-sec-cinematic-korean-folk-horror-ritual-78323fedb479)

**结构:**
1. 开头：时长、片种，以及第一个要变的人的参考图锁定
1. Shot 1 带时间码：零号病人坐在普通的座位或铺位上，身上已经有一个症状
1. 递进镜头，每一镜只加一个看得见的变化：血管、白眼、脖子僵硬地偏过去
1. 触发镜：袭击本身，写成慢动作加冲击
1. 传染：被咬的人走同一套递进，时间压得更短
1. 人群恐慌和封门：门、行李、从玻璃后抓过来的手
1. 收尾镜：封住的门还在震，或者一个外部大景，什么都没解决

**常见坑:**
- 一镜里塞完整个变身。拆成四五镜：白眼、血管爬开、抽搐、非人的嘶吼、头猛地甩回来。
- 靠血浆量买恐怖。高热度那几条最狠的镜头是一滴血落在额头上，用极近景加慢动作拖住。
- 中段塌成一团乱打，看不清谁咬了谁。连混乱镜头也要点名主语和对象，像 `The infected turns and lunges at nearby passengers`。
- 把一致性锁放到结尾的风格段里。放那么后面脸早就飘了，锁定句要写在 Shot 1，而且感染之后仍然得是同一张脸。

**可复制引导语:** 我要做一条恐怖悬疑短片，【场景是深夜的地下车库，一个女生在找自己的车】，【第一个出事的是那位保安，我把他的参考图发给你】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## epic-fantasy-scifi

### English

#### Epic fantasy and sci-fi spectacle

Monsters, dragons, world reveals. Each entity gets its own definition block, the shots are cut by timecode, and scale is bought with reference objects and low angles rather than words like massive.

**Use when:** Kaiju attacks, dragon battles, transformation sequences, world reveals — anything whose payload is one physical spectacle at blockbuster scale.

**Guidance:**

- Split the entities into their own blocks before any scene text. The kaiju jet case defines Pilot, Seabaycity, Monster and Jet separately, each closed with its scope: `Appearance only`, `Environment only`, `Vehicle only`.
- Buy scale with reference objects and camera angles. The same case instructs `sell the size of the monster with low angles and the city for scale`, and puts a dramatic low angle in CUT 1.

**Examples:** [#1](https://goodcase.ai/cases/weeleey6-seedance-ai-b03a5481e168) [#2](https://goodcase.ai/cases/zyrellix-seedance-ai-5fa856d9472a) [#3](https://goodcase.ai/cases/seedance-create-a-30-second-ultra-cinematic-supernatural-fantasy-sequence-photorealisti-6d87ff7834d3) [#4](https://goodcase.ai/cases/zyrellix-seedance-ai-b83a3b47ae61)

**Structure:**
1. Opening line: duration, the genre named (cinematic dark fantasy, kaiju action sequence), and whether it is photorealistic or animated
1. Entity blocks: one paragraph each for the character, the creature, the vehicle and the city, each tagged for what it supplies
1. Setting and mood: weather, light sources, level of destruction, colour grade direction
1. Shot breakdown: CUT 1 / CUT 2 with timecodes, or one continuous camera path with named passages
1. The spectacle beat written on its own, with cause and effect spelled out
1. Technical tail: grade, fog, grain, lens, render style
1. Rules paragraph: references are appearance only, keep the face consistent, and state what the final frame holds

**Pitfalls:**
- Stuffing five spectacles into fifteen seconds. Each one comes out half-finished; give the clip one blow-up and treat every other shot as setup.
- Relying on epic and massive alone. Without a building, a city or a low angle for comparison the monster ends up human-sized.
- Leaving stray characters in the body text. The ruined-bedroom case has a t.co link sitting mid-sentence, and junk like that gets read as picture content — strip it.
- Not saying what the last frame holds. The kaiju jet case ends with `Final frame on the monster crashing into the bay, stable and clean`; without that line the tail tends to wobble or smear.

**Copy-ready lead-in:** I want an epic fantasy spectacle clip. [The lead is a young man with a long blade on his back, standing in a half-buried desert city.] [The spectacle: a sand worm bursts up through the street from below.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 奇幻科幻大场面

怪兽、巨龙、世界观展示。每个实体单独给一个定义块，镜头按时间码切开，尺度感靠参照物和低机位换，靠 massive 这种词换不来。

**适用场景:** 怪兽攻城、巨龙对战、变身序列、世界观展示，任何有效载荷是一个大片级物理奇观的片子。

**要点:**

- 先把实体拆成独立的块，再写场景。战机怪兽那条把 Pilot、Seabaycity、Monster、Jet 各写一段，每段结尾标清用途：`Appearance only`、`Environment only`、`Vehicle only`。
- 尺度感靠参照物和机位买。同一条明确要求 `sell the size of the monster with low angles and the city for scale`，CUT 1 就是一个戏剧性低机位。

**示例:** [#1](https://goodcase.ai/cases/weeleey6-seedance-ai-b03a5481e168) [#2](https://goodcase.ai/cases/zyrellix-seedance-ai-5fa856d9472a) [#3](https://goodcase.ai/cases/seedance-create-a-30-second-ultra-cinematic-supernatural-fantasy-sequence-photorealisti-6d87ff7834d3) [#4](https://goodcase.ai/cases/zyrellix-seedance-ai-b83a3b47ae61)

**结构:**
1. 开场一句：时长、片种写明（cinematic dark fantasy、kaiju action sequence 之类）、是写实还是动画
1. 实体定义块：人物、怪兽、载具、城市各一段，每段标清楚它只提供什么
1. 场景与气氛：天气、光源、破坏程度、调色方向
1. 镜头切分：CUT 1 / CUT 2 带时间码，或者一条连续镜头路径并点名每次穿过什么
1. 奇观那一拍单独写，把因果交代清楚
1. 技术收尾段：调色、雾、颗粒、镜头、渲染风格
1. 规则段：参考图只取外观、脸要一致、最后一帧停在什么上面

**常见坑:**
- 十五秒塞五个奇观。每个都做成半成品，一条片子只给一个爆点，其余镜头当铺垫。
- 只靠 epic、massive 这类词。没有楼、没有城、没有低机位做参照，怪兽出来就和人一样高。
- 正文里留着脏字符。废墟黑猫那条句子中间夹了一条 t.co 链接，这种东西会被当成画面内容，要清掉。
- 不交代最后一帧停在哪。战机怪兽那条写了 `Final frame on the monster crashing into the bay, stable and clean`，少了这句收尾容易抖或者糊。

**可复制引导语:** 我要做一条奇幻大场面视频，【主角是一个背着长刀的少年，站在被沙埋掉一半的城市里】，【奇观是一只沙虫从地下顶穿整条街冲出来】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## game-ui-livestream

### English

#### Gameplay capture with HUD and stream overlay

The screen itself is the shot: a fake gameplay capture, livestream or desktop recording. It holds up when the overlay layer is pinned to fixed positions and its numbers and banners change in step with the action.

**Use when:** GTA-style mission clips, streamer facecam plus game footage, and interactive desktop or UI recordings where the HUD has to read as a real interface.

**Guidance:**

- Pin every overlay to a named screen position before the timeline starts. GTA 6 Simulation opens with `Fixed full-screen game HUD throughout` and puts the streamer in a `bottom-right square pink-blue neon facecam`; the snow-station trailer assigns one element to each corner, stamina bars top-left, objective banner top-center, date top-right, minimap bottom-left, button prompts bottom-right.
- Treat the HUD as a scoreboard that changes with each beat. GTA 6 Simulation tracks ammo `from 24/120 to 14/120` and wanted level from two stars to three; the diamond escape gives every segment its own HUD block, going from `MISSION: STEAL VIP NECKLACE` to `TARGET ACQUIRED` to `ESCAPE SUCCESSFUL`.

**Examples:** [#1](https://goodcase.ai/cases/seedance-gta-6-simulation-414a3b385a58) [#2](https://goodcase.ai/cases/seedance-mission-the-great-diamond-escape-39fea191a6da) [#3](https://goodcase.ai/cases/seedance-2-5-ai-cabf3749d5b6) [#4](https://goodcase.ai/cases/seedance-leaving-work-at-five-shouldn-t-require-stealth-mode-but-her-boss-made-it-a-mis-8495c8c9337e)

**Structure:**
1. Format header: duration, aspect ratio, how the take is cut, and a plain statement that this is game capture
1. Character lock: Image1 for face and identity only, outfit written out in text
1. Screen layer spec: where each HUD element, facecam, chat or subtitle sits, and what language it uses, fixed throughout
1. Camera rig: third-person follow distance and FOV, or one locked camera for desktop recordings
1. Timeline segments: each one carries the action, the HUD state change and any spoken line
1. Audio: engine, footsteps, keyboard and mouse, ambience, voice language
1. Strict rules tail: exact character counts, no extra cuts, HUD stays put, how the clip may and may not end

**Pitfalls:**
- The HUD slides around or changes layout between beats. Write `HUD fixed in the same screen positions` as a hard rule and only let the values change, never the layout.
- Long HUD sentences come out as garbled text. Keep banners to two to four capitalised words like the diamond escape does, and keep numbers in a simple pattern like 38/120.
- The streamer or hero shows up twice, once in the facecam and once in the game world, or in a reflection. GTA 6 Simulation states HANEUL appears only in the facecam; the office case removes any mirror that could create a second NAGI.
- The model edits it like a cinematic trailer, with cuts and a tidy ending. Write no cuts and no transitions; if you need a closing shot, declare one hard cut at an exact second, as in `Exactly one hard cut at 27s`, and rule out a black screen or end card.

**Copy-ready lead-in:** I want a video that looks like real gameplay capture. [The hero is a short-haired girl in a school uniform; I am sending you her photo.] [The mission: steal the last rice ball from a convenience store late at night and escape into the street.] [A streamer facecam sits in the bottom-right corner, with scrolling live chat on the left.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 游戏实机录屏与直播叠层

屏幕本身就是画面，假装是一段游戏实机、直播或桌面录屏。成立的关键是叠层钉死在固定位置，上面的数字和横幅跟着剧情一格一格变。

**适用场景:** GTA 风格的任务片段、主播小窗加游戏画面、互动桌面或界面录屏这类片子，HUD 要看起来像真的界面。

**要点:**

- 时间轴开始之前，先把每个叠层钉到一个具体位置。GTA 6 Simulation 开头就写 `Fixed full-screen game HUD throughout`，主播放在 `bottom-right square pink-blue neon facecam`；雪下车站那条一个角放一样东西，左上体力条，顶部中间任务横幅，右上日期，左下小地图，右下按键提示。
- 把 HUD 当记分牌写，每一段都让它变一次。GTA 6 Simulation 写了弹药 `from 24/120 to 14/120`，通缉星从两颗涨到三颗；钻石逃亡那条每段单独一个 HUD 块，从 `MISSION: STEAL VIP NECKLACE` 到 `TARGET ACQUIRED` 再到 `ESCAPE SUCCESSFUL`。

**示例:** [#1](https://goodcase.ai/cases/seedance-gta-6-simulation-414a3b385a58) [#2](https://goodcase.ai/cases/seedance-mission-the-great-diamond-escape-39fea191a6da) [#3](https://goodcase.ai/cases/seedance-2-5-ai-cabf3749d5b6) [#4](https://goodcase.ai/cases/seedance-leaving-work-at-five-shouldn-t-require-stealth-mode-but-her-boss-made-it-a-mis-8495c8c9337e)

**结构:**
1. 格式开头：时长、画幅、镜头怎么切，再直说这是一段游戏录屏
1. 人物锁定：Image1 只管脸和身份，服装用文字写全
1. 屏幕叠层说明：HUD 各元素、主播小窗、弹幕或字幕各放哪、用什么语言，全程固定
1. 机位设定：第三人称跟随的距离和视角，桌面录屏就写一个固定机位
1. 时间轴分段：每段写清动作、HUD 状态变化、这一段说的台词
1. 音频：引擎、脚步、键盘鼠标、环境声、人声语言
1. 硬规则收尾：人数写死、不许多切、HUD 不动、结尾能怎么收不能怎么收

**常见坑:**
- HUD 在段与段之间漂移或者换布局。硬规则里写上 `HUD fixed in the same screen positions`，只让数值变，布局一律不动。
- HUD 上的长句子出来是乱码。横幅控制在两到四个大写词，像钻石逃亡那样，数字也用 38/120 这种简单格式。
- 主播或主角出现两次，小窗里一个，游戏世界里又一个，或者镜子里多出一个。GTA 6 Simulation 写明 HANEUL 只出现在右下小窗；五点下班那条干脆规定电梯里没有镜子。
- 模型把它剪成了电影预告片，有剪切还有一个圆满结尾。写明不切镜不转场；真要一个收尾镜头，就像 `Exactly one hard cut at 27s` 那样把唯一一刀钉在具体秒数，再排除黑屏和片尾卡。

**可复制引导语:** 我要做一段看起来像游戏实机录屏的视频，【主角是一个穿校服的短发女生，人物照片我提供给你】，【任务是深夜从便利店偷走最后一个饭团再逃到街上】，【画面右下角有主播摄像头小窗，左边是滚动弹幕】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

