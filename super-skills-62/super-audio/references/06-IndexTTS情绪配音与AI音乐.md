# IndexTTS 情绪配音、Voicebox 语音工作室与 ACE-Step AI 音乐（深挖融合 C+B 音频）

> 2026-12-31 深挖融合，只做 3 件：IndexTTS（B站）、Voicebox、ACE-Step。进 GitHub 源头亲读 README+许可证+关键文档/源码默认值（clone 到 /tmp 只读，未安装本体、未运行代码、未下载模型）。
> 对照现有：`音频库.md`（配音三变量/响度表/质检）、`数字人TTS播客有声书.md`（GPT-SoVITS/CosyVoice/Qwen3-TTS/F5-TTS/edge-tts 登记）、`04-数字人声音锁定与读法校验.md`（7 维锁定/数字读法）、`05-round5-AI音乐MV声音与原生音频.md`（Suno/Udio 登记/AI 音乐标识）。三件在现有 references 中均零提及（grep 实测）。
> 许可证只登记不淘汰；克隆只用经授权音色；付费/发布/投放另批；AI 生成按平台规则标识。

## 0. 逐件判定（对照现有 references）

| 件 | 判定 | 现有已覆盖的相邻面 | 真缺口（本文件补） |
|---|---|---|---|
| IndexTTS（2.5） | **真缺失** | TTS 选型登记只有 GPT-SoVITS/CosyVoice/Qwen3-TTS/F5-TTS/edge-tts；04 有情绪维度登记但无可执行参数 | 音色-情绪解耦（情绪参考音/8 维情绪向量/文本情绪）、语速 duration_factor、拼音发音控制、bilibili 自定义许可证门槛 |
| Voicebox | **没融合透** | 其主力引擎 Qwen3-TTS 已在 TTS 登记中出现（Apache-2.0） | 多引擎工作室形态：免克隆预设音色/声音设计、长文自动分块、Stories 多轨、本地 API/MCP、各引擎权重许可证分表、GPL 二进制 |
| ACE-Step | **真缺失** | 05 只登记 Suno/Udio 类云端文本生歌与 AI 音乐标识 | 本地开源生歌全参数（tags/歌词结构/步数/引导）、纯音乐 BGM 配方、重绘/改词/延长、8GB 显存门槛、Apache-2.0 权重商用 |

## 1. 选型对比：IndexTTS vs Voicebox vs 现有 TTS

| 维度 | IndexTTS-2.5 | Voicebox（0.7） | 现有登记（GPT-SoVITS/CosyVoice/Qwen3-TTS/edge-tts） |
|---|---|---|---|
| 形态 | 单模型 Python 库+WebUI（7860）+vLLM 生产部署 | 桌面应用（Tauri）+本地 REST API/MCP，9 引擎可切换 | 均为单模型登记，未装；edge-tts 联网草稿 |
| 中文 | 强项：中/英/日/西/阿，拼音逐字纠音 | Qwen 系引擎中文可用；Chatterbox 多语 23 种 | GPT-SoVITS 中英日韩粤；CosyVoice/Qwen3-TTS 中文 |
| 情绪控制 | **最细**：情绪参考音、8 维向量、文本推情绪、emo_alpha 强度 | Qwen 自然语言指令（“慢慢说/耳语”）；Chatterbox Turbo 内联标签 `[laugh][whispering]`（仅英文引擎） | 只有 04 的 7 维登记口径，无参数 |
| 克隆 | 单条参考音零样本，音色与情绪可分离（换情绪不换人） | 零样本克隆+多样本档案；另有免克隆路线：预设音色 50+、文字描述造声（VoiceDesign） | GPT-SoVITS 5 秒零样本/1 分钟微调 |
| 语速 | duration_factor 0.5–2.0 精确控时长（>1 变慢） | 无精确时长控制（靠指令/后期） | 无登记 |
| 长文 | 分段上限 max_text_tokens_per_segment=120（源码默认），长稿须自切 | **最强**：自动按句分块+交叉淡化（100–5000 字/块，淡化 0–200ms，上限 5 万字）、Stories 多轨时间线、有声书 M4B 导出 | 有声书一致性方法已登记，无工具 |
| 附加 | 跨语种克隆（中文参考音说英文等） | 听写输入、Whisper/Parakeet 转写、8 种后期效果、Agent 发声（MCP） | — |
| 许可证（权重） | bilibili 自定义协议，小团队可商用、大规模须单独授权（见 §4） | 逐引擎不同：Qwen/Kokoro/LuxTTS Apache-2.0、Chatterbox MIT 可商用；OmniVoice CC-BY-NC 禁商用；TADA 为 Llama-3.2 条款 | GPT-SoVITS MIT/CosyVoice·Qwen3-TTS Apache-2.0/F5-TTS 权重 CC-BY-NC |
| 硬件 | NVIDIA CUDA 12.8+ 为主，BF16 省显存；官方未公布显存下限（未实测，见 §5） | CPU 可跑（慢）；最低 8GB 内存/5GB 磁盘；引擎显存 150MB–8GB 分档 | GPT-SoVITS 本机未装成（blocked） |

选型结论（六店口径）：
- **探店口播/片头旁白要情绪起伏+精确卡时长** → IndexTTS 首选（情绪解耦+语速+拼音纠菜名），前提是授权音色+GPU+许可证登记齐。
- **无授权真人音色、要快速出多版本/长稿/播客** → Voicebox 预设音色或 VoiceDesign 造声，避开克隆授权问题；引擎只选可商用档（Qwen/Kokoro/Chatterbox），OmniVoice 不进商用片。
- **草稿占位** → 沿用 edge-tts 标注非正式；正式版仍真人优先，AI 配音查授权与标识（音频库 §2 不变）。
- **BGM/歌曲** → ACE-Step 本地生成替代曲库版权风险（见 §6），Suno/Udio 云端仍只登记、生成另批。

## 2. IndexTTS 参数配方（2.5，源码默认值亲读）

| 参数 | 取值/默认 | 用法 |
|---|---|---|
| `spk_audio_prompt` | 单条参考音 | 定音色；只用经授权音色（§4 红线） |
| `emo_audio_prompt` | 独立情绪参考音 | 音色与情绪分离：同一店员音色可悲可喜，情绪音本身也须授权/自录 |
| `emo_alpha` | 0.0–1.0，默认 1.0；文本推情绪时官方建议约 0.6 或更低更自然 | 门店口播建议 0.5–0.7 起测，1.0 易夸张；与 04 的 7 维锁定表同登记 |
| `emo_vector` | 8 元列表 `[happy, angry, sad, afraid, disgusted, melancholic, surprised, calm]` | 无情绪参考音时用；例：探店惊喜感 `[0.6,0,0,0,0,0,0.4,0.2]`（待实测校准，非官方值） |
| `use_emo_text` / `emo_text` | 由台词本身或另给一句情绪描述推向量 | 2.5 须构造时开 `use_qwen_emo=True`，否则报错（README 明示坑） |
| `duration_factor` | 0.5–2.0，默认 1.0，>1 变慢、<1 变快 | 卡片头/口型时长先算目标秒数再反推；极端值音质待实测 |
| 发音控制 | `<行\|XING2>` 式逐字拼音（2.5）；2.0 为裸拼音混排 | 菜名/店名/多音字逐字标注，合法拼音以 `checkpoints/pinyin.vocab` 为准；与 04 数字读法表合并维护 |
| `lang` | ZH/EN/JA/ES/AR | 跨语种克隆时显式指定 |
| 采样默认 | temperature 0.8 / top_p 0.8 / top_k 30 / repetition_penalty 10.0；`use_random` 默认 False，开启降克隆保真 | 正式版保持默认+`use_random=False` 保一致性；多版本试听才开随机并登记种子/参数 |
| 分段 | `max_text_tokens_per_segment=120` | 长稿按句切段逐段生成再拼接，段间查音色漂移（04 口径） |
| 精度 | 2.5 用 BF16、2.0 用 FP16，省显存、质量损失很小（官方） | 显存紧张先开半精度；DeepSpeed 可能变慢，须实测对比 |

性能参照（官方，RTX 4090）：2.5 BF16 RTF 约 0.21（生成 1 秒音频约 0.21 秒），2.0 FP16 约 0.33。仅作量级参照，本机未实测。

## 3. Voicebox 参数与形态要点

- 引擎分工：Qwen3-TTS（克隆+指令控 delivery）、Qwen CustomVoice（9 预设音色+自然语言控）、Qwen VoiceDesign（文字描述造声，免参考音）、Kokoro（82M、54 预设、CPU 实时）、LuxTTS（英文、约 1GB 显存、48kHz）、Chatterbox Multilingual（23 语）、Chatterbox Turbo（英文、副语言标签）、TADA（长连贯 700s+）、OmniVoice（24 语、**权重 CC-BY-NC 禁商用、opt-in**）。
- 副语言标签坑：只有 Chatterbox Turbo 解析 `[laugh][sigh][whispering]` 等标签；Qwen3-TTS/LuxTTS/Chatterbox Multilingual/TADA 会把标签**照字面读出来**。中文稿不要塞标签，情绪靠 Qwen 指令或转 IndexTTS。
- 长文：自动分块（100–5000 字）+交叉淡化（0–200ms），上限 5 万字；Stories 编辑器多轨拼对话/播客；版本管理（原版/效果版/换种子 takes，带来源谱系）适合六店多版本留痕。
- 后期效果 8 种（pedalboard）：变调 ±12 半音、混响、延迟、合唱、压缩、增益 ±40dB、高低通；可存预设并绑音色档案。门店口播只用压缩/增益/高通修整，变调/混响慎用防失真冒充。
- 接口：本地 REST（127.0.0.1:17493，`/generate`、`/speak`、`/transcribe`、OpenAI 兼容 `/v1/audio/speech`）+ MCP 四工具。只登记形态；接入自动化另批，且本地 API 有 DNS rebinding 防护，远程/反代访问先读其 Security 说明。
- 转写侧：Whisper 系+Parakeet TDT 0.6B v3（CC-BY-4.0，须署名）；可作口播稿回听校验（生成音频转写回文本对稿）。

## 4. 参考音频授权红线（只用经授权音色）

- **三件共同红线**：不克隆未授权真人声音（沿用 SKILL.md 禁区）；明星/网红/顾客/达人声音一律不用作参考音，哪怕只作情绪参考音（emo_audio_prompt 同样是声音使用）。
- IndexTTS DISCLAIMER 明示禁止：合成政治人物/公众人物/未经授权个人声音、未经授权将合成声音用于商业目的、深度伪造违法用途。Voicebox RESPONSIBLE_USE 明示：只能克隆本人/经明确许可/合法授权素材，发布合成音频按法律与平台政策披露 AI 生成；工具本身不核验音色归属，责任在使用者。
- 授权登记四要素（每条参考音建档）：说话人身份与同意范围（门店/平台/期限）、原始录音文件与哈希、允许的情绪加工范围、撤回机制。员工离职/达人合作结束即停用对应音色档案。
- 免授权替代路线优先序：真人实录 > Voicebox 预设音色/VoiceDesign 造声（无真人对应）> 经授权员工/机主音色克隆。预设音色也要登记引擎与许可证（§7）。
- AI 标识：AI 配音不冒充门店真人出镜发声而不标识；数字人口型片、直播暖场语音同样标识（平台规则以当期为准）。

## 5. 本地部署硬件门槛（登记，未安装未实测）

| 件 | 门槛 | 备注 |
|---|---|---|
| IndexTTS-2.5 | NVIDIA GPU+CUDA Toolkit 12.8+（Linux/Windows）；uv 管理环境；模型经 HuggingFace/ModelScope 下载到 checkpoints | 官方未公布显存下限，0.8B 参数+BF16 估算不作数，**装机前须实测显存与 RTF**；CPU 路线官方未承诺，不作生产口径 |
| Voicebox | 最低 8GB 内存/5GB 磁盘，推荐 16GB+；macOS Apple Silicon 走 MLX，Windows/Linux NVIDIA 走 CUDA，Linux AMD 走 ROCm，CPU 可跑但慢 | 引擎显存分档：Kokoro 约 150MB、LuxTTS 约 1GB、Chatterbox Turbo 约 1.5GB、Qwen 0.6B 约 2GB、Chatterbox Multilingual 约 3GB、TADA 1B 约 4GB、Qwen 1.7B 约 6GB、TADA 3B 约 8GB（官方文档近似值） |
| ACE-Step v1 | 优化后最大显存约 8GB（`--torch_compile true --cpu_offload true --overlapped_decode true`，Windows 另装 triton-windows）；Python 3.10+ | 官方测速：1 分钟音频 27 步 RTX 4090 约 1.74s、RTX 3090 约 4.70s、M2 Max 约 26.43s；macOS 须 `--bf16 false` |

执行缺口：三件本体均未装、模型未下载、本机 GPU 情况未核。任何装机/下载/付费云 GPU 先报批；技能只装各席自己工作区、永不装 Lenovo（沿用团队规则），门店机不作生成机。

## 6. ACE-Step BGM/歌曲配方（v1 仓，亲读 README+示例参数）

- 输入两件：`tags`（风格/流派/场景逗号分隔，可写 BPM 与乐器，如官方预设 `classical, orchestral, strings, piano, 60 bpm, elegant, instrumental`）+ `lyrics`（结构标签 `[verse][chorus][bridge]` 分段；纯音乐歌词填 `[instrumental]` 或 `[inst]`，歌词区不支持流派结构标签）。
- 官方示例参数（examples/default/input_params 实样）：`audio_duration` 约 170s、`infer_step=60`、`guidance_scale=15`、`scheduler_type=euler`、`cfg_type=apg`、`omega_scale=10`、`guidance_interval=0.5`、`min_guidance_scale=3`、ERG 三开关 true。27 步为快速档（官方测速口径），60 步为质量档；门店 BGM 先 27 步筛曲、定稿 60 步重出并登记种子。
- 时长：最长约 4 分钟（摘要口径）；`audio_duration=-1` 为随机。短视频 BGM 直接按目标秒数生成（如 30/60s），免后期裁切断乐；结尾仍须听检（音频库 §5 选曲先验）。
- 编辑四件套：Retake（换种子变体+差异度）、Repainting（指定时间段局部重生成）、Edit（`only_lyrics` 保旋律改词 / `remix` 改旋律）、Extend（首尾延长）。改词一次只改小段、多段顺序改，防失真（官方限制）。
- 语言：19 种，中文在第一梯队；歌词可唱性沿用 05 的 L02（行长对呼吸、副歌金句独立、专名读音预演，唱错菜名店名整段重生成不硬修）。
- LoRA 生态只登记：Lyric2Vocal（纯人声）、Text2Samples（纯器乐采样）、RapMachine（中文说唱）；训练与第三方 LoRA 许可证逐件另查，不默认可用。
- 与现有分工：词走 super-fiction-poetry/super-copy，曲式和声参考音频库 §7 的 mc-*；ACE-Step 产出进混音前过响度表（§8），AI 音乐标识沿用 05 的 L06。

## 7. 来源与许可证登记（只登记不淘汰，商用前复核当期条款）

| 件 | 代码 | 权重/输出 | 商用要点 |
|---|---|---|---|
| IndexTTS | 随仓 bilibili Model Use License Agreement（非标准开源协议，GitHub 标 Other/NOASSERTION） | 同协议覆盖模型权重与衍生品；第三方组件 BigVGAN/w2v-bert 为 MIT（模型卡口径） | 全球非独占免费许可、未写非商用，小团队可商用；**规模门槛：月活超 1 亿或年收入超门槛须先申请单独商业许可**——中英文本不一致：`LICENSE_ZH.txt` 写年收入超 **1 亿人民币**，英文 `LICENSE` 写 **RMB 1 billion（10 亿）**，按更严的中文版登记，六店远低于任一门槛；禁止用其输出改进其他 AI 模型（自身/衍生/非商用除外）；分发须保留版权声明+协议全文并约束下游；中国法律、上海仲裁。README 另留商用合作邮箱 indexspeech@bilibili.com，做成对外产品前先邮件确认 |
| Voicebox | 源码 MIT；**分发二进制含 GPL-3.0 组件（pedalboard/espeak-ng 等），整体按 GPL-3.0 分发** | 逐引擎：Qwen 系/Kokoro/LuxTTS Apache-2.0、Chatterbox MIT、Whisper Apache-2.0/MIT、Parakeet CC-BY-4.0（须署名）、TADA Llama-3.2 社区许可（商用附条件）、**OmniVoice CC-BY-NC 禁商用** | 六店只用可商用引擎档并逐条登记引擎名；OmniVoice 输出不进商用片；MLX 转换版 Chatterbox 的 S3TokenizerV2 模型卡未声明许可证，Apple Silicon 路线慎用并登记 |
| ACE-Step v1 | Apache-2.0（仓内 LICENSE 原文） | v1-3.5B 权重 Apache-2.0（HuggingFace 模型卡标签）；官方声明生成音乐可商用，同时要求核原创性、披露 AI 参与、改编受保护风格先获许可 | 六店 BGM/歌曲商用路径最干净的一件；但不得用 tags 点名在世艺人风格仿冒（沿用音频库 §7）；v1.5 为后续版本（仓内链接指向独立仓），其权重许可证口径与 v1 不同（公开信息有 MIT/Apache 并存说法），**本轮未亲读 v1.5 仓，不登记结论，用前另查** |

来源（2026-12-31 亲读，commit 以 clone 时为准）：
- IndexTTS https://github.com/index-tts/index-tts （main d9e41aa，README 556 行+LICENSE/LICENSE_ZH.txt/DISCLAIMER+infer_v2_5.py 默认值）
- Voicebox https://github.com/jamiepine/voicebox （main 3448b18，README+RESPONSIBLE_USE.md+docs 安装/引擎显存页）
- ACE-Step https://github.com/ACE-Music/ACE-Step （main 2571b81，README+LICENSE+examples/default 示例参数+ui 组件文案）

## 8. 流水线（与现有音频库拼接）

1. 定音频契约与层级（音频库 §1）→ 稿过导演检查、数字/菜名读法表（04）→ 选路线：真人 / IndexTTS 情绪克隆 / Voicebox 预设或造声 / edge-tts 草稿。
2. 生成：登记引擎+版本+参考音档案+全部参数（emo_alpha/向量/duration_factor/拼音标注/种子）；长稿分段生成，段间查漂移。
3. 回听校验：生成音频用 Whisper 转写回文本与原稿逐字对（多音字/菜名/价格），错一处改拼音标注或重生成该段，不后期硬修。
4. BGM：ACE-Step 按目标时长生成→27 步筛、60 步定稿→节拍点标注（音频库 §5）→与人声混音闪避（音乐床低于人声 12–18dB 播客口径、短视频 -18 至 -25dB）。
5. 母带：两遍 loudnorm 到平台目标（短视频约 -14 LUFS、真峰值 ≤-1 至 -1.5 dBTP），编码后复测（音频库 §4 命令）。
6. 交付登记：音轨文件+响度结论+授权登记（音色/引擎/许可证）+AI 标识状态；制作/审核/认可/上线/效果分开说。

## 9. 坑清单

- IndexTTS 2.5 开 `use_emo_text` 未开 `use_qwen_emo=True` 直接报错；`use_random=True` 降克隆保真，正式版勿开。
- emo_alpha 拉满 1.0 情绪易夸张失真，门店口播从 0.5–0.7 起测；情绪参考音与音色参考音是两条授权，分别建档。
- 拼音标注只支持合法拼音组合，标注错位比不标注更糟；逐字核对后再批量生成。
- Voicebox 标签只在 Chatterbox Turbo 生效，其他引擎照字面读 `[laugh]`；中文稿塞标签必翻车。
- Voicebox 串行队列：一次只跑一个生成，批量出片排队等；本地 API 默认只绑 127.0.0.1，远程访问先读 Security。
- ACE-Step 改词大段一次改易失真，小段顺序改；tags 点名艺人/歌曲有风格侵权风险，只写流派/乐器/BPM/场景。
- ACE-Step macOS 忘关 bf16 报错；Windows torch_compile 需 triton-windows。
- 三件生成结果都可能偶发吞字/怪音/旋律漂移，逐条听检不可省；种子与参数不登记则无法复现定稿。
- 许可证文本会更新（IndexTTS 协议明示新版只约束新使用行为）；每次装机/商用前复核当期 LICENSE，不沿用本文件旧结论。

## 10. 质检（听感/口型/响度）

- [ ] 听感：盲听验收（沿用 TTS 登记口径）——多音字/菜名/价格逐字对、情绪不夸张、语速与口播稿时长对齐、无吞字怪音；转写回对稿通过。
- [ ] 口型（数字人/对口型片）：先定音频再定画面，ffprobe 核总时长、逐句起止填表（音频库 §2 音频先行）；duration_factor 调整后重新核句级对齐，口型漂移段重生成不拉伸硬凑。
- [ ] 响度：整合响度/真峰值实测达音频库 §4 规格表，编码后复测；BGM 闪避到位、人声清晰第一。
- [ ] 授权：参考音档案齐（§4 四要素）、引擎与权重许可证登记、OmniVoice 等禁商用档未混入、AI 标识已打。
- [ ] 状态分开汇报；付费生成/云 GPU/发布另批。

## 11. 六店配方（参数为起测值，装机实测后校准登记）

| 场景 | 路线与配方 |
|---|---|
| 江南公社片头（江南片头） | IndexTTS 授权音色（江南出镜人声经授权）+ emo_vector `[0.3,0,0,0,0,0.2,0,0.6]`（温润平静带一点怀旧，melancholic 慎高）或 emo_alpha 0.5 的温和情绪参考音；duration_factor 1.05–1.1 放慢留白；BGM 用 ACE-Step 纯音乐 tags `chinese folk, guzheng, pipa, soft strings, 65 bpm, warm, nostalgic, instrumental`，时长按片头秒数生成，混音压在人声下并在落版处骤停留白（音频库 §1） |
| 探店口播（六店通用） | 真人优先；AI 版用 IndexTTS 授权音色+emo_alpha 0.6、惊喜句 emo_vector 抬 happy/surprised、价格句 duration_factor 0.95 保清晰；菜名逐字拼音标注；无授权音色时改 Voicebox Qwen CustomVoice 预设音色+自然语言指令“热情但不夸张，语速适中”；BGM ACE-Step `upbeat pop, acoustic guitar, light percussion, 110 bpm, cheerful, instrumental` 30/60s 档，闪避 -18 至 -25dB |
| 直播暖场 BGM（PARTYKING/餐饮直播间） | ACE-Step 纯音乐循环床：PARTYKING 用 `electronic dance, synth, bass, kick drum, 128 bpm, euphoric, instrumental`，餐饮店用 `light jazz, piano, brushed drums, 90 bpm, cozy, instrumental`；一次生成 3–4 分钟多首轮播，loop 接缝听检（音频库 §6），响度统一到 -14 LUFS 附近再进直播链，暖场语音（IndexTTS/Voicebox）与音乐闪避关系先在彩排链验证（直播声音链逐级诊断口径不变） |
| 芝小官/海屿季/苏杭汇差异化 | 同配方换音色档案与 BGM tags（苏杭汇偏江南丝竹、海屿季偏海岛轻快、芝小官偏市井烟火），一店一音色档案不串用，登记表按店分开 |

## 12. 执行缺口与报批闸

- 本体未装、模型未下载、本机 GPU/显存未核、参数未实测：本文件所有起测值（emo 向量、BGM tags、步数档）均为官方文档/示例推导，装机后须小样实测再登记校准值。
- 装机、下载模型、付费云 GPU、对外发布、投放均另批；不克隆未授权声音、不仿冒艺人风格、不冒充真人发声而不标识。
- v1.5（ACE-Step）与 IndexTTS 后续版本许可证用前另查原文，不沿用本文件结论。
