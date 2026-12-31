# 结构图与出版图（super-documents references）

> 深度融合分片10（2026-12-30）：逐个亲读源技能全部SKILL.md后提炼原子，去重合并而成；不整段复制原文。推广/付费订阅/外部API/凭据段已剔除只登记；脚本未审未运行，使用前须单独审查。缺数不填零、口径先于结论。

## 统一方法（融合后）
1. 一份结构源多交付：节点连线结构化，数组序即阅读序，角色按含义选；只画真有的，推测节点标assumed虚线问号并逐个告知。
2. 架构图绑定核验过的源码行号；改图给改前/改动/改后对照；出版轨道按版面试画风并回执记录。
3. 工具分工：figure-studio出交互HTML/出版图/可编辑PPTX-drawio-Excalidraw；drawio原生可编辑文件与导出不变量；Excalidraw手绘JSON箭头绑定与z序；Mermaid文本图型选型；JSON Canvas节点边组。
4. 校验：本地validate查元素必填/绑定/字号≥14px，分享上传属外发须用户自行或确认，不自动上传。
5. pretty-mermaid主题渲染依赖自动npm install，禁止触发；只登记主题与命令面。

## 能力原子索引（源技能→原子）

| 源技能 | 独有能力原子 | 合并说明 |
|---|---|---|
| `figure-studio` | 一份结构出交互HTML/出版SVG-PDF-PNG/可编辑PPTX-drawio-Excalidraw，源码行号绑定，assumed标记 | 核心候选，脚本89未审 |
| `drawio-skill` | drawio可编辑图：架构/UML/ERD/时序/BPMN/泳道，代码IaC-SQL-API转换，导出不变量 | 脚本46未审 |
| `excalidraw` | 手绘Excalidraw JSON、箭头绑定、z序、尺寸配色、本地校验 | 与excalidraw-diagram(3d域)合并语义 |
| `diagrammer` | JSON规格渲蓝图风SVG（请求流/架构/状态机/管线） | 薄件与figure-studio合并 |
| `mermaid-diagram-specialist` | Mermaid流程/时序/ERD/C4/状态图选型与样式模式 | 与pretty-mermaid合并 |
| `pretty-mermaid` | Mermaid主题库与SVG/PNG/终端渲染、批量渲染命令面 | 淘汰入口，自动装依赖禁止触发，脚本7未审 |
| `json-canvas` | JSON Canvas节点/边/组、文本文件链接组节点、ID与布局校验 | Obsidian画布格式保留 |

## 使用纪律

- 先按本库方法做，再按需回源技能目录查细节；源目录不删不移。
- 未装依赖/未接入工具/未核模型名一律明说，不自装、不登录、不付费、不外发数据。
- 脚本仅登记未审：运行前审代码、确认输入输出与副作用，自动装依赖/联网/外发脚本禁止默认触发。
