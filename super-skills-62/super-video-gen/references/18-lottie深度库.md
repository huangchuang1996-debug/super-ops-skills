# Lottie 深度库（super-video-gen references/18）

> 来源提炼（2026-12-31 核）：airbnb/lottie-web 仓库 README 与 Wiki Usage 原文、LottieFiles dotLottie v2 规范（dotlottie.io）、dotlottie-web 与 lottie-interactivity 文档；背景见 build/code-video-10-deep-dive.md（lottie-web 5.13.0 后停滞、33,556星、MIT 登记）。本地核实：custom-skills 无 lottie 专用技能目录（仅 remotion-markup/lottie.md 一篇嵌入说明及多技能提及），本件为新融合。未安装、未运行、未登录、未付费；许可证只登记。编号 18 按任务指定，现目录 16/17 缺位待主线补位。

## 1. 选型判据

| 需求 | 首选 | 说明 |
|---|---|---|
| 图标/loading/领券/下单成功等轻动效资产，网页/H5/小程序内播放 | Lottie JSON + lottie-web | 矢量、可缩放、文件小；平台直投不可用（§9） |
| 多动画打包、主题换色、状态机交互 | dotLottie（.lottie）+ dotlottie-web | 播放器更重（WASM），须全端支持核实后才用 |
| 标题字/价格条/版式动效批量出片 | GSAP/HyperFrames（15） | Lottie 不擅长数据驱动排版 |
| 写实画面/人物/菜品 | 生成式视频/实拍 | Lottie 是矢量图形层，不冒充实拍 |
| 复杂 3D/空间 | Three.js（super-3d/09）/Blender | Lottie 无真 3D |
| 一次性简单过渡 | CSS | 不为淡入淡出引入播放器 |

- 判据顺序：投放端是否原生支持 → 是否需要状态/主题 → 资产来源（AE 现成/需新作）→ 包体预算。投放端支持未核先标待核，不默认抖音/美团/点评可直投 Lottie。
- 动效规矩层（人格/时长/缓动/编排预算）见 15 §3，Lottie 只是实现载体，规矩先行。

## 2. 导出链：AE / Bodymovin

1. After Effects 合成内按 Lottie 可导出子集作图（§3），帧率开工前锁定（中途改帧率关键帧易错位，待实测登记）。
2. Bodymovin 扩展面板选合成、选目标目录、Render 出 JSON；含图片或未转形状的 AI 图层时同目录出 images 文件夹，勿覆盖已有同名文件夹，JSON 与 images 必须成对交付/部署。
3. 扩展安装渠道登记：aescripts（官方推荐）、Adobe Exchange、手动 ZXP、Homebrew；AE 须开「允许脚本写文件与访问网络」。AE/Bodymovin 本机是否可用未核，装机/授权先确认，不自装。
4. 导出选项口径：文字转 glyph 形状可免字体依赖但不可改字；保留文本层可 updateDocumentData 换字但依赖字体可用性——六店换店名/价格场景优先保留文本并核字体，或走代码层叠字。隐藏/参考图层、额外合成、图片原名保留等选项按项目登记，不默认全开。
5. 交付包清单：JSON（+images）、合成尺寸与帧率、测试过的 renderer、是否循环、文字处理方式、markers/segments 命名表。缺任一项接手方无法判断，退回补齐。
6. 无 AE 时的替代作图（代码生成 JSON、Lottie Creator 等）只登记：Creator MCP 未接入（背景报告登记），不称可用；手写/程序生成 JSON 须过播放器实测才交付。

## 3. 支持 / 不支持特性（lottie-web README 原文口径）

| 支持 | 不支持/慎用 |
|---|---|
| 预合成、形状、纯色、图片、空对象、文本 | 图像序列、视频、音频（lottie-web 路径） |
| 矩形/椭圆/星形、蒙版与反转蒙版、时间重映射、表达式（细节查 Bodymovin wiki） | 负向图层拉伸（会损坏数据，禁用） |
| 形状图层、repeater（多次加载须深拷贝，§5） | 大形状只为遮一小块、节点过多（实时渲染性能杀手） |

- 跨播放器差异：同一特性在 Android/iOS/Windows/Web 三 renderer 支持度不一（如 intersect 蒙版、luma matte、glyph 文本、表达式多为 web 独有或部分支持，第三方汇总登记）；只投 web 也须在目标 renderer 实测，不以 AE 预览为准。
- 优化律：AI/矢量图层转形状、简化节点与蒙版、JSON 与播放器双 gzip；图片资产控制尺寸，纯矢量优先。

## 4. 安装与环境（只登记）

| 项 | 口径 |
|---|---|
| lottie-web | npm `lottie-web` 或 build/player/lottie.js 单文件；5.13.0 后停滞按冻结版对待，升级无望、缺陷靠规避；生产 gzip |
| 裁剪包 | 全量约306KB min，按场景选 light/svg/canvas/html/worker 等裁剪构建（背景报告登记，装机时复核实际包名与体积） |
| dotlottie-web | npm `@lottiefiles/dotlottie-web`，Rust+WASM 核心，体积显著大于 lottie-web（约数百 KB 级，登记待核）；另有 React/Vue/Svelte/Web Component 封装 |
| interactivity | npm `@lottiefiles/lottie-interactivity`（MIT 登记），配合 lottie-web 或 web-player 组件 |
| 本机状态 | 本地无 Lottie 专用技能、播放器未装登记；装包先确认，不自装不联网下载 |

## 5. 核心 API / 参数表（lottie-web）

### 5.1 loadAnimation 参数

| 参数 | 口径 |
|---|---|
| container | 渲染容器 DOM（必填其一组合） |
| renderer | `svg`（清晰可缩放、DOM 节点多）/ `canvas`（多实例性能）/ `html` |
| loop | true/false/次数 |
| autoplay | true 立即播；入视频/交互控制场景设 false 手动驱动 |
| path 与 animationData | 互斥二选一；animationData 含 repeater 且多次加载须深拷贝后再传入 |
| name | 实例命名，供全局方法定向控制 |
| rendererSettings | preserveAspectRatio、progressiveLoad（svg 分步建 DOM）、hideOnTransparent、className/id、canvas context（自备 canvas 须自理清屏）、无障碍 title/description |

- 声明式加载：class=lottie + data-animation-path（+data-anim-loop/data-name），页面自动扫描或调 `lottie.searchAnimations()`。

### 5.2 实例方法与事件

| 方法 | 用途 |
|---|---|
| play/pause/stop | 播放/暂停留帧/停回首帧 |
| setSpeed(s) / setDirection(1\|-1) | 1 为原速；反向播放 |
| goToAndStop(v,isFrame) / goToAndPlay(v,isFrame) | isFrame=true 按帧、false 按秒；逐帧出片用帧口径 |
| playSegments([起,止] 或 [[起,止],…], forceFlag) | 一份文件多状态；forceFlag=false 等当前段播完、true 立即切 |
| setSubframe(bool) | false 尊重 AE 原帧率；true 每 rAF 插值（默认）——出片关插值保帧对齐 |
| getDuration(inFrames) / currentFrame | 时长与当前帧 |
| updateDocumentData | 更新文本图层数据（换店名/价格文案，字体须可用） |
| destroy() | 卸载清理，SPA 切页必调 |

- 事件：complete、loopComplete、enterFrame、drawnFrame、segmentStart、config_ready、data_ready、data_failed、loaded_images、DOMLoaded、destroy。业务状态只认 complete/segmentStart 等确定事件，不靠计时器猜播完。
- 全局方法：lottie.play/stop/setSpeed/setDirection/goToAndStop（可带 name 定向）、freeze/unfreeze、resize、setQuality(high/medium/low 或 >1 数值，性能降级)、setLocationHref（Safari 蒙版与 base 标签问题时建动画前调用）。

## 6. segments / markers 多状态设计

- 一份文件多状态：AE 时间轴分段（如 idle→领券中→成功→过期），markers 命名语义化（idle/success/expired/reset），代码以 marker/帧区间表驱动 playSegments，不散落魔法帧号。
- 段衔接：forceFlag 按业务选——用户触发的成功段立即切（true），氛围循环段等播完再切（false）；段间跳帧须在 AE 里做衔接帧，不靠播放器补。
- 状态机外置：lottie-web 本身无状态机，状态逻辑在业务代码（事件+segments）；需要文件内状态机改走 dotLottie（§8），二者不混称。
- 校验：每段起止帧、循环属性、结束停帧写进交付清单；marker 缺失/错位在 dotLottie 状态机里会回退全段播放，按缺陷处理不靠默认。

## 7. interactivity（lottie-interactivity）

| mode | 驱动 |
|---|---|
| scroll | 元素可见比例 visibility[0,1] 映射 frames 区间 seek（滚动叙事） |
| cursor | 光标在容器内位置映射帧（hover scrub） |
| chain | 多动画/多段按 click/hover/repeat/hold/pauseHold/seek/onComplete 串联 |

- 配置：`LottieInteractivity.create({mode, player:'#id', actions:[{visibility/position, type:'seek', frames:[起,止]}]})`；chain 每步可带 path、state、speed、delay。
- 门店用法：H5 菜单滚动揭示、抽奖按钮 hover/点击链、领券成功链；移动端无 hover，cursor 模式须有触摸替代或降级为 autoplay/点击。
- 与业务解耦：交互只驱动帧，领券/下单结果由业务接口决定，动画播完不等于业务成功。

## 8. dotLottie 格式与播放器

| 项 | 口径 |
|---|---|
| 格式 | .lottie = Deflate ZIP，MIME application/zip+dotlottie，规范由 LottieFiles 维护（MIT 登记） |
| v2 结构 | manifest.json（version/animations/themes/stateMachines/initial）+ a/ 动画 JSON、i/ 图片、t/ 主题、s/ 状态机、f/ 字体；v1 为 animations/images 长名、无主题/状态机，播放器可读 v1 并内部升级、写出 v2 |
| 主题 | 运行时换色/样式/文本/图片（slots），六店换品牌色不重导动画；状态机 SetTheme 可联动切换 |
| 状态机 | states（Playback/Global）+ transitions（即时/贝塞尔 tween）+ guards + inputs（数值/字符串/布尔/事件）+ interactions（pointer/click/complete 等）；播放器 stateMachineLoad/Start/Stop、设输入/发事件 |
| 播放器 | dotlottie-web 同一入口播 .json 与 .lottie；后端 Software(Canvas2D)/WebGL2/WebGPU(实验)；DotLottieWorker 卸载到 Worker+OffscreenCanvas；多动画 manifest 切换、markers/segments/layout fit+align、播放模式正/反/bounce |
| 音频 | .lottie 可带音频轨（实验登记），浏览器自动播放策略仍在，须用户手势触发 |
| 与 lottie-web 关系 | lottie-web 不能播 .lottie；dotlottie-web 能播普通 JSON。选型看是否真需要主题/状态机/打包，不为新而新 |
| 无障碍 | 播放器不自动响应 reduced-motion，接入方查 prefers-reduced-motion 后停在终帧再决定是否 start 状态机 |

## 9. 入视频桥渲染（确定性）

1. 原则：关 autoplay、关 subframe 插值，数据/DOM/字体/图片就绪（data_ready+loaded_images）后按帧 goToAndStop(frame,true) 逐帧捕获，与合成 fps 对齐；不用实时录屏。
2. Remotion 桥：@remotion/lottie 嵌入，加载用 delayRender/continueRender 包裹、失败 cancelRender，style 定尺寸（本地 remotion-markup/lottie.md 原子）；Remotion 许可证规模判定见 15 §6，未过判定改走 HyperFrames/帧序列+ffmpeg。
3. 帧序列桥：canvas renderer 逐帧导出 PNG 序列→ffmpeg 编码；透明底需求先核 renderer 透明支持与合成口径，svg 序列化截图为备选（待实测登记）。
4. 平台投放：抖音/美团/点评等原生不支持 Lottie 直投（背景报告口径，投放前复核各平台最新规格），先转 MP4/WebM/GIF 再上；GIF 控帧率与色板防爆体积。
5. 音画对齐：Lottie 无音频（dotLottie 音频实验），配音/音效在合成层对帧添加，段起止帧表即对齐表。

## 10. 标准流水线

1. 定用途与投放端：H5/小程序内播、入视频、还是转 GIF；定尺寸、帧率、循环、状态段表。
2. 作图：按支持子集在 AE 作图，markers 命名，文本策略（glyph/保留）先定，节点与蒙版做减法。
3. 导出：Bodymovin 出 JSON+images，gzip，交付包清单齐全（§2.5）。
4. 接入：选播放器与 renderer，loadAnimation 参数表留档，事件接业务状态，destroy 与 reduced-motion 降级齐备。
5. 验收：目标 renderer/设备实测起/中/末帧与每段衔接，包体与帧率记录，字体/图片无缺失。
6. 复用：六店换文案走 updateDocumentData 或 dotLottie 主题，换色不重导；版本化命名含店/用途/日期。

## 11. 常见坑排查

| 症状 | 先查 |
|---|---|
| 动画空白/不播 | path 与 animationData 同传、images 文件夹未随行、data_failed 事件、容器尺寸为 0 |
| 多次加载后错乱 | repeater 未深拷贝 animationData |
| 蒙版在 Safari 消失 | base 标签干扰，建动画前 setLocationHref |
| 文字变样/缺字 | 字体未加载或 glyph 与保留文本策略混用 |
| 卡顿 | 节点/蒙版过大、svg 多实例改 canvas、setQuality 降级、gzip 未开 |
| 段播放跳帧 | markers 帧号与导出帧率不一致、forceFlag 用错、段间无衔接帧 |
| .lottie 打不开 | 用了 lottie-web 播 .lottie，换 dotlottie-web；或 manifest initial 指向不存在 id |
| 出片帧对不齐 | subframe 未关、autoplay 未关、就绪事件未等、合成 fps 与 AE 帧率不一致 |
| 平台上传被拒/不动 | 平台不支持 Lottie 直投，转 MP4/WebM/GIF（§9.4） |

## 12. 质检清单

- [ ] 导出子集内作图，无负拉伸/视频/音频/图像序列混入
- [ ] JSON+images 成对、gzip、包体记录，播放器选型与体积有据
- [ ] markers/segments 表与代码帧号一致，每段衔接实测
- [ ] 文案逐字对事实表（店名/价格/有效期），字体可用或已转 glyph 并知不可改
- [ ] 事件驱动业务状态，destroy 清理，reduced-motion 降级
- [ ] 入视频：逐帧捕获、帧数=fps×时长、透明/背景口径与合成一致
- [ ] 投放端规格复核（尺寸/格式/时长），不直投不支持的格式

## 13. 与生成式视频分工

- 生成模型：食欲感画面、人物、氛围、实拍感镜头；Lottie 不画菜、不画人、不冒充实拍。
- Lottie：图标、logo 动效、领券/抽奖/成功反馈、价格贴纸轻动效、片头图形层——矢量可控、改字换色零重生成。
- 混剪：生成段打底，Lottie 段作图形层叠加或转场 sting；文字数字仍代码层为准，Lottie 内文本与事实表逐字核对。
- 成本：一次作图六店复用（换文案/主题），生成段按次计费先定稿。

## 14. 五品牌六店配方（事实不编造，待核标注）

> 六店：苏杭汇、江南公社、海屿季、芝小官（太仓华发广场店）、PARTYKING 星悦里、PARTYKING 钜潮荟。人格参数见 15 §3（Premium/Energetic 分档）；各店 logo、品牌色、活动规则待一店一档核实，下表只给模板。

| 配方 | 做法 | 待核 |
|---|---|---|
| 团购图轻动效 | 价格贴纸/角标呼吸或弹入段循环，转 MP4/GIF 上平台图位 | 平台图位动图规格、价格文案待核 |
| 图标动画 | 菜单分类/功能图标 hover 或点击段，H5/小程序内播 | 小程序 Lottie 组件支持待核 |
| 片头 logo 动效 | logo 描边/填充入场 1–2 秒 sting，六店换 logo 同节奏模板，入视频桥逐帧 | logo 源文件与品牌规范待核 |
| 领券/下单成功 | segments 三段（待领/领取中/成功）事件驱动，失败段独立 | 券规则与业务接口待核，动画不决定结果 |
| 抽奖反馈 | chain 模式点击→转动→结果段，结果由业务返回驱动 | 奖品/概率/合规待核，先报批 |
| loading/空状态 | 品牌元素循环段，reduced-motion 停终帧 | 各端 loading 规范待核 |
| 节日贴纸包 | 一份文件多段多贴纸，主题换色分店 | 节日活动与文案待核，不编造 |

## 15. 本地旧技能原子并入清单

| 来源 | 并入原子 | 落点 |
|---|---|---|
| （无 lottie 专用技能，已核实） | custom-skills 无 *lottie* 目录；提及 lottie 的技能仅作引用不作方法源 | 全文新融合 |
| remotion-markup/lottie.md | @remotion/lottie 安装、delayRender/continueRender/cancelRender 加载契约、Lottie 组件与 style 尺寸 | §9.2 |
| 背景报告 15 §4 | 导出链、裁剪包体积、segments/updateDocumentData、入视频桥、dotLottie 登记 | §2/§4/§6/§9（本件展开） |
| motion-design 规矩层（15 §3） | 人格卡/三层/编排预算/缓动律作为 Lottie 作图规矩 | §1/§14 |

## 16. 仍缺口

- AE/Bodymovin 本机可用性与授权未核；导出保真度（表达式/蒙版模式/文本）未实测，须样片验证后回填。
- lottie-web 裁剪包确切包名/体积、dotlottie-web WASM 体积与各端（小程序/门店大屏）支持矩阵待装机时复核。
- 各投放平台动图/视频规格（尺寸、时长、格式）待投放前逐平台核，不沿用旧口径。
- 六店 logo 源文件、品牌色、图标集是否存在未核；Lottie Creator/状态机可视化编辑未接入，只登记。
