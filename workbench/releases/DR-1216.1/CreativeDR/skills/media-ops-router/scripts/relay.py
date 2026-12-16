"""Per-shot handoff for the Codex desktop. The native app UI belongs to Codex only."""
import json, os, time, re, hashlib, shutil, tempfile
from pathlib import Path
from common import read,sha
from evidence import file_in,inspect,require,VIDEO,IMAGE
from production import provider_key
NAMES={'muse':'Muse','grokbot':'Grok Bot'}
def key(k):
    code=provider_key(k)
    require(code in NAMES,'请选择 Muse 或 Grok Bot')
    return code
def token(v):
    require(isinstance(v,str) and re.fullmatch('[A-Za-z0-9_-]{1,50}',v),'使用项目内可靠编号')
    return v
def digest(obj):
    return hashlib.sha256(json.dumps(obj,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
def write_atomic(path,data):
    fd,tmp=tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf8') as f:
            json.dump(data,f,ensure_ascii=False,indent=2);f.flush();os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)
def cast_digest(c,refs):
    return digest([[a['id'],a['start'],refs[a['id']+'_face']['sha256'],refs[a['id']+'_body']['sha256']] for a in c['actors']])

def check_cast(c,refs,code):
    if c.get('people',0)>1 and c.get('technical_duo') is not True:
        require(c.get('actors'),'多人真人须逐人提供脸图、全身图和初始站位')
    if c.get('continuation'):
        require('image' in refs and c.get('verified_tail_sha256')==refs['image']['sha256'],'续镜必须使用已验尾帧')
    if not c.get('actors'):return
    check=c.get('cast_check',{})
    require(isinstance(check,dict) and check.get('pass') is True and str(check.get('note') or '').strip()
            and check.get('first_sha256')==refs['image']['sha256']
            and check.get('actors_sha256')==cast_digest(c,refs),'需回看当前同框首帧与各角色原图并记录定妆结论')
    cap=c.get('observed_ports',{}).get(code,{})
    require(cap.get('actor_refs') is True and str(cap.get('evidence') or '').strip(),'缺本端实际分人参考输入证据')

def inputs(path):
    c=read(path);root=path.parent
    require(c.get('paused') is not True,'项目已暂停')
    for f in ('id','shot','revision'):token(c[f])
    require(c.get('mode') in ('single','compare'),'须指定单路或授权对照')
    engines=[key(n) for n in c['providers']]
    require(len(set(engines))==len(engines)==(2 if c['mode']=='compare' else 1),'核对本镜授权入口与对照范围')
    require(not set(engines)&set(map(provider_key,c.get('exclude',[]))),'已排除该平台')
    require(c.get('repair_limit',0) in (0,1) and 0<float(c['seconds'])<=120,'核对时长与额度上限')
    require(c['brief'].strip() and c['aspect'] in ('16:9','9:16','1:1','4:3','3:4'),'缺简报或画幅')
    refs={}
    for k,allowed in [('image',IMAGE),('motion',VIDEO)]:
        if c.get(k):
            p=file_in(root,c[k],allowed)
            refs[k]=dict(name=p.name,sha256=sha(p))
    require(not c.get('motion') or refs.get('motion'),'引用动作文件不合法')
    require(type(c.get('people',0)) is int and c.get('people',0)>=0,'人数无效')
    if 'motion' in refs:require(inspect(file_in(root,c['motion'],VIDEO)).get('frames',0)>1,'动作附件无实际画面')
    if c.get('method')=='performance' or c.get('require_motion_port') or c.get('people',0)>1:
        require('motion' in refs and 'image' in refs,'严格复刻缺身份或动作素材')
        for k in engines:
            cap=c.get('observed_ports',{}).get(k,{})
            require(cap.get('image_and_motion') is True and cap.get('evidence') and
                    (c.get('people',0)<2 or cap.get('separate_people') is True),'缺已核实的同时绑定或分人控制能力，不可降级为单图生成')
    if 'actors' in c:
        actors=c['actors']
        require(isinstance(actors,list) and len(actors)==c.get('people') and actors and 'image' in refs,'角色数或同框首帧缺失')
        ids=set();starts=set()
        for actor in actors:
            require(isinstance(actor,dict),'角色记录格式错误')
            ident=actor.get('id');token(ident)
            pos=actor.get('start')
            require(isinstance(pos,str) and pos.strip() and pos.strip() not in starts and ident.lower() not in ids,'角色号或开场站位重复或缺失')
            ids.add(ident.lower());starts.add(pos.strip())
            for role in ('face','body'):
                p=file_in(root,actor.get(role),IMAGE)
                h=sha(p)
                require(all(p.name.casefold()!=r['name'].casefold() and h!=r['sha256'] for r in refs.values()),'身份附件重名或重复，需核实对应关系')
                refs[ident+'_'+role]=dict(name=p.name,sha256=h)
    return c,refs,digest([c,refs])
def director_text(c,repair=''):
    # Never append operational notes to the video model's input.
    body=c.get('model_prompt')
    if body is None and (c.get('technical_duo') or c.get('fixture')):
        body=c['brief']
    require(isinstance(body,str) and body.strip(),'先由 Codex 将镜头写成导演稿 model_prompt，执行简报不可直送')
    text=body.strip()
    if repair:text+='\n\n本次画面调整\n'+repair.strip()
    require(not re.search(r'任务编号|任务回执|返回回执|订阅额度|relay prepare|job id|service quota|observed_ports|character-anchor|only if needed consult|\bAU[0-9]+',text,re.I),'请将执行指令留在助手层，将表情编码写成看得见的动作')
    return text

def packet(c,refs,code,n,repair=''):
    tag='-'.join([c['id'],c['shot'],c['revision'],('GB' if code=='grokbot' else 'MU'),str(n)])
    parts=[tag+'. New isolated job. Generate exactly ONE native '+NAMES[code]+' video, '+str(c['seconds'])+' seconds, landscape 16:9.' if c['aspect']=='16:9' else tag+'. Generate exactly ONE native '+NAMES[code]+' video, '+str(c['seconds'])+' seconds, '+c['aspect']+'.',
        'Included quota only. No extra cost, H3, other services, publishing, retries, edits or simulated results.']
    if code=='muse':
        from resource_use import muse_note
        parts.append(muse_note(c))
    if 'image' in refs:parts.append('Use '+refs['image']['name']+' as the actual first frame.')
    check_cast(c,refs,code)
    if c.get('actors') or ('image' in refs and c.get('people',0) and not c.get('technical_duo')):
        parts.append('Use supplied identities and wardrobe as reference. Do not redesign features or clothing unless explicitly requested. Follow visible gaze, gestures and weight shifts at the given beats.')
        if c.get('expression_detail') is True:
            parts.append('Use visible facial movement at onset, peak and release. AU labels are descriptive only. Preserve identity and all other actions.')
    for a in c.get('actors',[]):
        i=a['id']
        parts.append(f"{i} starts {a['start']}. Face reference {refs[i+'_face']['name']}, body and wardrobe {refs[i+'_body']['name']}. Keep identity through crossings. Never animate the reference grid.")
    if code=='muse' and (c.get('actors') or c.get('continuation')):
        parts.append('Use the installed character-anchor for existing references, character-consistency for look checks and character-continuity for shot QC. Use muse-video-prompt-skill only for missing beat instructions. Reuse completed checks. Verify and report actual generator inputs per actor. No new sheets, installs or extra jobs.')
    if code=='muse' and c.get('muse_case'):
        topic={'MU-03D':'dance','MU-03P':'portrait','MU-03S':'selfie'}.get(c['muse_case'])
        require(topic,'未识别的 Muse 案例主题')
        parts.append('Only if needed consult the local '+topic+' case index for motion cues. No downloads or changes to locked choreography, identity or location.')
    if c.get('continuation'):
        parts.append('Continue from the verified end frame. Compare with original references, check seam and drift. Do not generate extra shots.')
    if 'motion' in refs:
        parts.append('Use '+refs['motion']['name']+' for motion via the video input if supported.')
        if c.get('method')=='performance' or c.get('require_motion_port') or c.get('people',0)>1:parts.append('If the required image, motion or per-person controls are missing, STOP without submitting.')
        elif 'image' in refs:parts.append('If no motion slot, use image-to-video with this action description and disclose this.')
        else:parts.append('If no motion slot, do not submit.')
    body=director_text(c,repair)
    parts.append('Return the original downloadable MP4 here and report which inputs the actual video generator accepted, native duration, job ID if available. Never invent a receipt.')
    return tag,'【仅执行助手阅读，禁止把这段填入生成框】\n'+' '.join(parts)+'\n仅将分隔线后的导演稿用于视频生成，绑定附件和画幅时遵循上方要求。\n——中文导演稿——\n'+body
def register(commands):
    p=commands.add_parser('relay',help='本地逐镜交接和回读；客户端由 Codex 原生操控')
    p.add_argument('action',choices=['status','prepare','sent','accepted','unknown','collect','review','compare','select','repair','failed'])
    p.add_argument('manifest',type=Path)
    p.add_argument('--provider',choices=['Muse','Grok Bot'])
    for k in ('tag','receipt','note','file','port','reason'):
        p.add_argument('--'+k)
    p.add_argument('--review',type=Path)
    p.add_argument('--out',help='compare 输出不含声音的同步对照，使用新文件名')
def payload(folder,tag):
    return folder/(tag+'.mp4')
def validate_review(review,c,row):
    require(review.get('sha256')==row['media']['sha256'] and review.get('tag')==row['tag'],'审片指向另一版本')
    need=['motion','scene','continuity']
    for i in range(c.get('people',0)):
        need+=['identity'+str(i+1),'action'+str(i+1)]
    if c.get('actors'):
        proof=review.get('actual_refs',{})
        require(isinstance(proof,dict) and all(isinstance(proof.get(a['id']),str) and proof[a['id']].strip() for a in c['actors']),'缺分人实际输入回读，聊天附件不代表模型采用')
    if c.get('continuation'):need+=['seam','drift']
    if c.get('requires_voice'):need.append('voice')
    if c.get('technical_duo'):need+=['left','right']
    for step in need:
        q=review.get(step,{})
        require(type(q.get('pass')) is bool and q.get('note','').strip() and type(q.get('at')) in (float,int)
                and 0<=q['at']<row['media']['duration'],'缺时码审查 '+step)
    return all(review[k]['pass'] for k in need)
def apply(a):
    import fcntl
    mf=a.manifest.resolve(strict=True);root=mf.parent
    require(mf.suffix=='.json' and mf.stat().st_size<250000,'项目清单不合法')
    c,refs,binding=inputs(mf)
    folder=root/('relay-'+c['id']+'-'+c['shot'])
    require(not folder.is_symlink(),'交接目录不能是链接')
    folder.mkdir(mode=0o700,exist_ok=True)
    db=folder/'ledger.json'
    require(not (folder/'lock').is_symlink(),'锁文件异常')
    with open(folder/'lock','a') as guard:
        fcntl.flock(guard,fcntl.LOCK_EX)
        require(not db.is_symlink(),'回执位置异常')
        state=read(db) if db.is_file() else dict(history=[],events=[],selected={})
        alljobs=state['history']
        jobs=[x for x in alljobs if x['binding']==binding]
        def latest(code):
            return next((x for x in reversed(jobs) if x['code']==code),None)
        if a.action in ('status','compare'):
            result={'binding':binding,'selected':state['selected'].get(binding),'current':jobs,'older':[r['tag'] for r in alljobs if r['binding']!=binding],'fixture':bool(c.get('fixture'))}
            if c.get('actors'):
                result['cast_fingerprints']=dict(first_sha256=refs['image']['sha256'],actors_sha256=cast_digest(c,refs))
            if a.action=='compare':
                for j in jobs:
                    if j.get('media'):require(sha(payload(folder,j['tag']))==j['media']['sha256'],'归档文件已变化')
                result['ready']=all(latest(key(k)) and latest(key(k))['state'] in ('pass','reject','failed') for k in c['providers'])
                current=[latest(key(k)) for k in c['providers']]
                result['eligible']=[j['tag'] for j in current if j and j['state']=='pass']
                result['next']='review' if not result['ready'] else ('select' if result['eligible'] else 'hold')
                if a.out:
                    require(all(current),'尚有未建单入口')
                    result['preview']=comparison(root,folder,c,current,a.out)
            return result
        require(a.provider in c['providers'],'未指定本镜入口或入口不在本镜清单')
        code=key(a.provider);row=latest(code)
        if a.action in ('prepare','repair'):
            repair=a.action=='repair'
            if repair:
                require(not any(t in row.get('alerts',[]) for t in ('motion_port','image_port')) if row else False,'先解决输入端口，不盲目重投')
                require(row and a.tag==row['tag'] and row['state'] in ('reject','failed'),'仅允许修复本镜明确失败的最后版本')
                require(a.reason and a.reason.strip() and row['attempt']<=c.get('repair_limit',0),'缺具体修复描述或本次额度已用完')
            else:require(not row,'已经建单，回读状态，禁止重投')
            require(not any(x['code']==code and x['state'] in ('prepared','sent','accepted','unknown') for x in alljobs),'旧任务未决，先核原对话')
            n=row['attempt']+1 if row else 1
            tag,msg=packet(c,refs,code,n,a.reason if repair else '')
            require(not any(x['tag']==tag for x in alljobs),'版本号冲突，禁止覆盖')
            row=dict(tag=tag,code=code,provider=a.provider,attempt=n,binding=binding,files=refs,message=msg,model_prompt=director_text(c,a.reason if repair else ''),state='prepared',fixture=bool(c.get('fixture')))
            jobs.append(row);alljobs.append(row)
        else:
            require(row and row['tag']==a.tag,'迟到、错镜或跨版本回执，隔离后查原单')
            st=row['state']
            if a.action in ('sent','accepted','unknown','failed'):
                require(st in ('prepared','sent','accepted','unknown') and a.receipt and a.receipt.strip(),'缺当前回执或状态不符')
                require(st=='prepared' or a.action!='sent','禁止退回已发状态重投')
                require(a.action!='accepted' or a.note,'需说明真实受理依据')
                row.update(state=a.action,receipt=a.receipt,note=a.note)
            elif a.action=='collect':
                require(a.file and a.port in ('image','text','motion','both','unknown'),'核实回包来源，记录实际输入端口')
                p=Path(a.file).resolve(strict=True)
                require(p.is_file() and p.suffix.lower() in VIDEO,'需要客户端返回的视频')
                h=sha(p)
                if row.get('media',{}).get('sha256')==h:
                    require(sha(payload(folder,a.tag))==h,'归档文件已变化')
                    return dict(duplicate=True,tag=a.tag,state=st)
                require(st in ('sent','accepted','unknown') and a.receipt and a.tag in a.receipt,'取回前需回读包含该镜头标识的原对话')
                require(h not in [x['sha256'] for x in refs.values()] and not any(j.get('media',{}).get('sha256')==h for j in alljobs),'输入原片或重复回包，不可冒充新结果')
                data=inspect(p);require(data.get('frames',0)>0,'缺画面')
                dest=payload(folder,a.tag)
                if not dest.exists():
                    with p.open('rb') as src,dest.open('xb') as out:shutil.copyfileobj(src,out)
                require(not dest.is_symlink() and sha(dest)==h==data['sha256'],'回包冲突或内容变化')
                alerts=[]
                if abs(data['duration']-float(c['seconds']))>.126:alerts.append('duration')
                w,hgt=data['size'];u,v=map(int,c['aspect'].split(':'))
                if abs(w*v-hgt*u)>max(u,v):alerts.append('aspect')
                if data['changed_pairs']<4:alerts.append('check_local_motion')
                if c.get('requires_voice') and not data.get('signal'):alerts.append('audio')
                if (c.get('method')=='performance' or c.get('require_motion_port') or c.get('people',0)>1) and a.port!='both':alerts.append('motion_port')
                if 'image' in refs and a.port not in ('image','both'):alerts.append('image_port')
                if 'motion' in refs and 'image' not in refs and a.port not in ('motion','both'):alerts.append('motion_port')
                row.update(state='collected',media=data,file=dest.name,port=a.port,return_receipt=a.receipt,alerts=alerts)
            elif a.action=='review':
                require(st=='collected' and a.review,'先取回原片，再读独立审片记录')
                require(sha(payload(folder,a.tag))==row['media']['sha256'],'归档文件变动')
                r=read(a.review)
                if 'check_local_motion' in row['alerts'] and r.get('motion',{}).get('pass') is True:
                    require(r.get('local_motion_evidence') and row['media']['frames']>4,'全局变化不足，需实际局部运动复查')
                passed=validate_review(r,c,row) and not [e for e in row['alerts'] if e!='check_local_motion']
                row.update(state='pass' if passed else 'reject',review=r)
            elif a.action=='select':
                require(st=='pass' and a.reason,'只选审过的合格版本并记录原因')
                require(all(latest(key(k)) and latest(key(k))['state'] in ('pass','reject','failed') for k in c['providers']),'对照未完成')
                require(sha(payload(folder,a.tag))==row['media']['sha256'],'选片版本发生变化')
                state['selected'][binding]=dict(tag=a.tag,why=a.reason,sha256=row['media']['sha256'],fixture=bool(c.get('fixture')),path=str(payload(folder,a.tag).relative_to(root)),port=row['port'],receipt=row['return_receipt'],provider=row['provider'])
            else:raise ValueError('未知操作')
        state['events'].append(dict(at=int(time.time()),tag=row['tag'],action=a.action,receipt=a.receipt,reason=a.reason))
        require(inputs(mf)[2]==binding,'输入在执行中发生变化，回查原版本')
        write_atomic(db,state)
        return row

def comparison(root,folder,case,jobs,target):
    """Time-aligned, silent proof only; do not crop or stretch motion."""
    from common import binary
    import subprocess
    require(target and target.endswith('.mp4') and Path(target).name==target and ':' not in target,'对照文件使用项目目录下的新 MP4 名称')
    out=root/target
    require(not out.exists() and not out.is_symlink(),'文件已存在')
    clips=[]
    if case.get('motion'):clips.append(('REFERENCE',file_in(root,case['motion'],VIDEO)))
    for j in jobs:
        if j.get('file'):
            f=payload(folder,j['tag'])
            require(sha(f)==j['media']['sha256'],'文件不对应')
            clips.append((j['tag'],f))
    require(2<=len(clips)<=3,'需要实际取回两个可对照片段，或动作原片和一个候选')
    cmd=[binary('ffmpeg'),'-nostdin','-v','error','-xerror','-n']
    filters=[]
    for i,(tag,p) in enumerate(clips):
        cmd+=['-protocol_whitelist','file,pipe','-i',str(p)]
        filters.append(f"[{i}:v]setpts=PTS-STARTPTS,fps=25,scale=768:432:force_original_aspect_ratio=decrease:force_divisible_by=2,setsar=1,pad=768:478:(ow-iw)/2:46+(432-ih)/2:color=0x122330,drawtext=fontfile='/System/Library/Fonts/STHeiti Medium.ttc':text='{token(tag)}':fontsize=22:fontcolor=white:x=18:y=11[v{i}]")
    filters.append(''.join(f'[v{i}]' for i in range(len(clips)))+f'vstack=inputs={len(clips)}:shortest=1,format=yuv420p[out]')
    try:
        subprocess.run(cmd+['-filter_complex',';'.join(filters),'-map','[out]','-an','-c:v','libx264','-threads','3','-crf','17','-t',str(float(case['seconds'])),'-movflags','+faststart',str(out)],check=True,timeout=400)
    except subprocess.SubprocessError as e:raise ValueError('对照导出失败，核对本机编码和文本能力') from e
    return dict(file=target,media=inspect(out),kind='silent_comparison_only')
