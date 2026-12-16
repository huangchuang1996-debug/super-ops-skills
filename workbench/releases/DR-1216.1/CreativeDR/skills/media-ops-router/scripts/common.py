"""Small portable primitives. No credentials or browser-profile access."""
import hashlib,json,os,shutil,subprocess,sys
from pathlib import Path
from datetime import datetime,timezone

def home():return Path(__file__).resolve().parents[3]
def now():return datetime.now(timezone.utc).isoformat()
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def write(p,data):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def config():
    p=home()/'media-ops/config.json'
    return read(p) if p.is_file() else {}
def binary(name,required=True):
    v=config().get('binaries',{}).get(name)
    if v:
        p=Path(v);p=p if p.is_absolute() else home()/p
        if p.is_file():return str(p)
    found=shutil.which(name)
    if found:return found
    if required:raise ValueError('缺少运行依赖：'+name+'；运行复用包setup_runtime.py或配置media-ops/config.json')
    return None
def model():
    p=Path(config().get('model') or 'runtimes/media-ops-whisper/models/ggml-small-q5_1.bin')
    return p if p.is_absolute() else home()/p
def environment():
    env=os.environ.copy();dirs=[]
    for name in ('ffmpeg','ffprobe','node','bun','whisper-cli'):
        p=binary(name,False)
        if p:dirs.append(str(Path(p).parent))
    env['PATH']=os.pathsep.join(dict.fromkeys(dirs+[env.get('PATH','')]))
    env['PYTHONUTF8']='1'
    return env
def run(argv,timeout=600,**kw):
    if kw.get('text') and 'encoding' not in kw:kw.update(encoding='utf-8',errors='replace')
    return subprocess.run([str(x) for x in argv],check=True,timeout=timeout,env=environment(),**kw)
def probe(p):
    r=run([binary('ffprobe'),'-v','error','-show_streams','-show_format','-of','json',p],capture_output=True,text=True)
    return json.loads(r.stdout)
def fresh(p):
    p=Path(p).resolve()
    if p.exists() and (not p.is_dir() or any(p.iterdir())):raise ValueError('输出目录非空：'+str(p))
    p.mkdir(parents=True,exist_ok=True);return p
