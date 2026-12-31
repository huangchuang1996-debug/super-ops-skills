---
name: super-3d
description: 3D 动画影视：3D 场景与资产、2D 角色骨骼动画、动画原理调校、AI 影视多镜头制作、VFX 合成质检。用户要建 3D 场景/模型、做角色动画、动画手感不对要调、规划多镜头 AI 影片、合成镜头要整合时用。不管单张作图海报（那是 super-image-dish/super-image-poster），不管短视频剪辑字幕后期（那是 super-video-assemble），不管图生视频单镜头提示词（那是 super-video-gen），不管门店脚本分镜文案（那是 super-script）。
---
# 3D 动画影视 建3D场景 做模型 角色动画 动画手感不对 Blender Manim Three Blender MCP 边看边改模型 manimgl原版 2D动画工具选型 OpenToonz Pencil2D Synfig Friction Natron Storyboarder OpenShot three.quarks粒子 Rapier物理 AnatomyReveal爆炸图 产品拆解动画 2D七件许可证钉死 Storyboarder专有EULA SynfigGPL3 OpenShot无头CLI

管「三维与动画的制作质量」：场景资产、骨骼动画、运动原理、影视化多镜头、合成整合。先定规格与门禁，再逐段产出并质检。

## 子模块路由表

| 子模块 | 触发信号 | 交付 |
|---|---|---|
| 3D 场景/讲解模型 | 建 3D 场景、交互模型、空间讲解 | 场景构建+构图与几何核查，小改动局部处理 |
| 参考图建资产 | 概念图/照片/三视图建游戏级资产 | 分阶段资产：体块→形体→拓扑→UV 材质→绑定→导出往返验证 |
| 2D 角色骨骼动画 | 分层角色 rig、姿势库、口型、循环动作 | rig 契约、层级控制、姿势/表情库、确定性时间线交付 |
| 动画手感调校 | 僵硬/飘/廉价、缓动曲线、过冲回弹 | 诊断结论+参数调整理由，运动分层处理 |
| AI 影视多镜头 | 多集剧/短片/预告/广告片整体制作 | 资产圣经、镜头规格、连续性管理、QC 闭环 |
| 3D 预演导演 | 分镜预演、机位与场景板 | 预演引擎产出：机位、场景板、角色转面一致性 |
| VFX 合成 | 抠像、跟踪、光色整合、干净底板 | 合成方案+整合质检：光影/颗粒/接触/景深逐项 |

## 核心步骤

1. 先锁规格契约：画幅、时长、帧率、交付格式、资产清单与命名 ID 先定；多镜头先建资产圣经保一致性，不边做边改设定。
2. 分阶段过门：资产按体块→形体→拓扑→UV/材质→绑定→动画→导出逐段验收，每段有渲染证据与参照对照，不过门不进下一段。
3. 骨骼按运动职责拆层：枢轴与约束先规划，刚性/替换/变形部件分类；姿势库作表演词汇，动画演表演不演控制器。
4. 手感先定三支柱再调数：时机、间距、缓动分层诊断（主运动/次级/细节），改参数给理由不堆感觉词。
5. 合成求同机拍摄感：底板与参照先备，alpha/抠像/跟踪、光色、颗粒锐度、阴影接触、景深氛围逐项整合；AI 元素接入同等质检。
6. 连续性与 QC 闭环：镜头间角色/场景/光线连续性清单逐项核；成本与风险前置，付费生成先估后报。
7. 交付可复现：工程文件、资产、规格、版本与交接说明齐全；权利与来源登记，AI 生成标识按规则。

## 积木来源

- 现有技能（亲读 SKILL.md 后重写，未整段复制）：`3dviz-pro-max`（136 行，3D 场景构建路由与小改动纪律）→ 场景子模块；`blender-image-to-3d`（336 行，参考图建资产十阶段门禁与渲染证据）→ 步骤 2；`2d-character-rig-animation`（387 行，rig 契约/姿势库/确定性交付）→ 步骤 3；`animation-principles`（117 行，三支柱与三层运动诊断）→ 步骤 4；`universal-ai-filmmaker`（431 行，多镜头管线/镜头规格/连续性/QC）与 `director-3d-for-agent`（47 行，多集制作路由与 Three.js/Blender 预演登记）→ 影视与预演子模块；`vfx-compositing`（433 行，合成整合与 QA）→ 步骤 5。
- GitHub 项目（据 v2 方案登记）：MoGe/sam-3d 淘汰（无直接产出/硬件门槛），不引进；AE MCP 只作参考（付费桌面、克隆地址过期），不接入。不引外部框架本体；禁商用只登记。
- 自建：规格契约与阶段门禁的统一验收格式、成本前置估算口径。

## 验收标准

- 每阶段有渲染证据与参照对照记录；导出资产往返验证通过。
- 动画循环/接触/口型逐项核；手感调整有诊断与参数理由。
- 多镜头连续性清单全核；合成整合七项（光色/运动/几何/镜头/材质接触/氛围/瑕疵）过检。
- 交付含工程与规格说明、权利来源登记；未验项明说。

## 禁区与报批闸

- 付费模型/渲染/桌面软件购买与订阅、对外发布成片、删除工程资产：须机主确认。
- 不冒充真人、不盗用他人角色/素材；素材权利不清先登记待确认，不直接商用发布。
- AI 生成内容按平台规则标识；合成不得用于误导性呈现。
- 硬件门槛或付费墙挡住时明说并给替代路径，不硬凑低质产出冒充完成。

## references 库路由（深度融合分片10，2026-12-30）

本入口已融合 53 个源技能（亲读全部 SKILL.md 含子技能），原子去重后写入 references/，按触发信号选读一文件，不全量加载：

| references文件 | 何时读 | 覆盖源技能数 |
|---|---|---|
| `references/01-asset-model-rig.md` | 资产建模雕刻绑定 | 12 |
| `references/02-animation-motion.md` | 动画原理运动图解 | 11 |
| `references/03-film-director-vfx.md` | 影视导演预演VFX | 10 |
| `references/04-code-render-styles.md` | 代码渲染风格游戏 | 14 |
| `references/05-blender-threejs-tools.md` | Blender/Three工具工程 | 6 |

- 账本：`fusion-parts/10-data-doc.tsv`（208行逐技能登记：读了哪些文件/原子/去向/脚本未审标注）。
- 纪律：缺数不填零；推广凭据剔除；禁商用只登记；脚本未审不默认运行；不删移源技能。
| `references/06-3D渲染图单张.md` | 单张3D渲染图材质光相机提示词与检查（第二轮） | — |

## 纯代码视频10件第二轮深度融合 references（2026-12-31，融合透）
| `references/07-blender深度库.md` | Blender无头渲染/Eevee-Cycles/Geometry Nodes/bpy/六店3D配方 | 6旧技能原子全并入 |
| `references/08-manim深度库.md` | Manim场景动画类/ValueTracker/0.22迁移/价格科普动画配方 | 2旧技能原子全并入 |
| `references/09-threejs深度库.md` | Three.js r188迁移/GLB规范/确定性逐帧/R3F关系 | 5旧技能原子全并入 |
| `references/99-20261231上游缺口核查.md` | Blender MCP十四工具/safe mode安全红线/ManimGL与ManimCE分界（2026-12-31上游核查） | — |

## 深挖融合D+E references（2026-12-31）
- `references/10-2D动画工具链与3D特效选型.md`：D组7件2D工具选型登记（Storyboarder许可证不明只登记风险、GPL件只登记用途边界、OpenToonz摄影表机制）+three.quarks粒子/Rapier物理/Anatomy Reveal爆炸图机制（本体未装）。

## 融合透第二轮 references（2026-12-31账本G3/G4）
- `references/11-2D动画七件逐件执行与许可证.md`：七件流程/CLI参数/许可证钉死（Storyboarder专有EULA不进生产链）。
- `references/12-quarks-rapier-anatomy子文件增量.md`：quarks MIT/Rapier双许可/Anatomy MIT。
