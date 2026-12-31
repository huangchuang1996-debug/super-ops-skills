# Blender/Three.js 工具与工程（super-3d references）

> 深度融合分片10（2026-12-30）：逐个亲读源技能全部SKILL.md后提炼原子，去重合并而成；不整段复制原文。推广/付费订阅/外部API/凭据段已剔除只登记；脚本未审未运行，使用前须单独审查。缺数不填零、口径先于结论。

## 统一方法（融合后）
1. Blender生产路由：先判类型阶段、选原生系统再节点、一任务一主责、阶段产物与机器可核断言（对象数/面数/材质槽/包围盒）开工前写死，模拟小样先行，灰光验证明暗。
2. 插件工程：API纪律、非破坏工作流、管线可靠性、资产校验器/导出预设/命名审计报告模板。
3. 无头工具链bpt：--json运行读结果、导出glb/usdz验证报告、缩略图接触表、批量渲染、turntable；运行时获取须确认不自装。
4. Three.js运动：最小场景渲染环、GLTF片段交叉淡化、相机lerp滚动、InstancedMesh、R3F、性能清理GPU释放，独立HTML验证。
5. WebGPU/TSL：渲染器设置、节点材质、compute shader、后处理、WGSL互操作，示例模板登记。
6. 跨工具资产移动：GLB/FBX/USD比例轴向，C4D/Houdini/Maya/3ds映射；脚本自动装依赖须先告知确认，只读检查优先。

## 能力原子索引（源技能→原子）

| 源技能 | 独有能力原子 | 合并说明 |
|---|---|---|
| `blender-production-router` | Blender单一路由：类型阶段/原生优先/主责/断言验收/冒烟 | 脚本1未审 |
| `blender-addon-engineer` | Blender插件/校验器/导出器/管线自动化与报告模板 | 人格包装剔除留工程法 |
| `blender-toolkit` | bpt无头Blender：导出验证/缩略接触表/批量/turntable/3D柱图 | 脚本20未审 |
| `threejs-animation` | Three场景/GLTF动画/相机滚动/实例化/R3F/性能清理 | 脚本2未审 |
| `webgpu-threejs-tsl` | WebGPU Three TSL节点材质compute后处理WGSL | 脚本7未审 |
| `use-3d-software` | 按任务选3D工具与跨工具资产移动比例轴向检查 | 脚本10未审，自动装依赖禁止默认 |

## 使用纪律

- 先按本库方法做，再按需回源技能目录查细节；源目录不删不移。
- 未装依赖/未接入工具/未核模型名一律明说，不自装、不登录、不付费、不外发数据。
- 脚本仅登记未审：运行前审代码、确认输入输出与副作用，自动装依赖/联网/外发脚本禁止默认触发。

## 上游本体机制补强（2026-12-31 深挖 blender/blender 24,658星 GPL-3.0登记 / mrdoob/three.js 约123.5k星 MIT r188）

### Blender 渲染器决策与参数带
- 第一决策 Eevee vs Cycles：Eevee 实时光栅，快，适合动效/NPR卡通/价签转台；Cycles 路径追踪，写实但慢，采样 spp + OIDN 降噪 + 固定种子防闪烁。耗时预算法：先渲 3 帧计时再定全片采样档，不拍脑袋开全片。
- 无头 CLI 契约：`blender -b file.blend -P script.py` 批量渲染，输出路径/帧范围写死，JSON 报告回读，断言清单（对象数/面数/材质槽/包围盒）开工前定；Collection/View Layer/AOV 分层出图再进 Compositor 合成。
- 版本纪律：上游主干已 5.4 alpha、文件最低兼容 4.5，本地技能登记 4.2.9 且本体路径实查不在 ~/workspace/tools/——要用先确认本体位置与版本，新特性先探测再用，.blend 跨版本打开先备份。macOS 5.0 起仅 Apple Silicon，4.5 LTS 为 Intel 最后一版。
- GPU 后端矩阵：NVIDIA CUDA/OptiX、AMD HIP、Intel oneAPI、Apple Metal；无 GPU 降级：CPU Cycles 低采样、Workbench 出缩略接触表、容器需 libEGL 才跑 Eevee/Workbench。pip bpy 路线（5.x 需 Python 3.13）只登记。
- 未融合模块门店入口：Compositor（分层合成价签/字幕）、VSE（轻剪辑不替代 assemble）、运动跟踪（实拍贴 3D 价签）、Grease Pencil（2D 手绘风片头）。Geometry Nodes 做程序化散布/阵列，规则简单优先 Array/Mirror 修改器；实例化注意面数边界。资产往返：glTF/USD 导出→重导入→比例轴向核对。
- 门店分工：生成式出食欲感菜品/人物，Blender 出 3D 价签翻转、套餐盒开盖、吉祥物转台、PARTYKING 空间漫游、logo sting；同一模板换六店店名/价格无头批量出图。写实菜品不靠 Blender 硬建。

### Three.js 出片与资产规范
- 确定性逐帧：固定步长时钟（t=frame/fps）步进动画与相机 + 画布捕获，不实时录屏；与 Remotion/ffmpeg 合成帧对齐。详见 super-video-gen references/15 §5。
- 资产验收：GLB 单位米/Y 轴向上/面数/贴图尺寸/DRACO-KTX2 压缩；菜品模型标「示意」不冒充实拍；WebGPU 不可用回退 WebGL2；DPR≤2、dispose 释放。
- 版本：rNNN 非 semver 月度一版，升级读 Migration Guide + 样片回归；addons 与主包同版不另装；旧 three.min.js 全局版已移除。
