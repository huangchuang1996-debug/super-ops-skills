---
name: influencer-screener
description: 达人筛选 — 当用户提到达人筛选、influencer筛选、agency提报、达人名单汇总时触发。帮助品牌方自动读取各 agency 提报的飞书表格，按提报日期过滤，完成字段映射、一轮规则筛选（可推进/待定/不推进），结果写入汇总表。不做去重，达人名称和主页链接以 agency 表格原始格式写入汇总表。
---
> 【本地适配注 · 2026-12-11 交叉并行线1nk达人种草十九轮】
> 上游原仓 oliverzenn/influencer-screener（MIT）为 AI 工具类产品的海外达人筛选配置；
> 本库安装时只取方法（三层筛选漏斗 + 字段映射 + 飞书汇总表回写），配置已按餐饮本地生活重写。
> 改动：①飞书读写一律走已批准的 lark-cli profile（kavi-base-read），不经手任何原始 token，
> 配置中的 token 占位符只在用户当场提供运行时值时使用，绝不写入文件；
> ②L3 主页核查改为 Muse 浏览器工具公开页阅读，不用 Tabbit/agent-browser，不自动抓取、不登录；
> ③原 screening_rules.json 的 AI 工具品类词、海外平台优先级、报价/粉丝/播放量阈值均为原作者示例，
> 已全部清空为餐饮模板（见 src/config/screening_rules.json），阈值须由用户按自家标准设定。


# Influencer Screener — 达人筛选 Skill

## 核心能力

1. **多 agency 统一汇总** — 支持同时处理多个 agency 的提报表格，每个 agency 可独立配置字段映射
2. **三层筛选漏斗** — L1 硬规则 → L2 相关性判断 → L3 内容质量（可选浏览器访问）
3. **汇总表回写** — 支持飞书 Bitable 和飞书 Sheet 两种汇总表类型

## 工作流程

当用户说「筛选达人」「跑一轮筛选」「帮我过一遍达人名单」时，执行以下步骤：

### Step 1: 解析用户指令 + 加载配置

**指令格式**（支持自然语言）：
- `AgencyA 4.8` → AgencyA，4月8日
- `AgencyB 4月7日` → AgencyB，4月7日
- `帮我跑 AgencyA 和 AgencyB 4.8的筛选` → AgencyA + AgencyB，统一4月8日
- `全部跑4.8` → agency=all，日期4.8

从用户输入中识别：
1. **agency 名称**：从 `agency_mapping.json` 中匹配
2. **提报日期**：解析 `M.D` 或 `M月D日` 格式，转换为配置中对应的格式
3. 读取配置：`~/.claude/skills/influencer-screener/src/config/agency_mapping.json`

### Step 2: 读取各 agency 表格（按各自日期过滤，跳过一轮已完成行）

对配置中需要筛选的每个 agency：
1. 表格定位只用用户当场给出的 base/sheet 标识，走已批准的 lark-cli profile（kavi-base-read）读取；绝不查询、复制、保存任何原始 token，wiki 链接先由用户确认可读再处理
2. 使用 lark-cli 读取全量数据，公式列按字符串取值，避免返回原始公式字符串
3. **跳过一轮已完成行**：
   - 如果该 agency 配置了 `round1Field`（非 null），读取时检查该列
   - 如果该列**已有值** → 跳过，不参与本轮筛选
   - 只有该列为**空**的行才进入筛选流程
4. **按该 agency 对应的 `reportDateFormat` 过滤**，只保留匹配的行
5. 按 `fieldMapping` 将字段映射到标准字段

### Step 3: 字段标准化映射

**标准字段：**
- `提报日期`
- `达人名称`
- `主页链接`
- `报价`
- `平台`
- `Agency`

**重要：保留原始格式**
- `主页链接`：不要做任何 URL 格式转换，直接用 agency 表格里的原始链接写入汇总表
- `提报日期`：统一转为 `M.D` 文本格式

### Step 4: 一轮筛选（L1/L2/L3 三层规则）

**L1 — 硬规则，直接判定「不推进」：**
- YouTube 长视频报价 > 上限 → 不推进
- 短视频/全平台报价 > 上限 → 不推进
- 达人名称或主页描述含排除关键词 → 不推进

**L2 — 内容相关性（自动判断）：**
读取 `screening_rules.json` 中 L2 配置：

- **相关品类** → 进入 L3 评估
- **不相关品类** → 直接判定「不推进」
- **边缘品类** → 进入 L3 评估

**L3 — 内容质量评估（可选）：**

对于通过 L1+L2 的达人，可选访问主页 URL 判断实际内容方向：
1. 用 Muse 浏览器工具打开达人公开主页，只读公开可见的视频标题/频道描述，不登录、不自动抓取
2. 综合判定
4. 参考 platformPriority 和 regionPriority 作为辅助

**⚠️ 串行执行约束：** 飞书写入命令必须串行发送，绝不可并行。

### Step 5: 写入汇总表

**Step 5A：判断汇总表类型**

读取 `agency_mapping.json` 的 `summaryConfig`：
- 有 `appToken` + `tableId` → **Bitable 路径**
- 有 `sheetToken` + `sheetId` → **Sheet 路径**

---

#### Bitable 写入路径

**写入字段（用户需根据实际表结构调整）：**
| 字段名 | field_id | 类型 | 写入格式 |
|--------|----------|------|----------|
| 一轮筛选 | `fld_xxx` | select | **数组** `["可推进"]` |
| 一轮原因 | `fld_yyy` | text | 字符串 |

> ⚠️ **select 字段必须用数组格式**

**写入步骤：**
1. `lark-cli base +record-list --base-token <appToken> --table-id <tableId> --limit 500 --offset 0` 获取全量记录
2. 用「达人名称」列匹配 record_id，构建 `name → record_id` 映射（忽略大小写）
3. 对每个待写入达人执行 upsert
4. **串行执行**，每条等上一个完成再发下一个

---

#### Sheet 写入路径

1. `lark-cli sheets +read` 读取全量数据
2. 按「达人名称」匹配行号（忽略大小写）
3. 写入 `一轮筛选` 和 `一轮原因` 列

---

**匹配规则：**
- **只按「达人名称」匹配**，不用链接匹配
- 匹配时忽略大小写和空格

**已存在的达人**：只写入 `一轮筛选` 和 `一轮原因`，**不修改其他列**

### Step 6: 输出摘要

在对话中输出：
- 汇总表更新：已更新 X 条，新增 X 条
- 筛选结果统计：可推进 X 人 / 待定 X 人 / 不推进 X 人
- 「待定」的达人列出其待定原因，供用户二询参考

---

## 筛选规则（可配置）

`~/.claude/skills/influencer-screener/src/config/screening_rules.json` 包含：

- `L1.priceMaxYouTube`: YouTube 长视频价格上限
- `L1.priceMaxShort`: 短视频价格上限
- `L1.excludeKeywords`: 排除关键词列表
- `L2.relevantTopics`: 相关内容品类关键词
- `L2.irrelevantTopics`: 不相关内容品类关键词
- `L2.edgeTopics`: 边缘内容品类关键词
- `L3.platformPriority`: 平台优先级列表

---

## 注意事项

- 如果某个 agency 的 sheet 读取失败，记录错误并继续处理其他 agency
- Skill **不修改汇总表的「波次」列**，该列由人工填
- 匹配**只用达人名称**，不用主页链接
- 新增行时，写入 agency 表里的**原始链接格式**，不做 URL 转换
- 追加新行前必须重新读取汇总表确保最新版本
- 「二轮筛选」完全由人工处理，Skill 不介入
- **跳过一栏已完成行**：如果 agency 配置了 `round1Field`，该列有值时自动跳过
- **日期格式统一**：写入汇总表前将日期转为 `M.D` 文本字符串