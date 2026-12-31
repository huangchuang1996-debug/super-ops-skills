# WhisperX 强制对齐支线（super-video-subtitle references/04）

> 来源：m-bain/whisperX，2026-12-31 读原件深挖提炼。约27,298星，BSD-2-Clause（只登记），v3.8.6 稳定/3.8.7rc1，活跃。本体未装未验：本文件是可选支线机制，不替代 faster-whisper 主线（字幕规范库口径不变）；装机与账号动作须先报批。

## 何时升级到 WhisperX（判据）

- faster-whisper 原生 word-timestamps 够用（普通口播字幕、句级节奏）→ 不升级，省依赖。
- 逐字卡拉OK花字触发点要音素级精度、双人对话（顾客/店员）要说话人分离上色、直播回放按说话人切片 → 升级 WhisperX。
- 代价：torch 2.8 重依赖、Python ≥3.10<3.14、GPU 显存与 CUDA 12.8 门槛（下表），装前先报批。

## 三段流水线机制

1. 转写：faster-whisper 后端 + VAD 预切分批推理（large-v2 宣称约70×实时）；VAD 减少静音/音乐幻听；默认不带上文条件降幻觉，`--interleaved_context` 可开上下文批处理改善标点与专有名词（2026 新增）。
2. 词级时间戳：wav2vec2 音素强制对齐（动态规划），精确到词/字；`--highlight_words` 在 SRT 逐词高亮，字级对齐可出 char alignments。
3. 说话人分离：`--diarize --min_speakers/--max_speakers`，pyannote 出 speaker 后落到词级。**门槛：分离模型需 Hugging Face 接受协议 + token，属账号动作须机主本人**；无 token 只走转写+对齐两段。分离模型 CC-BY-4.0 登记。

## 中文与兜底规则

- 中文对齐模型默认 jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn，zh 按无空格语言处理；无默认模型的语言须自找 wav2vec2 并指定 align_model。
- 数字/货币等不在对齐字典的词（如价格、年份）可能无时间戳：团单口播价格词高亮须兜底——相邻词插值并标注推定，或回退句级显示，不假装精确。
- 重叠语音处理差、分离远非完美：双人抢话段人工复核。
- 输出走 SRT/JSON 再转 ASS（.ass 直出已移除）；与现有字幕规范库的样式/烧录链衔接。

## 硬件与调参顺序

| 项 | 档位 |
|---|---|
| GPU | large-v2 + beam 5 需 <8GB 显存；先装 CUDA 12.8 |
| 显存不足调参序 | 减小 batch_size（至4）→ compute_type int8 → 换小模型 |
| CPU 档 | int8 + cpu 可跑但慢，只做小批量验证 |
| 加速 | 可选 fast 扩展（numba）对齐加速30–100×，无则回退 PyTorch |

关键参数：`--model large-v2/v3`、`--batch_size`、`--compute_type float16/int8`、`--device cuda/cpu`。安装 `pip install whisperx` 或 `uvx whisperx`，另需 ffmpeg——均未执行，装前报批。
