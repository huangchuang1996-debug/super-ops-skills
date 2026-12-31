# React / Next / Vue 前端库

## React 通用
- 派生状态不存状态；组合（children/插槽/复合组件）胜配置式巨组件；列表 key 稳定唯一不用下标（顺序会变时）；错误边界分层。
- 组合模式（Vercel）：避免布尔 prop 爆炸、复合组件、状态提升与上下文、React 19 API 按需。
- 性能：先剖析（火焰图 >16ms 组件为嫌疑）、隔离 ticking 状态、memo+稳定回调、行组件窄 props、重渲染延迟/折叠、派生计算移出渲染。
- 状态三选：服务端状态 TanStack Query（queryKey 层级、staleTime 与 gcTime 分开、enabled 门控依赖查询、失效与乐观更新）；原子状态 Jotai（派生原子替选择器、可写派生封装逻辑）；轻量 store Zustand（selector 取最小、get 不订阅读、slice 切分）。
- Apollo Client 见工程后端库 GraphQL 节。

## Next.js
- 文件约定、RSC 边界（默认服务端组件，'use client' 只在需要交互处）、异步 API、元数据与 OG 图、图片字体优化、打包；App Router 流式与 Suspense 边界、并行路由、数据就近获取、SSR/SSG 选型；水合错误与运行时选择排查。

## Vue 3
- Composition API + script setup + TS 为标准；先确认架构与组件边界再写；响应式单一事实源、props 下 events 上、按职责拆分。
- 子域：JSX 差异（class 非 className）、Options API 旧码维护（生命周期不用箭头函数）、Pinia store（setup store 全返回、解构保响应式用 storeToRefs、临时筛选状态入 URL）、Router 守卫与生命周期、测试（Vitest+Vue Test Utils+Playwright）、调试指南（响应式/computed/watch/props/插槽/Teleport 等 140 参考登记按症状查）、VueUse 组合函数目录（状态/元素/浏览器/传感器/网络/动画按需取，不整包引）、可适配 composable（MaybeRef/MaybeRefOrGetter+toValue 归一输入）。
- GSAP 在 Vue/Svelte 的生命周期与清理见动画库。

## 组件与主题底座
- shadcn/ui：安装序（地基先行）、语义 token 定制、表单/数据表/导航/弹窗配方、Radix Select 空串与 Hook Form 空值坑、Lucide 按需引。
- Tailwind v4 主题：@theme inline CSS 变量四步架构、语义命名（--primary 非 --blue-500）、前景背景成对、深色切换、18 坑清单；对比度正文 4.5:1/大字 3:1/UI 3:1。
- CJK 排版：中文/日文/韩文行高、标点、断行与标准映射，参考文件按语种加载。
- 微前端（登记）：模块联邦与 single-spa 选型、共享依赖去重、团队自治边界；大应用才值得。

## 来源技能索引（21，亲读 SKILL.md 后融合，账本 09-design-eng.tsv）

- `cjk-layout`（参考融合）
- `create-adaptable-composable`（参考融合）
- `hyper-elements`（参考融合）
- `jotai-pro`（参考融合）
- `micro-frontends-pro`（参考融合）
- `next-best-practices`（参考融合）
- `nextjs-app-router-patterns`（参考融合）
- `react-navigation`（参考融合）
- `react-pro`（参考融合）
- `react-query-pro`（参考融合）
- `shadcn-ui`（参考融合）
- `tailwind-theme-builder`（参考融合）
- `vue-best-practices`（参考融合）
- `vue-debug-guides`（参考融合）
- `vue-jsx-best-practices`（参考融合）
- `vue-options-api-best-practices`（参考融合）
- `vue-pinia-best-practices`（参考融合）
- `vue-router-best-practices`（参考融合）
- `vue-testing-best-practices`（参考融合）
- `vueuse-functions`（参考融合）
- `zustand-pro`（参考融合）
