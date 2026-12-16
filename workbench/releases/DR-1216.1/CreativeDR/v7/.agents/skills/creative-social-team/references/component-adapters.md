> V6状态更新：实际选型先读 [当前路线状态](tool-selection-v6.md)；本页旧组件记录不代替2026-12-07后的核验。

# 技能与工具适配

这些是模块可调用的配套能力，类别与实际状态分别记录。社区源码不在本技能中；缺少时由本包模块规范和真实可用宿主能力完成可行部分，不冒充已调用该社区技能。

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
