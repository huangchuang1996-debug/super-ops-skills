> V6状态更新：实际选型先读 [当前路线状态](tool-selection-v6.md)；本页旧组件记录不代替2026-12-07后的核验。

# 技能与工具适配

这些是模块可调用的配套能力，类别与实际状态分别记录。社区源码不在本技能中；缺少时由本包模块规范和真实可用宿主能力完成可行部分，不冒充已调用该社区技能。

## 原生检索与视觉参考检查

**组件 ID：** `vid-native-research`；**类别：** native_capability；**记录状态：** available_in_current_context。

**免 Key 路线：** 使用本会话实际提供的网页/图片搜索及视觉读取；不接付费搜索 API。

**前提：**

- 实际可调用的检索工具
- 可访问且已查看的参考

**排除分支：**

- 第三方搜索 API Key
- 只凭搜索摘要宣称看过视频

**核验依据：**

工具定义可见，已实际检索作者仓库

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

## CapCut motion-video / HyperFrames

**组件 ID：** `vid-capcut-motion`；**类别：** official_skill_suite；**记录状态：** installed_skill_read_runtime_not_retested。

**免 Key 路线：** 在已确认本地 Codex Desktop 使用 HTML/HyperFrames 组织动效与官方交付。

**前提：**

- 支持的本地桌面任务
- 当前 HyperFrames 运行时
- 所选交付通道与工具

**排除分支：**

- 不支持宿主强行生成
- 未经支持的 HTML 到可编辑 CapCut 图层转换
- 外部生图/配音 Key

## Remotion Create/Studio

**组件 ID：** `vid-remotion-create`；**类别：** official_skill_suite；**记录状态：** installed_skill_read_runtime_not_retested。

**免 Key 路线：** 本地 Node/React 工程与预览，不启用云渲染。

**来源：** [Remotion Create/Studio](https://www.remotion.dev/docs/agents/skills)

**前提：**

- Node.js/npm
- 工程依赖
- 受支持浏览器
- 适用软件许可或现有权益

**排除分支：**

- Lambda/Cloud Run 账户与付费 API
- 要求手填 license key 的分支

## Remotion Markup

**组件 ID：** `vid-remotion-markup`；**类别：** official_skill；**记录状态：** available_skill_catalog_official_docs_verified。

**免 Key 路线：** 本地实现组成、动画、布局、媒体、声音和时间。

**来源：** [Remotion Markup](https://www.remotion.dev/docs/agents/skills)

**前提：**

- 既有 Remotion 工程
- 真实素材
- 当前文档

**排除分支：**

- 运行时 Date.now/无种子随机影响帧渲染
- 外部模型或图库 Key

## Remotion Render

**组件 ID：** `vid-remotion-render`；**类别：** official_skill；**记录状态：** installed_skill_read_runtime_not_retested。

**免 Key 路线：** 本地渲染视频/静帧，复用已有项目。

**来源：** [Remotion Render](https://www.remotion.dev/docs/cli/render)

**前提：**

- 本地运行环境
- 能解析的 composition
- 输出路径

**排除分支：**

- 未经核实启用云渲染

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
