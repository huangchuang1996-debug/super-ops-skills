# 内容与媒体

- 复杂视频先区分新镜头、参考复刻、剪原片和图形动效。按[专家团制作](../../media-ops-router/references/crew.md)接 V7，按需接 V8。看片优先已授权原生音画，抽帧和视频技术验收只补具体缺口。

- 多平台流程由 `media-ops-router` 按交付阶段分工。普通标题、轻改稿、表达建议直接做；明确要短视频稿、口播、剧情、改稿和脚本审查读取 `short-video-storytelling`。真实抖音对标拆解可用 `huashu-douyin-script`。
- 小红书走[小红书笔记路由](../../xiaohongshu-note-router/SKILL.md)，按目标和现有材料运行 `media-ops-router/scripts/route.py xhs-plan`。按路由只读当前需要的技能。站内研究先复用真实原帖和可见指标。
- 热点、竞品、评论和增量抓取用 `media-intelligence`。有原片和授权时才使用素材操作。逐段审片参考[片段证据](clip-evidence.md)。公众号 Markdown 排版用 `baoyu-markdown-to-html`，国内文稿或成片预审分别用 `yuwen-publish-precheck`、`guoshen`。
- 真人原片剪辑用 `media-video-studio`。明确剪映时按当前宿主选择 `jianying-editor` 或匹配的 `yichen-jianying-edit`。技术转码和抽帧用 `ffmpeg-skill:ffmpeg-skill`。需要逐镜对照用 `moodreel`，完整帧级验收用 `video-delivery-qc`。商品镜头或多镜头连续性看 `video-shotcraft` 与[镜头连续性](video-continuity.md)。
- 普通音视频概述先用获准原片与可用原生能力。只看链接不触发下载或外传。
- 转写、字幕、配音和本地化用 `media-localization`。HTML 动效用 `hyperframes`，本地执行用 `hyperframes-cli`。已有 Remotion 项目或明确指定时按 Remotion 插件选择。网页或产品演示用 `media-demo-video`。
- 只排表在本地完成。发布、真实回读、评论与平台定时只在本轮授权范围用 `media-platform-ops`。需要批量逐项对照用 `platform-draft-reconcile`。数据复盘用 `media-analytics`，按平台、账号、门店和日期核真实口径。

## 长项目转样片

先区分全片主题、选段起止和局部节拍。切到样片时保留全片的叙事目的和适用于该段的要求，不能把片头秒数直接搬到片中。快闪实际检查节拍、动作与素材重复，年度回顾检查事件跨度和人物变化。用户只选模板时只交可看的候选。要求动态样片就实际看运动、听声音，剪映内预览与导出按本轮明确范围区分。单凭时间线长度、静帧或导出成功不能判定效果达标。

## 需要实测或专项资料时
- 授权本地原片的切点与关键帧测量用 `rea-video`，原片与成片逐帧比较复用 `moodreel`，最终验收用 `video-delivery-qc`。普通看视频用原生理解。
- 已有音乐时间轴需验证素材窗口、歌词口型或卡点时用 `musical-mv-storyboard`。查时值、层次与曲线、动效文件实测用 `motion-design`。不替换脚本、剪映和渲染的现有入口。
- 只在有需要时对照发布预期与真实数据，同账号同周期拆开内容表现和可归因的到店、成交、核销。低播放只提示排查，不直接断定原因。
- 独立 JS 动效依赖位于 `~/.codex/skill-catalog/runtime/motion-js-20261213`。需要 Three、GSAP、Motion、Rough.js、R3F、Rapier、Spark 或 Model Viewer 时，已有项目优先用自己的锁文件。全新演示可从该目录的 package.json 用 Node createRequire 解析，浏览器端按项目打包，不修改共享环境。依赖可解析不代表 WebGL 或 AR 已验证。
