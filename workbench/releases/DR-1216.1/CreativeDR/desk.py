"""Project-local, offline. Run from any directory with Python 3.9+."""
import argparse,hashlib,json,re,shutil,subprocess,sys,tempfile,zipfile,os
from pathlib import Path as P
R=P(__file__).resolve().parent
K=R/'skills/media-ops-router'
V='DR-1216.1'
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def req(ok,msg):
 if not ok:raise ValueError(msg)
def js(x):return json.dumps(x,ensure_ascii=False,indent=2)
def verify():
 m=json.loads((R/'MANIFEST.json').read_text())
 for f,h in m.items():
  p=R/f
  req(R in p.resolve().parents and not p.is_symlink() and p.is_file() and sha(p)==h,'文件不符 '+f)
 extra=[str(p.relative_to(R)) for p in R.rglob('*') if p.is_file() and str(p.relative_to(R)) not in m and p.name not in ['MANIFEST.json','.DS_Store'] and '__pycache__' not in p.parts]
 req(not extra,'版本目录混入文件 '+repr(extra[:4]))
 return dict(version=V,files=len(m),skills=sum(i.endswith('/SKILL.md') for i in m),manifest=sha(R/'MANIFEST.json'))
def run(*args):
 p=subprocess.run(list(map(str,args)),capture_output=True,text=True,timeout=150)
 req(not p.returncode,(p.stderr or p.stdout)[-650:])
 return p.stdout
def route(*args):return json.loads(run(sys.executable,'-B',K/'scripts/route.py',*args))
def check():
 a=verify();a['tests']={};a['errors']={}
 def test(name,f):
  try:a['tests'][name]=f()
  except Exception as e:a['errors'][name]=str(e)
 def team(i):
  x=route('crew','--brief','--workflow',i,'--stage','make','--strategy')
  req(x.get('gaps')==[] and not x['external_dispatch'] and not x['generation_authorized'],str(x.get('gaps')))
  return x['owner']
 for i in 'social-carousel image-replica image-design ai-film footage-edit copy-directing motion-explainer video-replica'.split():test(i,lambda:team(i))
 def note():
  z=route('xhs-plan','--intent','note','--local-only','--have','topic')['steps']
  req(z and all(P(i['path']).is_file() for i in z if i.get('kind')=='skill'),'笔记入口缺失')
  return [i.get('skill') for i in z]
 test('note',note)
 def video():
  with tempfile.TemporaryDirectory() as root:
   p=P(root)/'smoke.mp4'
   run('ffmpeg','-v','error','-f','lavfi','-i','testsrc2=size=180x320:rate=24:duration=2','-pix_fmt','yuv420p',p)
   z=route('video','audit',p)
   req(z['frames']==48 and z['size']==[180,320] and z['changed_pairs']>0,'视频实物复验失败')
   return {i:z[i] for i in ['frames','size','motion_backend','technical','changed_pairs','sha256']}
 test('video',video)
 def regression():
  p=subprocess.run([sys.executable,'-B',K/'tests/test_video_flow.py'],text=True,capture_output=True,timeout=180)
  req(p.returncode==0 and 'Ran 7 tests' in p.stderr,p.stderr[-520:])
  return p.stderr.strip()
 test('offline',regression)
 a['status']='partial' if a['errors'] else 'core-pass'
 return a
def activate(role,workspace):
 a=check();w=P(workspace).resolve(strict=True)
 req(not a['errors'],js(a))
 req(w in R.parents and w!=P.home() and w!=P('/'),'版本目录须在独立媒体工作区内')
 f=w/'AGENTS.md';req(not f.is_symlink(),'请先核对符号链接')
 old=f.read_text() if f.exists() else ''
 tag='<!-- creative-dr:begin -->';end='<!-- creative-dr:end -->'
 piece=f'{tag}\n仅本工作台的内容创作启用 {V}，本端角色 {role}。新任务先读 {R.relative_to(w)}/START_HERE.md 及对应入口。Dot 主导，Muse 协作。保留项目锁定和未结回执，创作止于审片交件，不自动外发、发布、付费或部署模型。\n{end}'
 req(old.count(tag)==old.count(end)<=1 and (tag not in old or old.index(tag)<old.index(end)),'旧标记冲突')
 data=old[:old.index(tag)]+piece+old[old.index(end)+len(end):] if tag in old else old+('\n' if old else '')+piece+'\n'
 if data!=old:
  if f.exists():
   b=w/('AGENTS.before-'+sha(f)[:16]+'.md')
   if not b.exists():shutil.copy2(f,b)
   req(sha(b)==sha(f),'备份冲突');a['backup']=str(b)
  with tempfile.NamedTemporaryFile(mode='w',dir=w,delete=False) as t:t.write(data)
  os.replace(t.name,f)
 req(piece in f.read_text(),'写入未回读')
 return dict(a,workspace=str(w),role=role,entry_sha256=sha(f),status='registered-pending-new-chat')
def pack(file,kind,job,rev,files,parent):
 req(re.fullmatch('[A-Za-z0-9_-]{1,64}',job) and rev>0,'任务号或版本错误')
 req(kind=='task' or parent,'回包需关联任务包')
 if parent:
  prev=read(parent)
  req(prev['job']==job and prev['rev']==rev and prev['kind']=='task','任务不匹配')
 paths=[P(i) for i in files]
 req(len(paths)==len(set(i.name.casefold() for i in paths)) and len(paths)<=80,'文件同名或超过80项')
 for p in paths:req(p.is_file() and not p.is_symlink() and valid(p.name),'只收明确点选的正文、清单和媒体')
 m=dict(version=V,kind=kind,job=job,rev=rev,parent=sha(parent) if parent else None,files={p.name:sha(p) for p in paths})
 with zipfile.ZipFile(file,'x',zipfile.ZIP_STORED) as z:
  z.writestr('handoff.json',js(m))
  for p in paths:z.write(p,'files/'+p.name)
 return read(file)
def valid(n):
 return re.fullmatch(r'[\w（）、 —-][\w .、（）—-]*\.(?:md|txt|json|csv|srt|png|jpg|jpeg|webp|mp4|mkv|mov|wav|mp3|pdf|psd|svg)',n,re.I) and not re.search(r'credential|cookie|token|secret|password|密钥|凭据',n,re.I)
def read(file,parent=None):
 with zipfile.ZipFile(file) as z:
  req(len(z.infolist())<=81 and sum(i.file_size for i in z.infolist())<4*1024**3 and z.getinfo('handoff.json').file_size<1048576,'超限')
  m=json.loads(z.read('handoff.json'))
  req(m['version']==V and m['kind'] in ('task','result') and m['files'] and sorted(z.namelist())==sorted(['handoff.json']+['files/'+i for i in m['files']]),'清单异常')
  if parent:
   x=read(parent);req(m['parent']==sha(parent) and m['job']==x['job'] and m['rev']==x['rev'] and x['kind']=='task' and m['kind']=='result','关联不符')
  for n,h in m['files'].items():
   req(valid(n),'文件名错误')
   with z.open('files/'+n) as f:
    g=hashlib.sha256()
    for b in iter(lambda:f.read(1048576),b''):g.update(b)
    req(g.hexdigest()==h,'摘要错误')
  return dict(m,archive=sha(file),parent_verified=bool(parent))
if __name__=='__main__':
 p=argparse.ArgumentParser();sub=p.add_subparsers(dest='op',required=True)
 for k in ['verify','check']:sub.add_parser(k)
 q=sub.add_parser('activate');q.add_argument('role',choices=['dot','muse']);q.add_argument('workspace')
 q=sub.add_parser('pack');q.add_argument('kind',choices=['task','result']);q.add_argument('job');q.add_argument('rev',type=int);q.add_argument('archive');q.add_argument('files',nargs='+');q.add_argument('--parent')
 q=sub.add_parser('read');q.add_argument('archive');q.add_argument('--parent')
 a=p.parse_args()
 if a.op=='pack':result=pack(a.archive,a.kind,a.job,a.rev,a.files,a.parent)
 elif a.op=='read':result=read(a.archive,a.parent)
 elif a.op=='activate':result=activate(a.role,a.workspace)
 else:result=check() if a.op=='check' else verify()
 print(js(result));sys.exit(2 if result.get('errors') else 0)
