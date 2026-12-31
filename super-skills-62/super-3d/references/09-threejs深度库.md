# Three.js 深度库（super-3d references/09）

> 来源提炼（2026-12-31 核）：mrdoob/three.js 仓库与 Wiki Migration Guide（187→188 原文）、r188 发布说明、threejs.org GLTFLoader 文档、R3F 官方文档（pmndrs）；背景见 build/code-video-10-deep-dive.md（r188、约123.5k星、MIT 登记）。本地旧技能亲读：threejs-animation、threejs-game-director、webgpu-threejs-tsl、react-three-fiber、media2threejs（清单见文末）。未安装、未运行、未登录、未付费；许可证只登记。编号 09 按任务指定，现目录 07/08 缺位待主线补位，不自行改号。

## 1. 选型判据（先判再动手）

| 需求 | 首选 | 不选/改走 |
|---|---|---|
| 网页实时 3D：菜品转台、场馆漫游、粒子背景、滚动叙事 | Three.js WebGLRenderer | 只需静态图→Blender 渲染（05）；只需 2D 动效→GSAP/Lottie（video-gen/15、18） |
| 大量同构物件、GPU 计算粒子、节点材质定制 | WebGPURenderer + TSL（需回退方案） | 目标机型 WebGPU 支持未核→先 WebGL2，TSL 只登记 |
| 写实光影、离线高质量出片、复杂建模 | Blender（05） | Three 不做路径追踪级写实，硬凑必假 |
| React 应用内 3D 且状态驱动 | R3F + drei | 单页展示/出片脚本→原生 Three，少一层依赖 |
| 参考图/视频重建可编辑场景 | media2threejs 程序化路线 | 不冒充 NeRF/高斯泼溅/自动抽网格（见 §10） |
| 游戏化互动（抽奖 3D 转盘、探店小游戏） | Three + game-director 总控清单 | sibling 九技能本机未装，只用清单不称已加载 |

- 判据顺序：交付形态（网页交互/视频帧/静图）→ 资产来源（GLB 现成/程序化/生成）→ 目标设备性能 → 是否需 React。任一未核（设备、资产版权、模型真实性）先标待核，不默认。
- 菜品/场馆真实性红线：3D 模型是示意不是实拍，画面须标注或与实拍混剪时可辨；价格/菜名/店名文字走代码层后期，不烘进模型贴图冒充实景。

## 2. 安装与环境（只登记，装机先确认）

| 项 | 口径 |
|---|---|
| 包名/版本 | npm `three`，r188 = `three@0.188.0`（2026-12-21 发布，发布说明核）；rNNN 非 semver，minor 可破坏 |
| 类型 | `@types/three` minor 与 three 对齐，同版钉死 |
| 入口 | `three` 核心；`three/addons/*`（映射 examples/jsm，路径带 `.js`）；`three/webgpu` WebGPURenderer+节点材质；`three/tsl` TSL 函数 |
| 无打包 | importmap 钉死同一版本两条 URL（three + three/addons/）；WebGPU 还须映射 three/webgpu、three/tsl 四键齐全 |
| CDN 单文件 | 靠联网拉取，离线即坏，不称完全自包含；交付注明需联网或经确认本地化 |
| 本机状态 | 本机未预装 three/react 依赖（旧技能补注登记）；装包、Playwright 验收均须机主确认，不自装不联网下载 |
| 浏览器 | WebGL2 为基线（WebGL1 已移除）；WebGPU 需支持的浏览器/GPU，云端无 GPU 不保证可渲染验证 |
| 升级纪律 | 跨版先读 Migration Guide，官方建议老项目以 10 版为步进（弃用警告保留 10 版）；升级后跑最小样片回归再批量 |

## 3. r188 迁移要点（187→188，原文提炼）

| 变化 | 影响与动作 |
|---|---|
| Ambient/HemisphereLight 新增镜面反射（Standard/Physical） | 有 environment 时填充光会更亮，降其 intensity 再比对 |
| `iblIrradiance` 移除，环境辐照并入 irradiance | 粗糙材质环境光观感微变；自定义光照代码删旧参数 |
| 多反弹 AO，亮/金属面遮蔽变弱 | 屏幕 AO 提高 GTAONode scale / SSAONode intensity；aoMap 重烘或压暗；`aoMapIntensity` 不超 1 |
| LightProbe 弃用且不再贡献光照 | 改 Scene.environment 或 LightProbeGrid（WebGL 用 LightProbeGridWebGL，1x1x1 近似旧探针且须覆盖受光区） |
| 旧 WebGL 后期大批移除：SSRPass、GTAOPass/SAOPass/SSAOPass、TAARenderPass、GammaCorrectionShader、SavePass、Water2/Refractor、SubsurfaceScatteringShader、ProgressiveLightMap 等 | 分别改 SSRNode/GTAONode/SSAONode（WebGPU）、SSAARenderPass、OutputPass、ProgressiveLightMapGPU；旧教程代码照抄必报错 |
| `builtinGIContext()` 移除、`SSRNode` 接入方式变更 | 改 `builtinIndirectDiffuseContext()` / `builtinIndirectSpecularContext()` |
| Float16BufferAttribute 依赖原生 Float16Array | 老浏览器/运行时兼容待核 |
| GaussianSplat 新增 antialiased/filterSize | 须与训练参数一致，SPZLoader 从文件头读，其余默认 true |
| Object3D.DEFAULT_MATRIX_*_AUTO_UPDATE 弃用 | 逐对象设 matrixAutoUpdate/matrixWorldAutoUpdate=false |
| 近版连带（183–187） | Clock 弃用改 Timer（r179 入核心）；PostProcessing 改名 RenderPipeline（r183）；PCFSoftShadowMap 弃用改 PCFShadowMap；WebGPURenderer 异步方法弃用，先 `await renderer.init()` 再同步调用；KTX2 detectSupportAsync 弃用 |

## 4. 核心 API / 参数表

### 4.1 渲染器与场景

| API | 关键参数/口径 |
|---|---|
| `WebGLRenderer({antialias, alpha, canvas, preserveDrawingBuffer})` | antialias 只作用默认帧缓冲，进 EffectComposer 后不传递；preserveDrawingBuffer 仅逐帧捕获需要时开（有性能代价） |
| `setPixelRatio(min(dpr,2))` / `setSize` | DPR 上限 2 是视网膜/移动端第一性能杠杆；resize 同步 camera.aspect+updateProjectionMatrix |
| `toneMapping`（ACES/AgX/Neutral）+ `outputColorSpace` | 全链只在输出端做一次；后期链里由 OutputPass/RenderPipeline 统一 |
| `shadowMap.enabled/type` | PCFShadowMap 现已柔和；每盏投影灯都贵，优先烘焙/matcap/环境光 |
| `setAnimationLoop(cb)` | 优于裸 rAF：兼容 WebXR、标签页失焦暂停；停止传 null |
| `Timer` / delta | 运动乘 dt 与帧率解耦；确定性出片禁用真实时钟（§7） |
| `renderer.info` | render.calls 看 draw call，memory.geometries/textures 查泄漏（多 pass 时 autoReset=false 手动 reset） |

### 4.2 动画、相机、实例化

| 场景 | API 与参数 |
|---|---|
| GLTF 片段 | `AnimationMixer(root)` + `clipAction(clip).play()`，每帧 `mixer.update(dt)`；绝对定位用 `mixer.setTime(t)` |
| 交叉淡化 | `to.reset().setEffectiveWeight(1).play(); from.crossFadeTo(to, dur, false)`（warping=false 线性权重） |
| 一次性片段 | `setLoop(LoopOnce)` + `clampWhenFinished=true` + 监听 mixer `finished` |
| 相机平滑 | 指数阻尼 `lerp(goal, 1-exp(-lambda*dt))`，lambda 约 3–8 |
| 滚动驱动 | scroll 进度 0→1 映射相机目标，阻尼平滑；曲线飞越用 CatmullRomCurve3.getPointAt(p) |
| 大量同构 | InstancedMesh + dummy Object3D 写矩阵，`instanceMatrix.needsUpdate=true`；逐帧更新设 DynamicDrawUsage；逐实例色 setColorAt |
| 静态合并 | BufferGeometryUtils.mergeGeometries；复用 geometry/material |

### 4.3 资产加载：GLTFLoader / DRACO / KTX2 / Meshopt

| 项 | 口径 |
|---|---|
| 导入 | `three/addons/loaders/GLTFLoader.js`，addons 与主包同版不另装 |
| 压缩三件套 | 几何 DRACO（KHR_draco_mesh_compression）或 Meshopt（EXT_meshopt_compression，兼动画/morph）；贴图 KTX2/Basis（KHR_texture_basisu，GPU 内存仍压缩） |
| 注册 | `loader.setDRACOLoader(draco).setKTX2Loader(ktx2).setMeshoptDecoder(MeshoptDecoder)`；文件用了压缩而未注册解码器→加载直接失败，先用 glTF validator 查扩展清单 |
| 解码器路径 | DRACO setDecoderPath 指向含 draco_decoder.wasm 的目录且尾斜杠必备；KTX2 setTranscoderPath + `detectSupport(renderer)`（WebGPU 须 init 后）；近版默认从 three 包内解析，自托管须与发布版钉死同版 |
| 复用 | 一个 DRACOLoader 全局复用（各自起 worker 池）；全部加载完 dispose 释放 WASM |
| 资产规范 | GLB 单位米、Y 轴向上、面数/贴图尺寸验收、原点与朝向写死；加载后 traverse 核材质槽与包围盒再入场 |
| 色彩 | GLTFLoader 自动设贴图色彩空间；自加载 HDR/EXR 须 LinearSRGB，勿重复转换 |

## 5. WebGPU / TSL

- 入口：`import * as THREE from 'three/webgpu'`，TSL 函数从 `three/tsl`；`new THREE.WebGPURenderer()` 后 `await renderer.init()` 再渲染/探特性（KTX2 detectSupport、PMREM 等 init 前调用会抛错）。
- 节点材质：MeshStandardNodeMaterial 等以 colorNode/roughnessNode/positionNode 替代对应属性；TSL 方法链运算（mul/add/sin…），`Fn()` 定义可复用逻辑，uniform 节点可实时调参不重编译。
- Compute：instanced array + compute shader 做粒子/模拟；WGSL 可经 TSL 互操作接入自定义函数（细节回 webgpu-threejs-tsl docs）。
- 回退：WebGPURenderer 在无 WebGPU 浏览器可走 WebGL2 后端，但节点材质/LOD 过渡等特性不等于经典 WebGLRenderer 全兼容；交付前在目标浏览器实测，未验明说。
- 设备丢失/限额：device loss 恢复、limits/features 探测见旧技能 docs 登记；生产页须有降级画面而非黑屏。
- 适用门店：粒子氛围（星光/蒸汽感示意）、定制发光价签材质；不为炫技上 WebGPU，兼容未核默认 WebGL2。

## 6. 后期处理（两条链勿混）

| | WebGL：EffectComposer | WebGPU：RenderPipeline（旧名 PostProcessing） |
|---|---|---|
| 模型 | pass 列表，逐个全屏 quad | TSL 节点图，引擎自定 render target |
| 场景入口 | RenderPass | `pass(scene,camera)`，取 output/depth/viewZ 纹理节点 |
| 辉光 | UnrealBloomPass(resolution, strength, radius, threshold) | `bloom(color, strength, radius, threshold)` 后与场景色相加 |
| AO/SSR/DOF | r188 已无官方 AO pass（烘 aoMap 或第三方，登记待核） | GTAONode/SSAONode、SSRNode、dof 节点 |
| 输出 | OutputPass 收尾做 tone mapping+sRGB；FXAA 须在其后（需 sRGB 输入），SMAA 在效果后、OutputPass 前 | pipeline 默认末端统一输出变换；FXAA 前关 outputColorTransform 并包 renderOutput() |
| 抗锯齿 | composer 缓冲非多重采样，renderer antialias 不传递，靠 SMAA/FXAA 或 HalfFloat target | pass() 用 renderer MSAA；ao 预 pass 须 samples:0，traa 须关 antialias |

- 顺序律：线性空间效果（bloom/DOF/描边）→ 抗锯齿 → 输出变换一次。重复 tone mapping 是画面发灰/过曝第一嫌疑。
- 选择性辉光：WebGL 用图层双 composer 混图；WebGPU 用 MRT 分离 emissive 纹理再 bloom，少渲一遍。

## 7. 确定性逐帧渲染（入视频桥）

1. 场景状态写成时间的纯函数 frame(t)：相机、mixer.setTime(t)、材质 uniform 全由 t 推导；禁 Date.now、真实时钟、未播种随机（实例散布/抖动固定种子）。
2. 出片循环：t=frame/fps 固定步长逐帧步进→渲染一帧→捕获画布（preserveDrawingBuffer 或渲染后同 tick 读像素）→下一帧；不用实时录屏，保证与 Remotion/HyperFrames/ffmpeg 帧对齐、可复现。
3. 资产与字体预载完成、首帧编译（compile/预热渲染）后再开拍，避免前几帧缺贴图/卡顿帧混入。
4. 画幅与 DPR 写死（如 1080x1920、DPR=1 出片），与合成工程一致；透明背景需求先定 alpha 与预乘口径（WebGPU 预乘 alpha 近版有变，异常时设不透明背景排查）。
5. seek/freeze 验收：`?t=N` 冻结单帧截图，查起/中/末三时点；同 N 同像素才算确定性。黑画布=初始化/解析错误先看控制台，截断/NaN/404 分别查构图、数值、资产路径。
6. 帧序列交 ffmpeg 编码（参数见 assemble）；改店名/价格只改参数重渲，不重做模型。

## 8. R3F 关系（React Three Fiber）

- 本质：R3F 是 React 渲染器/协调器，不是 Three 替代品；JSX 小写标签映射 Three 类，几何/材质/光照概念仍归 Three 本体。本地 react-three-fiber 技能只是存档说明无 API 正文，用法以当次核实的上游文档为准。
- 何时用：场景输入是响应式的（props/state 驱动增删、与 React UI 联动）才上 R3F；纯展示/出片脚本原生 Three 更轻。版本配对登记：R3F v9 配 React 19、v8 配 React 18（待装机时复核）。
- 核心：Canvas（dpr=[1,2]、camera、shadows）、useFrame((state,delta)) 逐帧改 ref 禁 setState、useThree 取 scene/camera/gl、useLoader/useGLTF（drei，含 Draco、缓存、preload）。
- 性能：frameloop="demand" 按需渲染 + invalidate() 手动触发（drei controls 自动）；复用 geometry/material；useLoader 同 URL 缓存共享资产。
- 清理差异：JSX 声明式资源卸载自动 dispose；命令式 new 出的资源 R3F 不管，须 useMemo+useEffect cleanup 自行释放，共享资源 dispose={null} 延至应用关闭。
- drei 优先于自写：OrbitControls/CameraControls、Environment、ScrollControls/useScroll、Html 锚点、Text；弹簧动画 @react-spring/three。后期 @react-three/postprocessing 与原生 composer 二选一勿叠。

## 9. 标准流水线

1. 定交付：网页交互 / 视频帧 / 静图，画幅、时长、目标设备、是否标注示意。
2. 资产验收：GLB 来源与版权登记、单位/朝向/面数/贴图/压缩扩展清单、动画片段命名表。
3. 搭场景：渲染器与 DPR、相机与阻尼、环境光+主光、地面承接阴影；先灰模核构图再上材质。
4. 动效：单时钟源驱动全部运动；片段交叉淡化、相机路径、实例化氛围分层（主体/跟随/氛围，氛围禁装饰粒子冒充实拍）。
5. 后期：按 §6 选链，效果参数表留档（strength/threshold 等），输出变换只做一次。
6. 验收：?t= 起/中/末截图、控制台无错、无 404、帧率与 draw call 记录、dispose 后 memory 回基线。
7. 交付：单 HTML（注明联网）或工程包；入视频走 §7 帧序列；参数化字段（店名/价格/菜品）抽成配置供六店复用。

## 10. media2threejs 与 game-director 原子（并入）

- media2threejs：参考图/视频→可编辑程序化 Three 代码（TypeScript+原生 Three），非 NeRF/泼溅/抽网格；单视图隐藏面标近似；米制、右手系、Y-up、资产前向 +Z、基底 y=0、稳定 pivot/ID；先代理体定尺度/相机/光照/遮挡再做 hero 资产，代理与成品同锚点替换；确定性种子；证据门：多角度转台、剪影/材质裁切、世界闭合（反打不露边）与参考帧保真分开验。状态机 forge/next.py 为权威、exit 3 硬停——脚本未审未运行，启用前单独审查。
- game-director：可玩闭环先行、用户原话定品质档（premium 才上全管线）、阶段分工与证据清单、动作类须未暂停动态捕获不只静帧；sibling 九技能与 scorecard 本机未装（补注登记），只作总控清单，阶段方法自行落地，资产生成涉付费/账号另行确认。

## 11. 常见坑排查

| 症状 | 先查 |
|---|---|
| 黑画布 | 控制台报错、CDN/importmap 版本不一致、WebGPU 未 init 就渲染 |
| 模型加载失败 | 压缩扩展未注册解码器、decoder 路径缺尾斜杠/版本错位、KTX2 未 detectSupport |
| 画面过亮/金属发黑变化 | r188 环境+填充光叠加、tone mapping 重复、贴图色彩空间重复转换 |
| AO 突然变弱 | r188 多反弹 AO，按 §3 调 scale/intensity，勿 aoMapIntensity>1 |
| 旧教程代码报错 | r188 移除清单（§3）、Clock→Timer、PostProcessing→RenderPipeline |
| 帧率低 | DPR 未封顶、draw call 过多、投影灯过多、逐帧 new 对象、实例未合并 |
| 内存涨/上下文丢失 | 未 dispose geometry/material/每张纹理/renderTarget；scene.remove 不释放 GPU |
| 截图空白 | 未开 preserveDrawingBuffer 且异步读像素；改同 tick 捕获 |
| 出片抖动/不可复现 | 真实时钟、未播种随机、资产未预载、DPR/画幅漂移 |
| R3F 泄漏/卡顿 | 命令式资源未清理、useFrame 内 setState、args 变化重建对象 |

## 12. 质检清单

- [ ] 版本钉死（three/@types/addons/解码器同版），Migration 已读，样片回归过
- [ ] 资产：来源版权、单位朝向、面数贴图、压缩扩展与解码器齐备，示意标注到位
- [ ] 画面：起/中/末冻结帧截图核构图，无截断/NaN/黑帧，文字数字逐字对事实表
- [ ] 性能：DPR≤2、draw call 与帧率记录、目标设备实测（未测明说）
- [ ] 清理：卸载/切店后 renderer.info.memory 回基线，无上下文丢失
- [ ] 出片：固定步长、种子固定、同 t 同像素、帧数=fps×时长与合成对齐
- [ ] 无障碍：prefers-reduced-motion 降级（停转/减速），交互有键盘/触摸替代（待核场景）

## 13. 与生成式视频分工

- 生成模型：食欲感菜品特写、人物、氛围、实拍感运动——Three 不硬凑写实食物与人脸。
- Three：可控空间（场馆漫游、包间布局示意）、物件转台、3D 价签/套餐盒开盖、logo sting、粒子氛围、参数化六店批量换字换价。
- 混剪接缝：生成段与 3D 段同画幅同帧率，3D 段标注示意；文字价格全程代码层后期，生成段不画字、3D 段不烘字。
- 成本口径：3D 模板一次搭建多次复用，改版零重生成；生成段按次计费，脚本先定稿再生成。

## 14. 五品牌六店配方（事实不编造，待核标注）

> 六店：苏杭汇、江南公社、海屿季、芝小官（太仓华发广场店）、PARTYKING 星悦里、PARTYKING 钜潮荟。各店菜品/价格/场馆尺寸一律以一店一档事实表为准，下表只给模板配方，具体数值待核。

| 配方 | 做法 | 适用/待核 |
|---|---|---|
| 3D 菜品转台 | GLB 菜品（示意标注）+ 环境光 + 慢转 + 价格条代码层叠加；六店换模型/文案参数 | 模型来源与真实菜品对应关系待核；不冒充实拍 |
| 套餐盒开盖/价签翻转 | 程序化几何+片段动画，确定性逐帧出 3–5 秒 sting | 套餐内容/价格待事实表核 |
| 场馆漫游 | 代理体空间+CatmullRom 相机路径，滚动驱动 H5 或逐帧出片；PARTYKING 两店空间差异分别建模 | 场馆平面/尺寸待核，无测绘不称 1:1 |
| 包间/座位示意 | InstancedMesh 桌椅阵列+图例，人数/布局参数化 | 座位数待核，不编造 |
| 片头 logo 3D 字 | 挤出字+bloom（克制）+阻尼相机推近，六店换字同模板 | logo 源文件与品牌规范待核 |
| 氛围粒子背景 | InstancedMesh/WebGPU compute 粒子，种子固定，reduced-motion 降级 | 仅氛围层，不冒充实拍蒸汽/光影 |
| 抽奖/互动转盘 | Three 扇区+阻尼停转，结果由业务状态决定不由动画决定 | 奖品/规则/概率待核，涉合规先报批 |

## 15. 本地旧技能独有原子并入清单

| 源技能 | 并入原子 | 落点 |
|---|---|---|
| threejs-animation | 最小场景/渲染环、GLTF 交叉淡化与一次性片段、相机阻尼与滚动、InstancedMesh、R3F useFrame、DPR 封顶、GPU dispose 全套与泄漏验证、?t= 冻结验收、单文件交付契约、reduced-motion | §4/§7/§8/§11/§12 |
| threejs-game-director | 品质档由用户原话定、闭环先行、阶段分工、动态捕获证据、sibling 未装登记 | §1/§10 |
| webgpu-threejs-tsl | three/webgpu+three/tsl 入口、节点材质、compute、WGSL 互操作、device-loss/limits 登记、未装依赖与云端无 GPU 登记 | §5 |
| react-three-fiber | 存档说明定位、MIT 登记、上游未随包、装包须确认 | §8 |
| media2threejs | 程序化重建路线与排除项、坐标/锚点规范、代理先行、双保真证据门、状态机硬停、Apache-2.0 登记 | §10 |

## 16. 仍缺口

- 本机 three/R3F/Playwright 未装，全部为方法融合未实机渲染验证；装机与验收方式待机主确认。
- WebGPU 目标设备（门店大屏/顾客手机）支持矩阵未核；KTX2/DRACO 自托管路径与 CDN 可用性未核。
- 六店 GLB 资产库（菜品/场馆）是否存在、版权与真实性对应未核；场馆测绘数据未核。
- r189 已有迁移条目（WebGPU 预编译 onProgress 改 options），升级时再核，不提前套用。
