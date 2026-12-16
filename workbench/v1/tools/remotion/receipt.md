# Remotion 条件核查收据（只读核查，不安装、不购买许可）

- 时间：2026-12-03 10:29–10:35 UTC（18:29–18:35 CST）
- 范围：只核查 Remotion。未 `npm install` 任何完整 Remotion 项目，未购买许可，未改任何技能或路由。
- 读过的技能：`~/workspace/custom-skills/remotion-best-practices/SKILL.md`（version 4.0.547）、`~/workspace/custom-skills/remotion-create/SKILL.md`（version 4.0.547）、`~/workspace/custom-skills/remotion-license/SKILL.md`（仅含官方文档链接，无本地许可文件）。

## 1. 技能要求的版本

- `remotion-best-practices` / `remotion-create` 均为 4.0.547（技能包版本）。
- `remotion-create` 要求：已有项目直接用；无项目时 `npx create-video@latest --yes --blank --no-tailwind` 脚手架并 `npm i` 安装依赖；渲染前开 Studio 预览；渲染命令 `npx remotion render`。

## 2. 本机是否已有可用 Remotion 运行时：有，CLI 可直接运行

发现的 `node_modules`（`find ~/workspace -maxdepth 4 -name node_modules -type d`）：

- `/home/hatch/workspace/agent-workflow/motion-libs/node_modules` —— 含完整 Remotion
- `/home/hatch/workspace/feishu-mcp/node_modules` 及其子目录、`/home/hatch/workspace/feishu-mcp/lark-cli/node_modules` —— 与 Remotion 无关

`~/workspace/agent-workflow/motion-libs/package.json` 声明：

```json
"dependencies": {
  "@motion-canvas/core": "^3.17.2",
  "@remotion/cli": "^4.0.545",
  "@theatre/core": "^0.7.2",
  "flubber": "^0.4.2",
  "hydra-synth": "^1.4.0",
  "lottie-web": "^5.13.0",
  "lygia": "^1.4.1",
  "roughjs": "^4.6.6",
  "tsparticles": "^4.6.0",
  "zdog": "^1.1.3"
}
```

实测（未安装任何东西，直接用已有 `node_modules`）：

```sh
cd ~/workspace/agent-workflow/motion-libs
./node_modules/.bin/remotion --version
```

- 输出首行：`@remotion/cli 4.0.545` / `© 2026 Remotion AG`，随后打印完整命令帮助（studio / render / still / compositions / lambda / bundle / browser / cloudrun / benchmark / versions / upgrade 等）。
- 退出码：1（`--version` 未以纯版本号退出，而是打印帮助后退出 1；版本号本身已在输出首行确认）。
- `node_modules/@remotion/` 内含：`bundler, captions, cli, codemods, compositor-linux-x64-gnu, effects, elevenlabs, licensing, media, media-utils, openai-whisper, paths, player, renderer, sdk, streaming, studio, studio-protocol, studio-server, studio-shared, timeline-utils, web-renderer, zod-types`；`.bin/` 内有 `remotion`、`remotionb`、`remotiond`。
- `./node_modules/.bin/remotion versions`：退出码 0，输出 `Node.JS = v24.22.1, OS = linux` / `On version: 4.0.545`，列出 24 个包（`@remotion/bundler, @remotion/sdk, @remotion/cli, @remotion/compositor-linux-x64-gnu, remotion, @remotion/licensing, @remotion/media-utils, @remotion/paths, @remotion/player, @remotion/renderer, @remotion/streaming, @remotion/codemods, @remotion/studio-server, @remotion/studio-shared, @remotion/studio, @remotion/timeline-utils, @remotion/zod-types, @remotion/captions, @remotion/openai-whisper, @remotion/elevenlabs, @remotion/media, @remotion/web-renderer, @remotion/studio-protocol, @remotion/effects`），结尾 `All packages have the correct version.`；另有 Extra package `zod@4.6.7`。
- `motion-libs` 内已有核查记录 `verify-results.json`，其中第 11 项 Remotion 为 `PASS`，写明“`@remotion/cli 4.0.545`，`remotion --version` 正常输出；免费条件：个人、3 人及以下盈利组织、非盈利组织”——与本次实测一致。

## 3. 本机有没有可直接渲染的 Remotion 项目：没有

- `motion-libs` 内无 Remotion 入口：无 `src/`，无 `*.ts` / `*.tsx` 入口文件，只有 `examples/`、`vendor/`、`verify.mjs`、`index.html`、`README.md`。它是一个动效库验证目录，不是 Remotion 项目，不能直接 `remotion render`。
- `~/workspace/custom-skills/video-shotcraft/template/package.json` 声明 `@remotion/cli 4.0.484` + `remotion 4.0.484`（另有 react 19.2.7、typescript 6.0.3）；`workbench/package.json` 声明 `remotion 4.0.484`、`@remotion/cli 4.0.484` 及 `@remotion/google-fonts / motion-blur / player / three / zod-types 4.0.484`。但两个目录下**均无 `node_modules`**（`ls` 报 `No such file or directory`），即声明了版本、未安装，无法直接运行；按任务要求未给它们 `npm install`。
- `npm list -g --depth=0`：`/usr/lib` 下 `(empty)`，全局无 Remotion。
- `remotion browser --help` 确认存在 `remotion browser ensure`（为渲染准备浏览器）。本次**未运行**它：无可渲染的 composition，跑它没有意义；且它与 HyperFrames 一样要下载 Chrome Headless Shell（见 HyperFrames 收据，首次下载曾因网络停滞失败 1 次，重试成功）。

## 4. 许可条件（官方页面实测，2026-12-03 读取）

来源：`https://www.remotion.dev/docs/license`（索引页）与 `https://www.remotion.dev/docs/license/pricing`（价格页），均为 Remotion 官方文档；`remotion-license` 技能本身只给链接，未在本地存许可。

价格页原文要点：

- “Remotion is completely free to use for any individual or small company - no catch.”
- **Free License（个人及 3 人及以下公司）**：Create and automate；All features included；Unlimited commercial use。
- **Company License（不满足免费条件时需要）**：Create and automate；Commercial use allowed；Pay according to usage；Prioritized Support；附 $250 Mux credits（新 Mux 客户）。
  - Remotion for Automators：$0.01 per render，$100/mo minimum。
  - Remotion for Creators：$25/mo per seat。
- **Enterprise License**：Company License 全部内容 + 私有 Slack/Discord/Teams、月度咨询、定制条款、合规表单、优先功能需求；Starting at $500 per month。
- 许可页同时说明 Remotion 会上报渲染用量（telemetry / automatic billing 相关文档），本次未实测上报行为。

结论：当前个人 / 小团队使用在免费许可内，**不购买许可**；只有公司规模超过 3 人、或做自动化渲染服务时才需要 Company / Enterprise 许可。

## 结论

- **Remotion CLI 运行时：已实测可用。** `motion-libs` 内 `@remotion/cli 4.0.545` + `remotion 4.0.545`，`remotion versions` 退出码 0，全部包版本一致。
- **Remotion 渲染：未实测 / 条件不足。** 缺可渲染的 composition（`motion-libs` 不是 Remotion 项目；两个 video-shotcraft 模板只有 `package.json` 声明、无 `node_modules`）；且渲染还需先跑 `remotion browser ensure` 准备浏览器。下一步如需实测渲染，应在隔离目录脚手架一个最小 blank 项目（`npx create-video@latest --yes --blank`，会装依赖），或给 video-shotcraft 模板装依赖，再跑 `remotion browser ensure` + `remotion render`。
- **许可：免费条件满足，不购买。** 个人及 3 人及以下公司免费、全部功能、无限商业使用（官方价格页，2026-12-03）。
