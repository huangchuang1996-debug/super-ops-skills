# Hotspot Input Template

用于用户主动提供热点，或 Agent 将热点标准化后进入选题流程。

## 字段说明

- `keyword`：热点关键词或核心话题。
- `source`：来源名称，如用户提供、微博热搜、百度热搜、TopHub 等。
- `source_type`：来源类型，如 `user_provided`、`platform_trend`、`search_trend`、`evergreen`。
- `captured_at`：获取或用户提供时间。
- `verification_status`：核实状态，如 `verified`、`partially_verified`、`用户提供，待核实`、`待核实`。
- `summary`：热点摘要，不要夸大热度。
- `trend_type`：热点类型，参考 `HOTSPOT_SOURCES.md`。
- `sentiment`：情绪倾向，如 `positive`、`neutral`、`negative`、`mixed`、`unknown`。
- `related_keywords`：相关关键词。
- `suitable_niches`：适合转译的赛道。
- `risk_level`：`low`、`medium`、`high`。

## 可复制填写模板

```markdown
# 热点输入表

- keyword：
- source：
- source_type：
- captured_at：
- verification_status：
- summary：
- trend_type：
- sentiment：
- related_keywords：
- suitable_niches：
- risk_level：
```

## 小示例

```markdown
# 热点输入表

- keyword：年中绩效复盘
- source：用户提供
- source_type：user_provided
- captured_at：2026-06-17
- verification_status：用户提供，待核实
- summary：年中节点，职场用户通常关注绩效、汇报、复盘和升职沟通。
- trend_type：节日节点型
- sentiment：mixed
- related_keywords：年中复盘、绩效沟通、述职、升职、职场汇报
- suitable_niches：职场、AI 工具效率、读书成长
- risk_level：medium
```

