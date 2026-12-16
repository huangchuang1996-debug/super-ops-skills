# motion-v1 参考

## 字段

| 字段 | 类型 | 规则 |
|---|---|---|
| `format` | string | `motion-v1` |
| `fps` | number | 正数，可小数；Blender 用 fps/fps_base 精确表示 |
| `frames` | int | 总帧数，等于 `data` 长度 |
| `start_frame` | int | 零基源帧号；切片保留原号 |
| `units` | string | `m` |
| `axes` | string | `x_right_y_depth_z_up` |
| `data[].frame` | int | 从 `start_frame` 连续递增 |
| `data[].<ROLE_ID>.yaw_deg` | number/null/缺失 | 独立朝向；0 面向 -Y |
| `data[].<ROLE_ID>.joints.<name>` | [x,y,z]/null/缺失 | 米，z 向上 |

## 缺失与估算

未知不补零、不插值写回。报告单独列估算：腕→手中心、踝→脚块、头→鼻向、缺 yaw 时由胸/背标记或肩轴推预览朝向。Blender 中估算对象名为 `ESTIMATE` 并为橙色；缺失关节的骨段隐藏。

## 相机

方位角 0 为正面（相机在 -Y 向 +Y 看），90 为侧面，180 为背面。主相机方位、俯仰、距离、目标点、焦距均可参数化；工程内另存 Front/Side/Back/Top 可编辑相机。
