# 小红书图文专家团｜执行编排 V6.1

涉及小红书封面时先执行[封面决策 V6.2](cover-decision-v62.md)，保持具体读者所得、真实参考范围、封面加标题与实际缩略图审查；内部接受、用户反馈和表现证据分别记录。


先执行[图文联合创作合同](visual-editorial-v61.md)。内容、文案和视觉共同决定每页如何表达，再进入生产；用户已锁原句保持。

## 成员与交接

| 专业模块 | 前置模块 | 主要输出 |
|---|---|---|
| [平台选题与读者问题](members/xhs-topic.md) | 简报 | research/topic_evidence.json；content/topic_brief.md |
| [分页叙事与信息架构](members/xhs-editorial.md) | xhs-topic | content/pages.json |
| [组图视觉系统与封面](members/xhs-visual-system.md) | xhs-editorial | design/card_system.json；design/pilot_pages.md |
| [标题正文与事实编辑](members/xhs-copy.md) | xhs-visual-system | copy/cards.json；copy/caption.md；copy/claims.json |
| [图片与素材编排](members/xhs-assets.md) | xhs-copy、xhs-visual-system | assets/asset_registry.json；renders/pages/；prompts/ |
| [逐页排版与导出](members/xhs-composition.md) | xhs-assets | design/editable/；exports/；exports/contact_sheet |
| [跨页审稿与待发包](members/xhs-review-delivery.md) | xhs-composition | reviews/deck_qc.json；delivery/publishing_pack/；delivery/measurement_plan.json；delivery_manifest.json；metrics/template.csv |

## 轻量模式

{
  "use_when": "已有文章或图片，制作一组清晰图文。",
  "active_members": [
    "xhs-topic",
    "xhs-editorial",
    "xhs-copy",
    "xhs-visual-system",
    "xhs-assets",
    "xhs-composition",
    "xhs-review-delivery"
  ],
  "behavior": "按自然信息任务决定页数；复用素材也重审用途，一位编辑可合并执行，不能跳过实际图文审稿。",
  "role_merges": {
    "xhs-editorial": [
      "xhs-topic",
      "xhs-copy"
    ],
    "xhs-composition": [
      "xhs-assets"
    ]
  },
  "invariant": "合并执行不等于漏掉必要产物和审查；可省略不适用的工具/文件，不能假造上游已经产出。"
}

## 完整模式

{
  "use_when": "从选题到系列内容、品牌营销、资料复杂或需要反馈实验。",
  "active_members": [
    "xhs-topic",
    "xhs-editorial",
    "xhs-copy",
    "xhs-visual-system",
    "xhs-assets",
    "xhs-composition",
    "xhs-review-delivery"
  ],
  "behavior": "证据与内容意图→编辑/视觉共同构思→冻结生产稿→封面与表达风险页先行→扩展→逐页图文终审。"
}

## 并行与顺序

{
  "max_simultaneous_workers": 3,
  "parallel_groups": [],
  "serial_constraints": [
    "选题→图文共同草案→视觉可行性→冻结生产稿→素材→排版→逐页审稿",
    "用户已锁原句全程保留",
    "先行页通过后，独立内页才有界并行；最终文件只有一位合稿者"
  ],
  "parallel_after_pilot": "规则与先行页通过后，无共享写文件的内页可有界并行；最终由一名合稿者合并。"
}

## 预算与停止条件

{
  "page_count_note": "按不同读者任务决定；不足则减页，不以页数证明完整。",
  "headline_text_candidates_max": 3,
  "cover_image_candidates_initial": 1,
  "pilot_pages": 2,
  "default_new_image_assets_max": 3,
  "new_assets_note": "已有照片、截图和文字卡可为0；先复用，资产更多时按简报重算。",
  "targeted_bad_page_repairs_max": 2,
  "review_policy": "首次终审后，所有修改须复查受影响页面；未达标明确阻断，不无限重抽。"
}

## 跨团交接

- social-intelligence：从选题开始或发布后复盘；输入 主题/受众/比较窗口或真实content_id与数据；返回 证据包、可测试假设与缺失字段。
- image-visual：图文共同构思、素材选择或原创画面需要视觉判断，含复用旧图；输入 同一pages.json中的主题/用途/准确文字/visual_role/expected_visual/relation_reason/must_not_imply；返回 实际资产ID与版本、按本页用途的审核及生成记录。
- copy-strategy：品牌叙事/长文逻辑需重构；输入 事实表与目标人群；返回 可分页的准确内容稿。

## 最终交付

实际看过每张最终图，填写 reviews/deck_qc.json，运行 `python scripts/editorial_gate.py check <project>`。技术、语义、事实和视觉分别裁决，记录待审时不能交付。修复后复查变化页；已有素材与无须修改的页面继续复用。
