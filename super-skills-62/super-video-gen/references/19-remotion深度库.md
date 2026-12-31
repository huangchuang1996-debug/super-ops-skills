# Remotion 深度库（super-video-gen references/19）

> 来源：github.com/remotion-dev/remotion（约82k星，2026-12-30更新，4.0.x周更）+ remotion.dev 官方文档（license/faq、license/pricing、5-0-migration、lambda/rendermediaonlambda、passing-props、schemas、media/audio）+ 本地18个 remotion-* 旧技能亲读提炼，2026-12-31。提炼不照抄。
> 红线先行：Remotion License 非开源（source-available）。免费=个人（可商用）/营利组织总人数≤3/非营利/仅评估；超限须 Company License。**五品牌六店主体大概率>3人，商用出片前必须报批买证或改走 HyperFrames，禁止默认免费商用。** 本机登记：motion-libs 内 4.0.545 包实存、另一处 4.0.550 隔离环境登记，渲染浏览器未 ensure、未通出片验证（15号文件§8）；装机/下载浏览器/买证均先报批，不自装不付费。

## 1. 选型判据（何时才轮到 Remotion）

| 需求 | 判定 |
|---|---|
| 单条标题字/价签/字幕包装 | 不用。HyperFrames/ffmpeg 默认，零许可证风险 |
| 同一模板×六店×多菜品批量变体（改数据即改片） | Remotion 强项：props 参数化+批量渲染，值得评估买证 |
| React 组件资产复用（已有前端组件库要进视频） | Remotion 独有优势，HTML 路线要重写 |
| Studio 可视化改字改色、非程序员调版 | Remotion interactivity 标记后可视编辑，HyperFrames 无等价 |
| 导出可编辑时间线给剪映/PR/达芬奇续编 | Remotion OTIO 导出（预渲染不支持元素），独有 |
| 云端分布式渲染赶时效（Lambda 分片并行） | Remotion Lambda 独有；本地批量够用则不必 |
| 写实画面/人物/食欲感镜头 | 都不用代码引擎，生成式视频/实拍出画面，代码只叠字 |
| 一次性创意短片、强叙事剪辑 | 生成式+人工剪辑，代码模板反而僵 |

- 一句话：Remotion 是「视频工厂」不是「视频画笔」；重复次数×变体数够大、且买证报批通过，才启用。
- 启用前三问：①变体量是否≥同模板10条以上？②事实字段（价格/有效期）是否已结构化成表？③许可证报批是否通过？三问缺一先走 HyperFrames。

## 2. 安装/环境（报批后才执行，本节只登记）

- 前置：Node.js（create-video 声明最低18；5.0拟最低16为核心包口径，以当期文档为准）、Git；脚手架 `npx create-video@latest --yes --blank --no-tailwind <目录>`，空目录可 `.`，非空目录建子文件夹；.env/.git 不是可删杂文件。
- 加包用 `npx remotion add @remotion/<pkg>`（自动对齐版本），适用于 @remotion/*、mediabunny、zod、@huggingface/transformers；手工装必须 `--save-exact` 且 remotion 与全部 @remotion/* 同一版本，混版是第一大坑。
- 渲染依赖自带 Chromium Headless Shell，首次渲染联网下载；官方建议用自带浏览器（含 HtmlInCanvas 所需 API 与修复），不擅自 `--browser-executable` 换录屏浏览器。沙箱/离线环境下载失败才考虑指定本地 headless_shell（全量 Chrome 可能报 Old Headless 已移除）。
- FFmpeg：新版缺失时自动下载副本；本地已有 ffmpeg 时优先探构建能力（15号§7）。
- 升级：`npx remotion upgrade`（连带更新工程内技能）；无 CLI 时手工全包同版+对齐 zod/mediabunny 等辅助包版本（查 @remotion/studio 依赖表）；升后 `npx remotion versions` 复核。旧工程（4.0.409及以前）有 Studio 安全漏洞登记，升级优先。
- 本机现状（2026-12-31登记，未复测）：不在 PATH、全局 npm 空；~/workspace/agent-workflow/motion-libs 有 cli/remotion/captions/paths 4.0.545+mediabunny 1.66+react 19.3.1，最小 composition bundle PASS，captions parseSrt/serializeSrt/createTikTokStyleCaptions 实跑 PASS，mediabunny 取时长/尺寸 PASS；transitions/lucide-react/create-video/whisper-webgpu 缺失。不得声称可出片。

## 3. 核心模型与 API 参数表

心智模型：视频=帧号的纯函数。每帧渲染 React 组件一次，帧 0..durationInFrames-1；同帧同 props 必同画面，故可分片并行、可逐帧质检、可批量变体。禁 CSS transition/animation、Tailwind 动画类、定时器、Date.now、未播种 Math.random——它们不随帧号走，渲染必闪烁/错位。

| API | 作用 | 关键参数/纪律 |
|---|---|---|
| registerRoot + Composition | 注册可渲染视频 | id 唯一（字母数字连字符，CLI 渲染目标）、component、durationInFrames、fps、width、height、defaultProps、schema、calculateMetadata；元数据内联字面量不抽变量（Studio 回写） |
| Still | 注册静图（封面/团购图） | 同 Composition 元数据纪律；批量图走 still 不走 render |
| useCurrentFrame() | 当前帧（Sequence 内相对帧） | 放最小组件内订阅，避免整场景每帧重渲；跨时序边界抽组件保留帧坐标 |
| useVideoConfig() | fps/durationInFrames/width/height | 秒→帧一律 `秒*fps` 写在 JSX 节点上（如 trimBefore={4*fps}），禁魔术帧数，改 fps 不串 |
| interpolate(frame,[in],[out],opts) | 帧区间映射值 | extrapolateLeft/Right 默认 extend 必须显式 clamp；easing 用 Easing.bezier/spring/in-out；scale 动画加 output:'perceptual-scale'；内联在 style 里才可 Studio 编辑 |
| spring({frame,fps,config}) | 物理弹簧 0→1 | config damping/stiffness/mass/overshootClamping；damping200=无过冲平滑，20+stiffness200=利落，8=弹跳，15+stiffness80+mass2=厚重；delay 用 frame-delay；durationInFrames 拉伸到定长 |
| Easing | 缓动族 | bezier(x1,y1,x2,y2)、in/out/inOut(cubic/quad/exp/sin)、Easing.spring({damping})；禁 linear（进度条除外） |
| Sequence | 延时/截断/分层 | from、durationInFrames、layout、premountFor、name；子级帧号归零；from 可省=0 |
| Series / Series.Sequence | 顺序串联场景 | offset 负数=与上一段重叠；仅最后一段可 Infinity；总长=各段和（TransitionSeries 要减转场重叠） |
| TransitionSeries + presentations | 场景转场 | fade 须子路径导入 @remotion/transitions/fade；linearTiming/springTiming 定时长；总长=sum-转场数×转场帧 |
| AbsoluteFill | 全屏堆叠层 | 背景/内容/遮罩分层；背景用 inset:0+object-fit:cover 不写死像素宽 |
| staticFile() | public/ 资产引用 | 资产一律放 public/ 经 staticFile，禁裸字符串路径/require 媒体 |
| delayRender/continueRender | 异步加载闸 | 字体/数据/图片未就绪先 delay，失败要取消并报错，禁无限等待 |
| calculateMetadata | 动态时长/尺寸/props | 只算动态部分；静态值留 Composition；5.0 起 props 不合法直接渲染失败（4.0 只警告） |
| interpolateColors | 颜色插值 | 品牌色渐变/状态色过渡 |
| random(seed) | 确定性随机 | 必须播种，粒子/抖动可复现 |

媒体组件（新口径优先 @remotion/media，旧 Html5* 为兼容层）：

| 组件 | 用途 | 关键 props |
|---|---|---|
| Video（@remotion/media） | 嵌入视频 | src、trimBefore、durationInFrames、from、volume、playbackRate、loop、muted、objectFit（prop 非 style）、effects |
| Audio（@remotion/media） | 嵌入音频 | src、trimBefore（源帧）、durationInFrames、volume（数值；逐帧用 useCurrentFrame+interpolate 算，不推荐回调）、playbackRate、preservePitch、loop |
| CanvasImage / Img | 图片 | CanvasImage 支持 effects；Img 本身可交互；裸 img 会闪黑帧禁用 |
| AnimatedImage / @remotion/gif | GIF/APNG/WebP/AVIF | 非 Chrome 环境用 @remotion/gif 的 Gif |
| OffthreadVideo（旧口径） | 离屏解码视频 | 社区技能主张视频资产一律用它；与新 Video 选型以当期文档+实测为准，登记待核 |

- 音量纪律：0-1 为默认域；淡入淡出/人声闪避（ducking）用 interpolate 逐帧算；多条 Audio 自动叠加；Safari 限制（volume 恒1、WebAudio 与 playbackRate 冲突）只影响 Player 预览，渲染以服务端为准。
- 变速：playbackRate 0.5=慢一倍、2=快一倍；倒放不支持；极端倍速 Chrome 抛错（<0.0625 或 >16 登记）。
- 字体：Google Fonts 用 @remotion/google-fonts/<Family> 的 loadFont（传 weights+subsets）；本地字体用 @remotion/fonts loadFont+staticFile；字体必须首帧前加载完（delayRender 闸），否则首帧回退字体；全工程一个共享字体模块只导入一次；中文商用字体授权另核，不默认免费。
- 效果 effects：@remotion/effects 内置色调/模糊/光影/扭曲/纹理/边缘/像素化七族（brightness/curves/lut/vignette/glow/blur 等）；只挂支持 effects 的组件（Img/CanvasImage/Video/Gif/shapes 等），普通 div 包 HtmlInCanvas 再挂；调色走 colorCorrection/levels/curves/.cube LUT。
- 3D：@remotion/three + React Three Fiber 嵌 Three.js；WebGL 渲染须 --gl=angle 否则可能空白无报错（5.0 拟默认 angle+swangle 回退）。
- Lottie：@remotion/lottie 嵌入，加载等待/报错取消渲染（桥接见15号§4）。
- 地图：五技法 static-map（卫星图+Img 叠动画）/Mapbox（需 key）/MapLibre（免 key 无3D建筑）/MapTiler（标注贴地理要素）/CesiumJS（地形飞越）；按镜头只选一。
- 路径：@remotion/paths interpolatePaths 形变、evolvePath 描边生长；5.0 起 getPointAtLength 超界返回 null 须处理。

## 4. 参数化与批量（六店变体的命门）

- props 契约：组件 React.FC<Props> + Composition defaultProps（必填，预览与兜底）；inputProps 必须 JSON 可序列化，浅合并覆盖 defaultProps（顶层键整值替换，嵌套对象不深合并——批量表设计避开深嵌套或整对象传入）。
- Zod schema：`npx remotion add zod`（+@remotion/zod-types 的 zColor/zTextarea/zMatrix）；schema 挂 Composition，顶层必须 z.object；4.0.516 起无 schema 也能从 defaultProps 推断基础控件，schema 只在需校验/约束/选项/说明时加；渲染前校验合并后 props，4.0 不合法警告照渲、5.0 直接失败——批量前先自校验别等渲染。
- 传参三路：CLI `--props='{...}'` 或 `--props=./props.json`（文件路更稳，避开 shell 引号坑）；服务端 renderMedia/renderMediaOnLambda 的 inputProps（selectComposition 与 renderMedia 两处都要传）；GitHub Actions workflow_dispatch 手工对齐。
- 批量流水线：bundle() 只跑一次得 serveUrl 复用，循环 selectComposition+renderMedia 换 inputProps 与输出路径；贵的是打包不是渲染。CSV/飞书表一行一变体，列名=prop 名，字符串转数值在入参前完成，schema.parse 先行拦截坏行。
- 动态时长：calculateMetadata 从 props 算 durationInFrames（如每菜品2秒），selectComposition 先解析再渲。
- 命名与留痕：输出名含店/日期/画幅/变体键；渲染清单（props 快照+版本+结果）留痕；失败重试不覆盖已交付文件；同 props 重渲应逐帧一致，抽查不一致先查随机/时钟/网络资产。

## 5. 渲染 CLI 与云渲染参数表

| 命令/参数 | 用途 | 纪律 |
|---|---|---|
| npx remotion studio [--no-open] [--port] [--log] [--force-new] | 预览/可视编辑 | 项目能跑就先开 Studio 再写码；已运行则打印 URL 退出；具体合成 /<composition-id> |
| npx remotion compositions | 列合成 id | render 必传 id，无 id 进交互选择器、非交互终端直接失败 |
| npx remotion render <id> out.mp4 | 渲染视频 | 仅用户明确要导出才渲，预览优先；--props、--codec h264、--crf 17（高质量14）、--scale、--concurrency、--image-format、--color-space bt709、--x264-preset、--pixel-format yuv420p、--gl=angle（WebGL） |
| npx remotion still <id> out.png --frame=N --overwrite | 单帧静图/质检抽帧 | 改动后先抽关键帧看；忘 --overwrite 会看旧图 |
| render --frames=0,30,90 --image-format=png | 多帧图序列 | 文件名 element-[frame] 补零，列目录确认不猜名；--image-sequence-pattern 改式 |
| --license-key / free-license | 许可证计量 | 公司证每次渲染传 key；免费资格传 free-license；空值非法；测试渲染 --is-production=false 不计费；key 不索要不保存不入日志 |
| 透明视频 | 带 alpha 导出 | 走 transparent-videos 专门流程（codec/像素格式配套），不拿 mp4 硬凑 |
| OTIO 导出 | 可编辑时间线 | 仅用户明确要续编时；保留可编辑片段、不支持元素预渲染 |

- 超采样交付：交付版 --scale=2 渲染后 ffmpeg Lanczos 缩回+BT.709 标记+faststart，治旋转/细描边/WebGL 锯齿；草稿 1x。横竖版分别注册合成原生渲染，禁裁切冒充。
- Lambda（@remotion/lambda）：renderMediaOnLambda 分片并行，framesPerLambda（最小5、最多200函数）/concurrency（≤200）/chunks（4.0.542 起自定义不等分片，贵段切短）三选一互斥；getRenderProgress 查进度；estimatePrice 预估（不含 S3 与许可证费）；部署链=装包→IAM 策略/角色/用户（命名有严格要求）→deploy function+site→quotas 查并发→render；内存上限10GB、磁盘5.0默认10240MB；官方示例成本量级：Hello World 约$0.001、1分钟约$0.017-0.021、10分钟HD约$0.103-0.108（2048MB/us-east-1/旧版实测，登记待复核）；冷启动1-3秒/函数，分片太细反噬。
- 其他云路：Vercel/Cloudflare/Express 自托管/浏览器客户端渲染（web-renderer，CSS 支持子集、Html5Audio 不支持、遥测默认开且不可关登记）；选型见20号 saas 技能。云账号与费用一律报批。
- Player：@remotion/player 把预览嵌进 React 应用；Player 嵌入计入 Automators 计量口径（见§8）。

## 6. 字幕（captions）机制

- 数据形态统一 JSON，Caption={text,startMs,endMs,timestampMs,confidence,pageBreakAfter?}；一切来源先转此形态再显示。
- 来源三路：SRT 用 parseSrt（文件放 public/ 经 staticFile）；本地转写 @remotion/install-whisper-cpp（whisper.cpp，须16-bit/16kHz WAV，tokenLevelTimestamps 开逐词时间，toCaptions 转形态）；云转写 @remotion/openai-whisper（付费报批）；新口径另有 @remotion/whisper-webgpu（需兼容 GPU，本机无 GPU 不成立）。
- 铁律：转写在建合成之前完成、JSON 落盘，禁渲染中跑 Whisper（超时且不确定）。
- 分页显示：createTikTokStyleCaptions({captions,combineTokensWithinMilliseconds}) 切页（约1200ms 一页），页含 text/startMs/durationMs/tokens[{text,fromMs,toMs}]；逐词高亮=当前毫秒落入 token 区间；词前导空格是分隔符，中文无空格须按字/词预切并实测，禁照搬英文分词。
- 导出：serializeSrt 往返、4.0.550 起 serializeVtt（WebVTT，grapheme 感知折行）；烧录版与侧挂字幕各留一份。
- 本队分工：字幕主线仍 super-video-subtitle（faster-whisper+人工校菜名价格数字），Remotion captions 只作显示层/数据形态参考；听不清标[听不清]问机主，不猜词。

## 7. 标准流水线（买证/报批通过后）

1. 事实表先行：一店一档字段（店名/菜品/价格/有效期/规则）核实冻结，props schema 与表列一一对应，缺数不填零、未核字段不上画面。
2. 脚本先行：口播/静默叙事写成帧定时 cue 表（script.ts 单一事实源），场景/字幕/音频全读它；文案按竖屏三行内修剪。
3. 脚手架与主题：create-video 建工程，theme/tokens 单点管色板/字体/缓动/spring 预设/fps/场景时长；SCENE 时长表求和得 TOTAL（禁写死），SCENE_START 绝对帧表供背景/chrome 用。
4. 开 Studio 再写码：预览常开，边写边看；新 markup 默认 interactivity 可编辑（见20号）。
5. 场景搭建：持久背景+全局 chrome（进度/品牌标）包场景栈；元素从被替代元素中「出生」变形，禁幻灯片式淡入淡出堆叠。
6. 动效语法：入场 spring 驱动透明+位移、2-3 属性同动、stagger 3-6 帧、退场约10帧快于入场约20帧、首15帧必有运动、90帧内必有新元素、静置>2秒元素呼吸微动、五层栈（背景网格→资产→图形字→调色→颗粒暗角）。
7. 双画幅：16:9 与 9:16 同场景树原生双渲（context 旗标切换布局），竖版字号独立定（非横版缩放），角落锚定/写死宽度/场景中心常量逐项分支。
8. 音频栈：音乐床+音效 cue+人声分层，音量逐帧 interpolate，闪避与淡出写进 cue 表；无音效资产可合成 WAV 小套件（确定性、零下载）。
9. 抽帧质检：still 抽关键帧逐张看（溢出/安全区/层序/对比），像素探针验对齐，长文案版先行预览。
10. 批量渲染：单变体过检后才跑全批；bundle 一次复用；清单留痕；交付超采样版+faststart。
11. 复盘回写：模板/主题/事实表版本冻结存档，改价只改表重渲，不改组件。

## 8. 许可证规模判定与报批（闸门）

| 主体 | 判定 | 费用（2026-12官网登记） |
|---|---|---|
| 个人（含商用）/非营利/仅评估 | Free License，全功能不限量 | $0，渲染传 free-license |
| 营利组织总人数≤3（含一人公司） | Free License | $0 |
| 营利组织总人数≥4，人工做片 | Company License·Creators | $25/席/月，席=做片的人（写码/用 agent/Studio 编辑都算；只收片/评审不算） |
| 营利组织总人数≥4，自动化/批量/Player 嵌入 | Company License·Automators | $0.01/次渲染，$100/月最低（=1万次）；1次=成功生成1个视频/音频/GIF/图序列，静图2026-11起不计，Studio/Player 预览不计 |
| 两者同用 | 合并计量 | 合并最低$100/月，席位费计入 |
| 企业定制 | Enterprise | $500/月起，私享支持/月度咨询/定制条款 |

- 判定看公司总人数不是使用者人数：20人公司1人用也要买证。代理/外包场景双方人数合并计算登记；5.0 拟把承包商计入规模、Company 遥测强制（不报数须另行约定交付），落地前复核原文。
- 本队判定：五品牌六店经营主体大概率≥4人→默认按需买证处理。报批单须写明：主体人数口径、Creators 席数或 Automators 预估月渲染量、月费上限、替代方案（HyperFrames 零证费）。机主批前只做评估/样片（is-production=false），不商用出片、不触发 Stripe 结账、不索要不保存 license key。
- 技能仓 remotion-dev/skills 同受 Remotion License 约束（仓内 LICENSE.md，GitHub 显示 NOASSERTION）；本地社区技能另有各自许可（如 to-hyperframes 为 AGPL-3.0 登记），分发前核。

## 9. 与生成式视频/HyperFrames 分工

- 生成式：出画面（菜品食欲感/人物/氛围/运镜），不画字不画价；Remotion/HyperFrames：出字、价、字幕、图表、版式、批量变体。混剪时生成片段作资产层，代码层叠包装。
- HyperFrames（本队默认）：HTML+GSAP、seek 驱动、零许可证费、已装可用；适合单条/少量包装、标题字、价签、字幕。
- Remotion（报批后）：React 组件复用、props 批量工厂、Studio 可视编辑、OTIO 续编、Lambda 分布式；代价=证费+工程维护+浏览器下载。
- 迁移：Remotion→HyperFrames 有单向移植法（见20号 to-hyperframes 原子），反向无工具；新建默认 HyperFrames 原生写，不为「以后可能迁 Remotion」预埋。
- 决策记录：每次选 Remotion 须在任务单写明触发判据（§1 三问）与报批号，无记录默认 HyperFrames。

## 10. 常见坑排查

| 症状 | 根因 | 修法 |
|---|---|---|
| 动画闪烁/帧间跳变 | CSS transition/animation、定时器、未播种随机 | 全改 useCurrentFrame+interpolate/spring，随机播种 |
| 元素提前/延后出现、值溢出 | interpolate 未 clamp | 双侧 clamp 成反射动作 |
| 音画不同步 | TransitionSeries 总长忘减转场重叠；场景内帧是相对帧误当绝对帧 | TOTAL 求和公式化；still 校验用 SCENE_START+offset |
| 首帧字体不对 | 字体未加载完就渲 | loadFont+delayRender 闸，共享字体模块 |
| 图片/视频黑帧闪烁 | 裸 img/video 标签 | CanvasImage/Video/Img 组件+staticFile |
| WebGL 空白无报错 | 未开 GL | --gl=angle（5.0 默认化登记） |
| 版式莫名偏移 | transform scale 布局泄漏到 body | 每缩放元素包 composition 尺寸 overflow:hidden 容器；优先 scale/translate/rotate 独立属性 |
| 间距忽大忽小 | em 间距按父字号解析 | 大字容器间距用 px |
| 竖版角落元素压内容 | 横版绝对偏移/写死宽度未分支 | vertical 三元分支逐项改，背景 cover 免改 |
| 渲染选不到合成 | 未传 composition id | 先 compositions 列 id 再 render |
| props 改了不生效 | 浅合并整键替换/两处 inputProps 只传一处 | 整对象传入；select+render 双传 |
| 批量中途坏行拖垮全批 | 未预校验 | schema.parse 前置，坏行隔离报错不渲 |
| 版本怪错 | @remotion/* 混版 | 全包同版 exact，remotion upgrade+versions 复核 |
| emoji 图标配色崩 | 平台彩色字形无视色板 | CSS/SVG 自绘图标或逐帧验 emoji |
| 看的是旧图 | still/render 忘 --overwrite | 覆盖旗标+文件时间核对 |
| Windows 装包权限/peer 冲突 | AppData EACCES、React19 ERESOLVE | npm cache 指工程内、--legacy-peer-deps（社区技能登记，本机 Linux 仅参考） |

## 11. 质检清单（交付前逐项勾）

- [ ] 事实：店名/菜品/价格/有效期/规则与一店一档表逐字对，缺数未填零，未核不上屏
- [ ] 许可证：报批号在单，license-key/free-license 口径正确，测试渲 is-production=false
- [ ] 帧检：still 抽入场/峰值/退场/字幕页关键帧逐张看，溢出/安全区（竖版中75%）/层序/对比过
- [ ] 动效：无 linear、无单独淡入、stagger 在、退场快于入场、首15帧有运动
- [ ] 音频：全程 1x 带声看一遍+静音看一遍，闪避/淡出/爆音查
- [ ] 双画幅：横竖各自原生渲、各自抽帧，长文案版过检
- [ ] 批量：代表行先行过检，清单（props/版本/输出名）留痕，失败行隔离
- [ ] 文件：超采样交付版、bt709/faststart、命名含店/日期/画幅，不覆盖已交付
- [ ] 可复现：同 props 重渲抽帧一致，随机已播种，无网络资产裸链

## 12. 五品牌六店配方（事实待核，价格规则以一店一档为准）

> 六地点：苏杭汇、江南公社、海屿季、芝小官（太仓华发广场）、PARTYKING 星悦里、PARTYKING 钜潮荟。以下为模板配方，菜品/价格/有效期全部待核填表，禁编造。

- 批量团购图视频：Still+短视频双注册同一组件，props={店名,套餐名,菜品图,现价,原价,有效期,核销规则}；六店同模板换主题色/字体；先 still 批量出图过检，再 render 6-10秒竖版；团单只看售卖口径，变更另行指定。
- 价格动画模板：数字以数值 interpolate 滚动计数、渲染时格式化（禁动画格式化字符串）；现价 spring 落位+原价划线（text-highlights 技法）；价格字段 schema 设 min/必填，坏价拦截不渲。
- 字幕视频：口播转写走字幕主线出 Caption JSON，Remotion 只做逐词高亮显示层；中文按词预切、combineTokens 约800-1200ms 实测定；菜名/价格/数字人工校对后冻结 JSON 再渲。
- 直播切片包装：切片资产层+标题字/价签/进度 chrome 叠加；关键词命中聚焦（暗角+1.06x放大+右上标签）；双语字幕原文白+译文金（需要时）；切片授权与出处声明随片留痕，素材须自有/已授权。
- 门店位置片：maps static-map/MapLibre 免 key 路线做到店路线动画，底图授权核实后用；Mapbox/MapTiler 需 key 报批不索要。
- 活动字卡（PARTYKING）：Energetic 人格（快入大过冲）与餐饮店 Premium 人格分主题文件，禁一模板通吃六店观感。

## 13. 本地旧技能原子清单（18件，独有原子并入处）

- remotion-best-practices（官方路由）：保留用户手改不覆盖；新建/改码先开 Studio；只明确要求才 render；Cursor 与内嵌浏览器两种 Studio 开法；WebMCP 登记→§2/§5/§7。
- remotion-create：空/非空目录脚手架分流、.DS_Store 可删而 .env/.git 不可、时间线片/多场景片分流、Tailwind 按需→§2/§7。
- remotion-markup：useCurrentFrame 最小订阅、fps 表达式上节点、interpolate 内联+perceptual-scale、effects 组件白名单与 HtmlInCanvas 包裹、七族效果表、媒体组件新口径、matting/3D/Lottie/测字/静音检测索引→§3。
- remotion-interactivity：schema 字段类型表、Interactive.* 命名与内联样式纪律、interpolate 输入域白名单、Interactive.Path/interpolatePaths、元数据内联回写→20号§3 详述，本件§3/§7 引用。
- remotion-captions：Caption 形态、转写/显示/SRT 三分流、whisper-webgpu 本机不成立、faster-whisper 替代、烧录+侧挂双留→§6。
- remotion-render：自带浏览器纪律、必传 id、props 双路、license-key/free-license/is-production、frames 图序列命名、透明视频、OTIO→§5。
- remotion-studio：--no-open 适用条件、已运行打印 URL、log/port/force-new→§5。
- remotion-elements：Element 源码拷贝归用户、add-library/use --dry-run→--yes 两段、.element.tsx 落位、第三方源码信任闸→20号§3。
- remotion-maps：五技法选一、key 与底图授权闸→§3/§12。
- remotion-multimedia：Mediabunny 取时长/尺寸、本地 ffprobe 替代口径→§3 登记。
- remotion-saas：Player、Lambda/Vercel/Cloudflare/Express/客户端渲染选型、Vue/Angular/Svelte 桥→§5/20号。
- remotion-docs：文档 .md 后缀抓取、Algolia 索引（内嵌 key 不复述不外传）、先查当前 API 再写码→20号§3。
- remotion-license：三外链（license/faq/terms）、离线不凭记忆断言、买证付费报批→§8。
- remotion-upgrade：CLI 升级优先、无 CLI 手工同版+辅助包对齐、skills update 名单、versions 复核→§2。
- remotion-motion-graphics（社区）：十条铁律、五层栈、Ken Burns、呼吸微动、抽帧回看环、em 间距坑、emoji 坑、合成 SFX→§7/§10/§11。
- remotion-marketing-video（社区）：script.ts 事实源、SCENE/TOTAL/SCENE_START 时序模型、kinetic captions、双画幅 context 法、scale 泄漏修法、超采样交付、edition/theme 变体矩阵→§4/§7/§10。
- remotion-mashup-video（社区）：混剪数据结构、fade 子路径导入、关键词聚焦、s=height/1080 自适应、双语字幕、时长重叠纠正（870帧=29s）→§3/§12。
- remotion-to-hyperframes（社区）：单向移植 lint 分级、API 映射、SSIM 验收、TRANSLATION_NOTES、AGPL 登记→§9/20号§4。
- 去重留痕：18件重复的「本机未装/HyperFrames 默认/不联网装包」补注合并为本件红线与§2 本机现状一处；官方14件正文与20号分工（本件讲引擎，20号讲技能链），不双写。

## 14. 5.0 动向与仍缺口

- 5.0 未发布（2026-12-31 官网 migration 页登记）：未知 CLI 旗标变错误、Company 遥测强制、WebGL/WebGPU 默认 angle+swangle、selectComposition/getCompositions 必传 inputProps、props 不合法渲染失败、bundle/getCompositions 改 options 对象、路径采样超界 null、Lambda disk 默认10240MB、Cloud Run maxInstances 默认100→5、bt709 默认、六包停更 5.x、AAC 不再收 .mpg/.mpeg；许可证拟计承包商。写新码按 5.0 友好口径（@remotion/media、trimBefore+durationInFrames、inputProps 双传），不抢跑升级。
- 仍缺口：本机渲染浏览器未 ensure、出片未通（报批后验）；Lambda/Vercel/Cloudflare 成本未实测；中文逐词字幕分词实测缺；OffthreadVideo 与新 Video 选型待实测；六店事实表未填（配方待核）；买证与否待机主批。
