# 后端、API 与数据层库

## API 设计与文档
- API 文档生成：从代码抽端点/参数/示例/错误码，多语言示例、错误全表、一致格式。
- 前后端交接文档：业务背景、端点表（方法/路径/权限/请求/响应）、DTO、枚举常量、校验规则、边界与联调注记；权限写清角色或 public。
- OpenAPI→TS：由规格生成接口与运行时守卫，规格为单一事实源。
- GraphQL：schema 按客户端需求设计、显式可空性、为演进留口（加字段易删字段难）、输入/输出类型分离、分页/错误/安全（深度与复杂度限制）；operations 命名、变量、片段复用；Apollo Client 缓存/片段/错误处理/SSR 集成、Server 上下文与数据源、Federation 实体与 @requires/@shareable（小众登记）、Kotlin 客户端代码生成与自定义标量。
- 校验契约：Zod schema 即契约（infer 类型跟随 schema、refine 跨字段、判别联合）；Pydantic 多模型（Base/Create/Update/Response/InDB）与 camelCase 别名。

## 后端框架原子
- NestJS 五件套：模块/控制器/服务布局、POST 默认 201（无创建用 @HttpCode(200)）、全局守卫+@Public+策略授权、请求体全校验、状态码与错误体、SSE；数据层按 owner 作用域查询、游标分页优于 OFFSET、生产配置校验/结构化日志/健康检查/限流/优雅停机；测试分层与每文件独立库。注：@nestjs/authentication 等第一方包说法须现查官方文档核实后再用（strict-api 原则）。
- Node：框架选型、分层、异步与错误处理、校验与安全决策清单。
- Go：goroutine/channel 并发、gRPC/REST 微服务、pprof 性能、泛型与接口、错误包装。
- Laravel（登记）：路由/校验/Eloquent/API/认证/队列/缓存的惯例全表。
- Electron 驱动：隔离 profile 启动、点击/输入/截图、渲染与主进程代码执行、日志读取；脚本未审不推荐运行。
- PocketBase 三件：API rules 五类与过滤表达式（@request/@collection 宏、geoDistance）、生产部署（systemd/反代/TLS/备份/S3/限流硬化，MemoryMax 等参数按机调）、迁移与集合快照同步（删除缺失项须谨慎）。

## 数据库原子
- 迁移：零停机 expand/contract（加列→双写→回填→切读→删旧）、重命名与改类型分步、回滚路径先测、回填分批避热路径。
- 优化：先找 top 慢查询、读 EXPLAIN（全表扫/回表/排序）、覆盖索引、改写查询、验证改进同口径对照；MySQL/InnoDB 模式/索引/分区/事务锁/复制；Mongo 索引原则与聚合优化、反模式对照；Postgres（Supabase 版）类型选择/JSONB 索引/全文检索等规则分级；Prisma CLI 与 Client API（查询/过滤/关系/事务/原始查询，agent 安全边界：不直连生产库乱改）。
- Redis：数据结构选型、缓存策略必带 TTL、队列/限流、热 key 与集群分片、持久化取舍。
- 退役迁移：先证明替代品、逐个迁消费者、零使用才删、Hyrum 定律（可观测行为都有人依赖）。

## 语言与工具链
- 现代 Python：uv/ruff/ty 工具链、PEP723 单文件脚本依赖、迁移清单、安全扫描配置。
- 现代 C++（登记）：智能指针替裸指针、concepts 替 SFINAE、编译器硬化标志、版本分层采用；Boost.Asio 异步网络：缓冲生命周期、单 socket 单写队列、协程/回调选型与版本下限。
- WASM（登记）：线性内存 64KiB 页、绑定生成胶水、Rust wasm-pack 路径。
- i18n：字符串抽取、ICU 复数、locale 格式化、RTL、伪本地化 QA。
- PowerShell：运算符括号、编码、空检查、错误处理、路径规则（Windows 场景登记）。

## 来源技能索引（31，亲读 SKILL.md 后融合，账本 09-design-eng.tsv）

- `apollo-client`（参考融合）
- `apollo-federation`（参考融合（v2淘汰候选救回））
- `apollo-server`（参考融合）
- `boost-asio-pro`（合并淘汰（原子保留））
- `database-migration`（参考融合）
- `database-optimizer`（参考融合）
- `golang-pro`（参考融合）
- `graphql-operations`（参考融合）
- `graphql-schema`（参考融合（v2淘汰候选救回））
- `i18n-localization`（参考融合）
- `laravel-expert`（参考融合（v2淘汰候选救回））
- `modern-cpp`（参考融合（v2淘汰候选救回））
- `modern-python`（参考融合）
- `mongodb-query-optimizer`（参考融合）
- `mysql`（参考融合）
- `nestjs`（参考融合）
- `nestjs-auth`（参考融合）
- `nestjs-data`（参考融合）
- `nestjs-feature`（参考融合）
- `nestjs-production`（参考融合）
- `nodejs-best-practices`（参考融合）
- `openapi-to-typescript`（参考融合）
- `pb-api-rules`（参考融合）
- `pb-migrations`（参考融合）
- `prisma-cli`（参考融合）
- `prisma-client-api`（参考融合）
- `pydantic-models-py`（参考融合）
- `redis-pro`（参考融合）
- `supabase-postgres-best-practices`（参考融合）
- `wasm-pro`（参考融合（v2淘汰候选救回））
- `zod-pro`（参考融合）
