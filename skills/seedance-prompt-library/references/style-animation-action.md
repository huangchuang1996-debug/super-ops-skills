# Seedance Style Library — Animation, action, process and music

Detail file for `style-library.md`: templates in full, English then 中文 — summary, use-when, guidance, example cases, structure, pitfalls, copy-ready lead-in.

## anime-style-lock

### English

#### Anime and stylized style lock

Specify the drawing style as measurable parameters, then attach an exclusion list of the neighbouring styles it must not fall into. Without the exclusion list, anime collapses into a generic 3D face.

**Use when:** Cel-look action, Ghibli-flavoured slice of life, 3D toon RPG battles, 2D hand-drawn cooking. Roughly a quarter of the corpus is stylized animation of some kind.

**Guidance:**

- Write the style as parameters: thin coloured contour lines, two to three steps of cel shading with translucent mid-shadow, multi-layer highlights in irises and hair, and distinct reflectance and roughness for cloth, leather, metal, gems, wet floor and glass.
- Always attach the exclusion list. The anime duel case rules out thick black outlines, flat single-layer cel shadow, low-budget TV-anime look, generic 3D pretty-girl face, smooth plastic CG, semi-photoreal, photoreal, low-density backgrounds and muddy colour.

**Examples:** [#1](https://goodcase.ai/cases/case-a9ab0266f96a) [#2](https://goodcase.ai/cases/case-a45446378e2a) [#3](https://goodcase.ai/cases/case-c32e6c3bb2c5) [#4](https://goodcase.ai/cases/case-ce63bf146d4e)

**Structure:**
1. Style lock block: line weight, number of cel shading steps, highlight layering, per-material reflectance
1. Exclusion list: the adjacent styles that must not appear
1. Character and palette lock: signature colours pulled from the reference, forbidden from swapping between characters
1. Stage and atmosphere: how the environment is re-tinted toward the character palette
1. Camera order and action

**Pitfalls:**
- Writing anime style without naming a school. The model averages across everything it knows and returns a generic face.
- Mixing 2D hand-drawn vocabulary with 3D toon-render vocabulary. They are two different word sets and blending them lands on semi-photoreal.
- Fast action degrading cel shadow into realistic lighting. Restate the shading spec inside the high-speed segments.
- Letting text, logos or UI appear in the scene. Anime backgrounds attract garbled signage unless it is banned outright.

**Copy-ready lead-in:** I want an animated clip whose art style stays locked. [Style: 1990s cel-shaded Japanese animation; I am sending you style references.] [Content: a girl on a broomstick gliding over a seaside town at dusk.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 动漫与风格化画风固定

把画风写成可测量参数，再附一份相邻画风的排除清单。没有排除清单，动漫会塌成通用 3D 脸。

**适用场景:** 赛璐珞动作戏、吉卜力味日常、3D 卡通 RPG 战斗、2D 手绘烹饪。案例库里大约四分之一是各类风格化动画。

**要点:**

- 画风写成参数：细而有色的轮廓线、二到三段赛璐珞阴影加透明感中间影、瞳孔与头发的多层高光、布革金属宝石湿地面玻璃各自不同的反射与粗糙度。
- 一定要附排除清单。动漫剑戟那条排除了粗黑轮廓、单层平涂阴影、低成本 TV 动画感、通用 3D 美少女脸、塑料 CG 感、半写实、写实、低密度背景和浑浊色彩。

**示例:** [#1](https://goodcase.ai/cases/case-a9ab0266f96a) [#2](https://goodcase.ai/cases/case-a45446378e2a) [#3](https://goodcase.ai/cases/case-c32e6c3bb2c5) [#4](https://goodcase.ai/cases/case-ce63bf146d4e)

**结构:**
1. 画风固定块：线条粗细、赛璐珞阴影段数、高光层次、逐材质反射差异
1. 排除清单：不许出现的相邻画风
1. 角色与配色锁：从参考图抽出的固有色，禁止在角色之间交换
1. 舞台与氛围：环境如何向角色配色靠拢
1. 摄影机顺序与动作

**常见坑:**
- 只写 anime style 不指名流派。模型会在它知道的一切之间取平均，还你一张通用脸。
- 把 2D 手绘词表和 3D 卡通渲染词表混着写。这是两套词，混出来是半写实。
- 快动作会让赛璐珞阴影退化成写实光影。要在高速段里重申一次上色规格。
- 让文字、logo、UI 出现在画面里。动漫背景特别容易长出乱码招牌，除非明确禁掉。

**可复制引导语:** 我要做一条画风固定的动画短片，【画风是：九十年代赛璐璐日式动画，我会发给你风格参考图】，【内容是：少女骑着扫帚掠过黄昏的海边小镇】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## stop-motion-cadence

### English

#### Stop motion and stepped cadence

Stop motion is a timing spec before it is a look. Pin the frame rate and the hold count, name the craft material, and ban the three things that silently smooth it away.

**Use when:** Claymation, paper-cut, moving-oil-painting, collage and tabletop object animation. 24 cases in the corpus sit in this family.

**Guidance:**

- Pin the cadence numerically: `True 12fps, ANIMATED ON TWOS: 12 distinct hand-painted drawings per second, each pose held two frames then snapping to the next, never gliding`.
- Name the material and exclude its neighbours in the same breath. The wolf-attack case writes a hand-painted 2D look, a moving oil painting, NOT clay, NOT puppets, NOT 3D.

**Examples:** [#1](https://goodcase.ai/cases/case-69e5879cc5a7) [#2](https://goodcase.ai/cases/case-b079faa80f0f) [#3](https://goodcase.ai/cases/case-0287a838e662) [#4](https://goodcase.ai/cases/case-50ba683413ff)

**Structure:**
1. Cadence declaration: frames per second, frames held per pose, snap not glide
1. Craft material, with adjacent materials explicitly excluded
1. Negative block: no smooth interpolation, no motion blur, no morphing
1. Camera and surface: locked overhead or locked stage, no hands, no extra objects
1. Segment-by-segment transformation of the subject

**Pitfalls:**
- Not separating environment motion from subject motion. Blizzard haze, smoke and water may drift smoothly while figures step on twos, but you have to say so or everything smooths out together.
- Asking for stop motion and a long moving camera shot at once. These are contradictory requirements and the camera move usually wins.
- Requesting clay and paper in the same prompt. Their light behaviour differs, and the model blends them into an ambiguous surface.
- Keeping normal-scale action at 12fps. Stepped animation drops readability on fast motion, so exaggerate the pose amplitude.

**Copy-ready lead-in:** I want a clip with a stop-motion feel. [Materials: felt and clay.] [Content: a little felt fox pitching a tent in the forest.] [The stepped, frame-by-frame cadence should be obvious.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 定格动画与步进节奏

定格首先是时间规格，其次才是质感。写死帧率和保持帧数，指名工艺材质，再禁掉那三样会悄悄把它抹平的东西。

**适用场景:** 黏土、剪纸、会动的油画、拼贴、台面物件动画。案例库里 24 条属于这一族。

**要点:**

- 节奏用数字写死：`True 12fps, ANIMATED ON TWOS: 12 distinct hand-painted drawings per second, each pose held two frames then snapping to the next, never gliding`。
- 指名材质的同时排除相邻材质。狼群袭击那条写的是手绘 2D 质感、会动的油画，NOT clay、NOT puppets、NOT 3D。

**示例:** [#1](https://goodcase.ai/cases/case-69e5879cc5a7) [#2](https://goodcase.ai/cases/case-b079faa80f0f) [#3](https://goodcase.ai/cases/case-0287a838e662) [#4](https://goodcase.ai/cases/case-50ba683413ff)

**结构:**
1. 节奏声明：每秒帧数、每个姿势保持几帧、跳变而不是滑动
1. 工艺材质，并显式排除相邻材质
1. 负向块：不插值、不运动模糊、不形变过渡
1. 机位与台面：锁死俯拍或锁死舞台，不出现手，不出现多余物件
1. 被摄物的逐段变形

**常见坑:**
- 没有把环境运动和主体运动分开。风雪、烟、水可以平滑漂移，人物和道具要步进，不写清楚就会一起被平滑掉。
- 同时要定格和长镜头运动。这是互斥需求，通常是运镜赢。
- 同一条里既要黏土又要纸片。两者的光影逻辑不同，模型会混成一种说不清的表面。
- 12fps 下还用常规动作幅度。步进动画在快动作上会丢可读性，姿势幅度要放大。

**可复制引导语:** 我要做一条定格动画质感的短片，【材质是：毛毡和黏土】，【内容是：一只毛毡小狐狸在森林里搭帐篷】，【要有明显的逐帧步进感】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## process-transformation-montage

### English

#### Process and transformation montage

Cooking steps, renovation timelapse, blueprint-to-house, miniature city assembly. The craft here is declaring what must not change, then ordering the change spatially.

**Use when:** Any clip whose subject is a process rather than a person: recipes, builds, assemblies, before-and-after reveals. 35 cases in the corpus.

**Guidance:**

- Spend a whole paragraph on invariants. The renovation case locks camera position, angle, focal length, perspective and composition, then separately locks room dimensions, walls, windows, doors, ceiling height and structural layout.
- Order the change spatially, not vaguely. Flooring spreads left to right, then walls and ceiling transform simultaneously, then furniture lands — this beats gradually transforms every time.

**Examples:** [#1](https://goodcase.ai/cases/case-429309e40d97) [#2](https://goodcase.ai/cases/case-778d0c927488) [#3](https://goodcase.ai/cases/case-8bdac964f9d4) [#4](https://goodcase.ai/cases/case-179a06586ce5)

**Structure:**
1. Invariants block: what stays fixed — camera, geometry, layout, scale
1. Initial state, described concretely
1. Ordered transformation segments, each with a spatial direction
1. Final state plus a short life-signs beat
1. Sound: assembly clicks, ambience, and whether dialogue exists at all

**Pitfalls:**
- Moving the camera during the transformation. Any camera motion competes with the change itself, and the audience loses the before-and-after anchor.
- Assembly montages drifting toward toy scale. The miniature case devotes a NEGATIVE block to excluding an island that is too small, a cramped harbour, cheap plastic feel and a town of only a few houses.
- Combining timelapse and slow motion in one segment. Pick one temporal treatment per beat.
- Running more than about six steps in one prompt. Beyond that, split into two generations and stitch.

**Copy-ready lead-in:** I want a process and transformation montage. [The process: dough going from kneading to a finished croissant out of the oven.] [Locked overhead camera, 12 seconds.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 流程与变换蒙太奇

烹饪步骤、改造延时、蓝图变房子、微缩城市组装。这类的手艺在于先声明什么不许变，再把变化按空间顺序排开。

**适用场景:** 主角是过程而不是人的片子：菜谱、建造、组装、前后对比。案例库里 35 条。

**要点:**

- 拿一整段写不变量。改造那条锁了机位、角度、焦段、透视、构图，再单独锁了房间尺寸、墙、窗、门、层高和结构布局。
- 变化按空间顺序排，不要含糊。地面从左到右铺开，然后墙和天花板同时变，然后家具落位——这比 gradually transforms 强得多。

**示例:** [#1](https://goodcase.ai/cases/case-429309e40d97) [#2](https://goodcase.ai/cases/case-778d0c927488) [#3](https://goodcase.ai/cases/case-8bdac964f9d4) [#4](https://goodcase.ai/cases/case-179a06586ce5)

**结构:**
1. 不变量块：什么固定不动——机位、几何、布局、尺度
1. 起始状态，写具体
1. 有序变换段，每段带一个空间方向
1. 终态，外加一小段生命感
1. 音效：组装声、环境音，以及到底有没有对白

**常见坑:**
- 变换过程中还运镜。任何机位运动都在跟变化本身抢注意力，观众也丢了前后对比的锚点。
- 组装蒙太奇越拍越小变成玩具感。微缩那条专门用一个 NEGATIVE 块排除了岛太小、港口局促、廉价塑料感和只有几栋房子的小镇。
- 一段里同时用延时和慢动作。每一拍只用一种时间处理。
- 一条 prompt 里排超过六个步骤。超了就拆成两次生成再拼。

**可复制引导语:** 我要做一条过程与变换的蒙太奇，【要展示的过程是：一块面团从揉面到出炉变成牛角包】，【机位固定俯拍，时长 12 秒】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## combat-choreography

### English

#### Combat choreography

Fights read as real when the prompt specifies biomechanics, contact points and an attack chain. Adjectives like epic produce two people swinging at air.

**Use when:** Martial arts, swordplay, street fights, superhero traversal and stunt sequences. 40 cases in the corpus, split fairly evenly between live-action and anime treatments.

**Guidance:**

- Name the discipline and its biomechanics. Authentic Taekwondo biomechanics, realistic anatomy, weight, gravity and momentum reads very differently from epic fight scene.
- Write attacks as chains: straight punch into hook into low kick, met with parry, slip under, check, then an immediate counter body kick. Add that both fighters stay aggressive with no passive waiting, idle stance, reset, teleportation or position jumps.

**Examples:** [#1](https://goodcase.ai/cases/just-sharon7-seedance-ai-8085c03efbb0) [#2](https://goodcase.ai/cases/yourplugai-seedance-ai-fb797edfc8e4) [#3](https://goodcase.ai/cases/case-f7e7c1862f38) [#4](https://goodcase.ai/cases/case-1a9a2c659866)

**Structure:**
1. Biomechanics and body spec: discipline, height and weight, muscle intention
1. Attack chain per beat: attack, defence, counter, reposition
1. Contact points and camera axis
1. Weapon lock: count, grip position, how blade, guard and hilt stay one object
1. Effects and gore ceiling, plus negatives

**Pitfalls:**
- Omitting contact points. Without them you get two people swinging near each other and never connecting.
- Over-cutting. Beyond about four segments in a 7 to 10 second fight, the action stops being legible.
- Leaving the gore level unstated. Safety filtering then softens the whole sequence; the cyber-blade case substitutes black digital particles and glitch fragments and writes No blood.
- Crossing the axis. Left-right relationships flip and the fight becomes incoherent; add an explicit do-not-cross-the-axis line.

**Copy-ready lead-in:** I want a fight scene. [The two fighters: a swordsman in white and a blade-wielder in a bamboo hat.] [Location: a bamboo forest in falling snow.] [Style: wuxia, clean and sharp movement, a camera that keeps up.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 打斗编排

打斗要成立，靠的是生物力学、接触点和连招链。写 epic fight 只会得到两个人互相挥空。

**适用场景:** 武术、剑戟、街头格斗、超能力位移和特技段落。案例库里 40 条，真人和动漫处理大致对半。

**要点:**

- 指名流派和它的生物力学。authentic Taekwondo biomechanics、真实解剖、重量、重力、动量，读起来跟 epic fight scene 完全是两回事。
- 招式写成链：直拳接勾拳接低扫，对方格挡、滑步下潜、封挡，随即反击体踢。再补一句双方持续进攻，不待机、不摆架子、不重置、不瞬移、不跳位。

**示例:** [#1](https://goodcase.ai/cases/just-sharon7-seedance-ai-8085c03efbb0) [#2](https://goodcase.ai/cases/yourplugai-seedance-ai-fb797edfc8e4) [#3](https://goodcase.ai/cases/case-f7e7c1862f38) [#4](https://goodcase.ai/cases/case-1a9a2c659866)

**结构:**
1. 生物力学与身体规格：流派、身高体重、肌肉意图
1. 逐拍连招链：进攻、格挡、反击、重新占位
1. 接触点与镜头轴线
1. 武器锁：数量、握持位置、刀身与鍔柄如何保持一体
1. 特效与血腥尺度，以及负向

**常见坑:**
- 不写接触点。结果是两个人在彼此附近挥舞，永远打不到。
- 切太碎。7 到 10 秒的打斗超过四段左右，动作就读不出来了。
- 不声明血腥尺度。安全过滤会把整段削软；赛博之刃那条用黑色数字粒子和故障碎片替代，并写 No blood。
- 越轴。左右关系会翻转，打斗就散了，要补一句不许越轴。

**可复制引导语:** 我要做一段打斗戏，【对打双方是：白衣剑客和戴斗笠的刀客】，【场地是：下着雪的竹林】，【想要的风格：武侠，动作干净利落，镜头跟得上】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## music-beat-sync-mv

### English

#### Beat-synced music video

Derive beat anchors from BPM, pin every cut, hair flip and formation change to a real downbeat, and constrain the backup dancers so they never steal the visual centre.

**Use when:** K-pop MVs, dance covers, beat-cut fitness edits and club performance clips. Use the audio-anchored variant only on Seedance 2.5, which accepts an audio track as an input modality.

**Guidance:**

- Compute the beat interval before writing shots. The Y2K MV states roughly 128 BPM with about 0.469s per beat, then lists nine named anchors — first downbeat at 2.78s, first scene change at 6.06s, energy drop at 14.02s, chorus at 21.07s, music cut-out at 24.82s — and pins every cut, hair flip, turn and formation change to them.
- Constrain backup dancers by count and by permission: two to six allowed, no facial close-ups, no lip sync, never occluding the lead, never becoming a second visual centre.

**Examples:** [#1](https://goodcase.ai/cases/seedance-25-kpop-mv-zero-to-pop) [#2](https://goodcase.ai/cases/seedance-25-kpop-mv-dual-idol) [#3](https://goodcase.ai/cases/seedance-2-5-k-pop-87e2d00e2fe8) [#4](https://goodcase.ai/cases/vibrant-k-pop-stage-performance)

**Structure:**
1. Audio source declaration: which track, and a ban on regenerating, retiming or fading it
1. BPM and a list of named beat anchors with their timestamps
1. Per-segment choreography and formation
1. Wardrobe and identity lock, plus dancer-count limits
1. Typography rules, if captions are on screen
1. A hard stop on a physical action

**Pitfalls:**
- Not declaring an audio source. The model invents background music and the lip sync drifts with it.
- Dressing backup dancers too close to the lead. Make the lead's colours the most saturated and keep her nearest the camera.
- Identity drift concentrating in the high-energy dance segments. Restate the same-face requirement inside those segments specifically.
- Asking for complex choreography and complex camera movement in the same beat. Give one of them the beat and let the other hold steady.

**Copy-ready lead-in:** I want a beat-synced music video. [Genre: K-pop dance track, around 120 BPM.] [The artist: a female soloist with short silver hair in a futuristic stage outfit.] I will send you the audio or lyrics as well. Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 音乐卡点 MV

从 BPM 推出节拍锚点，把每一次剪辑、甩发和队形变化钉在真实重拍上，再把伴舞约束住，别让他们抢走视觉中心。

**适用场景:** K-pop MV、翻跳、卡点健身剪辑、俱乐部演出片段。带音频锚点的写法只在 Seedance 2.5 上用，它接受音轨作为输入模态。

**要点:**

- 先算节拍间隔再写镜头。Y2K 那条写约 128 BPM、每拍约 0.469 秒，然后列了九个命名锚点——2.78 秒第一个强重拍、6.06 秒第一次换景、14.02 秒能量下降、21.07 秒高潮副歌、24.82 秒音乐抽空——并把每次剪辑、甩发、转身和队形变化都钉上去。
- 伴舞按人数和权限双重约束：允许二到六名，不给面部特写、不对口型、不遮挡主角、不成为第二视觉中心。

**示例:** [#1](https://goodcase.ai/cases/seedance-25-kpop-mv-zero-to-pop) [#2](https://goodcase.ai/cases/seedance-25-kpop-mv-dual-idol) [#3](https://goodcase.ai/cases/seedance-2-5-k-pop-87e2d00e2fe8) [#4](https://goodcase.ai/cases/vibrant-k-pop-stage-performance)

**结构:**
1. 音源声明：用哪条音轨，以及禁止重新生成、变速和自动淡出
1. BPM 与一份带时间戳的命名节拍锚点清单
1. 逐段编舞与队形
1. 服装与身份锁，外加伴舞人数上限
1. 字幕排版规则，如果有字上屏
1. 用一个物理动作硬收

**常见坑:**
- 不声明音源。模型会自己编一段背景音乐，口型也跟着乱。
- 伴舞穿得跟主角太像。主角的颜色要最饱和，位置离镜头最近。
- 身份漂移集中在高能量舞蹈段。要专门在那些段里重申同一张脸。
- 同一拍里既要复杂编舞又要复杂运镜。一拍给一样，另一样保持稳定。

**可复制引导语:** 我要做一条卡点音乐 MV，【曲风是：K-pop 舞曲，节奏大约每分钟 120 拍】，【艺人形象是：银色短发的女 solo 歌手，未来感舞台服】，音频或歌词我会一起发给你。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## time-freeze-rewind

### English

#### Time freeze and rewind set piece

A five-beat skeleton — normal, collision, freeze at the peak, orbit, precise rewind — with exactly one character exempt from the freeze. The corpus contains the same author reusing this skeleton with a different physical material, which is direct evidence that it transfers.

**Use when:** Short high-engagement set pieces built on a physics spectacle rather than a plot. The diner version is the single highest-engagement case in the whole corpus.

**Guidance:**

- Keep the five beats and swap the physical material. The corpus has coffee-and-crockery and a flying wig running the identical skeleton, which is what makes it a template rather than a one-off.
- Name the exempt character and give them an attitude — calm, slightly amused, almost bored. That attitude is the narrative spine of the whole effect.

**Examples:** [#1](https://goodcase.ai/cases/seedance-25-diner-frozen-time-rewind) [#2](https://goodcase.ai/cases/youmind-rollercoaster-wig-time-freeze) [#3](https://goodcase.ai/cases/90s-diner-time-freeze-effect)

**Structure:**
1. Period and texture line: era, practicals, grain, handheld energy
1. Beat 1 normal: the exempt character established as calm and slightly bored
1. Beat 2 collision: the accident detonates, everything launches
1. Beat 3 freeze: time locks at the peak, every face frozen, one character still moving
1. Beat 4 orbit: a slow full circle through the frozen scene, cataloguing suspended detail
1. Beat 5 rewind and dissolve: everything reverses to exact starting positions, closed by a small casual gesture

**Pitfalls:**
- Describing the freeze as slow motion. That yields slow motion, not a stop; write time locks completely.
- Giving the orbit too little time. The diner version spends nine seconds on one full circle, which is what makes the suspended detail legible.
- Choosing heavy or shattering debris as the frozen material. Liquids and light objects hold up far better in a frozen frame than fragments do.
- Freezing the exempt character by accident. Restate in every frozen beat that this one person keeps moving.

**Copy-ready lead-in:** I want a time-freeze or rewind set piece. [Scene: a 1990s American diner, a waitress has just spilled her coffee.] [The effect I want: everything freezes, the camera circles the room, then the whole scene rewinds to where it started.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 时间冻结与倒放奇观

五拍骨架——日常、碰撞、峰值锁死、环绕、精确倒放——只留一个人不受冻结影响。案例库里同一作者换了物理材质把这套骨架重跑一遍，这就是它可迁移的直接证据。

**适用场景:** 靠物理奇观而不是剧情撑起来的高互动短片。餐厅那版是整个案例库里互动最高的一条。

**要点:**

- 保留五拍，换掉物理材质。案例库里有咖啡和餐具版、有假发飞起版，跑的是同一套骨架，这才让它成为模板而不是一次性作品。
- 指名那个豁免角色并给他一个态度——从容、略带笑意、几乎有点无聊。这个态度是整套效果的叙事支点。

**示例:** [#1](https://goodcase.ai/cases/seedance-25-diner-frozen-time-rewind) [#2](https://goodcase.ai/cases/youmind-rollercoaster-wig-time-freeze) [#3](https://goodcase.ai/cases/90s-diner-time-freeze-effect)

**结构:**
1. 年代与质感行：时代、现场灯、颗粒、手持能量
1. 第一拍常态：把那个豁免角色立成从容、略带无聊
1. 第二拍碰撞：事故炸开，所有东西被抛起
1. 第三拍冻结：时间在峰值锁死，所有人的脸定住，只有一个人还在动
1. 第四拍环绕：慢慢绕冻结场景一整圈，把悬浮细节逐一点名
1. 第五拍倒放与消解：一切精确倒回起始位置，用一个轻的随手动作收尾

**常见坑:**
- 把冻结写成慢动作。那会得到慢动作而不是静止，要写 time locks completely。
- 环绕给的时间太短。餐厅那版用九秒走完一整圈，悬浮细节才看得清。
- 拿重物或会碎裂的东西当冻结材质。液体和轻物件在冻结帧里比碎片扛得住得多。
- 顺手把豁免角色也冻住了。每一个冻结拍里都要重申这个人还在动。

**可复制引导语:** 我要做一段时间冻结或倒放的奇观镜头，【场景是：九十年代的美式餐厅，服务员手里的咖啡刚泼出去】，【我想要的效果是：全场定住，镜头绕场一圈，再整体倒放回原位】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## 3d-cartoon

### English

#### 3D cartoon character short

One small anthropomorphic character carries the whole film. Spell out its looks part by part, write the style as render settings you can measure, and cut the timeline so each block holds a single action goal.

**Use when:** Pixar-flavoured animated shorts with a cute lead: animal chefs, baby dragons, clay-textured characters that still move smoothly.

**Guidance:**

- Write the character as a parts list, then add one line that freezes it. The frog chef spells out skin, eyes, mouth, cheeks, webbed feet and chef jacket, then follows with `Keep the exact same frog appearance, outfit, proportions`; the otter adventure uses `Maintain the exact same character design, proportions, fur pattern`.
- Turn the style word into render settings. The sofa bunny case asks for soft realistic fluffy fur, cinematic depth of field and creamy bokeh, then adds `premium Pixar-like quality without copying any specific existing character`.

**Examples:** [#1](https://goodcase.ai/cases/ayzalnooor24521-seedance-ai-4a336f514777) [#2](https://goodcase.ai/cases/caden-flux-seedance-ai-473fedbbc75f) [#3](https://goodcase.ai/cases/seedance-made-with-seedance-2-5-71bc731fe900) [#4](https://goodcase.ai/cases/seedance-made-with-seedance-2-5-e2f2af930d0e)

**Structure:**
1. Opening line that fixes the format: duration, 3D animated short, aspect ratio, overall tone
1. Character paragraph: looks part by part, outfit, personality, then one line that holds it steady
1. Body split by seconds or by SCENE, one location and one action goal per block
1. Inside each block, micro-actions and expression changes that carry the emotion
1. Visual and render paragraph: fur, depth of field, lighting, materials, bokeh
1. Camera and mood paragraph: push-in, tracking, close-up, plus a line of mood words
1. Exclusion list to close: appearance changes, face distortion, extra characters, flickering, text and watermark

**Pitfalls:**
- Dropping the word Pixar and stopping there. The model hands back generic CG; follow the bunny case and list fur, depth of field, lighting and bokeh one by one.
- Locking the character only once at the top. The look drifts by the middle of the film, so re-name the identifying item at the start of every scene, like the blue scarf or the oversized chef hat.
- Packing more scenes than the duration holds. The otter short puts nine scenes into 40 seconds, under five seconds each, so the actions only skim past. Cut scenes first and keep one action goal per block.
- Asking for fine hand work with no guard. Moves like the frog chef placing a herb with tweezers are where extra fingers appear; put `deformed hands` in the exclusion list or switch to a whole-paw grab.

**Copy-ready lead-in:** I want a 3D cartoon animated short. [The lead is a small hedgehog in a red scarf, round eyes, waddling when it walks.] [The story: on a rainy night it guides a lost firefly back home.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 3D 卡通角色短片

一个拟人小角色撑起整条片子。外形逐项写死并全程复述，画风写成能测量的渲染项，时间轴切成一段一个动作目标。

**适用场景:** 皮克斯味的动画短片，主角是个可爱角色：动物厨师、幼龙、黏土质感但运动平滑的小家伙。

**要点:**

- 角色写成零件清单，再补一句把它冻住。青蛙大厨那条把皮肤、眼睛、嘴、脸颊、蹼足、厨师服逐项写出来，然后跟一句 `Keep the exact same frog appearance, outfit, proportions`；水獭冒险那条用的是 `Maintain the exact same character design, proportions, fur pattern`。
- 把风格词换成渲染项。沙发萌兔那条要的是柔软真实的绒毛、电影景深、奶油焦外，再补一句 `premium Pixar-like quality without copying any specific existing character`。

**示例:** [#1](https://goodcase.ai/cases/ayzalnooor24521-seedance-ai-4a336f514777) [#2](https://goodcase.ai/cases/caden-flux-seedance-ai-473fedbbc75f) [#3](https://goodcase.ai/cases/seedance-made-with-seedance-2-5-71bc731fe900) [#4](https://goodcase.ai/cases/seedance-made-with-seedance-2-5-e2f2af930d0e)

**结构:**
1. 开篇一句定片型：时长、3D 动画短片、画幅、整体调性
1. 角色段：外形逐项、服装、性格，末尾加一句保持不变
1. 正文按秒或按 SCENE 切段，每段一个地点加一个动作目标
1. 段内写微动作和表情变化，让情绪靠动作出来
1. 视觉与渲染段：毛发、景深、光线、材质、焦外
1. 镜头与情绪段：推镜、跟拍、特写，再加一行 mood 词
1. 排除清单收尾：外形变化、脸崩、多余角色、闪烁、文字水印

**常见坑:**
- 只丢一个皮克斯风就收尾。模型还给你的是通用 CG，照萌兔那条把绒毛、景深、光线和焦外一项项写出来。
- 角色只在开头锁一次。片子走到中段外形就开始漂，每个场景开头重提识别物，比如蓝围巾、过大的厨师帽。
- 场景数量超过时长能装的。水獭那条 40 秒塞了 9 个场景，每段不到五秒，动作只能一滑而过。先砍场景，一段留一个动作目标。
- 让角色做精细手部操作又不设防。青蛙大厨用镊子摆香草这种动作最容易长出多余手指，把 `deformed hands` 写进排除清单，或者改成整只爪子抓。

**可复制引导语:** 我要做一条 3D 卡通动画短片，【主角是一只戴红围巾的小刺猬，圆眼睛，走路一摇一摆】，【故事是它在雨夜给一只迷路的萤火虫带路回家】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## sports-extreme

### English

#### Sports and extreme stunts

The clip lives or dies on the action loop. Write every link from run-up to landing in order, name the physics you want by part, and spend the negative list on flying, hovering and teleporting.

**Use when:** Snowboarding, mountain biking, parkour, street basketball, water game shows and phone-shot stunt clips where a body has to obey gravity and contact.

**Guidance:**

- Write the stunt as one ordered chain of contact and reaction. The rooftop bungee case runs a STUNT ENGINE line from `屋顶助跑 → 飞越护墙 → 高空下落 → 命中圆形弹性面中心` on to the landing, and demands the four phases `接触—下陷—压缩—回弹` all be visible.
- Name the physics part by part. The mountain-bike final asks for `suspension compression, braking, cornering, jump physics, dirt displacement`, so the bike behaves instead of gliding.

**Examples:** [#1](https://goodcase.ai/cases/seedance-269d1fc95820) [#2](https://goodcase.ai/cases/ayzalnooor24521-seedance-ai-db77eb406bfb) [#3](https://goodcase.ai/cases/nawalsehar-seedance-ai-9cff7acb6229) [#4](https://goodcase.ai/cases/johnagi168-seedance-ai-792fb30bed36)

**Structure:**
1. Header parameters: duration, aspect ratio, reference image, on-location audio, and the overall look stated as phone-shot action footage
1. Global continuity: the site, the apparatus, the main subject and the bystanders, each in its own short block
1. Camera continuity: who holds the camera and how it travels, with cuts and viewpoint jumps ruled out
1. The action loop: every link from run-up to landing named once, in order, as one chain
1. Beats by timecode, each carrying the body detail plus the camera move that goes with it
1. Constraint block: the environment stays put, the force has a named source, and the move must not read as flight
1. Negative list: look drift, camera teleports, broken physics, injury, subtitles and watermarks

**Pitfalls:**
- Writing only the outcome and skipping the contact. The body rebounds or launches before it touches anything; give contact, compression and release their own time slots.
- Stacking extra angles inside a one-take. Write `不切镜、不瞬移、不更换视角` and describe the camera as the operator moving on foot with the athlete.
- Landing light and upright. Ask for knees and hips folding deep to absorb the impact, and put `落地无重量，站直落地` in the negative list.
- Over-specifying spin direction and rotation count. Limbs twist and the body clips; the bungee case writes `不要锁定具体翻转方向` and asks for continuous natural rotation instead.

**Copy-ready lead-in:** I want an extreme-sports clip. [The sport is skateboarding, in a concrete bowl under a city overpass at dusk.] [I am sending my own photo as the rider; keep the face and outfit locked throughout.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 体育与极限运动

这类片子全押在动作闭环上。从助跑到落地，每个环节按顺序写出来，要哪几项物理就点名哪几项，负面清单专门用来打掉飞行、悬浮和瞬移。

**适用场景:** 单板滑雪、山地骑行、跑酷、街头篮球、水上闯关，以及手机实拍风格的特技片段，身体必须服从重力和接触。

**要点:**

- 把特技写成一条有顺序的接触与反应链条。屋顶蹦极那条的 STUNT ENGINE 段从 `屋顶助跑 → 飞越护墙 → 高空下落 → 命中圆形弹性面中心` 一路排到落地，还要求 `接触—下陷—压缩—回弹` 四个阶段都看得见。
- 物理逐项点名。山地车决赛那条要的是 `suspension compression, braking, cornering, jump physics, dirt displacement`，车才会像车，而不是在地面上滑行。

**示例:** [#1](https://goodcase.ai/cases/seedance-269d1fc95820) [#2](https://goodcase.ai/cases/ayzalnooor24521-seedance-ai-db77eb406bfb) [#3](https://goodcase.ai/cases/nawalsehar-seedance-ai-9cff7acb6229) [#4](https://goodcase.ai/cases/johnagi168-seedance-ai-792fb30bed36)

**结构:**
1. 开头参数：时长、画幅、参考图、现场声，整体质感写成极限运动手机实拍
1. 全局连续性：场地、器械、主角、旁观者，各占一小段
1. 相机连续性：谁在拿着拍、镜头怎么走，写明不切镜、不换视角
1. 动作闭环：从助跑到落地，每个环节按顺序点名一次，连成一条链
1. 按时间码切拍，每拍写身体细节，再配上这一拍的相机动作
1. 约束段：环境位置不漂移，力从哪来说清楚，不能表现成飞行
1. 负面清单：造型漂移、机位瞬移、物理失效、受伤流血、字幕水印

**常见坑:**
- 只写结果，跳过接触。身体会在碰到东西之前就弹起来或者飞出去，接触、压缩、回弹各给一个时间段。
- 在一镜到底里塞额外机位。写上 `不切镜、不瞬移、不更换视角`，相机动作按摄影者跟着运动员跑来描述。
- 落地轻飘，站直了就站住。要求屈膝屈髋深度下沉吸收冲击，再把 `落地无重量，站直落地` 放进负面清单。
- 翻转方向和圈数写得太死。四肢会扭曲穿模，蹦极那条写的是 `不要锁定具体翻转方向`，要的是自然连续的旋转。

**可复制引导语:** 我要做一条极限运动短片，【项目是滑板，场地是傍晚城市高架桥下的水泥碗池】，【我提供自己的照片当主角，全程锁脸和造型】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

