---
name: diagram-design
description: 为需要独立交付或放进客户简报的活动流程、客户旅程、时序、跨团队泳道和系统关系制作可编辑的本地图表。按现有品牌选合适图式，交自包含 HTML 或任务指定的 SVG。普通照片、统计图和小型聊天内示意图另按其实际任务处理。
license: MIT
---

# 可编辑流程与结构图

来源 [Cathryn Lavery 的 diagram-design](https://github.com/cathrynlavery/diagram-design/tree/795eec47fd376e5dda0b9e056a49520060cd2f13/skills/diagram-design)。本机版保留可编辑图式和非交互示例，按当前任务直接选择视觉语言。

先确认用户要读懂哪个关系：因果与判断用流程图，跨角色交接用泳道，时间和节点用时间线，决策障碍用客户旅程，层间依赖用结构图。名称和箭头取自已确认的业务事实；推断关系需标注。复杂图把不同的问题拆开，不用更小的字挤进一张图。

| 目标 | 参考样式 |
| --- | --- |
| 顺序与条件 | [流程图](assets/example-flowchart.html) 或 [流程分段](assets/example-process.html) |
| 角色责任与交接 | [泳道图](assets/example-swimlane.html) |
| 服务路径与决策 | [客户旅程](assets/example-journey.html) |
| 路线图与业务节点 | [时间线](assets/example-timeline.html) |
| 架构与依赖 | [结构图](assets/example-architecture.html) |

已有格式或品牌用现有字体、配色和尺寸。无既定风格时直接选清晰易读的系统字体，不建立全局风格档案。中文预留足够空间，关键节点和流向也要能靠文字、形状和线型辨认，别单靠颜色。

浏览器中打开独立 HTML 可以查看，源代码可以编辑。如果交付要求通过界面拖动节点、修改连线或保留原有画板图层，优先使用当前可用且获授权的原生可编辑画板或用户指定格式。核对实际编辑能力，并打开目标文件或画板验证；不能用静态预览冒充原生可编辑对象。交 HTML 或 SVG 时使用离线资源、可读文字与描述，SVG 带有效的 viewBox。只有需要特定文件格式时才做对应导出，文件保存在本次工作区。交付前核对箭头方向、标签、交接条件、裁切和可读性，检查文件结构与真实输出。同一对象的前后图只突出实际变化。
