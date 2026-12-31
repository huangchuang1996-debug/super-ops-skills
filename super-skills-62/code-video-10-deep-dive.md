# 纯代码视频工具 10 件深挖与融合报告（第二轮·融合透，2026-12-31）

来源：锦川说 @Jinchuanshuo 2026-12-29 X 帖 10 件清单。机主两轮指令：第一轮「逐个深挖这10个，缺的融合进超技能」，第二轮「再去深度融合，融合透」。方法：五路并行，每件再进源头读官方文档/技能正文/示例/更新日志，本地对应旧技能逐个亲读正文、独有原子全部并入。未安装、未运行外部代码、未登录、未付费；许可证只登记（Remotion 商用报批闸保留）。入口保持 62，未新建。未动 custom-skills、未推 GitHub、未同步八席。

## 融合前后对比

| 指标 | 第一轮后 | 第二轮后 | 变化 |
|---|---|---|---|
| references 深度库文件 | 360 | 370 | +10（每件一册） |
| references 总行数 | 11,865 | 14,084 | +2,219 |
| 工作流 | 78 条 | 79 条 | 新增 code-video-studio 纯代码视频工作室链 |
| 验路由题 | — | +30 题 | 每件本类2+易混1，静态预检未实测 |
| 入口 | 62 | 62 | 不新建 |

第一轮落点保留：super-video-gen/15 总览（63行）、super-video-subtitle/04 支线（33行）、super-3d/05 与 02 扩充。第二轮每件独立成册，SKILL.md 路由表已指向新库（super-video-gen、super-3d、super-video-subtitle、super-video-assemble 四入口）。

## 逐件第二轮判定

| # | 工具 | 深挖原文（第二轮新增） | 并入旧技能原子 | 落点（行数） | 仍缺口 |
|---|---|---|---|---|---|
| 1 | Blender | 手册CLI参数、Geometry Nodes索引、VSE、Passes/Cryptomatte、Eevee节点支持、发布说明（5.4alpha/5.2LTS/4.5LTS） | 6技能全亲读：router断言路由、toolkit bpt契约、camera安全区、addon API纪律、film预算种子、image-to-3d十阶段门禁 | super-3d/07-blender深度库.md（217） | 本体不在PATH、登记路径不存在，装机/找回须确认后实渲；5.x新节点与Eevee无头未实测 |
| 2 | Manim | 0.22.0更新日志、ValueTracker、配置、插件文档 | manim+manim-skill+setup迁移：三构件、验证环、Typst、视觉工艺，旧Python口径纠正 | super-3d/08-manim深度库.md（247） | 本体/LaTeX/Typst未装；插件0.22兼容与OpenGL未测 |
| 3 | GSAP | 仓库README（33,443星）、Plugins总览、ticker全文、Standard No Charge许可（AI生成代码允许、禁与Webflow竞争的无代码工具） | 9技能全亲读：immediateRender/overwrite/位置参数/SplitText/MorphSVG/useGSAP/explainer编排全套 | super-video-gen/16-gsap深度库.md（241） | 本体未装进项目，vendor缺多插件；seek无头截图未实跑 |
| 4 | WhisperX | README全文、__main__参数定义、alignment.py对齐模型表 | faster-whisper全原子：CTranslate2/int8/VAD/词级估计/本机venv入口 | super-video-subtitle/05-whisperx深度库.md（222） | 本体未装（CUDA12.8/显存/token机主本人）；中文对齐精度未实测，装后--help对表 |
| 5 | Motion Design Skill | 仓库README与结构（5,327星MIT，上游reference4文件） | motion-design全17文件+motion-designer：三支柱/四原型/材质缓动/弹簧/四幕/情绪映射/12原则量化/patterns全参数 | super-video-gen/17-motion-design动效规矩深度库.md（233） | 六店人格卡待各店席确认回填一店一档 |
| 6 | FFmpeg | 官方滤镜文档：loudnorm两遍/xfade/subtitles/silencedetect/scene/tile、concat三法、x264/x265/SVT-AV1、zscale tonemap | ffmpeg+ffmpeg-skill全原子：GIF三件套、八步流、42+工具路由、坑表；47脚本未审不推荐运行已登记 | super-video-assemble/ffmpeg滤镜编码深度库.md（277） | 本机构建能力（libass/libzimg/libsvtav1）未实探，探针命令已入库；平台规格待当期复核 |
| 7 | Three.js | Wiki Migration Guide（187→188全表+183–187）、r188发布说明、GLTFLoader文档、R3F文档 | 5技能全亲读：dispose/DPR/InstancedMesh、media2threejs重建规范、game-director总控 | super-3d/09-threejs深度库.md（202） | three/R3F/Playwright未装未实机；WebGPU设备矩阵、KTX2/DRACO自托管待核；六店GLB资产未建 |
| 8 | Remotion | 官方文档/许可证（Creators $25席月、Automators $0.01渲染$100月起、Enterprise $500月起，2026-12核）、5.0动向 | 本地18技能原子全并入（与#10共用清单，去重留痕） | super-video-gen/19-remotion深度库.md（215） | 渲染浏览器未ensure、出片未验（卡报批）；六店商用须买证或走HyperFrames；Lambda成本/中文分词待实测 |
| 9 | Lottie | lottie-web Wiki Usage、README特性支持表、dotLottie v2规范、interactivity文档 | 本地无专用技能已核实；remotion-markup/lottie.md原子并入 | super-video-gen/18-lottie深度库.md（189） | AE/Bodymovin与播放器未装；裁剪包/WASM体积、小程序支持待核；六店logo源文件未核 |
| 10 | Remotion Skills | 官方仓README+14技能逐个正文（best-practices/create/markup35子文件/interactivity/studio/render/captions/elements/maps/multimedia/saas/docs/license/upgrade） | 官方14+社区4（motion-graphics十铁律/marketing/mashup/to-hyperframes）原子全并入 | super-video-gen/20-remotion-skills官方14技能深度库.md（176） | markup子文件未逐字全读（用时查原文）；upgrade口径冲突待实跑 |

判定：10 件全部「融合透」——每件独立深度库含选型判据、安装/环境门槛、核心API/参数表、标准流水线、坑排查、质检清单、与生成式分工、五品牌六店可套用配方（事实标待一店一档核实，不编造）、文末来源原子清单。第一轮「有技能未融合透6、真缺失2」清零；剩的都是本体未装/需GPU/需买证/资产未建类执行缺口，不是知识缺口。

## 同步更新清单

- 新增深度库 10 文件共 2,219 行（上表落点）。
- SKILL.md 路由：super-video-gen（15–20+分流）、super-3d（07/08/09）、super-video-subtitle（04/05）、super-video-assemble（ffmpeg库）已加第二轮段。
- routing-tests.md 追加 30 题（每件本类≥2、易混≥1），静态预检未实测，不预填命中数。
- workflows 新增 `code-video-studio` 链（79条）：选型→动效规矩→GSAP/Lottie/Remotion实现→Blender/Manim/Three→WhisperX字幕→FFmpeg合成导出；含Remotion许可证/装机/发布报批闸。workflows.md 与 workflows.jsonl 同步，jsonl 字段校验通过、79条全部 references 路径实存。

## 仍缺口与下一步（主线定）

- 装机类（须机主确认，不自装）：Blender本体找回/装、Manim+LaTeX/Typst、WhisperX（CUDA+HF token机主本人）、GSAP引包、Three/R3F/Playwright、AE/Bodymovin。
- 付费类：Remotion Company License（六店商用前报批或HyperFrames替代）；LottieFiles Creator MCP未接只登记。
- 资产/事实类：六店一店一档事实表、GLB资产库、logo源文件、动效人格卡确认——配方已到模板层，填事实即可套用。
- 验证类：全部命令/流水线未实机跑通（本轮只读融合），首次实操按各库质检清单留档复测；验路由题未实测。
- 建议：随下次同步推 GitHub 并同步八席；试点先挑一件（如GSAP团购图动效或FFmpeg切片导出）实跑验收再扩。
