# NOTICE — dianping-review-skill

- 来源：huiyonghkw/dianping-review-skill，MIT No Attribution 实读（Copyright 2026 huiyonghkw），LICENSE 随装。免费版。
- 安装：2026-12-11 交叉并行线 1nk 达人种草十九轮。SKILL.md + LICENSE + references 4 件 + scripts 4 件。
- 窄增量：大众点评评价/探店笔记写作方法——事实卡对账（只写用户口述与照片可见事实）、品类必写项、内容检查（去 AI 味、广告法极限词拦截、数字与人均对账）。库内已有商家侧口碑回复/管理，但无消费者视角的真实探店笔记写作方法。
- 脚本已审未运行：content_gate.py / cover_card.py / manual_package.py / textmatch.py 均为 Python 标准库本地校验与文件整理（cover_card 需 Pillow 才合成首图），无网络、无凭证、无 API。writer_bridge.py 未随装（其依赖 hekouwang-writer-skill 未安装、不拉取），content_gate.py 的桥接调用已改为缺失时跳过。
- 红线（原仓铁律 + 本库纪律）：只写事实，不编数字与感受，不改用户评分；不代写虚假好评、不刷评、不冒充顾客；不用广告法极限词，不留站外联系方式；不承诺流量、优质评价或审核通过。免费版只写不发，Pro 版代发功能未安装，发布一律用户在点评 App 内手动完成。
- 适用边界：仅大众点评评价/笔记；不用于商家后台与门店运营文案、美团/小红书等其他平台文案。商家不得用本 skill 伪造顾客评价。
- 文中示例店名、人均、价格均为原仓示例，不得作自家门店数据。
