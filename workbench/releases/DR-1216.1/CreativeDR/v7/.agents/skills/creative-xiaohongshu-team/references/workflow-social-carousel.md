# 小红书图文与多页卡片

工作流ID：`social-carousel`

从平台研究、选题和分页结构到封面/内页、文案与发布后复盘。

## 选择与真实能力

无Key研究源+宿主写作+原生生图；精确卡片可选归藏/article2media/已有Canva等。

先读 [共享契约](production-contracts.md)。执行时读取相关工具/技能的当前说明。

## 最终交付

选题证据、标题/正文、分页脚本、封面/内页、发布包、指标回流表。

## 阶段、交接与返工

### 1. topic · 社媒研究+编辑

读取对标内容和评论，形成受众问题、内容角度与可验证假设。

输入：主题、授权来源。

交付：research/posts.csv、content/topic_brief.md。

进入下一阶段的检查：指标口径和缺失值明确，不用一条爆款概括平台规律。

不通过时：扩大相关样本或降低结论强度。

### 2. pages · 编辑+文案

冻结标题、封面承诺、每页一个重点、正文与收尾行动。

输入：content/topic_brief.md。

交付：content/pages.json、copy/caption.md。

进入下一阶段的检查：封面承诺在内页兑现；不编造亲测、价格或购买体验。

不通过时：改结构或精简文字。

### 3. design-system · 美术+版式

统一比例、字阶、留白、配色、页码和图文关系。

输入：content/pages.json。

交付：design/card_system.json、research/reference_board.md。

进入下一阶段的检查：模板适配内容；真实平台遮挡需核界面，不宣称通用固定安全区。

不通过时：调整模板而非逐页随机排版。

### 4. assets · 图像执行

根据各页需要生成/整理真实插图、产品图和视觉资产。

输入：content/pages.json、design/card_system.json。

交付：assets/asset_registry.json、renders/pages/。

进入下一阶段的检查：保持身份和风格；每图独立budget，不统一无限重抽。

不通过时：替换单页资产。

### 5. compose · 排版执行

完成封面和内页并导出顺序明确的图组。

输入：renders/pages/、copy/caption.md。

交付：exports/01_cover.png、exports/02_page.png、design/editable/。

进入下一阶段的检查：逐页检查正文、顺序、裁切和手机可读性。

不通过时：修改对应页或母版规则。

### 6. publish-pack · 运营+审稿

交付标题正文、图组、来源与发布建议；实际发布须有授权。

输入：exports/、copy/caption.md。

交付：delivery_manifest.json、metrics/template.csv。

进入下一阶段的检查：区分交付待发包与已发布记录；发布后记录内容ID。

不通过时：修包而不重复发帖。

### 7. review · 分析员

用同口径后续快照复盘标题、封面和内容假设。

输入：metrics/observations.csv。

交付：metrics/review.md。

进入下一阶段的检查：浏览/曝光/收藏分开；无因果实验不承诺改版带来增长。

不通过时：下一轮只选择主要变量试验。

## 执行与结束

按实际任务填入项目文件，使用 `scripts/workflow_project.py init` 建立目录和计划；有真实资产后使用 `check` 验证结构与当前阶段依赖。脚本不代替创作或视觉审查。任务授权充分时直接推进，不把此阶段表变成反复确认问卷。

交付真实产物、可编辑源（任务要求且工具支持时）、实际检查与未完成依赖。研究报告、提示词包、静帧预演、AI生成镜头、最终成片各自标清，不能相互冒充。

## V6.1 当前执行修正

阶段定义以 assets/workflows.json 为准：pages 为编辑/文案/视觉共同草案，assets 按当前页用途检查。compose 后新增 editorial-qc 阶段，真实逐页审稿生成 reviews/deck_qc.json；publish-pack 必须读取该记录并通过 editorial_gate。历史阶段说明不再允许略过这一步。共同合同：[visual-editorial-v61.md](visual-editorial-v61.md)。
