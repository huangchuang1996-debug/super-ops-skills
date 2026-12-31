# Librosa 子文件亲读增量（super-audio references/10）

> E 组第二轮补透，2026-12-31。承接 08 号（分析机制与六店落点），本文件补子文件级 API 参数表、输入输出格式、失败返工与许可原文钉死。只登记不运行：不装本体、不跑分析。响度母带仍以音频库为准，librosa 不替代 LUFS。入口不变，SKILL.md 本轮不改。

## 1. 亲读清单与许可钉死

亲读：根目录清单（docs/librosa/tests/benchmarks、LICENSE.md、README.md、pyproject.toml、AGENTS.md）、README 全文、LICENSE.md 全文、官方 API 文档 beat_track 页与 onset 模块页摘录。

- 许可：ISC License 原文——Copyright (c) 2013--2026, librosa development team；允许为任何目的（含收费）使用/复制/修改/分发，条件是所有副本保留版权与许可声明；软件按「AS IS」提供、无担保。商用无障碍，交付物附带代码时保留声明即可。
- 定位原文：Python 音频与音乐信号处理库，为音乐信息检索（MIR）系统提供基础算法与工具。文档在 librosa.org/doc，含教程/API 参考/变更日志；安装面 PyPI 与 conda-forge 两路（本轮不装），可选依赖与高级配置见文档指南（未亲读，装机时核）。
- 版本登记纪律：README 给出引用法（0.10.2+ 用 librosa.cite()，1.0+ 可取 BibTeX），侧面说明版本跨度大；分析产物必须登记 librosa 版本，换版重跑拍点表，不混用旧表。当前最新版本号本轮未在 README 原文核到，不填。

## 2. API 参数槽位表（官方文档口径）

### 2.1 节拍 beat_track

签名要点（1.0.1 文档页）：beat_track(y=None, sr=22050, onset_envelope=None, hop_length=512, start_bpm=120.0, tightness=100, trim=True, bpm=None, prior=None, units='frames', sparse=True)，全关键字参数。

| 槽位 | 作用 | 六店纪律 |
|---|---|---|
| y / sr | 音频时序与采样率 | sr 与文件实测一致登记，默认 22050 是分析采样率不是文件采样率 |
| onset_envelope | 预计算 onset 强度包络，可替代 y 输入 | 与 onset_strength 同参链登记，防包络与拍点参数脱节 |
| hop_length=512 | 帧移，决定时间分辨率 | hop 越小越细越慢；拍点表注明 sr/hop，换参全表重跑 |
| start_bpm=120.0 | 速度先验中心 | 舞曲/慢歌分别给先验，防倍频/半频误判 |
| tightness=100 | 拍点贴合估计速度的紧度 | 速度漂移的现场录音调低并听校 |
| trim=True | 修剪首尾弱 onset 拍点 | 前奏弱拍有意保留时关 trim 并登记 |
| bpm / prior | 已知速度或先验分布注入 | 有可靠 BPM 来源时注入，不与 start_bpm 混填 |
| units | frames/samples/time | 交付统一换算秒，表头写明单位 |
| sparse | 稀疏/稠密输出形态 | 交剪辑侧用稀疏时间表 |

三阶段机制（文档原文）：测 onset 强度→由 onset 相关估计速度→选与估计速度近似一致的 onset 峰为拍点。无 onset 可测时估计 0 BPM 并返回空表——空表是失败信号不是「无节拍」结论，返工查音轨是否静音/损坏/选错文件。
变速曲目：feature.tempo 以 aggregate=None 出时变速度数组，beat_track 可吃时变估计（官方动态节拍教程口径）；直播切片配乐遇变速段用此路，不用单 BPM 硬套全曲。

### 2.2 Onset onset_detect / onset_strength

签名要点（1.1.0 文档页）：onset_detect(y=None, sr=22050, onset_envelope=None, hop_length=512, backtrack=False, energy=None, units='frames' 等, normalize=True, sparse=True, **kwargs 透传 peak_pick)。

| 槽位 | 作用 | 纪律 |
|---|---|---|
| backtrack | 回溯到能量谷对齐真实起音 | 卡点切点默认开，防晚半拍；拟音对位听校 |
| onset_envelope | 预计算包络输入 | 与 beat 共用同一包络时登记聚合方式（mean/median） |
| units | frames/samples/time | 同上统一秒 |
| peak_pick 透传参 | 峰值挑选阈值/间隔等 | 调参只动一参并登记，onset 密度异常先查此 |
| onset_strength | 频谱通量类包络计算，可指定 aggregate 与特征源 | 混响/重压缩成品曲先 HPSS 分打击层再测 |

机制：onset 强度包络上挑峰定位起音事件；参数经大规模调优（文档口径），默认先跑、听校后微调，不凭感觉乱改。

### 2.3 特征与分离（08 号机制的槽位化）

| API 面 | 输出形态 | 六店用途与纪律 |
|---|---|---|
| feature.melspectrogram / mfcc（n_mfcc 槽位） | Mel 谱 / MFCC 矩阵（系数×帧） | 音色指纹判同曲同版、防换轨；不判好听 |
| feature.chroma_cqt / chroma_stft | 12 音级×帧色度 | 调性/和弦走向参考，撞调听感定案 |
| feature.spectral_centroid/bandwidth/rolloff、zero_crossing_rate | 逐帧标量曲线 | 亮度/闷亮量化、转码高频丢失标记，与听感并列 |
| feature.rms | 逐帧能量曲线 | 高潮位置、安静前奏长度量化 |
| effects.hpss | 谐波/打击两路时序 | 测拍看打击层、查鼓点抢口播；产物不作分轨母带，伪影明示 |
| feature.tempogram / tempo | 局部自相关/速度估计 | 段落能量与变速判断 |
| segment 面（自相似分段） | 段落边界与段能量 | 长曲选高潮段、切片配乐段落对齐（具体函数名装机时按当期 API 参考核，本轮未逐字亲读 segment 页） |

共同输入纪律：y 为单声道化后的时序数组（多声道支持以各函数文档为准），sr 全链一致；分析前 ffprobe 核文件/时长/采样率，以文件 0 为起点，裁过前奏的 offset 全链一致（音频库 §5）。

## 3. 输入输出格式登记

- 输入：音频文件解码后的 y+sr（文件本体不动，分析只读）。
- 输出四表（与音轨同目录、文件名带音轨版本）：BPM 与拍点秒表、onset 秒表、段落表（起止秒+段能量）、特征摘要（MFCC/色度/谱质心均值等，注明 sr/hop/版本）。
- 交接：拍点表交 super-video-assemble 卡点（重拍落菜品特写/价格条揭开帧）；段落表交切片配乐；特征摘要交选曲先验。估计值属性写进交付说明，人工校正处逐处标注。

## 4. 失败返工表

| 失败 | 判据 | 返工 |
|---|---|---|
| BPM 倍频/半频 | 听校拍点密一倍/疏一倍 | 改 start_bpm 先验区间或注入 bpm/prior，重跑全表 |
| 拍点漂移 | 副歌后拍点渐偏 | 查变速：改时变 tempo 路径或分段测拍 |
| onset 糊成片 | 混响/重压缩成品曲 | HPSS 后测打击层；仍糊则人工标重拍，不硬用 |
| onset 晚半拍 | 切点总迟于鼓点 | 开 backtrack 并听缝 |
| 空拍点表（0 BPM） | 返回空 | 查文件静音/损坏/选错轨，不交付空表 |
| 换轨后旧表误用 | MFCC/时长/能量与登记不符 | 旧标记全废重标（音频库 §5） |
| 特征数值当质量结论 | 以 BPM/色度否决选曲 | 回听感与授权登记，数值只作候选筛选 |

## 5. 六店落点（槽位级）

| 场景 | 槽位组合 |
|---|---|
| 卡点燃剪 | beat_track（start_bpm 按曲风）+ onset backtrack → 拍点表交 assemble |
| BGM 选曲先验 | tempo + rms 能量曲线 + 段落表先筛，听感定案 |
| 直播切片配乐 | 段落边界对齐切片起止，变速段时变 tempo |
| 拟音对位 | onset 候选对动作帧，滋滋/脆响人工听校 |
| 音轨版本核对 | mfcc+时长+rms 比对，防换轨 |

## 6. 未核项与路线

- 当前最新版本号与 Python 版本要求：README 原文未给，装机时查 PyPI/文档变更日志钉死。
- segment 分段具体函数签名、load 解码后端与可选依赖：装机时读 API 参考与安装指南补钉。
- docs/ 教程页未逐篇亲读：本文件只用 README+LICENSE+beat/onset 两 API 页，教程细节需要时再读。

## 积木来源

- librosa/librosa（ISC）：2026-12-31 亲读根目录、README 全文、LICENSE.md 全文、beat_track/onset 官方 API 文档，摘参数槽位重写，未安装、未运行、未复制代码。
