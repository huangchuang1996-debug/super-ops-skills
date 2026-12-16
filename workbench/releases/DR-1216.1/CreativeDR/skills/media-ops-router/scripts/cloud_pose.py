"""Local quality control only. Never imports a model or runs code from an attachment."""
import json,math,statistics
from pathlib import Path
from fractions import Fraction
from common import sha,read
from evidence import inspect,require,run,VIDEO
def register(commands):
    q=commands.add_parser('pose-brief',help='根据实际源片生成本地云端任务卡，不提交')
    q.add_argument('--cloud',choices=['muse','grokbot'],required=True)
    q.add_argument('--job',required=True)
    q.add_argument('--source',type=Path,required=True)
    q.add_argument('--ordered',action='store_true')
    t=commands.add_parser('pose-3d',help='只读检查云端三维骨架、角度、骨长与接触时段')
    t.add_argument('tracks',type=Path)
    t.add_argument('--require-distinct-turns',action='store_true',help='仅在原片含分人动作时检查锁为同一朝向')
    t.add_argument('--feet',type=Path)
    p=commands.add_parser('pose-check',help='核回包时基、轨迹和双人交叉。只读，无模型')
    for k in ('source','poses','mask','preview'):p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--segment',nargs=2,type=float,metavar=('START','END'),help='仅核实指定半开时间段，单位秒；默认必须全片')
    p.add_argument('--repairs',type=Path,help='只核对有来源的局部修补回包，不覆盖原始观测')
    p.add_argument('--mask-kind',choices=['skeleton','silhouette','unknown'],default='unknown')
    p.add_argument('--strict-motion',action='store_true',help='严格动作要求遮挡未决和推断点留待复核')
    p.add_argument('--driver',type=Path,help='实际用的另一个分辨率版本，必须有文件')
    p.add_argument('--ordered',action='store_true',help='仅用于原片中两人始终不换位的情形')
def video(x):
    require(x.is_file() and x.suffix.lower() in VIDEO,'本地视频缺失或不支持')
    info=inspect(x)
    require(info.get('frames',0)>0,'空视频')
    return info
def same_time(a,b):
    return a['frames']==b['frames'] and Fraction(a['fps'])==Fraction(b['fps'])
def pixels(p,w=40,h=24,format='gray'):
    stride=w*h*(3 if format=='rgb24' else 1)
    raw=run('ffmpeg',['-nostdin','-xerror','-protocol_whitelist','file,pipe','-format_whitelist','mov,matroska,webm','-i',p,'-map','0:v:0','-an','-vf',f'scale={w}:{h}:flags=area,format={format}','-vsync','0','-f','rawvideo','-'])
    return [raw[i:i+stride] for i in range(0,len(raw),stride)]
def offsets(src,driver):
    a,b=pixels(src),pixels(driver)
    require(len(a)==len(b),'版本时长不同')
    def error(x,y):return sum(abs(l-r) for l,r in zip(x,y))/len(x)
    mae=[error(x,y) for x,y in zip(a,b)]
    radius=min(3,(len(a)-1)//2)
    shifts={str(d):round(statistics.mean(error(a[i],b[i+d]) for i in range(radius,len(a)-radius)),4) for d in range(-radius,radius+1)}
    return dict(mean_abs_luma_0_255=round(statistics.mean(mae),3),peak=round(max(mae),3),offset_errors=shifts,best_offset=int(min(shifts,key=shifts.get)))
def ranges(values):
    spans=[]
    for i in sorted(set(values)):
        if spans and i==spans[-1][1]+1:spans[-1][1]=i
        else:spans.append([i,i])
    return spans
def standard(data):
    """Keep source files untouched. Convert only the documented G1 shape, in memory."""
    if 'data' in data:return data
    source=data['source']
    require(data.get('frame_index_base')==0 and isinstance(data.get('joint_order'),list),'未知的 Grok 动作结构')
    rows=[];filled=0;rawscores=0;gaps={k:dict(body_missing=0,body_filled=0,body_still_missing=0) for k in ('A','B')}
    for f in data['frames']:
        row={'frame':f['frame'],'raw':{},'smooth':{}}
        for k in ('A','B'):
            p=f['persons'][k];raw=p.get('raw');smooth=p.get('smoothed')
            row['raw'][k]=raw;row['smooth'][k]=None
            if not raw or not smooth:continue
            valid=p.get('observed_valid');interp=p.get('interpolated')
            require(valid and interp and len(raw)==len(smooth)==len(interp)==len(valid)==len(data['joint_order']),'轨迹或补帧标记不完整')
            arr=[]
            for i,(measured,pt) in enumerate(zip(raw,smooth)):
                if measured and measured[2] is not None:rawscores+=1
                if interp[i]:filled+=1
                if i<23:
                    gaps[k]['body_missing']+=int(valid[i] is None)
                    gaps[k]['body_filled']+=int(bool(interp[i]))
                    gaps[k]['body_still_missing']+=int(p['filled'][i] is None)
                if pt is None:arr.append(None);continue
                require(len(pt)==2,'平滑点必须是二维坐标')
                arr.append([*pt,measured[2] if measured and valid[i] and not interp[i] else None])
            row['smooth'][k]=arr
        rows.append(row)
    return dict(source_sha256=source['sha256'],width=source['width'],height=source['height'],
                fps=source['fps'],frames=source['frames'],joint_names=data['joint_order'],data=rows,
                derived_stats=dict(body_feet=gaps,interpolated_points=filled,raw_scores=rawscores))
def sparse(frames,names,w,h,offset=0):
    """Address by frame AND actor AND joint. Two actors can fail at the same time."""
    groups={}
    for idx,row in enumerate(frames):
        for actor in ('A','B'):
            pts=row.get('smooth',row.get('raw',{})).get(actor)
            if pts is not None:require(len(pts)==len(names),'关节结构不一致')
            for i,key in enumerate(names[:23]):
                v=pts[i] if pts else None
                if not v or v[0] is None or v[1] is None or not (0<=v[0]<w and 0<=v[1]<h):
                    groups.setdefault((actor,key),[]).append(idx+offset)
    bad={(i,a,k) for (a,k),ls in groups.items() for i in ls}
    required=sorted({i for i,a,k in bad})
    return bad,dict(count=len(bad),unique_frames=len(required),index='zero based, inclusive',
        spans=ranges(required),by_actor=[dict(actor=a,joint=k,spans=ranges(ls)) for (a,k),ls in sorted(groups.items())])

def verify_repairs(p,source,baseline,gaps,w,h):
    require(p.is_file() and p.suffix=='.json' and p.stat().st_size<=20000000,'需要项目内修补记录')
    doc=read(p)
    require(doc.get('source_sha256')==source and doc.get('baseline_sha256')==baseline,'修补版本或底片不符')
    require(doc.get('size')==[w,h],'修补坐标系不符')
    counted=set();totals={'redetected':0,'estimated':0,'unresolved':0}
    for r in doc['points']:
        k=(r['frame'],r['actor'],r['joint'])
        require(type(k[0]) is int and k in gaps and k not in counted,'重复地址或修改了范围外关节')
        counted.add(k);kind=r['kind'];pt=r.get('xy');score=r.get('score')
        require(kind in totals and str(r.get('method') or '').strip(),'修补没有来源')
        if kind=='unresolved':require(pt is None,'未解决点不应携带假坐标')
        else:
            require(isinstance(pt,list) and len(pt)==2 and all(type(x) in (float,int) and math.isfinite(x) for x in pt)
                    and 0<=pt[0]<w and 0<=pt[1]<h,'坐标越界')
        if kind=='redetected':
            require(type(score) in (float,int) and math.isfinite(score) and score>0 and r.get('ambiguous') is False,'复测结果缺分数或仍有左右歧义')
        else:require(score is None,'估算与未决点不能写成模型置信度')
        totals[kind]+=1
    require(counted==gaps,'修补漏掉人物或区间')
    return dict(**totals,sha256=sha(p),verified_scope='记录及来源，仍需复核画面',unknown_observations=len(gaps)-totals['redetected'])

def check(a):
    require(a.poses.is_file() and a.poses.suffix=='.json' and 0<a.poses.stat().st_size<160000000,'请指定本地动作 JSON')
    data=standard(read(a.poses));frames=data['data']
    src=video(a.source);driver=video(a.driver) if a.driver else src
    mask=video(a.mask);prev=video(a.preview)
    problems=[];warnings=[]
    out=dict(status='review',accepted=None,external_dispatch=False,files=dict(source=src,driver=driver,mask=mask,preview=prev),
             pose_sha256=sha(a.poses),issues=problems,warnings=warnings)
    require(isinstance(frames,list) and len(frames)>0,'需要标准化双人帧列表')
    if data.get('source_sha256')!=driver['sha256']:problems.append('动作源摘要不匹配')
    if not same_time(driver,src):problems.append('驱动副本与主参考时基或长度不一致')
    elif a.driver and driver['sha256']!=src['sha256']:
        cmp=offsets(a.source,a.driver);out['alignment']=cmp
        if cmp['best_offset']!=0 or cmp['mean_abs_luma_0_255']>8 or cmp['peak']>28:problems.append('代理版同帧对齐预警')
        else:warnings.append('不同编码，低分辨率亮度对齐仅作技术检查')
    n=len(frames);w,h=int(data['width']),int(data['height'])
    require(w>0 and h>0,'坐标尺寸错误')
    expected=src.copy()
    if a.segment:
        start,end=a.segment;fps=Fraction(src['fps'])
        require(0<=start<end and end<=src['frames']/float(fps)+.0001,'时间窗超出实际原片')
        first,last=[Fraction(str(x))*fps for x in a.segment]
        require(first.denominator==last.denominator==1,'时间窗需落在源片整帧边界')
        expected['frames']=int(last-first)
        require(abs(float(data['start_sec'])-start)<.0001,'未找到对应的相同起点')
        out['segment']={'start':start,'end':end,'source_first':int(first),'source_last':int(last)-1}
    elif float(data.get('start_sec',0))!=0:problems.append('非零起点的片段不能代替整段')
    if n!=expected['frames'] or Fraction(str(data['fps']))!=Fraction(src['fps']) or n!=data.get('frames'):problems.append('骨骼帧数或帧率不符')
    if [w,h]!=driver['size']:warnings.append('坐标尺寸和实际源不同，先按比例映射')
    if w*driver['size'][1]!=h*driver['size'][0]:problems.append('坐标画幅与驱动不符')
    if not same_time(expected,prev):problems.append('白模与主参考帧数或帧率不符')
    if any(t['size'][0]*src['size'][1]!=src['size'][0]*t['size'][1] for t in (prev,mask)):problems.append('回包画幅比例变化')
    if not same_time(expected,mask):problems.append('遮罩与主参考帧数或帧率不符')
    if src.get('signal') and not prev.get('signal'):problems.append('白模缺音轨或静音')
    out['pcm_identical']=src.get('pcm')==prev.get('pcm') if src.get('signal') and not a.segment else None
    if out['pcm_identical'] is False:warnings.append('回包音频与主参考解码不一致，交付用主参考原音')
    count=0;absent=0;missing=[];reverse=[];overlap=[];jumps=[];offscreen=0
    names=data['joint_names'];j=len(names)
    require(j>=17 and len(set(names))==j,'关节名称缺失或重复')
    l,r=names.index('left_hip'),names.index('right_hip')
    finite=lambda x:type(x) in (float,int) and math.isfinite(x)
    last={}
    for idx,line in enumerate(frames):
        require(line['frame']==idx,'非连续帧或帧号重复')
        pts=line.get('smooth',line.get('raw'));center=[]
        for actor in ('A','B'):
            seq=pts.get(actor)
            if not seq:missing.append(idx);absent+=j;continue
            require(len(seq)==j,'关节数不匹配')
            for kp in seq:
                if kp is None or kp[0] is None or kp[1] is None:
                    absent+=1;continue
                require(len(kp)==3 and finite(kp[0]) and finite(kp[1]) and (kp[2] is None or finite(kp[2])),'坐标或置信度格式错误')
                count+=int(kp[2] is not None)
                offscreen+=int(not (0<=kp[0]<w and 0<=kp[1]<h))
            if not all(seq[k] and finite(seq[k][0]) and finite(seq[k][1]) for k in (l,r)):
                missing.append(idx);continue
            p=[(seq[l][ax]+seq[r][ax])/2/dim for ax,dim in enumerate((w,h))]
            if actor in last and math.dist(last[actor],p)>.065:jumps.append(idx)
            last[actor]=p;center.append(p)
        if len(center)==2:
            if center[0][0]>=center[1][0]:reverse.append(idx)
            if math.dist(*center)<.085:overlap.append(idx)
    gaps,out['repair_scope']=sparse(frames,names,w,h,out.get('segment',{}).get('source_first',0))
    out['mask_kind_declared']=a.mask_kind
    if a.repairs:out['repairs']=verify_repairs(a.repairs,src['sha256'],out['pose_sha256'],gaps,w,h)
    if gaps:
        warnings.append('有身体或脚部观测缺口。按 repair_scope 的人物、关节和帧号补测，不重跑全片')
    if a.strict_motion:
        if out.get('repairs',{}).get('unknown_observations',len(gaps)):problems.append('尚有未观测或推断点，不能当作精准动作')
        if a.mask_kind!='silhouette':problems.append('未提供轮廓遮罩，不能用于精细分层')
        if not count:problems.append('缺关节分数，须回读实际观测来源')
    masks=pixels(a.mask,96,54,'rgb24');bad=[];mask_reverse=[]
    for idx,row in enumerate(masks):
        red=[i//3%96 for i in range(0,len(row),3) if row[i]>90 and row[i]>row[i+2]*1.5]
        blue=[i//3%96 for i in range(0,len(row),3) if row[i+2]>90 and row[i+2]>row[i]*1.5]
        if not red or not blue:bad.append(idx)
        elif sum(red)/len(red)>=sum(blue)/len(blue):mask_reverse.append(idx)
    out.update(frames=n,persons=2,keypoints=j,non_null_scores=count,missing_points=absent,out_of_frame_points=offscreen,
               incomplete_hips=ranges(missing),hip_reversals=ranges(reverse),near_overlap=ranges(overlap),
               hip_jumps=ranges(jumps),missing_mask_colors=ranges(bad),mask_reversals=ranges(mask_reverse))
    if data.get('derived_stats'):
        out['derived_stats']=data['derived_stats']
        if data['derived_stats']['interpolated_points']:warnings.append('存在插值坐标，置信度核验使用原始观测值')
    if data.get('filled_frames'):
        out['filled_frames']=data['filled_frames']
        warnings.append('含标注的修补帧，需回看动作衔接')
    if missing or bad:problems.append('髋关节或双人遮罩缺失')
    if a.ordered and (reverse or mask_reverse):problems.append('固定左右项目出现角色顺序异常')
    if not count:warnings.append('未保存逐关节置信度，不能认定全部可靠')
    elif count<n*2*j:warnings.append('置信度仅部分可用，其余保持未知')
    if offscreen:warnings.append('有出画关节，需复核边界')
    if overlap or jumps:warnings.append('人物过近或跳变，按帧号核实身份与遮挡')
    if a.strict_motion and (jumps or overlap):problems.append('严格动作需复核靠近和跳变')
    if problems:out['status']='hold'
    out['next']='核对异常帧并仅返修对应区间' if problems or overlap or jumps or gaps else '并排审查动作、遮挡和音画同步'
    return out

def plan(a):
    targets=['Muse','Grok Bot'] if a.cloud_pose=='compare' else [{'muse':'Muse','grokbot':'Grok Bot'}[a.cloud_pose]]
    todo=[]
    def step(i,t,q):todo.append(dict(id=i,tool=t,check=q))
    stop=a.team_only or a.stage=='plan'
    local=a.offline or a.stage=='inspect' or stop
    if stop:step('assign','Codex','只列云端分工和交接要求，不读素材或启动作业')
    else:
        step('cache','Codex','先核现有骨骼、作业编号、片源摘要与回执，复用已核结果')
        step('pilot-scope','Codex','先定最终用途。白模只验动作。真人替换先确认生成端能同时使用每个人的身份和各自的动作，挑原片最难的转身或遮挡段试验；无此能力不扩跑全片')
        if a.material!='provided' and not local:step('acquire','抖虫' if a.material=='douyin' else '获准公开素材入口','已有原片不重复下载')
        step('probe','FFprobe','校验帧数、时间基准、分辨率和声音，明确两人是否换位')
        if not local:
            for name in targets:
                step('pose-'+('muse' if name=='Muse' else 'grokbot'),name+' 云电脑','原生电脑操控查原会话；仅使用该云端虚拟环境。缺提取时逐帧 DWPose，缓存可用直接跟踪、重新映射、渲染')
            step('receipt','原生电脑操控','分别记录消息和云端受理状态；未知先查重')
            if a.dispatch_only:step('stop','Codex','停在派发回执')
            else:step('return','原生客户端保存','取回压缩包、双人骨骼、分色遮罩、白模、来源与运行记录，分端分版保存')
        if not a.dispatch_only:
            step('pose-check','route.py pose-check','实读帧、源文件指纹及 A/B 轨迹，核缺失与人工修正，禁止假补帧')
            step('repair-scope','双人关节缺口清单','只对缺陷帧按人物和关节补测，估计点和遮挡不能记成实测')
            step('compare','FFmpeg + 原生回看','同时间点核舞步和遮挡，按缺陷区间返修。结果止于动作资产，不进入真人生成')
    d=dict(method='cloud-pose',people=2,local_models=False,cloud_computers=targets,external_dispatch=False,
           current=todo[0],order=[x['id'] for x in todo],stop=True,guide='references/cloud-pose.md')
    if local:d['cloud_computers']=[]
    if not local and not a.dispatch_only:
        d['motion_checks']=['先核缓存和时基','真人先验双人身份和各自动作同用，困难短样不通过不扩跑','轮廓与骨架分验','逐人查腕踝和遮挡','转身查躯干和四肢的纵深','仅在落脚段量滑步','身份单独核验']
    if not a.brief:d['steps']=todo
    if a.exclude:d['exclude']=list(a.exclude)
    return d

def brief(a):
    """Produce a local task card without submitting, installing, or touching clients."""
    import re
    require(re.fullmatch(r'[A-Za-z0-9_-]{1,60}',a.job),'用稳定的项目与镜头编号')
    src=video(a.source)
    tag=a.job+('-MU' if a.cloud=='muse' else '-GB')
    short=src['sha256'][:16]
    mapping='固定 A 左、B 右，不交换。核对异常重叠和位置翻转。' if a.ordered else '首个双人可见帧用 A 左、B 右登记。后续保持身份跟踪，交叉后不按左右重新分配。'
    prompt=(f"{tag}。仅在你自己的云电脑复用 DWPose CPU 工作区。先查 {short} 同源缓存和任务，已在跑则仅回读。"
            f"本次源 SHA256 {src['sha256']}，{src['size'][0]}×{src['size'][1]}，{src['fps']} fps，{src['frames']} 帧。"
            "禁止访问用户主机、其他计算服务、登录信息、收费或公开发布。不用图生视频替代逐帧提取。"
            +mapping+"按原速度重定向，保留原始、平滑、置信度和修补帧号。附上 poses.json、双人遮罩 mask.mp4、动态白模 preview.mp4、命令及实测报告的 ZIP。"
            "JSON 含 source_sha256、width、height、fps、frames、joint_names 和 data。每帧含从 0 开始的 frame、raw 和 smooth，各含 A、B 关节列表 [x,y,score]，未知 score 为 null，髋部为 left_hip/right_hip。"
            "黑底 A 红 B 蓝，说明近似或真实轮廓。白模保留全帧和原音，禁用重复帧或截短补时。回传压缩包摘要、云端目录和重跑办法，不含权重或凭据。")
    if a.cloud=='muse':
        from resource_use import lookup
        prompt=lookup('双人骨架白模预演')+'查 cine-motion-workbench，先按同源缓存复用，只做下面指定的动作处理。'+prompt
    result=dict(tag=tag,cloud=a.cloud,cache_key=short,source=src,message=prompt,external_dispatch=False,local_models=False,
                scope='motion_only',for_cast_replacement='先核对生成器能否分别绑定两套身份与动作。先看最难片段，失败后不重复全片提取或渲染')
    marker=a.source.resolve().parent/'云端动作资产.json'
    if marker.is_file() and not marker.is_symlink() and marker.stat().st_size<50000:
        link=read(marker)
        if link.get('reference')==src['sha256'] and link.get('stage')=='motion_only':
            # Discovery only. The current project must independently validate referenced files and receipts.
            result['previous']={'index':link.get('reuse'),'checked':False,'scope':'motion_only'}
            result['next']='复核当前项目动作索引及源摘要，已有合格结果不重复派发'
            result['message']=None
    return result

def audit_xyz(a):
    """M4-style XYZ: z up in metres. Report numeric anomalies, never label identity or realism."""
    path=a.tracks
    require(path.suffix=='.json' and path.is_file() and path.stat().st_size<100000000,'请输入本地骨架 JSON')
    doc=read(path);frames=doc['data']
    require(len(frames)==doc['frames'] and len(frames)>1 and float(doc['fps'])>0,'时基或长度异常')
    start=frames[0]['frame']
    require(start==doc.get('start_frame',start) and all(r['frame']==start+i for i,r in enumerate(frames)),'帧号不连续')
    warnings=[];persons={}
    finite=lambda x:type(x) in (float,int) and math.isfinite(x)
    wrap=lambda x:(x+180)%360-180
    for actor in 'AB':
        tracks=[r[actor] for r in frames]
        dirs=[row['yaw_deg'] for row in tracks];require(all(map(finite,dirs)),'朝向缺失')
        steps=[wrap(b-a) for a,b in zip(dirs,dirs[1:])]
        bones={};depth={}
        for side in ('l','r'):
            for upper,lower in [('sh','el'),('el','wr'),('hip','kn'),('kn','an')]:
                u=upper+'_'+side;v=lower+'_'+side
                distances=[];z=[]
                for frame in tracks:
                    j=frame['joints']
                    require(all(len(j[n])==3 and all(map(finite,j[n])) for n in (u,v,'waist')),'关节坐标缺失')
                    distances.append(math.dist(j[u],j[v]));z.append(j[v][1]-j['waist'][1])
                med=statistics.median(distances);require(med>0,'骨长为零')
                delta=[abs(x/med-1)*100 for x in distances];peak=max(delta)
                bones[u+'-'+v]=dict(max_pct=round(peak,3),peak_frame=start+delta.index(peak))
                depth[v]=round(max(z)-min(z),5)
                if peak>2:warnings.append(actor+' '+u+'-'+v+' 骨长漂移，核足底锁定和关节约束')
        if max(depth.values())<.001:warnings.append(actor+' 关节缺独立纵深')
        if max(map(abs,steps))>65:warnings.append(actor+' 单帧朝向突变，检查角度展开和采样率')
        persons[actor]=dict(bones=bones,relative_y_span_m=depth,net_yaw_deg=round(sum(steps),2),travel_yaw_deg=round(sum(map(abs,steps)),2))
    same=sum(abs(wrap(r['A']['yaw_deg']-r['B']['yaw_deg']))<.1 for r in frames)
    if a.require_distinct_turns and same==len(frames):warnings.append('两个角色朝向完全相同，核对原片相向和独舞段')
    feet=read(a.feet) if a.feet else doc.get('foot_lock_report',doc.get('foot_slide_report',{}))
    per_foot={}
    for actor in 'AB':
        for s in ('l','r'):
            joint='an_'+s;k=actor+'_'+joint
            if k not in feet:continue
            item=feet[k]
            use_global=isinstance(item,dict)
            groups=item.get('groups',[]) if use_global else item
            contacts=item.get('contact_frames') if use_global else None
            ids=set();stats=[]
            for g in groups:
                if not isinstance(g,dict) or 'frames' not in g:continue
                lo,hi=g['frames']
                if use_global:lo-=start;hi-=start
                require(0<=lo<=hi<len(frames),'接触区间超出数据范围，核源帧和段内帧')
                coords=[frames[i][actor]['joints'][joint][:2] for i in range(lo,hi+1)]
                center=[statistics.median(z) for z in zip(*coords)]
                stats.append({'local':[lo,hi],'actual_max_xy_cm':round(100*max(math.dist(pos,center) for pos in coords),3)})
                ids.update(range(lo,hi+1))
            per_foot[k]=dict(covered=len(ids),groups=stats,claimed_contact_frames=contacts,
                coverage=round(len(ids)/contacts,4) if contacts else None)
            if contacts is not None and len(ids)>contacts:warnings.append(k+' 锁定帧数超过接触总帧数')
    if not any(v['covered'] for v in per_foot.values()):warnings.append('没有可复核的接触区间，脚滑未知')
    return dict(status='review',accepted=None,local_models=False,sha256=sha(path),frames=len(frames),source_frame_start=start,
                same_heading_count=same,actor=persons,contacts=per_foot,warnings=warnings,
                note='单目估计，非实测人体深度。接触滑移只计已标区间；无接触记录时按未知处理。')
