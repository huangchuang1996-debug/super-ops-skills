# NOTICE — tt-trend-mapper

来源：sergebulaev/tiktok-skills（MIT），2026-12-11 内容二十二轮搁置 8 件复核线安装——方法蒸馏版。
LICENSE 原文见本目录 LICENSE。
只装无 API、无账号、无付费的方法层；不运行联网/读凭证代码；不发布、不代登、不抓取。
蒸馏处理：原文要求先读共享 references/operating-rules.md 与 voice-rules.md——该两文件含 Publora API 发布流、pip 安装、API Key 配置（APIFY_TOKEN、Publora key）、.env 读取与 lib/ 脚本调用（lib.url_parser、ApifyClient、lib.publish），已全部剔除，不随装；原文第 2 步 URL 解析脚本调用改为用户提供素材，第 7 步 tt-humanizer 与第 8 步 tt-caption-writer/tt-content-planner 交接（均未安装）改为通用朗读打磨与自行写配文；Resources 共享引用与 Related skills 已删。
说明：TikTok 流行趋势适配：四问适配检查、趋势生命周期四段、原生结构拆解、T10 钩子改编（先命中原生节拍再转入垂类）。
边界：品牌层面的趋势借势判断与改编用已装 trend-jacking；本技能只做 TikTok 原生声音/格式的执行层适配。
外部数字禁用；趋势热度不知就问，不编造。
