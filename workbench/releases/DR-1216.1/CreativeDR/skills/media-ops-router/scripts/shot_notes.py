"""No I/O except the single selected template path during an active preview."""
import math,json
from pathlib import Path

def advise(move,active):
    code=move['code']
    if code in {'OBJ08','OBJ09','OBJ14','CAM16','CAM43'}:
        hint='先给可辨的目标和开口。短揭示可从遮挡少于画面约 1/3、约 0.8 秒露出主体试起。查穿墙、黑帧和景别跳变。'
    elif code in {'CAM06','CAM24','CAM25','CAM48','OBJ02','ACT01'}:
        hint='锁定旋转中心、方向和主体身份。固定产品朝向，区分相机绕拍和物件自转。多人先核侧背参考，复查换脸、错位、反转。'
    elif code=='CAM13':
        hint='先确定甩镜动机、同向落点和明暗区，短镜可先试约 0.6 秒拖影，查回弹、闪白和落点清晰度。'
    elif code=='CAM11':
        hint='预留平行通道与前方空间。核对肩线、朝向和相机是否同步，防侧跟变后追。'
    elif code=='OBJ16':
        hint='物体自转时锁机位和背景，核对标签、背面结构与接触阴影。'
    else:
        hint='检查起幅、运动中段和停点。原片节拍优先，按实景复核遮挡和焦距。'
    if not active or not move.get('path'):return hint
    raw=json.loads(Path(move['path']).read_text(encoding='utf8'))
    rows=raw['path']
    if raw['id']!=move['id'] or raw['fields']!=['seconds','x','y','z','aimX','aimY','aimZ','mm','roll'] or not rows:
        raise ValueError('轨迹与模板不匹配，先核对来源')
    last=-1
    for v in rows:
        if len(v)!=9 or not all(map(math.isfinite,v)) or v[0]<=last or v[7]<=0:
            raise ValueError('时间、坐标或焦距异常')
        last=v[0]
    lens=[v[7] for v in rows]
    return f"模板 {len(rows)} 个采样，焦距 {min(lens):g}–{max(lens):g} mm。"+hint
