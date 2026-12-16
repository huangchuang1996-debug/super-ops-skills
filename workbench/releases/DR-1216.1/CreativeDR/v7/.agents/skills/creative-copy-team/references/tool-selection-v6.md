# V6 接入路线选择（2026-12-07）

此表优先于V3/V4/V5的组件状态；完整证据见 assets/social_sources_v6.json。研究不等于已安装或账号已连通。

| 能力 | 本次选择 | 关键条件 |
|---|---|---|
| 小红书读内容与本人后台 | 已有 xiaohongshu-mcp 或 OpenCLI 二选一为主 | 正常扫码/登录；公开数据不含他人后台；负值/缺失与占位零分开 |
| 抖音搜索与本人后台 | OpenCLI 已授权浏览器 read 命令或本人原生后台导出 | OpenCLI search缺失指标占位0要修正；长ID与实际作品二次核对；不以Agent-Reach替代尚无的抖音channel |
| Agent Reach | 已有且验证过的平台能力才复用 | 当前小红书专用浏览器路线search/read/comments有限覆盖；X/Instagram等实验性，不承诺全站全量 |
| 小红书参考与封面 | baoyu-xhs-images、Guizang、article2media的方法；按任务选gbro/atutun | 参考/内容/模板分离，覆盖其默认口语hook和强风格；生图Key后端不接入 |
| XiaohongshuSkills | 正常本地登录的准备/读取路线可选 | publish_pipeline默认可能真发布；准备稿必须确认当前实现并显式preview，不把auto-publish当唯一开关 |
| 官方创意库 | 小红书创意中心/种草学、巨量创意/即创、TikTok Creative Center | 规则/案例版本与账号资格核查；广告样本不当自然内容总体 |
| 热点与订阅 | TrendRadar公共榜单/关键词，RSSHub无需凭据的单route | 关闭ai_analysis.enabled和ai_translation.enabled及需要Key的通知/搜索；某route要Token就排除 |
| 近期研究 | last30days无Key来源子集 | 关闭外部模型/重排凭据继承；不能默认整个技能无需Key |
| 海外自有账号 | 已有Buffer OAuth或Postiz OAuth，择一 | 官方新旧文档有差异，实际工具和权限优先；计划与字段受账户条件影响；不自动发帖 |
| 公开网页抽取 | 已有原生检索优先；Firecrawl Keyless限额内可候选 | Search/Scrape/Parse不等于有社媒登录数据；Key分支排除 |
| Apify | OAuth路线仅作条件备选 | 不要求手填Token，但Actor运行可能按量付费；本任务不启用新消费 |
| 变化监测 | 已有changedetection.io本机/获准OAuth实例 | 云端必须能访问实例；不是装好就有后台常驻任务 |
| 拆镜与语音文字 | FFprobe/FFmpeg、PySceneDetect、本地Whisper、PaddleOCR | 模型/本地依赖需实测；WhisperX仅无门控转写/对齐，说话人分离Token分支排除 |
| 精确替换与可编辑工程 | 原剪辑工程/CapCut可替换槽、FFmpeg/Blender/Remotion；OTIO作交换 | 工程/字幕/声轨真实控制才能严格保留；OTIO不恢复所有特效 |
| auto-editor | 不作默认完整制作依赖 | 当前版本有license key及多源/尺寸限制；别沿用旧pip免费无限制教程 |
| MediaCrawler | 从当前可安装链排除 | 主仓截至本轮已归档、代码删除，历史高星无助可用性 |
| F2/下载API类 | 本任务不选 | 不能把自动Cookie获取等同普通页面读；需Secret/API凭据/独立签名的路线不纳入 |

社区内容只作为方法/候选能力。先读具体SKILL/脚本与依赖，只接所需功能；不一次性安装整个awesome列表。每个实际执行器登记 read_only_verified / generation_verified / draft_verified / publish_verified 的独立证据，不能一个“ready”覆盖全部功能。

当前宿主原生图像、已连接CapCut等可以成为执行器，但工具目录可见不等于生成已成功；使用时按真实工具说明与已有授权执行，不新增多轮常规确认。没有可用后端则交代具体阻断与已完成的前期，不虚报成片。
