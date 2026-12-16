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

## UI UX Pro Max 基础开源版

**组件 ID：** `ui-ux-pro-max`；**类别：** design_system_skill；**记录状态：** needs_installation。

**免 Key 路线：** 本地 Python 标准库搜索与设计规范生成，已有 Codex 执行实现。

**来源：** [UI UX Pro Max 基础开源版](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)

**前提：**

- Python 3
- 安装时用当前官方 CLI 或宿主机制
- 目标项目的技术栈与现有 tokens

**排除分支：**

- Premium 品牌/生图能力当作基础版已包含
- 另接外部生成 API
- 给已有项目另建互不兼容的设计系统

**许可记录：**

MIT

## shadcn/ui 公开组件与官方 MCP

**组件 ID：** `shadcn-ui`；**类别：** component_library_and_tool；**记录状态：** needs_installation。

**免 Key 路线：** 使用公开 registry 的真实组件源码/CLI或 MCP；标准 registry 不要求第三方 Key。

**来源：** [shadcn/ui 公开组件与官方 MCP](https://ui.shadcn.com/docs/mcp)

**前提：**

- 兼容前端项目
- Node/npm
- 正确 components.json 与已有组件约定

**排除分支：**

- 私有或付费 registry Token
- 在非 React 兼容栈硬套组件
- 只复制静态外观不实现状态

## Impeccable 开源技能与检测器

**组件 ID：** `impeccable`；**类别：** design_review_skill_and_local_checker；**记录状态：** needs_installation。

**免 Key 路线：** 本地 skills 与 detector 对实际源码/页面进行审查，选择 critique/audit/polish/harden 等明确动作。

**来源：** [Impeccable 开源技能与检测器](https://github.com/pbakaus/impeccable)

**前提：**

- 安装组件
- 页面检测需要可用 Chrome/Edge 或等价环境
- 初次检测引擎下载

**排除分支：**

- 以分数代替实际问题证据
- 自动批准项目 hook
- 整站反复变体生成
- 外部付费服务或 Key 分支

**装配注意：**

源码静态检查与实际页面检查分开；可按任务直接运行一次检测，hook 非必需。

**许可记录：**

Apache-2.0

## Figma 官方插件/MCP

**组件 ID：** `figma-official`；**类别：** official_authenticated_design_tool；**记录状态：** needs_connection。

**免 Key 路线：** 官方插件中登录 Figma 并授权已有账号；用于读取设计上下文或真实画布写入。

**来源：** [Figma 官方插件/MCP](https://help.figma.com/hc/en-us/articles/39888629089175-ChatGPT-Codex-CLI-and-Figma-Set-up-the-MCP-server)

**前提：**

- 安装官方插件
- 普通登录并授权
- 目标文件权限与实际可用工具

**排除分支：**

- Southleft 等需 PAT 的控制台路线
- 把 CLI 加 MCP 当作已安装配套 Skills
- 未实际写入却宣称有可编辑稿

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

## Playwright CLI / 已有浏览器验证能力

**组件 ID：** `playwright-cli`；**类别：** browser_verification_tool；**记录状态：** needs_installation。

**免 Key 路线：** 在目标项目实际运行页面，检查布局和交互；若已有宿主浏览器能力足够，不重复安装。

**来源：** [Playwright CLI / 已有浏览器验证能力](https://github.com/microsoft/playwright-cli)

**前提：**

- 目标任务可控制的浏览器
- 本地项目可启动
- 选官方 CLI 时 Node 20+ 与浏览器运行时

**排除分支：**

- 把截图审查当作交互已测试
- 同时维护多套浏览器读取层
- 未获准读取其他账号会话

## 宿主原生网页搜索

**组件 ID：** `native-search`；**类别：** native_tool；**记录状态：** tool_schema_available_target_runtime_unverified。

**免 Key 路线：** 使用当前宿主提供的检索工具，不接独立搜索API

**前提：**

- 当前任务可调用搜索；结果页能实际打开

**排除分支：**

- Brave/Exa/Serper/Parallel自管Key分支

## 已授权正常浏览器会话

**组件 ID：** `authorized-browser`；**类别：** native_tool_or_bridge；**记录状态：** tool_schema_available_target_runtime_unverified。

**免 Key 路线：** 正常网页登录；按已授权范围只读

**前提：**

- 目标站点可达
- 使用已选定账号和授权页面

**排除分支：**

- 绕过登录/验证码
- 批量写操作
- 手填Cookie或Token

## Python / SQLite 数据分析

**组件 ID：** `local-analysis`；**类别：** local_runtime；**记录状态：** available_in_current_executor_target_unverified。

**免 Key 路线：** 本地读取JSONL/CSV、计算和存储；模型解释使用当前宿主

**前提：**

- 目标任务可执行Python
- 合法可读的数据文件

**排除分支：**

- 远程模型/数据库Key

## 原生 Automations / dot / 已有本地调度

**组件 ID：** `native-scheduler`；**类别：** scheduler；**记录状态：** tool_schema_available_not_scheduled。

**免 Key 路线：** 使用实际可用宿主任务能力或已部署本地调度；不配置第三方推送Key

**前提：**

- 用户有具体重复任务需求
- 主题、时区、频率、来源、交付位置明确
- 实际服务可用

**排除分支：**

- 没有回执便声称运行
- 本次规划自动启动
- 手填Webhook/Token通知

## OpenCLI + opencli-browser

**组件 ID：** `opencli-browser`；**类别：** cli_browser_bridge_and_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 本机Browser Bridge复用本人普通登录，选只读命令

**来源：** [OpenCLI + opencli-browser](https://github.com/jackwener/OpenCLI/blob/main/docs/guide/browser-bridge.md)

**前提：**

- 本机运行时
- Browser Bridge
- 目标网站正常会话
- 一次实际只读试跑

**排除分支：**

- 发布/点赞/关注/私信
- 第三方数据API替代
- 重复采集底座

## xiaohongshu-mcp

**组件 ID：** `xiaohongshu-mcp`；**类别：** local_mcp_and_browser_service；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 本人普通登录后搜索、详情、主页和评论读取

**来源：** [xiaohongshu-mcp](https://github.com/xpzouying/xiaohongshu-mcp/blob/main/README.md)

**前提：**

- 本地服务或正常浏览器插件
- 账号普通登录
- 可达MCP端点
- 具体只读调用验收

**排除分支：**

- 自动发布/互动
- 手填账号凭据Token
- 把默认评论样本称为全部评论

## last30days 有界免 Key 研究分支

**组件 ID：** `last30days-local`；**类别：** agent_skill_and_retrieval_engine；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 宿主传入研究计划并负责综合；本地评分；仅实际可用公开源、yt-dlp和已授权正常浏览器/小红书会话

**来源：** [last30days 有界免 Key 研究分支](https://github.com/mvanhorn/last30days-skill/blob/main/CONFIGURATION.md)

**前提：**

- 支持版本的本地运行时
- 宿主模式显式--plan
- 需要的视频源才配yt-dlp
- 平台会话读取先验证

**排除分支：**

- 外部模型重排
- 付费代理或数据API
- 自动实体/竞品解析的Key依赖
- 无字幕转写API
- 手填Token/App Password

## TrendRadar 公共榜单与RSS

**组件 ID：** `trendradar-public`；**类别：** local_app；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 公共热榜、RSS、keyword筛选、历史排名与本地报告；分析由宿主完成

**来源：** [TrendRadar 公共榜单与RSS](https://github.com/sansan0/TrendRadar/blob/master/config/config.yaml)

**前提：**

- Python/uv或Docker
- 已试读公共源
- 本地历史数据目录

**排除分支：**

- AI分析/翻译
- DeepSeek联网搜索
- Token/Webhook通知
- 榜单排名冒充点赞或全量内容

## RSSHub 按路由筛选

**组件 ID：** `rsshub-public`；**类别：** rss_service；**记录状态：** repository_verified_route_dependencies_unverified。

**免 Key 路线：** 仅逐条验证无需额外凭据的公共路由；原生RSS优先

**来源：** [RSSHub 按路由筛选](https://github.com/DIYgod/RSSHub)

**前提：**

- 本地或可达实例
- 具体路由实测
- 字段和更新时间可观测

**排除分支：**

- 要求手填Cookie/Key的路由
- 全平台或稳定性承诺

## changedetection.io UI / 只读 OAuth MCP

**组件 ID：** `changedetection-oauth-ui`；**类别：** monitoring_app_and_oauth_mcp；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 本地网页UI，或普通OAuth 2.1登录连接可达 /mcp/v1；按需只读scope

**来源：** [changedetection.io UI / 只读 OAuth MCP](https://changedetection.io/MCP)

**前提：**

- 应用已部署或已有账号
- MCP按需开启
- 可达端点
- 实际OAuth能力和权限验收

**排除分支：**

- 命名access-token手填分支
- 外部模型摘要Key
- 当作全网热点搜索

## Marketing Skills / product-marketing

**组件 ID：** `marketing-product-context`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 使用当前宿主维护受众、产品事实、定位与品牌语气

**来源：** [Marketing Skills / product-marketing](https://github.com/coreyhaines31/marketingskills/blob/main/skills/product-marketing/SKILL.md)

**前提：**

- 读取实际安装版本
- 用户已有资料或可验证公开材料

**排除分支：**

- 付费外部集成
- 重复询问已有上下文
- 自动推广/广告写操作

## Marketing Skills / customer-research

**组件 ID：** `marketing-customer-research`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 分析用户已给资料和已授权公开内容；由宿主归纳需求

**来源：** [Marketing Skills / customer-research](https://github.com/coreyhaines31/marketingskills/blob/main/skills/customer-research/SKILL.md)

**前提：**

- 真实评论/访谈/问卷等证据
- 逐条来源定位

**排除分支：**

- 未经授权联系受访者
- 付费数据平台Key分支
- 把模型推测当访谈结果

## Marketing Skills / content-strategy

**组件 ID：** `marketing-content-strategy`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 以已验证用户需求和品牌资料决定内容结构与优先级

**来源：** [Marketing Skills / content-strategy](https://github.com/coreyhaines31/marketingskills/blob/main/skills/content-strategy/SKILL.md)

**前提：**

- 事实简报
- 证据和可制作资源

**排除分支：**

- 凭空填写搜索量/转化率
- 外部SEO或模型Key

## Marketing Skills / copywriting

**组件 ID：** `marketing-copywriting`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 现有宿主起草页面型主文案、标题、CTA

**来源：** [Marketing Skills / copywriting](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/SKILL.md)

**前提：**

- 明确页面目的
- 可支持的产品事实

**排除分支：**

- 未经支持的结果承诺
- 把页面文案模板机械套在所有社媒格式

## Marketing Skills / social

**组件 ID：** `marketing-social`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 当前宿主做平台内容改编；中文平台读对应参考

**来源：** [Marketing Skills / social](https://github.com/coreyhaines31/marketingskills/blob/main/skills/social/SKILL.md)

**前提：**

- 事实主稿
- 平台和格式
- 实际当前规则需要核验

**排除分支：**

- 整库发布/广告集成自动启用
- API发布
- 未经用户授权发帖

## Marketing Skills / copy-editing

**组件 ID：** `marketing-copy-editing`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 现有宿主分项修订清晰度、声音、证据和表达

**来源：** [Marketing Skills / copy-editing](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copy-editing/SKILL.md)

**前提：**

- 完整实际稿件
- 事实台账
- 语气约束

**排除分支：**

- 为润色改动数字/主体/确定程度
- 机械为每句重写

## Humanizer-zh

**组件 ID：** `humanizer-zh`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 现有宿主执行中文保真编辑，移除冗余和生硬套话

**来源：** [Humanizer-zh](https://github.com/op7418/Humanizer-zh/blob/main/SKILL.md)

**前提：**

- 可读文本
- 明确要保留的事实和作者声音

**排除分支：**

- AI检测绕过保证
- 编造亲历或身份
- 将编辑指导当生成引擎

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
