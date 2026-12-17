# 迁移打包盘点 C — 依赖与体积清单

- 盘点时间：2026-12-17（Asia/Shanghai）；只盘点，未打包、未删除、未改动源文件。
- 口径：体积为 `du -s -k` 磁盘占用（MiB）；文件数为 `os.walk(followlinks=False)` 实测，不跟随符号链接。`du -sh` 显示的 1.1G/713M 与下表 MiB 一致（进制/取整差异）。
- 环境：Ubuntu 24.04.5 LTS (noble)，x86_64，4 核，内存 7.8GiB，磁盘 150G（已用 63G / 可用 87G）。

## 1. 目标目录实测

| 路径 | 磁盘占用 | 文件数 | 目录数 | 备注 |
|---|---:|---:|---:|---|
| `~/workspace/custom-skills/` | 1029.4 MiB（du -sh 1.1G） | 40,952 | 6,772 | 顶层 2,236 个条目；最大：ppt-master 83.3、kavi-all-workbench 83.3、mg-styles-15 64.7、video-shotcraft 55.2、huashu-design 48.1、moodreel 46.8 MiB |
| `~/workspace/pipelines/` | 712.3 MiB（du -sh 713M） | 5,104 | 631 | video 702.1 MiB（footage-edit 502、short-drama 173、dish-ad 15、replica 14 MiB）、image-copy 10.1 MiB |
| `~/workspace/character-library/` | 180.1 MiB | 93 | 10 | model-01 目录 49.6 + zip 49.0；model-02 22.6 + zip 21.8；model-03 18.6 + zip 18.5 MiB |
| `~/workspace/custom-connectors/` | 0.2 MiB（164 KiB） | 24 | 7 | 无符号链接、无缓存 |
| `~/memory/` | 3.7 MiB | 79 | 4 | 无大文件（无 >5MiB 文件） |
| 根目录 MD（`~/*.md`，8 个） | 36,769 B 合计 | 8 | — | MEMORY.md 25,600 B；AGENTS.md 7,590；PROACTIVE_PREFERENCES.md 1,457；SOUL.md 795；USER.md 625；TOOLS.md 337；IDENTITY.md 252；HEARTBEAT.md 113 B |

五目录合计约 **1,925.7 MiB**（根目录 MD 可忽略）。

## 2. 可排除项（目标目录内）

| 项 | 位置 | 大小 | 处理建议 |
|---|---|---:|---|
| `.venv` | `pipelines/video/footage-edit/.venv`（1 个，4,920 文件） | 413.2 MiB | **排除**，新机按 §4.2 pip 清单重建；排除后 pipelines 仅约 299.1 MiB / 184 文件 |
| `__pycache__` | custom-skills 148 个；pipelines 2 个 | 16.1 + 0.1 MiB | **排除**，运行时自动再生 |
| `node_modules`（符号链接） | custom-skills 内 12 处 | 本体 0（链接） | **排除链接本身，但必须处理目标**：12 处全部指向盘点范围外的 `~/workspace/workflow-node-audit-20261216/lastmile-wave1/_toolchain/node_modules`（**1.3G**，28,853 文件）。若只迁 custom-skills 不迁该 toolchain，12 个技能（guizang-ppt-skill、moodreel、huashu-design、take-one、bang-motion、design-taste、blog-illustration、raster-to-svg、video-analyze、every-frame-is-code/render、editable-design/font-kit、editable-design/scripts）将断链；新机应按 §5 的 package.json 在原路径 `npm install` 重建后重挂链接，或改各技能独立安装。另有 1 处相对链接 `video-shotcraft/workbench/demosrc -> ../demos`，打包时保留相对链接即可 |
| `vendor/` | custom-skills 12 处 | 约 26.9 MiB（表观） | **不要 blanket 排除**：多为技能自带运行时资产（reel-teleprompter/app/vendor 18M、huashu-design/assets/vendor 4.3M、anidoodle/engine/vendor 3.9M 等），删了技能可能跑不起来；逐个核后再决定 |
| 模型权重（目标内） | custom-skills 内 3 个 onnx | 4.8 MiB | u2netp.onnx 4.4 MiB（video-effects-pack/assets，另有 U2Net Apache-2.0 许可文件同目录）、face_detection_yunet_2023mar.onnx 0.2 MiB ×2（video-effects-pack、clipit/models）。体积小，建议随包带走免重下 |
| 角色库 zip 与目录疑似重复 | character-library 3 个 zip | 89.3 MiB | zip 合计 89.3 MiB ≈ 三个 model 目录合计 90.7 MiB，疑似同内容两份；**校验内容一致后二选一**可省约 89 MiB（本次未做内容比对，不可直接删） |
| `.git` / `cache` / `dist` / `build` | 目标目录内 | — | 未发现 `.git`、`cache`、`.cache` 目录；build/dist 仅零星小文件（<0.2 MiB），可顺手排除 |
| 成片输出（非缓存，业务判断） | pipelines/video/short-drama/output | 单文件约 30.5–31.5 MiB ×3 | 属产出物非依赖，是否随迁由业务决定 |

按「排除 .venv + __pycache__」估算，五目录迁移量约 **1,496 MiB**；再经校验去掉角色库重复 zip 后约 **1,407 MiB**（不含范围外 toolchain 1.3G 与模型权重，见 §3/§6）。

## 3. 模型清单（多在目标目录外，迁移时单独决策：带走或重下）

| 模型 | 位置 | 大小 | 许可（本地证据） | 备注 |
|---|---|---:|---|---|
| faster-whisper-small（CTranslate2） | `~/workspace/media-production-runtime/runtime/dr1217/models/faster-whisper-small/`（model.bin 483,546,902 B，sha256 见 runtime-receipt.json） | 464 MiB | 模型 README 标注 `license: mit`；faster-whisper 代码 MIT（pip 元数据） | DR-1217 离线 ASR 主模型；源自 lastmile-wave2/A 的 HF 缓存快照 |
| Piper 音色 zh_CN-huayan-medium.onnx（+ .onnx.json 4,822 B） | `~/workspace/media-production-runtime/runtime/dr1217/models/piper/` | 61 MiB（onnx 63,201,294 B） | piper-tts 代码 GPL-3.0-or-later（pip 元数据）；**音色模型许可本地无文件、待核**（音色许可随训练数据而定，商用前须查 Piper voices 仓库该音色条目） | DR-1217 离线 TTS；config.json 指向 lastmile-wave2/A/piper-voices 源文件 |
| ISNet isnet-general-use.onnx | `~/workspace/workflow-node-audit-20261216/lastmile-wave2/B/models/` | 171 MiB | Apache-2.0（同目录 LICENSE-ISNet-Apache-2.0.txt） | DR-1217 config.json 的 isnet_model 指向此文件；**不在 media-production-runtime 内，漏迁则抠图断链** |
| U2Net u2net.onnx / u2net_human_seg.onnx | 同上 B/models | 168 + 168 MiB | Apache-2.0（LICENSE-U2Net-Apache-2.0.txt） | u2net.onnx 为 config.json 的 u2net_model；human_seg 是否在用未核 |
| RealESRGAN generalv3_nchw_256x256_fp32.onnx | 同上 B/models | 4.7 MiB | BSD-3-Clause（LICENSE-RealESRGAN-BSD3.txt） | B/models 合计 511 MiB |
| rembg（代码）2.0.93 | `~/workspace/lastmile-tools/venv` | venv 合计 1.4G（含 faster-whisper/onnxruntime/opencv 等 109 包） | MIT（LICENSE-rembg-MIT.txt + pip 元数据） | 默认 u2netp 权重在 `~/.u2net/u2netp.onnx` 4.4 MiB；注意既有结论：rembg 默认模型商用受限、现行用 isnet/u2net，迁移后保持该口径 |
| HF 缓存 faster-whisper tiny / base | `~/.cache/huggingface/hub/` | 75 + 142 MiB | 同上 MIT | 缓存性质，可排除重下；small 在此仅剩空壳目录（真身在 dr1217/models） |
| whisper.cpp ggml-base-q5_1.bin + silero-vad | `~/.cache/whisper.cpp/models/` | 57 MiB + 865 KiB | whisper.cpp MIT（上游）；模型源 OpenAI Whisper MIT | 另有构建/工具：`~/workspace/agent-workflow/tools/whisper-cpp` 143 MiB、`media-production-runtime/v1/tools/whisper-cpp-v196` 55 MiB、~/.cache/whisper.cpp 合计 122 MiB |
| sherpa-onnx parakeet-tdt-0.6b-v2-int8（koubo-autocut） | `~/.cache/koubo-autocut/` | 1.1G（含 tar.bz2 原包） | 未核 | 缓存目录内，排除需重下；许可待核 |
| rtmlib 模型缓存 | `~/.cache/rtmlib/hub` | 668 MiB | 未核 | DWPose 等姿态估计权重缓存，排除需重下 |

DR-1217 运行时整体：`~/workspace/media-production-runtime/runtime/dr1217` 1.2G = venv 641 MiB + faster-whisper-small 464 MiB + piper 61 MiB。venv 可排除按 §4.3 重建；两个模型建议带走（离线、免重下、已有 sha256 回执可校验），ISNet/U2Net 在范围外路径须一并纳入或改 config 指向新位置。

## 4. Python 依赖（pip list 实测）

系统 Python 3.12.3（/usr/bin/python3），pip 24.0。以下为 freeze 全量，新机重建时按对应 venv 分别安装，勿混装（系统版 numpy 1.26.4 与 venv 版 2.5.5 并存是现状）。

### 4.1 系统 pip（48 包，多为 apt 自带）

```
appdirs==1.4.4
attrs==23.2.0
Brotli==1.1.0
certifi==2023.11.17
chardet==5.2.0
contourpy==1.0.7
cycler==0.11.0
decorator==5.1.1
et-xmlfile==1.0.1
fastjsonschema==2.19.0
fonttools==4.46.0
fs==2.4.16
idna==3.6
jsonschema==4.10.3
jupyter_core==5.3.2
kiwisolver==0.0.0
lxml==5.2.1
lz4==4.0.2+dfsg
matplotlib==3.6.3
mpmath==0.0.0
nbformat==5.9.1
numpy==1.26.4
openpyxl==3.1.2
packaging==24.0
pandas==2.1.4+dfsg
pillow==10.2.0
pip==24.0
platformdirs==4.2.0
plotly==5.15.0
pyparsing==3.1.1
pyrsistent==0.20.0
python-dateutil==2.8.2
python-docx==1.1.0
pytz==2024.1
PyYAML==6.0.1
requests==2.31.0
SciPy==1.11.4
seaborn==0.13.2
setuptools==68.1.2
six==1.16.0
sympy==1.12
tenacity==8.2.3
traitlets==5.5.0
typing_extensions==4.10.0
ufoLib2==0.16.0
unicodedata2==15.1.0
urllib3==2.0.7
wheel==0.42.0
```

### 4.2 pipelines venv：`pipelines/video/footage-edit/.venv`（35 包）

```
aiohappyeyeballs==2.7.1
aiohttp==3.14.5
aiosignal==1.4.0
anyio==4.16.0
attrs==26.1.0
av==19.1.0
certifi==2026.11.20
click==8.5.1
ctranslate2==4.9.3
edge-tts==7.4.2
faster-whisper==1.2.1
filelock==4.6.1
flatbuffers==26.12.11
frozenlist==1.8.0
fsspec==2026.9.0
h11==0.16.0
hf-xet==1.8.2
httpcore2==2.18.1
httpx2==2.18.1
huggingface_hub==2.7.0
idna==3.22
multidict==7.3.0
numpy==2.5.5
onnxruntime==1.32.0
packaging==26.4
pip==24.0
propcache==0.5.4
protobuf==7.37.0
PyYAML==6.0.5
tabulate==0.10.0
tokenizers==0.23.3
tqdm==4.70.2
truststore==0.10.5
typing_extensions==4.16.0
yarl==1.25.1
```

### 4.3 DR-1217 venv：`media-production-runtime/runtime/dr1217/venv`（pip-freeze.txt，27 包）

```
anyio==4.16.0
av==19.1.0
click==8.5.1
ctranslate2==4.9.3
faster-whisper==1.2.1
filelock==4.6.1
flatbuffers==26.12.11
fsspec==2026.9.0
h11==0.16.0
hf-xet==1.8.2
httpcore2==2.18.1
httpx2==2.18.1
huggingface_hub==2.7.0
idna==3.22
numpy==2.5.5
onnxruntime==1.32.0
opencv-python-headless==5.1.0.95
packaging==26.4
pathvalidate==3.3.1
pillow==13.0.0
piper-tts==1.9.2
protobuf==7.37.0
PyYAML==6.0.5
tokenizers==0.23.3
tqdm==4.70.2
truststore==0.10.5
typing_extensions==4.16.0
```

### 4.4 lastmile-tools venv：`~/workspace/lastmile-tools/venv`（109 包，含 rembg）

```
aiohappyeyeballs==2.7.1
aiohttp==3.14.5
aiosignal==1.4.0
annotated-doc==0.0.7
annotated-types==0.8.0
anyio==4.16.0
asyncer==0.0.12
attrs==26.1.0
av==15.1.0
brotli==1.2.1
certifi==2026.11.20
cffi==2.1.1
charset-normalizer==3.5.3
click==8.5.1
cloudpickle==3.1.3
ctranslate2==4.9.3
decorator==5.3.2
edge-tts==7.4.2
fastapi==0.168.1
faster-whisper==1.2.1
filelock==4.6.1
filetype==1.2.0
flatbuffers==26.12.11
frozenlist==1.8.0
fsspec==2026.9.0
gradio==6.33.1
gradio_client==2.7.2
groovy==0.1.2
h11==0.16.0
hf-gradio==0.4.1
hf-xet==1.8.2
httpcore==1.0.9
httpcore2==2.18.1
httpx==0.29.0
httpx2==2.18.1
huggingface_hub==2.7.0
idna==3.22
ImageIO==2.38.2
Jinja2==3.1.6
joblib==1.6.0
jsonschema==4.26.0
jsonschema-specifications==2025.9.1
lazy-loader==0.6
librosa==1.0.1
llvmlite==0.50.0
markdown-it-py==4.4.0
MarkupSafe==3.0.4
mdurl==0.1.2
meteorjson==3.13.0
msgpack==1.2.4
multidict==7.3.0
narwhals==2.31.0
networkx==3.7
numba==0.68.1
numpy==2.5.5
onnxruntime==1.32.0
opencv-python-headless==5.1.0.95
opentelemetry-api==1.46.1
packaging==26.4
pandas==3.1.2
pillow==13.0.0
pip==24.0
platformdirs==4.15.1
pooch==1.9.0
propcache==0.5.4
protobuf==7.37.0
pycparser==3.12
pydantic==2.14.4
pydantic_core==2.50.5
pydub==0.25.1
Pygments==2.21.0
pyjianyingdraft==0.3.1
PyMatting==1.1.16
pymediainfo==7.0.1
python-dateutil==4.0.0
python-multipart==0.0.34
pytz==2026.6
PyYAML==6.0.5
referencing==0.37.0
rembg==2.0.93
requests==2.34.2
rich==15.0.0
rpds-py==2026.9.1
safehttpx==0.1.8
scikit-image==0.26.0
scikit-learn==1.10.0
scipy==1.18.1
semantic-version==2.10.0
shellingham==1.5.4
sniffio==1.3.1
soundfile==0.14.0
soxr==1.2.0
starlette==1.10.0
tabulate==0.10.0
threadpoolctl==3.8.0
tifffile==2026.12.12
tokenizers==0.23.3
tomlkit==0.14.0
tqdm==4.70.2
truststore==0.10.5
typer==0.29.3
typing_extensions==4.16.0
typing-inspection==0.4.5
tzdata==2026.6
urllib3==2.8.1
uv==0.13.16
uvicorn==0.40.0
watchdog==6.0.0
yarl==1.25.1
```

## 5. Node 依赖

- Node v24.22.1（apt 包 nodejs 24.22.1-1nodesource1），npm 10.9.4（/opt/hatch-image/bin/npm），bun 1.4.4（/opt/hatch-image/bin/bun）。
- **npm 全局包：空**（`npm ls -g --depth=0` 为 (empty)，/usr/lib/node_modules 无包）。pnpm/yarn 未全局安装（pnpm 12.29.0 只在 toolchain 的 node_modules 内）。
- 真正的 Node 依赖在范围外 toolchain：`~/workspace/workflow-node-audit-20261216/lastmile-wave1/_toolchain/`（node_modules 1.3G + package.json/package-lock.json）。其 package.json dependencies（重建依据，配合 package-lock.json 做 `npm ci`）：

```json
{"@fontsource-variable/bodoni-moda":"^5.3.0","@fontsource-variable/fraunces":"^5.3.0","@fontsource-variable/instrument-sans":"^5.3.0","@fontsource-variable/noto-sans-sc":"^5.3.0","@fontsource-variable/noto-serif-sc":"^5.3.0","@fontsource-variable/roboto-condensed":"^5.3.0","@fontsource-variable/space-grotesk":"^5.3.0","@fontsource-variable/unbounded":"^5.3.0","@fontsource/ma-shan-zheng":"^5.3.1","@fontsource/zcool-xiaowei":"^5.3.0","@remotion/captions":"^4.0.550","@remotion/cli":"^4.0.550","@remotion/renderer":"^4.0.550","@resvg/resvg-js":"^2.6.2","@turf/turf":"^7.5.1","axe-core":"^4.14.1","gsap":"^3.15.1","hyperframes":"^0.10.46","jimp":"^0.14.0","maplibre-gl":"^6.22.0","playwright":"^1.66.0","playwright-core":"^1.66.0","pnpm":"^12.29.0","potrace":"^2.1.8","puppeteer-core":"^26.2.0","react":"^19.3.1","react-dom":"^19.3.1","remotion":"^4.0.550","sharp":"^0.35.6","three":"^0.187.0","tsx":"^4.23.16"}
```

- 注意 Remotion 许可既有结论待查（商用条件），迁移不改变该状态。
- Playwright 浏览器缓存 `~/.cache/ms-playwright` 296 MiB，可排除重装（`npx playwright install`）。

## 6. apt 关键包（dpkg 实测，系统共 799 个已装包）

| 包 | 版本 | 包 | 版本 |
|---|---|---|---|
| python3 | 3.12.3-0ubuntu2.1 | nodejs | 24.22.1-1nodesource1 |
| python3-pip | 24.0+dfsg-1ubuntu1.3 | ffmpeg | 7:8.1.2-2ubuntu2+hatch4（ffmpeg 8.1.2，/usr/bin/ffmpeg） |
| python3-venv | 3.12.3-0ubuntu2.1 | git | 1:2.43.0-1ubuntu7.4 |
| build-essential | 12.10ubuntu1 | curl | 8.5.0-2ubuntu10.16 |
| gcc / g++ | 4:13.2.0-7ubuntu1 | jq | 1.7.1-3ubuntu0.24.04.2 |
| cmake | 3.28.3-1build7 | sqlite3 | 3.45.1-1ubuntu2.9 |
| fonts-noto-cjk | 1:20230817+repack1-3 | rsync | 3.2.7-1ubuntu1.5 |
| fonts-noto / -core / -extra / -mono | 20201225-2 | zip / unzip | 3.0-13ubuntu0.2 / 6.0-28ubuntu4.1 |
| fonts-dejavu-core/-mono | 2.37-8 | libgl1 / libgl1-mesa-dri | 1.7.0-1build1 / 25.2.8-0ubuntu0.24.04.5 |
| fonts-liberation | 1:2.1.5-3 | fonts-noto-color-emoji | 2.047-0ubuntu0.24.04.1 |

- 未安装（新机若需另装，勿假设存在）：blender、imagemagick（convert/magick）、tesseract-ocr、pandoc、sox、espeak-ng、chromium/google-chrome、7z；piper/rembg/uv 也不在 PATH（只在各自 venv 内）。
- ffmpeg 版本带 `+hatch4` 后缀为本机镜像定制构建，新机 apt 默认 ffmpeg 版本可能不同，滤镜行为需复验。

## 7. 缓存总览（目标目录外，默认排除）

`~/.cache` 合计 4650 MiB，主要项：pip 1.4G、koubo-autocut 1.1G（模型，见 §3）、uv 675M、rtmlib 668M（模型）、ms-playwright 296M、huggingface 216M（模型）、whisper.cpp 122M、media-sensitive 96M、magpie 82M、hatch-thumbnails 43M。pip/uv/playwright/thumbnails 类纯缓存直接排除；模型类缓存（koubo/rtmlib/hf/whisper.cpp）排除=重下，按 §3 决策。

## 8. 迁移建议汇总

1. 必带：custom-skills（去 __pycache__）、pipelines（去 .venv）、character-library（zip/目录校验后二选一）、custom-connectors、~/memory、根目录 8 个 MD；约 1.41–1.50 GiB。
2. 断链风险（最易漏）：custom-skills 的 12 处 node_modules 链接 → 范围外 toolchain 1.3G（带 package.json+lock 重建或整带）；DR-1217 config.json 指向的 ISNet/U2Net 在 lastmile-wave2/B/models（511 MiB）不在 runtime 内。
3. 模型：faster-whisper-small 464 MiB + Piper 音色 61 MiB 建议带走（有 sha256 回执）；ISNet 171 + U2Net 168 MiB 带走或重下二选一并改 config；其余缓存模型默认重下。
4. 重建清单已齐：4 份 pip freeze（§4）、toolchain package.json（§5）、apt 关键包（§6）；npm 全局为空，无需迁移。
5. 许可待核项：Piper zh_CN-huayan-medium 音色、koubo parakeet 模型、rtmlib 权重、Remotion（既有）；已确认：faster-whisper/Whisper MIT、rembg MIT、ISNet/U2Net Apache-2.0、RealESRGAN BSD-3、onnxruntime MIT、piper-tts 代码 GPL-3.0-or-later。
