# Seedance Style Library — UGC and realism — handheld, POV, creator review, retro DV, travel, pets

Detail file for `style-library.md`: templates in full, English then 中文 — summary, use-when, guidance, example cases, structure, pitfalls, copy-ready lead-in.

## handheld-ugc-vlog

### English

#### Handheld UGC vlog

Buy believability with camera defects. Name a specific consumer camera era, list its flaws as requirements, and switch cinematic polish off by hand.

**Use when:** Personal-feeling footage: daily life, travel, gym, cooking, get-ready-with-me. Use it whenever the goal is looks like someone actually filmed this rather than looks expensive.

**Guidance:**

- Use camera defects as the realism switch: hand shake, focus hunting, exposure breathing, drifting composition, uneven zooms, occasional accidental face cropping. 23 cases in the corpus reach phone-footage texture with this vocabulary.
- Name the gear era rather than asking for realism: mini DV camcorder, 16mm, VHS, iPhone 16 Pro, chest-mounted action cam. A named device carries a whole optical signature that the word realistic does not.

**Examples:** [#1](https://goodcase.ai/cases/seedance-25-minidv-coffee-asmr-vlog) [#2](https://goodcase.ai/cases/16mm-analog-morning-vlog) [#3](https://goodcase.ai/cases/mightyking-seedance-ai-7bbc1d4f9ad9) [#4](https://goodcase.ai/cases/seedance-2-5-eba905fedcff)

**Structure:**
1. CAMERA: mount, era, handling flaws
1. LOOK: tape or film texture, grain, halation, contrast, exposure behaviour
1. STYLE: pacing and mood in one or two lines
1. SUBJECT and SETTING: who and where, kept short
1. STORYBOARD: short rows like `→ (3s, propped medium shot)` plus one spoken line
1. AUDIO NOTES and REALISM NOTES: ambient sound list, then body-language and imperfection list

**Pitfalls:**
- Asking for handheld authenticity and 4K cinematic lighting in the same prompt. They are two different light logics and the result lands in plastic territory.
- Letting the framing go to extreme close-up. The boyfriend-POV case explicitly bans faces filling the frame and caps the tightest framing at chest-up, because big close-ups expose AI faces.
- Using digital zoom as a transition. If you want a single take, add an explicit ban on digital zoom, sudden push-ins and invisible cuts.
- Over-writing the dialogue. Long lines pull attention off the picture and worsen lip sync; keep each line under about eight words.

**Copy-ready lead-in:** I want a handheld, everyday vlog. [On camera: a woman in her twenties wearing an oversized hoodie.] [Scene: making pour-over coffee in her own kitchen on a weekend morning.] I will attach reference images if I have them. Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 手持 UGC vlog

用相机缺陷换真实感。指名一个具体的消费级器材年代，把它的毛病写成要求，再手动关掉电影感。

**适用场景:** 要私人感的素材：日常、旅拍、健身、做饭、出门前准备。目标是像真有人拍的，而不是像很贵的时候用这套。

**要点:**

- 把相机缺陷当真实感开关：手抖、对焦来回找、曝光呼吸、构图漂移、变焦不匀、偶尔切掉半张脸。案例库里 23 条靠这套词表拿到手机实拍质感。
- 指名器材年代，不要笼统要求真实：mini DV 家用摄像机、16mm、VHS、iPhone 16 Pro、胸挂运动相机。一个具体型号带着整套光学特征，realistic 这个词带不来。

**示例:** [#1](https://goodcase.ai/cases/seedance-25-minidv-coffee-asmr-vlog) [#2](https://goodcase.ai/cases/16mm-analog-morning-vlog) [#3](https://goodcase.ai/cases/mightyking-seedance-ai-7bbc1d4f9ad9) [#4](https://goodcase.ai/cases/seedance-2-5-eba905fedcff)

**结构:**
1. CAMERA：机器怎么拿、什么年代、有哪些操作毛病
1. LOOK：磁带或胶片质感、颗粒、光晕、对比度、曝光行为
1. STYLE：节奏和情绪，一两行写完
1. SUBJECT 与 SETTING：谁、在哪，都写短
1. STORYBOARD：`→ (3s, propped medium shot)` 这种短行，配一句口语台词
1. AUDIO NOTES 与 REALISM NOTES：环境音清单，然后是肢体语言和瑕疵清单

**常见坑:**
- 同一条 prompt 里既要手持真实感又要 4K 电影级打光。两套光线逻辑打架，结果落在塑料感上。
- 让景别推到大特写。男友视角那条明确禁止脸部填满画面，最近只给到胸口以上，因为大特写会暴露 AI 脸。
- 用数字变焦当转场。要一镜到底就补一句禁止数字变焦、突然推近和隐形剪辑。
- 台词写太长。长句抢画面还拖垮口型，每句控制在八个词以内。

**可复制引导语:** 我要做一条手持感的生活 vlog，【出镜的人是：一位二十多岁的女生，穿宽松卫衣】，【场景是：周末早上在自家厨房做手冲咖啡】，有参考图我会一起发给你。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## pov-continuous-take

### English

#### First-person continuous take

Bodycam, GoPro, FPV and handlebar POV. The camera is mounted on a body, so its motion has to be derived from that body, and every cut has to be declared by hand.

**Use when:** Immersive footage where the viewer is the operator: tactical entry, action sports, cooking from the cook's eyes, drone flight. 32 of 207 cases sit here.

**Guidance:**

- Declare the physical mount and its height so the model can derive the shake: chest-mounted on the point agent, POV chest-to-eye height, moving only with the body.
- Refuse an empty first frame. The GoPro fishing case writes `Non-empty opening frame: already mid-cast, rod raised, line already peeling off the reel`, which removes the dead first second.

**Examples:** [#1](https://goodcase.ai/cases/seedance-2-5-d68024212dfc) [#2](https://goodcase.ai/cases/seedance-2-5-gopro-94a73eef1dbf) [#3](https://goodcase.ai/cases/seedance-2-5-f1696dad13bc) [#4](https://goodcase.ai/cases/fpv-cd4a852a53ba)

**Structure:**
1. SCENE CONTEXT: one paragraph naming the subject, the mount and the total duration
1. ACTIVE REFERENCES: named tokens for location, hands and props
1. LOCATION MAP: what sits in foreground, midground and background per segment, plus camera height
1. FIRST FRAME / BLOCKING: a non-empty opening frame, already mid-action
1. FORMAT MODE: where the hard cuts fall and which stretches are one continuous take
1. OPTICS: field of view per segment, with a no-drift clause
1. Timeline and audio

**Pitfalls:**
- The operator's own face appearing in frame. Add `the camera itself is never visible` and describe only what the hands do.
- Hands entering frame without a left or right assignment. Say which hand holds what, or a third hand grows in.
- Scheduling a large scene jump inside a stretch labelled one continuous take. Either walk there in real time or put a declared hard cut at the boundary.
- Forgetting to ban cinematic treatment. Bodycam and action-cam material needs an explicit `no slow-motion, no cinematic grading` or it turns into a movie trailer.

**Copy-ready lead-in:** I want a first-person clip in one continuous take. [My point of view: riding a mountain bike down a forest trail.] [My hands and the handlebars should stay in frame.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 第一人称一镜到底

执法记录仪、GoPro、FPV 和车把视角。相机挂在身体上，运动必须从身体推导，每一次剪辑都得手动声明。

**适用场景:** 要观众就是操作者的沉浸素材：破门突入、极限运动、厨师视角做饭、无人机飞行。207 条里 32 条属于这类。

**要点:**

- 声明挂载位置和高度，模型才能推出该怎么晃：胸挂在破门手身上、POV 保持胸到眼的高度、只随身体移动。
- 拒绝空首帧。GoPro 钓鱼那条写 `Non-empty opening frame: already mid-cast, rod raised, line already peeling off the reel`，把死掉的第一秒省掉了。

**示例:** [#1](https://goodcase.ai/cases/seedance-2-5-d68024212dfc) [#2](https://goodcase.ai/cases/seedance-2-5-gopro-94a73eef1dbf) [#3](https://goodcase.ai/cases/seedance-2-5-f1696dad13bc) [#4](https://goodcase.ai/cases/fpv-cd4a852a53ba)

**结构:**
1. SCENE CONTEXT：一段话交代主体、挂载方式和总时长
1. ACTIVE REFERENCES：场景、手和道具的命名 token
1. LOCATION MAP：每段的前景、中景、背景各是什么，以及机位高度
1. FIRST FRAME / BLOCKING：首帧非空，开场就在动作中间
1. FORMAT MODE：硬切落在哪里，哪几段是连续一镜
1. OPTICS：每段的视场角，附一句段内不许漂移
1. 时间轴与音频

**常见坑:**
- 操作者自己的脸入画。补一句 `the camera itself is never visible`，只描述手在做什么。
- 手入画却不说左右手和持物。要写清哪只手拿什么，否则会长出第三只手。
- 在标了一镜到底的段落里安排跨场景大跳。要么实时走过去，要么在边界放一个声明过的硬切。
- 忘了禁掉电影化处理。执法记录仪和运动相机素材要明写 no slow-motion, no cinematic grading，否则会变成电影预告片。

**可复制引导语:** 我要做一条第一人称一镜到底的视频，【我的视角是：骑着山地车从林道冲下山】，【画面里要出现我的双手和车把】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## ugc-creator-review

### English

#### UGC creator review with spoken lines

A creator unboxes, handles and endorses a product on camera. Two independent locks are needed — one on the person, one on the product — and the spoken lines are welded into the actions.

**Use when:** Affiliate-style product videos, unboxings and creator reviews where the product must stay recognisable while being picked up, rotated and worn.

**Guidance:**

- Lock the product separately from the person and decompose it into parts. The sunglasses review names frame shape, lenses, hinges, colours, materials and proportions, and locks the retail box and leather case as their own references.
- Put each line inline at its moment. The coffee-machine ad places `I finally tried this coffee machine` on the second the creator walks into the kitchen, not in a separate dialogue section.

**Examples:** [#1](https://goodcase.ai/cases/seedance-2-5-ugc-69e79f387106) [#2](https://goodcase.ai/cases/seedance-2-5-ugc-7de9338ecfc9) [#3](https://goodcase.ai/cases/case-b157d9c072bc)

**Structure:**
1. Character lock paragraph (face, hair, makeup, skin tone, proportions, full outfit)
1. Product lock paragraph, structurally decomposed
1. Setting and light: room, time of day, handheld smartphone feel
1. Beat flow: unbox, detail rotation, wear or use, mirror or camera check, place-back
1. Spoken lines placed inline at the beat where they are said
1. Requirements tail: aspect ratio, duration, realistic hands, no logos or watermarks

**Pitfalls:**
- Holding a macro shot on a printed label. Brand text is almost always rendered wrong; either keep the tight shots off the text or require an unbranded surface.
- Asking the creator to walk and perform a fine product manipulation at the same time. Split them into two beats.
- Letting the spoken line run long. When lip sync slips, cut the sentence rather than adding lip-sync adjectives.
- Requesting on-screen slogans from the model. Generated typography comes out garbled; leave a clean tail frame and add text in post.

**Copy-ready lead-in:** I want a UGC creator review that sells a product. [My product is a bottle of shampoo; I am sending you the product photos.] [On camera: a woman with long hair, talking while she uses it in front of the bathroom mirror.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### UGC 口播测评带货

创作者对着镜头开箱、上手、种草。要两把独立的锁——一把锁人，一把锁产品——台词焊进动作里。

**适用场景:** 带货型产品视频、开箱和创作者测评：产品要在被拿起、旋转、佩戴的过程中始终认得出来。

**要点:**

- 产品锁和人物锁分开写，并把产品拆成结构件。太阳镜测评那条点名了镜框形状、镜片、铰链、颜色、材质、比例，还把零售盒和皮套各自当独立参考锁住。
- 台词写在它发生的那一拍里。咖啡机广告把 `I finally tried this coffee machine` 放在创作者走进厨房的那一秒，不另开对白区。

**示例:** [#1](https://goodcase.ai/cases/seedance-2-5-ugc-69e79f387106) [#2](https://goodcase.ai/cases/seedance-2-5-ugc-7de9338ecfc9) [#3](https://goodcase.ai/cases/case-b157d9c072bc)

**结构:**
1. 人物锁定段（脸、发型、妆、肤色、比例、整套服装）
1. 产品锁定段，按结构拆开写
1. 场景与光线：房间、时段、手持手机质感
1. 节拍流程：开箱、细节旋转、佩戴或使用、对镜或对镜头确认、放回
1. 台词就写在它被说出的那一拍里
1. 需求收尾：画幅、时长、realistic hands、no logos or watermarks

**常见坑:**
- 微距镜头停在印刷标签上。品牌文字几乎必错，要么特写避开文字，要么直接要求无品牌表面。
- 让创作者边走边做精细的产品操作。拆成两拍。
- 台词写太长。口型对不上时应该砍句子，而不是加口型形容词。
- 让模型渲染上屏 slogan。生成的字排出来是乱码，应该留一个干净的收尾画面，文字后期加。

**可复制引导语:** 我要做一个 UGC 口播测评带货视频，【我的产品是一瓶洗发水，产品图片我提供给你】，【出镜的人是一位长发女生，在浴室镜子前边用边讲】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## retro-found-footage

### English

#### Early-2000s DV home video

The period feel comes from camera defects and one tiny everyday incident. Write the camcorder's autofocus hunting, exposure shifts and handheld shake as an explicit list, keep the story small, and the clip reads as a real old tape.

**Use when:** Home videos, travel diaries, MiniDV couple clips, neighbourhood walks — any everyday footage that should look recorded years ago on consumer gear.

**Guidance:**

- Write the camera paragraph as a defect list. The Seoul summer afternoon clip spells out `autofocus hunting, exposure shifts, accidental zooms`, then immediately bans `No stabilization, drone footage, gimbal movement`.
- Lock the person in one sentence and reuse it. The Seoul evening vlog closes with `Maintain the same face, hairstyle, clothing, body proportions`; with a reference photo, swap in the couple diary's `Use the uploaded reference image as the exact character reference`.

**Examples:** [#1](https://goodcase.ai/cases/seedance-prompt-create-a-30-second-1080p-ultra-realistic-personal-home-video-showing-a-f4036ce777fe) [#2](https://goodcase.ai/cases/seedance-use-the-uploaded-reference-image-as-the-exact-character-reference-214303ebc4cf) [#3](https://goodcase.ai/cases/seedance-it-s-the-little-moments-that-make-ai-feel-this-real-57c748edf467) [#4](https://goodcase.ai/cases/vlog-9decd38e99a4)

**Structure:**
1. Opening line: duration, resolution, the format named as an early-2000s DV home video, and whether there is a reference image
1. MAIN SUBJECT: age, skin, hairstyle, the full outfit, closed with one consistency lock
1. SETTING: a specific lived-in neighbourhood with its clutter, ending with an exclusion of landmarks, ads and brands
1. CAMERA: the camcorder's defect list, plus one line banning stabilisation and cinematic moves
1. Beat sections by timecode or headline, one small event each, with spoken lines written into the beat where they happen
1. AUDIO: location sound only, stated as no music
1. Tail: realism constraints, negative list, aspect ratio, and a hard cut to black

**Pitfalls:**
- Piling in 4K, cinematic lighting and sharp detail. Once image quality goes up the DV feel disappears; the period look is bought with the defect list alone.
- Cramming five events into thirty seconds. One timecode slot holds one action plus one reaction — the falling-leaf case spends a full six seconds per event.
- Letting props vanish or duplicate between beats. The Seoul afternoon clip states that after the kick the football stays with the children and does not come back or split in two; say where each prop ends up.
- Writing long spoken lines. When lip sync goes soft, cut the sentence — every line in these cases stays under one sentence, like `Okay, that was pointless.`

**Copy-ready lead-in:** I want a retro home-video clip. [Set it in the summer of 2003, shot on a consumer DV camcorder of that era.] [It follows my cousin walking home from school and meeting a stray cat.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 早年 DV 家庭录像

年代感靠机器缺陷和一件生活小事撑起来。把 DV 的对焦拉风箱、曝光跳动、手抖写成明确清单，剧情放小，整条就像一盘真的旧带子。

**适用场景:** 家庭录像、旅拍日志、MiniDV 情侣片、街区漫步，任何想看起来像多年前用家用机器拍下来的生活片段。

**要点:**

- 相机那段写成器材缺陷清单。首尔夏日午后那条整段列 `autofocus hunting, exposure shifts, accidental zooms`，紧跟着禁掉 `No stabilization, drone footage, gimbal movement`。
- 人物一句话锁死，整条复用。首尔夏夜 Vlog 用 `Maintain the same face, hairstyle, clothing, body proportions` 收尾；有参考图就换成情侣约会那条的 `Use the uploaded reference image as the exact character reference`。

**示例:** [#1](https://goodcase.ai/cases/seedance-prompt-create-a-30-second-1080p-ultra-realistic-personal-home-video-showing-a-f4036ce777fe) [#2](https://goodcase.ai/cases/seedance-use-the-uploaded-reference-image-as-the-exact-character-reference-214303ebc4cf) [#3](https://goodcase.ai/cases/seedance-it-s-the-little-moments-that-make-ai-feel-this-real-57c748edf467) [#4](https://goodcase.ai/cases/vlog-9decd38e99a4)

**结构:**
1. 开场一句：时长、分辨率、片种写成 early-2000s DV home video，说明有没有参考图
1. MAIN SUBJECT：年龄、皮肤、发型、整套衣服，收一句一致性锁
1. SETTING：具体的生活化街区和它的杂物，末尾排除地标、广告、品牌
1. CAMERA：DV 机器的缺陷清单，再加一句禁掉稳定器和电影感运镜
1. 按时间码或小标题分段，一段一件小事，台词写进它发生的那一拍
1. AUDIO：只留现场音，写明 no music
1. 收尾：realism 约束、负面清单、画幅，最后硬切到黑

**常见坑:**
- 往里堆 4K、cinematic lighting、sharp detail。画质一上去 DV 味就没了，年代感只能靠缺陷清单换。
- 三十秒塞五件事。一个时间码槽只放一个动作加一个反应，树叶那条一件事就占满六秒。
- 道具在两拍之间消失或者变成两个。首尔午后那条专门写了球踢回去之后留在孩子那边，不会回来也不会复制，每个道具的去向都要点名。
- 台词写成长句。口型一糊就该砍句子，案例里的台词都不超过一句，像 `Okay, that was pointless.`

**可复制引导语:** 我要做一条年代感家庭录像风格的视频，【时间设定在 2003 年夏天，用当时的家用 DV 拍的】，【拍的是我表妹放学回家路上遇到一只猫】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## travel-city-walk

### English

#### Cinematic travel vlog montage

One traveller moves through a place scene by scene, each scene carrying its own timecode, its own location and one short line. The polish is bought with film grain and golden-hour light.

**Use when:** Destination diaries, city walks, hikes, camping trips and departure sequences where one traveller has to stay the same person across six or eight locations.

**Guidance:**

- Head every scene with both a timecode and a place name. The Bali diary writes `Scene 3 (8-12s) — Rice Terrace & Jungle Moments`, and each block holds one location, one action and one camera move.
- Put the cinematic feel in a parameter list, not in adjectives. The Bali diary states `4K cinematic video, 24fps, 35mm film grain, realistic handheld camera` and adds warm vintage grading.

**Examples:** [#1](https://goodcase.ai/cases/seedance-a-cinematic-30-second-tropical-travel-vlog-montage-featuring-a-beautiful-20-yea-6af38a792806) [#2](https://goodcase.ai/cases/noorlewisx-seedance-ai-f8e8235cd94a) [#3](https://goodcase.ai/cases/nawalsehar-seedance-ai-531c19980c39) [#4](https://goodcase.ai/cases/seedance-a-cinematic-ai-travel-vlog-of-a-stylish-young-woman-exploring-a-vibrant-europea-0eaef30bc5e3)

**Structure:**
1. Opening line: runtime, aspect ratio, the format named as a cinematic travel vlog, and who the traveller is
1. Look block written as parameters: film stock, grain, colour grading, depth of field, frame rate, handheld feel
1. One-sentence consistency lock covering hair, makeup, outfit and expression across every scene
1. Scene blocks by timecode, each headed with a location name: arrival, a landscape wide, an activity beat, a food or slow-living beat
1. Spoken lines written inside the scene where they are said, one short sentence each
1. Closing scene at golden hour or at night, ending with her looking into the lens and signing off
1. Tail: voice and lip-sync requirements, then the exclusions for text, logo and watermark

**Pitfalls:**
- Packing eight scenes into thirty seconds and giving every one of them a line. The Bali diary runs eight scenes and only four of them speak.
- Naming the location and leaving the camera to the model. Each scene needs its own move, written like `Camera trails her from behind, then swings into a close-up`.
- Mixing in cheap phone-footage words such as shaky phone video or low quality. The handheld here sits on top of film grain and shallow depth of field, and image quality has to stay up.
- Turning the film into a string of empty landscape shots. Give every scene a concrete action: Bali has her walking barefoot at the tideline and drinking coconut water through a paper straw.

**Copy-ready lead-in:** I want a cinematic travel vlog montage. [The destination is Kyoto in November, at the peak of the autumn leaves.] [On camera: a young woman with a backpack, walking from an early-morning alley to the riverbank at dusk.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 电影感旅行漫游

一个人按场次走过一个地方，每场有自己的时间码、自己的地点和一句短台词。质感靠胶片颗粒和黄金时刻的光撑起来，手机瑕疵那套在这里用不上。

**适用场景:** 目的地日记、城市漫游、徒步、露营、出发启程这类片子：一个旅行者要在六到八个地点里保持是同一个人。

**要点:**

- 每一场的标题同时给时间码和地点。巴厘岛那条写成 `Scene 3 (8-12s) — Rice Terrace & Jungle Moments`，一个段落就管一个地点、一个动作、一个运镜。
- 电影感写成参数表，别堆形容词。巴厘岛那条直接写 `4K cinematic video, 24fps, 35mm film grain, realistic handheld camera`，再补暖色复古调。

**示例:** [#1](https://goodcase.ai/cases/seedance-a-cinematic-30-second-tropical-travel-vlog-montage-featuring-a-beautiful-20-yea-6af38a792806) [#2](https://goodcase.ai/cases/noorlewisx-seedance-ai-f8e8235cd94a) [#3](https://goodcase.ai/cases/nawalsehar-seedance-ai-531c19980c39) [#4](https://goodcase.ai/cases/seedance-a-cinematic-ai-travel-vlog-of-a-stylish-young-woman-exploring-a-vibrant-europea-0eaef30bc5e3)

**结构:**
1. 开场一句：时长、画幅、片种写成 cinematic travel vlog，以及这个旅行者是谁
1. 质感段写成参数表：胶片、颗粒、调色、景深、帧率、手持感
1. 一句话的一致性锁，管住发型、妆、服装和表情，覆盖每一场
1. 按时间码分场，每场带一个地点名：抵达、一场风光大景、一场活动、一场吃东西或者慢下来的戏
1. 台词写进它被说出的那一场里，一场一句短的
1. 收尾放在黄金时刻或者夜里，最后她看着镜头道别
1. 结尾：人声和口型要求，再排除上屏文字、logo 和水印

**常见坑:**
- 三十秒排八场，还场场都说话。巴厘岛那条八场里只有四场有台词。
- 只写去了哪里，运镜丢给模型。每一场都得给自己的镜头动作，写成 `Camera trails her from behind, then swings into a close-up` 这样。
- 混进廉价手机瑕疵词，比如 shaky phone video、low quality。这里的手持是架在胶片颗粒和浅景深上的，画质得往上走。
- 整条拍成一串没有人的风光空镜。每场给一个具体动作，巴厘岛那条是赤脚走过潮线、用纸吸管喝椰子水。

**可复制引导语:** 我要做一条电影感旅行漫游视频，【目的地是京都，时间是十一月红叶季】，【出镜的是一个背双肩包的女生，从清晨的巷子一路走到傍晚的河边】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## pet-animal

### English

#### Pets and animals as the lead

The animal is the lead and a phone is the only camera. Lock the count to exactly one, keep the animal behaving like an animal, and let the payoff come from it closing in on the lens.

**Use when:** Selfie and vlog clips where a cat, dog or wild animal hijacks the frame, plus photoreal wildlife comedy built on one real animal behaviour.

**Guidance:**

- Write the count as a hard number and make that one animal physically continuous. The dog mirror case says `Use exactly ONE small playful dog throughout the entire video` plus `No duplicate animal`; the kitten vlog case itemises `consistent fur pattern, eye color, size, whiskers, ears, paws`.
- Give the animal its own behaviour paragraph. The macaque case opens an ANIMAL BEHAVIOR block with `No talking, no human clothing, no human-like walking`, and rests the whole joke on the monkey copying the hiker's head tilt.

**Examples:** [#1](https://goodcase.ai/cases/zarairahh-seedance-ai-f89372941867) [#2](https://goodcase.ai/cases/seedance-she-thought-it-was-going-to-be-a-peaceful-rainy-day-selfie-f0bf765977dd) [#3](https://goodcase.ai/cases/seedance-pov-you-wanted-a-cute-mirror-selfie-but-your-dog-wanted-to-be-the-main-charac-3d3e83219d46) [#4](https://goodcase.ai/cases/synthesarah-seedance-ai-636eef3e35c4)

**Structure:**
1. Reference and subject block: lock the person with a reference image if anyone is on camera, and state that there is exactly one animal, the same one throughout
1. Format block: duration, vertical 9:16, handheld front-camera selfie, indoor daylight, no grading and no beauty filter
1. Camera block: arm drift, imperfect framing, autofocus hunting, no cuts, no zoom, no third-person operator
1. Body split by seconds, each block pushing the animal one step further: notices, reaches, steals, climbs, attacks the lens
1. The human reaction and a half-finished line written into the same beat
1. Audio block: a list of on-set sounds, no music, no subtitles, no watermark
1. Strict constraints to close: one person, one animal, no second animal, correct mirror physics, no camera operator

**Pitfalls:**
- Leaving the count open. A second animal or a duplicated reflection shows up mid-clip; the dog case pins it down with `Exactly one woman. Exactly one dog.` and `No duplicate reflection`.
- Letting the animal talk or walk like a person. The clip slides into cartoon territory; the macaque case bans it outright and puts the joke back on real animal behaviour.
- Writing full sentences for the human. The performer has to laugh and speak at once and the lip sync falls apart; cut the line to a broken half like `You little—`.
- Adding cinematic moves and colour grading out of habit. The phone-footage feel dies immediately; write no cinematic lighting, no color grading, no cuts, no zoom.

**Copy-ready lead-in:** I want a handheld selfie video where my pet steals the shot. [My pet is a chubby orange cat with a small notch in her right ear.] [While I film a selfie she climbs onto my shoulder and ends up pressing her nose against the lens.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 宠物动物当主角

动物是真正的主角，镜头就交给一台手机。数量锁死成一只，动物只做动物做的事，包袱留给它一步步逼近镜头。

**适用场景:** 猫狗或野生动物抢镜的自拍、vlog 片段，以及靠一个真实动物行为撑起来的写实喜剧。

**要点:**

- 数量写成一个硬数字，并把这一只写成物理连续。狗狗抢镜那条是 `Use exactly ONE small playful dog throughout the entire video`，外加 `No duplicate animal`；小猫 vlog 那条还逐项点名 `consistent fur pattern, eye color, size, whiskers, ears, paws`。
- 给动物单开一段行为规则。猕猴那条写了 ANIMAL BEHAVIOR 块，`No talking, no human clothing, no human-like walking`，笑点全押在猴子跟着徒步者歪头这件事上。

**示例:** [#1](https://goodcase.ai/cases/zarairahh-seedance-ai-f89372941867) [#2](https://goodcase.ai/cases/seedance-she-thought-it-was-going-to-be-a-peaceful-rainy-day-selfie-f0bf765977dd) [#3](https://goodcase.ai/cases/seedance-pov-you-wanted-a-cute-mirror-selfie-but-your-dog-wanted-to-be-the-main-charac-3d3e83219d46) [#4](https://goodcase.ai/cases/synthesarah-seedance-ai-636eef3e35c4)

**结构:**
1. 参考与主体段：有人出镜就用参考图锁住人，再写死只有一只动物，从头到尾是同一只
1. 格式段：时长、竖屏 9:16、手持前置自拍、室内自然光、不调色不加美颜
1. 相机段：手臂漂移、构图偏一点、自动对焦拉风箱、不剪、不变焦、没有第三方机位
1. 正文按秒切段，每段让动物往前递进一步：注意到、伸爪、抢走、爬肩、扑镜头
1. 人的反应和半句没说完的台词，写在同一拍里
1. 音频段：现场声清单，没有音乐、字幕、水印
1. 严格约束收尾：一个人一只动物、不许出现第二只、镜面物理正确、画面里没有摄影师

**常见坑:**
- 数量留着不写。片子中段会多出第二只动物或者多一个倒影，狗狗那条用 `Exactly one woman. Exactly one dog.` 和 `No duplicate reflection` 把它钉死。
- 让动物说话或者像人一样走路。片子会滑向动画，猕猴那条直接禁掉这些，把笑点压回真实的动物行为。
- 给人写完整长句台词。演员要边笑边念，口型必散，改成被笑打断的半句，像 `You little—` 这种断在一半的。
- 顺手加电影感运镜和调色。手机拍的质感立刻就没了，写上 no cinematic lighting、no color grading、no cuts、no zoom。

**可复制引导语:** 我要做一条宠物抢镜的手持自拍视频，【我的宠物是一只胖橘猫，右耳有个小缺口】，【它趁我拍自拍一路爬到肩膀上，最后把鼻子怼到镜头前】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

