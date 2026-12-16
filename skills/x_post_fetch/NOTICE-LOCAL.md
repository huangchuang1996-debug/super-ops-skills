# 本地安装说明（2026-12-12）

- 来源：https://github.com/nyanshiba/muse-tan ，commit 63a8ecb9f27744f6505d9bd49edf796dcf0e9e50，MIT（LICENSE 随装）。
- 本次只装推文所指的社媒研究一对：本技能 `x_post_fetch` + 连接器 `~/workspace/custom-connectors/custom.x_thread/`。
- 仓库其余件未装：instagram_collection_media / custom.instagram_media、space_live_data、ios_pdf_reading、pending_box、muse_mail_watcher、opencode_delegation、custom.milestone-star。需要时用户一句话再装。
- 路线：公开帖 syndication + 公开页面 HTML，无登录、无 API Key、纯 Python 标准库。接口为 X 非官方未文档化端点，可能随时变更/停用；只读公开帖，删帖/受保护/年龄限制帖读不到。
- 纪律：一条用户给的链接一次构建，不批量爬、不轮询、不循环重试；回复数是下限不是总数；`--direct-network` 直连模式默认不用，只有用户明确选择才启用。
- 与既有 x-post-reader / agent-reach 分工：本件专读单帖全文、作者 thread、引用、长文/文章；账号/热门/搜索仍走既有路线。
- 本地改动：SKILL.md 头部补了 name/description frontmatter（上游只有标题，技能检索索引不到），正文未改。
