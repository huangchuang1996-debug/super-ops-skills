# quarks / rapier / anatomy 子文件增量（super-3d references/12）

> E 组第二轮补透，2026-12-31。承接 10 号 §3–§5（三件选型），本文件补子文件级参数槽位、包结构、输入输出、失败返工与 Anatomy 官方仓钉死。只登记不运行：不装本体、不复制代码。入口不变，SKILL.md 本轮不改。

## 1. three.quarks（Alchemist0823/three.quarks，MIT）

亲读：根目录清单（packages/assets/scripts、LICENSE、README.md、CHANGELOG.md、DEVELOPMENT_GUIDE.md、package.json）、README 全文。LICENSE 原文未逐字打开，依据仓库标签 MIT + README License 段。

### 1.1 包结构（monorepo，README Packages 表）

| 包 | 定位 | 六店口径 |
|---|---|---|
| three.quarks | 主包：批渲染、着色器、完整 VFX 工具 | 评估位 |
| quarks.core | 框架无关核心：数学/行为/发射器形状/函数，零依赖 | 只借概念时看此包 |
| quarks.r3f | React Three Fiber 声明式组件（QuarksProvider/ParticleSystem） | React 页评估位 |
| quarks.nodes | 实验节点系统/WebGPU compute | 实验件，不进交付链 |
| quarks.examples / playground | 示例/沙盒 | 只读参考 |
| three.quarks-editor | 可视编辑器（WYSIWYG，JSON 导出） | 调参评估，导出 JSON 入仓登记 |

另：可导入 Unity Shuriken 粒子系统；WebGPU 路径 three.quarks/webgpu 与 WebGL 版共享粒子系统/行为/发射器/JSON 效果，只换批渲染器，基于 TSL 节点材质，可跑 WebGPU 后端与 WebGL2 回退。

### 1.2 参数槽位表

| 槽位 | 取值/形态 | 纪律 |
|---|---|---|
| BatchedRenderer | 全场景粒子批渲染管理器，scene.add 后每帧 update(delta) | 多发射器压少量 draw call；进视频须固定种子+单时钟逐帧 seek（10 号确定性口径） |
| ParticleSystem.duration / looping | 时长/循环 | 庆祝爆发非循环、氛围光尘循环，写明 |
| startLife / startSpeed / startSize | ConstantValue 定值或 IntervalValue 区间随机 | 区间随机必须固定种子才可复现 |
| startColor | ConstantColor（Vector4 RGBA） | 品牌色对表，不临场调色 |
| maxParticle | 粒子上限 | 先小样压测，移动端降级减量 |
| emissionOverTime | 发射速率（ConstantValue） | 与 maxParticle/startLife 三者联算同屏量 |
| shape 发射器 | Point/Sphere/Hemisphere/Cone/Circle/Mesh Surface/Grid；Cone 例 angle/radius，Sphere 例 radius/thickness（r3f 例口径） | 火花用 Cone、爆炸用 Sphere、落点标点用 Point，形态先于参数 |
| renderMode | BillBoard 相机朝向 / StretchedBillBoard 速度对齐 / Mesh 几何粒子 / Trail 拖尾带 | 蒸汽感禁用粒子冒充实拍（10 号红线） |
| material | MeshBasicMaterial（无光）/ MeshStandardMaterial（PBR）/ 混合模式/纹理图集 | 贴图权利先核，透明排序抽帧查 |
| behaviors | 颜色/尺寸/旋转随生命周期、力场、轨道运动、纹理动画、子发射器、插件自定义；曲线例 SizeOverLife+PiecewiseBezier/Bezier | 配方按「发射形态→初速分布→生命周期曲线→力场→混合」五段写 |
| WebGPU target | desktop 全保真 / mobile 省电（软粒子默认关、缓冲更小）/ auto；softParticles、colorSpaceMode（webgl-compatible 默认/linear）、halfFloat 等子槽位 | WebGL 与 WebGPU 半透明叠加观感有差，交付前同机对比抽帧 |
| QuarksLoader / QuarksUtil | JSON 效果加载、clone 多实例、setAutoDestroy、play | 编辑器 JSON 与代码配方二选一登记版本，不双轨漂移 |

输入：粒子配方（代码或编辑器 JSON）+ 贴图。输出：实时网页 VFX 或逐帧渲染的视频层。失败返工：粒子数失控掉帧→降 maxParticle/emissionOverTime 或换 mobile target；透明排序穿帮→查混合模式与 renderOrder；seek 不可复现→固定种子与时钟，仍不可复现则只作网页实时层不进视频交付。六店：PARTYKING 庆祝火花/抽奖爆发、海屿季氛围光尘作 ambient/标点层；菜品蒸汽油花禁冒充。

## 2. Rapier（pmndrs/react-three-rapier MIT + dimforge/rapier Apache-2.0）

亲读：封装仓根目录（packages/demo、LICENSE、readme.md 符号链接、package.json）、README 全文（Physics/RigidBody/自动碰撞体/碰撞体组件/实例化/调试/施力/碰撞事件/接触力/传感器/时间步/关节六型/高级 hooks/手动步进/快照）；本体仓根目录（crates/bindings/examples2d/3d、LICENSE、ARCHITECTURE.md、Cargo.toml）、README 全文。两仓 LICENSE 原文均未逐字打开，依据仓库标签。

### 2.1 版本配对与本体结构

- 封装 v2 对 @react-three/fiber v9 + React 19；React 18 用封装 v1 + fiber v8（README 头部明示，装机先核项目 React 版本）。
- 本体 dimforge/rapier：Rust 2D/3D 物理引擎，crate 面 rapier2d/rapier3d/rapier2d-f64/rapier3d-f64；bindings 下 C/C++、TypeScript（JS/WASM）、Python、Bevy 等绑定；官方称 forever free and open-source，许可 Apache-2.0。性能槽位：SIMD 批求解常开，parallel 特性开多线程（Apple silicon/Intel 混合架构须设专用线程池，README 明示）。
- 封装是 Rapier WASM 的声明式包装，Physics 组件为物理世界根，懒初始化须包 Suspense。

### 2.2 参数槽位表

| 槽位 | 取值/形态 | 纪律 |
|---|---|---|
| Physics gravity / interpolation / colliders / debug / timeStep / updateLoop | 重力向量、插值开关、全局自动碰撞体默认、碰撞体可视调试、时间步、独立循环 | debug 只在调参期开，交付关 |
| timeStep | 默认固定 60fps（1/60）；可设 1/30；"vary" 跟帧 delta | vary 官方明示可能不稳且不完全确定，视频交付禁用 vary |
| RigidBody colliders | cuboid 包围盒 / ball 包围球 / trimesh 网格 / hull 凸包 / false 关自动 | 能简则简：盒/球优先，trimesh/hull 须复核生成结果；重心居中防插值异常 |
| 手工碰撞体 | Ball/Cuboid/Capsule 等组件 + args 尺寸 + position 偏移，可复合 | 复杂形状用复合简化体，不上全网格 |
| InstancedRigidBodies | 包单个 InstancedMesh，每实例一刚体；instances 数组给初始位姿（key/position/rotation），colliderNodes 给复合体 | 大量同构掉落堆叠用；初始位姿随机必须固定种子 |
| 施力 API（ref） | applyImpulse 一次推 / addForce 持续力 / applyTorqueImpulse / addTorque；vec3/quat/euler 转换助手 | 冲量与持续力分清，交付前抽查穿模/抖动/堆叠不稳 |
| 碰撞事件 | onCollisionEnter/Exit、onSleep/onWake；payload 含 target/other/manifold/flipped | 事件只作触发标点，不作抽奖结果判定 |
| 碰撞/求解组 | collisionGroups/solverGroups 位掩码，interactionGroups(所属组, 交互组) 助手，组号 0–15；双向匹配才生效，默认全组互通 | 一向匹配被忽略是常见坑，登记组表 |
| 接触力事件 | onContactForce，payload totalForce/totalForceMagnitude/maxForceDirection/maxForceMagnitude | 做撞击强度标点（音效/火花）时用 |
| 传感器 sensor | 不产生接触点、不受力，onIntersectionEnter/Exit |  goal 区/触发区用，不当实体墙 |
| 关节六型（hooks） | Fixed 固定 / Spherical 球窝 / Revolute 铰链（轴不可为零向量）/ Prismatic 滑动 / Rope 限距 / Spring 弹簧（restLength/stiffness/damping） | 门/轮用 Revolute，价签牌翻倒连锁先小样验 |
| 高级 hooks | useRapier（world/rapier/step 手动步进）、useBefore/AfterPhysicsStep、useFilterContactPair（COMPUTE_IMPULSE/EMPTY/null，首个非 null 胜）、useFilterIntersectionPair（首个 false 阻断） | 步进中不可直读刚体属性（Rust 别名错误），须 before 步缓存；单向平台类需求才上 |
| 快照 | world.takeSnapshot() 序列化 Uint8Array，restoreSnapshot 还原 | 还原世界须与快照完全同构同创建序，否则刚体错位；视频交付以逐帧状态录制为准 |

输入：场景网格+刚体/碰撞体配方+初始状态。输出：逐帧位姿（网页实时或录制后渲染视频）。失败返工：穿模→简化碰撞体/减小时间步；抖动→查插值与重心；堆叠不稳→降同屏动态刚体数或降级关键帧；结果不可复现→固定时间步+种子+初始状态，禁用 vary。六店：食材掉落堆叠、扭蛋滚落、价签翻倒等「碰撞结果即看点」才上物理，入场弹跳用弹簧缓动。

## 3. Anatomy Reveal 官方仓钉死

亲读：annnguyentt/anatomy-reveal-skill 根目录（demo/references/scripts/template、LICENSE、README.md、SKILL.md、THIRD_PARTY_NOTICES.md）、README 全文。SKILL.md 与 references/ 子文件、THIRD_PARTY_NOTICES.md 原文未逐字打开。

- 官方仓结论：找到。annnguyentt/anatomy-reveal-skill，MIT（仓库标签+README Licence 段）；template/kit 源自 Anatomy（MIT），细节在 THIRD_PARTY_NOTICES.md（未亲读，装机前补）。注意 10 号已登记：无 -skill 后缀的同名地址是 404，不要用错。作者请求使用/改编时给 credit（README Credit 段），属礼节请求非许可条件，登记照做。
- 形态：agent skill 不是库。输入照片或仅名称；按真实尺寸把实物建成等距解剖图（许多小而真实的凸多边形零件、墨线纸面），不描图。示例双锅炉意式机 82 零件。
- 输出双件：①交互拆解页（拖拽旋转、悬停拆解、按键操作功能）；②reveal 影片 MP4 30fps，9:16 1080×1920 默认 / 4:5 1080×1350 / 1:1 1080×1080 / 16:9 1920×1080，默认 10s、范围 3–60s；节奏入场翻滚→细节特写→功能演示→爆炸展开→snap 复原，自适应运动模糊，白纸底。
- 环境槽位：Node.js 20+、Chrome/Chromium/Edge（找不到设 CHROME_PATH）、ffmpeg、ImageMagick 7（magick）。
- 手工流水线槽位（只登记）：scripts/new-project.mjs 脚手架 → object/test-page.mjs --light 裸测页 → object/build.mjs（+--light）出 figure.html → motion/build.mjs --duration/--ratio 出 motion.html → npm run check（五视角扫爆炸+逐帧查零件穿插）→ npm run render（自适应运动模糊帧至 out/blur/）→ npm run encode（out/film.mp4）。改物编辑 object/geometry.mjs、object/film.mjs、motion/timeline.mjs。
- 失败返工：零件穿插→check 报错先修几何/层距不硬渲染；零件数与事实不符→回事实表改清单；概念示意冒充真实结构→明示示意图。六店：套餐构成拆解、PARTYKING 设施构成、芝小官锅具/食材结构讲解自建等距零件图，零件数量对事实表，不借品牌产品外观商用。

## 4. 未核项与路线

- 三件 LICENSE 原文逐字（quarks LICENSE、封装 LICENSE、本体 LICENSE、anatomy LICENSE+THIRD_PARTY_NOTICES.md）：装机/借机制前打开复核版权行与第三方件。
- quarks packages 子包各自 README 与 quarks.art 文档站：需要具体行为参数时再读，不凭主 README 猜默认值。
- Rapier API Docs（pmndrs.github.io）与 rapier.rs 用户指南：具体 prop 全表装机时核，README 只给核心概念。
- Anatomy SKILL.md 全文与 references/（inputs/objects/building/shots/look）：真要自建时逐篇亲读，本轮只钉仓与流水线槽位。

## 积木来源

- Alchemist0823/three.quarks（MIT）：亲读根目录与 README 全文，摘包结构/槽位重写。
- pmndrs/react-three-rapier（MIT）+ dimforge/rapier（Apache-2.0）：亲读两仓根目录与 README 全文，摘配对/槽位重写。
- annnguyentt/anatomy-reveal-skill（MIT，template/kit 源自 Anatomy MIT）：亲读根目录与 README 全文，摘流水线槽位重写，未安装、未运行。
