# 小红书运营手册 · AI工作台

作者：王梦珂 Mengke｜好事发生 App 开发者｜好事引力创始人｜畅销书《爆款》作者

配套手册：https://xiaobot.net/p/xiaohongshuku

这是配合《小红书运营手册》使用的一组免费开源 Codex Skills，给有好产品、有真实经验、但不知道怎么把它讲清楚的人用。

手册负责讲判断。AI工作台负责帮你执行。

它来自好事引力长期做小红书诊断、内容策划和品牌表达时反复用到的工作流：标题、主页、选题、评论区、成交路径，都不应该靠灵感硬猜，而应该拆成可以检查、可以复用、可以交给 AI 执行的动作。

它不是手册的替代品，也不是公式库。项目不内置外部案例、外部公式库或第三方背书，也不承诺涨粉、爆款、成交或平台算法结果。每个 skill 只解决一个清晰工作流，适合独立安装，也可以组合使用。

## 适合谁

- 有产品、服务、工具、课程、作品或真实经验，但不知道怎么在小红书说清楚
- 自由职业者、个人 IP、服务号、产品号、小程序开发者和独立创作者
- 想把主页、标题、选题、评论和转化路径系统化，而不是每次从零开始
- 愿意基于真实输入改表达，不想用夸大承诺、搬运案例或伪爆款套路

## 不适合谁

- 想要保证涨粉、保证成交、保证爆款
- 想直接套用外部案例、名人语录或第三方背书
- 没有明确产品、服务、内容材料，只想让 AI 凭空编一个账号
- 只想追热点，不愿意把自己的用户、价值和交付讲清楚

## 第一批 Skills

| Skill | 用途 | 适合什么时候用 |
|---|---|---|
| `xiaohongshu-suite` | 母 skill，路由和组合工作流 | 不知道该先优化哪里，想要一整套小红书建议 |
| `xiaohongshu-title` | 标题生成、标题诊断、标题优化 | 要起标题、改标题、判断标题方向 |
| `xiaohongshu-profile` | 主页体检 + 简介改写 | 要看主页第一眼、定位、简介、置顶是否清楚 |
| xiaohongshu-magazine        | 定母题（刊魂）、设栏目、杂志感开枝散叶选题库 | 想把账号当一本杂志来办、搭可复用选题库 |
| `xiaohongshu-topic-planner` | 选题策划和系列规划 | 要做选题池、系列内容、发布顺序 |
| `xiaohongshu-comment-reply` | 评论区回复和置顶评论 | 要回复评论、引导讨论、处理质疑、引导私信 |
| `xiaohongshu-conversion-path` | 成交路径设计 | 要把内容、主页、私信和产品转化连起来 |

## 推荐工作流

账号冷启动：

```text
xiaohongshu-profile -> xiaohongshu-topic-planner -> xiaohongshu-title
```

发一篇新笔记：

```text
xiaohongshu-topic-planner -> xiaohongshu-title -> xiaohongshu-comment-reply
```

想卖服务或产品：

```text
xiaohongshu-profile -> xiaohongshu-conversion-path -> xiaohongshu-topic-planner -> xiaohongshu-title
```

笔记发出后运营评论区：

```text
xiaohongshu-comment-reply
```

## 真实用法

自由职业者发布报价工具：

```text
用 xiaohongshu-topic-planner 给「才华报价计算器」做 7 天选题计划。目标用户是接项目不知道怎么报价的自由职业者。产品免费，希望用户体验、收藏、反馈和转发。
```

服务型个人 IP 体检主页：

```text
用 xiaohongshu-profile 帮我体检主页。我的服务是品牌表达诊断，目标用户是有真实产品但小红书讲不清楚的创业者。
```

免费小程序设计转化路径：

```text
用 xiaohongshu-conversion-path 设计从内容到体验小程序的路径。不要写成购买成交，目标是让用户愿意试用、收藏、反馈和分享。
```

## 安装

如果只想直接使用，下载 `packages/` 里的 `.skill` 文件并导入 Codex。

第一批安装包：

- [xiaohongshu-suite.skill](packages/xiaohongshu-suite.skill)
- [xiaohongshu-title.skill](packages/xiaohongshu-title.skill)
- [xiaohongshu-profile.skill](packages/xiaohongshu-profile.skill)
- xiaohongshu-magazine.skill
- [xiaohongshu-topic-planner.skill](packages/xiaohongshu-topic-planner.skill)
- [xiaohongshu-comment-reply.skill](packages/xiaohongshu-comment-reply.skill)
- [xiaohongshu-conversion-path.skill](packages/xiaohongshu-conversion-path.skill)

如果想二次开发，clone 仓库后在本目录运行：

```bash
python3 scripts/package_all.py
python3 scripts/validate_all.py
```

打包文件会写入：

```text
packages/
```

把需要的 `.skill` 导入 Codex，或者手动复制对应 skill 文件夹到：

```bash
~/.codex/skills/
```

例如只安装标题 skill：

```bash
~/.codex/skills/xiaohongshu-title/SKILL.md
```

## 使用示例

母 skill 路由：

```text
用 xiaohongshu-suite 帮我看一下，我的小红书账号应该先优化主页、选题还是成交路径？
```

主页体检 + 简介改写：

```text
用 xiaohongshu-profile 帮我体检主页，并改写简介：
昵称：
简介：
置顶笔记：
我卖的产品/服务：
目标用户：
```

选题策划：

```text
用 xiaohongshu-topic-planner 给我做 14 天选题计划：
账号定位：
目标用户：
近期想推广的产品：
```

评论区回复：

```text
用 xiaohongshu-comment-reply 回复这些评论：
笔记主题：
账号语气：
评论列表：
```

成交路径：

```text
用 xiaohongshu-conversion-path 设计从内容到私信成交的路径：
账号定位：
产品/服务：
客单价：
用户最担心什么：
```

## 设计原则

- 每个 skill 只解决一个稳定工作流
- 先诊断问题，再给可执行输出
- 不编造数据、案例、效果、背书
- 不承诺涨粉、成交、爆款或平台算法结果
- 适合小红书/RED 社媒场景，不泛化成普通写作工具

## 打包

在本目录运行：

```bash
python3 scripts/package_all.py
```

生成文件会写入：

```text
packages/
```

## 校验

```bash
python3 scripts/validate_all.py
```

校验内容包括：

- 每个子目录都有合法 `SKILL.md`
- skill 名称和目录名一致
- `agents/openai.yaml` 元数据存在
- 打包文件和源码一致
- README、skill 正文、OpenAI 元数据和 eval 样例没有旧外部来源引用痕迹
- README、LAUNCH、每个 `SKILL.md` 和 OpenAI 元数据都带有《小红书运营手册 · AI工作台》品牌标识

## 贡献

欢迎改进提示词、补充测试样例、修正触发边界和优化输出格式。完整规则见 [CONTRIBUTING.md](./CONTRIBUTING.md)。

贡献时请遵守这几条：

- 不加入外部案例、外部公式库、名人语录或第三方背书
- 不加入无法验证的涨粉、成交、收入或平台算法承诺
- 每个 skill 只解决一个稳定工作流，不把所有功能塞进一个文件
- 新增 skill 时同步补 `agents/openai.yaml` 和至少 3 个 eval 样例

## 推广材料

发布文案、短帖版本和常见答疑见 [LAUNCH.md](./LAUNCH.md)。

## 许可证

MIT License. 免费使用、修改和分发。保留许可证即可。
