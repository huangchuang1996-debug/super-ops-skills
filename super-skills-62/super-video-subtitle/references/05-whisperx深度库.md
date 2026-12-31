# WhisperX 深度库（super-video-subtitle references/05）

> 来源：github.com/m-bain/whisperX README 原件、whisperx/__main__.py 参数定义、whisperx/alignment.py 对齐模型表，2026-12-31 读原件提炼；本地旧技能 faster-whisper SKILL.md 全文亲读并入（清单见文末）。版本口径：上一轮核 v3.8.6 稳定版；BSD-2-Clause 只登记。**本体未装未验**：本库是机制与配方，装机、下载模型、HF token 均须先报批，token 由机主本人申请与保管，永不入文件/日志。本文件与 04 支线互补：04 是判据速览，本件是参数全表与流水线。

## 1. 它到底解决什么（机制三段）

- 原生 Whisper 时间戳是句级且可差数秒、不支持批推理；WhisperX 用三段补齐：VAD 预切分 + faster-whisper 批转写 → wav2vec2 音素强制对齐 → pyannote 说话人分离并把 speaker 落到词级。
- 转写段：faster-whisper（CTranslate2）后端，官方宣称 large-v2 约 70× 实时、beam_size=5 时显存 <8GB；VAD 先切语音段再批推理，降静音/音乐幻听且不损 WER（官方口径，未在本机验证）。
- 对齐段：语言专属 wav2vec2 音素模型对转写文本做动态规划强制对齐，产词级（中文为字级）起止时间；锚点是波形发音而非解码器注意力推测，这是它与 faster-whisper 原生 word-timestamps 的本质差别。
- 分离段：pyannote diarization 出「时段→说话人」表，再与对齐词重叠分配，每段/每词带 speaker 标签；官方明示分离远非完美、重叠语音处理差。
- 与主线关系：faster-whisper 仍是默认主线（轻、已验入口）；WhisperX 是需要音素级精度或说话人分离时才升级的支线，不替代校对闸。

## 2. 选型判据（何时用 / 何时不用）

| 场景 | 选择 | 理由 |
|---|---|---|
| 普通探店口播、句级字幕、节奏粗对齐 | faster-whisper 主线 | 原生词级时间戳够用，零新增重依赖 |
| 逐字卡拉OK花字、价格词高亮触发点要贴发音 | WhisperX 对齐段 | 强制对齐锚波形，触发点不漂 |
| 双人对话（店员/顾客、主播/助播）分色字幕 | WhisperX + diarize | speaker 落词级，可按人上色/切片 |
| 直播回放按说话人切条、长音频批量转写 | WhisperX 批推理 | VAD 切分 + batch，吞吐高于逐段 |
| 纯音乐/环境声占比高、无清晰人声 | 两者都不硬上 | 幻听风险高，先人工标段或只做画面字幕 |
| 方言重、专名密、价格数字密 | 先小样验证再定 | 对齐字典覆盖未知，见 §7 兜底 |
| 无 GPU 且批量大 | 暂缓 WhisperX | CPU int8 可跑但慢，只适合小批量验证 |

- 升级代价清单：torch 重依赖、Python 版本窗、CUDA 12.8（GPU 档）、对齐模型与分离模型下载、分离需 HF 协议+token。代价不成立就不升级。
- 判定顺序：先问「触发点精度/说话人」是否真需求 → 再问硬件与 token 是否就绪 → 最后才排装机报批。

## 3. 安装 / 环境门槛（只登记，未执行）

| 项 | 门槛 | 备注 |
|---|---|---|
| Python | ≥3.10 且 <3.14（上一轮核） | 装前以目标版本 pyproject 为准复核 |
| GPU 档 | 先装 CUDA toolkit 12.8 再装 WhisperX | 官方 Setup 第 0 步；纯 CPU 跳过 |
| 显存 | large-v2 + beam 5 官方称 <8GB | batch 越大越吃显存，见调参序 |
| 安装 | `pip install whisperx` 或 `uvx whisperx`；开发版走 GitHub | 官方建议生产用 PyPI 稳定版，开发版可能有实验功能与 bug |
| 系统依赖 | ffmpeg（抽音频/解码）；个别环境需 rust | 按 OpenAI whisper setup 口径 |
| 对齐加速 | 可选 `pip install "whisperx[fast]"`（numba） | 官方称对齐加速 30–100×；无 numba 自动回退 PyTorch，零配置 |
| 分离模型 | HF 接受 speaker-diarization-community-1 协议 + read token，`--hf_token` 传入 | **账号动作，机主本人**；无 token 只走转写+对齐两段 |
| 许可证登记 | WhisperX BSD-2；分离模型 CC-BY-4.0；faster-whisper/Whisper 权重 MIT | 只登记不淘汰 |

- 本机现状（faster-whisper 旧技能实测口径）：系统 python3 无 faster_whisper，不直接 pip 装系统；已验入口为 `~/workspace/tools/video-edit-venv-20261218/bin/python`，tiny 模型在 `~/workspace/tools/faster-whisper-tiny-model`。WhisperX 若装，应进独立 venv 并先报批，不污染已验入口。
- 模型首次下载需网络与磁盘：装前确认下载量与缓存目录（`--model_dir` 可指定），下载后可离线；音频不外发云端 ASR，除非机主明确同意（旧技能原子）。

## 4. 核心参数全表（CLI，__main__.py 口径）

### 4.1 转写段

| 参数 | 默认/取值 | 用途与调法 |
|---|---|---|
| `audio`（位置参数） | 一至多个文件 | 可批量传多个音频/视频 |
| `--model` | 默认 small；可 large-v2/large-v3/turbo 等或本地路径 | 中文精度优先 large 档，速度/显存优先 small/medium |
| `--model_dir` | 模型缓存目录 | 统一落盘位置便于复用与清理 |
| `--device` / `--device_index` | cuda/cpu | CPU 档须配 int8 |
| `--batch_size` | 默认 8 | 显存不足先降到 4；显存富余可升 16 提吞吐 |
| `--compute_type` | default/float16/float32/int8 | default=GPU float16、CPU float32；int8 省显存/CPU 档，可能损精度 |
| `--language` | 语言代码如 zh | 中文口播显式传 zh，不靠自动检测猜 |
| `--task` | transcribe/translate | 门店字幕用 transcribe；translate 只出英文不作中文字幕源 |
| `--beam_size` / `--best_of` / `--temperature` | 解码搜索参数 | 默认即可；乱改易引入重复/幻听，改必留对照样 |
| `--initial_prompt` | 首窗提示文本 | 塞品牌名/菜名/门店专名引导拼写；只影响首窗，不当术语表全程生效 |
| `--hotwords` | 热词（版本相关） | 专名加权；装后以 `--help` 实存为准 |
| `--condition_on_previous_text` | 默认 False | 关=降幻觉；长音频标点/专名一致性差时才考虑开 |
| `--interleaved_context` | 2026 新增开关 | 批处理内传上文，官方称改善标点与专有名词；新功能先小样 A/B |
| `--suppress_numerals` | 抑制数字输出 | 价格口播慎用：会把数字改写成文字形态，与价格词兜底冲突时不开 |
| `--suppress_tokens` / `--no_speech_threshold` | 抑制 token / 无语音阈值 | 音乐段幻听多时调 no_speech 阈值，先小样 |
| `--fp16` / `--temperature_increment_on_fallback` | 旧式解码参数 | 与 compute_type 二选一口径，以实装版本 help 为准 |
| `--threads` | CPU 线程数 | CPU 档才有意义 |

### 4.2 VAD 段

| 参数 | 默认/取值 | 用途 |
|---|---|---|
| `--vad_method` | pyannote（默认）/ silero | pyannote 与分离同生态；silero 轻量备选 |
| `--vad_onset` | 0.5 | 语音起始阈值；漏检轻声开头时下调 |
| `--vad_offset` | 0.363 | 语音结束阈值；句尾被吞/拖尾时微调 |
| `--chunk_size` | 30（秒） | VAD 段合并的块大小；长句被切碎时上调 |

- VAD 是幻听的第一道闸：静音、背景音乐、环境噪声先被切掉再转写；但阈值过严会切掉轻声句首/句尾，探店现场噪声大时先听样段再定阈值。

### 4.3 对齐段

| 参数 | 默认/取值 | 用途 |
|---|---|---|
| `--align_model` | 按语言自动选；可指定 HF 名或 torchaudio pipeline 名 | 中文默认见 §5；自选模型须先在自有音频上验 |
| `--interpolate_method` | nearest（默认）/ linear / ignore | 无对齐时间词的补时方法：nearest 取近邻、linear 线性插值、ignore 不给时间 |
| `--no_align` | 跳过对齐 | 只转写/只分离时用；与 highlight/行宽参数互斥 |
| `--return_char_alignments` | 字级对齐 | 中文逐字花字开此项，产物进 JSON |
| `--segment_resolution` | sentence/chunk | 句级切分（nltk）或块级；字幕断句偏好 sentence 后再人工断 |

### 4.4 分离段

| 参数 | 默认/取值 | 用途 |
|---|---|---|
| `--diarize` | 开关 | 开说话人分离 |
| `--diarize_model` | pyannote/speaker-diarization-community-1 | 换模型须重新核协议与 token 权限 |
| `--min_speakers` / `--max_speakers` | 已知人数时设定 | 双人对话锁 2/2 可显著稳住分配；人数未知不硬锁 |
| `--hf_token` | HF read token | 机主本人提供与保管，不写进脚本/日志/分享 |

### 4.5 输出段

| 参数 | 默认/取值 | 用途 |
|---|---|---|
| `--output_dir` / `--output_name` | 输出目录/基名 | 按门店+日期分目录，防覆盖 |
| `--output_format`（`-f`） | all（默认）/ srt / vtt / txt / tsv / json / aud | all 一次出 srt+vtt+txt+tsv+json；aud 须显式点名 |
| `--highlight_words` | True/False | SRT/VTT 内逐词下划线高亮，验对齐质量最直观；与 `--no_align` 互斥 |
| `--max_line_width` / `--max_line_count` | 每行字数/每段行数上限 | 中文按字幕规范库行长口径设；与 `--no_align` 互斥 |
| `--verbose` / `--print_progress` | 日志与进度 | 批量跑开进度，日志不落 token |

- 输出格式分工：JSON 是底稿（段+词+speaker+字级对齐全保留，后续转 ASS/花字/切片都从它派生）；SRT/VTT 给字幕链与平台外挂；TXT 做校对稿；TSV 做表格核对。`.ass` 直出已在 v3 移除（官方 TODO 登记），ASS 一律由 JSON/SRT 二次转换生成，不等上游。
- 参数版本纪律：上表按 2026-12-31 原件提炼；实装后第一件事跑 `whisperx --help` 对表，参数增删以实装为准并回填本库。

## 5. 对齐模型与中文口径

- 对齐模型是语言专属的：torchaudio pipeline 覆盖 en/fr/de/es/it，HF 模型覆盖 ar/ca/cs/da/el/eu/fa/fi/gl/he/hi/hr/hu/id/ja/ka/ko/lv/ml/nl/nn/no/pl/pt/ro/ru/sk/sl/sv/te/tl/tr/uk/ur/vi/zh 等（alignment.py `DEFAULT_ALIGN_MODELS_HF` 口径，装后复核全表）。
- 中文 zh 默认 `jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn`；zh 与 ja 在代码里按无空格语言处理（`LANGUAGES_WITHOUT_SPACES`），对齐粒度天然落到字。
- 无默认模型的语言：`load_align_model` 直接报错，须自找 wav2vec2 音素模型经 `--align_model` 指定并在自有数据上验，不许拿近似语言模型凑数——错语言对齐不会报错，只会给出自信的错误时间（方言/台语类素材同理，普通话对齐模型对非普通话发音只作参考）。
- 英文加大对齐模型（如 WAV2VEC2_ASR_LARGE_LV60K_960H）官方称时间戳更准但吃显存，且论文口径大对齐模型收益有限；中文无同级官方选项，不自行换未验模型。
- 字典外字符不对齐：不在对齐模型字典里的词（如「2014.」「£13.60」类数字/货币写法）拿不到时间戳，这是官方明示限制，价格词必须走 §7 兜底。

## 6. 标准流水线命令骨架（未执行，装后照此验）

```bash
# 0) 前置探针：版本、help 对表、GPU/显存、ffmpeg 在位
whisperx --help
nvidia-smi   # 无 GPU 则走 CPU 档并降预期
ffmpeg -version

# 1) 抽音频（16k 单声道 wav，给转写与对齐共用同一份，避免时基漂移）
ffmpeg -y -i in.mp4 -vn -ac 1 -ar 16000 audio.wav

# 2) 中文口播标准档：转写+对齐，逐词高亮验质量，JSON 留底
whisperx audio.wav --model large-v3 --language zh \
  --batch_size 8 --compute_type float16 \
  --highlight_words True --max_line_width 18 --max_line_count 2 \
  --output_format all --output_dir out/

# 3) 显存不足调参序：先降 batch，再 int8，再换小模型（官方顺序）
whisperx audio.wav --model large-v3 --language zh --batch_size 4
whisperx audio.wav --model large-v3 --language zh --batch_size 4 --compute_type int8
whisperx audio.wav --model medium   --language zh --batch_size 4 --compute_type int8

# 4) CPU 验证档（小批量）
whisperx audio.wav --model small --language zh --compute_type int8 --device cpu

# 5) 双人对话分离档（token 机主本人注入环境，不写命令历史明文留档）
whisperx audio.wav --model large-v3 --language zh \
  --diarize --min_speakers 2 --max_speakers 2 --hf_token "$HF_TOKEN" \
  --highlight_words True --output_format all --output_dir out/

# 6) 长音频上下文档（标点/专名一致性 A/B 后再定是否常开）
whisperx audio.wav --model large-v3 --language zh --interleaved_context
```

- Python API 三段式（批量管线用）：`load_model → transcribe(batch_size) → load_align_model(language) → align(return_char_alignments) → DiarizationPipeline → assign_word_speakers`；段间显式 `gc.collect()` + `torch.cuda.empty_cache()` + 删模型，低显存机器靠这一步腾挪。
- 每段产物落盘留痕：转写 JSON（对齐前）、对齐 JSON、分离表分开存，出问题能定位是哪一段漂，不整链重跑。

## 7. 中文与价格词兜底（五店刚需）

- 价格/数字/单位是字典外高风险词：对齐缺时间时按序兜底——① `--interpolate_method linear` 插值并在底稿标注「推定」；② 价格词整段回退句级显示，不做逐字高亮；③ 人工回听钉触发点。三者都不假装音素级精确。
- `--suppress_numerals` 与价格呈现冲突：团购口播要阿拉伯数字与金额原样呈现时不开此项，数字写法在校对段统一（如金额、折扣、人数、时长）。
- 专名三层防线：`--initial_prompt` 塞品牌/菜名/套餐名引导首窗 → 校对段按事实表逐字核（人名、菜名、价格、套餐名、数字、单位）→ 花字/价格贴纸只用校对后文本，自动转写永不直出。
- 方言与口音：苏杭汇/江南公社等门店口播若带方言词，对齐时间只作参考、句级节奏为准；听不清段标 `[听不清 mm:ss]`，不猜不编。
- 中英混排（PARTYKING 类英文店名/活动词）：zh 对齐模型对英文词的字典覆盖未知，英文专名高亮触发点人工复核；整段英文口播改 `--language en` 走英文对齐模型，不混用。
- 断句：中文行长与行数按字幕规范库（约 15–20 字/行、1–2 行）；`--max_line_width` 只是初断，语义断句与呼吸点人工终审，不断词、不拆数字与单位。

## 8. 常见坑排查

| 症状 | 先查 | 处理 |
|---|---|---|
| CUDA OOM | batch_size、模型档、compute_type | 按 §6 调参序逐级降，不跳步 |
| 对齐模型报错「no default align model」 | language 代码是否在默认表 | 显式 `--align_model` 自选并小样验，或回退 faster-whisper |
| 词时间整体漂移 | 抽音频与原视频时基是否一致、VFR 素材 | 转写与烧录共用同一音频时基；VFR 先转 CFR 再对齐 |
| 句首/句尾吞字 | vad_onset/offset 过严 | 下调阈值重跑样段对比 |
| 音乐段出幻听字幕 | VAD 是否开、no_speech_threshold | 开 VAD、调阈值、音乐段人工标删 |
| 价格词无时间/高亮乱跳 | 字典外字符 | §7 兜底三档，不硬对齐 |
| speaker 串人/人数膨胀 | min/max_speakers 未锁、重叠语音 | 已知人数锁死；抢话段人工改标 |
| 标点全无/专名不一致 | condition_on_previous_text 关、未开 interleaved_context | 长音频 A/B 开上下文；校对段统一 |
| highlight 与 no_align 同开报错 | 参数互斥 | 二选一：要高亮必须对齐 |
| CPU 档慢到不可用 | 模型档与 batch | 降 small/int8、只跑样段；批量等 GPU 档报批 |
| token 相关 401/403 | 协议未接受、token 权限、模型名 | 机主本人核 HF 协议与 read 权限，不借用他人 token |

## 9. 质检清单（出片前逐项过）

- [ ] 抽查 ≥3 处字幕出现时间与发音对齐，误差 >0.15s 返修（字幕规范库口径）。
- [ ] 价格、折扣、套餐名、菜名、品牌词与事实表逐字一致；推定时间的价格词已标注或回退句级。
- [ ] 双人段 speaker 标签与画面说话人一致，抢话/重叠段已人工复核。
- [ ] 音乐/静音段无幻听字幕；听不清段已标注未编造。
- [ ] 行长/行数合规范，数字与单位未拆行，句尾不抢下一句。
- [ ] JSON 底稿、SRT、校对稿三件齐全且同源；ASS 由底稿转换非手改时间。
- [ ] 烧录版抽帧看安全区与高亮触发点；外挂版时间轴与烧录版一致。
- [ ] 日志与产物中无 token、无凭据；音频未外发云端。

## 10. 与生成式视频的分工

- WhisperX 只处理真实人声的时间与说话人：探店实拍口播、直播回放、顾客采访是它的主场；它不生成画面、不改口型、不合成声音。
- 生成式视频（AI 画面/数字人/TTS 配音）的时间轴由生成侧自带或由脚本驱动，不需要对实拍音频做强制对齐；若生成画面配真实口播音轨，则先对音轨跑对齐再把词时间喂给花字/贴纸动画，画面生成与字幕对齐解耦。
- TTS 配音稿已知文本时，优先用 TTS 自带时间戳或按稿对齐验证，不把合成音当实拍再转写一遍引入错字。
- 分工红线：转写文本是证据不是权威，生成式画面不证明门店事实；价格/套餐等事实只认事实表与校对稿。

## 11. 五品牌六店配方（事实不编造，参数为生产口径）

> 六店：苏杭汇、江南公社、海屿季、芝小官（太仓华发广场）、PARTYKING 星悦里、PARTYKING 钜潮荟。以下只定流程与参数档，不预设各店菜品/价格/活动，内容以各店事实表为准。

| 场景 | 配方 |
|---|---|
| 探店口播字幕对齐（全六店通用） | 抽 16k 音频 → large 档 zh 转写+对齐 → highlight 版先验触发点 → 校对专名/价格 → JSON 派生 ASS 花字或 SRT 外挂；普通句级需求不升级、走 faster-whisper 主线 |
| 价格词兜底（团购/套餐口播） | 不开 suppress_numerals；价格词缺时间走 linear 插值标注推定或句级回退；金额贴纸触发点人工回听钉死，校对后才烧录 |
| 双人对话（店员介绍+顾客反应、主播+助播） | diarize 锁 2 人（人数确知时），speaker 分色；无 token 时退化为单色字幕+人工标说话人，不阻塞出片 |
| 直播切片（回放转字幕+按人切条） | VAD 切分批转写先出全场 JSON，再按 speaker 与关键词定位切条；切点吸附词边界、首尾留呼吸余量，切条规格与响度走 FFmpeg 深度库 |
| 团购视频导出前字幕 | 字幕底稿与成片同时基；烧录版+外挂 SRT 双版留档；导出规格/响度/安全区按 FFmpeg 深度库与目标平台当期要求复核 |
| PARTYKING 英文词密集素材 | zh 主转写+英文专名人工复核；整段英文改 en 对齐模型；店名拼写以事实表为准不靠转写 |
| 噪声现场（后厨/市集/商场） | 先听样段定 VAD 阈值；环境声段人工标删；对齐精度降级预期，句级节奏优先 |

## 12. 并入的本地旧技能原子清单（faster-whisper SKILL.md 全文）

- SYSTRAN faster-whisper 为 CTranslate2 重实现、MIT、本地离线、无 API key；模型权重首次从 HF 下载后离线（Systran 转换版，MIT）。
- 模型档 tiny/base/small/medium/large-v3/turbo；CPU 用 `compute_type="int8"`；中文默认 small，精度优先 medium/large-v3。
- 脚本入口形态：`transcribe.py <音频> --model small --language zh --word-timestamps --out out.srt`；SRT 给字幕链、JSON 留段+词时间戳。
- `--vad` 开 Silero VAD 滤静音/音乐幻听；中文词级时间戳是估计非帧精确，烧录前回听核对。
- 局限：CPU 速度随模型档陡降；音乐/静音/重叠语音易幻听重复；音频不外发云端 ASR 除非机主同意。
- 本机实操（2026-12-20 核）：系统 python3 无 faster_whisper 不直装系统；已验 venv `~/workspace/tools/video-edit-venv-20261218/bin/python`；tiny 模型在 `~/workspace/tools/faster-whisper-tiny-model`，small 等首次下载前确认网络与磁盘。
- 校对原子：菜名/人名/品牌词回听核对，音乐/重叠段标不可靠；验收回放查首尾与音画同步。
- 未并入：无。旧技能脚本本体未审，沿用已验入口口径，不新增推荐运行项。
