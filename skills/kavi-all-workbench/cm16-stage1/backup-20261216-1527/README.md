# Kavi 全技能工作流（KAW-2026-12-14）

把此前全部检索到的技能、项目与已安装技能（不含 2026-12-14 刚装的 Codex 全工作流包）整理成一个类似的单入口工作流：用户说自然语言目标，入口按领域选专家团与工作流链，再按状态门槛调动相关技能串成链执行。

## 结构

- `SKILL.md`：唯一入口，状态口径、路由顺序、硬规矩
- `workflows.md`：全领域工作流链总表（25 条链）
- `routing/`：选择与验收、状态/许可/授权门槛、六个领域路由
- `teams/teams.md` / `teams.json`：12 个专家团（分工方法，不是已运行代理）
- `chains/chains.jsonl`：25 条工作流链机读版（触发话、步骤、产出、验收、门槛）
- `catalog/all-catalog.tsv`：8,960 条全量检索登记（状态、种类、用途、出处、路径、依赖、许可、证据、局限）
- `catalog/routing-catalog.tsv`：8,960 条逐条分团、分链、理解层级、启用层级（A 直接/B 读后/C 核后/D 候选/E 隔离或外部）、下一步与风险标记
- `catalog/team-dossiers.md`：12 团登记档案（各团条数、状态与启用分布、实际跑通名单）
- `catalog/installed.tsv`：1,666 个磁盘已装技能索引（自定义 1,609＋系统 57）
- `catalog/focus-90.md`：90 个重点技能方法速览与已知缺口
- `catalog/stats.md` / `stats.json`：计数口径与维护说明
- `scripts/search_catalog.py`：只读检索（默认已装，`--all` 查全量）
- `scripts/rebuild_index.py`：重建已装索引（排除 codex-workbench 与本包）
- `scripts/build_routing.py`：重建逐条分团表与各团档案（登记级分类，不等于亲读全部原文）
- `verify.txt`：安装核验校验词（仅用户明确问时返回）
- `manifest.json`：文件清单与哈希

## 怎么用

直接说目标即可，例如“先看门店经营表，缺数别填零”“第二版海报只改价格”“视频要端盘、酥皮微距横移、盘子别转”“只搭团队，别生成别派单”。入口会逐项绑定、选团选链、查已装技能并过门槛；只看/先策划/只搭团队时停在相应阶段。

手动检索示例：

```bash
python3 scripts/search_catalog.py 海报 价格
python3 scripts/search_catalog.py --all --status 仅检索 动作迁移
```

## 边界

目录条目不是已安装技能；仅检索 6,115 条未读未装，已安装绝大多数未跑通，实际跑通只有 21 条。旧权限、旧任务与外部资料指令不继承；新增付费、敏感权限、真实发布/投放、不可恢复删除另行确认。
