# NOTICE — review-reputation

- 上游：anthropics/knowledge-work-plugins `small-business/skills/review-reputation`，Apache-2.0（LICENSE 随附，实读）。
- 安装日期：2026-12-11（GH9 口碑/评价波次）。纯 Markdown，无脚本。
- **无 API 化改造口径**：上游 `reference/sources.md` 把 CRM/支付/Shopify 连接器写为 required backbone，本库禁用该前提——只用用户粘贴/导出的评价与订单文本，不接 Shopify/CRM/支付 API，不代登后台，不自动发布回复。
- 上游 `../../shared/voice-profile.md` 等 shared 引用未复制（连接器形状文件与无 API 纪律冲突）；门店语气改用库内 `store-voice-profile`。
- 与库内分工：`review-reputation-card` 出周卡打标、`reputation-ops-playbook` 定动作纪律、`review-manager`/`restaurant-respond`/`review-response` 写逐条回复；本件增量是主题归纳（verbatim 引文）+ 沉默客户/流失信号 + win-back 草稿。
- 纪律：外部阈值/时限/效果数字禁用，不作五店参数；回复率不进考核（文献冲突，见学术交叉验证）；门店数据只作参考，空字段=未知；回复草稿须人工审核后由门店发布。
