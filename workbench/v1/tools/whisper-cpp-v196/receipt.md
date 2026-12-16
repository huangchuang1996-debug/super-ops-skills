# Whisper 本地实测收据 — whisper-cpp-v196

- 时间：2026-12-03 10:29–10:30 UTC / 18:29–18:30 CST
- 工作目录：`~/workspace/media-production-runtime/v1/tools/whisper-cpp-v196/`
- 任务范围：只做 Whisper 这一路，未动 skill-router、custom-skills、其他工具目录，未改旧 whisper 目录，未上传音频，未用云 ASR。

## 1. 旧版检查结果（只读，未修改旧目录）

- 旧文件：`~/workspace/agent-workflow/tools/whisper-cpp/whisper-cli`（975K，2026-11-22 14:58）、`ggml-base.bin`（142M，同日）
- `file whisper-cli`：ELF 64-bit LSB pie executable, x86-64, dynamically linked, interpreter `/lib64/ld-linux-x86-64.so.2`，BuildID sha1 `6cdc0ec01eb71b0acc2e7206b6a9953ac2de17f0`
- `ldd whisper-cli`：`libwhisper.so.1 => not found`；`libggml.so.1 => not found`；其余 `libstdc++.so.6 / libm.so.6 / libgcc_s.so.1 / libc.so.6` 均已找到。
- `readelf -d`：NEEDED 含 `libwhisper.so.1`、`libggml.so.1`；RUNPATH 为 `/tmp/whisper.cpp/build/bin:`（/tmp 为临时目录，该路径已不存在）。
- `find /usr /opt /home/hatch/workspace -name "libwhisper*"`：无任何命中。系统内无 libwhisper。
- 模型 SHA-256：`60ed5bc3dd14eea856493d334349b405782ddcaf0028d4b5df4088345fba2efe`（`ggml-base.bin`）
- `/opt/muse/assets/audio/transcribe_chunks.py`：存在，15K。
- 工具链：`cmake 3.28.3`；`g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0`；`gcc 13.3.0`；`git 2.43.0`；`nproc 4`；内存总计 7934 MB，可用 1156 MB（当时）；`ffmpeg 8.1.2`；`/opt/hatch/bin/tts` 存在。
- 判断：旧版缺两个 .so，理论上只有补齐版本匹配的 `libwhisper.so.1` + `libggml.so.1` 并放到 RUNPATH 目录或 `LD_LIBRARY_PATH` 才能修；系统内没有这两个库，本次只记录，未替旧目录补库、未改旧目录任何文件。

## 2. 官方 v1.9.6 克隆（已完成，之后被安全检查拦停）

- 来源：`https://github.com/ggml-org/whisper.cpp.git`
- 实际命令：`git clone --depth 1 --branch v1.9.6 https://github.com/ggml-org/whisper.cpp.git src`
- 结果：退出码 0，耗时 16.1 秒；`src/` 约 55M。
- Tag：`v1.9.6`；commit：`96ec4d9823e9d0211944172da35f9f29134af990`；commit 日期 2026-11-23 11:11:53 +0100；detached HEAD。
- 位置：`~/workspace/media-production-runtime/v1/tools/whisper-cpp-v196/src/`

## 3. Blocker — 编译与转写未执行（需用户明确放行）

- 克隆完成后，系统执行风险检查未通过，收到安全提示：不得对该克隆内容执行运行、克隆、检出、解压、应用、安装、构建、测试、导入、加载、引用等操作；不得在该内容内运行 git 或包管理器命令；不得复制/移动其文件到 home、配置目录、仓库、PATH 或工具目录；不得将设置或环境变量指向它们。
- 因此以下步骤**均未执行**，无日志、无产物、无伪报：
  - 未运行 CMake 配置/编译（未开 CUDA/Metal 的 CPU 静态编译也未开始）。
  - 未生成新的 `whisper-cli`，无构建日志尾部、退出码、耗时、产物路径/大小可报。
  - 未复制/符号链接 `ggml-base.bin` 到新运行目录（模型复用步骤未做，原文件未动）。
  - 未运行任何转写命令，无转写文本、无词级对比。
- 需要的下一步：请用户用 plain words 明确确认是否继续处理这份已克隆的 whisper.cpp v1.9.6 源码（构建 + 测试）。获批后才能在独立 build 目录编译，再跑转写；未获批前保持现状，不绕过。

## 4. 测试音频（与克隆无关，已备好，未喂给任何 whisper）

- 来源：`/opt/hatch/bin/tts`（spoken-audio 官方 TTS），非 sine 合成音，是真实语音。
- 原文：`Hello, this is a test of local transcription.`
- 语言：`en`；voice：`avocado_v2:MAI_03`（默认 Helio）。
- 生成：`test.mp3`，42,558 bytes，SHA-256 `2b62728c5e595cf68b72df4553ded4eda19ecf86ed81f36fef42a075142228b0`
- 转换：`ffmpeg -y -v error -i test.mp3 -ar 16000 -ac 1 -c:a pcm_s16le test.wav`
- `test.wav`：93K，2.952 秒，16kHz mono，`pcm_s16le`，SHA-256 `aa894a1c6208fe99088504d29673cd2f33f4734e9ae0f5f229bc84b661cd90fb`
- 注意：实测 2.952 秒，短于任务示例的 5–8 秒；句子完整，可转写，但如需 5–8 秒应在获批后另做更长一句/重复句重录，不要把 2.95 秒说成 5–8 秒。
- 未运行的转写命令（获批后执行）：新 `whisper-cli -m ggml-base.bin -f test.wav --output-txt --language en`，再与原文逐词对比。

## 5. 结论

- 旧版：不可用，缺 `libwhisper.so.1` + `libggml.so.1`，RUNPATH 已失效，系统无此库。
- 新版：源码已取到 v1.9.6（commit 见上），但编译**未成功/未开始**，不是编译失败，是安全检查拦停。
- 转写：**未成功/未运行**，无转写文本，不编造结果。
- 已备好：测试音频 `test.mp3` / `test.wav` + 模型 SHA；待用户放行后补编译与转写收据。

## 6. 本目录现有文件

- `src/`（v1.9.6 克隆，55M，隔离，未构建）
- `test.mp3`、`test.wav`（TTS 测试音频）
- `receipt.md`（本文件）
