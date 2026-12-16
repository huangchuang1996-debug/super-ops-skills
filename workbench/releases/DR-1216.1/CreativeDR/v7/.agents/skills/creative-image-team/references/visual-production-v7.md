# V7 视觉生产：参考到真实成品

## 目录

1. 决策与身份模式
2. 参考与提示库
3. 素材拓扑与排字
4. 本地计划工具
5. 最小修改与验收

## 1. 决策与身份模式

先读取已授权范围、用户认可范例、适用记忆和当前项目。保留V6.1图文关联、V6.2封面承诺与用户拒绝记录。若已有content/pages.json，用其page_id/asset_id关联本次计划，不另造冲突事实。轻任务可在同一简报写齐字段，不强制多文件或多人会议。

将文案、图像与布局共同定为一个表达方案。先明确读者所得，再决定主体行动、视觉焦点和文字职责；不先挑一张漂亮无关图再补解释。参考分工与可变项记录在visual-plan.json，实例见assets/visual_examples_v7.json。

| 身份模式 | 能做的创作 | 锁定边界 |
|---|---|---|
| real_identity | 用真实产品/人物/店铺素材换场景、排字或指定区域编辑 | 先看原图，保留轮廓比例、标记与已证实事实；缺身份图时不宣称保真 |
| fictional_concept | 原创设计产品外观、场景、材质、光线、效果和排版 | 在项目简报标虚构；不编真实商家地址、优惠、在售性能或亲测经历 |
| generic_editorial | 生活场景、概念隐喻或信息视觉 | 图像表达主题，不暗示某具体门店/商品已有此条件 |

无真实素材不等于只能做白底卡片。虚构商业视觉可充分设计场景和物体。事实缺口由删去不必要承诺或改为合理的非事实表达解决，不在产品画面铺“待核实”“内部测试”去代替设计；必要说明放合适的交付语境。

## 2. 参考与提示库

用[精选来源与检索](prompt-research-v7.md)找到与当前主题、内容型和用途相符的例子；看真实像素后，给参考分配identity / composition / lighting / material / typography角色。每条记录出处、访问范围、可见特征、adopt、do_not_adopt、权利范围。用户现成参考足够时直接复用，不为凑数量搜索。主身份参考不能被后续生成图替换；已批准生成首图只可另作系列风格锚点。

用具体变量写方向：主体比例与裁切、相机位置、景深、主光方向和软硬、材质响应、背景与文字的对比、字形/字重/字距、信息密度。不能只写“高级、电影感、8K、大师”。宋体、精致设计、极简、概念图与大色面都按具体任务判断，不普遍封禁。

研究只解决当前缺口。通常3–6个互补参考、最多3个有对应成图的prompt足够；让美术、文案、排版共享同一参考记录，避免各团重新检索。无法访问原帖时标范围并换可见来源，不能把转载或说明页写成原帖深读。

## 3. 素材拓扑与排字

借鉴Editable-Design的职责分工，按画面选结构，不固定卡片：

| 拓扑 | 适用 | 避免 |
|---|---|---|
| continuous_scene | 共用光线透视的场景/人物关系 | 为增加层数拆坏空间接触 |
| cutout_stack | 独立替换产品、跨文字前后遮挡 | 用棋盘格图片假装透明 |
| layered_collage | 多素材有不同意义的编辑拼贴 | 无关图片装饰或反复复制同物 |
| slot_matrix | 商品比较、步骤、信息单元 | 所有封面套等宽卡片 |
| type_geometry | 文字/网格/几何本身承担视觉概念 | 需要食物/人物/材质时退成形状占位 |

每个资产写expected_visual、relation_reason、reference_ids、preserve/change、实际asset_id/version。每个文字单元写角色、准确内容和锁定状态；用live_text层关联text_id。精确中文、多文字或需要修改时优先独立排版；原生整图文字路线也必须逐字查看真实输出。独立排字是在新设计工程排版，不是用代码擦改生成图内文字。

主视觉生成/编辑始终使用当前宿主规定的原生图像工具。布局可用现成连接器或本地HTML/CSS等真实排版器；需要真实界面时让UI团提供真实渲染。工具不支持的seed、negative_prompt、精确尺寸或mask不编成参数。透明背景用实际可用透明参数并检查alpha。已有源图编辑先看源图，按工具接受的引用方式传入，不让用户重复转存已可访问的图。

Editable-Design的HTML分层是已有语义图层的拆解，不等于任意平面海报自动恢复原工程。其上游运行时没有自动安装到本包；可借鉴方法，实际调用需先查现有能力。

## 4. 本地计划工具

本包原创scripts/visual_pipeline_v7.py只做离线索引、结构检查和prompt编译，不联网、不安装、不调用Key、不生成或发布。

```bash
python scripts/visual_pipeline_v7.py sources --query "中文 海报 餐饮 图层" --limit 4
python scripts/visual_pipeline_v7.py example --id family-dinner --output PROJECT/design/visual-plan.json
python scripts/visual_pipeline_v7.py check PROJECT/design/visual-plan.json
python scripts/visual_pipeline_v7.py compile PROJECT/design/visual-plan.json --asset-id hero --output PROJECT/prompts/hero.md
python scripts/visual_pipeline_v7.py check PROJECT/design/visual-plan.json --stage delivery
```

PROJECT是当前已选项目位置，由执行者替换。example是虚构计划，不能当已检索或成品；已有同名文件拒绝覆盖，应读取并局部修改。实际素材路径相对plan文件目录或使用绝对路径。脚本将锁定文字改动、缺失身份参考、外部Key路线、图层绑定错误和“拒绝稿当成品”报错；不证明自由文字中的事实、审美或语义关联。compile输出prompt后仍要将实际图片按原生工具schema附上，文字里的reference_id不会自动变成工具附件。

不要求每次都把完整JSON写盘。快速单句改文案可直接保留copy lock及修改记录，避免给简单任务引入生产工程。

## 5. 最小修改与验收

默认一次主生成、按可见问题做定向编辑；多主体列出各资产预算，不盲目重复整张抽卡。风格候选应是不同的视觉叙事策略，不是同图换三种颜色。用户没要求比较时团队决定方向，不新增多轮选项确认。

文字改动只修文字层；主角改动只修资产或明确区域；涉及真实反射/接触阴影的联动列入允许变化。继承未动且已检查的图层，重新检查受影响使用位置。生成式编辑不承诺未改像素一致；严格不变必须依赖工程合成与实际比较。

最终看真实合成页及目标缩略图，分别记：主体是否具体；图文是否表达同一所得；文字是否准确并保留品牌声音；材质/结构是否可信；导出与编辑源是否真实存在。内部review、用户接受、发布后表现分开。用户明确拒绝的当前版本不得用结构通过覆盖。没有真实点击数据，不写高点击/爆款保证。

方法依据见[样例实读](visual-samples-v7.md)与assets/creative_sources_v7.json。原库星数只是仓库热度，不替代目标任务验收。
