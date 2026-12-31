# description 词面重叠预检报告

方法：58个description两两配对共1653对，去掉「何时用/何时不用」等套话与super-* id后，中文二字组Jaccard相似度。静态预检，未实测路由。

## 重叠最高的20对

- 0.498 super-reviews-food vs super-reviews-party
- 0.410 super-livestream-food vs super-livestream-party
- 0.310 super-xiaohongshu-creator vs super-xiaohongshu-store
- 0.292 super-diagnosis-food vs super-diagnosis-party
- 0.286 super-diagnosis-party vs super-reviews-party
- 0.272 super-image-dish vs super-image-poster
- 0.261 super-diagnosis-party vs super-livestream-party
- 0.229 super-data vs super-space-dashboard
- 0.229 super-douyin-content vs super-douyin-laike
- 0.229 super-livestream-party vs super-reviews-party
- 0.220 super-ads-benditui vs super-ads-tuiguangtong
- 0.196 super-douyin-content vs super-xiaohongshu-creator
- 0.183 super-douyin-laike vs super-meituan
- 0.183 super-diagnosis-food vs super-reviews-party
- 0.181 super-diagnosis-food vs super-reviews-food
- 0.179 super-diagnosis-food vs super-livestream-food
- 0.172 super-review vs super-skill-engineering
- 0.168 super-diagnosis-party vs super-reviews-food
- 0.161 super-ads-tuiguangtong vs super-ecommerce
- 0.160 super-diagnosis-food vs super-livestream-party

## 判断与处理
- 最高两对是58版成对拆细入口（餐饮/PARTYKING评价0.50、直播0.41），流程同构导致词面重叠高，但description首句以门店实体名区分（苏杭汇/江南公社/海屿季/芝小官 vs PARTYKING星悦里/钜潮荟），且互指对方；已再加区分词：评价加「菜品口味/服务/环境」vs「场馆体验/预约意向」，直播加「团购套餐货盘」vs「门票时段与体验项目」。
- 其余成对拆细（小红书0.30、作图0.27、诊断0.29）同理靠实体/交付物区分，description均含互指。
- 非成对最高为 super-data vs super-space-dashboard 0.22、本地推vs推广通0.22、抖音内容vs来客0.22，均已在description写清边界互指。
- 结论：无须再改名或合并；实测时重点盯成对入口混淆对计数，若混淆集中再改触发词。

## 记账四数（待实测回填）

| 入口 | 首选命中 | 混淆对 | 多调 | 弃权正确 |
|---|---|---|---|---|
| super-3d |  |  |  |  |
| super-ads-analytics |  |  |  |  |
| super-ads-benditui |  |  |  |  |
| super-ads-creative |  |  |  |  |
| super-ads-tuiguangtong |  |  |  |  |
| super-ai-tools |  |  |  |  |
| super-audio |  |  |  |  |
| super-automation |  |  |  |  |
| super-brand |  |  |  |  |
| super-business |  |  |  |  |
| super-campaign |  |  |  |  |
| super-competitor-hotspot |  |  |  |  |
| super-competitor-rank |  |  |  |  |
| super-copy |  |  |  |  |
| super-creator |  |  |  |  |
| super-crm |  |  |  |  |
| super-data |  |  |  |  |
| super-data-collect |  |  |  |  |
| super-deals |  |  |  |  |
| super-diagnosis-food |  |  |  |  |
| super-diagnosis-party |  |  |  |  |
| super-documents |  |  |  |  |
| super-douyin-content |  |  |  |  |
| super-douyin-laike |  |  |  |  |
| super-ecommerce |  |  |  |  |
| super-engineering |  |  |  |  |
| super-feishu-write |  |  |  |  |
| super-hooks |  |  |  |  |
| super-image-dish |  |  |  |  |
| super-image-poster |  |  |  |  |
| super-learning |  |  |  |  |
| super-life |  |  |  |  |
| super-livestream-food |  |  |  |  |
| super-livestream-party |  |  |  |  |
| super-meituan |  |  |  |  |
| super-memory |  |  |  |  |
| super-orchestration |  |  |  |  |
| super-persona |  |  |  |  |
| super-platform-rules |  |  |  |  |
| super-research |  |  |  |  |
| super-review |  |  |  |  |
| super-reviews-food |  |  |  |  |
| super-reviews-party |  |  |  |  |
| super-safety |  |  |  |  |
| super-script |  |  |  |  |
| super-seo |  |  |  |  |
| super-skill-engineering |  |  |  |  |
| super-social |  |  |  |  |
| super-space-dashboard |  |  |  |  |
| super-ugc |  |  |  |  |
| super-uiux |  |  |  |  |
| super-video-assemble |  |  |  |  |
| super-video-gen |  |  |  |  |
| super-video-subtitle |  |  |  |  |
| super-web |  |  |  |  |
| super-wechat |  |  |  |  |
| super-xiaohongshu-creator |  |  |  |  |
| super-xiaohongshu-store |  |  |  |  |
