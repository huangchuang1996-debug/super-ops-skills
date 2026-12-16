# 制作台与执行器适配

本文件是 2026-12-07 的能力研究与会话验证记录，不是长期不变的工具清单。执行时重新发现可调用工具、登录账号、实际输入 schema、模型及套餐权益。网页产品支持某功能，不代表当前 ChatGPT 已连接该功能。官方普通登录/OAuth 可以符合用户偏好；应用会员/积分仍可能收费。

## 当前会话证据与生产边界

| 能力 | 已有证据 | 路由边界 |
|---|---|---|
| 原生图片生成/编辑 | 宿主提供 imagegen | 新建或修改图片遵循该工具指令；不虚构 seed、深度、遮罩、图层接口 |
| Blender 与 FFmpeg | 本会话实际执行了 4 镜头、8 秒白模工程与编码解码 | CPU 小场景预演可用；不证明本地生成模型/GPU已部署 |
| 小鲸 LTX 视频连接 | 工具已暴露；只读查询并取回已有 `reference` 示例的元信息 | 历史示例不是本次新生成；输入为单张 JPEG/PNG base64、prompt、orientation、枚举 frames、seed；无尾帧、depth、pose、参考视频或相机轨迹参数 |
| CapCut 创作工具 | 当前提供的官方技能与工具 schema | 生成要求受支持的桌面 Work/Codex 宿主；当前宿主资格、账户额度未测试。必须按实际技能/参数卡/计费流程使用 |
| Remotion 技能 | 本会话技能目录已有 | 依项目核实 Node、包、实际素材和 renderer；技能安装不是渲染成功 |

### 小鲸 LTX 的特殊交接

真实项目必须提供项目本身的首帧；不可因省略 `image_base64` 而让服务使用示例图。仅枚举的 frames 可用，不把帧数当秒数。历史示例报告为 33 帧、24 fps、约 1.375 秒，1080×1920；这些是样本数据，未来任务仍需读取实际时长/fps。不能承诺该连接可直接输出 5–10 秒镜头。真实任务保存 job_id 与提交参数，超时查询原任务，不另起任务冒充重试。取回的临时签名下载地址不写入长期清单。

如镜头必须遵守白模运动，应转向真正支持动态参考或控制视频的已连接路线。不得把单张首帧输入描述为“已接入白模控制”。

## 无手填第三方 Key 的现成制作路线

| 制作台 | 适合的交接 | 免 Key 入口 | 仍需核实 |
|---|---|---|---|
| 即梦短剧工作室 | 剧本、角色/场景、分镜、3D导演台、预演、视频与多轨编辑 | 普通网页登录 | CLI 已有官方入口，但本次未一手核到完整登录细节；账号开放与会员权益需运行时确认 |
| FLORA | 剧本/shot list、参考节点、分镜、animatic、视频、Technique | 官方 OAuth MCP / ChatGPT 插件 | 当前未连接；使用工作区应用额度；所选模型输入逐项发现 |
| Figma Weave | 参考与媒体节点、工作流连线、生成、合成后处理 | 官方 Figma MCP，绑定 Weave 账号 | 当前未连接；Weave credits；MCP 当前只支持系统模型 |
| Krea | 视觉探索、参考、图像/视频、增强 | 官方 Krea OAuth MCP / ChatGPT 插件 | 原生 Node Agent 与外部 MCP 图编辑范围不能混同；本次未证明外部 MCP 完整改 Nodes 图 |
| Higgsfield | Soul/角色、Popcorn 分镜、电影镜头、动作参考与资产 | 官方 OAuth MCP / ChatGPT 插件 | 自动化扣套餐 credits，网页 Unlimited 不适用；ChatGPT 插件不含音频生成；不等于完整操纵 Cinema Studio 时间线 |
| 可灵 Kling | Elements、镜头、动作控制、逐镜生成与回收 | 官方浏览器 OAuth MCP/CLI | 对应中国/国际账号入口；个人付费积分，团队/赠送/错峰免费权益不适用 |
| LTX Studio | 剧本拆镜、Elements、Storyboard、Retake、时间线 | 网页账号 | 未核官方外部 Agent 操作链；Studio、Desktop、本地模型不能混为一个产品 |
| Katalist | 脚本、角色/场景卡、frame cards、镜头和时间线 | 网页账号 | Story Canvas 部分入口仍为 early access，需账号确认 |
| Runway | 应用内 Agent、分镜参考、镜头、Final Cut | 网页账号 | 原生 Agent 与外部插件工具范围不同；本次未验证当前外部连接 |
| Google Flow | 素材参考、首尾帧、镜头编辑/延长 | 网页账号 | 地区/套餐及模型菜单变化；未核完整白模主台 |
| Vidu | My References 与多参考视频 | 网页账号 | 其 MCP 手填 Vidu Token 路线不采用 |

推荐先选择一个制作主台，避免在多个账号中复制同一资产和状态。中文剧情/短剧优先考察即梦；需要 Agent 创建/执行画布时优先考察 FLORA；模板化节点与合成可考察 Figma Weave；Higgsfield/可灵可作镜头执行器。以上是基于文档的选择建议，实际接入后用真实可用能力重选。

## 白模到成片：两种不同控制强度

**网页动态参考路线：**白模可在即梦导演台或 Blender 完成；导出单镜头动态参考，同时准备角色/场景外观图，按当前节点支持的输入引用。动态参考不是数值相机轨迹的硬约束，仍需检查身份、动作、遮挡和切点。即梦导演台可调几何/人物姿势、相机/FOV、关键帧并回传画布；它与智能预演生成关联关键分镜是两个环节。

**本地控制视频路线：**Blender → RGB预演与适用的 depth/pose/edge/mask → 归一化、尺寸/帧率/长度适配 → 本地 VACE / Wan Fun Control 等明确支持的模型 → 实际审片 → 时间线。只用不依赖 Partner API 节点的本地模型路线；模型权重获取、许可、依赖和计算资源逐项确认，本会话未部署这些生成器。VACE 有控制视频和参考图的官方示例；Normal 并非其通用控制入口。Fun Camera 的预设运动能力也不能当作任意 Blender 相机矩阵导入能力。

无论哪条路线，都先审核低成本预演，再确定身份/风格关键帧，再做一个代表性镜头。白模解决空间与调度，关键帧解决外观，模型适配解决控制输入，剪辑解决节奏；错误回到对应阶段。

## 按用户要求排除的执行路线

- FLORA 的 headless API-key 模式、Krea Skills/CLI 的 `KREA_API_TOKEN`、独立 Weave API Token；保留各自官方 OAuth 路线。
- Vidu MCP 的手填 Vidu Token、Vidu 独立 API Key 与 API credits；网页普通账号路线可单独保留。
- Blender MCP Premium 的手填 license key 托管生成；纯本地 Blender 操作不因此被排除。
- ViMax/MovieAgent/VideoClaw 等仓库中必须接模型 API Key 的默认生成分支；其方法可研究，不能声称免 Key执行。
- 任一来源只说“无需开发”“免费安装”，却未证明核心生成/采集免 Key 的路线。

## 专项技能的选择方式

Film Production Skills 的阶段依赖、Cinematic Production Director 的制作圣经、Create Storyboard 的镜间交接、漫剧老李的调度分工、Drama Skills 的状态管理都可作方法参考。保留本总控的用户偏好和共享契约；不要整包导入强制逐步确认、固定审美配额或过期模型参数。规划技能交付提示词时，状态仍是待执行；只有真实媒体生成并验收后才升级阶段。

后期使用已有媒体时，可选择 StoryToolkitAI 的本地转录/纸面剪辑、OpenFilm 的可编辑时间线、OpenMontage 的明确无 Key 子管线，或已提供的 Remotion/CapCut。逐项目检查依赖，不宣称这些项目的所有分支都免 Key。

## 一手资料（执行时复核）

- [即梦产品手册](https://jimeng.jianying.com/tutorials/drama-studio/product-manual)、[3D导演台](https://jimeng.jianying.com/tutorials/drama-studio/director)、[智能预演](https://jimeng.jianying.com/tutorials/drama-studio/preview)、[CLI官方入口](https://jimeng.jianying.com/ai-tool/install?from_page=banner)
- [FLORA MCP](https://flora.ai/mcp)、[认证](https://docs.flora.ai/mcp/authentication)、[Skills](https://flora.ai/mcp/skills)、[分镜与预演](https://flora.ai/guides/can-ai-generate-storyboards-and-animatics)
- [Figma Weave MCP](https://help.weavy.ai/en/articles/16202764-running-weave-tools-and-models-from-external-agents-mcp)
- [Krea MCP](https://www.krea.ai/mcp)、[Krea Skills](https://www.krea.ai/skills)
- [Higgsfield MCP](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-higgsfield-mcp)、[接入说明](https://higgsfield.ai/creator-hub/help-center/integrations/how-do-i-connect-higgsfield-to-ai-agent)
- [Kling MCP](https://kling.ai/app/mcp/guide)、[官方CLI](https://www.npmjs.com/package/@klingai/cli-global)
- [LTX Studio教程](https://ltx.io/blog/ltx-studio-tutorial)、[Katalist Story Canvas](https://help.katalist.ai/en/articles/16298583-how-to-build-your-storyboard-and-videos-in-story-canvas)
- [Runway Agent](https://help.runwayml.com/hc/en-us/articles/51601639579667-Creating-with-Runway-Agent)、[Flow](https://support.google.com/flow/answer/16353334?co=GENIE.Platform%3DDesktop&hl=en)、[Vidu MCP](https://www.vidu.com/mcp)
- [VACE作者指南](https://github.com/ali-vilab/VACE/blob/main/UserGuide.md)、[ComfyUI VACE](https://docs.comfy.org/tutorials/video/wan/vace)、[Fun Control](https://docs.comfy.org/tutorials/video/wan/wan2-2-fun-control)、[Fun Camera](https://docs.comfy.org/tutorials/video/wan/wan2-2-fun-camera)
- [Blender MCP](https://github.com/ahujasid/mcp-for-blender)、[Premium激活方式](https://www.mcp-for-blender.com/premium)
- [Film Production Skills](https://github.com/zhangzhangco/film-production-skills)、[Create Storyboard](https://github.com/TateZhouSiu/create-storyboard-skill)、[Cinematic Production Director](https://github.com/spearsheep/cinematic-production-director)、[漫剧老李](https://github.com/lixiaoxiao9888-create/manju-laoli-skill)
