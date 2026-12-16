---
name: cine-motion-workbench
description: 轻量通用视频动作工作流与 Blender 导演台。用户说 Blender 导演台、白模预演、三维体块预演、动作数据导入、motion-v1、任意人数动作预览、逐帧动作核对、转身朝向核对、手脚估算标注、相机机位预演时使用。只在云电脑本地运行，不调用视频生成额度，不联网、不付费、不上传。
---

# cine-motion-workbench：通用动作数据 → Blender 导演台

这是现有视频技能的通用适配器，不是新生成模型。复用 `media-production-router` 定交付口径、`media-motion-reference` 判动作输入、`character-anchor` / `character-consistency` / `character-continuity` 管人物定妆与漂移；本技能只负责把动作数据变成可编辑、可核对的三维体块预演。

## 三道门分开验（不得互相冒充）

1. **人物定妆**：每位指定真人用已有脸图＋全身图按角色 ID 绑定，先核同框人数、左右、脸与服装。未过不进成片生成。
2. **动作**：只认 motion-v1 数据与 Blender 预演。转身时每位角色保留独立 `yaw_deg`；未知关节保持缺失；手、脚、鼻向等估算单独报告并在预演里标 `ESTIMATE`。
3. **成片**：本工作流不生成、不批准成片。成片另走生成/剪辑链，并单独抽帧、听声、核字幕与累计漂移。

复刻任务仍先保留原片可用部分；指定真人仍先核同框、再核工具能否同时输入原动作与独立人物。缺口如实停，不默认白模或提示词模拟冒充一比一复刻。只有用户明确要动作预演/白模核对，或明确选择白模路线时，才进本技能。

## motion-v1 统一交换格式

```json
{
  "format": "motion-v1",
  "fps": 25,
  "frames": 125,
  "start_frame": 162,
  "units": "m",
  "axes": "x_right_y_depth_z_up",
  "data": [
    {"frame": 162,
     "ROLE_ID": {"yaw_deg": 0.0,
                 "joints": {"head": [0, 0, 1.7], "wr_l": [0.4, 0, 0.9]}}}
  ]
}
```

- `fps`：正数，可为小数；`frames`：总帧数，必须等于 `data` 长度。
- `start_frame` 与每项 `frame`：零基源帧号，连续递增；切片保留原帧号，不重编为 0。
- `data[]`：每项含 `frame` 及各角色 ID 键；角色数任意，不写死项目、人数、帧率或机位。
- 每角色含 `yaw_deg` 与 `joints`；关节值为 xyz 米，z 向上。`yaw_deg=0` 面向 -Y，前向 `(sin(yaw), -cos(yaw), 0)`。
- 未知保留缺失：`yaw_deg`/关节可缺失或为 `null`，整角色某帧可缺失。估算只进独立报告与橙色 `ESTIMATE` 预演对象，绝不写回关节冒充实测。
- 推荐关节名：`head chest waist sh_l sh_r el_l el_r wr_l wr_r hip_l hip_r kn_l kn_r an_l an_r chest_marker back_marker`；适配器也认常见英文别名，但不改原数据。

## 入口命令（云电脑本地，串行低内存）

```bash
SKILL=~/workspace/custom-skills/cine-motion-workbench
python3 $SKILL/scripts/cine_motion.py validate motion.json --report report.json
python3 $SKILL/scripts/cine_motion.py slice motion.json --start 162 --end 286 \
  --out segment.motion-v1.json --report segment.report.json
python3 $SKILL/scripts/cine_motion.py build segment.motion-v1.json \
  --out-dir out --render-sequence --key-frames 162,200,264,286 \
  --alternate-views front,side --width 640 --height 360
python3 $SKILL/scripts/cine_motion.py fixture --out solo.motion-v1.json
# 长序列中断后同命令加 --resume，跳过已渲染 PNG 串行续跑
```

`build` 产出：可编辑 `.blend`（任意角色集合、关节空物体、真人比例体块、红胸/蓝背标记、橙色估算手脚鼻向、CAM_Main/Front/Side/Back/Top、0.5m 地面网格）、逐帧 PNG、轻量预览 MP4、关键帧 contact sheet、`build_report.json`。相机用 `--camera-azimuth/--camera-elevation/--camera-distance/--camera-target/--lens` 参数化；距离 0 为按动作包围盒自动适配。单 Blender 进程逐帧串行渲染，默认 Cycles CPU 低采样、640×360、2 线程（云电脑无 EGL，Workbench 不可用），适配无 GPU 云电脑。

## 核对口径

- 先查 CPU/内存/GPU、Blender/FFmpeg 与真实输入，再搭建；不覆盖旧工程，验证只用副本/切片。
- 报告必须分开写：定妆是否验、动作验到哪一帧、成片是否验。预演通过不等于定妆或成片通过。
- 转身核对看每位角色独立 yaw 轨迹与红胸/蓝背标记，不用平均朝向。
- 腕位、片尾低头等疑点用关键帧实渲染＋关节数值双核；速度异常、身份告警、估算项如实标待核，不平滑掩盖。
- 交付给入口、测试结果、云端产物路径与哈希；至少三帧实渲染可看。

## 边界

禁止用用户 Mac 算力、H3、Kaggle、魔搭、付费服务、凭据、公开链接、转派、外部上传、下载权重或视频生成额度。无需常驻服务。本技能自研原创，无第三方许可问题。
