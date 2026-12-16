# NOTICE — tt-profile-optimizer

来源：sergebulaev/tiktok-skills（MIT），2026-12-11 内容二十二轮搁置 8 件复核线安装——方法蒸馏版。
LICENSE 原文见本目录 LICENSE。
只装无 API、无账号、无付费的方法层；不运行联网/读凭证代码；不改账号、不发布。
蒸馏处理：原文要求先读共享 references/operating-rules.md 与 voice-rules.md——该两文件含 Publora API 发布流、pip 安装、API Key 配置（APIFY_TOKEN、Publora key）、.env 读取与 lib/ 脚本调用，已全部剔除，不随装；Hard rules 中“Global voice rules”引用行已删；Related skills（均未安装）已删。其余审计改写方法一字未改。
说明：TikTok 主页审计改写：七项评分卡（头像/可搜名字/用户名/80 字简介/链接/置顶视频/定位句）、1k 粉丝链接解锁与未满 1k 的替代打法。
边界：Instagram 主页用已装 ig-profile；本技能只做 TikTok 主页。
外部数字禁用；参数须用户给真实数，不编造。
