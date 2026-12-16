# Python 媒体分析 venv 实测收据

- 时间：2026-12-03 18:29–18:32 CST（2026-12-03T10:29–10:32 UTC）
- 工作目录：`~/workspace/media-production-runtime/v1/tools/python-media/`
- 范围：只做 Python 媒体分析 venv 这一路；未动 skill-router、custom-skills、其他工具目录；未上传、未联网到非 PyPI、未改已有技能；测试素材全部为 ffmpeg 合成，未用用户私密素材。
- 来源：仅 pypi.org（pip 默认源）。

## 1. 基线

命令原文：

```sh
python3 --version; pip3 --version
python3 -c "import librosa; print('librosa', librosa.__version__)"
python3 -c "import cv2; print('cv2', cv2.__version__)"
python3 -c "import scenedetect; print('scenedetect', scenedetect.__version__)"
which ffmpeg ffprobe; ffmpeg -version | head -n 2
```

结果（退出码 0，指 exec 本身；三个 import 各自报 ModuleNotFoundError）：

- `Python 3.12.3`
- `pip 24.0 from /usr/lib/python3/dist-packages/pip (python 3.12)`
- 系统 Python：`librosa` 无、`cv2` 无、`scenedetect` 无，均为 `ModuleNotFoundError: No module named '<名>'`
- `ffmpeg` / `ffprobe`：`/usr/bin/ffmpeg`、`/usr/bin/ffprobe`，`ffmpeg version 8.1.2`

## 2. 新建 venv

命令原文：

```sh
python3 -m venv ~/workspace/media-production-runtime/v1/tools/python-media/venv
```

- 退出码：0
- venv Python：`Python 3.12.3`，`~/workspace/media-production-runtime/v1/tools/python-media/venv/bin/python`
- venv pip：`pip 24.0 from /home/hatch/workspace/media-production-runtime/v1/tools/python-media/venv/lib/python3.12/site-packages/pip (python 3.12)`
- 之后所有 pip / python 调用只用该 venv 的 `./venv/bin/pip` / `./venv/bin/python`，未动系统 Python。

## 3. 安装（PyPI，固定版本）

命令原文：

```sh
cd ~/workspace/media-production-runtime/v1/tools/python-media
./venv/bin/pip install --no-input librosa==1.0.1 "scenedetect[pyav]==0.7.3" 2>&1 | tee install.log; echo "PIP_EXIT:${PIPESTATUS[0]}"
```

- 退出码：0（`PIP_EXIT:0`）
- 完整日志：`install.log`（11K，本目录）
- 日志尾部原文：

```text
Installing collected packages: urllib3, typing-extensions, tqdm, threadpoolctl, pycparser, platformdirs, packaging, numpy, narwhals, msgpack, llvmlite, idna, decorator, cloudpickle, click, charset_normalizer, certifi, av, soxr, scipy, requests, opencv-python, numba, lazy_loader, joblib, cffi, soundfile, scikit-learn, scenedetect, pooch, librosa
Successfully installed av-19.0.2 certifi-2026.11.20 cffi-2.1.1 charset_normalizer-3.5.3 click-8.5.1 cloudpickle-3.1.3 decorator-5.3.2 idna-3.20 joblib-1.6.0 lazy_loader-0.6 librosa-1.0.1 llvmlite-0.50.0 msgpack-1.2.4 narwhals-2.30.0 numba-0.68.1 numpy-2.5.5 opencv-python-5.1.0.95 packaging-26.4 platformdirs-4.14.9 pooch-1.9.0 pycparser-3.12 requests-2.34.2 scenedetect-0.7.3 scikit-learn-1.9.1 scipy-1.18.1 soundfile-0.14.0 soxr-1.2.0 threadpoolctl-3.8.0 tqdm-4.70.1 typing-extensions-4.16.0 urllib3-2.8.0
```

### pip freeze（关键行，完整版见 `freeze.txt`）

命令原文：`./venv/bin/pip freeze | tee freeze.txt`

```text
av==19.0.2
librosa==1.0.1
numba==0.68.1
numpy==2.5.5
opencv-python==5.1.0.95
scenedetect==0.7.3
scipy==1.18.1
soundfile==0.14.0
```

venv 内 import 验证（退出码 0）：

```sh
./venv/bin/python -c "import librosa, scenedetect, cv2, av; print('librosa', librosa.__version__); print('scenedetect', scenedetect.__version__); print('cv2', cv2.__version__); print('av', av.__version__)"
# librosa 1.0.1 / scenedetect 0.7.3 / cv2 5.1.0 / av 19.0.2
```

### 关于 opencv-python-headless：未另装

安装过程无缺依赖报错。`scenedetect==0.7.3` 本身依赖 `opencv-python`，pip 已随装 `opencv-python==5.1.0.95`（非 headless）。按任务要求“只加报错真正缺的那一项”，因此未加装 `opencv-python-headless`（另装会与已装的 `opencv-python` 冲突）。

## 4. 合成测试素材（ffmpeg，未用真实素材）

### 4a. 120 BPM 点击轨

第一次命令（失败，见 §7）：

```sh
ffmpeg -y -f lavfi -i "aevalsrc=sin(2*PI*1000*t)*lt(mod(t,0.5),0.05):s=22050:d=4" -ac 1 tests/click-120bpm.wav
```

成功命令原文（转义 lavfi 内的逗号）：

```sh
ffmpeg -y -f lavfi -i "aevalsrc=sin(2*PI*1000*t)*lt(mod(t\,0.5)\,0.05):s=22050:d=4" -ac 1 tests/click-120bpm.wav
```

- 退出码：0
- 设计：1000 Hz 正弦，每 0.5 s 一个 0.05 s 短音，共 4 s；理论拍点 0.0 / 0.5 / 1.0 / 1.5 / 2.0 / 2.5 / 3.0 / 3.5 s（120 BPM = 0.5 s/拍）
- 文件：`tests/click-120bpm.wav`，173K
- ffprobe：

```text
codec_name=pcm_s16le
sample_rate=22050
channels=1
duration=4.000000
size=176478
```

### 4b. 小样片（场景切点）

命令原文：

```sh
ffmpeg -y -f lavfi -i color=c=red:s=1280x720:r=30:d=3 -f lavfi -i color=c=blue:s=1280x720:r=30:d=3 -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0[v]" -map "[v]" -c:v libx264 -pix_fmt yuv420p -r 30 tests/sample-cuts.mp4
```

- 退出码：0
- 设计：前 3 s 纯红、后 3 s 纯蓝，共 6 s，1280×720，30 fps；理论切点 3.0 s（第 90 帧边界）
- 文件：`tests/sample-cuts.mp4`，11K
- ffprobe：

```text
codec_name=h264
width=1280
height=720
r_frame_rate=30/1
duration=6.000000
size=11233
```

## 5a. librosa 实测

脚本：`tests/test_librosa.py`（venv python 运行；输出存 `tests/librosa-output.txt`）

命令原文：

```sh
./venv/bin/python tests/test_librosa.py 2>&1 | tee tests/librosa-output.txt
```

- 退出码：0（修正后；第一次运行见 §7）
- 输入：`tests/click-120bpm.wav`，`librosa.load(sr=22050, mono=True)`，88200 采样，4.000 s，`max_amp=1.000`
- 方法：`librosa.beat.beat_track(y, sr, units="time")` + `librosa.onset.onset_detect(y, sr, units="time", backtrack=False)`
- 实测 tempo：**117.454 BPM**（理论 120 BPM，误差 −2.546 BPM，−2.1%）
- 实测 beats：`[0.534, 1.022, 1.533, 2.020, 2.531, 3.019, 3.529]`
- 实测 onsets：`[0.093, 0.511, 1.022, 1.509, 2.020, 2.508, 3.019, 3.506]`

拍点对照（允许 ±0.05 s）：

| 理论拍点 (s) | 最近 beat (s) | beat 误差 (s) | 是否 ≤0.05 | 最近 onset (s) | onset 误差 (s) | 是否 ≤0.05 |
|---:|---:|---:|:---:|---:|---:|:---:|
| 0.0 | 0.534 | +0.534 | 否 | 0.093 | +0.093 | 否 |
| 0.5 | 0.534 | +0.034 | 是 | 0.511 | +0.011 | 是 |
| 1.0 | 1.022 | +0.022 | 是 | 1.022 | +0.022 | 是 |
| 1.5 | 1.533 | +0.033 | 是 | 1.509 | +0.009 | 是 |
| 2.0 | 2.020 | +0.020 | 是 | 2.020 | +0.020 | 是 |
| 2.5 | 2.531 | +0.031 | 是 | 2.508 | +0.008 | 是 |
| 3.0 | 3.019 | +0.019 | 是 | 3.019 | +0.019 | 是 |
| 3.5 | 3.529 | +0.029 | 是 | 3.506 | +0.006 | 是 |

结论：librosa 可用。0.5–3.5 s 的 7 个拍点 beat/onset 全部在 ±0.05 s 内（最大误差 0.034 s）。0.0 s 处：beat_track 未检出该拍（首个 burst 在文件起点，无前置帧可建节拍，属边界效应）；onset 检出 0.093 s，误差 +0.093 s，超 ±0.05 s。tempo 估计 117.454 BPM，比理论 120 低 2.5 BPM，4 秒短素材的 beat_track 估计有此量级偏差，属实测值而非标称值。

## 5b. scenedetect 实测

脚本：`tests/test_scenedetect.py`（`detect(..., ContentDetector(threshold=27.0))`；输出存 `tests/scenedetect-output.txt`）

命令原文：

```sh
./venv/bin/python tests/test_scenedetect.py 2>&1 | tee tests/scenedetect-output.txt
./venv/bin/scenedetect -i tests/sample-cuts.mp4 detect-content list-scenes
```

- Python API 退出码：0；CLI 退出码：0
- 后端实测：`from scenedetect import open_video; open_video('tests/sample-cuts.mp4')` 返回 `<class 'scenedetect.backends.opencv.VideoStreamCv2'>`，即 **OpenCV 后端**。PyAV（`av==19.0.2`）也已装，但默认 `detect()` / `open_video()` 走的是 OpenCV，未走 PyAV。
- 实测场景：2 个

| 场景 | 起始 (s) | 结束 (s) | 帧 |
|---:|---:|---:|---:|
| 0 | 0.000 | 3.000 | 0–90 |
| 1 | 3.000 | 6.000 | 90–180 |

- 实测切点：**3.000 s**；理论切点 3.0 s；误差 **0.000 s**
- CLI 同样输出：`Detected 2 scenes, average shot length 3.0 seconds`，时间码列表 `00:00:03.000`，180 帧、0.3 s 处理（平均 637.56 FPS）。CLI 另写 `sample-cuts-Scenes.csv`（本目录，318 字节），内容与上表一致。
- 唯一说明：`get_seconds()` / `get_frames()` 在 0.7.3 报 `DeprecationWarning`（建议用 `.seconds` / `.frame_num` 属性），不影响结果。

## 6. 结论

| 项 | 是否可用 | 实测数值 | 缺什么 |
|---|---|---|---|
| librosa 1.0.1（venv） | 是 | tempo 117.454 BPM（理论 120，−2.5）；0.5–3.5 s 拍点 beat/onset 全部 ≤±0.05 s，最大 0.034 s；0.0 s 拍 beat 未检出、onset 误差 +0.093 s | 无；4 秒短素材 tempo 估计本身有约 2 BPM 偏差，正式用建议用更长 / 真实音乐复核 |
| scenedetect 0.7.3（venv） | 是 | 切点 3.000 s，误差 0.000 s；2 场景 0–3 s / 3–6 s；后端 OpenCV（`VideoStreamCv2`），PyAV 已装但默认未用 | 无；未另装 opencv-python-headless，因 scenedetect 已自带 opencv-python 5.1.0.95 |

## 7. 失败 / blocker 记录（原文）

1. 点击轨第一次生成失败——lavfi 表达式内逗号未转义：
   - 命令：`ffmpeg -y -f lavfi -i "aevalsrc=sin(2*PI*1000*t)*lt(mod(t,0.5),0.05):s=22050:d=4" -ac 1 tests/click-120bpm.wav`
   - 错误原文：`[AVFilterGraph @ 0x616e56ecf540] Error parsing filterchain 'aevalsrc=sin(2*PI*1000*t)*lt(mod(t,0.5),0.05):s=22050:d=4' around:` / `Error processing filtergraph: Invalid argument` / `Error opening input files: Invalid argument`；文件未生成。
   - 修复：逗号转义为 `mod(t\,0.5)\,0.05`，重跑成功（§4a）。注：该命令经 `| tail` 后 `$?` 取的是 tail 的退出码，文件不存在才是真实失败证据，已在收据中按文件核实。
2. librosa 脚本第一次运行失败——脚本 bug，非 librosa 故障：
   - 错误原文：`TypeError: only 0-dimensional arrays can be converted to Python scalars`（`float(tempo)` 处；librosa 1.0.1 的 `beat_track` 返回的 tempo 是数组）。
   - 修复：脚本改为 `float(np.asarray(tempo).flat[0])`，重跑成功，退出码 0（§5a）。
3. 无其他 blocker：安装 0 报错、未缺依赖、未上传、未改已有技能。

## 8. 产物清单

- `~/workspace/media-production-runtime/v1/tools/python-media/venv/` — 隔离 venv（Python 3.12.3，pip 24.0）
- `~/workspace/media-production-runtime/v1/tools/python-media/install.log` — pip 安装完整日志
- `~/workspace/media-production-runtime/v1/tools/python-media/freeze.txt` — pip freeze 全量
- `~/workspace/media-production-runtime/v1/tools/python-media/tests/click-120bpm.wav` — 120 BPM 点击轨，4.000 s
- `~/workspace/media-production-runtime/v1/tools/python-media/tests/sample-cuts.mp4` — 红/蓝切点样片，6.000 s，1280×720，30 fps
- `~/workspace/media-production-runtime/v1/tools/python-media/tests/test_librosa.py`、`tests/test_scenedetect.py` — 实测脚本
- `~/workspace/media-production-runtime/v1/tools/python-media/tests/librosa-output.txt`、`tests/scenedetect-output.txt` — 实测输出
- `~/workspace/media-production-runtime/v1/tools/python-media/sample-cuts-Scenes.csv` — scenedetect CLI 写出的场景表
- `~/workspace/media-production-runtime/v1/tools/python-media/receipt.md` — 本收据
