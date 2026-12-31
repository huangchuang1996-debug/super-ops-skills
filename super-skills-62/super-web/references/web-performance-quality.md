# 站点性能与质量审计库

## 核心指标（阈值）
| 指标 | 好 | 需改进 | 差 |
|---|---|---|---|
| LCP | ≤2.5s | 2.5-4s | >4s |
| INP | ≤200ms | 200-500ms | >500ms |
| CLS | ≤0.1 | 0.1-0.25 | >0.25 |
| TTFB | <800ms | — | — |
- 先测后优：字段数据（CrUX/RUM）定问题、实验室（Lighthouse/DevTools）定位；LCP 元素先识别再优化（图优先加载、字体策略、服务端响应）。
- 预算参考：页面总重 <1.5MB、JS 压缩 <300KB（按目标网络校准，不作死线）；关键渲染路径、资源提示、图片格式与响应式、字体子集与预载。
- 预渲染投机（Speculation Rules）：每预渲染约一次整页加载，范围须收窄并排除登出/结账；Chromium 专属渐进增强。

## 质量审计（证据型）
- 五面：性能、无障碍、SEO、最佳实践、agent 可浏览性；问题给文件行号、影响、实测证据、严重度排序；未测明说。
- 上线检查（launch-check）：被动查活站安全（页面 JS 露密钥、Supabase 服务键等只报告不外传）、四面 0-100 评分；脚本未审登记，运行前先读且只查自有站。
- Chrome DevTools MCP 登记：性能/网络/调试工具，未安装不假设可用。

## 离线与后台
- Service Worker：根路径注册控全站、Cache API 版本命名与激活清旧、策略四式（cache-first 不变资产/network-first 新鲜数据/stale-while-revalidate/仅网络）、更新流提示不强刷。
- Web Workers：专用/共享、消息协议 {type,payload}、Transferable 零拷贝移交 ArrayBuffer、启动 10-50ms 故复用池化、主线程只留交互。
- WordPress 运维与性能见工程运维库（wp 两件分流登记）。

## 来源技能索引（8，亲读 SKILL.md 后融合，账本 09-design-eng.tsv）

- `core-web-vitals`（参考融合）
- `launch-check`（参考融合）
- `performance`（参考融合）
- `react-component-performance`（参考融合）
- `service-worker-pro`（参考融合）
- `web-quality-audit`（核心融合）
- `web-workers-pro`（参考融合）
- `website-audit`（参考融合）
