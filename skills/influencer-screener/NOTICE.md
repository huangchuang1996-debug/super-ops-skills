# NOTICE — influencer-screener

- 来源：oliverzenn/influencer-screener，MIT License 实读（Copyright (c) 2024），LICENSE 随装。
- 安装：2026-12-11 交叉并行线 1nk 达人种草十九轮。SKILL.md + LICENSE + src/config 模板；无脚本、无 API 面、无账号、无付费。
- 窄增量：多 agency 达人提报名单三层筛选漏斗（L1 硬规则 → L2 内容相关性 → L3 主页内容质量）+ 字段映射 + 飞书汇总表回写。库内已有达人发现/评分/谈判/brief/复盘，但无 agency 提报筛选工作流。
- 适配改动（见 SKILL.md 顶部本地适配注）：原仓为 AI 工具海外达人配置，品类词、平台优先级、报价/粉丝/播放量阈值均为作者示例，已全部清空并改写为餐饮本地生活模板；飞书读写只走已批准的 lark-cli profile（kavi-base-read），不经手原始 token；L3 只用 Muse 浏览器工具读公开主页，不自动抓取、不登录。
- 禁用：原仓数值阈值不得作判据；agency 表格里的报价、粉丝量均为 agency 单方提供，须与达人主页公开信息交叉核对，不得直接采用；二轮筛选由人工处理，本 skill 不介入。
- 仅出筛选方案与汇总表写入，不代发私信、不代签约、不承诺合作效果。
