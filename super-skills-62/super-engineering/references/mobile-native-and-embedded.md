# 移动原生与设备库

## Android 原生
- 项目评估与必需文件清单、Gradle 配置（JVM 内存按规模 2048/4096/8192m）、依赖声明、构建变体与 flavor。
- Material Design 3、Kotlin/Compose、8dp 间距栅格、48dp 最小触控、正文对比 4.5:1/大字 3:1、自适应屏幕、动效系统、性能与稳定性、无障碍参考集。
- Kotlin 协程：结构化并发、异常处理、Flow 冷流、测试；Java→Kotlin 转换保 git 历史两阶段（先改名后换内容）、框架适配（Dagger/Hilt 等）清单。

## iOS 原生
- UIKit/SwiftUI 布局、字阶、色彩、无障碍、导航、隐私权限清单；触控 ≥44pt、安全区、主行动拇指区、对比 4.5:1/3:1。
- Swift 并发：UI 状态 @MainActor、共享可变状态入 actor、Sendable 优先不可变值与显式边界、Swift 6 迁移验证环（登记，v2 淘汰候选但原子保留）。
- 模拟器驱动：构建/启动/按无障碍标签点按输入/截图视觉 diff/权限与状态脚本群（46 脚本未审，见脚本登记，不推荐直接运行；先审后用）。

## 跨平台与上架
- React Native 架构原子已分流 super-web/references/react-native.md。
- 移动运营：小步频繁发布、灰度 1%→5%→25% 须有人盯闸门与叫停标准、崩溃监控、推送协调；文中数字（包体<150MB、冷启<2s 等）无出处，只作参考不作验收线。
- App Store 预检：按应用类型加载拒审清单、拉元数据 JSON 逐条查、报告分拒审/警告/通过、自动修复后复验；依赖 asc CLI 与账号权限，须机主操作登录类步骤。

## 登记不融合
- 嵌入式/IoT（ESP32/STM32/传感器看板）：与六店线上无关，仅登记选型法（MCU/工具链/数据去向/MVP 分期）。

## 来源技能索引（8，亲读 SKILL.md 后融合，账本 09-design-eng.tsv）

- `android-native-dev`（参考融合）
- `apollo-kotlin`（参考融合）
- `app-store-preflight-skills`（参考融合）
- `ios-application-dev`（参考融合）
- `kotlin-coroutines-expert`（参考融合）
- `kotlin-tooling-java-to-kotlin`（参考融合）
- `mobile-app-operations`（参考融合）
- `swift-concurrency`（参考融合（v2淘汰候选救回））
