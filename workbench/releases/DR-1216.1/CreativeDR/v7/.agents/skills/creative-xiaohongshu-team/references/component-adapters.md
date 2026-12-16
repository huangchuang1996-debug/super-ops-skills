> V6状态更新：实际选型先读 [当前路线状态](tool-selection-v6.md)；本页旧组件记录不代替2026-12-07后的核验。

# 技能与工具适配

这些是模块可调用的配套能力，类别与实际状态分别记录。社区源码不在本技能中；缺少时由本包模块规范和真实可用宿主能力完成可行部分，不冒充已调用该社区技能。

## 宿主网页/图片检索与视觉读取

**组件 ID：** `host-research`；**类别：** native_tool；**记录状态：** available_current_session。

**免 Key 路线：** 用当前会话原生检索、公开来源和已实际读取的图片；不另接搜索 API。

**前提：**

- 目标任务必须实际暴露搜索与图片查看工具
- 有访问权限的来源与素材

**排除分支：**

- 外部付费搜索 Key
- 把缩略图标题当作已看过原图

**核验依据：**

当前工具契约提供 web search / image_query / view_image；本次未执行图片创作。

## 宿主原生图像生成与编辑

**组件 ID：** `native-imagegen`；**类别：** native_tool；**记录状态：** available_current_session。

**免 Key 路线：** 使用当前 image_gen.imagegen 等实际暴露的原生能力及其参考图接口。

**前提：**

- 目标任务有实际图像工具
- 真实参考图可通过受支持机制传入

**排除分支：**

- 把可见 imagegen 技能名当成引擎已可用
- 自动切换到要求 OPENAI_API_KEY 的 CLI
- 编造 seed、mask、ControlNet 或精确尺寸参数

**核验依据：**

本会话原生工具契约明确支持文本提示与参考图编辑；目标桌面任务须自检。

## YouMind AI Image Prompts

**组件 ID：** `youmind-prompts`；**类别：** reference_retrieval_skill；**记录状态：** needs_installation。

**免 Key 路线：** 检索公开提示词及对应样图，用宿主模型解释可迁移的构图和光线；不承担生成。

**来源：** [YouMind AI Image Prompts](https://github.com/YouMind-OpenLab/ai-image-prompts-skill)

**前提：**

- 安装所选技能及其参考数据
- 能读取公开样图；更新脚本需要 Node/网络

**排除分支：**

- 因提示词宣称跨模型就保证结果相同
- 把提示词图库当成生成引擎

**许可记录：**

MIT

## baoyu-cover-image

**组件 ID：** `baoyu-cover-image`；**类别：** planning_skill；**记录状态：** needs_installation。

**免 Key 路线：** 使用封面构图/色彩/文字/氛围规划，执行固定到已可用原生图像工具。

**来源：** [baoyu-cover-image](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-cover-image/SKILL.md)

**前提：**

- 按子技能安装并保留 references
- 生成后端另行核验

**排除分支：**

- 整仓全装并默认启用 Key 后端
- 自动完整重生成来解决所有问题
- 把代码覆盖错字当作原生编辑

**装配注意：**

用户已要求少操作时使用该组件支持的 --quick 路径，明确 aspect/language/backend；不自动接受新付费。

## baoyu-xhs-images

**组件 ID：** `baoyu-xhs-images`；**类别：** editorial_storyboard_skill；**记录状态：** needs_installation。

**免 Key 路线：** 用于受众角度、分页大纲与每页画面规划，图像执行固定为原生生图；交接文字卡片时只取已冻结大纲。

**来源：** [baoyu-xhs-images](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-xhs-images/SKILL.md)

**前提：**

- 按子技能安装
- 使用真实内容素材
- 实际图像能力或独立排版执行器

**排除分支：**

- 把完整生成页再交另一个排版器重复渲染
- 宣称会自动发布小红书
- 外部模型/图库 Key 后端

**装配注意：**

使用其支持的 --yes 路径承接用户少操作偏好。只选一个分页策略，不默认生成三整套。

## Guizang Social Card Skill

**组件 ID：** `guizang-social-card`；**类别：** layout_skill_and_local_renderer；**记录状态：** needs_installation。

**免 Key 路线：** 用已有文本/图片在独立 HTML 卡片工程排版，经本地 Playwright 导出；主视觉新建/编辑仍交原生图像工具。

**来源：** [Guizang Social Card Skill](https://github.com/op7418/guizang-social-card-skill)

**前提：**

- Node/npm 与 Playwright 浏览器
- 可用字体及真实素材
- 保留原组件目录与许可

**排除分支：**

- 把 HTML 排版冒充图像模型
- 用代码补丁擦改已生成图中文字
- 需图库或模型 Key 的素材分支
- 默认将 Live Photo 当成长视频剪辑

**装配注意：**

总控在用户现有授权范围内安排一次常规版式验证，不重复询问是否审稿；字体首次下载属于部署依赖。

**许可记录：**

AGPL-3.0；本规划不复制其源码。

## Canva 官方 MCP

**组件 ID：** `canva-official`；**类别：** official_authenticated_design_tool；**记录状态：** needs_connection。

**免 Key 路线：** 登录并授权 Canva 账号，通过官方工具创建、编辑及导出真实 Canva 设计。

**来源：** [Canva 官方 MCP](https://www.canva.dev/solutions/mcp/)

**前提：**

- 支持的宿主接入
- 账号登录授权
- 工具 schema、文件权限与导出能力核验

**排除分支：**

- 自行编写 Connect API 集成并索要 Key
- 假称仅有图片就是可编辑 Canva 文件
