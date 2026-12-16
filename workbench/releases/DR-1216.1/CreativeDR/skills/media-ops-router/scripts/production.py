"""Pure production planning. The crew entry chooses a path, never acts on a project."""
from pathlib import Path

VIDEOS={'ai-film','narrative-series','motion-explainer','footage-edit','video-replica'}
METHODS=('auto','project','composite','performance','cg','generate')
EDIT={'existing':'原工程副本','jianying':'jianying-editor','concat':'concat_local.py','ffmpeg':'FFmpeg','remotion':'Remotion'}
FIX={
 'subtitle':('media-localization','锁定字幕轨、文本、样式和入出点，仅修指定字幕'),
 'line':('media-localization','核对说话人、授权音源和时间窗，只换一句，保留环境声'),
 'shot':('video-editing-director','锁定镜号、前后接点和源版本，单镜回对应生产步骤'),
 'face':('原照与原片逐帧对照','定位身份漂移和遮挡，先查错人、错版、错角度，再修对应段'),
 'timing':('musical-mv-storyboard','保留原音，按原始时间戳修正指定动作或剪辑点')}
OTHER={
'image-design':[('imagegen','核对用途、精确文字、真实参考与不可改素材'),('imagegen','确定构图、光线和材质，先制一款'),('creative-delivery-proof','检查文字、商标、形状与实际尺寸')],
'image-replica':[('原图与图层','列出可换区域和锁定区域'),('imagegen','按指定范围做一张，原像素保留区独立保护'),('creative-delivery-proof','前后对照保护区，核实可编辑性')],
'social-carousel':[('xiaohongshu-note-router','按已有素材决定选题与事实缺口'),('xhs-plan','正文、分页、封面与逐页配图逐一对应'),('creative-delivery-proof','核文字和图文关联，停在发布包')],
'social-research':[('media-intelligence','明确平台、账号与样本窗口'),('原生浏览器','授权范围内采原帖、时间与指标'),('metric-reconciliation','排重并核实口径，保留证据与缺口')],
'trend-feedback':[('metric-reconciliation','核同账号、同指标、同观察窗'),('media-analytics','比较样本与异常，分清缺失及零值'),('V7','给出下一次可检验的调整，不创建监控')],
'copy-directing':[('V7','核对事实、受众、语气和目标'),('原生写作','写可直接使用的稿件'),('copy-editing','核对主张、数字、口吻与禁用项')],
'ui-product':[('需求与已有产品','核用户路径、设备、业务状态'),('design-token','交互线框、状态和视觉规范'),('现有技术栈','实现并运行关键流程'),('原生浏览器','验证常见尺寸、空态、失败恢复和交付')]}
def provider_key(s):
    token=''.join(c for c in s.casefold() if c.isalnum())
    return {'minimaxh3':'h3','h3ref2va':'h3','minimaxh3ref2va':'h3','即梦':'jimeng','dreamina':'jimeng','jimengnovel':'jimeng','gorkbot':'grokbot','metamuse':'muse'}.get(token,token)

def register(p):
    p.add_argument('--cloud-pose',choices=['muse','grokbot','compare'],help='仅在指定云电脑执行双人骨骼、重定向和白模。Mac 只验文件')
    p.add_argument('--provider',choices=['auto','muse','grokbot','jimeng','libtv','compare','local'],default='auto',help='单路、授权双端对照或只用本机')
    p.add_argument('--dispatch-only',action='store_true',help='只核对发出或受理回执，不等回包')
    p.add_argument('--method',choices=METHODS,default='auto',help='有工程 project、跟踪 composite、严格表演 performance、三维 cg、自由生成 generate')
    p.add_argument('--people',type=int,help='需分别核验的实际人数')
    p.add_argument('--master',choices=list(EDIT),help='唯一主时间线')
    p.add_argument('--change',choices=list(FIX),help='局部返修范围，仅 fix')
    p.add_argument('--exclude',action='append',default=[],help='本项目排除的工具，可重复')
    p.add_argument('--music',choices=['source','score','none'],help='沿用原声、原创配乐或静音')
def normalize(a):
    video=a.workflow in VIDEOS
    if a.cloud_pose:
        if a.workflow!='video-replica' or a.provider!='auto' or a.method!='auto' or a.master or a.change or a.move or a.acting not in (None,'body','combined') or a.people not in (None,2) or set(a.focus)-{'space','sound','performance'}:raise ValueError('双人云端动作阶段单独运行，不能合并真人生成、改脸、主时间线或其他执行端')
        if a.dispatch_only and (a.offline or a.stage in ('inspect','plan')):raise ValueError('此阶段禁止外发')
        names=['muse','grokbot'] if a.cloud_pose=='compare' else [a.cloud_pose]
        if any(provider_key(n) in names for n in a.exclude):raise ValueError('云端入口与排除项冲突')
        a.people=2;a.acting='body'
        if not 'performance' in a.focus:a.focus.append('performance')
    if a.provider not in ('auto','local') or a.dispatch_only:
        if not video or a.offline or a.stage in ('plan','inspect') or a.team_only or a.method in ('cg','project','composite') or a.change in ('subtitle','line','timing'):
            raise ValueError('当前阶段不外发，不设置外部派单参数')
        if a.dispatch_only and a.provider=='local':raise ValueError('本地路径没有外部派单')
        if a.stage=='fix' and a.change not in ('shot','face'):raise ValueError('仅明确单镜或面部问题可规划外部返修')
        if a.workflow=='footage-edit' and 'generate' not in a.focus:raise ValueError('现成素材剪辑无需外发')
    if a.provider=='local':a.offline=True
    if not video and (a.method!='auto' or a.people is not None or a.master or a.change or a.music):
        raise ValueError('视频执行参数仅适用于视频')
    if a.people is not None and a.people<1:raise ValueError('人数须大于零')
    if a.change and a.stage!='fix':raise ValueError('局部修改只用于 fix')
    if a.change and a.material!='provided':raise ValueError('局部返修先使用已有工程，单独确认缺失素材')
    if a.change in ('line','subtitle','timing') and (a.acting or a.move or a.director or a.asset or a.method!='auto' or set(a.focus)-{'sound'}):
        raise ValueError('仅修改文字或声音、时序时不启动其他专项，去掉多余参数')
    if a.change in ('line','subtitle','timing') and (a.people or a.music):raise ValueError('局部轨道返修无需重新指定演员或配乐')
    if a.method=='project' and a.master not in (None,'existing'):raise ValueError('原工程换槽需沿用原工程')
    if a.method=='generate' and a.acting=='replace':raise ValueError('严格整人替换先核表演来源，不能用自由生成替代')
    if a.method in ('project','composite') and (a.acting=='replace' or 'generate' in a.focus):raise ValueError('换槽或追踪与重新生成请按素材分镜处理')
    if a.method=='performance' and not a.acting:a.acting='replace'
    if a.change=='face' and not a.acting:a.acting='replace'
    if a.people and a.workflow=='video-replica' and a.method=='auto' and not a.acting and not a.change:a.acting='replace'
    if a.people and not a.acting and a.method not in ('project','composite') and not a.change:a.acting='combined'
    if a.acting=='replace' and a.method=='cg':raise ValueError('先做三维预演或按真人身份替换，分两步核对')
    if a.method=='cg' and 'space' not in a.focus:a.focus.append('space')
    if a.music and a.music!='none' and 'sound' not in a.focus:a.focus.append('sound')
    if a.music=='none' and 'sound' in a.focus:raise ValueError('静音和声音专项冲突')
    if a.method=='cg' and 'generate' in a.focus:raise ValueError('三维制作不自动转云生成，请分开两种交付')
    if a.method=='generate' and a.stage!='inspect' and 'generate' not in a.focus:a.focus.append('generate')
    # Source order must never determine the dominant department.
    rank=['performance','story','space','product','overlay','sound','generate','style','market']
    a.focus=sorted(set(a.focus),key=lambda f:rank.index(f) if f in rank else len(rank))
def attach(d,a):
    w=d['workflow'];v=w in VIDEOS;f=d['focus'];stage=d['stage'];pre=d.get('stop_after_preview')
    method=a.method
    if method=='auto':
        if a.change in ('subtitle','line','timing'):method='repair'
        elif a.acting=='replace' or w=='video-replica' and 'performance' in f and a.acting!='gaze':method='performance'
        elif w=='video-replica' and a.acting=='gaze':method='composite'
        elif w=='video-replica':method='source-first'
        elif w=='footage-edit':method='edit'
        elif w=='motion-explainer':method='motion'
        elif v:method='generate'
        else:method=w
    if pre:method='previs'
    if a.change in ('line','subtitle','timing'):method='repair'
    master=a.master or ('existing' if method=='project' or stage=='fix' else 'ffmpeg')
    blocked={provider_key(t) for t in a.exclude if t.strip()}
    if provider_key(master) in blocked or provider_key(EDIT[master]) in blocked:raise ValueError('主时间线在项目排除列表内')
    chain=[]
    def step(key,tool,what):
        chain.append(dict(id=key,tool=tool,check=what))
    view='本地原片播放' if a.offline else 'video-understanding'
    if a.cloud_pose:
        from cloud_pose import plan
        d['sequence']=plan(a)
        return
    if a.team_only:
        step('assign','Codex','只列岗位、职责和候选资源，停止在组队')
    elif stage=='inspect':
        if v:
            step('watch',view,'按原片观看，记录实际听到的声音')
            step('compare','FFprobe / moodreel','按时码比较参考与结果；按需查规格与偏移')
            if a.acting:step('performance','分人复核','逐人查侧背、回正、遮挡、脚步和重心，身份与动作分开')
        else:step('compare','原件与交付物','只指出差异、事实缺口和受影响范围')
    elif stage=='plan':
        step('scope','Codex','锁定用户目标、素材角色与不可改动项')
        step('outline','V7','列出所需输入、软件与验收办法，止于方案')
    elif stage=='fix':
        step('baseline','原工程或已选版本','核版本、目标、时间段和保护区')
        if a.change in ('face','shot') and method=='performance':
            step('look','原定妆与问题时码','先排除错版和错误角色绑定，保留已过动作及无关轨道')
        if a.change:step('repair',*FIX[a.change])
        elif v:step('repair',EDIT[master],'按反馈只改目标轨或目标镜头，保留原版本')
        else:step('repair',OTHER[w][1][0],'只改被否决部分，不重排其余内容')
        if a.change in ('face','shot') and method=='performance':
            step('prove','分人对照','复查目标时段的身份、动作、遮挡及相邻帧')
        if v:step('reopen',EDIT[master],'重开副本，核无关轨与接点')
        step('review','video-delivery-qc + 连播' if v else '原件对照','核改动、相邻边界和保护项，不扩大返工范围')
    elif not v:
        for i,(tool,what) in enumerate(OTHER[w]):
            if i==1 and w=='copy-directing' and 'story' in f:tool='short-video-storytelling'
            step('phase'+str(i+1),tool,what)
        if stage=='pilot':step('stop','审稿','只交代表样稿，不扩量')
    else:
        step('scope','Codex','锁定参考、替换项、不能改的部分、已有版本与权限')
        if a.material!='provided':
            step('acquire','本地已存原片' if a.offline else ('抖虫 · douyin-video' if a.material=='douyin' else 'Cobalt（先核支持）'),'先去重，缺源时只取获准素材，核作品与本地文件')
        reference=w in ('video-replica','footage-edit') or method in ('project','composite','performance')
        if reference:
            step('watch',view,'连续看实际素材，分别记录身份、事件、机位和声音')
            step('probe','FFprobe / rea-video','核时间戳、画幅、音轨与真实切点，保留源文件')
            if w=='video-replica' or 'sound' in f:
                step('timing','musical-mv-storyboard' if a.music!='none' else '原始时间戳','按动作交接点和拍点分段，给出起止姿态，禁用按模型时限等分')
        if w=='narrative-series':step('continuity','V7 场记','锁角色、跨集服装、道具状态和上一镜末态')
        if (w in ('ai-film','narrative-series','motion-explainer') and method not in ('previs','project','composite','performance')) or 'story' in f:
            step('story','short-video-storytelling','已有定稿直接沿用，缺脚本才写，标时长与叙事镜头')
        if w=='footage-edit' and not pre:step('select','video-editing-director','按实际素材筛选入出点和保留的声音，必要时 media-localization 转写')
        if method=='source-first':
            step('route','V7','先查原工程可否换槽，再查追踪和遮挡。需重建表演时改走 performance')
        if method=='project':step('slots',EDIT[master],'复制工程，检查图层、关键帧、素材引用与可换槽位')
        if a.acting=='gaze':step('gaze','LivePortrait / 原始表演','须有有效驱动和局部修复目标，核眼神和转头；整人替换禁用此捷径')
        if method=='composite':step('mask','跟踪合成 / 遮罩','先验追踪、干净底板、前景与光影，缺表演转 performance')
        cast=method=='performance' or a.acting=='replace' or a.people is not None
        if cast:
            step('cast','角色档案','按人复用原始脸图与全身图，绑定初始站位、服装与角色号，换位不换人')
            step('look','定妆对照','核正侧脸、身形、服装和实际同框首帧，不一致先修图，禁止进入生成')
            step('motion','原片连续回看 / 时码' if reference else '分镜 / 动作节拍','分人核转身、重心、落脚、交叉和遮挡，已有动作缓存仅辅助')
        if (('space' in f or a.move) and method!='performance') or method=='cg':
            step('layout','Blender + Python','几何、构图、路径和接触；人物用真实骨架与约束，原片优先，不用静态拼图冒充动态白模')
            if method=='cg':
                step('rig','Blender / NumPy','建模绑定，检查关节、惯性、碰撞与接触，缓存模拟')
                step('light','Blender','按项目设置材质、纹理、灯光和相机，检查侧背与法线')
                step('render-test','EEVEE / Cycles','同帧低分辨率试渲染，按外观、噪点与耗时选一个可用引擎')
        if method=='motion' and not pre:step('rough','Codex / 现有素材','发布片先排实素材粗剪，确认信息顺序、节奏和授权声音，缺口才做组件，复用选定版本')
        if method=='motion' or 'overlay' in f:step('motion-design','motion-design','先对时预演，再按已有工程选择 Remotion 或 HyperFrames')
        if a.music=='score':step('score','授权采样 / 原创配乐','先核采样出处、授权和可读性，再按画面节拍制作试听')
        if pre:
            step('preview','Blender','止于可编辑场景与动态预演，回看遮挡、落点和轨迹')
        else:
            strict=method=='performance' or a.acting=='replace'
            if strict or method=='generate' or 'generate' in f:
                step('ports','真实素材或本机已核驱动' if a.offline else '实际输入检查','先查可用表演；需生成再核身份、动作视频端口及分人绑定。仅有单图和文字不得当作严格复刻' if strict else '先核可用输入、时长、成本、输出规格与权限，按镜头适配')
            if stage=='pilot' or method not in ('edit','project') or cast or 'generate' in f:
                step('pilot','代表镜头','先试最难段，按真实任务号回收；结果未知先查重，禁止直接扩量')
                step('pilot-review','实片并排连看','身份、动作、场景和拍点分验，任何一项不通过退回对应步骤' if cast else '取回实际结果核运动、构图、节拍与接缝')
            if stage=='make':
                if method=='generate' or cast and method=='performance':
                    step('resume-frame','场记','有连续动作才用已验末帧，切镜重新绑定原定妆。单镜跳过')
                if method=='cg':step('render','Blender 后台','按试渲染选定的引擎输出帧序列，按帧号查漏补缺')
                elif method not in ('edit','project'):step('produce','已验证的同一路径','只扩展通过的路线，每镜核对版本、输入和回执')
                step('edit',EDIT[master],'单一主时间线，按源时基组装，重开核素材引用、轨道和时长')
                if a.music!='none':step('mix','FFmpeg / 原工程','原声优先，不混入样片自带声轨；有指定对白则核有效声音' if a.music=='source' or (w=='video-replica' and not a.music) else '核授权声源、对白、配乐、环境声、音量与字幕')
                if method=='generate' or cast and method=='performance':
                    step('seam','场记 / 连播','每接一镜都对原定妆查漂移，核动作和音画接点。单镜跳过')
                if w=='video-replica':step('diff','V7 replica_guard.py','核对基线、允许修改范围与实片差异')
                step('qc','video-delivery-qc / FFprobe','核全帧、音轨、尺寸和时间基准；技术通过不代表审片通过')
                step('review',view,'独立回看全片，标时间码，失败只改对应镜或轨并复查相邻段')
                step('deliver','项目归档','母版、工程和资源引用可恢复，交付不等于发布')
    # A planned desktop handoff has explicit duties. No UI or account access at plan time.
    eligible=not a.offline and not a.team_only and stage in ('make','pilot','fix') and not pre and method!='source-first'
    remote=eligible and (any(z['id']=='ports' for z in chain) or
                         (stage=='fix' and a.change in ('shot','face') and a.provider not in ('auto','local')))
    lane=None
    if remote:
        names={'muse':'Muse','grokbot':'Grok Bot','jimeng':'即梦','libtv':'LibTV'}
        api=a.provider in ('jimeng','libtv')
        strict=method=='performance' or a.acting=='replace' or (a.people or 0)>1 and w=='video-replica'
        lead='muse'
        if a.provider=='compare':targets=['muse','grokbot']
        elif a.provider in names:targets=[a.provider]
        else:targets=[k for k in [lead] if k not in blocked][:1]
        if any(k in blocked for k in targets):raise ValueError('对照或单路与本项目排除项冲突')
        if stage=='fix' and len(targets)>1:raise ValueError('返修只选择已失败的一侧')
        lane=dict(lead=[names[k] for k in targets],mode='compare' if len(targets)==2 else 'single',
                  required='身份与动作同时绑定，双人另核分人控制' if strict else '按镜头核实际输入端口',
                  status='check-inputs-first' if targets else 'no-eligible-desktop-provider',
                  guide='references/relay.md',command='route.py relay',submission=False,
                  observed='本机双端白模测试均回报只用首帧和文字，未证实动作视频驱动' if strict else '模型选择是试拍分工，受理与质量另验')
        if api:
            lane.update(guide='references/video-flow.md',command='route.py video',observed='按所选模型实核输入和报价，首尾帧不等于动作驱动')
        if strict and targets:
            lane['status']='hold-for-motion-proof'
        if strict and a.provider=='auto' and targets:
            lane['lead']=[];lane['check']=[n for k,n in names.items() if k=='muse' and k not in blocked]
            lane['status']='hold-for-motion-proof'
        if stage=='fix':
            anchor=next(i for i,z in enumerate(chain) if z['id']=='repair')+1
        else:anchor=next(i for i,z in enumerate(chain) if z['id']=='ports')+1
        tail=chain[anchor:];chain=chain[:anchor]
        pilot_needed='pilot' in [t['id'] for t in tail]
        if pilot_needed:
            tail=[t for t in tail if t['id'] not in ('pilot','pilot-review')]
        if not targets:
            step('hold','Codex','无可用桌面生成端，复核本地路径，不改派')
        else:
            if strict:
                lane['stop_until_verified']='binding-test'
                step('binding-test','Codex + 本次端口证据','无身份和动作同时绑定证据即停；只复核能保持身份和动作的已有表演或合成素材。禁止单图冒充驱动')
            if pilot_needed:step('pilot','代表镜头','先选取最难的动作区间，核授权与输入，不直接扩量')
            step('prepare','video plan / reserve' if api else 'relay prepare' if stage!='fix' else 'relay repair','按镜头、版本和输入摘要生成任务，查重，核对本次授权与剩余额度')
            if strict and a.provider=='auto':
                step('handoff-verified','经本次验证的入口','只走实际通过分人和动作端口检查的路径。没有就停，不发文件')
            for k in ([] if strict and a.provider=='auto' else targets):
                step('handoff-'+k,{'jimeng':'jimeng-novel CLI','libtv':'libtv MCP'}.get(k,names[k]+' · Codex 原生电脑操控'),'核对会话、附件和消息后仅提交一次，记录发送或受理编号。状态未知回原会话查重')
            step('receipt','video receipt' if api else 'relay sent / accepted','分别登记消息、平台受理和真实端口；未决不重投')
            if a.dispatch_only:
                step('stop','Codex','只返回派发证据，不继续跟随')
            else:
                step('collect','video collect' if api else '原生保存 + relay collect','按回执定位结果，下载原件，核文件摘要、尺寸、时长、音轨、来源与版本')
                step('pilot-review','video review' if api else 'relay review','对真实结果分人核身份、动作、环境和接缝，记录时码与实际输入')
                step('choose','video report' if api else 'relay compare / select','只选已通过镜头；未通过先判是端口限制还是单镜缺陷，后者仅在本次授权内修一次')
                chain+=tail
    elif a.dispatch_only or a.provider not in ('auto','local'):
        raise ValueError('此路线尚未确认需生成。先核素材或显式选对应的生成路线')
    if a.strategy and not a.team_only:
        chain.insert(0,dict(id='strategy',tool='V8',check='只做所需策略或独立复核，沿用已定稿'))
    local=a.offline or stage in ('plan','inspect') or a.team_only or pre
    choices=[]
    if lane:choices=lane['lead']+lane.get('check',[])
    out={'method':method,'current':chain[0],'order':[t['id'] for t in chain]}
    if a.people:out['people']=a.people
    if blocked:out['exclude']=sorted(blocked)
    if lane:
        out['desktop']=lane
        if a.dispatch_only:out['stop']=True
    elif choices:out['unverified_candidates']=choices
    if lane and choices:out['unverified_candidates']=list(dict.fromkeys(lane.get('lead',[])+lane.get('check',[])))
    if any(z['id']=='edit' for z in chain):out['master']=EDIT[master]
    if any(z['id']=='ports' for z in chain) and (method=='performance' or a.acting=='replace'):
        out['required']='先验真实表演或身份与动作输入，再验动态样片。运行 route.py verify 检查项目证据。'
    if a.brief and stage not in ('inspect','plan'):
        out['tools_in_order']=list(dict.fromkeys(z['tool'] for z in chain))
    if 'look' in out['order'] and stage=='fix':out['cast_rule']='先查错版、角色错绑和问题时码，只修指定段。'
    if 'look' in out['order'] and lane and 'Muse' in choices:
        lane['muse_roles']='先按 muse_lookup 查正文，分核 media-motion-reference 动作输入与 character-consistency 定妆，复用 character-anchor → 缺动作分镜才用 muse-video-prompt-skill → character-continuity 核回片。仅查当前缺口。'
    if 'look' in out['order'] and stage!='fix':
        out['cast_rule']='逐人脸图+全身图 → 同框首帧实看 → 核原动作与身份输入 → 最难短段 → 分人验脸和动作。错脸先停。'
    if 'seam' in out['order']:out['continuity']='连续镜只接验过的尾帧，切镜回原定妆，每段连播查漂移'
    if not a.brief:out['steps']=chain
    if stage in ('make','fix','pilot') and v:
        out['verify']='route.py verify <项目清单.json>，按 next 处理；前置验证未通过不扩量'
    if method=='cg' and not local:out['looktest']='scripts/looktest.py'
    if stage in ('plan','inspect') or a.team_only:out['stop']=True
    if stage=='plan' and not a.team_only:
        out['planned_route']=method
    if 'layout' in out['order'] and 'motion' in out['order'] and method=='performance':
        out['layout_scope']='动作或空间未解决才预演，已有可核验表演时复用'
    if method=='source-first' and stage in ('pilot','make'):
        # Route selection comes before any generation and editing. No default batch path.
        n=out['order'].index('route')+1
        out['order']=out['order'][:n]
        if a.brief:out['tools_in_order']=list(dict.fromkeys(z['tool'] for z in chain[:n]))
        else:out['steps']=chain[:n]
        out['next_route']='核实来源后接 project / composite / performance / cg / generate，明确方法后在本轮继续'
        out.pop('master',None);out.pop('unverified_candidates',None)
    if 'qc' in out['order'] and not a.brief:out['handoff']='取回实际素材和工程，不能只看文件名或导出成功'
    if v and not a.team_only and not a.cloud_pose and a.change not in ('subtitle','timing','line'):
        out['video_flow']={'guide':'references/video-flow.md','entry':'route.py video','heavy':'disabled','auto_submit':False}
    d['sequence']=out

def bind(d,a,resolve):
    """Resolve only the entries required by this sequence. No service startup."""
    seq=d['sequence']
    if a.team_only or a.stage=='plan':return
    from common import binary
    keys=seq['order']
    root=Path(__file__).resolve().parent
    bindings={}
    if a.cloud_pose:
        for p in (root/'cloud_pose.py',root.parent/'references/cloud-pose.md'):
            if not p.is_file():d['gaps'].append(str(p))
        bindings['pose-check']=str(root/'cloud_pose.py')
    if seq.get('video_flow'):
        for f in (root/'video_flow.py',root/'video_check.py',root.parent/'references/video-flow.md'):
            if not f.is_file():d['gaps'].append(str(f))
        bindings['video']=str(root/'video_flow.py')
    if 'handoff-jimeng' in keys or 'handoff-libtv' in keys:
        if 'handoff-jimeng' in keys:bindings['handoff-jimeng']=str(binary('jimeng-novel',False) or '检查即梦 CLI')
        if 'handoff-libtv' in keys:bindings['handoff-libtv']='libtv MCP · doctor / get_model'
    elif seq.get('desktop'):
        for f in (root/'relay.py',root.parent/'references/relay.md'):
            if not f.is_file():d['gaps'].append(str(f))
        bindings['desktop']=str(root/'relay.py')
        if 'handoff-muse' in keys:bindings['handoff-muse']='Muse.app · 新旁聊或同镜原旁聊'
        if 'handoff-grokbot' in keys:bindings['handoff-grokbot']='Grok Bot.app · 动态生成与精剪师'
    skills={'watch':'video-understanding','probe':'rea-video','timing':'musical-mv-storyboard',
        'mix':'ffmpeg-skill','qc':'video-delivery-qc','story':'short-video-storytelling',
        'compare':'moodreel','select':'video-editing-director','motion-design':'motion-design'}
    if d['workflow'] not in VIDEOS:skills={}
    if seq['method']=='previs':skills.pop('story',None)
    if 'watch' not in keys and 'review' in keys and d['workflow'] in VIDEOS and a.stage!='fix':
        skills['review']='video-understanding'
    if a.music=='none':skills.pop('timing',None)
    if a.change in ('subtitle','line'):skills['repair']='media-localization'
    if a.change=='timing':skills['repair']='musical-mv-storyboard'
    if 'review' in keys and d['workflow'] in VIDEOS and a.stage=='fix':skills['review']='video-delivery-qc'
    if a.master=='jianying':skills['edit' if 'edit' in keys else 'reopen']='jianying-editor'
    for k,slug in skills.items():
        if k not in keys:continue
        if slug=='video-understanding':
            if not a.offline:bindings[k]='当前对话的原生音视频能力，先核文件可用范围'
            continue
        info=resolve(slug)
        if info.get('path'):
            bindings[k]=info['path']
            d['entrypoints'][slug]=info['path']
        else:d['gaps'].append('技能入口 '+slug)
    if a.master=='concat' and ('edit' in keys or 'reopen' in keys):
        from concat_local import engine
        for p in [engine(),root/'concat_local.py',engine().with_name('engine.sha256')]:
            if not p.is_file():d['gaps'].append(str(p))
        bindings['edit' if 'edit' in keys else 'reopen']=str(root/'concat_local.py')
    if 'gaze' in keys:bindings['gaze']=d.get('studio',{}).get('tools',{}).get('local_expression')
    if 'motion' in keys and 'layout' not in keys and seq['method']=='performance':
        seq['fallback']='先复核同项目可用表演和原片时码，缺独立绑定证据停在试镜前'
    if 'acquire' in keys and not a.offline:
        source='dousnap' if a.material=='douyin' else 'public_source'
        bindings['acquire']=d.get('studio',{}).get('tools',{}).get(source)
    if 'layout' in keys:
        bindings['layout']=d.get('previs',{}).get('blender') or '先核 Blender'
        if 'render-test' in keys:
            bindings['render-test']=str(root/'looktest.py')
            if not (root/'looktest.py').is_file():d['gaps'].append('looktest.py')
    if 'diff' in keys and d.get('workflow_file'):
        guard=Path(d['workflow_file']).parents[1]/'scripts/replica_guard.py'
        if guard.is_file():bindings['diff']=str(guard)
        else:d['gaps'].append('缺少 replica_guard.py')
    if d['workflow']=='video-replica' and a.people==2 and 'motion' in keys:
        bindings['motion']=str(root/'cloud_pose.py')
    if 'motion' in keys and 'measure' in d.get('studio',{}).get('tools',{}):
        bindings['motion']=d['studio']['tools']['measure']
    if any(k in keys for k in ('qc','mix','probe')):
        for name in ('ffprobe','ffmpeg'):
            app=binary(name,False)
            if app:bindings[name]=app
            else:d['gaps'].append(name)
    if not a.brief:
        seq['bindings']=bindings
        seq['entry_scope']='仅核入口文件，能力、授权、回执和审片须分别核实'
    d['gaps']=list(dict.fromkeys(d['gaps']))
