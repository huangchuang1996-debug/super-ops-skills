# Remotion Skills 官方14技能深度库（super-video-gen references/20）

> 来源：github.com/remotion-dev/skills（10,659星，2026-12-28更新，仓由主仓 packages/skills 生成、直改会被发布管线覆盖）README+14技能正文，与本地同名技能（version 4.0.547）逐个对照亲读，2026-12-31。提炼不照抄。引擎本体见19号，本件讲技能链怎么用、每件读了什么、原子落哪。
> 红线：技能仓同受 Remotion License 约束；六店主体大概率>3人，商用出片前报批买证或走 HyperFrames。技能正文里的 npx 命令多会联网下载包/浏览器，未经报批不执行；本机包 4.0.545 登记、未通出片（19号§2）。

## 1. 选型判据（技能链总览）

官方定位三路：agentically（让 agent 做片）、interactively（Studio 像剪辑软件改）、programmatically（代码即视频）；自动化三型：设计系统资产库、批量渲染、应用/SaaS。本队只在19号§1三问通过时启用整链，否则只借方法（动效纪律/字幕形态）落 HyperFrames。

| 阶段 | 技能 | 一句话职责 |
|---|---|---|
| 路由 | remotion-best-practices | 总入口，分发到其余13件 |
| 建项 | remotion-create | 脚手架新工程/新合成 |
| 写码 | remotion-markup | React 标记与动效最佳实践（最厚） |
| 可编辑 | remotion-interactivity | 让图层在 Studio 可选可改 |
| 预览 | remotion-studio | 开 Studio 预览 |
| 导出 | remotion-render | 渲染视频/静图/OTIO |
| 字幕 | remotion-captions | 转写/显示/导入字幕 |
| 组件 | remotion-elements | 装可复用 Element 组件 |
| 地图 | remotion-maps | 五种地图技法 |
| 媒体 | remotion-multimedia | Mediabunny 浏览器媒体处理 |
| 应用 | remotion-saas | Player/云渲染/模板选型 |
| 查档 | remotion-docs | 搜官方文档当前 API |
| 许可 | remotion-license | 许可证信息与购买入口 |
| 升级 | remotion-upgrade | 同版升级包与技能 |

安装三路（报批后）：工程内 `npx remotion skills add`；无工程 `npx skills add remotion-dev/skills`；GitHub CLI `gh skill install remotion-dev/skills`；新建工程 `create-video --skills` 全装。本地14件已全装（另社区4件），不重复装。

## 2. 安装/环境纪律

- 技能是文本不是运行时：装了技能≠能渲染；动手前核工程、包版本、浏览器、许可证四件。
- 版本对齐：技能标注 4.0.547，本机包 4.0.545 登记，小版本差可能缺新命令（如 elements add-library 需≥4.0.547、elements use 需≥4.0.543）；命令不识别先查版本再谈升级，升级报批。
- 联网闸：docs 搜索、elements 抓库、create 脚手架、upgrade、render 下浏览器全联网；离线/未批时只读本地正文与子文件。
- 凭据闸：docs 技能内嵌搜索 key 不复述不外传不挪用；license 技能涉结账不触发；Mapbox/MapTiler key、license key 不索要不保存。

## 3. 14技能逐个深读（读了什么+核心参数+原子）

### 3.1 remotion-best-practices（路由，123行+62个子文件包）
- 读了：分发规则全表——做新片→create、写标记→markup、组件→elements、地图→maps、浏览器媒体→multimedia、抠像→markup、字幕→captions、SaaS→saas、查 API→docs、许可→license、升级→upgrade；Studio 打开时机与 Cursor/内嵌浏览器/无浏览器三开法；render 只在明确要求时；保留用户手改、发现意外改动不覆盖先问。
- 原子：路由表、Studio 三开法（含 --no-open 后开打印 URL 并验预览加载、/<composition-id> 直达、WebMCP 登记）、明确要求才渲染、用户改动保护。落19号§5/§7，本件§4流水线。

### 3.2 remotion-create（79行）
- 读了：脚手架分流（空目录 `.`、非空建子目录、.DS_Store 可删而 .env/.git 不可）、装依赖失败补 npm i、先开 Studio 再写码、设计前读 video-layout 与 compositions、时间线片读 video-editing、多场景读 multi-scene、Tailwind 按需。
- 原子：目录卫生判定、先预览后构建、片型分流阅读单。落19号§2/§7。

### 3.3 remotion-markup（337行+35子文件，最厚）
- 读了：通则（useCurrentFrame 最小订阅、fps 表达式上节点、禁 CSS/Tailwind 动画、Easing.bezier/spring、interpolate 内联、scale/translate/rotate 独立属性、perceptual-scale）；资产 public/+staticFile；媒体组件新口径（@remotion/media 的 Video/Audio、CanvasImage、AnimatedImage）；子文件索引全表：3d、arabic-text（RTL 按词动画、连字不拆）、audio、audio-visualization（频谱/波形）、calculate-metadata、color-correction、compositions、connected-compositions、cropping、effects、embedding-videos、ffmpeg、gifs、google-fonts、html-in-canvas、images、light-leaks、local-fonts、lottie、measuring-dom-nodes、measuring-text（测字防溢出）、motion-blur、multi-scene-video、parameters（Zod 参数化）、sequencing、sfx、silence-detection、text-highlights（荧光/圈注/划线/框）、timing、timing-props、transitions、video-editing、video-matting（@remotion/video-matting 生成前景层）；effects 七族清单与可挂组件白名单；npx remotion add 加包纪律；视觉检查 Studio/抽帧二路。
- 原子：上述全部，落19号§3参数表/§6/§7；测字、静音检测、抠像、RTL 为易漏原子单列登记。

### 3.4 remotion-interactivity（346行）
- 读了：默认可编辑原则（外部数据/逐帧计算才留程序化并告知用户；自写文案不是外部数据）；编辑单元先于轨道（timeline-structure）；schema 字段类型表（string/number/boolean/color/enum/array/asset/font-family/font-weight/transforms/uv-coordinate/svg-path/remotion-captions/hidden，keyframable 标注，dot notation，default+description 必备）；内置片段 textSchema/backgroundSchema/borderRadiusSchema/borderSchema/captionsSchema/childrenSchema（children 与 text 分工、嵌套子级只读、text-content 已弃用）；Interactive.* 元素（Img/Video 本身可交互）、内联文案、硬编码 name、内联样式禁展开/常量/数学；interpolate 内联且输入域只许 frame 与 fps/durationInFrames/width/height 的有限运算；Interactive.Path+interpolatePaths 形变（弃用 interpolatePath）；元数据内联回写（id 字符串字面量、defaultProps 内联对象、无类型断言、calculateMetadata 只算动态）；effects 内联；自定义组件可交互化入口。
- 原子：可编辑纪律全套。落19号§3/§7；六店模板若买证，店员改字改价靠这套。

### 3.5 remotion-studio（34行）
- 读了：能跑就开、Cursor 不加 --no-open、内嵌浏览器加 --no-open 并验加载、已运行打印 URL 退出；旗标 --log/--port/--force-new。
- 原子：预览时机与旗标表。落19号§5。本地补注原子：Studio 能打开≠成片合格，交付以渲染帧核对。

### 3.6 remotion-render（95行）
- 读了：自带浏览器纪律（HtmlInCanvas 依赖其 API，不擅自换浏览器）；render 必传 id（compositions 列 id）；--props 内联/文件双路浅合并；license-key/free-license/--is-production=false 计量；still；--frames 图序列命名补零与 --image-sequence-pattern；透明视频专路；OTIO 导出（保留可编辑片段、预渲染不支持元素、仅明确要求）。
- 原子：渲染命令全套。落19号§5/§8。

### 3.7 remotion-captions（56行+3子文件）
- 读了：Caption JSON 形态为唯一中间格式；三分流 transcribe/display/import-srt；完成后回 best-practices 开 Studio。本地实操原子：无运行时走 ffmpeg 抽音+faster-whisper+人工校对、逐词动效 ASS/ffmpeg+PIL、30秒样片先行、听不清标[听不清]、烧录+侧挂双留、whisper-webgpu 无 GPU 不成立、captions 包函数本机实跑 PASS 登记。
- 原子：形态+分流+本地替代链。落19号§6；字幕主线仍 super-video-subtitle。

### 3.8 remotion-elements（107行）
- 读了：Element=可复用 React 组件，安装即拷源码归用户可改可组合；库皆平等、任意站可为库，库清单与 Markdown 索引（/llms.txt 或 .md）；add-library 写 remotion.config.ts（无 config 先建、已存在无操作、--display-name、版本门槛）；use 四步清单（拿 Element 页 URL→--dry-run 看文件/包/资产→--yes 安装落 .element.tsx+public 资产+帧0插入→适配预览）；异常分流（No Element found 查 application/vnd.remotion.element+json、多 Element 加 --element、列 id 时选合成、命令不识别查版本、文件冲突 --overwrite 须用户同意）；第三方源码只装可信源。
- 原子：dry-run 先行与信任闸。落本件§4；六店统一标题/价签/字幕样式可建自有 Element 库（买证后）。

### 3.9 remotion-maps（46行+五技法子目录）
- 读了：按镜头选一技法只读其 TECHNIQUE.md、技法目录自包含可删；static-map（卫星图+Img 叠动画）、Mapbox（需 key、样式好、地球仪+3D建筑）、MapLibre（免 key、无3D建筑）、MapTiler（标注贴地理要素）、CesiumJS（地形飞越/飞行模拟视角）。
- 原子：五技法选型。落19号§3/§12；key 与底图版权闸本地补注。

### 3.10 remotion-multimedia（25行+3子文件）
- 读了：Mediabunny 浏览器媒体库定位（llms.txt 总览）；三子文件 get-audio-duration/get-video-dimensions/get-video-duration。本地原子：ffprobe 替代口径、mediabunny Node 实跑 PASS 登记（时长/尺寸与 ffprobe 互核）。
- 原子：浏览器内取元数据/裁剪路线登记；本地默认 ffprobe。

### 3.11 remotion-saas（40行+3子文件）
- 读了：表单接渲染到复杂编辑器的谱系；framework.md 模板/框架选型；player.md 嵌入预览；rendering.md 客户端 vs 服务端与 Lambda/Vercel/Cloudflare/Express 选型；Vue/Angular/Svelte 桥接文档入口。
- 原子：应用化选型单。落19号§5；本队无 SaaS 需求只登记，云账号费用报批。

### 3.12 remotion-docs（52行）
- 读了：Algolia 索引搜文档（内嵌 key 不复述）、任意文档 URL 加 .md 取 Markdown 省 token、工作流搜→选→抓→按当前文档实现不凭记忆。
- 原子：先查档后写码纪律+.md 抓取法。联网闸与 key 纪律见本件§2。

### 3.13 remotion-license（23行）
- 读了：只有三外链（license/faq/terms）+购买页；README 补注经 MCP 可建项目/开 Stripe 结账/管成员（付费动作不触发）。本地原子：离线不凭记忆断言、区分免费条件/规模门槛/商用范围并注查核日期、买证报批不代购不索 key。
- 原子：许可查证法。落19号§8判定表（2026-12-31官网核）。

### 3.14 remotion-upgrade（36行）
- 读了：先看 manifest/lockfile 定包管理器与 workspace、保留无关改动；有 CLI 跑 remotion upgrade（连带工程内技能）跳过手工；无 CLI 手工全包同版 exact+查 @remotion/studio 依赖对齐 zod/mediabunny/@huggingface/transformers（@mediabunny/* 跟 mediabunny 版）+更新 lockfile；技能用 npx skills update 十四名单 --yes；查 manifest/lockfile diff+remotion versions 复核；releases 看 changelog 汇总变化。README 口径：升级包时已装技能不变（与正文连带更新口径并存登记，以实跑为准待核）。
- 原子：同版升级全流程。落19号§2。

## 4. 标准流水线（技能链串联）

1. best-practices 路由定片型→create 建项（或既有工程跳过）→studio 先开预览。
2. markup 写场景+interactivity 标记可编辑（新码默认）→elements 引入统一组件（dry-run 先行）→captions/maps/multimedia 按需插入。
3. docs 随查随用（API 不凭记忆）；license 在商用出片前过闸（19号§8）。
4. render 抽帧质检→明确要求才全量渲染/OTIO；upgrade 定期同版维护，不在交付期升级。
5. 每步留痕：用了哪件技能、哪条改变做法，交付回报写明（团队约定）。

## 5. 核心 API/参数速查（技能层）

| 技能 | 关键命令/参数 |
|---|---|
| create | create-video --yes --blank --no-tailwind [.|目录]；--skills 全装技能 |
| studio | remotion studio [--no-open][--port][--log=error/warn/info/verbose][--force-new] |
| render | remotion render <id> out.mp4 [--props][--license-key][--is-production=false][--frames][--image-format]；remotion still --frame --overwrite；remotion compositions |
| elements | remotion elements add-library <url>[--display-name]；elements use <url> --composition <id> --dry-run/--yes[--element][--overwrite] |
| markup | remotion add @remotion/<pkg>；interpolate/spring/Easing/Sequence/Series/staticFile |
| interactivity | Interactive.Div/Svg/Path、InteractivitySchema、textSchema 等片段、interpolatePaths |
| captions | Caption JSON、parseSrt/serializeSrt/serializeVtt、createTikTokStyleCaptions |
| upgrade | remotion upgrade；remotion versions；skills update <十四名单> --yes |
| docs | 文档 URL+.md；Algolia 索引搜索（联网） |
| saas | Player、renderMediaOnLambda、Vercel/Cloudflare/Express/客户端渲染 |

## 6. 常见坑排查（技能层）

| 症状 | 根因 | 修法 |
|---|---|---|
| 照技能命令跑就联网装包 | 技能文本≠运行时，npx 拉包/浏览器 | 先核工程与报批，离线只读正文 |
| 命令不识别 | 本机包版本低于技能门槛 | 查版本（elements 两门槛），升级报批 |
| Studio 里图层选不中改不了 | 未按 interactivity 结构写（抽变量/展开样式/常量） | 内联文案样式 interpolate、命名、schema 暴露 |
| Element 装不上 | URL 是 Markdown 文档非 Element 页/无 payload | 取文档内 Element page URL，查 json link，实在不行按其 shadcn 说明 |
| 字幕词粘连 | 英文前导空格分隔假设套中文 | 中文预切词实测分页参数 |
| 转写跑不动 | whisper-webgpu 需 GPU | 本地 faster-whisper 主线替代 |
| 升级后怪错 | 混版/辅助包未对齐 | 全包同版+studio 依赖表对齐+versions 复核 |
| 凭记忆写 API 出错 | 版本迭代快（周更） | docs 查当前页+.md 原文 |
| 误触发付费 | license MCP 结账、云渲染、OpenAI 转写 | 付费动作一律报批闸前停 |

## 7. 质检清单

- [ ] 路由正确：片型与所用技能对应，回报写明实际用了哪件
- [ ] 版本：技能标注版与工程包版差登记，命令门槛满足
- [ ] 可编辑：新 markup 图层在 Studio 可选可改（或已告知程序化部分）
- [ ] 预览：Studio 打开且合成预览加载，非只开空壳
- [ ] 渲染：明确要求才渲，抽帧先行，license 口径正确
- [ ] 第三方：Element/底图/字体来源可信且授权核过，dry-run 清单留痕
- [ ] 凭据：key 未索要未保存未入日志，结账未触发

## 8. 与生成式视频/HyperFrames 分工

- 技能链只管代码层：字/价/字幕/版式/批量；画面本体生成式或实拍出，混剪作资产层。
- HyperFrames 默认承接单条包装；Remotion 技能链在批量工厂/Studio 改版/OTIO/Lambda 判据成立且买证后启用（19号§1/§9）。
- 社区件 remotion-to-hyperframes 为单向移植桥：lint 分 blocker（useState/useEffect 有依赖/async calculateMetadata/第三方 UI 库→拒译荐 interop）/warning（lambda 配置/delayRender/hook→丢弃登记）/info；API 映射表按主题加载（parameters/sequencing/timing/media/transitions/lottie/fonts）；HF 产物单 paused GSAP timeline 注册 window.__timelines；验收 SSIM 对基线（上游 T1 0.974/T2 0.985/T3 0.953、阈值 0.95/0.95/0.90，2026-04-27上游数据本机未复测），双渲须同像素格式（png+bt709）否则差 0.05 是编码差；缺口写 TRANSLATION_NOTES。新建不走移植，移植只在机主明确要求迁源时。

## 9. 许可证规模判定与报批（技能层闸门）

- license 技能只给查证入口不给结论；结论以官网当期原文+19号§8表为准并注日期。
- 触发点：首次商用出片、批量自动化上线、Player 嵌入、买席/续费、5.0 升级（承包商计数/遥测强制拟变）——每触发先报批。
- 报批单要素：主体总人数、Creators 席数或 Automators 月渲染量预估、月费、HyperFrames 替代成本对比。批前评估样片 is-production=false。

## 10. 五品牌六店配方（技能链版，事实待核）

- 批量团购图视频：create 建六店模板工程→markup 参数化组件→interactivity 暴露店名/价格/有效期字段供改版→render still 批量图+短视频；事实表填数待核。
- 价格动画模板：markup 数字滚动+text-highlights 划线→elements 沉淀为自有 Element 库六店共用→studio 逐店预览改色。
- 字幕视频：captions 形态接字幕主线 JSON→markup 逐词高亮→render 烧录+侧挂双交付；菜名价格人工校。
- 直播切片包装：markup video-editing 时间线结构（每片段独立 JSX 节点）→关键词聚焦包装→render 竖版；授权声明留痕。
- 到店路线：maps static-map/MapLibre 免 key 先行，底图授权核后用。
- 活动字卡：PARTYKING 独立主题与餐饮五店分开，elements 库分品牌命名空间。

## 11. 本地旧技能原子清单（18件=官方14+社区4）

- 官方14件原子见§3逐件（best-practices/create/markup/interactivity/studio/render/captions/elements/maps/multimedia/saas/docs/license/upgrade），独有原子全并入本件与19号对应节。
- remotion-motion-graphics（社区）：十铁律（禁 linear、2-3属性同入、stagger 3-6帧、退场快、五层栈、Ken Burns、呼吸、fps 派生、theme 单点、抽帧回看）、场景节奏 HIT-hold-build、theme.ts/motion-patterns/design-rules 引用、headless_shell 兜底、em 间距/emoji/SFX 合成坑→19号§7/§10。
- remotion-marketing-video（社区）：script.ts 事实源、tokens/SCENE/TOTAL/SCENE_START、kinetic captions、spring 四预设、双画幅 context、scale 泄漏、超采样、edition/theme 变体、remotion-bits 先搜后写、真实 UI 入片 shim 法→19号§4/§7/§10。
- remotion-mashup-video（社区）：Clip/Caption/FocusConfig 数据结构、TransitionSeries+fade 子路径、关键词聚焦暗角放大标签、s 自适应、双语字幕、legacy-peer-deps/cache 坑、时长重叠纠正→19号§3/§12。
- remotion-to-hyperframes（社区）：移植触发/禁区、lint 三级、API 映射、SSIM 验收、TRANSLATION_NOTES、AGPL-3.0 登记→本件§8。
- 去重留痕：18件共有的本机补注（未装口径演进、HyperFrames 默认、不联网装包、key 纪律）合并为本件§2+19号红线一处，旧「未装」以 tail60h-C/第145波纠正后口径为准（包实存、未通出片）；官方正文与本地补注冲突时以本地实测登记为准并标注。

## 12. 仍缺口

- 14件子文件（markup 35件、maps 五技法、captions/saas/multimedia 子件）只读索引与关键件，未逐字全读，细节以用时查原文为准。
- 本机出片未通、Studio 可视编辑未验、Element 实装未验（均卡浏览器下载/报批）。
- upgrade 技能「连带更新技能」与 README「技能不变」口径冲突待实跑核。
- 5.0 许可证与遥测落地、中文 captions 分词、Lambda 成本均待报批后实测。
