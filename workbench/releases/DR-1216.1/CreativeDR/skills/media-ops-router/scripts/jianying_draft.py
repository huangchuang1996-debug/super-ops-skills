"""Build a task-owned editable draft through Apache-licensed pyJianYingDraft. No UI controller."""
import argparse,json
from pathlib import Path
from common import read,write,fresh,probe

def build(plan,out):
    import pyJianYingDraft as draft
    raw=read(plan);out=fresh(out)
    clips=raw['clips']
    if not clips:raise ValueError('缺少实际镜头清单')
    folder=draft.DraftFolder(str(out))
    script=folder.create_draft('editable-draft',int(raw.get('width',1080)),int(raw.get('height',1920)),int(raw.get('fps',30)),allow_replace=False)
    track=script.append_track(draft.TrackSpec(draft.TrackType.video,name='video'))
    cursor=0.0
    for clip in clips:
        path=Path(clip['source']).resolve();info=probe(path)
        start,end=float(clip['start']),float(clip['end']);speed=float(clip.get('speed',1))
        if not 0<=start<end<=float(info['format']['duration'])+0.03 or not 0.1<=speed<=8:raise ValueError('镜头范围或速度无效')
        duration=(end-start)/speed
        script.add_segment(draft.VideoSegment(str(path),draft.trange_seconds(cursor,duration=duration),source_timerange=draft.trange_seconds(start,duration=end-start),speed=speed,volume=float(clip.get('volume',1))),track=track)
        cursor+=duration
    if raw.get('subtitles'):
        script.import_srt(str(Path(raw['subtitles']).resolve()),track_name='captions')
    for i,audio in enumerate(raw.get('audio',[])):
        path=Path(audio['source']).resolve();start=float(audio.get('start',0));length=float(audio.get('duration') or probe(path)['format']['duration'])
        if start<0 or length<=0 or start+length>cursor+0.03:raise ValueError('音轨超出视频时间线')
        ref=script.append_track(draft.TrackSpec(draft.TrackType.audio,name='audio-'+str(i)))
        script.add_segment(draft.AudioSegment(str(path),draft.trange_seconds(start,duration=length),volume=float(audio.get('volume',1))),track=ref)
    script.save()
    write(out/'receipt.json',{'duration':cursor,'clips':len(clips),'draft_folder':str(out/'editable-draft'),'status':'draft-files-created-awaiting-native-editor-open-and-export','engine':'pyJianYingDraft 0.3.1','editor_ui_automation_used':False,'cloud_uploads':[]})
    return str(out/'editable-draft')
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('plan');p.add_argument('--out',required=True);a=p.parse_args()
    try:print(build(a.plan,a.out))
    except Exception as e:p.exit(2,str(e)+'\n')
if __name__=='__main__':main()
