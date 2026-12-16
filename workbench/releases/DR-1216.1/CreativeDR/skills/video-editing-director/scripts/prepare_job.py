"""Prepare explicit, source-preserving media inputs; never claim AI analysis."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path,required=True)
    parser.add_argument('--job',type=Path,required=True)
    args=parser.parse_args()
    source=args.source.resolve()
    job=args.job.resolve()
    if not source.is_dir():
        raise SystemExit('Source directory does not exist.')
    if (job/'sources.json').exists():
        raise SystemExit('Job already prepared; inspect it or use a new job directory.')
    files=sorted(p for p in source.iterdir() if p.is_file() and p.suffix.lower() in {'.mp4','.mov','.m4v','.webm'})
    if not files:
        raise SystemExit('No supported video files in source directory.')
    target=job/'gemini-inputs'
    target.mkdir(parents=True,exist_ok=True)
    records=[]
    for idx,path in enumerate(files,1):
        probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]))
        video=next(s for s in probe['streams'] if s['codec_type']=='video')
        identifier=f'S{idx:02d}'
        copied=target/(identifier+path.suffix.lower())
        if copied.exists():
            raise SystemExit(f'Destination exists: {copied}')
        shutil.copy2(path,copied)
        with path.open('rb') as handle:
            digest=hashlib.file_digest(handle,'sha256').hexdigest()
        records.append({'id':identifier,'original_path':str(path),'input_path':str(copied),'duration_seconds':float(probe['format']['duration']),'width':video['width'],'height':video['height'],'has_audio':any(s['codec_type']=='audio' for s in probe['streams']),'sha256':digest})
    (job/'sources.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
    names='\n'.join(f'{v["id"]}: {v["duration_seconds"]:.3f} seconds, {v["width"]}x{v["height"]}, audio={v["has_audio"]}' for v in records)
    prompt=f'''你是素材观察员与专业短视频剪辑师。请分析所附每一个完整视频及原声，不要根据文件名或少量静帧猜测。
素材索引如下，所有时间码均是各源文件内部的秒数：
{names}

任务：制作一条精致、真实、有施工动作和协作细节的竖屏施工短片。先完成素材判断，不要急着给模板文案或凑满时长。
1. 对每个文件说明是否实际成功读取视频及音频，给出从开始到结束的事件分段、画面内容、动作和原声观察。
2. 列出有价值的子片段：source_id、in_seconds、out_seconds、动作起止、选它的理由、置信度。保留明确动作的发生与完成。
3. 列出应丢弃的区间：无意义走动、等待、遮挡、快速摆镜、失焦/运动模糊、重复同一视角，以及丢弃原因。不能只剪文件头尾。
4. 比较重复视角，指出哪个拍得更好。对可疑范围明确说明不确定，需要进一步复核。
5. 原声有人说话时，只转录确实听清的内容并标时间码；听不清就标听不清，不编台词。
6. 给出一个精选镜头顺序和大致时长建议。素材不支持45秒时不要为了凑时长重复画面；没有竣工素材就不能宣称已竣工或验收合格。
请先输出逐文件覆盖说明，再输出有效/废弃子片段表，最后才提出剪辑建议。具体时间码与观察比评分更重要。'''
    (job/'analysis-prompt.txt').write_text(prompt)
    status={'phase':'prepared','source_count':len(records),'source_duration_seconds':sum(v['duration_seconds'] for v in records),'gemini_login_verified':False,'gemini_model_verified':False,'source_video_audio_analysis_verified':False,'native_jianying_bgm_verified':False,'candidate_reviews':[],'accepted':False}
    (job/'status.json').write_text(json.dumps(status,ensure_ascii=False,indent=2))
    print(json.dumps({'job':str(job),'source_count':len(records),'duration_seconds':status['source_duration_seconds'],'input_directory':str(target)},ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
