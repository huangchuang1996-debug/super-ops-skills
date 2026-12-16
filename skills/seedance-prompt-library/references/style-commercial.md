# Seedance Style Library — Commercial — product, fashion, food, vehicles

Detail file for `style-library.md`: templates in full, English then 中文 — summary, use-when, guidance, example cases, structure, pitfalls, copy-ready lead-in.

## product-commercial-shotlist

### English

#### Cinematic product commercial shot list

A polished 8 to 20 second ad: a stated commercial aesthetic up front, a numbered or timed shot breakdown in the middle, a hero frame at the end, and a keyword tail.

**Use when:** Beauty, beverage, jewellery, automotive and fragrance spots where the look has to read as paid production rather than as a creator video.

**Guidance:**

- Open with the ad-aesthetic vocabulary before any shot: premium beauty-commercial aesthetics, luxury advertising aesthetic, anamorphic lens, volumetric lighting. This sets the light logic for every shot that follows.
- Name the object of every macro and slow-motion beat: foam texture, liquid ribbons, diamond dispersion, metallic reflections across the packaging. Unnamed macro produces a generic blurred close-up.

**Examples:** [#1](https://goodcase.ai/cases/luxury-skincare-commercial) [#2](https://goodcase.ai/cases/case-e53b614b0f42) [#3](https://goodcase.ai/cases/crimson-cola-99e9ec88e937) [#4](https://goodcase.ai/cases/case-7aea1313f63b)

**Structure:**
1. Opening paragraph: category, duration, aspect ratio, commercial aesthetic vocabulary, colour grading, depth of field
1. Hero product description: material, silhouette, finish, how light behaves on it
1. Shot Breakdown: either `0-2s:` timed rows or `Shot 1:` numbered rows, never both
1. Text and slogan lines, each with its own time window
1. Style Keywords tail as a single trailing block

**Pitfalls:**
- Expecting the model to render a logo or slogan cleanly. Reserve a clean end frame and composite the type afterwards.
- Mixing high-end commercial light with phone-UGC texture. Pick one; blending them yields a plastic look.
- Stacking multiple physics effects in one beat. Liquid, smoke and powder each need their own shot.
- Packing eight shots into eight seconds. Under about one second per shot the model stops resolving individual actions.

**Copy-ready lead-in:** I want a cinematic product commercial. [My product is a pair of matte black wireless earbuds; I am sending you the product photos.] [The tone I want: cool, technical, slow-paced.] [10 seconds, horizontal 16:9.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 电影级产品广告分镜

8 到 20 秒的精修广告：开头写死广告美学，中间是编号或计时的分镜拆解，结尾一个英雄镜头，最后甩一段关键词。

**适用场景:** 美妆、饮品、珠宝、汽车、香水这类要读成投放级制作、不能读成创作者视频的广告。

**要点:**

- 分镜之前先写广告美学词：premium beauty-commercial aesthetics、luxury advertising aesthetic、变形宽银幕镜头、体积光。它决定后面每个镜头的光线逻辑。
- 每个微距和慢动作都指名拍什么：泡沫质地、液体飘带、钻石色散、金属反光扫过包装。不指名的微距只会给一个通用虚化特写。

**示例:** [#1](https://goodcase.ai/cases/luxury-skincare-commercial) [#2](https://goodcase.ai/cases/case-e53b614b0f42) [#3](https://goodcase.ai/cases/crimson-cola-99e9ec88e937) [#4](https://goodcase.ai/cases/case-7aea1313f63b)

**结构:**
1. 开头段：品类、时长、画幅、广告美学词、调色、景深
1. 英雄产品描述：材质、轮廓、表面处理、光在上面怎么走
1. Shot Breakdown：要么用 `0-2s:` 计时行，要么用 `Shot 1:` 编号行，不要混用
1. 文字与 slogan 行，各自带出现时段
1. Style Keywords 收尾，堆成一个尾块

**常见坑:**
- 指望模型把 logo 或 slogan 渲染干净。留一个干净的收尾帧，字后期合成。
- 把高端广告光和手机 UGC 质感混着写。二选一，混着写会得到塑料感。
- 一拍里堆多种物理效果。液体、烟雾、粉末各占一个镜头。
- 八秒塞八个镜头。单镜低于一秒左右，模型就解析不出单独动作了。

**可复制引导语:** 我要做一条电影质感的产品广告，【我的产品是一款哑光黑的无线耳机，产品图片我提供给你】，【想要的调性是：冷峻、科技感、慢节奏】，【时长 10 秒，横屏 16:9】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## fashion-lookbook

### English

#### Fashion lookbook and portrait film

One person, one look, a handful of places. A head-to-toe appearance lock carries the whole clip, and each scene gets one location, one gesture and one kind of light.

**Use when:** Fashion campaigns, street-style lookbooks, outfit-change reels, and portrait or beauty pieces where the payload is how someone looks moving through a few settings.

**Guidance:**

- Write the outfit head to toe in the opening paragraph, then say it travels. The Paris campaign runs all the way to `black pointed-toe heels, babypink smooth leather hobo shoulder bag` and closes with `hanging naturally on arm throughout all scenes`.
- Give each scene one shot size, one place and one gesture. The Paris case heads a block with `Scene 5 · 3 sec Medium close-up`, and the only action in it is `slowly pushes sunglasses up with one finger`.

**Examples:** [#1](https://goodcase.ai/cases/youmind-paris-fashion-campaign-streetwear) [#2](https://goodcase.ai/cases/aiwithnatalia-seedance-ai-12c56e79550f) [#3](https://goodcase.ai/cases/noorlewisx-seedance-ai-4b6f8c8c977a) [#4](https://goodcase.ai/cases/seedance-a-graceful-young-korean-woman-with-soft-short-wavy-brown-hair-delicate-feature-11d70672ecb9)

**Structure:**
1. Header parameters: aspect ratio, exact duration, the genre stated as fashion campaign, Vogue editorial or cinematic portrait, and the cutting pace
1. Person and look lock: face, hair, makeup, jewellery, then every garment, shoe and bag named, with a line saying it is identical in every scene
1. Hero item lock: material, colour, hardware, and how it is carried
1. Scene chain: each block marked with seconds or a scene number, carrying shot size, place, one action and the light
1. On-screen type, when wanted, as its own short line under the scene it belongs to
1. Closing hero beat: everything slows, the camera orbits or pushes onto the item, and the last move tilts up to the face
1. Visual direction and exclusions: lens, film tone, grain, and no plastic skin, stiff poses or watermarks

**Pitfalls:**
- Describing the outfit once in loose terms. Clothes drift between scenes; name every piece and add that it stays identical scene to scene.
- Packing three actions into a three-second block. One gesture per scene — the Paris case gives each three-second scene a single move.
- Handing the model a paragraph of on-screen copy. The Tokyo film only ever puts one or two short lines up, like `TOKYO` or `MADE TO BE SEEN`; longer type renders garbled, so add it in post.
- Running slow motion and transition effects the whole way. The Tokyo film pins its montage to `hard cuts synchronized to the beat` and saves the slowdown for the hero shot.

**Copy-ready lead-in:** I want a fashion lookbook clip. [The model is an Asian woman with short hair, walking through a plane-tree neighbourhood in Shanghai in autumn.] [The hero pieces are an oatmeal trench coat and a brown leather tote.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 时尚 lookbook 与人像写真片

一个人、一身造型、几个地点。一段从头写到脚的外观锁撑起整条片子，每个场景只给一个地点、一个动作、一种光。

**适用场景:** 时尚广告大片、街拍 lookbook、换装短片，以及人像和美妆类写真片，有效载荷就是一个人在几个场景里的样子。

**要点:**

- 开头一段把造型从头写到脚，再写明它全程跟着走。巴黎街拍那条一路列到 `black pointed-toe heels, babypink smooth leather hobo shoulder bag`，末尾补一句 `hanging naturally on arm throughout all scenes`。
- 每个场景只给一个景别、一个地点、一个动作。巴黎那条的小标题是 `Scene 5 · 3 sec Medium close-up`，这一段里唯一的动作是 `slowly pushes sunglasses up with one finger`。

**示例:** [#1](https://goodcase.ai/cases/youmind-paris-fashion-campaign-streetwear) [#2](https://goodcase.ai/cases/aiwithnatalia-seedance-ai-12c56e79550f) [#3](https://goodcase.ai/cases/noorlewisx-seedance-ai-4b6f8c8c977a) [#4](https://goodcase.ai/cases/seedance-a-graceful-young-korean-woman-with-soft-short-wavy-brown-hair-delicate-feature-11d70672ecb9)

**结构:**
1. 开头参数：画幅、准确时长、片种写成时尚广告大片、Vogue editorial 或电影感写真，再交代剪辑节奏
1. 人物与造型锁：脸、发型、妆、首饰，然后每一件衣服鞋包点名，补一句每个场景都一样
1. 主推单品锁：材质、颜色、五金、怎么拿在身上
1. 场景链：每段标出秒数或场景号，写景别、地点、一个动作和光线
1. 要上屏文字的，就在对应场景下面单起一行短句
1. 收尾英雄镜头：整体慢下来，镜头绕一圈或推到单品上，最后上摇到脸
1. 视觉方向与排除清单：镜头、胶片色调、颗粒，排掉塑料皮肤、僵硬姿势和水印

**常见坑:**
- 造型只用一句好看的衣服带过。场景一换衣服就变，每件单品都点名，并补一句每个场景都一样。
- 三秒的一段里塞三个动作。一个场景一个动作，巴黎那条每格三秒只做一件事。
- 把整段文案交给模型上屏。东京那条上屏的只有 `TOKYO`、`MADE TO BE SEEN` 这种一两行短句，长段文字排出来会糊，留到后期加。
- 全程慢动作加转场特效。东京那条的快剪段写死 `hard cuts synchronized to the beat`，慢只留给最后的英雄镜头。

**可复制引导语:** 我要做一条时尚 lookbook 短片，【模特是一个短发的亚洲女生，走在秋天的上海梧桐街区】，【主推单品是一件燕麦色长风衣配棕色皮质托特包】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## food-asmr

### English

#### Food close-ups and eating ASMR

Cooking close-ups, mukbang and eating vlogs. They work when every beat shows one visible change in the food and one matching sound, and the dish stays the same dish from first frame to last.

**Use when:** Step-by-step cooking clips, glossy food ads with juice and steam, and handheld eating vlogs or spicy challenges where a person reacts to the food.

**Guidance:**

- Cut the cooking into short named steps with timecodes. The katsudon case runs twelve segments of about two to three seconds each, titled `Prepare Pork`, `Bread the Pork`, `Fry`, `Slice` and so on, each with one action.
- Write the food's physical state, not just its name. The katsudon egg is set at the edges while the center `remains glossy, slightly runny, and trembling`, and the cut crust `cracks naturally, revealing juicy white pork`; the shengjianbao case has broth falling `in long glossy strands` and bottoms crisping into `golden lace-like crusts`.

**Examples:** [#1](https://goodcase.ai/cases/seedance-create-a-30-second-fast-paced-cinematic-japanese-anime-cooking-video-showing-th-236ad940a8f1) [#2](https://goodcase.ai/cases/just-sharon7-seedance-ai-0a85559bbf5e) [#3](https://goodcase.ai/cases/oggii-0-seedance-ai-5ed8176ffb89) [#4](https://goodcase.ai/cases/seedance-create-a-hyper-realistic-cinematic-15-second-food-video-in-the-exact-glossy-ult-6f3f25cbf4e6)

**Structure:**
1. Opening line: duration, look (anime film, glossy commercial or handheld vlog) and the exact dish
1. Style and light paragraph: macro close-ups, shallow depth of field, steam, warm light; for vlogs, the camera device and its flaws
1. If a person is in it: identity lock, outfit and the room or street
1. Timeline by step, raw ingredient to finished dish, one action and one texture change per segment
1. Hero ending: the finished dish alone, slow push-in or arc, steam rising
1. Audio: music style and tempo, then the cooking or eating sounds listed in the order they happen
1. Negative tail: no text, UI or logos, this dish only, food and hands and utensils consistent

**Pitfalls:**
- Hands and utensils warp in close-up, chopsticks multiply or the knife bends. Give each beat one utensil, keep the macro on the food, and add a line that hands and utensils stay consistent.
- The dish drifts halfway through, ingredients swap or a new dish appears. Name the dish, list its ingredients, and exclude unrelated food the way the katsudon case does.
- Too many shots squeezed into one paragraph. The shengjianbao case packs six shots into 15 seconds with no timecodes and jumps from eating back to cooking, so the model picks its own order; give each step at least two seconds and a timecode.
- Talking with a full mouth breaks the lip sync and the chewing. Let her bite, chew and swallow first, then say the line, the way the oden vlog spaces each bite and sentence.

**Copy-ready lead-in:** I want a short food close-up video. [The dish is a bowl of tomato beef brisket noodles, filmed from slicing the tomatoes to serving.] [End on a steaming close-up of the finished bowl, with the sound of it bubbling on the stove.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 美食特写与吃播 ASMR

烹饪特写、吃播和吃东西的 vlog。成立靠的是每一拍都让食物发生一个看得见的变化，再配上对应的一个声音，而且这道菜从头到尾都是同一道菜。

**适用场景:** 一步一步的做菜短片、拉丝爆汁冒热气的美食广告，还有手持吃播、辣味挑战这种人对着食物出反应的片子。

**要点:**

- 把做菜切成带时间码的短步骤，每步起个名字。猪排盖饭那条一共十二段，每段两到三秒，标题是 `Prepare Pork`、`Bread the Pork`、`Fry`、`Slice` 这样，一段只做一件事。
- 写食物的物理状态，光写菜名没用。猪排盖饭里的蛋边缘凝固，中间 `remains glossy, slightly runny, and trembling`，切开的外壳 `cracks naturally, revealing juicy white pork`；生煎包那条写汤汁 `in long glossy strands` 往下淌，底部煎成 `golden lace-like crusts`。

**示例:** [#1](https://goodcase.ai/cases/seedance-create-a-30-second-fast-paced-cinematic-japanese-anime-cooking-video-showing-th-236ad940a8f1) [#2](https://goodcase.ai/cases/just-sharon7-seedance-ai-0a85559bbf5e) [#3](https://goodcase.ai/cases/oggii-0-seedance-ai-5ed8176ffb89) [#4](https://goodcase.ai/cases/seedance-create-a-hyper-realistic-cinematic-15-second-food-video-in-the-exact-glossy-ult-6f3f25cbf4e6)

**结构:**
1. 开头一句：时长、画风（动画电影、油亮广告或手持 vlog）、具体是哪道菜
1. 风格与光线段：微距特写、浅景深、蒸汽、暖光；vlog 就写拍摄设备和它的毛病
1. 有人出镜时：人物锁定、服装、房间或街道
1. 按步骤写时间轴，从生食材到成品，每段一个动作加一个质地变化
1. 英雄收尾：成品单独入画，缓慢推近或环绕，热气往上走
1. 音频：音乐风格和速度，再按发生顺序列出做菜或吃东西的声音
1. 排除收尾：不要文字、界面、logo，只有这一道菜，食物、手、餐具前后一致

**常见坑:**
- 特写里手和餐具变形，筷子多出一根，刀弯了。每一拍只给一件餐具，微距对准食物，再补一句手和餐具前后一致。
- 菜做到一半变了，食材换了或者冒出另一道菜。点名菜名、列出食材，再像猪排盖饭那条一样把无关食物排除掉。
- 一段话里塞太多镜头。生煎包那条 15 秒塞了六个镜头，没有时间码，还从吃跳回做，顺序只能让模型自己排；每一步至少给两秒，并标上时间码。
- 嘴里有东西还在说话，口型和咀嚼一起崩。先让她咬、嚼、咽下去，再说台词，像关东煮那条那样一口一句隔开。

**可复制引导语:** 我要做一条美食特写短视频，【做的是一碗番茄牛腩面，从切番茄一直拍到出锅】，【最后停在热气腾腾的成品特写上，配咕嘟咕嘟的炖煮声】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

---

## car-vehicle

### English

#### Cars and vehicles at speed

The machine has to stay one machine while the camera does all the work. Lock the vehicle part by part, then fill the runtime with a numbered cut list that moves the camera every second.

**Use when:** Motorcycle and car commercials, mountain-road speed runs, chase and stunt sequences, and vehicle transformation clips.

**Guidance:**

- Describe the vehicle by its parts, not by its badge. The Karakoram commercial names `realistic suspension movement, wheel rotation, chain movement, engine vibration`, then requires the proportions to hold for the whole clip.
- Declare the cut count before writing the list. The mountain-road motorcycle case opens with `exactly 16 distinct cuts, total runtime ≈ 16–17 seconds` and then runs CUT 01 through CUT 16, one second each.

**Examples:** [#1](https://goodcase.ai/cases/ruzainameer-seedance-ai-e6073ec318f1) [#2](https://goodcase.ai/cases/just-sharon7-seedance-ai-f5af358d1f88) [#3](https://goodcase.ai/cases/karakoram-motorcycle-commercial) [#4](https://goodcase.ai/cases/missdelulu9-seedance-ai-02009f1f7daf)

**Structure:**
1. Opening line: runtime, aspect ratio, frame rate, and the exact number of cuts
1. Vehicle lock: model or type, colour, and the moving parts that have to behave
1. Rider or driver lock: build, gear, helmet, closed with one consistency sentence
1. Road and weather: the surface, what lines both sides of it, the light
1. A ratio line stating how much of the film is camera motion and how much is scenery
1. The numbered cut list, one line per second, each naming a camera position and what streaks past
1. Tail: visual style, then a negative list of the ways a vehicle specifically breaks

**Pitfalls:**
- Naming the vehicle and the road and leaving the rest to the model. Colour and stance then drift every cut; the mountain-road case writes `Preserve the exact bike color, rider silhouette, road markings`.
- Putting two camera positions inside one cut. A second only holds one position, and asking for more makes the model cut in the middle of the shot.
- Writing a transformation as an edit. The motorcycle-to-dragon case demands `No cuts or jumps` and spells the change out piece by piece: wheels become clawed limbs, frame expands into an armoured body.
- Holding a macro shot on the badge or the instrument cluster. Generated lettering comes out wrong; aim the close-ups at tyre contact, suspension compression and the exhaust instead.

**Copy-ready lead-in:** I want a vehicle speed clip. [The vehicle is a white dual-sport motorcycle on a foggy gravel mountain road at dawn.] [The rider is a young man in a worn leather jacket, full-face helmet on the whole time.] Using the prompt template below, rewrite it into one ready-to-use Seedance video prompt for me:

### 中文

#### 汽车与载具速度片

机器从头到尾得是同一台机器，出力的是镜头。先把车按部件锁住，再用编号分镜表把时长排满，每一秒换一个机位。

**适用场景:** 摩托和汽车广告、山路疾驰、追逐与特技段落，还有车辆变形类的片子。

**要点:**

- 车按部件写，不靠车标。Karakoram 那条广告点名 `realistic suspension movement, wheel rotation, chain movement, engine vibration`，再要求整条保持比例一致。
- 先声明总镜头数，再写表。山路摩托那条开头写 `exactly 16 distinct cuts, total runtime ≈ 16–17 seconds`，后面 CUT 01 到 CUT 16 一秒一条。

**示例:** [#1](https://goodcase.ai/cases/ruzainameer-seedance-ai-e6073ec318f1) [#2](https://goodcase.ai/cases/just-sharon7-seedance-ai-f5af358d1f88) [#3](https://goodcase.ai/cases/karakoram-motorcycle-commercial) [#4](https://goodcase.ai/cases/missdelulu9-seedance-ai-02009f1f7daf)

**结构:**
1. 开场一句：时长、画幅、帧率，以及总共多少个镜头
1. 车辆锁定：车型、颜色，以及那些必须动对的部件
1. 骑手或司机锁定：体型、装备、头盔，收一句一致性
1. 路面和天气：铺装、路两边是什么、光线
1. 一句配比，说明这条片子多少是镜头运动、多少是风景
1. 编号分镜表，一秒一条，每条点名机位和被甩过去的东西
1. 收尾：视觉风格，再加一份专门针对车会怎么坏的负面清单

**常见坑:**
- 只写车名和路，剩下交给模型。颜色和姿态会一镜一变，山路那条专门写 `Preserve the exact bike color, rider silhouette, road markings`。
- 一个镜头里写两个机位。一秒只装得下一个机位，写多了模型会在镜头中间自己切一刀。
- 把变形写成剪辑切换。摩托变龙那条要求 `No cuts or jumps`，并把轮子变爪肢、车架撑成装甲躯干逐件写出来。
- 特写停在车标或者仪表盘文字上。生成出来的字必歪，特写改打轮胎接地、悬挂压缩和排气这些结构件。

**可复制引导语:** 我要做一条载具速度短片，【车是一台白色越野摩托，路况是清晨起雾的碎石山路】，【骑手是一个穿旧皮衣的男生，全程戴全盔】。请根据下面这个提示语模板，帮我改写成一条可以直接用的 Seedance 视频提示语：

