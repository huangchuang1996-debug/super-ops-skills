#!/usr/bin/env python3
"""Transcribe a local media file with the pinned whisper.cpp runtime; no network calls."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import wave
from common import binary as find_binary,model as find_model,environment


def run_capture(command, timeout=120):
    result=subprocess.run(command,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=timeout)
    if result.returncode:
        raise RuntimeError(result.stderr[-1800:] or 'Command failed: '+command[0])
    return result.stdout


def pcm_all_zero(path):
    """Only an exactly zero decoded PCM signal is gated; quiet speech is not silence."""
    with wave.open(str(path),'rb') as audio:
        if audio.getsampwidth()!=2 or audio.getcomptype()!='NONE' or audio.getnframes()==0:return False
        while True:
            block=audio.readframes(16384)
            if not block:return True
            if any(block):return False


def transcribe(source, out, language='auto', audio_stream=None, word_timestamps=False):
    source=Path(source).expanduser().resolve()
    out=Path(out).expanduser().resolve()
    codex=Path(os.environ.get('CODEX_HOME') or Path.home()/'.codex')
    runtime=codex/'runtimes/media-ops-whisper'
    binary=Path(find_binary('whisper-cli'))
    model=find_model()
    if not source.is_file():raise ValueError('输入文件不存在')
    if not binary.is_file() or not model.is_file():
        raise ValueError('本地转写运行时或模型缺失；先核安装记录，不自动下载或改走云端。')
    tools={name:find_binary(name,False) for name in ('ffmpeg','ffprobe')}
    if not all(tools.values()):raise ValueError('缺少ffmpeg或ffprobe')
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise ValueError('输出路径非空，请选择新的任务目录，保留原有结果。')
    metadata=json.loads(run_capture([tools['ffprobe'],'-v','error','-show_streams','-show_format','-of','json',str(source)]))
    streams=[s for s in metadata['streams'] if s['codec_type']=='audio']
    if not streams:raise ValueError('未发现音轨，未执行语音识别。')
    if audio_stream is None:
        if len(streams)>1:raise ValueError('存在多个音轨，请用--audio-stream指定实际流index：'+','.join(str(s['index']) for s in streams))
        stream=streams[0]
    else:
        stream=next((s for s in streams if s['index']==audio_stream),None)
        if stream is None:raise ValueError('指定index不是可用音轨')
    out.mkdir(parents=True,exist_ok=True)
    audio=out/'audio-16k.wav'
    run_capture([tools['ffmpeg'],'-v','error','-nostdin','-i',str(source),'-map','0:'+str(stream['index']),'-ac','1','-ar','16000','-c:a','pcm_s16le',str(audio)],timeout=3600)
    zero_signal=pcm_all_zero(audio)
    if zero_signal:
        for ext in ('.txt','.srt'):(out/('transcript'+ext)).write_text('',encoding='utf-8')
        (out/'transcript.vtt').write_text('WEBVTT\n\n',encoding='utf-8')
        (out/'transcript.json').write_text(json.dumps({'transcription':[],'origin':'exact-zero-signal-gate','notice':'选定音轨解码全零；未执行ASR，不能外推其他音轨或全片。'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    else:
        command=[str(binary),'-m',str(model),'-f',str(audio),'-l',language,'-otxt','-osrt','-ovtt','-oj','-of',str(out/'transcript')]
        if word_timestamps:command+=['-ojf','-dtw','small']
        with (out/'asr.stdout.log').open('w') as stdout,(out/'asr.stderr.log').open('w') as stderr:
            result=subprocess.run(command,stdout=stdout,stderr=stderr,timeout=7200,env=environment())
        if result.returncode:raise RuntimeError('本地转写失败，保留日志：'+str(out/'asr.stderr.log'))
    required=[out/('transcript'+ext) for ext in ('.txt','.srt','.vtt','.json')]
    if not all(p.is_file() for p in required):raise RuntimeError('转写未生成完整输出，保留现有日志与文件。')
    digest=hashlib.sha256()
    with source.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):digest.update(block)
    has_text=bool((out/'transcript.txt').read_text(encoding='utf-8').strip())
    status='选定音轨解码全零，未执行ASR' if zero_signal else '已转写待校对' if has_text else '未识别出文字，不能据此证明没有说话'
    runtime_record=codex/'media-ops/runtime-receipt.json'
    if not runtime_record.is_file():runtime_record=runtime/'manifest.json'
    receipt={'created_at':datetime.now(timezone.utc).isoformat(),'source':str(source),'source_sha256':digest.hexdigest(),'audio_stream_index':stream['index'],'language':language,'runtime_manifest':str(runtime_record) if runtime_record.is_file() else None,'model':str(model),'word_timestamps_requested':word_timestamps,'engine_skipped_for_exact_zero_signal':zero_signal,'outputs':[str(p) for p in required],'status':status,'coverage':'仅选定音轨；可选token-level DTW为实验性时标，无说话人识别，不代表听校/给定文稿强制对齐或内容审核完成','cloud_uploads':[]}
    (out/'receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return receipt


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--language',default='auto',help='whisper语言代码，如zh/en，默认auto')
    p.add_argument('--audio-stream',type=int,help='ffprobe中的实际音轨index；多音轨时必须指定')
    p.add_argument('--word-timestamps',action='store_true',help='实验性token DTW时间戳；不等于说话人识别或任意给定稿件强制对齐')
    args=p.parse_args()
    try:result=transcribe(args.input,args.out,args.language,args.audio_stream,args.word_timestamps)
    except (ValueError,RuntimeError,subprocess.TimeoutExpired) as error:
        print(str(error),file=sys.stderr);return 2
    print(json.dumps(result,ensure_ascii=False,indent=2));return 0


if __name__=='__main__':raise SystemExit(main())
