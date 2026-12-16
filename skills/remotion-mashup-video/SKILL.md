---
name: remotion-mashup-video
description: >-
  用 Remotion（React + TypeScript）代码化生成短视频：零碎片段混剪（fade 渐变转场 +
  字幕关键词聚焦标记）、16:9/9:16 双尺寸、双语字幕、30 秒讲解视频。
  触发词：混剪视频、渐变转场、聚焦标记、讲解视频、Remotion 视频、双语字幕。
  （蒸馏版：已剔除原文的 yt-dlp 下载与 VLM 自动标重点两节，见 NOTICE.md）
agent_created: true
version: 1.1.0
---

# Remotion 混剪/讲解视频生成

基于 **Remotion 4**（React + TypeScript 写视频）的代码驱动视频生成工作流。
核心信条：**视频不是堆特效，是信息传达的效率**——数据驱动、改数据即改片。

## 何时使用

- 用户要「把零碎视频片段混剪成一条视频，带转场」
- 用户要「讲解视频 / 30 秒科普 / 产品介绍短视频」
- 用户要「渐变转场 / 关键词聚焦标记 / 双语字幕」
- 用户要「用自有/已授权本地素材做科普混剪」
- 平台：B站/YouTube 16:9 横屏（1920×1080）或 抖音 9:16 竖屏（1080×1920）

## 环境准备（Windows 注意）

```bash
# 工程依赖（关键：--legacy-peer-deps 绕过 React19 ERESOLVE）
cd remotion-videos
export npm_config_cache="$PWD/.npm-cache"   # 绕过系统 AppData EACCES 权限坑
npm install --legacy-peer-deps --no-audit --no-fund
npm install lucide-react --legacy-peer-deps --no-audit --no-fund   # 讲解视频图标库

# 渲染（无需系统 ffmpeg，用 ffmpeg-static；用项目内 cache 规避权限）
export npm_config_cache="$PWD/.npm-cache"
./node_modules/.bin/remotion render <composition-id> out/xxx.mp4 --concurrency=2
```

## 渲染环境修坑（必做一次）

Remotion 首次渲染要下载 Chrome Headless Shell。若因 safe-delete 钩子/版本校验失败，
在 `remotion.config.ts` **钉死已下载二进制**，跳过下载：

```ts
import { Config } from "@remotion/cli/config";
Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
Config.setBrowserExecutable(
  "C:/.../remotion-videos/node_modules/.remotion/chrome-headless-shell/win64/chrome-headless-shell-win64/chrome-headless-shell.exe"
);
```

- `fade` 必须是子路径导入：`import { fade } from "@remotion/transitions/fade";`（主入口没有！）
- 验证：`./node_modules/.bin/tsc --noEmit -p tsconfig.json`

## 核心组件结构（可复用模板）

```
src/compositions/mashup/           # 混剪（零碎视频 → 渐变转场 + 聚焦）
  types.ts       # Clip {id,src,placeholderColor,durationInFrames,captions[],fit} / Caption {text,translation?,start,end} / FocusConfig {keywords[],label?}
  data.ts        # 编辑区：clips[] / focusConfig / TRANSITION_FRAMES；横屏用 landscapeClips
  ClipScene.tsx  # 单片段：视频/占位 + 双语字幕（原文白+翻译金）+ 聚焦逻辑（s=height/1080 自适应）
  FocusMarker.tsx# 暗角 radial-gradient + 右上角「重点：关键词」标签（中央光圈已按用户要求移除）
  MashupVideo.tsx# TransitionSeries 串联 + fade() 渐变转场（props 传 clips/focusConfig）
src/compositions/explain/          # 30 秒讲解（场景制）
  data.ts        # scenes[]（kicker/title/subtitle/accent/icon/focusKeyword）+ 画布/帧率/场景时长
  ExplainScene.tsx # 渐变背景 + lucide 图标 + 大字标题 + 副标题 + 右上角重点标签
  ExplainVideo.tsx # 场景间 fade 转场
  IconMap.tsx    # icon 类型 → lucide-react 组件映射
src/Root.tsx     # 注册 composition（竖屏/横屏/30s讲解）
```

关键实现细节：
- **渐变转场**：`TransitionSeries` + `<TransitionSeries.Transition presentation={fade()} timing={linearTiming({durationInFrames})} />`
- **关键词聚焦**：字幕文本（含 translation）命中 `focusConfig.keywords` → `focusProgress` 平滑进出 → 暗角 + 画面放大 1.06x + 右上角「重点：关键词」标签
- **尺寸自适应**：组件内 `const s = height/1080`，所有字号/尺寸乘 `s`，竖屏横屏共用一套组件

## 数据驱动（改数据即改片）

- 混剪：编辑 `data.ts` 的 `clips[]`（`src` 填 `staticFile("assets/xxx.mp4")` 或远程 URL）与 `focusConfig.keywords`
- 讲解：编辑 `scenes[]` 的文案/配色/图标
- 关键词命中即触发聚焦标记，无需改组件

## 30 秒真实视频混剪模板（llmClips）

把 3 段自有/已授权的本地科普片段各截 10s + 手写双语字幕 + 关键词聚焦，拼成 30s 科普混剪（素材必须为自有或已获授权，禁止下载他人视频）：

```ts
// data.ts —— 结构示例（src 指向 public/llm/ 下的本地自有片段）
export const llmClips: Clip[] = [
  { id: "clip-1", src: staticFile("llm/LPZh9BOjkQs.mp4"),
    durationInFrames: 300, // 10s @30fps
    captions: [
      { text: "LLMs predict the next token", translation: "大模型预测下一个词",
        start: 0, end: 300 },
    ] },
  // ...共 3 个片段，每个 10s，总长 30s
];
export const focusConfigLLM: FocusConfig = {
  keywords: ["LLM", "token", "attention", "大模型", "Token", "注意力", "预测", "推理"],
  label: "重点",
};
```

- 片段时长 10s × 3 = 30s，`TransitionSeries` 转场帧重叠约 0.5s，总时长 31s 左右
- 渲染：`remotion render mashup-llm-30s out/llm-30s.mp4`（composition 在 Root.tsx 注册，
  `defaultProps={{ clips: llmClips, focusConfig: focusConfigLLM }}`）
- 发布文案必须带出处与授权声明（自有素材注明来源，引用素材附授权/引用声明）

## 交付

- 渲染产物：`remotion-videos/out/*.mp4`，复制到工作区根 `产物/` 便于用户查看
- 用 `present_files` 展示 mp4 + 概览文档

## 边界

- 复杂转场/特效/混音建议专业软件（剪映/PR/达芬奇）；Remotion 擅长数据驱动+程序化生成
- 音乐/素材版权必须合规；B站自动上传有平台风控，先人工核对
- 渲染耗时：视频越长越慢，交付前告知用户预估时间
