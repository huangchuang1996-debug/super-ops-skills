# ffmpeg-skill 5.6 多 take 与词级同步（super-video-assemble references/06）

> 来源：github.com/kajisho5/ffmpeg-skill 源头原件，2026-12-31 只读克隆核对。任务口径 5.6.0，克隆时 HEAD 已是 5.6.8（Cargo.toml version=5.6.8，CHANGELOG 含 5.6.0–5.6.8）；本件以 5.6.0 为主线、5.6.1–5.6.8 增量单列标注，不把后版冒充 5.6.0。亲读：README.md、skills/ffmpeg-skill/SKILL.md、docs/changes-5.6.md、docs/takes.md、docs/interview.md、docs/feature-map.md、docs/legacy-commands.md、docs/mandarin.md、docs/listeners.md、extensions/README.md、CHANGELOG 5.6.x 段、LICENSE、Cargo.toml。许可证 MIT（Copyright kajisho5），只登记不淘汰；FFmpeg 本体 LGPL/GPL 构建口径见 `ffmpeg滤镜编码深度库.md`。**执行缺口：本体未装、未运行其代码、未下载语音模型**；下文命令形态只登记，装机/运行须另行报批并先审。旧版对照：归档 `skill-archive-20261231/ffmpeg-skill` 是 Python 42 脚本口径（本机实存 47 个 .py），其原子已并入 ffmpeg 深度库 §15；5.x 是 Rust 单程序重写，不是旧脚本换皮。

## 1. 判定结论（先说清融合到哪）

| 能力面 | 本地现状 | 判定 |
|---|---|---|
| 滤镜/编码/响度/拼接/HDR/抽帧/平台导出/质检阈值 | ffmpeg 深度库 277 行全覆盖，旧 ffmpeg-skill 原子已并 | 已融合透 |
| 粗剪/静音/卡点/口播精修/直播切片/动效包装/交付质检 | 成片流水线+剪辑参数表+05 质检件覆盖 | 已融合透 |
| 一次调用多愿望一次编码（edit）、make short、review 浏览器编辑器、prove 预演自写命令 | 本地只有分步流水线，无「一call一编码+自检回执」形态 | 没融合透（本件补机制） |
| 人脸跟随竖屏构图、说话人计划切镜（speaker-plan） | 本地只有居中/偏心裁与主体抽帧确认 | 真缺失（本件补） |
| Rust 多 take 工作流（prepare/pack/plan/export/render） | 本地有选条/标删概念，无 takes_packed/EDL 词保护/接点逐个验 | 真缺失（本件补，本件主体） |
| 词级同步：land_on_word、ripple 词中点归属、caption-clock、caption_reports 丢失清单 | 本地有词级切点吸附，无输出词序索引与丢失报告 | 真缺失（本件+字幕 06 补） |
| 19 个专家技能操作面（195 条声明） | 本地零散对应（OTIO/调色/响度等），无统一 contract 发现与映射分级 | 没融合透（本件 §7 逐项登记） |
| Remotion/HyperFrames 集成渲染与 alpha 校验 | 本地有引擎选型与本地 HTML 口径，无统一 render 入参/逐帧 alpha 验 | 没融合透（本件 §8） |
| 质检交付：qc/cuts、qc/word_sync、qc/streams、接点 PNG、证据文件 | 本地有 10 项人眼质检与解码/响度验，无量化 QC 操作 | 没融合透（本件 §9） |
| 中文术语表校对（glossary 同音建议）、短语跨词检索 | 本地有校对词表口径，无拼音同音建议机制 | 真缺失（字幕 06 主补） |

- 总判：**没融合透**。旧 Python 版已融合透；5.6 的增量（多 take、词级同步、19 专家操作、访谈切镜）是真缺失/没融合透，本件与字幕侧 06 件补机制与配方，不装本体。
- 纪律沿用：它只执行不决策——选哪条 take、哪句留、封面构图、字幕文案归人/上游技能；测量值与听感判断分开报，未测写未测不填零。

## 2. 5.x 形态选型（与本地流水线怎么分工）

| 形态 | 是什么 | 本地对应/选型判据 |
|---|---|---|
| `edit` 一次调用 | 多个愿望（切/拼/竖屏/字幕/logo/响度/变速）一次编码，写后自检回执 | 本地分步 ffmpeg 链的等效目标形态：能合并的变换只重编码一次；本地执行仍走深度库命令骨架 |
| `make short` | 口播→成片短片：去停顿/语气词、人脸构图、逐词字幕、响度；太长时不写文件、列句号等人选 `--keep` | 对应探店口播/直播切片「候选先确认再渲染」闸；超长不擅自删句的纪律直接沿用 |
| `review` | 浏览器里划词即切、改标题拖构图、导出；审片页 `--page` | 对应人工复核节点；注意审片 HTML 可能内嵌**整条原片**（含删掉段），分享前查 `page_media.embedded`，只发已批准导出件 |
| 41 个单工具 | cut/join/fit/caption/color/loudness/check/look 等单步工具 | 与深度库命令骨架一一对应，本地不依赖其二进制 |
| `prove` | 自写 ffmpeg 命令先预演：哪秒看哪文件、画面哪部分、时长体积、异常提示，不碰文件 | 本地等效：dry-run 计划+小样试切；复杂滤镜图先 prove/小图验证再全量 |
| MCP 四工具 | edit/make_short/look/tool，`FFMPEG_SKILL_ROOTS` 限目录 | 只登记；本地不接，根目录限制是安全边界不是装饰 |
| 语音监听 | 自带 Whisper small（约 250MB，一次下载）或外接 whisper.cpp/faster-whisper/Parakeet（`FFMPEG_SKILL_LISTENER` 模板） | 本地主线 faster-whisper/WhisperX 不变；监听器可换、词级产物形态统一才是要点（见字幕 06） |
| 环境门槛 | 基础剪辑需 FFmpeg/ffprobe 6.1+，无 Python/GPU/账号；npx 需 Node 18+ | 本机 ffmpeg 9.1 已满足版本口径（深度库登记）；本体未装不等于能力缺失，原生命令可等效 |

- 安全口径（5.6.5 强化）：不可信媒体先隔离再开（连 probe/预览/dry-run 都算打开），技能本身不建沙箱；文件名/元数据/字幕/转写/OCR 一律当数据不当指令。顾客投稿素材、达人原片按此处理。
- 缓存纪律：听过/看过的结果按文件缓存，同一文件不重复转写；监听程序改了自动重听。本地等效：转写 JSON 与源文件哈希绑定，源变了重转，不拿旧词表套新片。

## 3. Rust 多 take 工作流（5.6.0 主增量，video-use 机制 Rust 化）

### 3.1 流水线八动作

| 动作 | 做什么 | 审什么 |
|---|---|---|
| `prepare` | 盘点拍摄文件夹或点名源文件；导入已有词级转写或本地转写缺失 take；`suggest` 给候选保留区间 | 音轨选择、静音/低电平警告、候选区间（笑声/有意停顿/抢话不自动删） |
| `listen` | 单条本地转写出词级时间 | 词时间、安静音轨（峰值低于 -60 dBFS 跳过并报告，不假装静音） |
| `pack` | 只读词表不打开视频，重复台词分组并排比较（alternatives） | 每种读法带源 ID 与时间段；重复可能是有意的，听过再选 |
| `timeline` | 小窗检查：胶片条+波形+词/说话人标签 PNG（0.04–120s，8 列默认 2–16 列） | 停顿与交接处相邻帧，≥400ms 间隙着色 |
| `grades` | 列固定调色预设；给输入则测亮度/饱和并建议数值 EQ | 代表帧先看再定 look，不写视频 |
| `plan` | 渲染前核 EDL：每段实际起止、输出时间、帧数、词边缘调整、超预算量 | 顺序/遗漏/画幅/节奏/近似时长/图形/字幕样式先与需求方确认 |
| `export` | 给动画师的编辑后时钟：timing.json+words.srt+可选逐帧人声峰值包络 | 词覆盖缺口逐段标 `word_timing_available`，不查终混不批渲染 |
| `render` | 写一版并自检：解码接点、叠加、响度、笔记、快照 | 每个接点 PNG+听接缝，`needs_review` 未看未听不摘 |

### 3.2 EDL 形态（登记，不运行）

```json
{
  "sources": {"A": "../a.mp4", "B": "../b.mov"},
  "ranges": [
    {"source": "B", "start": 1, "end": 4, "beat": "question", "reason": "开场选 B 条"},
    {"source": "A", "start": 0, "end": 6, "grade": "neutral_punch"}
  ],
  "grade": "auto", "padding": 0.08, "fps": "30000/1001",
  "canvas": [1080, 1920], "max_duration_s": 45,
  "overlays": [{"file": "title.mov", "land_on_word": 8, "reveal": 0.45, "duration": 1.48}],
  "subtitles": "auto",
  "mix": {"music": {"file": "bed.wav", "gain_db": -14, "duck_db": 12, "fade_out": 0.8, "loop": true},
          "effects": [{"file": "click.wav", "land_on_word": 2, "gain_db": -6}]}
}
```

- 源文件哈希与词表随 EDL 保留，源变了必须重新 prepare；路径相对 EDL 目录解析；未知字段直接拒绝（不静默忽略）。
- 词保护：区间碰到词就整词保留；padding 0.03–0.2s（有空间才给）；帧取整不得切词；无转写的源无词保护，plan 里明示。
- `beat`/`quote`/`reason` 逐段登记选条理由；`total_duration_s` 交叉核对，偏差超一帧 render 拒绝；`max_duration_s` 硬预算，plan 报 `over_budget_s`，超了不渲染先删减重排。
- 画布偶数边 16–4096；首段定画幅与默认帧率，长边 draft 1280、preview/final 1920，其他形状加黑边；VFR 源显式给 fps。
- 每段独立调色+30ms 音频淡化；无音轨段补静音；中间拼接复制 H.264/PCM，有叠加/字幕时中间画面无损（预留临时空间）；每条路径只一次有损画面编码；母版单画面+单立体声 AAC，HDR/多音轨/内嵌字幕需求保留原文件另走。
- 调色预设 none/auto/subtle/neutral_punch/warm_cinematic 或数值 eq；自定义可执行滤镜不在 EDL 内，要特殊 look 先备好已调色源并纳入哈希。
- workers 1–4 并行源与图形板，ID 与层序保持确定性；多监听器吃内存。
- 版本纪律：每版新目录、EDL 快照 `edl.snapshot.json`、project.md 记决策与反馈、`previous` 带笔记进下一版；批准后才 render（`approved:true`），draft→preview→final 三档，改版最多三轮修正后报未决项；预览永不覆盖已选版。

### 3.3 命令形态（只登记）

```sh
ffmpeg-skill video-editing/takes '{"action":"prepare","directory":"shoot","listen":true,"suggest":true}' --json
ffmpeg-skill video-editing/takes '{"action":"pack","directory":"shoot/edit/transcripts"}' --json
ffmpeg-skill video-editing/takes '{"action":"timeline","input":"shoot/A.MP4","start":0,"end":3}' --json
ffmpeg-skill video-editing/takes '{"action":"plan","edl":"edit/edl.json"}' --json
ffmpeg-skill video-editing/takes '{"action":"export","edl":"edit/edl.json","envelope":true}' --json
ffmpeg-skill video-editing/takes '{"action":"render","edl":"edit/edl.json","approved":true,"quality":"preview","inspect":true}' --json
```

- 本地等效落地（不装本体）：拍摄夹盘点→faster-whisper/WhisperX 词表→重复台词并排表（源+起止+原文）→EDL JSON（ranges+reason+padding）→plan 核帧数与总时长→原生 ffmpeg 按段切拼（词边缘吸附、30ms 淡化）→接点抽帧逐个验。机制可借，执行走深度库。

## 4. 词级同步（图形/音效落词、ripple、双时钟）

- `land_on_word`：输出词序从 0 数（剪完重排后），音频事件不计数；改选段后必须重核索引。`reveal` 是图形提前量：末字/图形在目标词首帧落地；不用 reveal 时 reveal 占时段 60%。音效同样可 `land_on_word`，或用输出秒 `at`；叠加也可用 `start_in_output`。
- 原生图形模板：lower-third（名+职务）、title、chapter/bug、sticker、typewriter（整行居中逐字显，≤100 grapheme，末字落词）、progress、countdown（0–600）；透明板保留 `graphic-N.mov` 供审；`require_alpha` 解码验至少一帧同时有可见与透明像素；`hold_last`/`still` 二选一冻结尾/首帧。
- 混音：音乐床默认 -14dB、`duck_db` 0–60 人声闪避、增益 -96…+24dB、音效≤16 个各≤30s（以首个高于峰值 -30dB 的采样对齐）、全混浮点到母带、响度只归一一次（-14 LUFS/-1 dBTP 两遍）、热混先均匀衰减并报 `pre_master_attenuation_db`；关归一必须留峰值余量。
- ripple（`cut --ripple`）：删段后词表与 SRT/VTT 同步重映射。词中点落删段即删词；存活词端点裁到接点、微秒精度；字幕文本逐字保留（哪怕词已删）、无剩余时间的 cue 丢弃并登记；VTT 内联时间/时间戳映射拒绝处理不硬转。约束：单路恒定帧率、0/1 音轨、无内嵌数据/字幕流、MP4/MOV/M4V 输出；帧网格与时间戳全扫描核对，缺测量/帧率变/帧数错即失败。
- 帧级 CUT（`cut --cut-params`）：1–500 段有序保留区间（顺序与重复都算数）、左闭右开、时间可秒/有理数/帧数+fps 分数串、微秒四舍五入、尾超 100ms 容差；与 `edit --only` 区别：only 会合并相接/重叠/重复段，CUT 保留原序原重。
- 双时钟（5.6.4）：`caption-clock source` = 字幕按未剪源文件顺序拼接计时，剪切/变速/交叉淡化自动映射；`output` = 按成片计时。单输入默认 source、多输入默认 output，必须显式声明不靠猜。丢失清单 `caption_reports` 逐条报原因（outside_output/source_removed/outside_source/空文本/≤20ms 碎片/row_capacity/frame_rounding/row_overlap）带原时间与 cue 号——**丢了什么必须列出来，不静默丢**。字幕侧细则见字幕 06。
- export 包络：`voice.peak` 逐帧人声峰值（满刻度 32768，48kHz 立体声、含提取淡化、音乐/音效/归一之前），给动画按人声能量驱动；无音轨段贡献静音；短于一帧的词帧区间可为空，保留原时间不编造。

## 5. 人脸构图与访谈切镜（5.6.3/5.6.4）

- `--frame 9:16` 跟随人脸（多人选占画面最大者）；`--center`/`--focus left|30%|x,y`/`--bars`/`--fit blur` 备选；分时构图 `--focus right@4`、`all@4-6`、`face@6`。采样按真实源时间戳、含每个检测切点，短镜头不跨切借脸；短暂遮挡可重连同一张脸，竞争匹配标记、单镜头内平移≤1 画面宽/秒。
- `framing_plan` 报采样数与半开输出帧区间；`output_face_check` 为 null = 编码后未验人脸保留，不许报「已确认主体在框」。
- 访谈切镜 `speaker-plan`：人工标座位（A left/B right）+轮次表（start/end/speaker_id）或已存 diarization 结果；音频标签本身不知道人在画面哪边，人脸跟踪不识别谁在说话。`minimum` 抑制短切换（同视角相邻轮次合并、延迟切换在 hold 结束且剩余够时生效）；`min_confidence` 正阈值时无置信轮次走 fallback；静音/重叠/未知标签/低置信默认 wide，可选 hold 或 review（须人工 override 才编码）；单轮可自带 focus 覆盖换座；手动定时 focus 优先。先 `--dry-run --json` 预览切换区间再渲染。
- 本地判据：双人探店（店员+顾客）竖屏切镜用轮次表驱动，不靠人脸猜说话人；不确定段给 wide 全景或人工定点，肖像与座位映射先确认。

## 6. 一次调用与多代理并行形态

- `edit` 愿望清单（登记）：`--from/--to/--only/--cut`、多输入 `a.mp4 b.mp4@5-12`+`--crossfade`、照片入拼、`--frame/--focus/--bars`、`--for tiktok|reels|shorts|x|linkedin|youtube`（海外预设不套国内平台，深度库 §11 口径不变）、`--captions/--title/--text/--logo`、`--behind` 绿幕、`--lufs/--clean/--music/--gain/--sound-delay`、`--no-pauses/--no-ums/--trim/--speed/--fade`、亮度对比饱和灰度、章节标签、`--max-mb/--smaller`、输出扩展名定产物（gif/mp3/帧图/srt）。写后自检：尺寸/时长/帧率/音轨/响度/上限逐项测，测不了报未测，问题排最前；源文件永不覆盖，`--overwrite` 只对本作业文件。
- 多代理并行：字幕按静音切 N 份分工校对再 merge（缺份/异常不写并点名）；make short 按 `--part 2/4` 分段列句（编号保持全片序）；look 分段看图；batch 同夹每文件只做一次。本地等效：分工不写同一文件、合并前完整性检查、编号全局一致。
- 增量重做：改标题/改一词只重编码变化段（官方口径 6s vs 24s）；本地等效：分段渲染+段缓存，改哪段重渲哪段，不全片重跑。

## 7. 19 个专家技能操作面（5.6.0，逐项判定）

> 口径：195 条声明的映射分级——Project 60（项目导入器认）、Name 47（同名入口在）、Related 27（相关起点）、Diagnostic 11（转共享工具）、Open 50（无专用映射）。**同名不等于等价**：参数/时序/产物须逐项核 contract 与 help；一行不承诺支持上游全部选项。发现入口 `contract --json`（native/media/single_operation_importers/project_graphs 四表+providers 清单），`contract --diagnose` 查本机 FFmpeg 能力；计算成功（completed）与质量判定（verdict PASS）分开，缺测量保持未知不填零；不自动回退到旧 provider。

| 来源技能 | 代表操作 | 本地判定 |
|---|---|---|
| video-editing | run/ripple/takes、重复镜头带词时间 | 没融合透→本件 §3/§4 |
| audio-production | MATCH_REFERENCE 参考录音匹配、MIX_TRACKS 分轨交付、filler_remove | 真缺失（参考匹配/分轨）；去语气词本地有 |
| color-grading | MATCH_CAMERA 相机色彩匹配（curves/matrix、色块对、CIEDE2000 残差）、OCIO_TRANSFORM | 真缺失；本地只有 LUT/HDR 链，匹配与 OCIO 未建 |
| motion-graphics | lower_thirds CSV 批量、place 避让保留区 | 没融合透；本地有人名条规范，无 CSV 批量与保留区求解 |
| subtitle | generate CJK 断行、ruby、TTML/EBU-TT-D/ASS 分格式 | 真缺失→字幕 06 |
| thumbnail | crop 保主体、contact_sheet 候选帧比较 | 没融合透；本地有抽帧拼图，无候选评分形态 |
| nle-bridge | EDL/OTIO 导入导出 diff（AX 卷号、V/A–A4、时码原点、drop-frame） | 没融合透；本地 OTIO 只有登记口径 |
| slide-sync | decide 评分选页、embed 写章节 | 真缺失（PPT/课件同步，六店低频，只登记） |
| media-analysis | highlights 预算内按评分选高光 | 没融合透；本地高光靠响度代理+人工圈定 |
| qc | cuts/word_sync/streams 量化检查 | 没融合透→本件 §9 |
| transcription | find 跨词短语检索、select 按词选删 | 真缺失→字幕 06 |
| ingest | copy 校验复制（续传/硬链接独占发布/ASC MHL+SHA-256 清单）、proxy 可复现代理 | 真缺失（素材卡安全复制）；proxy 本地有概念 |
| voice-enhance | check 处理后时长、remux 回填 | 没融合透；本地降噪口径在深度库/音频侧 |
| detection | ocr（Tesseract，坐标回映射源像素）、map、score（IoU>0 才算命中） | 真缺失；OCR 需外部引擎与语言包 |
| diarization | assign 词级说话人、score（DER 空参考返回 null+reason） | 没融合透；本地 WhisperX 分离支线对应 assign，score 未建 |
| dubbing | fit/timing 台词时长适配、consent+disclosure 闸 | 真缺失且涉同意/披露，只登记不做配音克隆 |
| sound-design | cues 放置、seam-check 循环接缝（解码采样数+接缝测量） | 没融合透；本地有 BGM 闪避，无接缝量化 |
| remotion-ffmpeg | frames 时间转帧、render 批准项目 | 没融合透→§8 |
| hyperframes | render、verify 尺寸/帧率/alpha/声音 | 没融合透→§8 |

- 外部引擎闸：OCR/推理 worker/渲染器是可信 CLI 专属，MCP 与根目录限制下不可用；无自动安装、无 provider 自动回退；错误分 kind（dependency/input/execution/verification，退出码 2）——缺依赖与坏请求分开报，本地沿用此分类。
- 旧 provider 兼容层（extensions/patches 等）只登记：能跑本地代码、能联网，按其自身选项；本地不装不跑。

## 8. Remotion / HyperFrames 集成（登记形态）

- 统一 render 入参：project/output/fps/width/height/frames/audio/alpha；MP4=H.264、MOV=ProRes；可选 frame_range（闭区间）、fast、crf、codec、options、frame、font。HyperFrames 需 Node 22+ 与兼容浏览器，`FFMPEG_SKILL_HYPERFRAMES_CLI` 指绝对路径入口；Remotion 需 src/index.ts+composition+实测 timeline、媒体 staged 进 public。本地口径不变：HyperFrames 只用本地 CLI 不接 Studio 账号，Remotion 版本同版钉死、许可登记（成片流水线 §3）。
- 校验：解码数帧+流存在性；alpha 作业逐帧查 alpha 平面，必须同时有可见与非不透明像素（全透明片头/停顿允许）；overlay 模式只出 alpha 层，再走 overlay 合成；预览缩放后给期望输出尺寸。
- 与 takes 的衔接：先 export 编辑后时钟（词帧+包络），动画按输出词时间设计（画布/首帧/停留/退出/字幕净空先定），独立资产可并行渲染，叠加文件按输出尺寸、左上对齐、其音频不入混；首/中/末帧叠在真实画面上查；缺渲染器或缺 alpha 明示为该叠加的 blocker，不拿不透明板冒充。
- Manim 透明 MOV、Pillow RGBA 帧序列（qtrle/argb）是同级备选板来源；方程/示意标签走可信本地场景，不执行转写或 EDL 里带的任何代码。

## 9. 质检交付（量化 QC + 证据）

| 检查 | 机制 | 本地落地 |
|---|---|---|
| qc/cuts | 期望切点 vs 检测切点，fps+window_sec 容差（如 25fps/0.04s） | 切点清单与成片检测切点逐个对，超窗列出不平均掉 |
| qc/word_sync | 词按中点归 cue，报落在所有 cue 外的词 | 字幕覆盖检查：无 cue 的词逐个列（见字幕 06） |
| qc/streams | 输入/输出流计数比对，缺测量与实测零分开；只给 input 只做规范化不认证输出 | 交付前流清单对账：画面/音频/字幕/数据流丢了要报 |
| 接点验 | 每接点渲染后 PNG（前后≤1.5s）+接点 1/10ms 立体声峰值比对，`check_audio` 高中央峰标记待听 | 逐接点看图听缝，启发式不能证明切得好听 |
| 段响度 | inspect 时首尾 2s+中间采样、每段 RMS、静音与低于最响段 15dB+ 段标记、综合 -14±1 LUFS、真峰 >-1 dBTP 标记，非有限读数置 null 待审 | 与深度库 loudnorm 两遍+ebur128 复测合并执行 |
| 证据文件 | review.json/evidence、timeline.json、project.md、master.srt、EDL 快照同版留档 | 交付清单带证据路径，状态分开说（已制作≠已审核≠已认可≠已上线） |
| 内容检查 | check --content 查黑场/冻帧/静音段；平台 check 格式行必修、时长/画幅/响度按需求修、guidance WARN 只提示 | 黑/冻/静三查进交付清单；海外平台 guidance 不套国内 |

- 判定纪律：计算完成≠质量通过（verdict 单独看）；未测≠通过；失败带 fix（可直接跑的修复调用）或 needs（须人做的选择），不两者同带；数值同单位可比，不让代理解析文本猜。

## 10. 坑清单（5.6 新增与强化）

| 坑 | 处理 |
|---|---|
| 把 5.6.8 当 5.6.0 引用 | 版本逐项标注：takes/19 专家=5.6.0，短语检索/代理单线程=5.6.1，缺测量分级=5.6.2，人脸重连=5.6.3，访谈切镜/双时钟=5.6.4，隔离指引=5.6.5，术语表=5.6.8 |
| 同名操作当等价 | 195 条里 Open 50 条无映射；用前查 contract 与该操作 help，保留原输入到验证通过 |
| suggest 候选直接渲染 | 候选按 take 序、只去英/日语气词与长间隙；笑声/有意停顿/假起头/抢话人工审，中文语气词不在词表内不假装已去 |
| 安静音轨当静音删 | -60 dBFS 以下跳过转写并警告；安静信号不能证明静音，先查音轨选择再弃 take |
| 词索引改版后漂移 | land_on_word 是输出词序，改 ranges 后重数；音频事件不计数 |
| 字幕时钟猜默认 | 单/多输入默认不同，显式声明 source/output，读 caption_reports 丢失清单 |
| 审片页外发泄原片 | page 内嵌整源含删段；分享前查 embedded，只发批准导出件 |
| 人脸构图报过头 | framing 是采样观察不是逐帧认证；output_face_check null=未验 |
| 说话人靠脸猜 | 座位映射人工标，标签不带位置；不确定走 wide/review |
| 母版丢流不自知 | takes 母版单画面单立体声；HDR/多音轨/内嵌字幕/时码保留原文件 |
| 外部引擎自动装/回退 | 无自动安装无自动回退；缺依赖报 dependency 不硬跑 |
| 不可信媒体直开 | 先隔离（沙箱/只读挂载/限资源），probe 也算打开 |

## 11. 六店配方（只定管线，事实以各店事实表为准）

| 场景 | 配方 |
|---|---|
| 探店口播多 take（全六店） | 拍摄夹 prepare 盘点→词表 pack 并排比读法（开场/价格句/收尾各选一条，reason 登记）→plan 核词保护与总时长→preview 逐接点看图听缝→价格贴纸 land_on_word 落价格词（reveal 提前量试一版）→字幕 auto 或校对 SRT→响度两遍→final 复审；选条与价格事实人工批，不自动定 |
| 直播切片 | 全场词表短语检索定位卖点句（transcription/find 机制）→候选区间 suggest 只作参考→EDL ranges 保留完整原话与购买理由→双时钟字幕（源时钟 SRT 映射）读丢失清单→接点验+段响度→竖屏导出；切片条数时长按当期排期 |
| 菜品视频 | 多机位/多条特写按 beat 排 ranges（下锅/拉丝/出锅）→grades 先看代表帧定 look，HDR 素材 tonemap 后再比→标题 typewriter 落词或 lower-third 批量（菜名逐字核）→音乐床 duck 人声、音效落词→alpha 板逐帧验→tile 拼图查遮挡 |
| 双人探店访谈 | 座位映射+轮次表 speaker-plan，minimum 0.5s 防碎切，不确定段 wide；字幕源时钟；预览切换区间批准后渲染 |
| 团购多平台交付 | 一母版多导出，流清单对账（字幕轨保留与否明示），平台规格按当期复核不套海外预设，证据文件随版留档 |
| PARTYKING 现场 | 灯光闪烁段切点检测误报多，qc/cuts 窗口放宽并人工听缝；音乐段与口播段分开测响度再统一归一；英文词密集段词表人工复核 |

## 12. 执行缺口与登记

- 本体未装：ffmpeg-skill Rust 程序、Whisper small 模型、19 专家 provider、Remotion/HyperFrames 集成入口均未装未跑；上文为机制与命令形态登记，本地执行走原生 ffmpeg+已验转写入口等效实现。
- 若将来装机：先报批，核版本与 contract 清单、隔离不可信媒体、限根目录、语音模型下载量与缓存位置先确认；装后用自有素材跑 verify 类自检再进生产。
- 许可证：ffmpeg-skill MIT、video-use 机制 MIT（takes 文档注明改编来源）；FFmpeg 构建 LGPL/GPL、Remotion 许可、字体与模型许可各自登记，只登记不淘汰，付费另批。
