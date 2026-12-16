"""Read-only red flags for an expected moving or still area in an actual clip (CFR).
Measure local motion, never grade realism or infer identity from pixel similarity.
"""
import argparse,json,math
from pathlib import Path

def measure(path,box,start,end):
    import cv2 as cv, numpy as np
    if not Path(path).is_file() or Path(path).suffix.lower() not in ('.mp4','.mov','.webm','.mkv','.m4v'):
        raise ValueError('只接收本机视频文件')
    cap=cv.VideoCapture(str(Path(path).resolve()))
    try:
        fps=cap.get(cv.CAP_PROP_FPS)
        if not (math.isfinite(fps) and fps>0):raise ValueError('视频不可读或帧率未知')
        x,y,w,h=box
        if min(x,y)<0 or min(w,h)<8 or x+w>cap.get(3) or y+h>cap.get(4): raise ValueError('检查区域无效')
        first=math.ceil(start*fps-1e-6);last=math.ceil(end*fps-1e-6)
        if last-first<3:raise ValueError('检查窗口不足三帧')
        if first and not cap.set(cv.CAP_PROP_POS_FRAMES,first): raise ValueError('不能定位检查窗口')
        d=[];previous=None;span=0.
        for i in range(first,last):
            ok,a=cap.read()
            if not ok: raise ValueError(f'窗口不完整，缺第{i}帧')
            g=cv.cvtColor(a[y:y+h,x:x+w],cv.COLOR_BGR2GRAY)
            if previous is None: base=g
            else:
                d.append(float(cv.absdiff(g,previous).mean()))
                span=max(span,float(cv.absdiff(g,base).mean()))
            previous=g
        return dict(fps=fps,frames=last-first,xywh=box,mean_step=round(sum(d)/len(d),4),
                    max_step=round(max(d),4),max_from_first=round(span,4))
    finally:cap.release()

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('clip',type=Path)
    p.add_argument('--reference',type=Path);p.add_argument('--start',type=float,default=0);p.add_argument('--end',type=float,required=True)
    p.add_argument('--region',nargs=4,required=True,type=int);p.add_argument('--ref-region',nargs=4,type=int)
    p.add_argument('--expect',choices=['moving','still'],required=True)
    p.add_argument('--threshold',type=float,default=1.0,help='8-bit mean absolute difference from start, an alarm only')
    a=p.parse_args()
    if not (0<=a.start<a.end and math.isfinite(a.end) and 0<a.threshold<255):p.error('时间或阈值不正确')
    try:
        test=measure(a.clip,a.region,a.start,a.end)
        ref=measure(a.reference,a.ref_region or a.region,a.start,a.end) if a.reference else None
    except (ImportError,ValueError) as e:p.error(str(e))
    quiet=test['max_from_first']<=a.threshold
    reason='REVIEW'
    if a.expect=='moving' and quiet:reason='FLAG_FROZEN'
    elif a.expect=='still' and not quiet:reason='FLAG_CHANGE'
    elif ref and a.expect=='moving' and ref['max_from_first']<=a.threshold:reason='CHECK_REFERENCE_REGION'
    print(json.dumps(dict(window=[a.start,a.end],expect=a.expect,result=reason,threshold=a.threshold,
        target=test,reference=ref,accepted=None,limit='只检查恒定帧率和固定区域。移动镜头、遮挡、噪点可能误导。必须看连续动作与目标事件。'),ensure_ascii=False))
    raise SystemExit(0 if reason=='REVIEW' else 3)
if __name__=='__main__':main()
