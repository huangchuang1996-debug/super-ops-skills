"""Project-local video orchestration. Emits plans for authorized native tools, never sends."""
import os, math, re
from pathlib import Path
from contextlib import contextmanager
from common import sha,read,now
from evidence import file_in,require,VIDEO,IMAGE
from relay import digest,write_atomic
from production import provider_key
from video_check import scan,patch,compare

PROVIDERS=('jimeng','libtv','muse','grokbot')
def register(commands):
    v=commands.add_parser('video',help='项目镜头、适配器、动作检查、返修和分平台成本')
    actions=v.add_subparsers(dest='op',required=True)
    for name in ('plan','reserve','receipt','collect','review','report','audit','patch','assets','settle','compare'):
        p=actions.add_parser(name)
        if name=='compare':
            p.add_argument('root',type=Path);p.add_argument('reference');p.add_argument('candidate')
            p.add_argument('settings')
            continue
        if name=='assets':
            p.add_argument('root',type=Path)
            p.add_argument('--item',action='append',nargs=4,required=True,metavar=('ID','ROLE','VERSION','PATH'))
            continue
        if name=='settle':
            p.add_argument('--ticket',required=True);p.add_argument('--cost',required=True,type=float)
            p.add_argument('--evidence',required=True)
        if name=='audit':
            p.add_argument('clip',type=Path);p.add_argument('--profile',type=Path)
            continue
        if name=='patch':
            p.add_argument('root',type=Path);p.add_argument('base');p.add_argument('donor');p.add_argument('output')
            p.add_argument('--span',nargs=2,type=int,required=True);p.add_argument('--offset',type=int,default=0)
            p.add_argument('--region',nargs=4,type=float,default=[0,0,1,1])
            continue
        p.add_argument('card',type=Path)
        if name=='report':continue
        p.add_argument('job')
        if name=='reserve':
            p.add_argument('--quote',required=True,type=float);p.add_argument('--authorization',required=True)
        if name=='receipt':
            p.add_argument('--ticket',required=True)
            p.add_argument('--failed',action='store_true')
        if name in ('collect','receipt'):
            p.add_argument('--cost',type=float);p.add_argument('--seconds',type=float)
        if name=='collect':
            p.add_argument('--file',required=True);p.add_argument('--ticket')
            p.add_argument('--used',nargs='*',default=[]);p.add_argument('--evidence',required=True)
        if name=='review':
            p.add_argument('--decision',choices=['pass','fix','hold'],required=True)
            p.add_argument('--note',required=True);p.add_argument('--span',type=int,nargs=2)
            p.add_argument('--checked',nargs='+',default=[])

def ident(s):
    require(isinstance(s,str) and re.fullmatch(r'[\w.-]{1,100}',s) and s not in ('.','..'),'无效编号')
    return s

def note(s):
    require(isinstance(s,str) and s.strip() and len(s)<=600 and '://' not in s,'请用简短本地证据说明，勿含链接或凭证')
    return s.strip()

def amount(x):
    require(type(x) in (int,float) and math.isfinite(x) and x>=0,'费用或耗时须为有限非负数')
    return x

@contextmanager
def ledger(root,project):
    import fcntl
    folder=root/'.video-flow'
    require(not folder.is_symlink(),'任务目录不可为链接')
    folder.mkdir(mode=0o700,exist_ok=True)
    path=folder/(ident(project)+'.json')
    with os.fdopen(os.open(str(path)+'.lock',os.O_RDWR|os.O_CREAT|os.O_NOFOLLOW,0o600),'r+') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        require(not path.is_symlink(),'记录不能为链接')
        db=read(path) if path.exists() else {'jobs':{},'assets':{},'events':[]}
        before=digest(db)
        yield db
        if before!=digest(db):write_atomic(path,db)

def inputs(root,c,k):
    job=c['jobs'][ident(k)]
    provider=provider_key(job['provider'])
    require(provider in PROVIDERS,'生成端不可用')
    refs={}
    for alias in job['inputs']:
        a=c['assets'][ident(alias)]
        path=file_in(root,a['path'],VIDEO|IMAGE)
        h=sha(path)
        require(h==a['sha256'],'素材变更，请另建版本 '+alias)
        refs[alias]=dict(path=a['path'],sha256=h,role=ident(a['role']),version=ident(a['version']))
    require(bool(job['send']) and len(refs)==len(job['inputs']) and set(job['send'])<=refs.keys(),'输入与发送清单不符')
    require(len(set(job['send']))==len(job['send']),'重复引用')
    ident(job['shot']);ident(job['model'])
    require(type(job.get('take',1))==int and job.get('take',1)>0,'试拍编号必须是正整数')
    require(job.get('prompt','').strip() and amount(job.get('seconds',0))>0,'缺少生成意图或时长')
    sig=digest(dict(project=c['project'],shot=job['shot'],provider=provider,model=job['model'],
              prompt=job['prompt'],duration=job['seconds'],params=job.get('params',{}),
              actual=[(refs[i]['role'],refs[i]['sha256']) for i in job['send']],take=job.get('take',1)))
    return job,provider,refs,sig

def adapter(root,job,p,refs,sig,run):
    # Return argument vectors or MCP arguments as data, never invoke a shell.
    keys=job['send']; roles=[refs[i]['role'] for i in keys]
    opt=job.get('params',{}); project=str(job.get('project_id') or '')
    if p in ('muse','grokbot'):
        relay_path=file_in(root,job['relay_card'],{'.json'})
        relay=read(relay_path)
        from relay import inputs as relay_inputs
        _,bound,*_=relay_inputs(relay_path)
        require(isinstance(bound,dict) and {r['sha256'] for r in bound.values()}=={refs[i]['sha256'] for i in keys},'relay 素材与授权发送范围不符')
        require(ident(relay['shot'])==job['shot'] and p in set(map(provider_key,relay['providers'])) and not relay.get('paused'),'旧派单卡与本镜不匹配')
        return dict(entry='route.py relay',provider=p,card=job.get('relay_card'),guide='references/relay.md',
                    attachments=[refs[i]['path'] for i in keys],instruction='复用同一个 relay 编号，原生操控，禁止重复投递')
    require(not set(opt)&{'count','duration','run','project_id','team_id'},'次数固定为1，项目和时长另列')
    require(project and keys and all(ident(x) for x in opt),'须指定当前画布及输入')
    for i in keys:
        ext=Path(refs[i]['path']).suffix.lower()
        if refs[i]['role'] in ('first','last','identity','product','scene'):require(ext in IMAGE,'参考图类型不符')
        if refs[i]['role']=='motion':require(ext in VIDEO,'驱动必须是视频')
    pair=roles in (['first'],['first','last'])
    if not pair:require(not set(roles)&{'first','last'},'首尾帧模式与多参考模式分开，勿降级为普通参考图')
    if p=='jimeng':
        wd=(root/job['workspace']).resolve()
        require(wd==root or root in wd.parents,'画布工作区越界')
        binding=read(file_in(root,str((wd/'.jimeng/config.json').relative_to(root)),{'.json'}))
        require(str(binding['projectId'])==project,'即梦画布不匹配')
        team=str(binding['space']['team_id'])
        require(str(job['team_id'])==team,'即梦空间不匹配')
        key=job.get('node') or 'shot/'+sig[:16]
        require(re.fullmatch(r'[\w.-]+/[\w.-]+',key),'仅单镜节点')
        def command(*a):return ['jimeng-novel',*a,'--team-id',team]
        create=command('node','create','--type','video','--key',key,'--model',job['model'],'--prompt',job['prompt'])
        for i in keys:
            val='file:'+str(root/refs[i]['path'])
            create+=['--'+refs[i]['role']+'-frame',val] if pair else ['--ref',i+'='+val]
        for n,v in dict(opt,duration=job['seconds']).items():create+=['--param',ident(n)+'='+str(v)]
        res=dict(cwd=str(wd),prepare=create,estimate=command('credit','estimate','--key',key),
                 check=command('node','get','--key',key),poll=command('node','result','--key',key,'--wait','480','--out','out/'+sig[:12]+'/'))
        if run:res['submit']=command('node','run','--key',key,'--async')
        return res
    nodes=job['nodes']
    for i in keys:
        require(str(nodes[i]['project_id'])==project and nodes[i]['sha256']==refs[i]['sha256'],'LibTV 节点绑定不符')
    ids=[ident(nodes[i]['id']) for i in keys]
    data=dict(projectId=project,name='shot-'+sig[:16]+('-run' if run else '-preview'),
              model=job['model'],prompt=' '.join('{{Node '+v+'}}' for v in ids)+' '+job['prompt'],
              params=dict(opt,duration=job['seconds'],count=1),run=run,idempotencyKey=sig[:32]+('-run' if run else '-preview'))
    if pair:
        data.update(startFrameNode=ids[0],intent='generate')
        if len(ids)==2:data.update(endFrameNode=ids[1],intent='interpolate')
    else:
        data.update(intent='reference')
        for i,v in zip(keys,ids):
            field='referenceVideoNodes' if Path(refs[i]['path']).suffix.lower() in VIDEO else 'referenceImageNodes'
            data.setdefault(field,[]).append(v)
    return dict(server='libtv',tool='generate_video',arguments=data,check=['doctor','get_model'],poll=['task_status','read_node'])

def summary(root,db):
    groups={}; rows=[]
    for key,r in db['jobs'].items():
        g=groups.setdefault(r['provider']+'/'+r['model'],dict(total=0,returned=0,passed=0,observed_cost=None,unknown_cost=0,elapsed=[]))
        g['total']+=1
        if r.get('cost') is None:g['unknown_cost']+=1
        else:g['observed_cost']=(g['observed_cost'] or 0)+r['cost']
        if 'elapsed' in r:g['elapsed'].append(r['elapsed'])
        status=r['state']
        if r.get('file'):
            try:ok=sha(file_in(root,r['file'],VIDEO))==r['qc']['sha256']
            except (OSError,ValueError):ok=False
            if not ok:status='artifact-missing-or-changed'
            else:
                g['returned']+=1
                if status=='pass':g['passed']+=1
        rows.append(dict(job=key,state=status,shot=r['shot'],provider=r['provider'],model=r['model'],alerts=r.get('qc',{}).get('warnings'),cost=r.get('cost'),elapsed=r.get('elapsed'),evidence=r.get('evidence'),
                         used=r.get('used'),review=r.get('review'),file=r.get('file')))
    for g in groups.values():
        g['mean_seconds']=sum(g['elapsed'])/len(g['elapsed']) if g['elapsed'] else None
        g['cost_per_pass']=g['observed_cost']/g['passed'] if g['passed'] and not g['unknown_cost'] else None
        g['pass_per_attempt']=g['passed']/g['total']
    return dict(by_provider_model=groups,jobs=rows,asset_versions=len(db['assets']),unit='各平台原单位，未折算')

def apply(a):
    if a.op=='compare':
        root=a.root.resolve(strict=True)
        return compare(file_in(root,a.reference,VIDEO),file_in(root,a.candidate,VIDEO),
                       read(file_in(root,a.settings,{'.json'})))
    if a.op=='assets':
        root=a.root.resolve(strict=True)
        catalog={}
        for key,role,version,path in a.item:
            require(key not in catalog,'资产编号重复')
            catalog[ident(key)]=dict(path=path,role=ident(role),version=ident(version),ready=False,
                                     sha256=sha(file_in(root,path,IMAGE|VIDEO)))
        return catalog
    if a.op=='audit':
        clip=a.clip.resolve(strict=True)
        require(clip.suffix.lower() in VIDEO,'请提供本机视频')
        return scan(clip,read(a.profile) if a.profile else {})
    if a.op=='patch':
        root=a.root.resolve(strict=True);dest=(root/a.output).resolve()
        require(root in dest.parents,'输出越界')
        return patch(file_in(root,a.base,VIDEO),file_in(root,a.donor,VIDEO),dest,*a.span,a.offset,a.region)
    card=a.card.resolve(strict=True);root=card.parent;c=read(card)
    with ledger(root,c['project']) as db:
        if a.op=='report':return summary(root,db)
        k=a.job;j,p,refs,sig=inputs(root,c,k)
        jobs=db['jobs'];old=jobs.get(k)
        for key,r in jobs.items():
            require(r['fingerprint']!=sig or key==k,'相同任务已登记，先回读 '+key)
        context=digest([j,refs,c.get('review_fields')])
        if old:require(context==old['context'],'任务或素材有变，保留旧记录并另建版本')
        for alias,v in refs.items():
            require(db['assets'].get(alias,v)==v,'资产版本已锁，使用新编号 '+alias)
        if not old and a.op in ('plan','reserve'):
            require(p not in set(map(provider_key,c.get('exclude',[]))),'已排除该生成端')
        if a.op=='plan':
            if old:
                check={}
                if not old.get('archive') and old['state'] in ('accepted','reserved'):
                    if p=='jimeng':
                        spec=adapter(root,j,p,refs,sig,False)
                        check={n:spec[n] for n in ('cwd','check','poll')}
                    elif p=='libtv' and old.get('ticket'):
                        check=dict(server='libtv',tool='task_status',arguments=dict(task_id=old['ticket'],project_id=str(j['project_id'])))
                    else:check={'instruction':'核对原会话或项目既有任务，不再提交'}
                return dict(state=old['state'],ticket=old.get('ticket'),next='只回读，不重新提交',fingerprint=sig,recovery=check,
                            file=old.get('file'),node=old.get('node'),review=old.get('review'))
            if j.get('archive_only'):return dict(state='archive-only',next='collect',fingerprint=sig)
            require(not c.get('paused'),'项目暂停')
            return dict(fingerprint=sig,send=j['send'],local_only=sorted(set(refs)-set(j['send'])),
                        authorized=False,plan=adapter(root,j,p,refs,sig,False))
        entry=old or dict(fingerprint=sig,context=context,provider=p,model=j['model'],shot=j['shot'],
                          inputs=list(refs),send=j['send'],state='new',node=j.get('node'),project_id=j.get('project_id'))
        out={}
        if a.op=='settle':
            require(old and old.get('ticket')==a.ticket and old.get('cost') is None,'仅补录同回执未结费用')
            entry.update(cost=amount(a.cost),billing_evidence=note(a.evidence))
        elif a.op=='reserve':
            require(not old and not c.get('paused') and not j.get('archive_only'),'已提交、暂停或仅归档')
            for i in j['send']:require(c['assets'][i].get('ready') is True,'须核对发送素材 '+i)
            require(not set(j.get('required',[]))-set(j['send']),'缺少必要输入')
            if j.get('strict_motion'):
                require('motion' in [refs[i]['role'] for i in j['send']] and j.get('binding_evidence'),'严格动作缺真实驱动或端口证据')
            require(j.get('input_check','').strip(),'需记录模型端口与输入检查')
            if j.get('repair_of'):
                parent=jobs[j['repair_of']]
                require(parent['state']=='fix' and parent['shot']==j['shot'] and j['span']==parent['review']['span'],'仅返修失败镜头指定区间')
            cap=amount(c['limits'][p]);quote=amount(a.quote)
            prior=[v for v in jobs.values() if v['provider']==p and not v.get('archive')]
            charge=[v.get('cost',v.get('quote')) for v in prior]
            require(None not in charge and sum(charge)+quote<=cap,'超额或存在未知费用')
            entry.update(state='reserved',quote=quote,authorization=note(a.authorization))
            out['handoff']=adapter(root,j,p,refs,sig,True)
            if p=='jimeng':
                entry['node']=out['handoff']['check'][4]
                require(not any(v.get('node')==entry['node'] and v.get('project_id')==j.get('project_id') for v in jobs.values()),'节点已存在')
        elif a.op in ('receipt','collect'):
            archive=not old and j.get('archive_only') and a.op=='collect'
            require(archive or entry['state'] in ('reserved','accepted'),'必须先锁定提交，已取回不可再提交')
            ticket=note(a.ticket or entry.get('ticket',''))
            require(entry.get('ticket',ticket)==ticket and all(v.get('ticket')!=ticket or n==k or v['provider']!=p for n,v in jobs.items()),'任务回执重复或不匹配')
            entry.update(ticket=ticket,archive=bool(archive))
            if a.cost is not None:
                require(entry.get('cost',a.cost)==a.cost,'已有不同结算金额，先核对回执')
                entry['cost']=amount(a.cost)
            if a.seconds is not None:entry['elapsed']=amount(a.seconds)
            if a.op=='receipt':
                entry['state']='failed' if a.failed else 'accepted'
            else:
                require(set(a.used)<=set(j['send']),'实用素材与发送清单不符')
                qc=scan(file_in(root,a.file,VIDEO),dict({'seconds':j['seconds']},**j.get('qc',{})))
                entry.update(file=a.file,qc=qc,used=a.used,evidence=note(a.evidence),state='returned')
                out.update(qc=qc)
        elif a.op=='review':
            require(old and old['state'] in ('returned','hold'),'请先取回新版本')
            require(sha(file_in(root,old['file'],VIDEO))==old['qc']['sha256'],'回片已变更')
            if a.decision=='pass':
                require(set(c['review_fields'])<=set(a.checked) and c['review_fields'],'验收项不完整')
                require(set(j.get('required',j['send']))<=set(old['used']),'未核实生成端实际使用的参考')
                require(not old['qc']['warnings'] or 'warnings' in a.checked,'还有异常未复看')
            if a.decision=='fix':
                require(a.span and 0<=a.span[0]<a.span[1]<=old['qc']['frames'],'指定原片待修范围 [起帧,止帧)')
            entry.update(state=a.decision,review=dict(note=note(a.note),checked=a.checked,span=a.span))
        db['assets'].update(refs);jobs[k]=entry
        db['events'].append(dict(time=now(),job=k,operation=a.op,state=entry['state'],cost=entry.get('cost'),review=entry.get('review')))
        return dict(out,job=k,state=entry['state'],fingerprint=sig,external_dispatch=False)
