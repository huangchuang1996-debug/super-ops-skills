# HyperFrames 本地实测收据

- 时间：2026-12-03 10:29–10:35 UTC（18:29–18:35 CST）
- 范围：只做 HyperFrames 这一路。未动 skill-router、custom-skills、其他工具目录；未上传、未发布、未接云渲染。
- 工作目录：`~/workspace/media-production-runtime/v1/tools/hyperframes/`
- 依据技能：`~/workspace/custom-skills/media-hyperframes-local/SKILL.md`（已读）；测试项目脚手架生成的 `test-2s/AGENTS.md`（已读，遵守其中 check → snapshot → render 流程）。
- 每次命令均带环境变量：`HYPERFRAMES_NO_TELEMETRY=1`；浏览器相关命令另加 `HYPERFRAMES_CACHE_DIR=/opt/hf-cache`、`HYPERFRAMES_EXTRACT_CACHE_DIR=<工作目录>/.extract-cache`；渲染另加 `TMPDIR=<工作目录>/.tmp`。

## 1. 来源核查（官方 npm，固定版本）

命令原文：

```sh
npm view hyperframes@0.10.10 version dist.tarball
```

- 退出码：0
- 输出原文：`version = '0.10.10'`；`dist.tarball = 'https://registry.npmjs.org/hyperframes/-/hyperframes-0.10.10.tgz'`
- 结论：版本真实存在。

## 2. 安装（隔离运行时内，非全局）

命令原文：

```sh
cd ~/workspace/media-production-runtime/v1/tools/hyperframes
HYPERFRAMES_NO_TELEMETRY=1 npm install hyperframes@0.10.10 --ignore-scripts --no-audit --no-fund
```

- 退出码：0；`added 79 packages in 26s`
- 绝对 CLI 路径：`/home/hatch/workspace/media-production-runtime/v1/tools/hyperframes/node_modules/.bin/hyperframes` → `../hyperframes/bin/hyperframes.mjs`
- `package.json`：`{"dependencies": {"hyperframes": "^0.10.10"}}`，SHA-256 `adf39236c295d0271ed93bf8c67bcd17646230decd3087721b6d0a83571dd9e6`
- `package-lock.json` SHA-256：`49fd949d74d289b3ed13d2ac136df86796759b296142e28b95e2b4155289301e`
- `node_modules/hyperframes/package.json` version：`0.10.10`，SHA-256 `3e534806e60dda8a24981d277b0dcb5963862c5f61e6dce2641a4bb19cb6955a`
- CLI 入口 `node_modules/hyperframes/bin/hyperframes.mjs` SHA-256：`b30fac200fa399517e97f43e4d674102deca5909bb8ef07912248f08b2a8ef50`

## 3. `--version` 与 `doctor`

命令原文（绝对路径）：

```sh
HYPERFRAMES_NO_TELEMETRY=1 /home/hatch/workspace/media-production-runtime/v1/tools/hyperframes/node_modules/.bin/hyperframes --version
HYPERFRAMES_NO_TELEMETRY=1 /home/hatch/workspace/media-production-runtime/v1/tools/hyperframes/node_modules/.bin/hyperframes doctor
```

- `--version`：输出 `0.10.10`，退出码 0。
- `--help`：退出码 0，命令含 `init / lint / check / validate / render / snapshot / browser / doctor / cloud / lambda` 等；`render` 支持 MP4/WebM/MOV/GIF/HLS/PNG 序列。
- `doctor`（装浏览器前，退出码 0，但有失败项）：
  - ✓ Version 0.10.10、Node.js v24.22.1、CPU 4 核、Disk 142.9 GB free、FFmpeg 8.1.2（`/usr/bin/ffmpeg`）、FFprobe 8.1.2
  - ✗ Memory：7.7 GB total，1.4 GB available——“Low memory — renders may fail”
  - ✗ Frames cache：`/tmp/hyperframes-extract-cache-0`，`/tmp` 仅 0.5 GB free（后改 `HYPERFRAMES_EXTRACT_CACHE_DIR` 指到工作目录，doctor 改为 ✓，142.5 GB free）
  - ✗ Chrome：“Chrome Headless Shell is required for local rendering. Run: npx hyperframes browser ensure”
  - ✗ whisper-cpp / TTS (Kokoro) / BGM (MusicGen)：均为 optional，未装
  - ✗ Docker / Docker running：未装、未运行
- `doctor`（装浏览器后，退出码 0）：
  - ✓ Chrome：`cache: /opt/hf-cache/chrome/chrome-headless-shell/linux-158.0.8127.88/chrome-headless-shell-linux64/chrome-headless-shell`
  - 其余失败项不变（Memory 低、whisper/TTS/BGM optional 缺、Docker 缺）。

## 4. 本地浏览器：没有现成 Chrome，官方 `browser ensure` 装 Headless Shell

本机核查（全部未找到）：

```sh
which google-chrome chromium chromium-browser chrome google-chrome-stable firefox
# 全部 not found；/usr/bin/*chrom*、/opt/google/chrome*、/usr/bin/*firefox* 均不存在
```

另发现 `/opt/meta-chromium/chrome`，`--version` 输出 `Muse Browser 157.0.8103.81`。这是 Muse 浏览器引擎本机二进制，任务明确 Muse 云端浏览器不算本地渲染浏览器，故**未将其用作渲染浏览器**；改走 HyperFrames 官方本地浏览器管理命令。

命令原文：

```sh
HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_CACHE_DIR=/opt/hf-cache \
HYPERFRAMES_EXTRACT_CACHE_DIR=<工作目录>/.extract-cache \
  <绝对 CLI> browser ensure
```

遇到的两个 blocker 与处理（均记录原文）：

1. 权限拒绝（退出码 1）：
   - 原文：`/home/hatch/.cache can be changed by another user account, so HyperFrames will not install or run code from it. If you own this directory, remove its group/other write permissions (chmod go-w).`
   - `~/.cache` 原权限为 `2770 root`；按工具自身提示执行 `chmod go-w ~/.cache`，现为 `0750 root`（可逆：`chmod g+w ~/.cache` 恢复）。随后工具又报同一问题指向 `/home/hatch`（同为 `2770`）。
   - 处理：改用 `HYPERFRAMES_CACHE_DIR=/opt/hf-cache`（父目录 `/`、`/opt` 均为 `755`，新建目录 `chmod 700`），绕开 home 路径权限检查。工作目录内的 `.hf-cache` 试验目录已建后又删除（未使用）。
2. 首次下载停滞（退出码 1）：
   - 原文：`Failed to install chrome-headless-shell 158.0.8127.88: The Chrome download from storage.googleapis.com stalled: no data for 60s.`
   - 处理：原样重试一次，成功。

- 第二次 `browser ensure`：退出码 0，输出 `Browser found / Source: cache / Path: /opt/hf-cache/chrome/chrome-headless-shell/linux-158.0.8127.88/chrome-headless-shell-linux64/chrome-headless-shell / Ready to render.`
- `browser path`：同一路径，退出码 0。
- 该二进制 `--version` 输出：`Google Chrome for Testing 158.0.8127.88`，退出码 0。
- `/opt/hf-cache` 共 292 MB，权限 `700 root`。注意：`/opt` 不在 home 内，属 VM 易失区，VM 重建后需重新 `browser ensure` 下载；`~/.cache` 的 `chmod go-w` 改动已在上面记录。

## 5. 测试项目：2 秒本地 HTML 动效

脚手架命令原文：

```sh
cd <工作目录>
HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_CACHE_DIR=/opt/hf-cache \
HYPERFRAMES_EXTRACT_CACHE_DIR=<工作目录>/.extract-cache HYPERFRAMES_SKIP_SKILLS=1 \
  <绝对 CLI> init test-2s --non-interactive --skip-skills --example blank
```

- 退出码 0，生成 `test-2s/`（`index.html`、`hyperframes.json`、`meta.json`、`package.json`、`AGENTS.md`、`CLAUDE.md`）。
- 脚手架默认 `index.html` 引用 CDN 的 GSAP（`https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js`），不符合“本地文件寻址、无网络请求”，已改写。
- 改写后的 `test-2s/index.html`（SHA-256 `6449d819cd2feaa86c08cdf966a8cfb62f33b9bc990eb76b7d913f485912567e`，2231 字节）：
  - 根合成：`data-composition-id="main"`，`data-duration="2"`，`data-fps="30"`，`data-width="1280"`，`data-height="720"`；viewport 1280×720。
  - 元素（均 `class="clip"` + `data-start="0"` + `data-duration="2"`）：标题 `HYPERFRAMES 2S TEST` 0–0.5 s 淡入；红色方块 120×120，0–2 s 线性横移 x 0→960；底部蓝色进度条 0–2 s 宽度 0→1280。
  - GSAP 改为本地文件：`test-2s/assets/gsap.min.js`（由 `test-2s/node_modules/gsap/dist/gsap.min.js` 复制，npm 官方 `gsap@3.15.0`，`--ignore-scripts --no-audit --no-fund` 安装，退出码 0；SHA-256 `92bb9a96476f983d212a2bc4f54c889039c1696dd4461d40a736860938570fbb`），HTML 引用 `./assets/gsap.min.js`。
  - 无外部图片、音频、字体、fetch；时间轴在 `window.__timelines["main"]` 注册为 paused GSAP timeline，确定性动画（无 `Date.now()` / `Math.random()`）。
  - 诚实记录：合成文件本身零网络引用，但渲染编译日志显示编译器自动从 Google Fonts 取了 Inter 字体（`Fetched 11 font face(s) for "Inter" from Google Fonts (cached to /opt/hf-cache/fonts/inter)`，`files_cache_hit=9 files_fetched=2`）。即“合成无网络请求”成立，“整条渲染零网络”不成立——字体由编译器自动拉取。如需严格离线渲染，需另行禁用该字体注入，本次未改。

## 6. `check`（lint + 运行时 + 布局）

命令原文：`<绝对 CLI> check`（在 `test-2s/` 内，环境变量同上），退出码 0，`Check passed`。

- Lint：0 errors, 0 warnings
- Runtime：0 errors, 0 warnings
- Layout：0 issues across 9 sample(s)
- Motion：0 errors, 0 warnings
- Contrast：5/5 text checks pass WCAG AA
- Craft：0 error(s), 2 warning(s)——`first_frame_empty`（第 0 帧只有背景，标题从 0 s 淡入）、`line_unread`（标题在屏 1.86 s，低于 2.00 s 建议值；2 秒测试片固有，警告非错误）
- Audio：1 info，`audio_none`（无声）
- 报告：`test-2s/.hyperframes/artifacts/checks/4e8e3756-9f9b-4927-8cd3-bc2947f9576b.json`

## 7. 快照验证

命令原文：`<绝对 CLI> snapshot --at 0,1`，退出码 0。

- 保存 3 帧：`frame-00-at-0s.png`、`frame-01-at-1s.png`、`frame-02-at-1.94s.png`（另有 `contact-sheet.jpg`），位于 `test-2s/.hyperframes/artifacts/snapshots/7f9cc126-12cf-489d-bcbe-cd94f336bc54/`。
- 1 s 帧目视核查通过：标题完整显示，红方块位于画面中部（x ≈ 80+480），蓝条约一半宽度，与时间轴一致。

## 8. 渲染：一次失败（`/tmp` 满）→ 改 TMPDIR → 成功

命令原文：

```sh
<绝对 CLI> render -o out-2s.mp4 -f 30
```

- 第 1 次：退出码 1。原文：`✗ Low disk space / 0.5 GB free at /tmp / Renders produce large temp files. Free disk space before rendering.`（`/tmp` 为 512 MB tmpfs，实测 509 MB 可用；`HYPERFRAMES_EXTRACT_CACHE_DIR` 已改也拦不住渲染工作目录走 `/tmp`。）
- 处理：`export TMPDIR=<工作目录>/.tmp`（同盘 143 GB 可用），重跑。
- 第 2 次：退出码 0。`Rendering test-2s → .../test-2s/out-2s.mp4 / 30fps · looks (CRF 16)`；60/60 帧截图捕获（screenshot capture，software GPU，低内存 profile 单 worker），`Render complete / 35.3 KB · 2.0s video · rendered in 8.3s`。`@hf-result` 报告背景为 solid rgb [10,10,10]。

## 9. MP4 验收（ffprobe + 完整解码）

文件：`/home/hatch/workspace/media-production-runtime/v1/tools/hyperframes/test-2s/out-2s.mp4`
- 大小：36110 字节
- SHA-256：`7c936e7d7645ec2bb684003e7b153322b09cd890436ebc311c99b3d21d9a2fe1`

`ffprobe -v error -show_entries format=duration,size,bit_rate -show_entries stream=codec_name,codec_type,width,height,r_frame_rate,avg_frame_rate,nb_frames,duration -of default=noprint_wrappers=1 out-2s.mp4`（退出码 0）：

```text
codec_name=h264
codec_type=video
width=1280
height=720
r_frame_rate=30/1
avg_frame_rate=30/1
duration=2.000000
nb_frames=60
duration=2.000000
size=36110
bit_rate=144440
```

- `ffprobe -count_frames`：`nb_frames=60`，`nb_read_frames=60`，退出码 0。
- `ffmpeg -v error -i out-2s.mp4 -f null -`：退出码 0，无错误输出，完整解码通过。
- 从 MP4 抽第 1 s 帧目视核查通过：标题、居中红方块、半宽蓝条与 1 s 快照一致。

## 结论

- **HyperFrames 0.10.10：已实测可用。** 安装、version、doctor（Chrome ✓）、check（0 错误）、snapshot、2 秒 MP4 渲染、ffprobe 与完整解码全部通过。
- 2 秒 MP4：**1280×720、30 fps、2.000 s、60 帧、H.264、36110 字节**，SHA-256 见上。
- 每次使用必须带的环境变量：`HYPERFRAMES_NO_TELEMETRY=1`、`HYPERFRAMES_CACHE_DIR=/opt/hf-cache`、`HYPERFRAMES_EXTRACT_CACHE_DIR=<工作目录>/.extract-cache`、`TMPDIR=<工作目录>/.tmp`（否则渲染会被 512 MB 的 `/tmp` 拦下）。
- 残留说明：`~/.cache` 权限由 `2770` 改为 `0750`（工具要求，可逆）；浏览器在 `/opt/hf-cache`（292 MB，VM 重建后需重下）；渲染编译器自动拉过 Google Fonts Inter（2 个文件），严格离线渲染需另行处理；内存仅 1.1–1.4 GB 可用，渲染自动走低内存单 worker 模式，长片需注意。
