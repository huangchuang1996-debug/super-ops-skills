---
name: awesome-muse-skills
description: 在本地 awesome-muse-skills 目录索引（901 个原创 + 2560 个导入条目）里按任务找候选技能时使用。先查本地技能库有没有现成的，没有再搜这份索引，候选逐个核许可证、no-API、与既有技能是否重复，核过才装，绝不整库批量安装。
---

# Awesome Muse Skills 目录索引

这不是一个可直接执行的技能，而是一份本地可搜的候选目录。来源与口径见 NOTICE-LOCAL.md。

## 什么时候用

- 任务缺一个现成技能、本地技能库（skill-router catalog / muse.skill_search）查不到合适的。
- 用户问「有没有做 X 的技能」「从技能宝库里挑几个」。

## 怎么查

```text
python3 ~/workspace/custom-skills/awesome-muse-skills/scripts/search_catalog.py <关键词...> [--limit 20]
```

- 关键词用英文效果更好（索引描述以英文为主），可多个词，全部命中才返回。
- 输出标注：来源层（original / imported）、许可证、是否已装（同名）、上游路径与链接。
- 也可以直接 grep 本目录的 `skills.json`（901 原创，MIT）与 `skills-imported.json`（2560 导入，许可证逐条不同）。

## 候选到安装的门槛（不可跳过）

1. 先查本地：同名或同功能已装的不重复装；功能重叠的先比质量再决定替换还是并存。
2. 读候选原文：按索引里的 github_url 打开对应 SKILL.md 全文，不凭索引描述判断。
3. 核许可证：imported 层大量条目无许可证字段（1562/2560）、另有 Proprietary 等，无明确许可的不装、不复制；original 层为 MIT。
4. 核 no-API：需 API Key、账号、付费、登录抓取、自动发布的只登记不装（飞书例外不变）。
5. 含脚本的先审脚本再装；安装不等于运行。
6. 装后同步 LICENSE + NOTICE-LOCAL、进 skill-router catalog 并核对三数对齐（磁盘目录 = 域计数和 = installed_total）。

## 禁止

- 不整库批量安装（901 + 2560 条未经逐个核查，含无许可、专有、需 API 与大量重复）。
- 不把索引条数当已装技能数对外汇报；汇报时分清「索引条目」与「已装技能」。
- 索引描述是上游自述，未验证；不把描述里的效果宣称当事实。
