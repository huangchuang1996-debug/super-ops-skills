# Word/Excel/PDF 文件生产与校验（super-documents references）

> 深度融合分片10（2026-12-30）：逐个亲读源技能全部SKILL.md后提炼原子，去重合并而成；不整段复制原文。推广/付费订阅/外部API/凭据段已剔除只登记；脚本未审未运行，使用前须单独审查。缺数不填零、口径先于结论。

## 统一方法（融合后）
1. 先定交付形态与读者、是否可编辑、打印或屏读；周报不用PPT。原文件不覆盖，另存新版，清洗改动留痕。
2. Excel：公式优先手填值，含公式交付前重算并回读关键格；新公式自带number_format；openpyxl陷阱（样式/合并/日期序列）逐项避；财务模型标假设来源，中文表¥/万元与授权字体。
3. 脏表体检：类型混杂/重复/空值/口径不一先查，定口径再算指标，对账查两数为何对不上；结论判定转super-data，缺数留空。
4. Word：样式阶梯统一，编辑解包XML原地改不重排，批注与修订作者标记，交付转PDF逐页看溢出乱码；依赖未装不自装，先核项目依赖。
5. PDF：先inspect类型（文本/扫描/表单），库选型分提取/合并拆分/水印/表单/加密/OCR；长PDF分段；交付查页数与可提取性。iOS生成PDF poppler可能静默丢字，不凭此判损坏，换提取器验证。
6. PDF转Excel三表：Data/Exceptions（读不准逐值登记）/Reconciliation（行和对印刷总计），不确定值不猜。

## 能力原子索引（源技能→原子）

| 源技能 | 独有能力原子 | 合并说明 |
|---|---|---|
| `docx` | docx创建/编辑/批注、解包XML原地编辑、修订作者核查、渲染验收 | 核心，脚本19未审 |
| `xlsx` | 公式重算回读、公式选型经得起校验、openpyxl陷阱、财务模型 | 核心，脚本12未审 |
| `huashu-excel` | 脏表体检→清洗→定口径→算指标→对账→报告，图验与独立拆台、七红线 | 核心，脚本9未审；幻灯片交接不采 |
| `pdf` | PDF库选型图、inspect先行、提取合并水印表单加密OCR、长文分段与验证 | 核心 |
| `pdf-processing-pro` | 按PDF类型路由：文本/表格/表单提取、Tesseract OCR、批量校验 | 薄件与pdf合并 |
| `pdf-to-excel-with-checks` | PDF表转Excel三表Data/Exceptions/Reconciliation | 独有对账结构，脚本2未审 |
| `ios_pdf_reading` | iOS PDF poppler静默丢字，换PyMuPDF提取渲染验证 | PyMuPDF未装登记不自装 |
| `html-to-pdf` | HTML/CSS定版式转PDF、固定页尺寸、逐页图QA | Playwright未装登记，脚本未审 |
| `document-translator` | 保版式表格格式的文档翻译流程与陷阱 | 与docx/pdf合并 |
| `ocr-pro` | OCR引擎选型、预处理、准确率样本测中文金额日期错误率 | 批量OCR先选本地/授权云 |
| `market-report-pdf` | JSON数据结构→脚本生成PDF营销报告与验证 | 与market-report合并，脚本未审 |
| `restaurant-report-pdf` | 扫描RESTAURANT-*.md→JSON→ReportLab PDF与文件校验 | 淘汰入口，demo分数权重不冒充本店 |
| `restaurant-health-report` | 7页餐厅体检PDF：公开源评级竞对、卡费按真实客单、data.json两遍写 | 淘汰入口，推广MCP剔除，脚本未审 |
| `qianchuan-live-weekly-report` | 千川直播周报：完整度→取数模式→交付目标、本地Excel底座先验收、飞书回读不静默回退、缺失留空 | 淘汰入口，原子并入；取数登录不执行 |

## 使用纪律

- 先按本库方法做，再按需回源技能目录查细节；源目录不删不移。
- 未装依赖/未接入工具/未核模型名一律明说，不自装、不登录、不付费、不外发数据。
- 脚本仅登记未审：运行前审代码、确认输入输出与副作用，自动装依赖/联网/外发脚本禁止默认触发。
