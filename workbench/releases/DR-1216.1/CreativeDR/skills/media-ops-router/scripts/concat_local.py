"""One trusted working copy per local stdio session. No daemon, server lookup or remote API."""
import os,sys,subprocess,threading,queue,contextlib,json,base64,time,hashlib
from pathlib import Path
WIN=os.name=='nt'
def engine():
    if WIN:return Path('D:/Codex-Creative/runtime/concat-0.2.14/concat.exe')
    return Path.home()/'.local/share/codex-video-20261214/concat/v0.2.14/concat-mcp'
def checked_binary():
    exe=engine()
    expected=exe.with_name('engine.sha256').read_text(encoding='ascii').strip()
    h=hashlib.sha256()
    with exe.open('rb') as fp:
        for b in iter(lambda:fp.read(1048576),b''):h.update(b)
    if expected!=h.hexdigest():raise RuntimeError('剪辑引擎已变动，请复核版本')
    return exe
TOOLS=set('concat_version project_create project_open project_save project_close project_get project_set_video media_probe media_import timeline_read clip_add clips_add_sequence clip_trim clips_split clips_move clips_remove clip_update title_add captions_add track_add export_start export_wait export_status export_cancel preview_frame'.split())
@contextlib.contextmanager
def session(folder):
    root=Path(folder).resolve(strict=True)
    if not root.is_dir() or root==Path.home() or root.parent==root or os.pathsep in str(root):raise ValueError('需要单独的工作副本目录')
    exe=checked_binary()
    env={k:v for k,v in os.environ.items() if k.upper() in ('PATH','WINDIR','SYSTEMROOT','TEMP','TMP','TMPDIR','LANG','SYSTEMDRIVE','COMSPEC','NUMBER_OF_PROCESSORS')}
    env['CONCAT_MCP_ROOTS']=str(root)
    profile=root/'.engine';profile.mkdir(exist_ok=True)
    if profile.resolve().parent!=root:raise ValueError('缓存位置异常')
    for key in ('HOME','USERPROFILE','LOCALAPPDATA','APPDATA','XDG_CACHE_HOME','XDG_CONFIG_HOME','XDG_DATA_HOME'):env[key]=str(profile)
    env['RAYON_NUM_THREADS']='3'
    cmd=[str(exe)]+(['--mcp'] if WIN else [])+['headless']
    proc=subprocess.Popen(cmd,env=env,cwd=root,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    q=queue.Queue()
    def read():
        try:
            for line in proc.stdout:
                if line.lstrip().startswith(b'{'):q.put(json.loads(line))
        finally:q.put(None)
    thread=threading.Thread(target=read,daemon=True);thread.start()
    index=0
    def rpc(method,params,notify=False,timeout=90):
        nonlocal index
        index+=1
        m=dict(jsonrpc='2.0',method=method,params=params)
        if not notify:m['id']=index
        proc.stdin.write((json.dumps(m)+'\n').encode());proc.stdin.flush()
        end=time.monotonic()+timeout
        while not notify:
            res=q.get(timeout=max(.1,end-time.monotonic()))
            if res is None:raise RuntimeError('Concat 意外退出 '+str(proc.poll()))
            if res.get('id')!=index:continue
            if 'error' in res:raise RuntimeError(str(res['error'])[:450])
            return res['result']
    try:
        rpc('initialize',dict(protocolVersion='2025-06-18',capabilities={},clientInfo=dict(name='local-edit',version='1')))
        rpc('notifications/initialized',{},True)
        available={x['name']:x['inputSchema'] for x in rpc('tools/list',{})['tools'] if x['name'] in TOOLS}
        def call(tool,**args):
            if tool not in available:raise ValueError(tool)
            if tool=='project_create':
                n=args['name']
                if not n.strip() or any(char in n for char in '/\\:') or n in ('.','..') or (root/n).exists():raise ValueError('用新名称创建副本')
                args['location']=str(root)
            for k in ('path','file','output','location'):
                if k in args:
                    f=(root/args[k]).resolve()
                    if root not in f.parents and not (k=='location' and root==f):raise ValueError('超出项目副本')
                    if k=='output' and f.exists():raise FileExistsError(f)
                    args[k]=str(f)
            if 'name' in args and tool=='project_save':raise ValueError('不覆盖或改名已有工程')
            result=rpc('tools/call',dict(name=tool,arguments=args),timeout=30+int(args.get('timeoutSeconds',90)))
            if result.get('isError'):raise RuntimeError(tool+' '+str(result.get('content'))[:550])
            data=result.get('structuredContent') or {}
            if tool=='preview_frame':
                data['image']=next((base64.b64decode(c['data']) for c in result['content'] if c.get('type')=='image'),None)
            return data
        version=call('concat_version')
        m=version['mcp']
        if m['mode']!='headless' or len(m['writesUnder'])!=1 or not root.samefile(m['writesUnder'][0]):raise RuntimeError('目录或模式不符')
        call.schemas=available;call.version=version
        yield call
    finally:
        with contextlib.suppress(BrokenPipeError):proc.stdin.close()
        try:proc.wait(6)
        except subprocess.TimeoutExpired:
            proc.terminate()
            try:proc.wait(3)
            except subprocess.TimeoutExpired:proc.kill();proc.wait()
        thread.join(2);proc.stdout.close()
if __name__=='__main__':
    with session(sys.argv[1]) as call:
        print(json.dumps(dict(mode=call.version['mcp'],available=sorted(call.schemas)),ensure_ascii=False))
