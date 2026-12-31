# Listing 标题、卖点与详情页

> 所属超技能：super-ecommerce。本库由分片8融合 260 个源技能亲读蒸馏（账本 fusion-parts/08-ads.tsv），只写方法、参数与检查表，不复制源文。
> 报批闸：新增费用、预算/出价/停开/改价/上线等一切投放与活动变动经01报机主确认，本库只出诊断、方案与决策单。意向与实付分开，增量不可归因明说，缺数不填零。脚本一律未审不推荐运行，凭据与推广内容已剔除。

## 核心方法（合并后）
1. Listing 标题：品牌+核心品类+属性+长尾，强词在前用满平台字限不重复堆词；平台差异分开写。
2. 卖点利益+支撑事实，只留前三主张；单位用使用次数不用标准量，小单位显精度；不编造规格评价。
3. 主图五张分工：产品核心利益、主卖点、场景、细节材质、白底或保障；套图按 7–9 张说服链路逐图策划卡。
4. 详情页逐屏：品类画像、消费者与竞品分析、FBE 卖点转换、每屏文案画面设计理由；移动端安全区与字号下限。
5. SKU 命名、类目属性、变体文案共享核心与薄变体层；上架逐项检查过/不过/不可验。
6. 批发与 C 店变体：1688 阶梯价起批量产能证明；淘宝标题字节公式与属性补全，永不擅改价格库存运费。
7. 文案证据纪律：无产品事实证明不写主张，真实引言与转述分开，违禁词全查。
## 参数与检查表
- [ ] 标题合平台字限、无他人品牌词无绝对化词
- [ ] 价格 SKU 库存发货与实物一致
- [ ] 发布资格 QA 过后才上架，发布经批准
## 重复合并说明
cn-ecommerce-listing 为骨架，image-set/snack-detail 补套图详情，product-copy/description 两件合并主张纪律，重复件 product-descriptions 已淘汰。

## 能力原子库（来源登记）
- [cn-ecommerce-listing·核心融合] Listing框架:标题品牌核心品类属性长尾强词在前用满字限不重复
- [cn-ecommerce-listing·核心融合] 卖点利益+支撑事实
- [cn-ecommerce-listing·核心融合] 主图五张分工
- [cn-ecommerce-listing·核心融合] SKU命名属性
- [cn-ecommerce-listing·核心融合] 违禁词查
- [cn-ecommerce-image-set-planner·合并融合] 商品套图:事实卡先行
- [cn-ecommerce-image-set-planner·合并融合] 平台分支规则
- [cn-ecommerce-image-set-planner·合并融合] 7-9张说服链路逐图策划卡
- [cn-ecommerce-image-set-planner·合并融合] 文字覆盖统计
- [cn-ecommerce-image-set-planner·合并融合] QA定发布资格
- [cn-ecommerce-image-set-planner·合并融合] 只策划不生成
- [cn-listing-checklist·合并融合] 上架检查逐项过/不过/不可验:类目属性/标题/价格SKU/库存发货
- [cn-listing-checklist·合并融合] 修复指引
- [taobao-c-shop-growth-cn·参考入库] 淘宝C店:60字节标题公式
- [taobao-c-shop-growth-cn·参考入库] 必填属性补全
- [taobao-c-shop-growth-cn·参考入库] 前10高价值品先提分
- [taobao-c-shop-growth-cn·参考入库] 永不改价格库存SKU运费
- [taobao-c-shop-growth-cn·参考入库] 台账驱动异常即停
- [cmo-ecommerce-seo·参考入库] 电商SEO:商品页一H1与规格评价配送退货FAQ
- [cmo-ecommerce-seo·参考入库] 变体一URL选择器优先
- [cmo-ecommerce-seo·参考入库] 类目分面导航
- [cn-1688-wholesale-listing·参考入库] 1688批发listing:标题品类属性用途供应方式
- [cn-1688-wholesale-listing·参考入库] 三档阶梯价真实成本断点
- [cn-1688-wholesale-listing·参考入库] 产能证明与定制打样流程
- [ecom-copy·参考入库] 商品文案证据纪律:无产品事实证明不写主张
- [ecom-copy·参考入库] lint报错逐条修
- [ecommerce-helper·参考入库] 电商素材包:通用底座加平台增量
- [ecommerce-helper·参考入库] 商品顾客竞品品牌价格交易六路研究
- [ecommerce-helper·参考入库] 战略报告与商详社媒包
- [product-copy·参考入库] 商品文案:只留前三主张第四起疑
- [product-copy·参考入库] 用使用次数单位不用标准量
- [product-copy·参考入库] 小单位显精度
- [product-description-writer·参考入库] 商品描述:先收规格事实查缺口
- [product-description-writer·参考入库] 买家与主利益
- [product-description-writer·参考入库] 首句结果导向
- [product-description-writer·参考入库] 不编造
- [product-shots-detail-page·参考入库] 亚马逊A+八模块:主图锚点
- [product-shots-detail-page·参考入库] 比例严格
- [product-shots-detail-page·参考入库] 移动端外5%裁切安全区
- [product-shots-detail-page·参考入库] 字号下限
- [shopify-product-page·参考入库] 商品页审计:真值表先行
- [shopify-product-page·参考入库] 主张政策价格变体证据缺口
- [shopify-product-page·参考入库] 真实引言与转述分开
- [snack-ecommerce-detail-page·参考入库] 详情页策划:品类画像先行
- [snack-ecommerce-detail-page·参考入库] 消费者与竞品分析必做
- [snack-ecommerce-detail-page·参考入库] FBE卖点转换
- [snack-ecommerce-detail-page·参考入库] 逐屏文案画面设计理由
- [variant-copy-scaler·参考入库] 变体文案:共享核心与薄变体层约80/20
- [variant-copy-scaler·参考入库] 索引策略先定
- [variant-copy-scaler·参考入库] 99%共享页不独立存在

## 输出与验收
- 输出模板：电商单：保本测算输入出处与费率核实日期｜选品评分｜listing 检查｜投放对保本线｜漏斗断点｜退货分母。
- 验收：含退货全成本；卖点指回商品事实；团购电商不混加；改价调投待批。
- 结论前置按门店/平台分开写，审批项单独列事项、金额、选项。
