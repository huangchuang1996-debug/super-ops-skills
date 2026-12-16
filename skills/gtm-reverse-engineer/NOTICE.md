# NOTICE — gtm-reverse-engineer

- 来源：ndpvt-web/gtm-reverse-engineer，MIT（Copyright (c) 2026），交叉并行线1oj竞品二十轮安装。
- 窄增量：库内首个竞品 GTM 模块化反推件——按渠道模块（定价/招聘/X/领英/IG/广告/社群/SEO/YouTube/访谈）分采、证据分级 A–D、每模块完整性契约（采了多少/没采什么/默认不宣称采全）、主张核验+对抗复核、copy/adapt/skip 结论+90 天计划；与已装 competitor-analysis/competitor-profiling/competitor-landscape（静态画像与矩阵）分工不同。
- 已剥离：scripts/detect_collectors.py 未随装——该脚本读 CAPY_BASE_URL/CAPY_SECRET/CAPY_USER_ID 环境变量并带 Bearer token 调桥接 API，属凭证+联网面；SKILL.md 内三处引用已改写为按 references/collector-matrix.md 手工检测。浏览器桥接/Kimi 只作可选富化，登录墙记为 blocker，不代登。
- 已审脚本（本地 only，无联网无凭证）：scripts/init_run.py（建输出树+RUN-CONFIG）、scripts/validate_run.py（fail-closed 校验）。
- 使用纪律：只用公开信号；公司自称数字一律标注来源等级，不作事实；无数据标未验证；薄公开数据只出薄包；真实改价/改投放/对外承诺须批准；境外 SaaS 总体不平移国内平台与五店。
- 外部数字禁用；门店数据只作参考。
