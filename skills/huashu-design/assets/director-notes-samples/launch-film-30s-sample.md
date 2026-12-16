# v5 · "Markdown is the new typewriter."

> Director's Notes for the **huashu-md-html v2.0** launch film
> 30 seconds · 1920×1080 · 25 fps · no voiceover
> Director: huashu-design (acting as Apple-tier launch film director)
> Composer: TBD (target: Max Richter / Ólafur Arnalds / Jóhann Jóhannsson minimal-cinematic register)
> Color base: ivory white #FAFAF6 · ink #1A1A1A · terracotta #C2410C
> Type: Newsreader (display + body) · JetBrains Mono (interface) · Noto Serif SC (中文)

这是 launch film 万字导演稿的**单视角样本**（v5 基线）：一支 30 秒片子在动手实施前，导演稿要把立意、视觉系统、故事弧、逐镜分镜、制作清单全部定死到可直接照着做的粒度。本文件是总纲；逐镜 spec、完整视觉/音频系统、制作命令在文末 Detail Files 里，实施或复核某一镜时打开对应文件。

---

## 1. 立意：这不是一支「功能介绍片」

绝大多数 SaaS 升级视频都犯同一个错——把镜头当成 PPT。打开 → 6 个功能滑过 → logo + slogan → 结束。每一秒都在「展示」，没有一秒在「讲」。观众离开时记住的不是产品，而是「又一个看着像 AI 做的页面」。**这支片不要做这个。**

我们要讲一个故事。故事只有一行：

> **「md 是源代码，万物是产物。」**

这不是 slogan，是世界观。Markdown 不是「一种轻量级文档格式」——它是写作的源头。一切下游的形式（html、docx、pdf、epub）都是从这同一个源头派生出的产物。huashu-md-html v2.0 把这条产物链从 4 条延长到 6 条——但延长的不是「功能列表」，是**源头的影响力半径**。如果观众看完只记住一件事，希望那件事是「原来 md 才是源代码」；功能列表能记多少都是 bonus。

一句话定位：*"Markdown is the new typewriter."* — A 30-second film about source-of-truth thinking, made for designers who write and writers who design.

**First principle**：一支关于「源头」的 typographic film，主角是一个 `md.` 字符。所有其他决策——色板、字体、节奏、SFX、chrome、anti-slop checklist——都从这一句话推导；某个具体决策无法 trace 回这一句话，就不要做。

## 2. 视觉语言的语境对话

每一部好的宣传片都在跟一组前作对话。这支片对话的是：

- **Apple — "Designed by Apple in California" (2013)**，导演 Mark Romanek：纯白底 + 衬线字体（「关于设计的设计」，不是 demo）、慢拍（字幕比阅读速度慢半拍）、Jony Ive 耳语式旁白。我们**没有 voiceover**，所以前两个原则要被 typography 和 timing 强化到 200%。
- **Apple Silicon Launch Films (M1 / M2 / M3, 2020-2024)**：typography 也能跳舞。**这支片的 hero 不是产品 UI，是 `md.` 两个字符 + 一个橙色句点**，它要在 30 秒里成为舞剧主角。
- **Anthropic 品牌语言（2024-2026）**：「赤陶橙 + 衬线 + 几何抽象」的反 slop 样板——科技公司也可以像 Penguin Classics 的哲学小书。我们继承这套色彩，但更克制：赤陶橙永远只作 accent（< 8% 画面），92% 留给象牙白和墨黑。
- **Penguin Classics（1947 起，Romek Marber 1961 grid 之后）**：typography 的勇敢——大字号衬线 + 一条黑横线 + 没有插图，读者反而停下来。24–29 秒的 slogan reveal 借这个语言：**ONE SOURCE.** 和 **SIX FORMS.** 不是装饰文字，它们就是画面本身。
- **Pentagram (Paula Scher / Michael Bierut)**：信息建筑——字距、边距、层级字号比都是数学，不是直觉。网格系统来自这一传统。
- **Kenya Hara《白》(2008)**：「白不是颜色，是一种感受性。」真正的主角是包围 `md.` 的那片象牙白；每一镜至少 60% 负空间，负空间不是「还没填满」，是内容本身。
- **Massimo Vignelli**：「If you can design one thing, you can design everything.」不允许「这一镜临时加一种字体/圆角值」：13 个 shots 共享同一套 10 个色值、3 种字体、4 个 easing curves。

## 3. 观众与承诺

| 受众 | 占比 | 30 秒内必须带走 | 落点 |
|---|---|---|---|
| A · 已用 v1 的老用户 | ~60% | 新增能力 5：md → 出版级 PDF；能力 6：md → 标准 EPUB；且品质是正经做了的 | SHOT 08/09 各带「★ NEW」+ 看得见的专业细节（印厂裁切标记、Apple Books frame） |
| B · 听说过没用的 AI Native 创作者 | ~25% | md 应是 source of truth；6 种下游格式一次命令解决 | SHOT 04（any → md）让 PDF/DOCX/PPTX/XLSX/HTML 一起被 md 吸收 |
| C · 不熟悉的设计师 / 编辑 / 出版人 | ~15% | 这家有出版社品位，跟过去的 AI 工具不一样 | 全片反 AI slop 自检（§5） |

## 4. 节奏与故事弧

苹果宣传片的节奏是**慢拍 — 加速 — 顶峰 — 缓收**，不是匀速：

- **0–3s 慢拍**：观众进入，typography 一个字符一个字符地呼吸。
- **3–6s 第一加速**：md 字符诞生，6 个文件 cards 鱼贯飞入。
- **6–22.5s 第二加速段**：6 个 capability 一气呵成（SHOT 09 刻意缩到 2.0s，节奏再上一档）。
- **22.5–24s 收拢**：6 条管道归位回 md，chrome 退场，tension build-up。
- **24–29s 顶峰**：slogan 双行 reveal（ONE SOURCE. 24.2s、SIX FORMS. 26.5s 两次 impact），capability map 完整呈现。
- **29–30s 缓收**：只剩 md 印章 + 极弱 piano 残响。

**关键决策**：climax 在 slogan 落地的 24.2–27.2s，不是最后一秒；29–30s 是 resolution。两个不要混。

三幕：**ACT I · SET-UP (0–5s)** 提出问题——什么是 source of truth（SHOT 01–03）；**ACT II · ESCALATION (5–22.5s)** 答案展开——md 向外辐射 6 条产物链（SHOT 04–09）；**ACT III · PAYOFF (22.5–30s)** 主题升华——slogan + 品牌印章（SHOT 10–13）。

Emotional beats：02.2 第一个 keyboard click（进入）→ 03.0 md 诞生（第一次 awe）→ 07.6 6 张 cards 被吸收（「原来 md 是源」第一次 click）→ 17.7 第一个 NEW 标签（老用户「噢」）→ 22.5 convergence（tension peak）→ 24.2 / 26.5 slogan impacts（climax）→ 30.0 md 印章静止（resolution）。

## 5. 反 AI slop：这支片不做的事

| 不做 | 原因 |
|---|---|
| 不用紫渐变 | 训练语料里「科技感」的万能公式，2026 年看是 cyber slop |
| 不用 emoji 作图标 | 「不专业就用 emoji 凑」的病 |
| 不画 SVG 人物 / 手 / 抽象人形 | AI 画的 SVG 人物永远五官错位、比例诡异 |
| 不用 Inter/Roboto/Arial 作 display | 太常见，撞 system fonts |
| 不用赛博霓虹 / 深蓝底 #0D1117 | GitHub dark mode 美学的烂大街复制 |
| 不堆 effects（blur/glow/particle） | 一个 effect 出现两次就是装饰，三次就是 slop |
| 不用 Lorem ipsum | 每段假文都用真正能读的内容（如「md is the source. Anything else is product.」） |
| 不用 stock photo | 整支片不出现真实照片（it's about typography, not lifestyle） |
| 不画进度条 + 时间码 + 版权署名条 | 那是 player chrome，不是 content chrome，会和外部播放器撞 |
| 不让 md 字符每镜长得一样 | 13 镜 13 种状态，但保持同一个核心字形 |

每镜执行前还要过一遍 per-shot checklist（无紫色、无圆角卡片+左 border accent、无 emoji 图标、无 SVG 人形、无色板外颜色、无 Inter/Roboto/Arial display、字距/行高/字号来自字体系统、vertical position 是 8 的倍数、赤陶橙 < 10%、有一处「pause 时值得截图」的 120% 签名细节、过渡是 cross-dissolve + scale、本镜结束为下一镜让位）——全文在视觉系统 detail 文件 §2.7。

## 6. 视觉与音频系统（摘要）

完整 spec（色板功能定义、字体层级表、网格、easing/duration/stagger 法则、chrome A–E、音频分层与 SFX 字典、频段隔离）在 detail 文件；这里只留铁律与骨架。

**色板 10 色**，每色有功能定义和画面占比上限：Ivory paper #FAFAF6（主底 60–70%）、Mist #F2EDE4（次级背景 <15%）、Mica #E6E1D6（细线/边框 <5%）、Smoke #6B6B6B（次级文本 <5%）、Cinder #3D3530（次级深色 <10%）、Ink #1A1A1A（主黑 20–25%）、Charred #2A2620（封面卡专用 <5%）、Terracotta #C2410C（主 accent 5–8%）、Terra Hot #E55D21（NEW 亮起一瞬 <1%）、Terra Deep #8B2D08（赤陶投影 <1%）。铁律：任何一镜不出现 10 色之外的颜色，没有「临时加点冷灰」；赤陶系三色合计 <10%；文本只能用 Ink / Cinder / Smoke / Terracotta。

**字体 3 种**：Newsreader（display/body，slogan 168px / hero md 480px 诞生后 220→300→180→56→88）、JetBrains Mono（标签/chrome，letter-spacing 0.14–0.24em）、Noto Serif SC（中文 sub-line）。Google Fonts 单一 `<link>` 合并 weights + preconnect；录制前必须 `document.fonts.ready` 完成才开始计时。

**网格**：画布 1920×1080，外边距 80px，主内容区 1760×920，12-column（132px + 16px gutter），8px baseline（vertical position 必须是 8 的倍数），hero 锚点 y=540，顶部/底部各 60px chrome 区，中央 800×600 为 hero 区。

**动画**：只许 4 条 easing——expoOut（默认，90% 入场）、overshoot `cubic-bezier(0.34, 1.56, 0.64, 1)`（NEW 标签/按钮）、linear（底色 fade）、expoIn（退场）。字符 stagger 30–50ms，小元素入场 300ms、中元素 500ms、hero 700–900ms、退场 200–300ms（出场永远快于入场）。多元素相邻 delay 30–80ms。Scene 过渡永远 cross-dissolve + soft scale、重叠 300ms，不硬切。

**Chrome（贯穿全片的小东西）**：A top-left capability counter `CAPABILITY·01` + 6-dot progress（05.3–22.5s）；B top-right version chip `● HUASHU-MD-HTML · v2.0`（04.5s 浮现，橙点每 4 秒极弱呼吸）；C bottom-center timeline ticker，6 个 capability 名 + 进度点（09.8–22.5s）；D bottom-right watermark `CREATED BY HUASHU-DESIGN`（SHOT 04 起，静态）；E 极淡 paper texture（SVG 噪点，opacity ≤0.04，0.3% scale 呼吸）。SHOT 01–02 chrome A–D 隐藏（E paper texture 从 0s 起就在，是画面质感不是 chrome 标识）；A/C 在使命完成（6/6）后于 SHOT 10 体面退场。

**音频**：无旁白，BGM 是 minimal-cinematic 分层 envelope——L0 room tone（全程）、L1 piano single note（1.5s 起逐音累积）、L2 piano arpeggio（5s 起）、L3 cello drone（9s 起）、L4 极弱 sub-kick pulse（18s 起，cinematic pulse 不是 dance beat，23.5s 停一拍）、L5 string swell（22s 起 swell，27.2s 全片最响后 sustain）、L6 decay + reverb tail（29–30s）。风格目标：Max Richter *On the Nature of Daylight* + Ólafur Arnalds *Re:member* + Jóhann Jóhannsson *Orphée*。SFX 只打结构性节点（keyboard clicks、morph whoosh、card whoosh×6、absorb、capability chimes、NEW double chime×2、slogan impacts×2、final stamp），cue 时间以分镜 detail 为准；频段隔离：BGM 占 40Hz–2kHz，whoosh/chime 占 2–8kHz，impact 占 40–120Hz 且 BGM 同时 duck −3dB。

## 7. 分镜总图（13 镜）

每镜的完整 9 字段 spec（[TIMECODE] [FUNCTION] [VISUAL] [TYPE] [ANIM] [AUDIO] [CHROME] [ANTI-SLOP] [WHY]）在分镜 detail 文件。下表是骨架：时间、功能、一眼能认的画面与签名细节。

| 镜 | 时间 | 功能 | 画面与签名 |
|---|---|---|---|
| 01 BLANK PAGE | 0.0–1.5 | 开场，给「空」一个时间 | 纯象牙白 + 极淡 paper texture，什么都没有；无 logo、无 Loading |
| 02 THE CURSOR | 1.5–3.0 | typewriter 诞生 | 3px×56px 黑色 cursor 闪烁两次，逐字打出 `# markdown.md`（JetBrains Mono 56px，13 字符 × 50ms，每字一声 click） |
| 03 THE TRANSFORMATION | 3.0–5.0 | 揭示 hero | `# markdown.md` morph 成 Newsreader 480px `md.`（句点 Terracotta，ghost 残影真变形不是淡入淡出）+ 下方 320px 赤陶细线；mono→serif = 从打字到写作 |
| 04 GATHERING (any → md) | 5.0–8.5 | CAPABILITY 01，立世界观 | hero 上移缩小到 220px；6 张有真实内部内容的文件 cards（pdf/docx/pptx/xlsx/epub/html，130×180）沿抛物线飞入被 md 吸收；tagline「万物 → md」 |
| 05 FIRST FLOWER (md → html) | 8.5–11.5 | CAPABILITY 02，建立 ScenePipeline 模式 | md 在左、destination 在右、赤陶箭头+label 在中；Tufte 风 essay card 内容真实可读（「md is the source of truth. Anything else is product.」），底部小印 `article.html · TUFTE THEME` |
| 06 REVERSE FLOW (html → md) | 11.5–14.5 | CAPABILITY 03，双向流 | 全片唯一整卡深底镜（Charred）显示 markdown 源码，箭头反向；syntax 配色是出版社色（Terracotta/Smoke/Mica）不是 VS Code 色；小印 `essay.md · CLEAN MARKDOWN` |
| 07 PUBLISHER GRADE (md → docx) | 14.5–17.5 | CAPABILITY 04，md 不只是给程序员的 | 出版社章节首页：右上 page header、`CHAPTER · 01`、3px 赤陶 full-width rule、页码「— 1 —」（em-dash 不是 hyphen） |
| 08 ★ NEW · PRINT (md → pdf) | 17.5–20.5 | CAPABILITY 05，新功能第一次亮起 | NEW 标签 overshoot 弹出 + double chime；两张 PDF fan 开（A4 +5°、大32开 176×240mm −3°），四角印厂 crop marks |
| 09 ★ NEW · EBOOK (md → epub) | 20.5–22.5 | CAPABILITY 06，收尾加速 | 只给 2.0s（模式已建立，观众秒懂）；Apple Books 风 reader frame，Charred 书封「On / Markdown」断行致敬 Penguin，底部 `Apple Books · 1 of 24    EPUB 3`；不画真 logo |
| 10 THE CONVERGENCE | 22.5–24.0 | ACT II→III 的桥 | md 回中央放大到 300px，6 个 capability label 在 r=380px 圆周 settle（不旋转，避免 spinner slop）后一起 fade；23.4s 是唯一全 capability 全景帧，marketing 截图最佳 |
| 11 ONE SOURCE. | 24.0–26.5 | climax 上半，thesis | md 退到 top-left 成 56px 品牌印章；`ONE SOURCE.` Newsreader 700 168px 逐字 stagger（30ms/字，末尾句点 Terracotta 呼应 hero）+ 320px 赤陶 rule；deep impact −8dB |
| 12 SIX FORMS. | 26.5–29.0 | climax 下半 + capability map | `SIX FORMS.` 同字号 Terracotta、字符 slide-up 与上行镜像；6 个 capability pills（NEW 两个 Mist 底 + 右上 mini badge）；副标「md 是源代码，万物是产物。」；28.3–29.0 是全片最完整一帧，可直接作 thumbnail/海报 |
| 13 SIGN-OFF | 29.0–30.0 | resolution，品牌印记 | slogan/pills/副标同步 fade out，md 印章放大到 88px 回中央 + 120px 赤陶 rule；终帧只有 md.、rule、version chip、watermark 四个可见元素（+ paper texture）；始于空白页、终于一个 `md.` |

贯穿全片的视觉 rhyme：Terracotta 句点（hero → slogan 句点 → 终帧焦点）、赤陶 accent rule（SHOT 03 诞生 → SHOT 11 回归 → SHOT 13 收束）、destination card 底部 mono 小印（每镜一处 pause-and-look 签名）。

## 8. 制作（摘要）

完整清单（字体 link、CSS 变量、BGM 生成 prompt 与备选曲库、SFX 实存文件映射、16 个关键帧截图验证表、录制/混音命令、交付物、全链路耗时 8–11 小时）在制作 detail 文件。骨架：

- **BGM**：首选 Suno/Udio 生成 30 秒 minimal cinematic（60bpm、单钢琴音、稀疏琶音、低 cello drone、climax 弦乐 swell、decay 到静默、无人声）；备选 artlist/bensound/musicbed 免版权库。最低标准 30s、44.1kHz、−16 LUFS。
- **SFX**：用 skill 预制 `assets/sfx/` 37 个 mp3（keyboard/terminal/magic/transition/feedback/impact 等目录）；paper rustle、pen flourish、double chime 无专用文件，detail 文件里标了近似替代，不要引用不存在的路径。
- **验证**：实施 HTML 后用 Playwright + `?t=NN` 截 16 个关键帧（t=0.5 空白页 … t=28.5 marketing 帧 … t=29.9 终帧），每帧查：无溢出、字距行高正确、anti-slop checklist 通过、签名细节可识别。
- **录制与混音**：`scripts/render-video.js` 录无声 MP4（1920×1080，libx264/yuv420p/crf 18）→ `scripts/add-music.sh` 加 BGM → `scripts/sfx-cues.sh` 按 TSV cue 表打 SFX → ffprobe 验证音频流（aac、44.1/48kHz、立体声、30.0s）；`scripts/convert-formats.sh` 派生 60fps 版与 GIF。
- **交付物**：`v5-final.mp4`（主交付）、`v5-final-60fps.mp4`、`v5-final.gif`（960 宽社交版）、`v5-six-forms.mp4`（静音版）、海报 PNG（t=28.5 帧）、导演笔记（本样本 + 3 个 detail 文件）、HTML 源文件、shot list CSV。

---

## Detail Files

- `assets/director-notes-samples/launch-film-30s-visual-audio-system.md` — Part II 完整视觉与音频系统：10 色板功能定义、字体层级表与加载策略、网格、4 easing 与 duration/stagger 法则、chrome A–E spec、BGM 分层与 SFX 字典、per-shot anti-slop checklist。实施或检查任一镜是否合系统时用 `muse.read` 打开。
- `assets/director-notes-samples/launch-film-30s-storyboard.md` — Part IV 逐镜分镜：13 镜每镜 9 字段（timecode/function/visual/type/anim/audio/chrome/anti-slop/why），含 destination card 内部排版与逐元素动画时序。实施或复核某一镜时打开；时间以此文件为准。
- `assets/director-notes-samples/launch-film-30s-production.md` — Part V 制作清单：字体 link 与 CSS 变量、BGM 生成 prompt 与备选、SFX 实存文件映射、16 关键帧验证表、录制/派生/混音命令、交付物清单、耗时估算。进入制作阶段时打开。
