"""Read-only project evidence. No credentials, uploads, scheduling or automatic approval."""
from pathlib import Path
import hashlib,json,subprocess,math

from common import binary,sha,read
from production import provider_key
VIDEO={'.mp4','.mov','.m4v','.mkv','.webm'}
AUDIO={'.m4a','.aac','.wav','.mp3','.flac'}
IMAGE={'.png','.jpg','.jpeg','.webp','.heic'}
def require(condition,why):
    if not condition:raise ValueError(why)
def file_in(root,raw,suffixes):
    require(isinstance(raw,str) and raw and ':' not in raw and not Path(raw).is_absolute(),'只接受项目内的相对路径')
    p=(root/raw).resolve()
    require(root in p.parents and p.is_file() and p.suffix.lower() in suffixes and p.stat().st_size,'缺文件或路径超出本项目：'+raw)
    return p
def run(tool,flags,timeout=300):
    try:
        return subprocess.run([binary(tool),'-v','error',*map(str,flags)],stdin=subprocess.DEVNULL,
                   stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,timeout=timeout).stdout
    except (subprocess.SubprocessError,OSError) as e:
        raise ValueError(tool+' 无法完成本地检查，请核文件、格式、耗时和安装') from e
def inspect(path):
    pre=['-protocol_whitelist','file,pipe','-format_whitelist','mov,matroska,webm,wav,mp3,flac,aac']
    data=json.loads(run('ffprobe',[*pre,'-show_streams','-show_format','-of','json',path]))
    v=next((i for i in data['streams'] if i['codec_type']=='video' and not i.get('disposition',{}).get('attached_pic')),None)
    a=next((i for i in data['streams'] if i['codec_type']=='audio'),None)
    result=dict(sha256=sha(path),duration=float(data['format'].get('duration') or 0),audio=bool(a))
    require(math.isfinite(result['duration']) and result['duration']>0,'时长无效')
    opts=['-nostdin','-xerror',*pre,'-i',path]
    if v:
        require(0<v['width']<=16384 and 0<v['height']<=16384,'尺寸无效')
        result.update(size=[v['width'],v['height']],fps=v['avg_frame_rate'],time_base=v['time_base'])
        # Decode all frames once. Low-resolution samples only veto static/insufficient sources.
        raw=run('ffmpeg',opts+['-map','0:v:0','-an','-vf','scale=24:14:flags=area,format=gray','-vsync','0','-f','rawvideo','-'])
        frames=len(raw)//336
        require(len(raw)%336==0 and frames,'视频解码为空')
        changes=sum(sum(abs(a-b) for a,b in zip(raw[i-336:i],raw[i:i+336]))>336*.8 for i in range(336,len(raw),336))
        result.update(frames=frames,changed_pairs=changes)
    if a:
        result['pcm']=run('ffmpeg',opts+['-map','0:a:0','-vn','-c:a','pcm_s16le','-f','hash','-hash','sha256','-']).decode().strip()
        # Ignore digital silence; narration still needs an audible-content review.
        sound=run('ffmpeg',opts+['-map','0:a:0','-vn','-ac','1','-ar','4000','-c:a','pcm_s16le','-f','s16le','-'])
        result['signal']=any(sound)
    return result

def verify(case,root=None):
    path=Path(case).resolve(strict=True)
    root=Path(root).resolve(strict=True) if root else path.parent
    if path.suffix.lower() in VIDEO|AUDIO:
        require(root in path.parents and path.is_file(),'超出项目范围')
        return dict(status='technical_only',accepted=None,external_dispatch=False,auto_submit=False,files={'input':inspect(path)})
    require(root in path.parents and path.suffix=='.json' and path.stat().st_size<1000000,'项目清单路径或体积无效')
    c=read(path);require(isinstance(c,dict) and c.get('id') and c.get('revision'),'缺少项目和版本')
    people=c.get('people',0)
    require(isinstance(people,int) and 0<=people<=100,'人数无效')
    method=c.get('method','edit')
    require(method in ('performance','cg','project','composite','generate','edit','motion','previs'),'执行路线无效')
    strict=method=='performance'
    require(not strict or people>0,'严格表演需登记人数')
    music=c.get('audio','optional')
    require(music in ('source','voice','score','none','optional'),'音轨策略无效')
    out=dict(id=c['id'],revision=c['revision'],method=method,accepted=None,external_dispatch=False,
             auto_submit=False,files={},issues=[],reviewed=[],scope='local evidence only')
    issues=out['issues'];files=out['files'];blocked=[]
    def issue(step,why):
        issues.append(dict(step=step,reason=why))
    def media(label,name,typ=VIDEO):
        if not name:return None
        p=file_in(root,name,typ)
        t=inspect(p)
        if typ==VIDEO:require(t.get('frames'),'缺视频轨 '+label)
        files[label]=t
        return t
    src=media('source',c.get('source'))
    if (strict or music=='source' or method in ('project','composite','edit')) and not src:issue('source','缺实际原片')
    if music=='source' and src and not src.get('signal'):issue('source','原声缺失或无信号')
    if c.get('soundtrack'):
        track=media('soundtrack',c['soundtrack'],AUDIO)
        if not track.get('signal') or (music=='source' and src and src.get('pcm')!=track.get('pcm')):issue('sound','独立音轨与原片不符或静音')
    for i,n in enumerate(c.get('reference_only',[])):
        media('reference-'+str(i+1),n)
    if strict or c.get('match_motion'):
        spans=c.get('events',[])
        if not spans:issue('timing','缺带入出点、逐人动作、拍点和机位的时间表，不能以等长切片代替')
        last=0.0
        for row in spans:
            start,end=float(row['start']),float(row['end'])
            acts=row.get('actions',[])
            if not (math.isfinite(end) and abs(start-last)<.001 and end>start and len(acts)==people and all(acts)
                    and row.get('camera') and (music=='none' or row.get('beat') is not None)):
                issue('timing','动作或机位缺项，时间线有缺口或覆盖');break
            last=end
        if spans and src and abs(last-src['duration'])>.05:issue('timing','未覆盖完整原片时长')
    ids=c.get('cast',[])
    if people!=len(ids):issue('cast','人数与参考组数不同')
    faces=set();names=set()
    for i,x in enumerate(ids):
        key=x.get('slot')
        if not isinstance(key,str) or not key or key in names:issue('cast','人物位置或角色编号缺失或重复')
        names.add(key)
        for kind in ('face','body'):
            if not x.get(kind):
                issue('cast',str(key)+' 缺'+kind);continue
            im=file_in(root,x[kind],IMAGE)
            sig=sha(im)
            if kind=='face':
                if sig in faces:issue('cast','两人复用同一面部文件，须核实')
                faces.add(sig)
            files['cast-'+str(i+1)+'-'+kind]={'sha256':sig}
    # Bind every decision to the actual reference bytes, timing, project, method and version.
    context={k:v for k,v in c.items() if k not in ('binding','pilot','pilot_review','final','final_review','job','diagnostics','paused')}
    context['hashes']={k:v['sha256'] for k,v in files.items()}
    binding=hashlib.sha256(json.dumps(context,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
    out['binding']=binding
    if c.get('binding')!=binding:issue('baseline','基线未锁定或已变化，确认版本后再使用回包')
    for i,p in enumerate(c.get('diagnostics',[])):
        t=media('diagnostic-'+str(i+1),p)
        if t:blocked.append(t['sha256'])
    if src:blocked.append(src['sha256'])
    blocked.extend(v['sha256'] for k,v in files.items() if k.startswith('reference-'))
    rejected=c.get('rejected',[])
    blocked.extend(sha(file_in(root,n,VIDEO|IMAGE)) for n in rejected)
    proof=c.get('path_proof',{})
    if strict:
        if not proof.get('provider'):issue('ports','缺已核验的执行入口或实际表演来源')
        required=['identity','motion','binding']+(['separate_people'] if people>1 else [])
        if not all(proof.get(k) is True for k in required) or not proof.get('observed'):
            issue('ports','缺实测的分人身份与动作控制证据，须查真实表演或支持双参考的入口')
    if method in ('cg','previs') and not c.get('scene'):issue('layout','缺可编辑场景')
    if c.get('scene'):
        sc=file_in(root,c['scene'],{'.blend'})
        if context.get('scene_sha256')!=sha(sc):issue('layout','场景版本与登记摘要不符')
    job=c.get('job',{})
    if proof.get('external') is True and not job and (c.get('pilot') or c.get('final')):
        issue('reconcile','外部成果缺原任务回执')
    if job:
        require(isinstance(job,dict),'任务记录无效')
        if job.get('state')!='returned' or not job.get('receipt'):issue('reconcile','查原任务编号及回执，禁止自动重投')
        if job.get('binding')!=binding:issue('quarantine','迟到或无版本回包须隔离')
        if proof.get('provider') and job.get('provider') and provider_key(proof['provider'])!=provider_key(job['provider']):issue('quarantine','核验入口与回包来源不一致')
        if not job.get('provider'):issue('reconcile','缺执行入口')
    denied={provider_key(k) for k in c.get('exclude',[])}
    for route in (job,proof):
        if provider_key(route.get('provider','')) in denied:issue('excluded','命中项目排除项')
    needs=method not in ('edit','project') or people>0
    def assess(key):
        t=media(key,c.get(key))
        if not t:issue(key,'缺实际动态试镜' if key=='pilot' else '缺候选母版');return
        if t['sha256'] in blocked:issue(key,'命中原片、参考切片、预演或否决版本')
        if key=='pilot' and job and job.get('sha256')!=t['sha256']:issue('quarantine','回执与试镜文件不能对应')
        if (strict or method in ('previs','cg') or c.get('match_motion')) and (t['frames']<5 or t['changed_pairs']<4):
            issue(key,'运动证据不足，静态站位不能证明表演')
        if key=='final':
            if music in ('source','voice','score') and not t.get('signal'):issue('sound','缺有效声音')
            if music=='none' and t.get('signal'):issue('sound','要求静音但存在音频信号')
            if src and music=='source' and t.get('pcm')!=src.get('pcm'):issue('sound','原音解码不一致，先核重编码或音轨变化')
            if src and c.get('lock_timeline',strict):
                if t['frames']!=src['frames'] or t['size']!=src['size'] or t['fps']!=src['fps'] or abs(t['duration']-src['duration'])>.041:
                    issue('conform','分辨率、帧数、帧率或时长偏离基线')
        review=c.get(key+'_review',{})
        if review.get('binding')!=binding or review.get('sha256')!=t['sha256']:
            issue(key+'-review','缺当前版本和文件的实片复核');return
        checks=['scene','motion'] if needs else ['picture']
        if key=='final' and music!='none':checks+=['audio']
        if key=='final' and music=='voice':checks+=['speech']
        if people:checks+=['identity:'+slot for slot in names if slot]+['action:'+slot for slot in names if slot]
        for k in sorted(checks):
            rec=review.get('checks',{}).get(k,{})
            moment=rec.get('second')
            if rec.get('pass') is not True or not str(rec.get('note') or '').strip() or type(moment) not in (int,float) or not 0<=moment<t['duration']:
                issue(key+'-review','缺通过的时间码观察记录 '+k)
            else:out['reviewed'].append(key+'/'+k)
    if c.get('fixture') is True:issue('fixture','技术夹具只做测试，不能进入正式生产')
    if needs:assess('pilot')
    out['pilot_ready_for_next_step']=not issues if needs else None
    if c.get('final') or not issues:assess('final')
    out['next']=next((i for i in issues if i['step'] in ('excluded','quarantine','reconcile')),issues[0] if issues else dict(step='handoff',reason='核工程引用和可恢复性，用户认可另记'))
    out['status']='hold' if issues else 'recorded_checks_complete'
    if c.get('paused') is True:
        out['when_resumed']=out['next']
        out.update(status='paused',pilot_ready_for_next_step=False,next={'step':'stop','reason':'本项目暂停，保留检查记录，不重启任务'})
    todo={'timing':'原生音画理解 + musical-mv-storyboard','source':'抖虫或已获准的原片','baseline':'V7 锁定版本与参考摘要','ports':'核实际表演或生成入口','cast':'原始身份图与分人映射','pilot':'代表镜头','pilot-review':'分人实片核对','conform':'原工程与 FFprobe','sound':'音轨检查与试听','layout':'Blender','final':'唯一主时间线','final-review':'连看全片并核时间码','quarantine':'隔离并核版本','reconcile':'查重与回读原回执'}
    for item in issues:item['tool']=todo.get(item['step'],'核对项目约束')
    return out
