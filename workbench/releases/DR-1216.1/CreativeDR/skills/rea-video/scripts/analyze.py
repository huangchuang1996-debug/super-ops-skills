"""Analyze a single local movie using the offline REA environment on this Mac."""
from pathlib import Path
import argparse,os,subprocess,tempfile,shutil,json
p=argparse.ArgumentParser()
p.add_argument('movie',type=Path)
p.add_argument('output',type=Path)
p.add_argument('--ocr',action='store_true')
a=p.parse_args()
v=a.movie.resolve(strict=True)
if not v.is_file() or v.suffix.lower() not in {'.mov','.mp4','.m4v','.mkv','.webm','.avi'}:p.error('需要本地视频文件')
o=a.output.resolve()
o.mkdir(exist_ok=False)
py=Path.home()/'.codex/skill-catalog/runtime/rea-79840bd/bin/python'
tools=Path.home()/'.local/bin'
with tempfile.TemporaryDirectory(dir=o) as td:
 env=dict(REA_VIDEO_MODELS=str(py.parents[1]/'models'),PATH=str(tools)+':/usr/bin:/bin',LANG='en_US.UTF-8',HOME=td,TMPDIR=td,OMP_NUM_THREADS='2',OPENBLAS_NUM_THREADS='1')
 policy='(version 1)(allow default)(deny network*)(deny file-write*)(allow file-write* (subpath '+json.dumps(str(o),ensure_ascii=False)+') (literal "/dev/null"))'
 cmd=['/usr/bin/sandbox-exec','-p',policy,str(py),'-IB','-m','rea_video','decompose',str(v),'-o',str(o),'--lang','zh','--no-vlm','--no-asr','--no-stems','--no-speakers','--no-moments','--workers','2']
 if not a.ocr:cmd.append('--no-ocr')
 raise SystemExit(subprocess.run(cmd,env=env,cwd=td,stdin=subprocess.DEVNULL).returncode)
