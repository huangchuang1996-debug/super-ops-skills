# 设计 MCP 与可编辑交付（r4-5 国外生态，2026-12-31）

来源：Figma/Canva 官方 MCP 二手交叉（2026-12-24 注册表快照转述、2026-10-23 厂商文档转述）；edie/ClipMatch Product Hunt 页（2026-12-18/07 发布页）。付费/账号只登记不接入；机制可借、服务不接。

## 1. Figma MCP（com.figma.mcp/mcp，托管 mcp.figma.com/mcp + 桌面 Dev Mode）
- 读：design context、变量定义、截图、元数据、Code Connect 映射、设计系统搜索、资产下载；写：use_figma 建改画布、html_to_figma、generate_figma_design、图表/图片/矢量生成。
- 额度账（登记）：Starter/View/Collab 读调用约20次/月，Dev 200/日、Full 5000-10000/日（二手，接入前现查）；生成类耗 AI credits。机制推论：设计 token 读一次缓存进 references/brand-tokens，后续生成走缓存不重复烧额度；额度将尽自动降级缓存版并明示。
- 客户端白名单：远程只接官方 MCP Catalog 内客户端，接入前先核客户端在不在册。

## 2. Canva MCP（com.canva.mcp/mcp，托管 mcp.canva.com/mcp，OAuth 逐用户）
- 46 工具/13 组（二手）：设计增删查、品牌模板、图片、**编辑事务**（start→perform→commit 三段）、评论、文件夹、资产、autofill、导入、短链、导出、resize。
- 可借机制：①交付可编辑多层设计而非扁平图（门店改价改日期不用重做）；②编辑事务三段=改动可预览可放弃，对应本队「先草稿后确认」；③brand kit/模板/autofill/resize 需 Pro（登记，付费报批）；④16 个细粒度 OAuth scope，按最小权限申请（只读设计不给删除）。
- 与六店对应：海报/团单图/价签若走 Canva，模板锁定品牌色字、变量位只填价格日期店名，导出前逐字核价；不接账号时只借模板变量位设计法。

## 3. 混合栈范式（技能管规矩、MCP 管执行）
- SKILL.md 存固定包装规矩（尺寸、安全区、字数上限、导出清单），MCP 只做读 token/建设计/导出；规矩随技能走、换工具不丢。对应本队：封面/海报质检规矩在超技能，生成工具可替换。
- 双源降级：MCP 不可用/额度尽→缓存 token+本地模板出图，交付注明降级。

## 4. Agentic 剪辑交付形态（edie，PH 2026-12-18）
- 描述式剪辑但落真实多轨时间线：每改动是可拖、可改样式、可撤销的正常编辑，不是一次性渲染黑盒；素材留本机、不生成新素材；Mac 端可被 Claude/Cursor 等 MCP 客户端驱动。
- 可借验收标准：AI 剪辑交付须可逐刀复核可撤销；只给成片不给工程=不合格交付（与 super-video-assemble 衔接，本文件只登记形态）。
- ClipMatch（PH）：相机卷素材按脚本逐行配镜头（script-line→shot matching）再导出竖屏。机制：先有脚本行、再配画面，缺镜头行明示缺口不拿无关素材凑——探店素材整理可借此配对表。
