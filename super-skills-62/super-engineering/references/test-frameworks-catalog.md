# 测试框架目录（37 个框架技能合并）

原技能多为同模板（核心模式+云端 TestMu/LambdaTest 推广段）。融合处置：框架专属原子保留在本目录，云端推广段一律剔除（不付费、不登录、不上传 APK/凭据），本体合并淘汰。选框架只看项目已有栈，不为用新框架迁移。

## 通用原子（所有框架共享，只留一份）
- 定位优先级：角色/标签/文本 > test-id > CSS > XPath；定位须唯一匹配。
- 等待：等条件（可见/可点/文本出现）不用固定 sleep；E2E 禁 networkidle 与 force click 糊弄。
- 隔离：每测独立数据/账号/存储；并行不共享可变状态；失败留截图+日志+trace。
- 结构：Page Object/Step 封装页面动作，断言留在测试层；数据驱动用参数化而非复制用例。
- 云真机：仅登记，须机主批准付费与上传后才可用，默认本地/模拟器。

## Web E2E / 组件
| 框架 | 语言 | 独有原子 | 备注 |
|---|---|---|---|
| Cypress | JS/TS | cy.intercept 网络桩、组件测试与 E2E 同工具、时间旅行调试；查 API 先查官方文档 /llm 段不臆测 | 本地优先保留 |
| Playwright | JS/TS/Py | role/label 定位、web-first 断言自动等待、trace viewer、网络路由桩 | 本地优先保留 |
| Selenium | 多语言 | WebDriver 协议、显式等待、Page Object、多语言绑定 | 脚本 scaffold 未审 |
| Selenide | Java | 流式 API、自带等待与截图、条件断言 | 与 Selenium 重叠 |
| TestCafe | JS/TS | 无 WebDriver、Selector+ClientFunction、Page Model | 小众 |
| Capybara | Ruby | DSL 模拟用户、within 作用域、RSpec 集成 | Ruby 项目专用 |

## 单元 / 组件（按语言）
| 框架 | 独有原子 |
|---|---|
| Jest | mock/spy、快照（慎用：大快照无人审）、Testing Library 组件测 |
| Vitest | vi.mock、源码内测试、与 Vite 同配置；Jest 迁移面小 |
| Mocha+Chai+Sinon | 断言库与 mock 库分离组装 |
| Jasmine | spy 与异步 done 模式，老项目维护 |
| pytest | fixture 作用域、conftest 共享、parametrize、marker 分组 |
| Python unittest | 标准库零依赖、subTest 参数化、discover |
| JUnit 5 | 参数化源、嵌套测试、Mockito、生命周期注解 |
| TestNG | 分组、DataProvider、XML 套件、并行与监听器 |
| NUnit | 约束模型 Assert.That、Moq、分类过滤 |
| MSTest | 数据驱动、TestCategory、生命周期 |
| xUnit.net | Theory 参数化、IClassFixture 共享上下文 |
| RSpec | matcher 全家、let/hooks、stub/mock |
| Test::Unit | Ruby 标准库、testrb 自动发现 |
| PHPUnit | 数据提供者、group、phpunit.xml 套件与覆盖 |
| Behat / Behave / SpecFlow / Reqnroll / Gauge / Robot / Serenity | BDD：Gherkin 场景+步骤绑定+hooks；Serenity 加 Screenplay 与活文档报告；Robot 关键字驱动+RequestsLibrary API 测。仅当业务方真读场景文件时才值得 |
| Codeception | PHP 验收 Cest、Actor 方法、Step Object |

## 移动端
| 框架 | 独有原子 |
|---|---|
| Appium | 跨平台 WebDriver、desired capabilities、定位策略、手势；真机超时 30s+ |
| Espresso | Android 原生、ViewMatcher/Action/Assertion、IdlingResource 等异步 |
| Detox | RN 灰盒、matcher/action/expectation、设备控制 |
| Flutter testing | Widget test、Finder、Golden 视觉回归、integration test |
| flutter/espresso/detox 云段 | 剔除：上传 APK 到云真机属付费+外发，须批准 |

## 框架迁移
- 先识别源/目标框架与语言，再按映射表换：定位器、等待、断言、mock、配置五面逐项对照；迁移后同批用例双跑对照结果，不只看能跑通。
- Cypress↔Playwright↔Selenium↔Puppeteer 映射为主要路径；其余小众迁移按通用原子手工对照。

## 淘汰说明
- 上表框架本体技能合并淘汰：原子已入本目录，重复的云推广与模板段删除。项目真用某框架时，按本目录+官方文档现查，不复活整技能。

## 来源技能索引（37，亲读 SKILL.md 后融合，账本 09-design-eng.tsv）

- `appium-skill`（合并淘汰（原子保留））
- `behat-skill`（合并淘汰（原子保留））
- `behave-skill`（参考融合）
- `capybara-skill`（合并淘汰（原子保留））
- `codeception-skill`（合并淘汰（原子保留））
- `cypress-docs`（参考融合）
- `cypress-skill`（参考融合）
- `debug-skill`（参考融合）
- `detox-skill`（合并淘汰（原子保留））
- `electron-drive-skill`（参考融合）
- `espresso-skill`（合并淘汰（原子保留））
- `flutter-testing-skill`（参考融合）
- `gauge-skill`（合并淘汰（原子保留））
- `ios-simulator-skill`（参考融合）
- `jasmine-skill`（合并淘汰（原子保留））
- `jest-skill`（参考融合）
- `junit-5-skill`（合并淘汰（原子保留））
- `mocha-skill`（合并淘汰（原子保留））
- `mstest-skill`（合并淘汰（原子保留））
- `nunit-skill`（合并淘汰（原子保留））
- `phpunit-skill`（合并淘汰（原子保留））
- `playwright-patterns-skill`（参考融合）
- `pytest-skill`（参考融合）
- `reqnroll-skill`（合并淘汰（原子保留））
- `robot-framework-skill`（参考融合）
- `rspec-skill`（合并淘汰（原子保留））
- `selenide-skill`（合并淘汰（原子保留））
- `selenium-skill`（参考融合）
- `serenity-bdd-skill`（合并淘汰（原子保留））
- `specflow-skill`（合并淘汰（原子保留））
- `test-framework-migration-skill`（参考融合）
- `testcafe-skill`（参考融合）
- `testng-skill`（合并淘汰（原子保留））
- `testunit-skill`（合并淘汰（原子保留））
- `unittest-skill`（合并淘汰（原子保留））
- `vitest-skill`（合并淘汰（原子保留））
- `xunit-skill`（合并淘汰（原子保留））
