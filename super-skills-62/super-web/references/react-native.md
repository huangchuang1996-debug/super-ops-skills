# React Native 库

## 选型与迁移评估
- 先定产品范围与证据模式：盘 iOS/Android 现状、选路径（全量/棕地增量/不迁）、定代表性检查点、用经济学验（成本/收益/风险）再承诺。
- 棕地迁移：@callstack/react-native-brownfield、XCFramework/AAR 打包、原生集成步骤、路径选择门先行。
- 升级：rn-diff-purge 模板 diff、依赖与原生配置（CocoaPods/Gradle）同步、双平台构建验证；Expo SDK 升级参考。

## 架构与性能
- Expo 优先（OTA、托管原生）、FlashList 替 FlatList、组件 memo、离线同步、原生模块边界。
- 性能序：列表 FPS 与重渲染（关键）> 包体（基线对照、barrel 导出与代码分割、Hermes mmap）> TTI > 原生性能；验证给前后数（FPS/TTI/包体）不给感觉。
- 规则集（Vercel RN）：动画派生值与手势、导航、UI 模式、状态、渲染、monorepo、配置分级登记按需查。
- 导航：栈/标签/抽屉、header、底部弹层、安全区与 insets；新应用优先 Static API，旧应用随现有风格。
- 库脚手架：create-react-native-library、Turbo Module 本地模块与 Expo 示例应用；先查当前选项再脚手架。
- TV（登记）：焦点/D-pad 导航、10 英尺 UI、低内存性能、播放与 DRM、无障碍清单。
- 原生侧（Android/iOS）见工程移动库；3D（R3F）登记转 super-3d。

## 来源技能索引（8，亲读 SKILL.md 后融合，账本 09-design-eng.tsv）

- `assess-react-native-migration`（参考融合）
- `create-react-native-library`（参考融合）
- `react-native-architecture`（参考融合）
- `react-native-best-practices`（参考融合）
- `react-native-brownfield-migration`（参考融合）
- `react-native-tv-best-practices`（参考融合）
- `upgrading-react-native`（参考融合）
- `vercel-react-native-skills`（参考融合）
