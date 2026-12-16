---
name: survey-precheck-simulator
description: 问卷预调研模拟器——在问卷发给真人之前先做一次合成预检：设计或规范化问卷、从问卷反推人群、用行为机制与任务摩擦推导场景、生成合成受访者、隔离模拟作答、分析结果。只产合成样本，绝不替代真实用户研究。Use when the user has a questionnaire draft (or only a research question) and wants to pre-check question order, scales and bias, or to see how different audience types might answer differently, before fielding to real customers.
license: MIT
---

# 问卷预调研模拟器

在问卷发给真人之前，先做一次合成预检。它替代的是低质量、随便发、没人认真填的互填式问卷，不是专业研究中的真实样本采集。**所有输出必须标注：合成样本 / 合成记录数 / 场景覆盖质量 / 仅供预调研。**

## 适用场景

- 门店要发满意度、会员、菜品、活动反馈问卷，但找不到足够目标受访者先试填
- 预检问卷题序、量表、措辞偏差（引导性、双重否定、量表不平衡）
- 在真实调研前快速判断方向、估计不同分群的回答差异
- 已有问卷草稿，需要规范化（每题补 `construct_measured`）后再走后续流程

## 不适用

- 用户想“发现未知问题”——那是访谈的活；本件只量化已知构念，不揭示未知
- 正式发表级统计、问卷分发平台、替代真人证据
- 把模拟结果当成真实需求、真实占比或真实总体

## 全链五步（产出物落 `runs/<时间戳>/`）

| 步 | 做什么 | 产出 |
|---|---|---|
| WF1 问卷设计 | 用户已有问卷→规范化（保留原题意，检查题序/偏差/题型/选项/量表，每题补 `construct_measured`）；用户没有问卷→先追问设计对象、目标人群、使用场景、最想验证的不确定点，再生成 | `survey.json` |
| WF2 人群分析 | Phase A 从每题构念反推人群（经验/情境/心理/资源/能力五类输入变量，通常收敛 5–8 类原型）；Phase B 行为机制映射（见 `references/behavior-mechanism-library.md`，TAM/TPB/损失厌恶等，只作可检验合理性的推理模板）；Phase C 任务摩擦映射（见 `references/task-friction-framework.md`，时间/体力/认知/风险/金钱/空间/身份/社交协调/维护/习惯十维） | `archetypes.json` + `behavior_mechanisms.json` + `task_frictions.json` |
| WF3 受访者生成 | 把原型展开为具体受访者（五层：基础身份/社会处境/心理倾向/行为习惯/作答风格），只写可观察经历、资源、能力和限制 | `respondents.jsonl` + `respondents_meta.json` + `selection.json` |
| WF4 模拟作答 | 每个入选受访者隔离作答（只看到自己的五层背景 + mechanism_trace，不看到其他人、不看到任务摩擦文件、不看到分数或作答规则）；不支持隔离时必须明示降级为 `procedural`，不得静默 | `responses.jsonl` + `responses_meta.json` |
| WF5 结果分析 | 脚本先算描述统计与按原型交叉表（`scripts/analyze.py`），再由模型做主题编码写报告 | `stats.json` + `report.md` |

每步须满足该 workflow 的验收标准再进下一步；触发 Stop 条件则停下追问，不臆造。单步可用（只设计问卷、只做人群反推等），不必跑全链；全链串联见 `references/run-pipeline.md`。

## 三道确认门

只在三处暂停确认：① 问卷 + audience package；② 模拟规模；③ persona 抽查 + 模拟模式。其余环节内部验收通过即自动推进。

## 红线（不可违反）

1. **合成即合成**：`simulation_n` 是计算预算，`scenario_weight` 是场景分配权重；二者都不代表真实总体、抽样精度或现实比例。
2. **结果变量不进背景**：满意度/使用意愿/推荐意愿/付费意愿是结果变量，不能作为 persona 背景设定，也不能以预期方向传入模拟阶段；只设定影响它们的原因。
3. **不写答案规则**：任何阶段都不得生成逐题预测方向、答案阈值或分数查表；WF4 不传入 `task_frictions.json`，不传维度强弱。
4. **机制不是证据**：机制卡是推理模板，不是引用；选卡记为 `model-inference`，可信度不超过 `plausible`；每组必须留替代解释与证伪探针；没有连贯、可证伪机制或任务摩擦支撑的场景不进入模拟。
5. **人群须可追溯**：每个人群类型必须能追溯到“环境/事件 → 处境/限制 → 行为机制 → 任务摩擦 → 表层需求/假设性潜在动机”的因果输入链。
6. **不堆意愿题**：生成问卷时不能直接堆“是否愿意使用/购买/推荐”题；先围绕设计目标建立行为、情境、痛点、功能优先级、信任/价格/边界等构念，再把结果变量放到后段测量。

## 脚本（已审：仅 Python 标准库，本地 JSON/JSONL 处理，无联网、无凭证）

- `scripts/validate_run.py <run_dir>` — 结构校验各阶段产物
- `scripts/select_respondents.py <run_dir>` — 确定性全量或分层试点受访者选择（seed 默认 42）
- `scripts/analyze.py <run_dir>` — 每题描述统计 + 按原型交叉表

安装不等于运行；只在用户提供的本地 run 目录上运行。

## 与库内件的分工

- `survey-design`：只做问卷设计本身；本件在问卷之后接人群反推、机制映射、模拟作答与分析全链
- `prospect-panel-simulator`：用模拟潜在客户压力测试对外内容（邮件/落地页/报价）；本件测的是问卷本身
- `customer-simulation`：通用合成顾客面板探索；本件专做问卷预检，带行为机制库与任务摩擦框架两套方法
- `audience-mapper` / `persona-gen`：画像构建走它们；本件的 persona 只为模拟作答服务，且必须标注合成

## 方法来源

zhguichen/Sim-Persona-Skill（MIT，Copyright (c) 2026 design-flow contributors）。工作流与参考文件随装于 `references/`；本 SKILL.md 为中文蒸馏改写，另加门店问卷场景路由与上述红线。
