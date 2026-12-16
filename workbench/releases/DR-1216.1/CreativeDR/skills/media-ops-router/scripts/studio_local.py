"""Read-only bindings to the local camera and performance tools. Never initiates a job."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[3]/'studio'
GUIDE=Path(__file__).resolve().parents[1]/'references/studio-local.md'
def register(p):
    p.add_argument('--asset',action='append',default=[],help='查已有动作、模型或场景。可重复，不生成、不导入')
    p.add_argument('--team-only',action='store_true',help='只看团队配置与分工，禁读项目素材或开工')
    p.add_argument('--move',help='明确要用的运镜编号，如 OBJ13。沿用原片时不要默认换机位')
    p.add_argument('--acting',choices=('gaze','gesture','body','replace','combined'),help='表演难点')
    p.add_argument('--material',choices=('provided','public','douyin'),default='provided',help='获准提取的抖音链接选 douyin，其余公开素材按需选 public')
    p.add_argument('--director',action='store_true',help='完整导演决策或指定 OmniAiLab 时')
def shots():
    p=ROOT/'shots.json'
    return json.loads(p.read_text()) if p.is_file() else []
def library(add,pool='any'):
    for key,name,desc in [
      ('omniailab-ai-director','OmniAiLab 影视导演 2.4.0','表演 情绪 眼神 站位 调度 制作方式 视频提示词 图像提示词，仅六项参考'),
      ('liveportrait','LivePortrait ONNX + AdvancedLivePortrait','眼神 眨眼 嘴形 表情迁移 局部视频修复 非整人生成'),
      ('mediapipe','MediaPipe','手势 食指 手腕 眼神 肩肘 站姿 关键点测量'),
      ('dousnap','抖虫 DouSnap','公开抖音视频提取、原声下载，使用原生浏览器'),
      ('cobalt','Cobalt 本机临时实例','获准公开链接的素材获取，按需启动，未验证外站'),
      ('cloud-pose','双人云端 DWPose 骨骼与白模','Muse 或 Grok Bot 云电脑，动作重定向、遮罩、轨迹验收，非本机模型'),
      ('muse','Muse 本机旁聊','任务交接、首帧、原片回收、定点返修和镜头选片'),
      ('grokbot','Grok Bot 动态生成与精剪师','Gork Bot 本机图生视频、肢体动作、单镜回收和修订'),
      ('concat','Concat 可编辑时间线','本地多轨工程、重开、字幕局部返修，按需启动'),
      ('geometry-proof','真三维验收','侧面 背面 线框 法线 网格结构 材质对照'),
      ('cinematic-previs','Seedance 2.5 运镜库','137 项镜头路径，原生 three.js 轨迹和构图检查，无 Tein 提交')]:
        add('studio',key,name,'本机专项，按需核状态',desc,13)
    if pool=='studio':return
    for x in shots():
        add('camera',x['code'],x['name']+' '+x['id'],'有预计算轨迹，成片待核',x['category']+' '+x['advice'],10)
def resolve(d,a):
    w=d['workflow'];stage=d['stage'];focus=d['focus'];missing=d['gaps']
    team=a.team_only
    pre=bool(d.get('stop_after_preview'))
    plan=stage=='plan' or team
    inspect=stage=='inspect'
    def check(p):
        if p.is_file():return str(p)
        missing.append(str(p));return None
    def file(s):return check(ROOT/s)
    # Contacts, playback, rendering and generation are never authorized by a plan.
    out=dict(guide=check(GUIDE),team_only=team,mode='read-only',external_dispatch=False,
        stop='团队配置，禁止读取素材、开工或重启以前的任务' if team else d['scope'],tools={},roles=[],notes=[])
    d['studio']=out
    out['capability_limits']=[]
    refs=[]
    def role(owner,deliverable):
        out['roles'].append([owner,deliverable])
    if team:
        d['scope']=out['stop'];d['first_view']='不读项目实物';d['rules']=[out['stop']]
        d['entrypoints']={};d.pop('selected_card',None);d['method_checks']={}
        d['members']=[m for m in d['members'] if m[1] not in ('film-pilot','post-assembly','replica-video-pilot','motion-build')]
    if a.director or w in ('ai-film','narrative-series','motion-explainer') and not pre and not inspect and not a.change:
        role('导演','根据目的选实拍、剪辑、生成、动效或混合制作。保留已定调的部分。')
        refs.append('CHANNEL-SELECT')
    if 'performance' in focus:
        refs+=['ACTING','EMOTION']
        act=a.acting or 'combined'
        out['acting']=act
        role('表演指导','标注人物要做成什么、注意力落点、反应前后和动作时刻，跨镜延续。')
        if act in ('gesture','body','replace','combined'):
            refs+=['BLOCKING']
            role('肢体与交互','核对重心、肩肘腕、指尖、遮挡和道具响应。检测缺失保持未知。')
        if act in ('gaze','replace','combined'):
            role('面部表演','对照头部、视线、眨眼、嘴形和脸缘。优先保留原表演。')
        if act=='replace':
            role('背景与遮挡合成','确认能取得干净底板或可恢复区域。分开人物、前景、道具和界面。核耳廓、发丝、肢体交叉和人物离开后的背景。')
            role('表演连续性复核','对照每次注视、转头、触碰、停点和收回。原片可给动作时间与方向，替代演员比例和遮挡会改变落点，未看到替代表演前不承诺完全一致。')
            out['capability_limits'].append('整人生成能力待核。先查完整表演或支持身份、动作绑定的实际入口，单靠局部表情不能完成整人替换。')

            out['notes'].append('优先复用已授权表演。身份和动作分验，静帧或局部修脸不能通过整人试镜。')

        if not plan and not pre and not a.cloud_pose and not (w=='video-replica' and a.people==2):
            out['tools']['measure']=[str(Path(__file__).with_name('video_check.py'))]
            out['capability_limits'].append('仅稀疏光流和人工复看。当前云端未确认的换脸、骨骼、重模型均不得假定可用。')
    if 'product' in focus:role('产品与美术','核实主体结构、朝向、质感、图文与真实素材。拍细节时用机位和光影展示，避免误转动实物。')
    if not pre and w in ('footage-edit','narrative-series') and not a.acting=='gaze':
        role('剪辑','多镜核交界的动作进度、出入方向、遮挡和声音；单镜只看相邻接点。')
    if not pre and 'style' in focus and w not in ('motion-explainer',):
        role('调色','同时间点核肤色、实物色、标识和光线，再连看是否闪烁。')
    if 'overlay' in focus:role('动效合成','动作和界面反馈按同一时间轴核对，处理前后遮挡。')
    if 'sound' in focus:role('声音','保留原声或核对指定对白、气口、环境音和接触声。')
    if not a.cloud_pose and ('space' in focus or a.move or (w in ('ai-film','narrative-series') and not inspect and not a.change)):
        refs.append('BLOCKING')
        role('摄影与预演','原片机位优先。新设计区分镜头运动和物体自转，检查入画、遮挡、视线轴和停点。')
        out['camera_index']=file('shots.json')
        if 'space' in focus:
            out['notes'].append('真三维交付按 references/shot-proof.md 验主体结构、材质、白模、线框、世界法线与侧后视角。')
            if not plan and not inspect and not pre:
                out['geometry_proof']=check(Path(__file__).with_name('geometry_proof.py'))
        if a.move:
            hit=next((x for x in shots() if a.move.casefold() in (x['id'].casefold(),x['code'].casefold())),None)
            if not hit:raise ValueError('未知运镜编号。用 candidates --pool camera 查询。')
            out['move']=dict(hit,path=file('paths/'+hit['id']+'.json'))
            from shot_notes import advise
            out['notes'].append(advise(out['move'],not (team or plan or inspect or pre)))
            if hit['source_flags']:out['notes'].append('模板原场景检查有警报，必须按实际场景复核并修正。')
        if not plan and not inspect:out['notes'].append('仅读取轨迹与运镜卡，三维预览需当前端另验。')
    elif w=='video-replica':
        out['notes'].append('默认沿用原片的画幅、机位及节拍，不自动插入运镜模板。')
    if 'generate' in focus and not inspect and not pre:
        refs.append('CINEDANCE')
        role('镜头生成准备','按实际支持的图片、视频和音频输入编制逐镜请求。严格复刻缺任一必要输入即停在能力核验，未授权不提交。')
    if 'style' in focus and not inspect and not pre:refs.append('LIRA')
    if a.material=='douyin':
        role('素材管理','核对作品号、原片、原声和下载权限。')
        if a.offline or plan or inspect or pre:
            out['notes'].append('抖虫仅列作候选，当前阶段不向网站提交链接。')
        else:
            out['tools']['dousnap']=[check(Path(__file__).resolve().parents[2]/'douyin-video/SKILL.md')]
            out['notes'].append('公开抖音链接按 douyin-video 通过原生浏览器使用抖虫，先查已有原片，只提交已授权链接。')
    if a.material=='public':
        role('素材管理','核对平台、发布者、授权与交付对象。仅在明确允许的执行阶段按需获取。')
        if a.offline:out['notes'].append('当前离线，不启用 Cobalt。')
        elif plan or inspect or pre:out['notes'].append('限当前阶段，不获取远程素材。')
        else:
            out['notes'].append('仅当前授权来源和本端可用原生浏览器。')
    if a.asset:
        if len(a.asset)>4:raise ValueError('一次只核对当前镜头的至多四组资产')
        out['assets']={}
        for term in dict.fromkeys(a.asset):
            hits=offline_assets(term)
            out['assets'][term]=hits
            if not hits:missing.append('缺离线资源 '+term)
        for term,hits in out['assets'].items():
            if hits and any(q in term for q in ('合上笔记本','合电脑','合上电脑')):
                out['capability_limits'].append('仅有静态笔记本和场景，未找到合盖动作。需单独做转轴和手部接触预演。')
        if any(row['kind']=='动作与姿势' for rows in out['assets'].values() for row in rows):
            out['notes'].append('只作动作用途候选。多动作需另配时序、骨架、道具与接触，不能据此认定真人动作迁移或握持通过。')
    out['omni_reference']={k:file('omni/references/'+k+'.md') for k in dict.fromkeys(refs)}
    role('验收','依据当前阶段检查实际交付，重复问题退回对应环节；调度结果没有验收效力。')
    if team:
        for k in ('card_checks','cards','motion_review','previs','execution_options','reject_if','workflow_file','critical','muse_reference_only'):d.pop(k,None)
        d['stop_before_production']=True

# Named assets are hints for the producer. No Blender import or model load at routing time.
def offline_assets(needle,limit=3):
    import re
    q=needle.strip().casefold()
    if not 2<=len(q)<=100 or any(c in q for c in ('/','\\','..','\0')):
        raise ValueError('请输入 2 至 100 字的资源名称或动作，不接受路径')
    base=(ROOT/'offline-3d').resolve()
    index=base/'index.tsv'
    if not index.is_file():return []
    # A combination of base actions and a prop is never evidence of hand contact.
    combos=[
        (('端盘','托盘','端菜','上菜','端着盘','端着餐盘','端着菜','端餐盘'),['PickUp_Table','Walk_Carry_Loop','plate']),
        (('喝茶','喝水','喝咖啡','饮水'),['Consume','PickUp_Table','cup-coffee' if '咖啡' in q else 'cup-tea' if '茶' in q else 'cup']),
        (('端杯','取杯','拿杯','端起杯','拿起杯','拿起咖啡','端起咖啡','捧杯'),['PickUp_Table','cup-coffee' if '咖啡' in q else 'cup','Walk_Carry_Loop']),
        (('推盘','推菜','推餐盘'),['Push_Loop','plate','Interact']),
        (('舞蹈','跳舞','舞步','跳一段','起舞'),['Dance_Loop']),
        (('圆桌餐厅','六人圆桌','六人桌'),['六人圆桌餐厅','table_round_A']),
        (('起身','站起来'),['Sit_Chair_StandUp','Sitting_Exit']),
        (('坐下','落座'),['Sit_Chair_Down','Sitting_Enter','Sit_Chair_Idle']),
        (('咖啡杯','咖啡盏'),['cup-coffee','mug']),
        (('喝饮料',),['Consume','glass']),
        (('行走','走路'),['Walk_Loop','Walk_Formal_Loop']),
        (('对话动作','边说','讲解动作'),['Idle_Talking_Loop','Sitting_Talking_Loop']),
        (('合上笔记本','合电脑','合上电脑','笔记本电脑'),['laptop','室内办公桌']),
        (('餐盘','盘子'),['plate','plate-dinner','plate_small']),
        (('三维白模','人体白模','人物白模'),['Mannequin_F','Mannequin_Medium','Mannequin_Large'])]
    desired=next((names for words,names in combos if any(v in q for v in words)),[])
    norm=lambda s:re.sub(r'[ _-]+','',s.casefold())
    canon=norm(q)
    if not canon:return []
    hits={}
    with index.open(encoding='utf-8-sig') as f:
        next(f,None)
        for row in f:
            parts=row.rstrip('\r\n').split('\t')
            if len(parts)!=6:continue
            group,name,tags,pack,state,path=parts
            if group=='运镜':continue
            if name in desired:rank=140-10*desired.index(name)
            elif canon==norm(name):rank=110
            elif q in name.casefold():rank=60
            elif q in tags.casefold():rank=40
            elif q in group:rank=25
            elif canon in norm(name):rank=20
            else:continue
            if state=='骨骼三时刻变化':rank+=5
            if state.startswith('已重开'):rank+=3
            ident=(group,name) if group=='动作与姿势' else (group,name,pack)
            if ident in hits and hits[ident][0]>=rank:continue
            p=(base/path).resolve()
            if base not in p.parents or not p.is_file():continue
            hits[ident]=(rank,dict(name=name,kind=group,pack=pack,verified=state,path=str(p)))
    ranked=sorted(hits.values(),key=lambda pair:-pair[0])
    if desired:
        primary={};extra=[]
        for rank,hit in ranked:
            if hit['name'] in primary:extra.append(hit)
            else:primary[hit['name']]=hit
        return (list(primary.values())+extra)[:limit]
    return [x[1] for x in ranked[:limit]]
