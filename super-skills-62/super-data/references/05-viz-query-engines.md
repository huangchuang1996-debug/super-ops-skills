# 可视化与查询引擎（super-data references）

> 深度融合分片10（2026-12-30）：逐个亲读源技能全部SKILL.md后提炼原子，去重合并而成；不整段复制原文。推广/付费订阅/外部API/凭据段已剔除只登记；脚本未审未运行，使用前须单独审查。缺数不填零、口径先于结论。

## 统一方法（融合后）
1. 选图对题：比较横条、趋势折线（标周末/节假日/口径变更）、构成堆叠条、分布直方/箱线、关系散点；标题写结论，轴单位来源截止日齐全，空值不画零。
2. 无障碍与响应式：颜色不只靠红绿、直接标签、灰度可读、终尺寸检查；出版图按栏宽设计（单栏~3.5in双栏~7in）并示不确定性。
3. 交互图：ECharts option/dataset变换/大数据性能，Plotly/Bokeh联动视图自包含HTML；引擎二选一不叠加，飞书卡片与空间网页分场景。
4. 查询：先schema/行数、默认LIMIT、只读打开指定文件；SQL默认只生成SELECT并标未EXPLAIN，写操作须授权与影响行数预估，凭据不入聊天。
5. 引擎现实：DuckDB/chdb/Polars/Dask/Postgres本机未必装，未授权不安装、不上传数据远程算；降级用sqlite3/pandas并标注实际引擎，未运行标未验证。

## 能力原子索引（源技能→原子）

| 源技能 | 独有能力原子 | 合并说明 |
|---|---|---|
| `data-visualization` | 选图/色彩/无障碍/响应式与五店图表纪律（横条/折线/堆叠/子弹图） | 核心 |
| `echarts-pro` | ECharts option配置、dataset变换、大数据性能、自定义渲染 | 与interactive合并引擎选型 |
| `interactive-science-plots` | Plotly/Bokeh联动探索、自包含HTML、规模处理与分享保真 | 与echarts合并 |
| `publication-figures` | 出版图：版式/字体/data-ink、终尺寸设计、不确定性、灰度检查、多子图 | 与documents的figure-studio分工：本件数据图 |
| `duckdb-query` | DuckDB查询流程、Friendly SQL、结果规模预估与降级sqlite路线 | 本机未装登记，不自装 |
| `duckdb-convert-file` | 文件格式转换与回读行数首行核对、不覆盖原件 | 与duckdb-query合并 |
| `attach-db` | 挂载DuckDB：路径解析、校验、schema探索、状态文件登记验证 | 与duckdb合并，凭据不入状态文件 |
| `chdb-sql` | chdb进程内ClickHouse SQL、跨源join、Session有状态管线 | 与duckdb合并引擎目录 |
| `chdb-datastore` | chdb DataStore类pandas API、跨源连接与写出 | 与chdb-sql合并 |
| `polars` | Polars惰性表达式、单表达式多列、canonical query、内存与版本API核验 | 未装降级pandas并标注 |
| `dask` | 超内存并行DataFrame/Array/Bags/Futures、惰性compute | 淘汰入口，六店量级用不上只登记 |
| `postgresql-optimization` | Postgres JSONB/数组/窗口/全文/索引与调优目录 | 无库连接只登记方法 |
| `sql-queries` | 自然语言转SQL骨架与方言说明 | 无护栏原文已补只读纪律 |

## 使用纪律

- 先按本库方法做，再按需回源技能目录查细节；源目录不删不移。
- 未装依赖/未接入工具/未核模型名一律明说，不自装、不登录、不付费、不外发数据。
- 脚本仅登记未审：运行前审代码、确认输入输出与副作用，自动装依赖/联网/外发脚本禁止默认触发。
