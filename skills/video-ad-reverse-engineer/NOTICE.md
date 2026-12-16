# NOTICE — video-ad-reverse-engineer

- 来源：creatify-ai/video-ad-reverse-engineer，MIT（Copyright (c) 2026 Creatify AI），交叉并行线1oj竞品二十轮安装。
- 窄增量：库内首个竞品视频广告反推成可复用模板的方法件——12 种广告格式目录 + 10 类钩子分类 + 七步框架（格式→钩子→场景结构→脚本模式→视觉策略→节奏→填空模板），含逐场景结构表、脚本模式、视觉策略、切点图与能量曲线；与已装 analyze-qianchuan-videos（千川视频成交模型拆解：钩子/说服链/跑量条件）分工不同——本件产出可直接复拍的填空模板，与 ugc-teardown/viral-post-teardown（图文与帖子拆解）亦不同。
- 已剥离：原件“Recreate at Scale”整节（Creatify Ad Clone / AI Avatar / AI Scripts 三段 API 代码，含 X-API-ID/X-API-KEY）与“See Also”厂商技能链接均未随装；references/output-template.md 末尾 3 行 API 复刻表行已删。复拍只走库内无 API 视频技能（ad-creative-video、short-video-scripter、video-shotcraft）。
- 已审脚本：scripts/extract_frames.py（本地 only：读本地视频文件，opencv+Pillow 抽关键帧+场景切点检测，写本地目录；无联网无凭证；opencv-python/Pillow 需本地自备，仅可选）。
- 使用纪律：只拆解用户自供或公开可见的竞品广告；不编造成交/转化数据；不直接复制竞品原片、原口播、原品牌元素，只复用结构模板；真实投放与发布须批准；外部数字禁用；门店数据只作参考。
