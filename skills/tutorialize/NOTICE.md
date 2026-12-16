# NOTICE — tutorialize

- 来源仓：ChrisQuarsh/tutorialize（分支 main，2026-12-11 读取）
- 许可：MIT（LICENSE 原文随附）
- 安装内容：`skills/tutorialize/SKILL.md` 原文 + LICENSE 原文。引擎代码未随装。
- 脚本审查：引擎（`engine/cli.ts`，Playwright 驱动 Chrome 录制）未随装、未审查；SKILL.md 本身为方法文档。
- 执行说明：渲染经 HyperFrames（npx 首次拉取本地渲染包，无账号、无密钥；GSAP 与 Inter 字体在渲染时从网上加载）。只用演示数据与 mock，禁止用真实账号/真实客户数据；演示登录信息放 `.env.tutorial`（git 忽略、不打印）。网络默认拦截外部请求（`network.external: 'block'`）。
- 定位：Web 应用 captioned how-to 视频方法（真实浏览器操作录制+步骤字幕+平滑缩放+光标+片头尾），与 sop-video 互补（本件以 flow 文件驱动、可随 UI 改动重渲染）。
## 使用限制（大脑统一纪律）
- 参数须用户给真实数：涉及价格、时长、数量、效果等数字一律以用户提供的真实数为准，禁止编造、禁止引用外部数字。
- 外部数字禁用：不得把网上案例的 GMV/播放量/转化率当作本店数据或承诺。
- 不代登、不自动发布：不代用户登录任何账号，不自动向任何平台发布内容；发布动作一律由用户本人执行。
- 素材合规：只用自有或已获授权的素材；引用他人素材须附出处与授权声明。
