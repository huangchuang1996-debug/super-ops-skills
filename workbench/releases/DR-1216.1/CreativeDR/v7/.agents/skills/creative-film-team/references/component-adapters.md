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

## 原生图像生成与编辑

**组件 ID：** `vid-native-image`；**类别：** native_capability；**记录状态：** tool_exposed_not_run_in_this_subtask。

**免 Key 路线：** 以宿主原生图像工具完成身份、场景和关键帧。

**前提：**

- 工具入口
- 参考文件可读
- 对应使用额度

**排除分支：**

- 自管外部模型 Key
- 虚构 seed/depth/精确相机轨迹支持

**核验依据：**

本会话 image_gen 工具定义

## Drama Skills：develop/write

**组件 ID：** `vid-drama-story`；**类别：** community_skill_subset；**记录状态：** author_docs_verified_not_installed。

**免 Key 路线：** 仅采用宿主模型写作、剧作拆解及本地文档检查。

**来源：** [Drama Skills：develop/write](https://github.com/zenstory-ai/drama-skills)

**前提：**

- 作者源码按具体子技能读取
- 使用脚本时满足其 Python 版本要求

**排除分支：**

- short-drama-produce 内置平台密钥生成

## Drama Skills：assets/image-prompts

**组件 ID：** `vid-drama-assets`；**类别：** community_skill_subset；**记录状态：** author_docs_verified_not_installed。

**免 Key 路线：** 设定、参考图提示词和连续性文档由宿主执行；实际生图交原生能力。

**来源：** [Drama Skills：assets/image-prompts](https://github.com/zenstory-ai/drama-skills)

**前提：**

- 可访问角色/场景/产品资料
- 对应子技能

**排除分支：**

- 平台 Key 生图后端

## Drama Skills：storyboard/video-prompts

**组件 ID：** `vid-drama-shots`；**类别：** community_skill_subset；**记录状态：** author_docs_verified_not_installed。

**免 Key 路线：** 仅使用分镜与内容提示词方法；由本方案适配真实生成接口。

**来源：** [Drama Skills：storyboard/video-prompts](https://github.com/zenstory-ai/drama-skills)

**前提：**

- 已锁定剧本和资产
- 对应子技能

**排除分支：**

- 把提示词写出的多参考/尾帧等当作已支持接口
- 内置 API 生产分支

## Drama Skills：review/edit 的本地子集

**组件 ID：** `vid-drama-review`；**类别：** community_skill_subset；**记录状态：** author_docs_verified_not_installed。

**免 Key 路线：** 检查剧本提示词与本地已有镜头；本地剪辑仅按真实文件执行。

**来源：** [Drama Skills：review/edit 的本地子集](https://github.com/zenstory-ai/drama-skills)

**前提：**

- 作者子技能
- 剪辑时 FFmpeg/FFprobe

**排除分支：**

- 外部付费模型/生产 API
- 把文档审查代替看真实成片

## Blender 白模与三维预演

**组件 ID：** `vid-blender`；**类别：** local_application；**记录状态：** reported_verified_on_user_desktop。

**免 Key 路线：** 现有本地 Blender 创建几何、站位、相机与动画并渲染。

**来源：** [Blender 白模与三维预演](https://www.blender.org/)

**前提：**

- 真实可运行的 Blender
- 场景文件及可用 CPU/GPU
- 输出路径

**排除分支：**

- 第三方云渲染 Key
- 把静态白底图称三维白模

**核验依据：**

用户本轮截图报告已打开原白模并检查192个相机采样；本会话有原白模执行记录，目标当前状态仍需从该任务实际继承

## CapCut generate-media 与原生生成工具

**组件 ID：** `vid-capcut-generate`；**类别：** official_connected_app；**记录状态：** tool_exposed_user_reports_account_connected。

**免 Key 路线：** 使用普通已连接账号及工具卡片支持的图像/视频生成。

**前提：**

- 支持的桌面宿主
- 正确账号与实际权限
- 当前模型 schema 与额度
- 工具要求的参数/费用确认

**排除分支：**

- 外部平台 Key
- 未暴露的尾帧/depth/轨迹控制
- 把连接成功当任意模型可用

**核验依据：**

当前 CapCut generation 工具定义可见；桌面连接为用户截图报告；本子任务未提交生成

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
