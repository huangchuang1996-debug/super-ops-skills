> V6状态更新：实际选型先读 [当前路线状态](tool-selection-v6.md)；本页旧组件记录不代替2026-12-07后的核验。

# 非电影任务的执行组合

以下是候选配套，不是已安装库存。沿用原生宿主写作、生图和真实已连接工具；第三方技能、账号和本机工具在执行时核实。只选能补齐当前工作流缺口的组件，不把整套工具全装进每个任务。用户无需自管 Key 的偏好适用于每个分支。

## 图片、图文与UI

- **图片/海报：**原生网页/图片搜索或 YouMind 提示词技能检索实际参考；baoyu-cover-image 可组织构图/文案方向；原生 imagegen 负责新图/编辑；用户需要精确可编辑文字时，交给已连接 Canva/Figma 或实际支持的设计工具。保留原图、排版规格和来源。baoyu 的强制 API 生图后端不采用。
- **小红书：**baoyu-xhs-images 可处理标题、分页与画面内容；原生工具提供所需图像；Guizang 使用实际素材和精确文字在本地 HTML/Playwright 排版出图。明确哪个文件是插图、哪个是最终页面，不把排版器当生图模型。小红书待发包不等于已发布。
- **UI：**UI UX Pro Max 用于研究/设计规范，shadcn/ui 公开 registry 用于兼容项目的真实组件，Impeccable 基础技能用于具体设计审查和改稿。选择一个视觉方向。不得把开源基础技能与需另购/激活的 Pro、Loop 或私有 registry 混同。项目运行、真实视口和交互状态需要实际验证。

## 实拍、动效与文字

- **实拍/口播：**FunASR 或已经可用的本地 ASR 产生转录及时间码；编导据真实话语做纸面剪辑；Auto-Editor 仅给机械粗剪候选；StoryToolkitAI 可做本地选段与 EDL/XML 交接；最终接已连接 CapCut 或本地编辑器。模型、PyTorch、软件宿主与媒体文件应可用，不接云 ASR Key 分支。静音检测不是叙事判断。
- **动效/演示：**选一个 Remotion、HyperFrames 或 OpenFilm 项目作为时间线所有者；用真实素材与代码动画，FFmpeg 负责必要编码、音频和技术验收。不要混入需 Key 的图库、云渲染或模型供应商。适用软件许可按任务确认，不假称所有商业用途都免费。
- **文案/策划：**Marketing Skills 的 copywriting/social 思路组织内容；Humanizer-zh 可做去空话、去重复和保真编辑。现有宿主模型即可写作；不启用该套装中需要外部数据或模型 Key 的分支。事实表始终优先于文风，不编造亲测或承诺规避检测。

## 社媒研究与热点

- **读取层：**先原生检索和实际授权页面；必要时在可达本机使用 OpenCLI 已支持站点、本人正常会话，或 xiaohongshu-mcp 的正常扫码登录和只读搜索/评论。last30days 可组织明确的无 Key 来源分支，但不能默认整个项目/每个平台均无 Key。关闭第三方付费搜索、外部模型、自动实体解析或其他需要 Key 的后端。
- **覆盖边界：**云聊天无法自动访问用户 localhost；有本机桥接也不保证能读全部历史、评论或指标。YouTube/TikTok 的特定下载/转录路线可能还需 yt-dlp、模型和允许的媒体访问。不得绕过登录或验证码。按源记录实际字段和缺失值。
- **连续信号：**RSSHub 只选无需额外凭据的公共路由；TrendRadar 采用公共榜单/关键词路线，并显式关闭需要 Key 的 AI 分析、翻译、联网搜索与通知分支。changedetection.io 可用本地网页 UI；官方现也提供 ChatGPT OAuth/只读 MCP，须验证宿主支持和可达端点。排除需手填 Cookie/Key/Token 的分支。当前组件说明以 V3 [组件适配](component-adapters.md) 为准。
- **调度：**采用真实可用的原生自动化、dot或本地常驻服务，且只在具体重复任务已请求时启动。确认主题、时区、频率、数据源和交付位置；没有实际返回的任务 ID 和运行状态不能称持续监控。后续结果进入 social-research / trend-feedback 规定的快照和发布版本表。

## 作者及官方入口

- [YouMind提示词技能](https://github.com/YouMind-OpenLab/ai-image-prompts-skill)、[baoyu-skills](https://github.com/JimLiu/baoyu-skills)、[Canva MCP](https://www.canva.dev/solutions/mcp/)、[Guizang卡片](https://github.com/op7418/guizang-social-card-skill)
- [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)、[shadcn/ui](https://github.com/shadcn-ui/ui)、[Impeccable](https://github.com/pbakaus/impeccable)
- [FunASR](https://github.com/modelscope/FunASR)、[Auto-Editor](https://github.com/WyattBlue/auto-editor)、[StoryToolkitAI](https://github.com/octimot/StoryToolkitAI)
- [Remotion Skills](https://github.com/remotion-dev/skills)、[OpenFilm](https://github.com/openfilm/openfilm)、[FFmpeg Skill](https://github.com/kajisho5/ffmpeg-skill)
- [Marketing Skills](https://github.com/coreyhaines31/marketingskills)、[Humanizer-zh](https://github.com/op7418/Humanizer-zh)
- [last30days](https://github.com/mvanhorn/last30days-skill)、[OpenCLI](https://github.com/jackwener/opencli)、[小红书MCP](https://github.com/xpzouying/xiaohongshu-mcp)
- [RSSHub](https://github.com/DIYgod/RSSHub)、[TrendRadar](https://github.com/sansan0/TrendRadar)、[changedetection.io](https://github.com/dgtlmoon/changedetection.io)
