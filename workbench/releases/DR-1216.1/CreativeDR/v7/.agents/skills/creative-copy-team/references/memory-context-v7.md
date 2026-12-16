# V7：长期记忆的读取、理由与进化

继续使用 `creative_workspace.json` 指向的同一V6数据库。V7新增的是读取工具和证据要求，不是第二套用户档案、模型训练或已启动后台机器人。

## 先定位，再展开

```bash
python scripts/memory_context_v7.py --root 持久记忆目录 pack --team copy-strategy --project 当前项目 --workflow social-carousel --query "品牌 封面" --limit 12 --char-budget 5000
python scripts/memory_context_v7.py --root 持久记忆目录 expand --id 需要读取的事件ID
```

`pack`保留当前作用域下所有生效显式约束，其他推断按关键词检索。预算不足会列出`must_expand_before_creation`，必须展开这些记录再制作，不能把没放进提示词当成用户没要求。`expand`回到原始文字、出处和证据；过期/被替代记录仍可追溯但不能当当前规则。跨团文案任务要召回copy-strategy；同名槽位的作用范围和冲突处理仍由V6引擎决定。

`--as-of`用于带时区的历史投影，会排除截点之后才发生的断言、修订和撤回。它不是自动回溯互联网状态，也不能代替市场项目的再次核实。

导入旧记录按原事件时间比较，不能因较晚插入就覆盖较新的明确偏好。导入修订必须保留scope/target/slot，推断不能经由导入接口替代明确指令。旧版recall的关键词入口同样先解析约束优先级再检索，不能让“更戏剧化”等匹配词把不匹配该词的锁定标题隐藏。

## 将反馈记成可复用经验

保留：用户原话或实际观察、针对的项目/品牌/工作流、具体文件版本、接受/拒绝的原因、证据链接、下一次可采取的动作及限制。使用原`creative_memory_v6.py remember/outcome`接口；明确用户纠正按其原范围更新，无需再让用户重复操作。一次作品的具体标题不成为所有品牌标题。

结果分开：

- **用户明确偏好/锁定**：高优先级，保留原句和范围；不因没使用或模型偏好不同自动衰减。
- **实际可执行配方**：附执行回执与适用条件；脚本成功只能证明脚本，不证明商业美感。
- **效果观察**：需要真实曝光、点击、时间窗或明确用户反馈；未测使用unknown/null。
- **推断/候选经验**：保留理由和反例；不覆盖显式偏好，不因重复出现、被检索或用户沉默自动提升全局。

对新来源的状态记录查询日期和原始路径。发现废弃、未实现或Key路线变化时更新该来源，不能悄悄把原本明确接受的用户审美也判过期。需要持续监测时，只有真实调度工具创建并返回回执后才说“已开启”。本次没有启动定时任务。

方法来源：[skillmem](https://github.com/liza-studio/skillmem)、[agent-memory](https://github.com/tigerless-labs/agent-memory)、[agentmemory](https://github.com/rohitg00/agentmemory)、[QMD](https://github.com/tobi/qmd)、[ECC](https://github.com/affaan-m/ECC)。使用原创实现与既有库，未安装这些外部运行时；不复制其数值阈值或全局自动晋级规则。
