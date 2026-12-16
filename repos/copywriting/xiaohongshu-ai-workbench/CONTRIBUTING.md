# 贡献指南

感谢你愿意改进《小红书运营手册 · AI工作台》。

作者：王梦珂 Mengke｜好事发生 App 开发者｜好事引力创始人｜畅销书《爆款》作者

配套手册：https://xiaobot.net/p/xiaohongshuku

## 可以贡献什么

- 修正 skill 触发边界
- 优化输出格式和提示词表达
- 补充 eval 样例
- 修复打包或校验脚本
- 新增稳定、独立的小红书运营工作流 skill

## 不接受什么

- 外部案例库、外部公式库、名人语录或第三方背书
- 无法验证的涨粉、成交、收入或平台算法承诺
- 编造数据、用户反馈、客户案例或平台规则
- 把多个不相关工作流塞进同一个 skill
- 让 skill 泛化成普通写作工具，偏离小红书/RED 场景

## 新增或修改 skill 的要求

- 每个 skill 只解决一个稳定工作流
- `SKILL.md` frontmatter 只保留 `name` 和 `description`
- skill 名称必须使用小写字母、数字和连字符
- 同步更新 `agents/openai.yaml`
- 至少补充 3 个 eval 样例
- 保留项目名、作者和配套手册地址

## 本地校验

提交前运行：

```bash
python3 scripts/package_all.py
python3 scripts/validate_all.py
```

通过后应看到：

```text
OK: all xiaohongshu skills validated
```

## 发布包

`.skill` 安装包由以下命令生成：

```bash
python3 scripts/package_all.py
```

生成文件位于：

```text
packages/
```
