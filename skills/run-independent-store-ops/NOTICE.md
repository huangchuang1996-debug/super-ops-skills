# NOTICE — run-independent-store-ops（安装注记，2026-12-11）

- 来源：owensky-dev/run-independent-store-ops-skill，MIT License，LICENSE 随装。原名保留。
- 内容：SKILL.md（118 行）+ scripts 2 件（score_alerts.py 324 行、test_score_alerts.py）+ references 4 件（check-catalog.csv 21 项检查目录、daily-evidence-requirements.csv、input-contract.md、setup-and-data-sources.md）+ assets 2 件（report-template.md、example-observations.json），均已审读。
- 脚本审读：score_alerts.py 仅用标准库（argparse/csv/json/sys/collections/pathlib），本地文件处理，无联网、无 API、无凭据读取；test_score_alerts.py 的 subprocess 仅在临时目录内运行本地 score_alerts.py 做测试。py_compile 通过，3 个单元测试本地运行全部通过（0.208s）。安装不等于运行。
- 未随装：agents/openai.yaml（宿主代理配置，不需要）、仓库根目录 xiaohongshu-post.md（与本技能无关）。
- 方法：21 项例行检查（日 10 / 周 6 / 月 5 / 全量 21），覆盖销售、弃购、客服、合规、站点健康、库存、广告、支付、物流、促销、评论、邮件、竞品、SEO、备份、留存、性能、续费、策略迭代；证据纪律 `unknown` ≠ 正常；P0/P1/P2 异常报告。
- 使用纪律：只读用户提供的文件、已授权连接器、已登录只读页面或 API 返回值；不读、不输出、不保存密码/Cookie/访问令牌/API 密钥；不修改广告预算、价格、库存、促销、网站设置或自动化；不退款、不发信、不联系客户、不发布内容；所有外部变更写成“待审批动作”，用户授权读取不等于授权修改；不把平台提示卡、推荐卡或模型推断当作事实，每条异常保留来源、观测时间与实际值。
- 分工：与 ads-audit / reputation-audit / seo-audit / meituan-jingyingbao-ops 互补；本件是库内唯一“独立站例行运营异常检查”（21 项全覆盖 + 证据缺失标记）的件。
