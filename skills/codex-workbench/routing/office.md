# 办公、数据与协作

- Word、Excel、PPT、PDF 优先使用 `documents:documents`、`spreadsheets:Spreadsheets`、`presentations:Presentations`、`pdf:pdf`。针对已打开工作簿的操作使用 `spreadsheets:excel-live-control`。新建可复用 artifact 模板时用 `template-creator:template-creator`。网页演示按需求用 `html-deck`，明确 HTML 转 Word 或合同待填格式走 `html-to-doc`、`[编号略]`。
- 手册和技术说明用 `doc-writing-guide`，需要共创诸如 PRD、规格或读者视角复核时用 `doc-coauthoring`。交付前打开目标格式核对内容、图表、结构和渲染。
- 飞书优先云端，按对象使用 Lark 技能。文档 `lark-doc`、文件 `lark-drive`、知识库 `lark-wiki`、多维表 `lark-base`、电子表 `lark-sheets`。跨对象用 `lark-unified`，鉴权约定用 `lark-shared`。看板迁移或图片批量回读分别用 `[编号略]`、`feishu-photo-note-batch`。没有当次明确授权时，飞书正文和附件留在云端。
- 明确 Notion 或 Pages 时用对应插件和授权连接。企业微信用 `wecom-unified`。个人微信遵守当次操作授权，按需读 `wechat-ops`。腾讯文档个人版和企业版分别使用 `tencent-docs`、`tencent-saas-docs`。
- 短分析与普通图表直接做。涉及真实账单、平台、门店和指标差异，用 `metric-reconciliation` 核定粒度、状态和缺失，数据插件只在现有数据面或专用能力有用时调用。中国企业财务专业判断按需读 `[编号略]`。
