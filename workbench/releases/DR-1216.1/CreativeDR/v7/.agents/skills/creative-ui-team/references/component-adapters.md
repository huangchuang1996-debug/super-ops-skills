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
