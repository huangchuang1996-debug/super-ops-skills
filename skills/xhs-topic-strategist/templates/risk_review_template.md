# Risk Review Template

用于中高风险赛道或任何包含敏感表达的选题。

## 字段说明

- `risk_level`：`low`、`medium`、`high`。
- `triggered_rules`：触发的风险规则，如护肤功效、投资收益、教育承诺。
- `risky_phrases`：高风险表达及位置。
- `safer_rewrites`：安全改写。
- `final_notes`：最终风险说明。
- `human_review_required`：高风险内容必须为 `true`。

## 可复制输出模板

```markdown
# 风险审查

- risk_level：
- triggered_rules：
  - 
- risky_phrases：
  - phrase：
    location：
    risk_reason：
- safer_rewrites：
  - original：
    rewrite：
    reason：
- final_notes：
- human_review_required：
```

## JSON-like 模板

```text
{
  "risk_level": "low | medium | high",
  "triggered_rules": [
    ""
  ],
  "risky_phrases": [
    {
      "phrase": "",
      "location": "title | cover | draft_copy | tags | comment_prompt | user_input",
      "risk_reason": ""
    }
  ],
  "safer_rewrites": [
    {
      "original": "",
      "rewrite": "",
      "reason": ""
    }
  ],
  "final_notes": "",
  "human_review_required": true
}
```

## 小示例

```markdown
# 风险审查

- risk_level：high
- triggered_rules：
  - 财商理财
  - 投资收益承诺
- risky_phrases：
  - phrase：稳赚
    location：title
    risk_reason：暗示投资收益确定性，属于高风险承诺。
- safer_rewrites：
  - original：新手稳赚理财法
    rewrite：新手理财前先检查的 5 个风险点
    reason：从收益承诺改为风险教育。
- final_notes：该选题发布前必须核实事实，并避免具体投资建议。
- human_review_required：true
```

