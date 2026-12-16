---
name: creative-repo-router
description: 创作仓库自动路由总技能。用户发参考视频/链接/图片/文案需求或口头想法时，自动拆解并调用仓库资源（姿势库/提示词库/模型图库/视频创作/设计素材）完成制作与质检。
---

# Creative Repo Router 创作自动路由

资源总索引：用户私有仓库 super-ops-skills 的 REPOS-INDEX.md；本地技能库与之对应。

## 输入路由表
| 输入 | 先拆解 | 调用顺序 |
|---|---|---|
| 参考视频/链接 | 逐帧/分镜：动作姿势、运镜、节奏卡点、文案结构、配色字体、BGM | poses-actions 找动作白模/深度 → video-creation 取分镜/运镜方法 → prompts 取视频提示词模板 → 生成/剪辑 → 字幕链 → video-qc-selfbuild 质检 |
| 参考图片 | 主体、姿势、服装、构图、光线、配色、字体 | models-portraits/pose-gallery 找人物姿势参考 → prompts/nano-banana 取图像提示词 → design-assets 取图标字体 → 生成 → 一致性/比例质检 |
| 文案需求 | 目标人群、钩子、结构、平台调性 | copywriting 模板 → 品牌语气校准 → 多版本标题/正文 → 合规与去 AI 味检查 |
| 口头想法 | 目标、受众、形式、时长、预算 | 先定形式（视频/图文/海报）再走对应行；缺关键信息只问一句 |
| 设计页面/海报 | 版式、配色、字体、图标 | design-taste + awesome-design-md 样本 → lucide/iconoir 图标 → impeccable 复查 AI 味 |

## 硬规则
- 复刻先保留原片可用部分；指定真人用已有脸图+全身图绑定，先核同框与双输入，缺口如实停，不默认白模/提示词模拟（视频路由门）。
- 姿势库只借动作结构，成品用自有角色重做；图库图片个人学习存档，商业成品不用原图。
- 提示词模板必须改主体/场景/品牌，不整段照抄他人作品文案。
- 生成后质检门：比例/一致性/接缝漂移/字幕/音频/文件规格，缺陷先说再交。
- 不登录账号、不花钱、不对外发布，除非用户当次明确批准。

## 衔接技能
ai-pose-gallery-reference（姿势检索）、video-qc-selfbuild（质检）、design-taste/impeccable（审美复查）、hallmark（反 AI 味）、motion/react-three-fiber（动效）、chrome-devtools-mcp（页面调试，未配置运行）、字幕/剪辑链、character-anchor/consistency/continuity（人物一致性）。

## 实测记录
- 2026-12-17 路由演练（纸面样本）：输入「参考双人舞视频复刻」→ 拆解动作/卡点 → pose-gallery 双人分类检索 → 白模预演核动作 → 定妆绑定 → 分段生成 → 接缝质检。结论：路由表可执行；真实生成未跑（需用户素材与生成批准）。
