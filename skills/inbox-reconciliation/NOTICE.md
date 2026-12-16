# NOTICE — inbox-reconciliation

- 来源：piru1990/claude-code-helpdesk-skills 之 conciliar-mesa-ayuda（MIT License，Copyright (c) 2026 Allan Rosales）。本件为自写中文蒸馏版，只取其进线与工单对账方法（漏单补立、重复单识别、退信处理、三级分类、分派优先序、受理时限、汇总口径），未逐字复制原文。
- 已剔除的原仓面：Outlook 桌面版 MCP、Odoo Helpdesk MCP、Power Automate 流程、odoo-helpdesk 各 Python 脚本（含 conciliar_mesa_ayuda.py、recuperar_runs_fallidos.py、tickets_correo_pendientes.py、aplicar_clasificacion.py、cliente_correo_real.py）、mesa_ayuda_config.py 内全部公司专属配置（团队编号、人员姓名与编号、域名分组、假期表、分类编码）、Windows 本地路径、Claude in Chrome 浏览器操作面，一律未随装；本件不含任何脚本、不联网、不接任何平台 API。
- 方法蒸馏说明：原仓方法是某公司内部 IT 帮助台的 Odoo 落地做法；本件只保留可迁移的通用对账逻辑，全部公司专属数字（团队编号、人员、分类编码、时限天数、历史单量）均已剔除，时限与分类须按自家业务自定。
- 边界：只做对账与补立，不代发消息、不自动关单、不改客户联系方式；不读凭证、不保存顾客手机号与聊天原文；真实改价、退款、上下架、停投停播须另外批准；外部数字一律禁用。
- 许可：MIT，见 LICENSE。
