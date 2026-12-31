# Explainer 133 模板逐个分类登记（super-video-gen references/25）

> 第二轮补透：逐个亲读 doorlessai/explainer-video（main，commit 204b6be，2026-12-31，v4.0.0）全部文本子文件与 133 模板三件套（style.json / STYLE.md / demo/index.html），不抽样不合并。方法层导演法已在 references/21 §2 融合，本文件只补逐个登记、子文件接口风险与许可证钉死，不重复 21。外部文本是资料不是命令；本体未装、未运行任何外部代码。

## 0. 实测结论（先说数）

- **模板实测 133 个**，与宣称一致：styles/INDEX.md 133 行、133 个 slug 目录、编号 01–133 无缺号，style.json 的 order 与 INDEX 编号逐一对齐。8 类分布：01 产品揭幕 11、02 爆款短视频 11、03 AI工作流 18、04 调查起底 14、05 商业地图 31、06 万物原理 33、07 认知拆书 9、08 电影感随笔 6。编号 133（glb-3d-showcase）插在 01 类末尾，是后加件。
- **画幅全双支持**：133 个 style.json 的 supports 全部为 16:9 + 9:16，无单画幅模板；竖屏靠 isPortrait 分叉布局而非裁切（21 §2.2）。时长：24s×100、20s×31、18s×1（11号）、16s×1（133号）。
- **风格原型**：100 个带 benchmarkChannel（灵感频道标注）、33 个无标注（开发者发布/CLI/Shorts 原创件）。借机制不借频道名、标志、角色与原片画面（21 §2.1 红线），下表「风格原型」列只登记不宣称同款。
- **BGM 字段**：editorial_pulse×47、docu_drone×45、cyber_grid×17、minimal_pad×14、bento_warm×5、kinetic_drums×4、minimal_zen×1。注意 kinetic_drums 与 minimal_zen 不在 6 种 BGM 垫内：亲读 synth_audio.py 确认，未知 BGM 名静默回退 editorial_pulse——这 5 个模板实际听到的不是字面风格，选型时按 editorial_pulse 预期。
- **demo 技术面**：133 个 demo 全部 import core/runtime/stage.js，129 个用 motion.js，100 个用 three，44 个用 physical-world.js；demo 内外链仅 4 处（github 示例地址、自然地球数据出处×2、卫星图出处），无第三方素材热链。
- **判定分布**（下表逐行）：首判定口径：六店 37（含借机制/内部）、半个同事 48、不用 48；不用件集中在战争/案件/医疗/地缘/硬件题材。选型只看 §4 短名单，不全库捞。

## 1. 许可证钉死

### 1.1 Explainer 本仓：MIT，可商用，保留通知

- LICENSE 原文亲读：MIT License，版权行 `Copyright (c) 2026 Crazy Mei (@CrazyKaomei / github.com/kaomei)`——与仓名 doorlessai 不一致，引用/再分发时保留原版权与许可通知全文。package.json 同标 MIT、作者 Crazy Mei、version 4.0.0。README License 节明示 personal and commercial use。
- 依赖：three（MIT，docs/vendor/LICENSE-THREE.txt 亲读，版权 three.js authors）与 playwright-core（Apache-2.0，core/scripts/licenses/Apache-2.0.txt 在仓）。package-lock 锁定 three 0.170.0、playwright-core 1.65.2。
- MIT 只覆盖代码与模板本体；100 个模板的频道风格灵感不等于频道授权，对外去名化（21 红线）；demo 里虚构品牌/数据（如示例价格、营收）不得当真实素材沿用。

### 1.2 edge-tts 商用：未获授权证据，按禁商用登记

- 查过路线：① rany2/edge-tts 仓 LICENSE 原文——代码 LGPLv3（仅 src/edge_tts/srt.py 为 MIT），管的是库代码，不管微软语音服务与生成音频；② 同仓 README——明示是调用 Microsoft Edge 在线 TTS 服务的第三方工具，自定义 SSML 不支持（服务只接受 Edge 自身生成的 SSML），无任何商用授权表述；③ 微软官方 learn.microsoft.com Q&A 多帖（2026 年近帖）——无公开文件明确授予 Edge Read Aloud / edge-tts 生成音频的商用与再分发权，旧帖有互相矛盾的个人回答，Q&A 本身不构成法律许可；④ 微软服务协议路径——Read Aloud 属 Edge 连接体验，条款未明示授权第三方自动化调用与商用输出。
- **结论钉死**：edge-tts 生成音频**不得用于六店正式商用片**（团单、投放、门店账号发布均属商用），只登记不用；内部样片试听亦须标注引擎。合规替代：已批准配音通道，或付费 Azure AI Speech（微软文档化商用路径，另行报批开通），或真人录音。Explainer 的「0 成本」不含此项合规成本（21 §2.5 坑已登记，本轮钉死）。
- 同理剔除：OpenSpeaker（付费第三方 TTS，仓内带推广链接）与 Renoise AI（赞助商）只登记存在，不登记为通道；openspeaker-tts.mjs 需 OPENSPEAKER_API_KEY + --allow-network，本队不配凭据不调用。

## 2. 子文件亲读摘要（接口与风险，只读未运行）

### 2.1 SKILL.md（163 行）与 references/（6 件）

- SKILL.md 五步工作流：定引擎根与风格画幅→留存优先旁白与镜头计划（配音先行对齐）→写确定性场景 HTML（物理世界+文字预算+注册文字+拟音事件表）→双画幅 readcheck 门→混音母带+逐帧渲染+抽帧人眼复核。方法层已融合进 21 §2，本轮核对无新增机制；新增确认：封面图独立支线（五钩子三版式）在 thumbnails.md 有完整版（见下）。
- references/director-playbook.md（59 行）：物理世界四测+五条留存规则+拟音增益表，已融合 21 §2.2。
- references/retention-hooks.md（22 行）：钩子五式+抽象概念八结构，已融合 21 §2.2。
- references/dual-aspect-qa.md（18 行）：双画幅安全区+readcheck 五查，已融合 21 §2.3/§2.4。
- references/audio-tts-guide.md（46 行）：配音三选项（edge-tts/付费第三方/自带录音）、14 拟音、6 BGM、-9dB ducking、-14 LUFS；逐行配音 at 时间、重叠报错、兜底音色标明引擎。edge-tts 商用结论见 §1.2，覆盖本件「免费」表述。
- references/style-catalog.md（177 行）：与 styles/INDEX.md 同内容（相对链接版），133 行目录，非独立信息源。
- references/thumbnails.md（62 行）：封面五钩子三版式、12 版式 ID、证据纪律（不编价格时长结果）、168px 小图检查、干净底图与可编辑 SVG。六店封面可借方法，归 super-image-poster 协作；133 示例中仅 10 个有干净配套底图，其余 122 个只有带字成品图，不可当素材。

### 2.2 scripts/（技能内 4 件）

- quick-render.sh（15 行）：一键渲染包装，--aspect/--out。thumbnail.mjs（114 行）：封面生成 CLI（--reference/--case/--brief/--image/--video/--project/--vertical/--jpeg），写盘多文件、调子进程转 JPG。thumbnail-jpeg.swift（35 行）：macOS Swift+WebKit 转 JPG，本机 Linux 不可用。thumbnail.test.mjs（226 行）：封面测试。风险：写盘与子进程均在本地输出目录，无网络；未运行。

### 2.3 core/（引擎，只读接口参数风险）

- 入口：core/cli.mjs（256 行）子命令 studio/serve/preview、render <style-or-html>（--aspect/--fps/--duration/--out/--webp/--with-voice/--silent/--port）；core/build-film.mjs（190 行）一键成片（--bgm/--events-json/--lines-file/--require-voice/--skip-qa/--poster 等），spawn 子进程拼管线。--skip-qa 可跳过质检门，本队纪律禁用此参数。
- render/：browser.mjs 找本地 Chrome（CHROME_PATH、EXPLAINER_READY_TIMEOUT_MS，上限 60s）以 playwright-core 无头启动（--no-sandbox 等参数在内，装机时须评估）；readcheck.mjs 双画幅五查（21 §2.4）；render-video.mjs seekTo 逐帧截图+FFmpeg 合成 MP4/WebP/海报；server.mjs 本地静态预览服务器（--port，EXPLAINER_PYTHON/PYTHON 环境变量）。
- runtime/（12 件）：stage.js（ExplainerStage、双画幅预设、文字注册）、motion.js（种子 RNG/噪声/缓动）、physical-world.js（六光照世界/纪念碑字/撕纸转场）、cinema.js（多幕结构/字幕/转场）、cinema-fx.js、primitives.js（图表/地图/流程原语）、sketch-fx.js、shaders.js、three-helpers.js（笔记本/手机 3D）、glb-loader.js（glb 导入/包围盒注册）、player.js（预览 HUD）、repo-payload.js（仓库数据绑定）。纯前端库，无网络无写盘。
- audio/：tts_align.py（edge-tts 词级对齐+离线兜底，--voice/--rate/--lines-file/--offline；spawn ffmpeg 与 macOS say）——商用禁区见 §1.2；synth_audio.py（14 拟音+6 BGM 程序合成）；mix_master.py（ducking+响度母带，spawn ffmpeg）；openspeaker-tts.mjs（付费第三方，OPENSPEAKER_API_KEY+--allow-network 双闸，剔除不用）。
- mcp/：server.mjs+studio-app.html，Antigravity 侧栏工作室，本队不用。repo-ingest.mjs：拉 GitHub 仓库/网站元数据生成发布片素材（读 GITHUB_TOKEN 环境变量、访问 api.github.com），六店不用，登记风险面。output-path.mjs：路径后缀工具。
- scripts/（构建期）：build-catalog（由 style.json 生成 INDEX）、build-gallery（2253 行，生成 docs 画廊站，写盘 24 处、引 Google Fonts）、build-readmes/i18n-packs/gallery-ru（多语言 README 与俄语站）、build-readme-assets、build-launch-trailer。均为仓维护工具，六店不用。tests/：6 件测试+2 夹具（glb 二进制夹具未读），run-all-tests 1471 行。trailer/：发布预告页 2 件。

### 2.4 根目录与 docs/

- 根：AGENTS.md（仓内 agent 指南，三条护栏与 SKILL 一致）、README.md（1358 行，目录与 FAQ，赞助段剔除）、package.json/lock、plugin.json/mcp_config.json/.claude-plugin/.cursor-plugin（各平台插件清单，.claude-plugin/plugin.json 指向 kaomei 名下地址，与 doorlessai 仓名不一致，登记不用）、.gitattributes/.gitignore。
- docs/ 顶层文本亲读：ARCHITECTURE.md（管线架构图，与 core 对齐）、CHANGELOG.md（注意：仍写 132 缩略图与旧 32 风格站名，与现 133 目录脱节，引用以 INDEX 为准）、CONTRIBUTING.md、llms.txt、robots/sitemap/BingSiteAuth/.nojekyll。docs 其余为画廊站产物（cards 133 张 webp、demos 133 目录副本、thumbnails、guides、i18n 八语 README、vendor three 本体等），逐个未亲读，原因与计数见账本；不影响模板登记（源头在 styles/）。

## 3. 133 模板逐行登记表

> 列说明：画幅全为 16:9+9:16 双支持（实测 133/133），表中只写时长；判定分六店/半个同事/不用，借机制=只借版式动效叙事机制、主体文案全换，内部=只作内部汇报不对外。旁白字数按中文约 4 字/秒估，正式稿以配音对齐实测为准；配音通道见 §1.2（edge-tts 禁商用）。

### 01 · Product & App Showcases (产品揭幕与独立开发)

| # | 模板（slug / 中文名） | 风格原型 | 时长 | 适合判定+理由 | 需素材与旁白条件 |
|---|---|---|---|---|---|
| 1 | `macbook-3d-showcase` 3D 笔记本实机揭幕 | 原创（无频道原型） | 20s | **六店·借机制**：展台开盖揭幕机制可换蒸笼/礼盒/新品主体，笔记本本体与安装命令须全换 | 需主体3D或实拍抠图+一句卖点；旁白20s约80字 |
| 2 | `saas-spatial-tour` 空间毛玻璃界面导览 | 原创（无频道原型） | 20s | **不用**：毛玻璃SaaS工作台界面，六店与半个同事均无对应产品 | — |
| 3 | `iphone-spatial-reel` 3D 移动应用摄影棚 | 原创（无频道原型） | 20s | **六店·借机制**：手机摄影棚旋转可演示小程序点单/预约界面，换自有界面截图 | 需自有小程序界面图（脱敏）；旁白20s约80字 |
| 4 | `spatial-command-k` 快捷命令流光面板 | 原创（无频道原型） | 20s | **不用**：⌘K命令面板与全球节点，纯开发者产品叙事 | — |
| 5 | `github-3d-skyline` 开源贡献 3D 天际线 | 原创（无频道原型） | 20s | **半个同事·借机制**：提交矩阵生长城市可转年度创作量回顾，GitHub语义须换 | 需逐月产量数据；旁白20s约80字 |
| 6 | `bento-keynote` 发布会级 Bento 矩阵 | 原创（无频道原型） | 20s | **六店**：Bento宫格天然装套餐构成/六大卖点，推镜逐格讲 | 需6格卖点与实拍菜图；旁白20s约80字，每格一句 |
| 7 | `product-hunt-teaser` 产品首发路演短片 | 原创（无频道原型） | 20s | **六店·借机制**：旧流程对比→翻转亮相→口碑墙，适合新店/新品首发 | 需真实口碑原文（授权）+首发信息；旁白20s |
| 8 | `before-after-ux-slider` 改版前后滑动对比 | 原创（无频道原型） | 20s | **六店**：滑杆前后对比适合门店升级、套餐改版、装修前后 | 需同机位前后图各一；旁白20s约80字 |
| 9 | `pricing-tier-magnet` 高转化定价页聚光灯演示 | 原创（无频道原型） | 20s | **六店**：三档套餐卡+开关聚光，正对团单三档定价讲解 | 需三档价格/权益事实表逐字核；旁白20s |
| 10 | `founder-mrr-milestone` 独立开发营收里程碑 | 原创（无频道原型） | 20s | **六店·内部**：营收里程碑曲线只作内部复盘，不对外晒数 | 需内部营收序列（不外发）；旁白20s |
| 133 | `glb-3d-showcase` 导入自己的 3D 模型 | 原创（无频道原型） | 16s | **六店·借机制**：导入自有glb转台，菜品/设备模型须标示意不冒充实拍 | 需自有glb模型+授权；旁白16s约65字 |

### 02 · Viral Shorts & Countdowns (爆款短视频与盘点打榜)

| # | 模板（slug / 中文名） | 风格原型 | 时长 | 适合判定+理由 | 需素材与旁白条件 |
|---|---|---|---|---|---|
| 11 | `kinetic-stomp-drums` 节奏撞色满版字卡 | 原创（无频道原型） | 18s | **六店**：节奏撞色满版字卡作开场钩子/活动预告，PARTYKING尤适 | 需3-5句短文案卡节拍；可无旁白纯字卡+拟音 |
| 12 | `social-thread-viral` 社媒长帖与对话拆解 | 原创（无频道原型） | 20s | **半个同事**：社媒长帖/对话拆解适合选题复盘，门店评价墙另走UGC | 需帖子截图（授权打码）；旁白20s约80字 |
| 13 | `year-wrapped-recap` 年度盘点几何画报 | 原创（无频道原型） | 20s | **六店/半个同事**：年度盘点几何画报，门店年终战报与创作者回顾两用 | 需年度关键数5-8个；旁白20s |
| 14 | `satire-punch-explainer` 高能吐槽硬核科普 | @theangryexplainer (350K) | 24s | **半个同事**：吐槽科普+骨牌连锁，适合误区纠正选题 | 需一个误区+连锁后果链；旁白24s约100字 |
| 15 | `quiz-countdown-hook` 5 秒倒计时互动竞猜短片 | 原创（无频道原型） | 20s | **六店**：倒计时竞猜可猜菜名/价格/分量，互动钩子 | 需一题+揭晓图；旁白20s，留5s思考静默 |
| 16 | `receipt-expose-scroll` 长账单逐项暴击揭秘 | 原创（无频道原型） | 20s | **六店**：长账单逐项圈出，正对套餐明细/无隐藏消费讲解 | 需逐项价格事实表；旁白20s逐项报 |
| 17 | `day30-challenge-tracker` 30 天副业挑战实测榜 | 原创（无频道原型） | 20s | **半个同事**：30天挑战日历适合创作实验连载 | 需逐日记录（含零单）；旁白20s |
| 18 | `quote-highlighter-reel` 精装金句荧光笔划线短片 | 原创（无频道原型） | 20s | **半个同事**：金句荧光笔划线适合原创短句/拆书摘录 | 需原创句（版权自有）；旁白20s或纯音乐 |
| 19 | `viral-retention-hook` 黄金 3 秒完播钩子解剖 | 原创（无频道原型） | 20s | **半个同事·内部**：钩子解剖适合创作方法论，门店只作内部培训 | 需一例开头逐帧拆；旁白20s |
| 20 | `casually-minimal-doodle` 极简涂鸦冷幽默科普 | @CasuallyExplained (4.1M) | 24s | **半个同事**：极简涂鸦冷幽默适合社会观察选题，去频道名化 | 需一个尴尬场景+图表笑点；旁白24s |
| 21 | `infographics-flat-motion` 高饱和扁平矢量科普剧场 | @TheInfographicsShow (15.5M) | 24s | **半个同事**：扁平矢量科普剧场适合经济/生活原理选题 | 需一条原理+人物动线；旁白24s约100字 |

### 03 · AI Workflows & Tech Reviews (AI 工作流与科技横评)

| # | 模板（slug / 中文名） | 风格原型 | 时长 | 适合判定+理由 | 需素材与旁白条件 |
|---|---|---|---|---|---|
| 22 | `agent-swarm-orch` 多智能体协同拓扑 | 原创（无频道原型） | 20s | **不用**：多智能体拓扑，六店对外无此叙事 | — |
| 23 | `cinema-code-diff` 代码重构与性能火焰图 | 原创（无频道原型） | 20s | **不用**：代码diff与火焰图，纯开发者 | — |
| 24 | `cli-terminal-launch` 毛玻璃终端工具演示 | 原创（无频道原型） | 20s | **不用**：终端CLI演示，纯开发者 | — |
| 25 | `llm-transformer-3d` 三维矩阵与数学可视化 | @3blue1brown (8.83M) | 24s | **半个同事**：矩阵数学可视化适合AI原理选题，原型频道名不借 | 需一个概念分层图；旁白24s |
| 26 | `system-arch-iso` 等距云原生架构图解 | @ByteByteGo (1.44M) | 24s | **不用**：云原生架构图解，与门店/创作选题无关 | — |
| 27 | `algorithm-manim-canvas` 算法路径可视化画布 | @Reducible (338K) | 24s | **半个同事**：搜索波路径对比可讲路线选择/算法选题 | 需一张地图式网格+两条路径；旁白24s |
| 28 | `intuitive-3d-physics` 直观三维物理演示 | @EugeneKhutoryansky (1.04M) | 24s | **不用**：晶体管电场演示，无对应选题 | — |
| 29 | `kinetic-data-poster` 动能数据海报 | @visualcap (95K) | 24s | **六店·内部**：动能数据海报可作季度销量/结构内部汇报 | 需季度数据（内部）；旁白24s |
| 30 | `stat-chart-race` 动态排行榜赛跑图 | @DataIsBeautifulOfficial (1.41M) | 24s | **六店/半个同事**：排行榜赛跑可做菜品销量榜/年度选题榜，榜位须真实 | 需多期排行数据；旁白24s，数据逐字核 |
| 31 | `ai-risk-creature-fable` 卡通寓言与思想实验动画 | @RationalAnimations (506K) | 24s | **半个同事**：寓言讲激励意外后果，适合管理/规则选题 | 需一个寓言映射；旁白24s |
| 32 | `ai-automation-pipeline` 全自动 AI 工作流引擎 | 原创（无频道原型） | 20s | **半个同事·借机制**：流水线飞轮可讲内容生产流程 | 需流程节点5个；旁白20s |
| 33 | `old-vs-new-workflow` 传统与 AI 效率分屏对比 | 原创（无频道原型） | 20s | **半个同事/六店·内部**：手工vs自动分屏，创作效率或后厨流程内部对比 | 需同任务两条时间线；旁白20s |
| 34 | `prompt-to-profit-loop` 多平台内容分发飞轮 | 原创（无频道原型） | 20s | **半个同事**：一选题多形态分发飞轮，正对半个同事分发策略 | 需五种形态实例；旁白20s |
| 35 | `side-hustle-scoreboard` 商业回报排行计分板 | 原创（无频道原型） | 20s | **半个同事**：回报排行计分板适合副业/选题ROI复盘 | 需同口径成绩单；旁白20s |
| 36 | `api-cost-showdown` 付费订阅与开源成本对比 | 原创（无频道原型） | 20s | **六店·内部/半个同事**：订阅成本拆解适合工具预算复盘，不对外 | 需四笔费用实数；旁白20s |
| 37 | `local-vs-cloud-stack` 云端与本地私有算力对比 | 原创（无频道原型） | 20s | **不用**：云端vs本地算力架构，无对应叙事 | — |
| 38 | `tool-stack-blueprint` 一人团队黄金工具栈蓝图 | 原创（无频道原型） | 20s | **半个同事**：一人工作室工具栈分层，适合创作装备选题 | 需四层工具清单；旁白20s |
| 39 | `branch-hardware-3d` 三维芯片与硬件剖视 | @BranchEducation (2.78M) | 24s | **不用**：芯片剖视，纯硬件科普 | — |

### 04 · Investigations, Scams & True Crime (起底调查、塌房与真实悬案)

| # | 模板（slug / 中文名） | 风格原型 | 时长 | 适合判定+理由 | 需素材与旁白条件 |
|---|---|---|---|---|---|
| 40 | `coldfusion-empire` 暗黑科技与商业纪实 | @ColdFusion (4.9M) | 24s | **半个同事**：暗黑商业纪实机制可讲品牌兴衰，去原型名 | 需一条产业时间线；旁白24s |
| 41 | `vox-halftone` 新闻地形图与荧光批注 | @Vox (12.7M) | 24s | **六店·借机制**：地形图推近+批注可做商圈/到店区位讲解 | 需自有区位图数据；旁白24s，地图不借榜 |
| 42 | `magnates-corkboard` 调查档案软木板 | @MagnatesMedia (1.86M) | 24s | **不用**：证据墙调查风，门店对外禁用调查叙事 | — |
| 43 | `split-timeline-heist` 双线同步逃脱复盘 | @primalspace (1.95M) | 24s | **不用**：劫案双线复盘，题材无关 | — |
| 44 | `sunnyv2-rise-fall` 博主兴衰与数据纪实 | @SunnyV2 (4.4M) | 24s | **半个同事**：创作者兴衰数据纪实适合账号复盘选题 | 需公开数据序列；旁白24s |
| 45 | `aviation-blackbox-radar` 航班雷达与黑匣子复盘 | @MiniAirCrashInvestigation (238K) | 24s | **不用**：空难黑匣子复盘，题材禁用 | — |
| 46 | `fern-3d-crime-room` 三维案件空间还原 | @fern-tv (5.77M) | 24s | **不用**：犯罪现场空间还原，题材禁用；空间剖面借93/100 | — |
| 47 | `ponzi-pyramid-collapse` 三维庞氏金字塔崩塌 | @Explains101 (354K) | 24s | **半个同事**：庞氏崩塌资金流适合防骗科普，六店不沾金融叙事 | 需一笔资金流向链；旁白24s |
| 48 | `dayone-docu-essay` 冷灰线条与单点猩红视觉随笔 | @dayonefilmsofficial (200K) | 24s | **半个同事**：单点猩红随笔适合注意力/睡眠选题 | 需一个日常场景；旁白24s |
| 49 | `aviation-design-chronicle` 电影级三维航空器纪实 | @MustardChannel (2.4M) | 24s | **不用**：航空器纪实剖视，无对应选题 | — |
| 50 | `kento-bento-blueprint` 纸艺卡通案件故事板 | @KentoBento (1.3M) | 24s | **不用**：案件故事板，题材无关 | — |
| 51 | `lemmino-noir-dossier` 极简暗黑悬案档案 | @LEMMiNO (5.8M) | 24s | **不用**：悬案档案风，题材禁用 | — |
| 52 | `epichistory-3d-campaign` 戏剧化三维历史战役 | @EpichistoryTv | 24s | **不用**：历史战役推演，题材无关 | — |
| 53 | `macmave-3d-mystery` 电影级暗夜三维悬疑场景 | @MacMaveStudios (173K) | 24s | **不用**：暗夜悬疑搜救，题材无关 | — |

### 05 · Business, Money & Global Maps (商业拆解、财富逻辑与全球地图)

| # | 模板（slug / 中文名） | 风格原型 | 时长 | 适合判定+理由 | 需素材与旁白条件 |
|---|---|---|---|---|---|
| 54 | `3d-globe-network` 三维全球网络与光缆 | @neoexplains (3.05M) | 24s | **不用**：全球光缆网络，无对应叙事 | — |
| 55 | `geopolitics-chokepoint` 三维地缘地图与航道 | @johnnyharris (6.4M) | 24s | **不用**：地缘航道敏感题材，六店与半个同事均避 | — |
| 56 | `wealth-compounding` 极简商业与复利图解 | @HowMoneyWorks (1.77M) | 24s | **半个同事**：复利图解适合理财思维选题，不承诺收益 | 需本金/年限假设明示；旁白24s |
| 57 | `macro-cycle-clock` 宏观经济齿轮传动图 | @principlesbyraydalio (3.21M) | 24s | **半个同事**：宏观齿轮传导适合经济科普 | 需五环传导链；旁白24s |
| 58 | `rich-vs-broke-cashflow` 双路径现金流图解 | @escaping.ordinary (1.76M) | 24s | **半个同事**：双路径现金流适合家庭财务选题 | 需一份工资两条路径数；旁白24s |
| 59 | `inflation-basket-shrink` 通胀缩水与百元购买力变迁 | @EconomicsExplained (2.9M) | 24s | **六店/半个同事**：购买力缩水可讲菜价/套餐性价比，数据须真实可核 | 需同篮商品今昔价；旁白24s |
| 60 | `spotlight-map-flyover` 聚光灯暗黑地缘故事地图 | @Wendoverproductions (4.92M) | 24s | **六店·借机制**：聚光追踪物流路线可转食材溯源/到店路线 | 需路线节点图；旁白24s |
| 61 | `empire-territory-timelapse` 商业版图扩张延时地图 | @RealLifeLore (7.93M) | 24s | **六店·借机制**：版图扩张延时可讲开店版图，份额数须真实 | 需开店时间线；旁白24s |
| 62 | `battle-map-tactics` 立体战役推演地图 | @KingsandGenerals (3.4M) | 24s | **不用**：战役推演地图，题材无关 | — |
| 63 | `billion-dark-cinema` 暗黑极简财富视觉随笔 | @billioninspire (150K) | 24s | **半个同事**：暗黑财富随笔适合习惯/耐心选题 | 需一个习惯隐喻；旁白24s |
| 64 | `metro-line-growth` 地铁线路年代生长图 | @MetroLiner (69K) | 24s | **六店**：地铁逐站生长图正对到店交通讲解 | 需真实线路站点；旁白24s |
| 65 | `ops-room-track` 战术海空单位航迹推演 | @TheOperationsRoom (1.45M) | 24s | **不用**：海空航迹推演，军事题材 | — |
| 66 | `military-toe-cards` 编制装备卡组图解 | @BattleOrder (540K) | 24s | **不用**：编制装备卡，军事题材 | — |
| 67 | `siege-fortress-diagram` 要塞攻城剖面图解 | @SandRhomanHistory (528K) | 24s | **不用**：围城剖面，历史军事 | — |
| 68 | `naval-convoy-chart` 海战船队航迹图 | @HoH (367K) | 24s | **不用**：海战船队航迹，军事题材 | — |
| 69 | `polity-year-morph` 版图逐年变形地图 | @OllieBye (377K) | 24s | **不用**：疆域逐年变形，政治地理敏感 | — |
| 70 | `empire-rank-timeline` 帝国排行时间轴 | @Cottereau1 (291K) | 24s | **半个同事·借机制**：排行时间轴机制可转品类/城市排行 | 需多期排行数；旁白24s |
| 71 | `border-microcartography` 边界微地理图解 | @WonderWhy (849K) | 24s | **半个同事**：边界微地理冷知识选题 | 需一处边界案例；旁白24s |
| 72 | `geo-puzzle-diagram` 地理冷知识图解 | @KhAnubis (312K) | 24s | **半个同事**：地理冷知识今昔对照选题 | 需两张地图对照；旁白24s |
| 73 | `nation-animated-chronicle` 国家动画编年史 | @Suibhne (686K) | 24s | **不用**：国家编年史版图叙事，敏感 | — |
| 74 | `rise-fall-map-essay` 粗线扁平历史人物与版图叙事 | @HistoryScope (573K) | 24s | **半个同事**：版图交易史叙事适合历史选题 | 需一笔交易史实；旁白24s |
| 75 | `ancient-civ-mapboard` 上古文明地图板 | @EpimetheusHistory (718K) | 24s | **六店·借机制/半个同事**：文明地图板可讲江南/苏杭地域饮食文化源流 | 需地域文化史料核实；旁白24s |
| 76 | `token-senate-diagram` 棋子议政平面图 | @HistoriaCivilis (1.09M) | 24s | **不用**：议会表决平面图，无对应叙事 | — |
| 77 | `flotilla-track-diagram` 舰队航迹作战图解 | @historigraph (530K) | 24s | **不用**：舰队航迹作战图，军事题材 | — |
| 78 | `finance-diorama-3d` 财经历史立体微缩场景与股市叙事 | @DOK_io (10K) | 24s | **半个同事**：财经立体微缩适合商业史选题 | 需一张回执式线索；旁白24s |
| 79 | `polymatter-vector-econ` 低饱和矢量经济图解 | @PolyMatter (1.9M) | 24s | **六店/半个同事**：零售差价拆解可讲团购价差构成，数须真实 | 需一单成本拆分；旁白24s |
| 80 | `realdata-3d-columns` 三维地标高度排队对比 | @RealDatacomparison (529K) | 24s | **六店·借机制**：地标高度排队可转分量/规格尺度对比 | 需同尺度对比物；旁白24s |
| 81 | `bazbattles-war-parchment` 古地图兵推与纹章动画 | @BazBattles (724K) | 24s | **不用**：古地图兵推，军事题材 | — |
| 82 | `eastory-frontline-map` 动态战线与兵团推进地图 | @eastory | 24s | **不用**：战线推进地图，军事题材 | — |
| 83 | `geohistory-map-chronicle` 平面历史版图演变图 | @GeoHistory (1.04M) | 24s | **不用**：疆界演变图，政治地理敏感 | — |
| 84 | `oversimplified-history-stage` Q版卡通趣味历史地图 | @OverSimplified (9.71M) | 24s | **半个同事**：Q版历史喜剧适合趣味历史选题 | 需一场对峙喜剧化；旁白24s |

### 06 · How Things Work & 3D Cutaways (万物原理与三维视觉奇观)

| # | 模板（slug / 中文名） | 风格原型 | 时长 | 适合判定+理由 | 需素材与旁白条件 |
|---|---|---|---|---|---|
| 85 | `blackhole-glsl` 黑洞引力透镜着色器 | @ScienceClicEN (959K) | 24s | **半个同事·借机制**：引力透镜坠落只作科普开场视觉 | 需一个宇宙概念；旁白24s |
| 86 | `exploded-3d` 液冷计算节点三维剖视 | @Animagraffs (2.4M) | 24s | **不用**：计算节点剖视，纯硬件 | — |
| 87 | `kurzgesagt-cosmos` 高饱和扁平矢量科普 | @kurzgesagt (25.9M) | 24s | **半个同事**：高饱和扁平科普适合科学故事，去原型角色名 | 需一个实验动线；旁白24s |
| 88 | `bio-cellular-micro` 三维医学解剖与细胞剖面 | @nucleusmedicalmedia (6.91M) | 24s | **不用**：医学解剖细胞剖面，无对应选题 | — |
| 89 | `wealth-scale-skyscraper` 三维城市尺度对比 | @MetaBallStudios (1.98M) | 24s | **六店·借机制**：量级立方体叠楼可讲销量/份数数量级 | 需真实累计数；旁白24s |
| 90 | `dopamine-brain-spike` 神经通路医学图解 | @Alilamedicalmedia (1.6M) | 24s | **半个同事**：多巴胺通路适合习惯心理选题，非医疗宣称 | 需定性曲线明示示意；旁白24s |
| 91 | `clean-vector-explainer` 极简矢量视觉科普 | @simplyanimatedvisuals (120K) | 24s | **半个同事**：习惯回路极简矢量适合行为科学选题 | 需一条回路图；旁白24s |
| 92 | `motorsport-crash-replay` 赛车事故三维复盘 | @3dcrash (33K) | 24s | **不用**：赛车事故复盘，题材无关 | — |
| 93 | `heritage-architecture-walk` 古迹建筑三维漫游 | @historyin3d (110K) | 24s | **六店·借机制**：古建漫游机制可讲苏杭汇/江南空间与营造 | 需自有空间结构图；旁白24s |
| 94 | `amerra-medical-3d` 三维医疗器官与药理剖视 | @Amerra (389K) | 24s | **不用**：医疗器官药理剖视 | — |
| 95 | `ancient-athens-3d` 古典神庙纯三维重建漫游 | @AncientAthens3D (28K) | 24s | **六店·借机制**：建筑重建漫游可转门店空间导览 | 需空间模型/平面；旁白24s |
| 96 | `astrum-space-odyssey` 深空行星渲染与航天科普 | @astrumspace | 24s | **半个同事**：深空行星科普选题 | 需一条飞掠路线；旁白24s |
| 97 | `cellular-bio-3d` 微距三维细胞与分子生命世界 | @corticalstudios (119K) | 24s | **不用**：细胞分子微观世界 | — |
| 98 | `crash-physics-3d` 三维车辆动力学与碰撞仿真演练 | @need1228 (20K) | 24s | **不用**：车辆碰撞仿真 | — |
| 99 | `evolution-agent-blobs` 进化智能体斑点模拟 | @PrimerBlobs (1.94M) | 24s | **半个同事**：进化模拟适合博弈/合作选题 | 需模拟参数明示；旁白24s |
| 100 | `hoog-3d-monolith` 电影感三维建筑与工程科普 | @Hoog (1.1M) | 24s | **六店·借机制**：可动建筑工程科普可讲场馆/门店结构亮点 | 需结构示意；旁白24s |
| 101 | `lesics-engineering-3d` 高精密三维电机与物理拆解 | @Lesics (6.5M) | 24s | **不用**：电机拆解，纯工程 | — |
| 102 | `science-scale-journeys` 航天与星际尺度三维演进 | @ScienceTime24 | 24s | **半个同事**：星际尺度演进科普选题 | 需尺度阶梯数；旁白24s |
| 103 | `pharma-moa-whiteboard` 药理作用机制白板 | @SpeedPharmacology (933K) | 24s | **不用**：药理白板，医疗题材 | — |
| 104 | `machine-cutaway-3d` 三维机械剖视拆解 | @JaredOwen (4.45M) | 24s | **六店·借机制**：机械剖视可讲后厨/场馆设备原理 | 需设备结构图；旁白24s |
| 105 | `engineering-force-diagram` 工程受力图解 | @TheEfficientEngineer (1.52M) | 24s | **不用**：流体受力公式课堂 | — |
| 106 | `civic-infra-exploded` 市政基础设施爆炸分解动画 | @explodedworks (34K) | 24s | **半个同事**：市政基础设施爆炸图适合城市科普 | 需一层管线图；旁白24s |
| 107 | `structural-load-sketch` 建筑结构受力简图课堂 | @StructuresExplained (46K) | 24s | **不用**：结构力学课堂 | — |
| 108 | `industrial-flow-cutaway` 工业流程剖视动画 | @Jaescompany (263K) | 24s | **六店·借机制**：工业流程剖视可转酿造/熬制工艺流程示意 | 需工艺步骤事实核；旁白24s |
| 109 | `nautical-diagram-cutaway` 航海工程矢量剖视图解 | @CasualNavigation (634K) | 24s | **不用**：船舶剖视图解 | — |
| 110 | `anatomy-orbit-tutorial` 三维解剖环绕教程 | @Anatomyzone (1.4M) | 24s | **不用**：解剖环绕教程 | — |
| 111 | `organ-physiology-anim` 清晰解剖结构与生理过程演示 | @AniMedical-Animations (77K) | 24s | **不用**：生理过程演示 | — |
| 112 | `clinical-procedure-3d` 临床手术／分娩流程 3D | @RMHAnimations (110K) | 24s | **不用**：临床手术流程，医疗题材禁用 | — |
| 113 | `cosmos-ambient-odyssey` 氛围宇宙漫游片 | @SEA (783K) | 24s | **半个同事**：宇宙漫游氛围片适合天文选题 | 需尺度路线；旁白24s |
| 114 | `speculative-ship-systems` 科幻舰体系统剖视 | @Spacedock (480K) | 24s | **不用**：科幻舰体剖视 | — |
| 115 | `canon-ship-turntable` 影视舰船美学转台拆解 | @ECHenry (246K) | 24s | **不用**：影视舰船转台 | — |
| 116 | `globaldata-3d-scale` 纯黑摄影棚级 3D 尺度排队对比 | @globaldata1 (804K) | 24s | **六店·借机制**：黑棚尺度排队可做菜品规格/份量对比 | 需同尺度实物数；旁白24s |
| 117 | `nasa-cosmos-sim` 科学级天体与轨道三维仿真 | @NASAGoddard (1.72M) | 24s | **半个同事**：轨道仿真天文选题 | 需一个天体现象；旁白24s |

### 07 · Mindset, Psychology & Books (认知心理、自律觉醒与拆书)

| # | 模板（slug / 中文名） | 风格原型 | 时长 | 适合判定+理由 | 需素材与旁白条件 |
|---|---|---|---|---|---|
| 118 | `domino-chain-3d` 三维多米诺复利连锁 | @Dominoeffectsimulation (1.86M) | 24s | **六店/半个同事**：多米诺连锁可讲口碑裂变/复利习惯 | 需连锁级数设定；旁白24s |
| 119 | `pareto-80-20-lever` 极简效率与杠杆图解 | @BetterThanYesterday (2.62M) | 24s | **半个同事/六店·内部**：杠杆效率图解适合时间审计 | 需任务占比数；旁白24s |
| 120 | `desktop-stickman-studio` 桌面交互火柴人动画 | @alanbecker (30M) | 24s | **半个同事**：桌面火柴人无对白喜剧适合创作趣事 | 需一个动作 gag；可无旁白 |
| 121 | `mindset-minimal-ink` 极简思维哲理动画 | @abettermind (250K) | 24s | **半个同事**：极简思维动画适合专注力选题 | 需一个日常场景；旁白24s |
| 122 | `stick-qa-history` 火柴人一问一答史 | @HistoryMatters (1.92M) | 24s | **半个同事**：火柴人问答史适合历史冷知识 | 需一问一答史实；旁白24s |
| 123 | `illustrated-civilization-story` 深色网格手绘历史插画 | @OddCompass (412K) | 24s | **半个同事**：手绘历史插画适合考古/文明选题 | 需一个文明谜题；旁白24s |
| 124 | `domain-knowledge-poster` 学科全景知识导图 | @DomainofScience (1.67M) | 24s | **半个同事**：学科全景导图适合拆书/知识谱系 | 需三分支框架；旁白24s |
| 125 | `cgpgrey-stick-logic` 极简黑白火柴人逻辑图解 | @CGPGrey (6.7M) | 24s | **六店·借机制/半个同事**：规则逻辑图解可讲预约/核销规则为什么这样定 | 需规则条文事实表；旁白24s |
| 126 | `schooloflife-vintage-collage` 复古纸面拼贴哲理动画 | @theschooloflifetv (9.82M) | 24s | **半个同事**：复古拼贴哲理适合关系/拆书随笔 | 需一个关系场景；旁白24s |

### 08 · Cinematic Essays & Visual Craft (电影感视觉随笔与先锋美学)

| # | 模板（slug / 中文名） | 风格原型 | 时长 | 适合判定+理由 | 需素材与旁白条件 |
|---|---|---|---|---|---|
| 127 | `quantum-fluid-shader` 流光干涉场品牌视觉 | 原创（无频道原型） | 20s | **六店·借机制**：流光干涉场作PARTYKING/品牌片头视觉 | 需大字标题一句；可无旁白 |
| 128 | `swiss-kinetic` 瑞士国际主义网格排印 | 原创（无频道原型） | 20s | **六店·借机制**：瑞士网格排印作活动海报动效/价目版式 | 需网格文案层级；可无旁白 |
| 129 | `cyberpunk-glitch` 高反差工业故障界面 | 原创（无频道原型） | 20s | **六店·借机制**：故障工业风作PARTYKING开场钩子，餐饮慎用 | 需短文案+卡点；可无旁白 |
| 130 | `liquid-glass-manifesto` 液态毛玻璃与衬线宣言 | 原创（无频道原型） | 20s | **六店·借机制**：液态玻璃镜片作精品菜/器物揭幕 | 需主体一句宣言；旁白20s或无 |
| 131 | `teded-editorial-cutout` 绘本插画与纸艺动画 | @TEDEd (21M) | 24s | **半个同事**：绘本纸艺无对白故事适合自然隐喻 | 需一个自然隐喻；可无旁白 |
| 132 | `sports-telestrator` 赛场定格战术图解 | @Tifo (1.83M) | 24s | **六店·借机制/半个同事**：定格战术图解可讲排队动线/套餐组合走位 | 需一张平面动线图；旁白24s |

## 4. 六店与半个同事选型短名单（从 133 里只留这些）

- **六店直接可用**：6 Bento套餐矩阵、8 前后滑杆、9 三档定价聚光、11 节奏字卡、15 竞猜倒计时、16 长账单逐项、64 地铁到店图。团单解说首选 9+16+6 组合（定价→明细→构成），与 21 §2.6 配方对齐。
- **六店借机制**：1 揭幕、3 手机界面、7 首发路演、41 区位地图、59 购买力、60 路线追踪、61 开店版图、75 地域文化、79 差价拆解、80/116 尺度对比、89 量级叠楼、93/95 空间漫游、100 结构亮点、104 设备剖视、108 工艺流程、118 口碑多米诺、125 规则逻辑、127/128/129/130 品牌视觉、132 动线图解、133 glb示意。借机制须重写场景主体，工作量接近新作，只在选题命中时启用。
- **半个同事**：12/13/14/17/18/19/20/21/31/34/38/44/48/56/58/63/84/87/90/91/99/118/119/120/121/122/123/124/126/131 为主力池，覆盖拆书、习惯、历史冷知识、创作复盘。
- **不用大类**：04 调查起底整类（除44/47/48转半个同事）、05 战争地缘件、06 医疗硬件件、03 开发者件——题材与品牌无关或敏感，不因模板好看而硬套。

## 5. 未核项与边界

- 133 个 demo 只亲读结构（import、舞台配置、旁白与拟音事件表、时长画幅），未逐帧渲染验视觉质量；选定具体模板后须渲染抽帧人眼验（21 §2.4）。
- docs/ 画廊产物、i18n 八语 README、guides 子页未逐个亲读（账本列明计数与原因）；glb 二进制夹具与 demo/assets/orbital-relay.glb 未读（二进制）。
- edge-tts 商用为「无授权证据」结论，非微软书面禁令；若机主要用，须先取得微软书面许可或改付费 Azure 通道并报批。
- 本体未装未运行：依赖 three+playwright-core、本地 Chrome、ffmpeg、Python（numpy/scipy）；装机属另行确认事项。
