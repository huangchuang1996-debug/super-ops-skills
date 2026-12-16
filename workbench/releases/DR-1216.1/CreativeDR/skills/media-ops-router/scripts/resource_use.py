"""Read small, relevant evidence at planning time. No network, execution or implicit project scan."""
import hashlib,json,re,struct
from pathlib import Path
import studio_local
REF=Path(__file__).resolve().parents[1]/'references'
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1024*512),b''):h.update(block)
    return h.hexdigest()

def geometry(root,name):
    row=next(x for x in studio_local.offline_assets(name,5) if x['name']==name)
    p=Path(row['path'])
    p.relative_to((root/'offline-3d').resolve())
    if p.suffix.lower() not in ('.glb','.gltf'):raise ValueError('需三维软件重开')
    if p.suffix=='.glb':
        with p.open('rb') as fp:
            magic,ver,total,n,kind=struct.unpack('<4sIII4s',fp.read(20))
            if magic!=b'glTF' or ver!=2 or kind!=b'JSON' or n>4000000 or total!=p.stat().st_size:raise ValueError('GLB')
            data=json.loads(fp.read(n))
    else:data=json.loads(p.read_text())
    if row['kind']=='动作与姿势':
        track=next(t for t in data['animations'] if t.get('name')==name)
        times=[data['accessors'][x['input']] for x in track['samplers']]
        sec=max(x['max'][0] for x in times)-min(x['min'][0] for x in times)
        return p,f"{sec:g} 秒，{len(track['channels'])} 通道，{max(x['count'] for x in times)} 关键采样"
    bounds=[data['accessors'][s['attributes']['POSITION']] for m in data['meshes'] for s in m['primitives']]
    joints=sum(len(s['joints']) for s in data.get('skins',[]))
    return p,f"{len(data['meshes'])} 网格，{joints} 骨骼关节，{sum(b['count'] for b in bounds)} 顶点，{len(data.get('animations',[]))} 动作轨组"

def read_project(manifest,emit):
    path=Path(manifest).resolve(strict=True)
    if path.suffix!='.json' or path.stat().st_size>2000000:raise ValueError('需要小型项目 JSON 清单')
    data=json.loads(path.read_text())
    root=Path(data['root']).resolve(strict=True)
    path.relative_to(root)
    if root==Path('/') or root==Path.home() or Path.home().is_relative_to(root):raise ValueError('项目范围过宽')
    rows=[]
    if len(data['files'])>128:raise ValueError('改传当前镜头的素材清单')
    for rec in data['files']:
        role=rec['role']
        if rec.get('use') is not True and not re.search('原始舞步|同框|六视图|^动作预演$|收件|节拍',role) and not rec['path'].endswith(('xyz_yaw.json','逐帧核验.json')):continue
        p=(root/rec['path']).resolve(strict=True)
        if any(part.startswith('.') for part in p.relative_to(root).parts):raise ValueError('只读公开项目路径')
        p.relative_to(root)
        if p.suffix.lower() not in ('.png','.jpg','.mp4','.mov','.txt','.json') or not p.is_file() or p.stat().st_size>128*1024*1024:raise ValueError('范围或体积超限')
        if digest(p)!=rec['sha256']:raise ValueError('文件版本变化 '+p.name)
        rows.append((role,p,rec['sha256']))
    if not rows:raise ValueError('无可绑定的参考')
    w=data.get('window',{})
    for check in data.get('review_notes',[])[:2]:
        emit('项目复查',check['id'],path,check['observation'],check['apply'])
    for role,p,h in rows:
        if p.name.endswith('xyz_yaw.json'):
            r=json.loads(p.read_text())
            vals={k:[t for t in v if t[0] in w.get('check_frames',[])] for k,v in r['yaw_keys'].items()}
            emit('动作数据',p.name,p,str(vals),'核转向，角度有人工先验，原片优先',h)
        elif p.name.endswith('逐帧核验.json'):
            r=json.loads(p.read_text())
            emit('返修案例',p.name,p,str(r['status'])+' '+str({k:v['body_still_missing'] for k,v in r['derived_stats']['body_feet'].items()}),'未补齐的手脚单独复查，不按通过处理',h)
        elif role=='动作预演':
            emit('项目白模',p.name,p,str({k:v for k,v in w.items() if k!='check_frames'}),'按原片帧偏移对照，禁止当作人物来源',h)
        elif '收件' in role:
            emit('历史输入',p.name,p,p.read_text().splitlines()[0],'本次需实证动作与逐人参考同时绑定',h)
        elif '节拍' in role:
            hits=[s for s in p.read_text().splitlines() if re.match(r'^\d+\.\d+.*秒',s)]
            emit('分镜案例',p.name,p,' / '.join(hits[:9]),'用已有拆镜定位，冲突回看源片',h)
        else:emit('项目原件',role,p,p.name,'仅绑定对应身份、服装或原动作，首帧不跨时段复用',h)

def collect(a,d,v7,cards,explicit):
    root=studio_local.ROOT
    items=[]; gaps=d['gaps']
    def emit(group,name,path,detail,use,h=None):
        items.append(dict(group=group,id=name,source=str(path),sha256=h or digest(path),read=detail,apply=use))
    def guard(key,fn):
        try:fn()
        except (OSError,ValueError,KeyError,IndexError,TypeError,StopIteration,struct.error,AttributeError) as err:
            gaps.append(key+' 未核实：'+str(err)[:95])
    text=a.intent or ''
    track=a.change in ('subtitle','line','timing')
    proof=a.stage=='inspect'
    plate=bool(re.search('整盘|前盘|后盘|盘沿|那一盘|餐盘|盘子',text))
    product=plate or 'product' in a.focus or bool(re.search('产品|商品|菜品|原菜|包装',text))
    actor=bool(a.acting or a.people or 'performance' in a.focus or {'identity','solo'}&set(a.need) or re.search('舞蹈|双人舞|舞者|转背|背身|表演|演员|定妆',text))
    strict=a.workflow=='video-replica'
    pre=d['sequence']['method'] in ('cg','previs') or a.cloud_pose
    dance='舞' in text or 'dance' in a.need
    primary=explicit or (d.get('selected_card') or {}).get('id')
    if not explicit:
        if track:primary='VID-11'
        elif proof:primary='VID-12' if strict else 'DY-V6-10'
        elif a.cloud_pose:primary='DY-V6-04'
        elif pre:primary='VID-10'
        elif plate and re.search('揭|贴纸|遮挡',text):primary='VID-04'
        elif a.change=='face':primary='DY-V6-05'
        elif actor and strict and a.acting not in ('gaze','gesture'):primary='VID-08'
        elif product:primary='IMG-02'
        if primary in cards:
            d['selected_card']={k:value for k,value in cards[primary].items() if k in ('id','title','prompt','required_inputs','acceptance_checks','acceptance')}
            if all(x[0]!=primary for x in d.get('cards',[])):d.setdefault('cards',[]).append([primary,cards[primary]['title']])
    def card(k):
        c=cards[k];p=v7/'assets'/('platform_prompts_v6.json' if '-V6-' in k else 'commercial_prompts.json')
        prompt=c['prompt']
        if not prompt:raise ValueError('无正文')
        rules={'VID-08':('先逐帧','实际动作、朝向、机位分开写。衣服按人物图，步点按原片。'),
               'VID-04':('将新素材','只取遮挡方法。前景独立压住后层，揭动对象保留原像素。'),
               'IMG-02':('只选择','仅锁定已有视角与轮廓，不改变原摆盘、产品结构或灯光。'),
               'VID-11':('','只改目标轨，复查前后邻接点与总长。')}
        hint,use=rules.get(k,('','只取与当前范围一致的要点，不扩大执行。'))
        start=max(0,prompt.find(hint))
        emit('提示词',k,p,prompt[start:start+145],use)
    if primary:guard('提示卡 '+primary,lambda:card(primary))
    if plate and not pre and primary!='IMG-02' and not track and not proof:guard('产品保真',lambda:card('IMG-02'))
    if not track:
        if a.project_dir:
            base=Path(a.project_dir).resolve(strict=True)
            if not base.is_dir() or (base/'镜头资源.json').is_symlink():raise ValueError('请传当前项目目录与原始清单')
            if a.evidence_manifest:raise ValueError('同一镜只传一个已确认的项目来源')
            if (base/'镜头资源.json').is_file():
                a.evidence_manifest=base/'镜头资源.json'
        if a.evidence_manifest:
            local=[]
            guard('项目清单',lambda:read_project(a.evidence_manifest,lambda *r:local.append(r)))
            for row in local:emit(*row)
            if not local:
                d['resource_hold']='清单绑定失败，不使用错版或以通用动作补缺'
                return
        if (dance or plate) and not proof and not pre:
            def case():
                p=REF/'muse-methods-1216.txt'
                name='media-dance-choreography' if dance else 'reference_faithful_short_video'
                row=next(line for line in p.read_text().splitlines() if name+' |' in line and '采用动作:' in line)
                method=row.split('采用动作:')[1].split('只写没查。')[-1]
                loc=row.split('SKILL.md:')[1].split(' ')[0]
                emit('已复核纠错案例',name+':'+loc,p,method,'只在指定回正时核终点和原动作，不能补写不存在的拍子' if dance else '先辨明揭起的是整盘还是膜，仅整盘贴纸任务采用此法')
            if dance or re.search('揭|贴纸',text):guard('纠错案例',case)
        if actor or a.director:
            def omni():
                gaze=a.acting=='gaze' or '眼神' in text
                k,needle=('EMOTION','为每段指定') if gaze else ('BLOCKING','画面左右关系') if actor else ('CINEDANCE','从该场景')
                p=root/'omni/references'/(k+'.md')
                n,s=next((n,s) for n,s in enumerate(p.read_text().splitlines(),1) if needle in s)
                emit('导演',k+':'+str(n),p,s.split('（')[0][:94],'逐人记视线落点与启动时差' if gaze else '按画面左右分别追踪，过背身后按原人物复查')
            guard('导演正文',omni)
        def geo(name):
            p,info=geometry(root,name)
            emit('三维模型',name,p,info,'只检验遮挡和空间，禁止代替原盘' if name=='plate' else '仅可预演体积与站位，不能代替逐人动作')
        if plate and ('space' in a.focus or pre or '白模' in text):guard('餐盘白模',lambda:geo('plate'))
        if actor and not proof and not a.cloud_pose and not a.evidence_manifest and a.workflow not in ('image-design','image-replica') and (pre or '白模' in text or a.acting in ('replace','combined','body')) and not any(x['group']=='项目白模' for x in items):
            guard('人台',lambda:geo('Mannequin_Medium'))
        if not proof and not a.cloud_pose and a.workflow not in ('image-replica','image-design'):
            queries=list(a.asset[:2])
            if not queries and not strict and dance and not a.evidence_manifest:queries=['跳舞']
            if not queries and not strict and text and not a.evidence_manifest:
                q=re.search('端盘|托盘|端菜|喝茶|喝水|喝咖啡|端杯|取杯|推盘|推菜|起身|站起来|坐下|落座|走路|行走|讲解动作|合上笔记本|咖啡杯',text)
                if q:queries=[q[0]]
            def select(q):
                hits=studio_local.offline_assets(q,2)
                if not hits:gaps.append('三维库未命中 '+q)
                for hit in hits:
                    name=hit['name']
                    if any(x['id']==name for x in items):continue
                    if hit['kind']=='动作与姿势' and strict:continue
                    if not hit['path'].lower().endswith(('.gltf','.glb')):continue
                    path,info=geometry(root,name)
                    emit(hit['kind'],name,path,info,'仅用于预演节奏和空间，查足底接触与道具穿插，不能认定已适配')
            for q in queries:guard('预演资产',lambda:select(q))
        if actor and not pre and not a.cloud_pose and a.workflow not in ('image-replica','image-design'):
            path=Path(__file__).with_name('video_check.py')
            emit('轻量动作核查','光流追踪',path,'按原片起止帧核位移，失跟留空','人工复核手部接触与身份，禁用未部署模型')
        if a.move:
            def move():
                p=root/'shots.json'
                row=next(x for x in json.loads(p.read_text()) if a.move.casefold() in (x['code'].casefold(),x['id'].casefold()))
                p=root/'paths'/(row['id']+'.json')
                curve=json.loads(p.read_text())['path']
                row={'name':row['name'],'fps':row['fps'],'samples':len(curve),'first':curve[0],'last':curve[-1]}
                emit('运镜',a.move,p,str(row)[:220],'按所选轨迹规划，不覆盖锁定机位')
            guard('运镜库',move)
        available=(not a.offline and not proof and a.provider in ('auto','muse','compare')
                   and 'muse' not in d['sequence'].get('exclude',[]) and a.cloud_pose!='grokbot'
                   and a.workflow not in ('footage-edit','image-design','image-replica')
                   and a.method not in ('project','composite','cg') and (not pre or a.cloud_pose))
        if available and (actor or product or 'generate' in a.focus or a.workflow in ('ai-film','narrative-series')):
            def muse():
                p=REF/'muse-video-1216.md'
                lines=p.read_text().splitlines()
                keys=['reference_faithful_short_video'] if product and not actor else ['media-motion-reference' if strict else 'character-consistency'] if actor else []
                if a.cloud_pose:keys.append('cine-motion-workbench')
                elif actor and dance:keys.append('media-dance-choreography')
                else:keys.append('muse-video-prompt-skill')
                for k in keys:
                    ln=next(s for s in reversed(lines) if s.startswith('- '+k+' |'))
                    emit('Muse回包快照',k,p,ln.split('|')[1].strip(),'交接时复核原文与输入能力，不代表已调用')
            guard('Muse 快照',muse)
        if actor and a.workflow!='footage-edit' and (a.people or a.acting or 'identity' in a.need):
            def prepare_cast():
                p=REF/'muse-applied-1216.json'
                methods=json.loads(p.read_text())['items']
                for k in (['cine-motion-workbench'] if pre else ['character-consistency','character-continuity']):
                    line,rule=methods[k]
                    emit('方法快照',k+':'+line,p,rule,'仅本地参考，按镜头执行并单独验收')
            guard('人物与预演方法',prepare_cast)
        if not a.cloud_pose and not a.evidence_manifest and (actor or product or 'sound' in a.focus or text):
            def pointers():
                match={'分镜案例':'美食特写' if plate else '电影级产品' if product else '参考图身份' if strict and actor else '音乐卡点' if dance else '对白与表演' if actor else '逐秒时间轴'}
                for cat,pat in [('音效','甩镜|碰杯|脚步|玻璃|鼓掌'),('服装','西装|旗袍|礼服|衬衫'),('姿势','坐姿|跪姿|站姿|蹲姿')]:
                    term=re.search(pat,text)
                    if term and not (strict and cat in ('姿势','服装')) and not (cat=='音效' and a.music=='source'):match[cat]=term[0]
                with (REF/'library-1214.jsonl').open(encoding='utf8') as f:
                    for line in f:
                        row=json.loads(line);cat=row['group']
                        if cat in match and match[cat] in row['name']+' '+row['terms']:
                            d.setdefault('index_only',[]).append([row['id'],row['name'],row['url'] or row['loc']])
                            del match[cat]
                        if not match:break
                if match:gaps.append('目录未命中 '+','.join(match.values()))
            guard('专题索引',pointers)
    if any(x['group']=='Muse回包快照' for x in items):
        topic=('双人骨架白模预演' if a.cloud_pose else '按参考视频复刻双人舞' if strict and dance and a.people==2 else '按参考视频复刻人物表演' if strict and actor else '整盘揭贴' if plate and '揭' in text else '产品保真' if product else '舞蹈表演' if dance else '人物表演与连续性' if actor else '单镜头视频制作')
        d['muse_lookup']=lookup(topic)
    if a.brief:
        d['resources']=[[x['id'],x['read'][:55],x['apply']] for x in items if x['group']!='项目原件']
        if any(x['group']=='项目原件' for x in items):d['bound_files']=[x['id'] for x in items if x['group']=='项目原件']
        if d.get('index_only'):d['index_only']=[x[:2] for x in d['index_only']]
    else:d['resources']=items

def muse_note(c):
    text=c['brief']+' '+(c.get('model_prompt') or '')
    if re.search('舞|dance|背身|转背',text,re.I):topic='双人舞' if c.get('people')==2 else '舞蹈表演'
    elif re.search('整盘|盘沿|贴纸|菜品|产品|商品',text):topic='原菜原盘整盘揭贴' if '揭' in text else '产品保真'
    elif c.get('actors') or c.get('people'):topic='人物表演与连续性'
    else:topic='单镜头视频制作'
    if c.get('motion') or c.get('require_motion_port'):topic='按参考视频复刻'+topic
    return lookup(topic)

def lookup(topic):
    if not re.fullmatch(r'[一-鿿A-Za-z0-9 ]{1,50}',topic):raise ValueError('查库主题只用通用短词')
    return ('先运行 python3 ~/workspace/custom-skills/kavi-all-workbench/scripts/search_catalog.py --route "'+topic+
            '" 。再读命中技能正文，不把附件或原话拼入命令。'
            '本镜需素材时，按已授权的任务分对象查，优先核同项目原件。技术素材同等匹配时，已核文件优先于目录；指定编号不替换。'
            '必需的通用技术素材漏选或仅有目录时，补查工作台 cm16/entity-assets/assets.json 对应文件，标补查，勿重投。'
            '双角色须分开，模型与动作分查，通用循环不替原动作。核文件、依赖和所需字段，缺哪个单说哪个。'
            '回报条目、行号、本镜采用点和真实输入，文件附摘要前8位。区分查到、读取、实际采用和用户认可。不得擅改导演稿、生成数量或权限。')
