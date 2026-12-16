"""Package ALL source footage with explicit labels and an original-time map."""
import argparse
import concurrent.futures
import json
from pathlib import Path
import subprocess


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--job',type=Path,required=True)
    args=parser.parse_args()
    job=args.job.resolve()
    sources=json.loads((job/'sources.json').read_text())
    destination=job/'review-reel'
    destination.mkdir(exist_ok=True)
    master=destination/'all_sources_labeled.mp4'
    if master.exists():
        raise SystemExit('Review reel exists; preserve it and inspect the saved map.')
    font='/System/Library/Fonts/Supplemental/Arial.ttf'

    def convert(record):
        target=destination/(record['id']+'.mp4')
        label=record['id']+' | SOURCE TIME'
        vf=("setpts=PTS-STARTPTS,scale=480:854,pad=480:920:0:66:black,"
            f"drawtext=fontfile={font}:text='{label}':fontcolor=white:fontsize=20:x=14:y=10,"
            f"drawtext=fontfile={font}:text='%{{pts\\:hms}}':fontcolor=yellow:fontsize=18:x=14:y=35,fps=30,setsar=1")
        if not target.exists():
            subprocess.run(['ffmpeg','-hide_banner','-v','error','-n','-i',record['input_path'],'-map','0:v:0','-map','0:a:0','-vf',vf,'-af','asetpts=PTS-STARTPTS','-c:v','libx264','-preset','fast','-crf','23','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-ar','48000','-ac','2',str(target)],check=True)
        metadata=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','json',str(target)]))
        return {'source_id':record['id'],'file':str(target),'duration':float(metadata['format']['duration']),'original_duration':record['duration_seconds'],'sha256_original':record['sha256']}

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        segments=list(pool.map(convert,sources))
    listing=destination/'concat.txt'
    listing.write_text(''.join("file '"+segment['file'].replace("'","'\\''")+"'\n" for segment in segments))
    subprocess.run(['ffmpeg','-hide_banner','-v','error','-n','-f','concat','-safe','0','-i',str(listing),'-c','copy','-movflags','+faststart',str(master)],check=True)
    position=0.0
    for segment in segments:
        segment['reel_start']=round(position,3)
        position+=segment['duration']
        segment['reel_end']=round(position,3)
    (destination/'time_map.json').write_text(json.dumps({'reel':str(master),'segments':segments,'all_sources_complete':True,'audio_preserved':True},ensure_ascii=False,indent=2))
    print(json.dumps({'reel':str(master),'files':len(sources),'duration_seconds':round(position,3),'bytes':master.stat().st_size},ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
