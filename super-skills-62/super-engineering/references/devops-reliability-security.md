# 运维、可靠性与安全库

## 部署与发布
- 滚动/蓝绿/金丝雀选型、Docker 与 CI/CD 阶段、健康检查、配置与回滚；五阶段部署流程与部署后验证窗；平台选择决策树。
- GitOps（ArgoCD/Flux 声明式调和、App of Apps、同步策略）、Terraform/OpenTofu 状态管理与锁定、多环境策略、GitHub Actions 移动构建产物——均为登记级，六店当前无此栈，启用须机主批准付费与权限。
- PaaS 三件（厂商中立）：CLI 部署/日志/自动化防错环境与最小权限 token；私网/域名/TLS/出口；日志指标追踪告警与保留期、基数爆炸防线。
- 平台迁移：盘点被忘的集成（webhook/IP 白名单）、DNS TTL 提前降、数据搬运与切流、回滚预案。
- 语义版本：MAJOR 不兼容/MINOR 兼容新增/PATCH 修复；先定义公共 API 面再谈版本。
- Monorepo：工作区布局、任务编排与缓存、版本与 CI 扩展；Nx 项目图/affected/边界强制（登记）；npm/pnpm 锁文件提交、ci 精确安装、workspace、catalog、严格 node_modules。

## 可靠性与事故
- SRE：SLI/SLO 少而有意义、错误预算带冻结策略才有效、按燃烧率告警而非 CPU 尖峰。
- 可观测：先定义「正常」再埋点；结构化日志（稳定事件名+关联 ID+入口字段）、指标、分布式追踪、告警；验证遥测本身可用。
- 事故指挥：严重度分级、指挥角色、沟通模板、干系人管理、时间线重建、事后评审多框架 RCA；脚本（分类/时间线/PIR 生成）未审登记。
- 事后复盘：时间线五标记（开始/发现/确认/缓解/解决）、根因与促成因素分开、行动项有主有期、知识闭环必做。
- 运行手册：按症状组织、凌晨三点可照做、每步有预期输出、危险操作前置警告与回滚、告警与手册 1:1 映射维护。
- 韧性模式（Release It）：超时、重试带退避、熔断、舱壁、降级；无超时即无可靠性。

## 安全
- Web 安全编码（vibesec）：数据层授权（按用户/租户作用域查）、未授权对象返回 404 防枚举、不可猜 ID、输入渲染转义、重定向与文件校验、webhook 验签。
- SAST：Semgrep/SonarQube/CodeQL 配置与 CI 集成、规则分级与误报治理。
- 供应链守卫：扫 npm/PyPI/crates/Actions 已知投毒包与 IOC、CI 配置审计、修复与硬化（锁文件、最小权限、固定版本）；扫描脚本未审登记，运行前先读。
- Git 护栏：hook 拦截 push/reset --hard/clean/branch -D 等危险命令，项目级与全局级二选一并验证生效；合并冲突逐块按双方意图解、跑检查后完成操作。
- SSH：密钥管理与 agent、config 别名、ProxyJump 跳板、多路复用、硬化；私钥永不外发（机主规则）。
- WordPress 运维性能：WP-CLI 安全 search-replace、导出导入、cron/缓存、多站点；后端性能报告、autoload 选项、对象缓存、查询优化；脚本未审登记，生产操作须确认环境与爆炸半径。

## 来源技能索引（32，亲读 SKILL.md 后融合，账本 09-design-eng.tsv）

- `deployment-patterns`（参考融合）
- `deployment-procedures`（参考融合）
- `deprecation-and-migration`（参考融合）
- `git-guardrails-claude-code`（参考融合）
- `git-worktree-manager`（参考融合）
- `github-actions`（参考融合（v2淘汰候选救回））
- `gitops-workflow`（合并淘汰（原子保留））
- `incident-commander`（参考融合）
- `monorepo-pro`（参考融合）
- `npm-pro`（参考融合）
- `nx-pro`（参考融合（v2淘汰候选救回））
- `observability-and-instrumentation`（参考融合）
- `paas-cli`（参考融合）
- `paas-networking`（参考融合）
- `paas-observability`（参考融合）
- `pb-deploy`（参考融合）
- `platform-migration`（参考融合）
- `pnpm-pro`（参考融合（v2淘汰候选救回））
- `postmortem`（参考融合）
- `powershell-windows`（参考融合）
- `release-it`（参考融合）
- `resolving-merge-conflicts`（参考融合）
- `runbook-writer`（核心融合）
- `sast-configuration`（参考融合）
- `semantic-versioning-pro`（参考融合）
- `sre-pro`（参考融合）
- `ssh-expert`（参考融合）
- `supply-chain-guard`（参考融合）
- `terraform-specialist`（参考融合（v2淘汰候选救回））
- `using-git-worktrees`（核心融合）
- `vibesec`（参考融合）
- `wp-performance`（参考融合）
