---
name: pr-crisis-communication
description: 用 SCCT 归责定性决定危机回应策略（受害型/意外型/可预防型），按预防—回应—恢复三阶段与 3C 声明框架（关切/承诺/掌控）写危机声明。用于差评风波、食安或员工事件、负面报道、舆情爆发时的对外回应与恢复计划。
source: charlieviettq/awesome-agent-skill (.claude/skills/pr-crisis-communication)
license: MIT
---

# Crisis Communication

> 适用：五店遇到差评风波、食安质疑、员工事件、负面报道或舆情爆发，需要对外回应时。
> 与已装技能分工：首份声明的时效与渠道排序走 crisis-comms-external；事件诊断与时间线核实走 diagnose-pr-crisis；本技能只补“先定性再定策略”——按 SCCT 归责程度选回应策略，并按 3C 框架写声明。
> 文中所有时限（黄金一小时、24 小时等）与分级均为原作者示例，不是行业标准也不是平台规则；用户按自家实际情况自定，外部数字禁用。
> 只出方案与声明草稿，不自动发布、不联系媒体、不抓取舆情；真实发布、对外承诺须批准。

## Framework

```
IRON LAW: Respond in the Golden Hour

The first public response must come within 1 hour of the crisis becoming
public. Silence creates a vacuum that others fill with speculation.
A holding statement ("We are aware and investigating") is better than
no statement. Perfection is the enemy of timeliness.
```

### Three Phases

**1. Prevention** (before crisis)
- Identify potential crises (risk inventory)
- Prepare holding statements and spokesperson training
- Establish a crisis team with clear roles
- Monitor media and social channels

**2. Response** (during crisis)
- Activate crisis team
- Issue holding statement immediately
- Gather facts rapidly
- Issue full statement using 3C framework:
  - **Concern**: Show empathy for affected parties
  - **Commitment**: State what you're doing about it
  - **Control**: Demonstrate you're managing the situation

**3. Recovery** (after crisis)
- Assess damage and lessons learned
- Implement corrective actions
- Rebuild stakeholder trust through actions (not just words)
- Update crisis plan based on learnings

### SCCT (Situational Crisis Communication Theory)

先定性，再定策略。归责程度决定回应姿态，不是一律道歉，也不是一律否认。

| Crisis Type | Attribution of Blame | Response Strategy |
|------------|---------------------|-------------------|
| **Victim** (natural disaster, rumor) | Low — organization is also a victim | Deny / Diminish |
| **Accidental** (technical error, product defect) | Medium — unintentional | Diminish / Rebuild |
| **Preventable** (human error, organizational failure) | High — could have been avoided | Rebuild (full apology + corrective action) |

餐饮对照：
- 受害型：谣言、恶意差评、自然灾害导致停业——先澄清事实，不抢先揽责。
- 意外型：偶发品控缺陷、设备故障——承认事实、说明处置，不夸大也不缩小。
- 可预防型：人为失误、管理漏洞——完整道歉 + 纠正行动 + 防止再犯的办法。
- 定性待调查时先按意外型走 Diminish，调查确认是人为失误再升格为 Rebuild；不要在事实未明时全盘认错，也不要否认可能性。

### Crisis Statement Template

```
[Concern] We are deeply concerned about [specific situation] and our
thoughts are with [affected parties].

[Facts] Here is what we know: [factual summary, no speculation].

[Commitment] We are taking the following immediate actions:
1. [Action 1]
2. [Action 2]

[Control] We have activated [response team/process] and will provide
updates [frequency and channel].

[Contact] For questions, contact [spokesperson, channel].
```

声明五段缺一不可：关切、事实、承诺、掌控、联系方式。只写已核实事实，未核实写“正在调查”，不猜测、不编数字。

### What NOT to Say（禁语表）

| Don't | Why | Instead |
|-------|-----|---------|
| "No comment" | Implies guilt or indifference | "We are investigating and will share findings" |
| "We're sorry IF anyone was offended" | Non-apology, dismissive | "We apologize for [specific thing]" |
| Blame others | Looks defensive | Take responsibility for your part |
| Speculate | May be wrong, creates new problems | "Here is what we know so far" |
| Minimize | Alienates affected people | Acknowledge the seriousness |

### Recovery Readiness Gate（恢复启动门槛）

不要在火还没灭时讲“我们回来了”。以下全部为真，才进入主动恢复叙事；任一为否，继续留在危机处理模式：

- 根本原因已公开承认
- 纠正行动已落实（不是只承诺）
- 没有正在进行的媒体调查
- 受影响的客人已得到补偿/妥善处理
- 内部流程已修正并留档
- 近一段窗口内无新事件（窗口时长用户自定，原作者示例为 14 天）

## Output Format

```markdown
# Crisis Response Plan: {Situation}

## Crisis Assessment
- Type: Victim / Accidental / Preventable
- Severity: Low / Medium / High
- Stakeholders affected: {list}
- Media attention level: {current state}

## Immediate Response (< 1 hour)
- Holding statement: {draft}
- Spokesperson: {who}
- Internal notification: {who needs to know}

## Full Response (< 24 hours)
- Full statement: {draft using 3C framework}
- Key messages (3 max): ...
- Channel strategy: {where to publish}
- Q&A preparation: {anticipated questions + answers}

## Recovery Plan
- Corrective actions: ...
- Trust-rebuilding steps: ...
- Timeline: ...
```

## Gotchas

- **Never lie or speculate**: If you don't know, say "We are investigating." A wrong fact in a crisis statement becomes the next crisis.
- **Social media accelerates everything**: A crisis that would have taken days to develop in 2010 takes hours in 2025. Speed of response must match speed of spread.
- **Internal communication first**: Employees should hear from you before they hear from the media. Issue internal statement before or simultaneously with external.
- **Apology requires specificity**: "We're sorry if anyone was offended" is not an apology. "We apologize for [specific action] that caused [specific harm]" is.
- **Legal vs PR tension**: Legal team wants to say nothing (liability). PR team wants to say everything (trust). The right answer is usually: acknowledge facts, show empathy, commit to action — without admitting legal liability prematurely.

## Notes on the Uninstalled Reference

原仓 `references/social-crisis.md`（社媒危机手册）未随装：其中 Velocity × Sentiment × Source 三维判断结构可用——按传播速度、负面占比、信源权威三维判断是危机还是噪音；但其数值阈值表（30 分钟转发量分档、负面占比分档）为原作者示例，禁用，阈值由用户按自家实测自定。舆情监测不用任何监控工具或 API，只用用户提供的导出、截图与已核实事实。
