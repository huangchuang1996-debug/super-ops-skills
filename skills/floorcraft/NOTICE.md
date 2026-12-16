# NOTICE — floorcraft（Nickalus12/floorcraft，MIT © 2026 Floorcraft contributors）

- 来源：GitHub 公开仓 Nickalus12/floorcraft（v0.7.0），LICENSE 副本随附；SKILL.md 与 catalog/references/scripts/examples/templates 均按上游原文安装，38 个文件 git blob SHA 已逐一校验一致。
- 用途：可见 UI（管理后台/产品屏/落地页/组件）的设计下限——先定方向块（Surface/Who/Job/Dials/Palette/Type/Layout/Decision/Signature/Source/Rejected），再按 9 条建造目标施工，最后用检测器 + 渲染审计 + 评审包三重验收。只做 UI 设计评审与制作指导，不改后端、不改文案事实。
- 与已装技能分工：design-review（通用设计评审方法）、design-md-format（DESIGN.md 令牌+散文格式）、visual-hierarchy（视觉层级）均不含机械检测器；本技能的增量是 FC- 规则检测器（detect.mjs，约 50 条机械 tell）+ 渲染审计（render-audit.mjs）+ 评审包（judge.mjs）+ DESIGN.md 豁免机制。

## 已剔除 / 未随装
- `scripts/twenty-first.mjs` 未装：其 21st.dev 组件检索须 API_21ST 密钥并联网，违反无 API/无账号规则。SKILL.md “21st” 一节按其自带回退执行：无密钥时用 shadcn 组件 + TanStack Table，并明说用了回退。references/twenty-first.md 文档保留，只作方法参考。
- `evals/`、`dashboard/`、`.claude-plugin/`、`.cursor/`、`.github/`、CHANGELOG 等仓库工程文件未装（开发/发布向，与技能调用无关）。

## 可选依赖（均未装，用到时再按需安装，不自动装）
- 渲染审计：`npm install --no-save playwright axe-core` + `npx playwright install chromium`；只对用户提供的本地 URL/文件跑 headless Chromium 审计，不对外发送数据。
- 结构引擎：`@ast-grep/napi` 未装时 detect.mjs 自动退回 regex 引擎，功能可用。
- `scripts/hook.mjs` 是 Claude Code PostToolUse hook；Muse 环境不以同样方式接 hook，日常直接用 `node scripts/detect.mjs`。

## 脚本审查结论（2026-12-12 0609 轮，父代理复核）
- 全树逐审：detect.mjs（617 行全读）、hook.mjs（103 行全读）、design-context.mjs（320 行全读）、judge.mjs（727 行全读）、forms.mjs（381 行全读）、tokens.mjs（193 行全读）、text.mjs（首 120 行 + 全文件风险 grep）、ast/index.mjs/shared.mjs（全读）；render-audit.mjs（1242 行：CLI 主流程全读，探针/映射函数以风险 grep 覆盖）；catalog 三个 .mjs 与 patterns.json 为规则数据表；全部脚本 node --check 通过。
- 结论：全部只读本地文件或写用户指定输出目录；唯一子进程是 detect.mjs `--changed` 时的只读 `git status` / `git rev-parse`；无网络调用、无凭据/密钥读取、无回传、无 eval/动态执行（render-audit.mjs 的动态 import 只加载本地已装的 playwright/axe-core）。冒烟实测：合成样例检出 FC-COLOR-01/FC-ICON-01（floor）与 FC-COPY-03/FC-RADIUS-01（reflex），exit 2 符合设计。

## 使用纪律
- 方向块里的 Dials 数值（Variance/Motion/Density 起始值）是上游约定，不是实测值，不得当作五店参数引用。
- FC- 规则是机械 tell 清单，不是审美定论；floor 级须修或在 DESIGN.md 豁免，reflex 级可豁免；最终视觉判断仍由人做。
- 外部数字一律禁用；五店门店数据只作参考，不盲从。
