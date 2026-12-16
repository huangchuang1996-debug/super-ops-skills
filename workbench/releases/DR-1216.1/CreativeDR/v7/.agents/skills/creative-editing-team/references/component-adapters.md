> V6状态更新：实际选型先读 [当前路线状态](tool-selection-v6.md)；本页旧组件记录不代替2026-12-07后的核验。

# 技能与工具适配

这些是模块可调用的配套能力，类别与实际状态分别记录。社区源码不在本技能中；缺少时由本包模块规范和真实可用宿主能力完成可行部分，不冒充已调用该社区技能。

## CapCut video-editing + stdraft-builder + web-collaborative-editing

**组件 ID：** `vid-capcut-edit`；**类别：** official_skill_suite；**记录状态：** installed_skill_read_runtime_not_retested。

**免 Key 路线：** 普通已连接账户下进行粗剪、字幕、原子后期和草稿保存；导出单独取回结果。

**前提：**

- 支持的桌面宿主
- 实际草稿/媒体 ID
- 具体字幕/编辑/导出工具

**排除分支：**

- 字幕任务错误路由至 AI rough cut
- 把草稿保存当导出成片
- 绕过实际版本检查

## Remotion Captions

**组件 ID：** `vid-remotion-captions`；**类别：** official_skill；**记录状态：** installed_skill_read_runtime_not_retested。

**免 Key 路线：** 使用已有/本地转写字幕，按 Caption JSON 处理与显示。

**来源：** [Remotion Captions](https://www.remotion.dev/docs/agents/skills)

**前提：**

- 真实字幕/音轨
- 本地转写或用户提供SRT
- 工程依赖

**排除分支：**

- 云转写 Key 路线
- 根据提纲编造真实逐字稿

## Video Shotcraft：镜头、声音、剪映交接子集

**组件 ID：** `vid-shotcraft`；**类别：** community_skill；**记录状态：** author_skill_read_not_installed。

**免 Key 路线：** 本地 Remotion，真实页面采集与镜头配方；按需使用无需 Key 的素材搜索。

**来源：** [Video Shotcraft：镜头、声音、剪映交接子集](https://github.com/Vincentwei1021/video-shotcraft)

**前提：**

- 作者完整选定卡/对应 demo
- Node/Remotion
- 采集浏览器
- 所选声音路线需FFmpeg
- 适用许可

**排除分支：**

- publish/upload_post.py
- UPLOAD_POST_API_KEY
- 未经核验的Windows剪映导出

**核验依据：**

原作者入口本轮可读；单个项目文件按真正使用时继续读取

## Whisper 本地转写

**组件 ID：** `vid-whisper`；**类别：** local_model_tool；**记录状态：** reported_verified_on_user_desktop。

**免 Key 路线：** 本地已有模型推理，输出真实时间码。

**来源：** [Whisper 本地转写](https://github.com/openai/whisper)

**前提：**

- Python/PyTorch
- FFmpeg
- 已下载的合适模型
- 可访问音轨

**排除分支：**

- OpenAI/其他云转写 API
- 无音轨编造台词

**核验依据：**

用户截图报告中文测试音频已生成带时码字幕；本子任务只读官方源

## StoryToolkitAI 本地转录与选段

**组件 ID：** `vid-storytoolkit`；**类别：** local_application；**记录状态：** author_docs_verified_not_installed。

**免 Key 路线：** 本地转录/索引、Story Editor 与 EDL/XML 交接；可由宿主完成文本推理。

**来源：** [StoryToolkitAI 本地转录与选段](https://github.com/octimot/StoryToolkitAI)

**前提：**

- 应用/依赖/本地模型
- 原始媒体
- 目标编辑器导入兼容

**排除分支：**

- OpenAI或其他外部LLM/翻译Key
- 未核实的说话人模型授权分支

## FFmpeg / FFprobe

**组件 ID：** `vid-ffmpeg`；**类别：** local_tool；**记录状态：** reported_verified_on_user_desktop。

**免 Key 路线：** 本地媒体探测、代理、转码、混音、解码与技术检查。

**来源：** [FFmpeg / FFprobe](https://ffmpeg.org/ffprobe.html)

**前提：**

- 真实可运行的二进制
- 源媒体和输出路径

**排除分支：**

- 未必要的外部云渲染

**核验依据：**

用户截图与本会话原示例记录；本子任务未重新执行
