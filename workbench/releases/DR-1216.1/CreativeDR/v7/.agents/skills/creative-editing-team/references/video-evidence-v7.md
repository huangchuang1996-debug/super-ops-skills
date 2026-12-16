# 视频证据、受控替换与局部修复

## 目录

1. 操作路线与主时间线
2. 从原片到镜头证据
3. 对白、EDL 与字幕
4. 素材语义匹配与局部重渲染
5. 实际锁定区对照
6. 导演和动效交接
7. 已核方法与免 Key 子路线

## 1. 操作路线与主时间线

后期团持有唯一主时间线；电影团交付 Shot ID 对应的镜头与连续性，动效团交付组件／片段和真实时间范围。保留已存在的项目 ID、资产 ID、源文件与已验收版本。不要为同一个任务再建立互不一致的导演、动效、字幕三套时码。

| 请求 | 具体执行 | 本地检查 | 交付前还需什么 |
|---|---|---|---|
| 保留原素材做语义剪切 | 对真实源帧区间写 cut-only EDL；词级字幕随最终剪辑重映射 | `timeline` 检查源 PTS、帧数、字幕偏移、跨词切口 | 实际剪辑渲染，回听剪辑口与整片 |
| 保留其他内容，只换工程槽／局部合成 | `template_swap`／`layered_rebuild`／`tracked_composite`；指定 keep/replace/rebuild 和允许路径 | `plan` 复用 replica_guard，计算受影响组件与依赖；`compare` 看锁定像素 | 实际工具合成与渲染、跟踪边缘／遮挡／声画检查 |
| 用参考重新生成或重搭 | `generative_edit`／`reference_reconstruction`；按镜头先做白模／试镜 | 同样保留源证据、输出差异与影响范围；不启用精确像素保证 | 接真实可用引擎、实际观察结果，清楚标注近似与缺口 |

JSON、词表、提示词或技术检查不能单独算“复刻完成”。检查脚本不进行 ASR、视觉理解、视频生成或剪辑渲染。脚本通过也不等于成片审美通过。

## 2. 从原片到镜头证据

复用本团 `scripts/local_video_probe.py`，不重复编写探测器：

```sh
python scripts/local_video_probe.py /absolute/source.mp4 --out /absolute/project/analysis/probe
python scripts/local_video_probe.py /absolute/source.mp4 --out /absolute/project/analysis/cut_frames --extract 43,44,45,46
```

输出保留原始 metadata、源 SHA256、实际解码帧数、`avg_frame_rate`／`r_frame_rate` 的有理数原文、`time_base`、帧索引和 PTS 来源。抽帧使用 coded orientation，不自动旋转／变帧率。展示方向与 coded raster 不同要记录变换，比较时必须一致。

探测不检测镜头、不识别文字、不转写声音。检查实际视频／联系表后记录 shot ID、半开帧区间、边界来自何处、看过的帧序号／区间、画面主体动作、声音、文字、转场及未覆盖区间。检测器输出只作为候选。快切、遮挡、动作接点需看连续帧，不能仅每秒取一张。普通截图不能证明完整动作；截图里的视频播放器外框不算镜头内容。

VFR 使用逐帧 PTS 计算时间，不能把 `29.97` 简写为 `30`，不能用总时长乘帧率猜切点。未知末帧时长须补证据；辅助脚本遇到缺失时失败，不擅自猜。

## 3. 对白、EDL 与字幕

优先已有本地转写或用户给出的转写。每词保留原文、原时间、来源和置信度；回听专名、否定词、低置信句。没有声音证据就不补台词。先把音频时间按真实流 start_time／PTS 对齐到第一张视频帧，并保留原音频偏移说明。

`transcript.json` 输入：

```json
{
  "source_sha256": "与 probe summary 完全一致的哈希",
  "time_origin": "first_decoded_video_frame",
  "provenance": {"tool_or_source": "实际转写工具或用户文件", "audio_offset_basis": "实际测得偏移和处理"},
  "words": [{"id": "w0001", "text": "实际听到的词", "start": "0.10", "end": "0.35", "confidence": null}]
}
```

`edl.json` 输入，源入帧闭、出帧开；不在此接口偷偷做慢动作、转场叠化或改帧率：

```json
{
  "source_sha256": "与 probe summary 完全一致的哈希",
  "time_policy": "cut_only",
  "segments": [{"id": "S001", "source_in_frame": 0, "source_out_frame": 60, "reason": "实际语义选段理由"}]
}
```

要求原时间线完全不变时用 `locked_source_timeline`：所有原帧须按原顺序完整覆盖。变速、多源混帧率、转场时长需要真实编辑器适配和显式映射；这个轻量助手会拒绝不支持的策略。

```sh
python scripts/video_evidence.py timeline --probe /absolute/project/analysis/probe --edl /absolute/project/edit/edl.json --transcript /absolute/project/transcript.json --out /absolute/project/edit/evidence
```

无可用转写时省略 `--transcript`。输出 `timeline_map.json`、`captions.json`、`packed_transcript.json`。packed 短语只压缩索引，原词与来源仍在原文件。Caption JSON 的毫秒是显示派生值，精确时间另保留分数。词跨切口会列问题并返回 2，不静默裁掉半词；更正剪辑点后重跑新输出目录。脚本信任既有 probe 哈希，不重新读取原片算哈希，结果明确标注；原片有变化先重新 probe。

## 4. 素材语义匹配与局部重渲染

实际打开用户素材，确认它是什么、展示哪个卖点、视角／姿态／动作方向、产品结构与 Logo、可裁切范围、时长、透明通道、光线／材质。原镜头是“展开动作证明”时，静态美图不能仅因产品相似就替代。每个槽位记录采用与拒绝理由、缺口和真实查看证据；文件名、扩展名或布尔 `inspected=true` 都不足以证明理解。

复用 `replica_guard.py template/hash/audit` 的合同，在同一个合同中加以下扩展：

```json
{
  "source_frame_count": 180,
  "global_state_paths": ["/shared_fonts/*"],
  "render_units": [
    {"id": "SH001", "state_paths": ["/clips/0/*"], "in_frame": 0, "out_frame": 90, "depends_on": []},
    {"id": "SH001_LABEL", "state_paths": ["/labels/0/*"], "in_frame": 20, "out_frame": 90, "depends_on": ["SH001"]}
  ]
}
```

各 `replacements[]` 另加 `inspection_evidence`，例：`[{"path":"assets/inspected/product_front.png","kind":"image","observations":"实际看见的结构、视角与匹配理由"}]`。路径相对合同文件；视频用 `video` 或 `video_frames`，声音用 `audio`。记录实际看的原始文件或提取帧，不把一个说明文本伪装成视听证据。

```sh
python scripts/video_evidence.py plan --baseline /absolute/project/baseline.json --candidate /absolute/project/candidate.json --contract /absolute/project/replica_contract.json --output /absolute/project/reviews/repair_plan.json
```

输出工程改动路径、违反锁定项、受影响组件及依赖、半开重渲染区间。每个变化都必须有 render owner；全局字体／色彩／相机变化按真实影响范围标记，不为了“局部”而漏改。脚本验证证据引用和说明存在，不自动验证语义，`semantic_match_verified` 始终为 false。由真正看过素材的模型／人员完成内容匹配判断，再按计划使用已有渲染器执行。先修具体组件，不重开整个项目。

## 5. 实际锁定区对照

在实际渲染前后同一时刻提取相同尺寸／方向／色彩处理的无损帧。遮罩中的非零像素为允许改变，零值为锁定。边缘、阴影、反射和运动模糊属于允许区还是锁定区必须提前写明；不可事后扩大遮罩掩盖误改。

```json
{
  "source_frame_count": 180,
  "comparison_mode": "exact",
  "alignment_basis": "实际源帧与输出映射依据，不能仅同名文件",
  "pairs": [{"source_frame_index": 43, "before": "before/0043.png", "after": "after/0043.png", "allowed_change_mask": "masks/0043.png"}]
}
```

```sh
python scripts/video_evidence.py compare --manifest /absolute/project/reviews/frame_pairs.json --output /absolute/project/reviews/locked_pixels.json
```

此命令需已安装 Pillow，不会自动安装。输入限 8 位 RGB/RGBA/L 帧和灰度遮罩，拒绝不同尺寸／模式和无锁定像素。输出每张图的锁定像素数、越界变化数、最大／平均差异和输入文件哈希。抽样检查如 1/180 帧，会明确显示未覆盖全片。若有损重编码采用 `comparison_mode=tolerance`，必须提供 `max_channel_difference` 和 `tolerance_basis`，不能将容差通过说成完全不变。

帧对齐依据由实际制作证据提供，脚本不能从两个图片自动证明源对应关系。它不检查音频、连续运动或最终容器。严格区分工程字段通过、所检查栅格通过、全片视听通过；`media_preservation_verified=false` 不能手改成 true。锁定原音时另外检查同一音轨／位置并真实回听，不能自动换配乐。

## 6. 导演和动效交接

导演团以同题材优秀参考建立 treatment，记录学到的构图、材质、节奏及不继承的内容。身份、场景、衣服、构图、光线等参考角色分开。每个镜头保存前后状态、动作矢量、镜头目的、可执行动作预算、声音接点和生成能力实际支持的控制。单镜帧才作首帧；九宫格是展示，不是首帧资产。白模用真实几何／相机／遮挡和时间线验证，静态图片不冒充动态预演。

动效团先由真实产品状态和叙事目的决定视觉机制，用真实渲染器生成风格帧与最难连续片段；再扩大整片。稳定组件 ID、参数、确定性时间、种子随机、可复现字体和素材路径，使单镜可修。不要把每句话都做卡片、每张图都推近、每个段落都加重音。观看手机最终尺寸与正常速度；图文证据必须支撑本段讲的产品／动作，而不只颜色相近。

美感审核保留用户确认的品牌表达和审美。把“重新定义自在办公”自动改成拟人玩笑不是去 AI 味；抽象品牌主张需要具体画面与结构支撑。观察／推断／未测分开，不能用自评分或模板数量证明商业质量。

## 7. 已核方法与免 Key 子路线

下列来源于 2026-12-08 静态源码研究；不表示已安装或已运行。默认当前原生工具、普通已授权账号、已安装本地能力；需要第三方 Key 的分支排除。新模型／新服务即使能登录也先核实际权益、依赖与许可，不自动付费或下载大模型。

| 原始来源 | 吸收的方法 | 保留条件 |
|---|---|---|
| [video-storyboard](https://github.com/Ariakage/video-storyboard/blob/main/SKILL.md) | 按镜头密度取样、格子／时码／覆盖记录 | Node/FFmpeg；ASR另核；fork不重复计成果 |
| [video-use](https://github.com/browser-use/video-use) | packed transcript、EDL、剪辑口回看 | 默认 ElevenLabs Key 排除；采用本地转写接口 |
| [cinematic-production-director](https://github.com/spearsheep/cinematic-production-director) | 角色参考分工、镜头合同、连续性 | 原创方法吸收；不是现成渲染引擎 |
| [Hyperframes](https://github.com/heygen-com/hyperframes) | 可定位时间、组件、帧数/帧率测量 | 本地 core 与 Pro reverse/HeyGen 云重拍分开 |
| [OpenMotion](https://github.com/nexu-io/openmotion) | 原片作底局部补丁、原生层与版本复用 | BYOK 排除；原生账号生成另核权益 |
| [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | artifact 合同、required/optional 能力 | 当前 AGPL；Pexels等免费 Key 不算免 Key |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 自备脚本＋local素材的具体分支 | 默认Pexels排除；OAuth不是已测可用结论 |
| [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) | treatment先行、真实代码验证style frame | 代码MIT，提示词/文档有NC及额外成片许可；不整库转包 |
| [huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) | 媒介机制、镜头目的、已验证/研究配方区别 | 代码文档MIT，角色/字体/演示素材另核 |
| [screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) | 场景目的、行动、角色语言检查 | 不打包书籍影视长引文；不把戏剧规则强加品牌片 |

SAM2是遮罩组件，VACE/Wan是生成/编辑模型，不是整条流程。LTX仓库当前新版本与用户已安装2.3路线分别判断，代码Apache不覆盖模型Community License。仅将本轮原创方法和本地助手纳入本团，不将外部原始源码／受限提示词作为内置商业素材库。
