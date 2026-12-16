# JSON-like Output Template

这是 Markdown 文件中的 JSON-like 输出模板，用于 Agent 结构化表达结果。不要求被程序解析，但结构必须清晰、字段完整、便于复制和审阅。

## 字段说明

- `account_profile`：账号画像与置信度。
- `hotspot_summary`：热点模式、来源和核实状态。
- `top_topics`：Top 选题策划包。
- `backup_topics`：备用选题。
- `rejected_trends`：不建议追的热点或趋势。
- `risk_review`：风险审查结果。
- `human_review_required`：人工审核事项。

## 可复制 JSON-like 模板

```text
{
  "account_profile": {
    "niche": "",
    "sub_niche": "",
    "positioning": "",
    "target_audience": "",
    "pain_points": [],
    "content_style": "",
    "account_stage": "",
    "monetization_goal": "",
    "forbidden_topics": [],
    "available_materials": [],
    "profile_confidence": "high | medium | low | unknown",
    "confidence_notes": ""
  },
  "hotspot_summary": {
    "mode": "live_search | user_provided_hotspots | evergreen",
    "query_or_generation_time": "",
    "sources": [
      {
        "name": "",
        "url_or_path": "",
        "source_type": "",
        "retrieved_at": "",
        "verification_status": "verified | partially_verified | 用户提供，已核实 | 用户提供，待核实 | 待核实 | 非实时热点，基于常青需求生成",
        "notes": ""
      }
    ],
    "core_trends": [],
    "opportunities_for_account": [],
    "unverified_information": []
  },
  "top_topics": [
    {
      "topic": "",
      "score": 0,
      "recommendation_level": "今日优先 | 备用选题 | 需要重构角度 | 不建议做",
      "hotspot_source": "",
      "hotspot_verification_status": "",
      "suitable_niche": "",
      "target_audience": "",
      "user_pain_point": "",
      "content_angle": "",
      "recommended_format": "image_text | video | mixed | checklist | tutorial | review | talking_head",
      "commercial_potential": "high | medium | low",
      "risk_level": "low | medium | high",
      "title_options": [],
      "cover_concept": {
        "cover_text": "",
        "visual_elements": [],
        "style_notes": ""
      },
      "note_structure": [],
      "draft_copy": "",
      "tags": [],
      "comment_prompt": "",
      "risk_notes": [],
      "differentiation_advice": "",
      "human_edits_needed": []
    }
  ],
  "backup_topics": [
    {
      "topic": "",
      "score": 0,
      "reason_for_backup": "",
      "rewrite_suggestion": "",
      "risk_level": "",
      "verification_status": ""
    }
  ],
  "rejected_trends": [
    {
      "trend": "",
      "reason": "",
      "risk_or_mismatch": "",
      "verification_status": ""
    }
  ],
  "risk_review": [
    {
      "topic": "",
      "risk_level": "low | medium | high",
      "triggered_rules": [],
      "risky_phrases": [],
      "safer_rewrites": [],
      "final_notes": "",
      "human_review_required": true
    }
  ],
  "human_review_required": {
    "required": true,
    "items": [
      "真实经历",
      "真实图片/视频",
      "产品真实体验",
      "最终事实核查",
      "最终合规判断",
      "发布决策"
    ],
    "notes": ""
  }
}
```

## 小示例

```text
{
  "account_profile": {
    "niche": "职场",
    "sub_niche": "AI 工具效率",
    "positioning": "帮助职场人用 AI 优化办公流程",
    "target_audience": "25-35 岁职场人",
    "pain_points": ["汇报没重点", "重复工作多", "不会写提示词"],
    "content_style": "直接、实用、轻口语",
    "account_stage": "growth",
    "monetization_goal": "模板售卖、课程",
    "forbidden_topics": ["不上传隐私数据", "不夸大 AI 能力"],
    "available_materials": ["屏幕录制", "模板截图"],
    "profile_confidence": "high",
    "confidence_notes": "用户提供了完整轻量账号画像。"
  },
  "hotspot_summary": {
    "mode": "user_provided_hotspots",
    "query_or_generation_time": "2026-06-17",
    "sources": [
      {
        "name": "用户提供",
        "url_or_path": "年中绩效复盘",
        "source_type": "user_provided",
        "retrieved_at": "2026-06-17",
        "verification_status": "用户提供，待核实",
        "notes": "未核实平台热度或排名。"
      }
    ],
    "core_trends": ["年中复盘", "绩效沟通", "AI 提效"],
    "opportunities_for_account": ["用 AI 模板帮助职场人整理绩效材料"],
    "unverified_information": ["热点热度和平台排名待核实"]
  }
}
```

