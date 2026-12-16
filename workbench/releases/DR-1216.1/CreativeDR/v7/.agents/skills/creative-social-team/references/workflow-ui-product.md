# UI、产品界面与交互原型

工作流ID：`ui-product`

需求研究→信息架构→线框→设计系统→高保真→交互实现→验收。

## 选择与真实能力

原生研究+现有Codex；按需官方Figma/Canva/Penpot/OpenPencil；本地浏览器验证。

先读 [共享契约](production-contracts.md)。执行时读取相关工具/技能的当前说明。

## 最终交付

用户任务、信息架构、关键流程、线框、设计规范、高保真原型/实现、交互与响应式验收。

## 阶段、交接与返工

### 1. research · 产品研究员

明确用户任务、内容、关键场景，研究真实参考流程。

输入：产品简报、用户资料。

交付：research/tasks.md、research/patterns.md。

进入下一阶段的检查：不把猜测当用户访谈；参考产品不是直接复制目标。

不通过时：补缺失任务或数据结构。

### 2. architecture · UX设计师

建立页面/状态/导航与关键任务流程。

输入：research/tasks.md。

交付：design/flows.json、design/information_architecture.md。

进入下一阶段的检查：覆盖成功、空、加载、错误和权限状态。

不通过时：先修流程，不靠装饰补交互缺口。

### 3. wireframe · 交互设计

生成低保真线框并走通关键任务。

输入：design/flows.json。

交付：design/wireframes/、reviews/usability.md。

进入下一阶段的检查：关键操作可找到、路径可完成、真实内容能容纳。

不通过时：返工信息层级或导航。

### 4. system · 视觉设计

锁定tokens、字体层级、间距、组件与动效原则。

输入：design/wireframes/、research/patterns.md。

交付：design/DESIGN.md、design/tokens.json。

进入下一阶段的检查：UI/UX规则与品牌兼容，避免多套审美指令冲突。

不通过时：改共享规范并标记影响组件。

### 5. build · UI/前端执行

制作可编辑画布或实现组件、交互和响应式。

输入：design/tokens.json、design/flows.json。

交付：design/editable/、app/。

进入下一阶段的检查：只承诺实际交付的画布/代码；需要图片资产时使用原生生成。

不通过时：修组件或状态，不整站重写。

### 6. qa · 独立设计+交互审查

在实际目标视口走流程，检查可读性、对比、键盘/焦点、溢出与状态。

输入：app/、design/editable/。

交付：reviews/visual_qa.md、reviews/interaction_qa.md。

进入下一阶段的检查：截图审美和实际交互测试分开；未运行的设备标未验证。

不通过时：定位页面/组件/视口修复。

### 7. handoff · 设计负责人

交付规范、可编辑稿/源码、资产和待实现项。

输入：reviews/、design/、app/。

交付：delivery_manifest.json。

进入下一阶段的检查：链接/文件真实可达，不宣称未部署网站已上线。

不通过时：补缺文件或修导出。

## 执行与结束

按实际任务填入项目文件，使用 `scripts/workflow_project.py init` 建立目录和计划；有真实资产后使用 `check` 验证结构与当前阶段依赖。脚本不代替创作或视觉审查。任务授权充分时直接推进，不把此阶段表变成反复确认问卷。

交付真实产物、可编辑源（任务要求且工具支持时）、实际检查与未完成依赖。研究报告、提示词包、静帧预演、AI生成镜头、最终成片各自标清，不能相互冒充。
