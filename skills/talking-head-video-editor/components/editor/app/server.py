#!/usr/bin/env python3
"""Local-only transcript video editor. Standard library server; no cloud calls."""
import argparse
import json
import mimetypes
import os
import re
import secrets
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from http.cookies import SimpleCookie, CookieError
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, unquote
from media_tools import choose_ffmpeg

HERE=Path(__file__).resolve().parent
PROJECT_DIR=None
PROJECT=None
REVIEW_MARKS=None
EXPORTS=None
SUBTITLE_REVIEW=None
ACCESS_TOKEN=None
EXPECTED_HOST=None
FONT_DIR=HERE.parent/'assets'
FFMPEG,FFMPEG_ENV=choose_ffmpeg()
JOB={'state':'idle','progress':'','file':None,'error':None}
JOB_LOCK=threading.Lock()
SAVE_LOCK=threading.Lock()
MARK_LOCK=threading.Lock()

def load_review_marks():
 if not REVIEW_MARKS.is_file():return {'revision':0,'ids':[]}
 data=json.loads(REVIEW_MARKS.read_text(encoding='utf-8'))
 if not isinstance(data,dict) or type(data.get('revision')) is not int or not isinstance(data.get('ids'),list):
  raise ValueError('标注文件格式无效')
 return data

def save_review_marks(data):
 old=load_review_marks()
 if not isinstance(data,dict) or data.get('revision')!=old['revision']:
  raise ValueError('标注已在另一个页面更新；请刷新页面后再操作')
 ids=data.get('ids')
 if not isinstance(ids,list) or len(ids)>1000 or any(not isinstance(x,str) or not x or len(x)>80 for x in ids) or len(set(ids))!=len(ids):
  raise ValueError('标注句段 ID 无效')
 result={'revision':old['revision']+1,'ids':ids}
 tmp=REVIEW_MARKS.with_suffix('.tmp')
 tmp.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
 os.replace(tmp,REVIEW_MARKS)
 return result

def load_project():
 return json.loads(PROJECT.read_text(encoding='utf-8'))

def resolve_source(source):
 return Path(source)

def normalize_intervals(items,duration):
 out=[]
 for pair in sorted(items,key=lambda x:x[0]):
  a,b=float(pair[0]),float(pair[1]);a=max(0,min(duration,a));b=max(0,min(duration,b))
  if b-a<0.03:continue
  if out and a<=out[-1][1]+0.015:out[-1][1]=max(out[-1][1],b)
  else:out.append([round(a,3),round(b,3)])
 return out

def effective_intervals(data):
 out=normalize_intervals(data['kept_intervals']+data.get('audio_restores',[]),data['source_duration'])
 for a,b in normalize_intervals(data.get('silence_cuts',[]),data['source_duration']):
  next_out=[]
  for x,y in out:
   if b<=x or a>=y:next_out.append([x,y])
   else:
    if a-x>=0.03:next_out.append([x,a])
    if y-b>=0.03:next_out.append([b,y])
  out=next_out
 return normalize_intervals(out,data['source_duration'])

def manual_kept_tokens(data):
 intervals=normalize_intervals(data['kept_intervals'],data['source_duration'])
 return [t for t in data['transcript'] if any(a<=(t['start']+t['end'])/2<=b for a,b in intervals)]

def alignment_conflicts(data):
 intervals=effective_intervals(data)
 return [t for t in manual_kept_tokens(data) if not any(a<=(t['start']+t['end'])/2<=b for a,b in intervals)]

def validate_segments(segments, token_count, duration):
 if not isinstance(segments,list) or not segments or len(segments)>token_count:
  raise ValueError('句段数据无效')
 next_token=0;last_end=0;ids=set();clean=[]
 for item in segments:
  if not isinstance(item,dict):raise ValueError('句段数据无效')
  first,last=item.get('first'),item.get('last')
  if type(first) is not int or type(last) is not int or first!=next_token or last<first or last>=token_count:
   raise ValueError('句段必须连续覆盖原始逐字稿')
  try:start,end=float(item['start']),float(item['end'])
  except (KeyError,TypeError,ValueError):raise ValueError('句段时间无效')
  if not (0<=start<end<=duration and start>=last_end-0.02):
   raise ValueError('句段时间交叉或超出原片')
  ident=item.get('id')
  if not isinstance(ident,str) or not ident or len(ident)>80 or ident in ids:
   raise ValueError('句段 ID 无效')
  ids.add(ident)
  corrected=item.get('text')
  if corrected is not None and (not isinstance(corrected,str) or len(corrected)>1000):
   raise ValueError('句段校对文字无效')
  row={'id':ident,'first':first,'last':last,'start':round(start,3),'end':round(end,3)}
  if corrected is not None:row['text']=corrected
  clean.append(row);next_token=last+1;last_end=end
 if next_token!=token_count:raise ValueError('句段未覆盖全部逐字稿')
 return clean

def save_project(data):
 old=load_project()
 if not isinstance(data,dict):raise ValueError('项目数据无效')
 if data.get('revision')!=old.get('revision'):
  raise ValueError('当前页面是旧版本，已阻止覆盖新剪辑；请刷新页面读取最新保存决定')
 if data.get('source')!=old['source'] or data.get('source_duration')!=old['source_duration']:
  raise ValueError('素材路径或时长不可从页面修改')
 if data.get('reference_video')!=old.get('reference_video') or data.get('title')!=old.get('title'):
  raise ValueError('项目标题或参考素材不可从页面修改')
 if data.get('subtitle_alignment_verified')!=old.get('subtitle_alignment_verified'):
  raise ValueError('字幕核准状态不可从项目保存请求修改')
 if set(data)-set(old)-{'audio_restores','segments'}:
  raise ValueError('项目含有不支持的字段')
 if len(data.get('transcript',[]))!=len(old['transcript']):
  raise ValueError('转写词数量不可从页面修改')
 for new,prev in zip(data['transcript'],old['transcript']):
  if (new.get('id'),new.get('start'),new.get('end'))!=(prev['id'],prev['start'],prev['end']):
   raise ValueError('词的源时间不可从页面修改')
  if not isinstance(new.get('text'),str) or len(new['text'])>100:
   raise ValueError('校对文字无效')
 data['kept_intervals']=normalize_intervals(data.get('kept_intervals',[]),old['source_duration'])
 data['audio_restores']=normalize_intervals(data.get('audio_restores',old.get('audio_restores',[])),old['source_duration'])
 data['silence_cuts']=normalize_intervals(data.get('silence_cuts',old.get('silence_cuts',[])),old['source_duration'])
 if 'segments' in data:
  data['segments']=validate_segments(data['segments'],len(old['transcript']),old['source_duration'])
 data['revision']=int(old.get('revision',0))+1
 tmp=PROJECT.with_suffix('.tmp')
 tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
 os.replace(tmp,PROJECT)
 return data

def subtitle_reviewed(data):
 if not SUBTITLE_REVIEW.is_file():return False
 try:review=json.loads(SUBTITLE_REVIEW.read_text(encoding='utf-8'))
 except (OSError,ValueError):return False
 return review.get('revision')==data.get('revision') and review.get('confirmed') is True

def save_subtitle_review(data):
 current=load_project()
 if not isinstance(data,dict) or data.get('confirmed') is not True or data.get('revision')!=current.get('revision'):
  raise ValueError('请先核对当前版本字幕，再明确确认该版本')
 review={'revision':current['revision'],'confirmed':True,'confirmed_at':datetime.now().isoformat(timespec='seconds')}
 temporary=SUBTITLE_REVIEW.with_suffix('.tmp')
 temporary.write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding='utf-8')
 os.replace(temporary,SUBTITLE_REVIEW)
 return review

def make_captions(data,intervals,folder):
 entries=[];out_base=0
 for a,b in intervals:
  for token in data['transcript']:
   lo,hi=token['start'],token['end']; mid=(lo+hi)/2
   if a<=mid<=b and token['text'].strip():
    entries.append((max(0,out_base+lo-a),min(out_base+b-a,out_base+hi-a),token['text']))
  out_base+=b-a
 cues=[];cur=[];st=0;en=0
 def flush():
  nonlocal cur,st,en
  if cur:
   value=''.join(cur).strip(' ,，。')
   if value:cues.append((max(0,st),max(st+0.15,en),value))
  cur=[]
 for a,b,word in entries:
  if not cur:st=a
  if cur and ((b-st>3.3 and len(''.join(cur))>8) or len(''.join(cur))+len(word)>24):flush();st=a
  cur.append(word);en=b
  if word.endswith(('。','？','!','！')) and en-st>0.8:flush()
 flush()
 def srt_time(t):
  ms=round(t*1000);h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000)
  return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
 def ass_time(t):
  cs=round(t*100);h,cs=divmod(cs,360000);m,cs=divmod(cs,6000);s,cs=divmod(cs,100)
  return f'{h}:{m:02d}:{s:02d}.{cs:02d}'
 (folder/'字幕草稿.srt').write_text(''.join(f'{i}\n{srt_time(a)} --> {srt_time(b)}\n{v}\n\n' for i,(a,b,v) in enumerate(cues,1)),encoding='utf-8')
 header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1728
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Noto Sans CJK SC Medium,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,3,0,2,65,65,28,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
 (folder/'字幕.ass').write_text(header+''.join(f'Dialogue: 0,{ass_time(a)},{ass_time(b)},Main,,0,0,0,,{v.replace("{", "（").replace("}", "）")}\n' for a,b,v in cues),encoding='utf-8')
 return len(cues)

def export_worker(burn):
 try:
  data=load_project(); source=resolve_source(data['source'])
  if not source.is_file():raise FileNotFoundError(f'找不到原片：{source}')
  if not FFMPEG:raise FileNotFoundError('找不到本机 FFmpeg')
  intervals=effective_intervals(data)
  if not intervals:raise ValueError('当前没有保留的画面')
  conflicts=alignment_conflicts(data)
  if burn and not subtitle_reviewed(data):raise ValueError(f'当前版本的字幕尚未明确核准（其中 {len(conflicts)} 个保留字词与去停顿区冲突）；请先导出无字幕审片版')
  folder=EXPORTS/datetime.now().strftime('%Y%m%d_%H%M%S_%f');folder.mkdir(parents=True,exist_ok=False)
  (folder/'保留口播全文.txt').write_text(''.join(t['text'] for t in manual_kept_tokens(data)),encoding='utf-8')
  (folder/'字幕对齐说明.txt').write_text(f'当前有 {len(conflicts)} 个手动保留字词的原始时间落在去停顿区间。字幕草稿由旧逐词时间生成，尚未逐句校准；保留口播全文.txt 不因去停顿而删字。\n',encoding='utf-8')
  env=FFMPEG_ENV
  def encode(i,pair):
   a,b=pair;target=folder/f'clip_{i:03d}.mp4'
   cmd=[FFMPEG,'-hide_banner','-loglevel','error','-y','-ss',f'{a:.3f}','-i',str(source),'-t',f'{b-a:.3f}',
    '-map','0:v:0','-map','0:a:0','-r','30','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','18',
    '-c:a','aac','-b:a','160k','-ar','48000','-ac','1','-movflags','+faststart',str(target)]
   p=subprocess.run(cmd,capture_output=True,text=True,env=env)
   if p.returncode:raise RuntimeError(p.stderr[-800:])
  with ThreadPoolExecutor(max_workers=2) as pool:
   futures=[pool.submit(encode,i,seg) for i,seg in enumerate(intervals)]
   for done,fut in enumerate(as_completed(futures),1):
    fut.result()
    with JOB_LOCK:JOB['progress']=f'片段编码 {done}/{len(intervals)}'
  playlist=folder/'concat.txt'
  playlist.write_text(''.join(f"file 'clip_{i:03d}.mp4'\n" for i in range(len(intervals))))
  raw=folder/'无字幕版.mp4'
  cmd=[FFMPEG,'-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(playlist),'-c','copy','-movflags','+faststart',str(raw)]
  p=subprocess.run(cmd,capture_output=True,text=True,env=env)
  if p.returncode:raise RuntimeError(p.stderr[-800:])
  n=make_captions(data,intervals,folder)
  final=raw
  if burn and n:
   if not (FONT_DIR/'NotoSansCJKsc-Medium.otf').is_file():raise FileNotFoundError('缺少本机字幕字体')
   final=folder/'字幕版.mp4'
   ass=folder/'字幕.ass'
   cmd=[FFMPEG,'-hide_banner','-loglevel','error','-y','-i',str(raw),'-vf',f'ass={ass}:fontsdir={FONT_DIR}',
    '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(final)]
   p=subprocess.run(cmd,capture_output=True,text=True,env=env)
   if p.returncode:raise RuntimeError(p.stderr[-800:])
  (folder/'剪辑决定.json').write_text(json.dumps({'source':str(source),'kept_intervals':intervals,'word_decisions':data['kept_intervals'],'audio_restores':data.get('audio_restores',[]),'silence_cuts':data.get('silence_cuts',[]),'duration':sum(b-a for a,b in intervals),'revision':data['revision']},ensure_ascii=False,indent=2))
  with JOB_LOCK:JOB.update(state='done',progress='导出完成',file=str(final),error=None)
 except Exception as exc:
  with JOB_LOCK:JOB.update(state='error',progress='',file=None,error=str(exc))

class Handler(BaseHTTPRequestHandler):
 def log_message(self,fmt,*args):
  message=fmt%args
  message=re.sub(r'token=[^&\s]+','token=[redacted]',message)
  print('%s %s' %(self.address_string(),message),flush=True)
 def bearer_authorized(self):
  value=self.headers.get('Authorization','')
  return value.startswith('Bearer ') and secrets.compare_digest(value[7:],ACCESS_TOKEN)
 def authorized(self):
  if self.bearer_authorized():return True
  try:
   cookies=SimpleCookie(self.headers.get('Cookie',''))
   value=cookies.get('editor_session')
   return bool(value and secrets.compare_digest(value.value,ACCESS_TOKEN))
  except CookieError:return False
 def allowed_host(self):
  return self.headers.get('Host')==EXPECTED_HOST
 def json_response(self,obj,status=200):
  body=json.dumps(obj,ensure_ascii=False).encode()
  self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8')
  self.send_header('Content-Length',str(len(body)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(body)
 def file_response(self,path):
  if not path.is_file():self.send_error(404);return
  size=path.stat().st_size;start=0;end=size-1;range_hdr=self.headers.get('Range')
  if range_hdr:
   match=re.fullmatch(r'bytes=(\d*)-(\d*)',range_hdr)
   if not match:self.send_error(416);return
   left,right=match.groups()
   if left:start=int(left);end=min(size-1,int(right)) if right else size-1
   else:
    count=int(right);start=max(0,size-count)
   if start>=size or end<start:self.send_error(416);return
  length=end-start+1
  self.send_response(206 if range_hdr else 200)
  self.send_header('Content-Type',mimetypes.guess_type(path.name)[0] or 'application/octet-stream')
  self.send_header('Accept-Ranges','bytes')
  self.send_header('Content-Length',str(length))
  if range_hdr:self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
  self.end_headers()
  with path.open('rb') as f:
   f.seek(start)
   while length>0:
    chunk=f.read(min(length,1024*1024))
    if not chunk:break
    try:self.wfile.write(chunk)
    except (BrokenPipeError,ConnectionResetError):break
    length-=len(chunk)
 def do_GET(self):
  if not self.allowed_host():return self.send_error(403)
  parsed=urlparse(self.path);path=unquote(parsed.path)
  if path=='/' and parsed.query.startswith('token=') and secrets.compare_digest(unquote(parsed.query[6:]),ACCESS_TOKEN):
   self.send_response(303);self.send_header('Location','/')
   self.send_header('Set-Cookie',f'editor_session={ACCESS_TOKEN}; HttpOnly; SameSite=Strict; Path=/')
   self.send_header('Cache-Control','no-store');self.send_header('Referrer-Policy','no-referrer');self.end_headers();return
  if not self.authorized():return self.send_error(403)
  if path=='/':return self.file_response(HERE/'index.html')
  if path=='/editor-v2.js':return self.file_response(HERE/'editor-v2.js')
  if path=='/api/project':return self.json_response(load_project())
  if path=='/api/review-marks':return self.json_response(load_review_marks())
  if path=='/api/waveform':return self.file_response(PROJECT_DIR/'data'/'waveform.json')
  if path=='/api/latest-export':
   rev=load_project().get('revision')
   for folder in sorted(EXPORTS.iterdir(),reverse=True) if EXPORTS.is_dir() else []:
    decision=folder/'剪辑决定.json'
    if not decision.is_file():continue
    try:meta=json.loads(decision.read_text(encoding='utf-8'))
    except (OSError,ValueError):continue
    if meta.get('revision')!=rev:continue
    for name in ('无字幕版.mp4','字幕版.mp4'):
     if (folder/name).is_file():return self.json_response({'revision':rev,'file':f'/media/export/{folder.name}/{name}'})
   return self.json_response({'revision':rev,'file':None})
  if path=='/api/export-status':
   with JOB_LOCK:state=dict(JOB)
   return self.json_response(state)
  if path=='/media/source':return self.file_response(resolve_source(load_project()['source']))
  if path=='/media/reference':
   reference=load_project().get('reference_video')
   return self.file_response(Path(reference)) if reference else self.send_error(404)
  if path.startswith('/media/export/'):
   name=path.removeprefix('/media/export/')
   parts=name.split('/')
   if len(parts)==2 and re.fullmatch(r'\d{8}_\d{6}(?:_\d{6})?',parts[0]) and parts[1] in ('无字幕版.mp4','字幕版.mp4'):
    return self.file_response(EXPORTS/parts[0]/parts[1])
   if len(parts)!=1 or parts[0] not in ('无字幕版.mp4','字幕版.mp4'):return self.send_error(400)
   matches=sorted(EXPORTS.glob('*/'+name))
   return self.file_response(matches[-1]) if matches else self.send_error(404)
  self.send_error(404)
 def do_POST(self):
  if not self.allowed_host() or not self.authorized():return self.send_error(403)
  origin=self.headers.get('Origin')
  if origin and origin!=f'http://{EXPECTED_HOST}':return self.send_error(403)
  if not origin and not self.bearer_authorized():return self.send_error(403)
  if self.headers.get('Content-Type','').split(';')[0].strip().lower()!='application/json':return self.send_error(415)
  try:length=int(self.headers.get('Content-Length','0'))
  except ValueError:return self.send_error(400)
  if length<=0 or length>5_000_000:return self.json_response({'error':'请求大小无效'},413)
  try:data=json.loads(self.rfile.read(length))
  except Exception:return self.json_response({'error':'JSON 无效'},400)
  path=urlparse(self.path).path
  if path=='/api/project':
   try:
    with SAVE_LOCK:saved=save_project(data)
    return self.json_response(saved)
   except Exception as exc:return self.json_response({'error':str(exc)},400)
  if path=='/api/review-marks':
   try:
    with MARK_LOCK:saved=save_review_marks(data)
    return self.json_response(saved)
   except Exception as exc:return self.json_response({'error':str(exc)},400)
  if path=='/api/subtitle-review':
   try:
    with SAVE_LOCK:review=save_subtitle_review(data)
    return self.json_response(review)
   except Exception as exc:return self.json_response({'error':str(exc)},400)
  if path=='/api/export':
   with JOB_LOCK:
    if JOB['state']=='running':return self.json_response({'error':'已有导出任务运行中'},409)
    JOB.update(state='running',progress='准备片段',file=None,error=None)
   threading.Thread(target=export_worker,args=(bool(data.get('burn_captions',True)),),daemon=True).start()
   return self.json_response({'state':'running'})
  self.send_error(404)

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--project',type=Path,required=True);parser.add_argument('--port',type=int,default=8766)
 args=parser.parse_args()
 PROJECT_DIR=args.project.expanduser().resolve()
 PROJECT=PROJECT_DIR/'project.json'
 REVIEW_MARKS=PROJECT_DIR/'review_marks.json'
 EXPORTS=PROJECT_DIR/'exports'
 SUBTITLE_REVIEW=PROJECT_DIR/'subtitle_review.json'
 ACCESS_TOKEN=os.environ.get('VIDEO_EDITOR_ACCESS_TOKEN') or secrets.token_urlsafe(32)
 EXPECTED_HOST=f'127.0.0.1:{args.port}'
 if not PROJECT.is_file():raise SystemExit('缺少 project.json')
 server=ThreadingHTTPServer(('127.0.0.1',args.port),Handler)
 print(f'本机文字剪辑器：http://{EXPECTED_HOST}/?token={ACCESS_TOKEN}',flush=True)
 server.serve_forever()
