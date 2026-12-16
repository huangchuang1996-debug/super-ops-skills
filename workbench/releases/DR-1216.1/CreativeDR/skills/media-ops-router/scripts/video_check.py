"""Model-free video checks. Coordinates are normalized; all ranges are [start, stop)."""
from pathlib import Path
from fractions import Fraction
import subprocess, tempfile, os, math
from common import binary
from evidence import inspect,require,run

def rect(box,w,h):
    x,y,b,t=box
    require(all(isinstance(v,(float,int)) and math.isfinite(v) and 0<=v<=1 for v in box)
            and x+b<=1.000001 and y+t<=1.000001 and min(b*w,t*h)>=6,'区域为归一化 x,y,w,h')
    return round(x*w),round(y*h),round((x+b)*w),round((y+t)*h)

def scan(path,profile):
    try:import cv2 as cv,numpy as np
    except ImportError:cv=None
    info=inspect(path)
    require('frames' in info,'缺视频轨')
    rate=float(Fraction(info['fps']))
    require(rate>0,'缺帧率')
    w,h=info['size']
    warnings=[]
    if profile.get('frames') and profile['frames']!=info['frames']:warnings.append('帧数不符')
    if profile.get('audio') is True and not info.get('signal'):warnings.append('缺有效音轨')
    if 'ratio' in profile and abs(w/h/float(Fraction(profile['ratio'].replace(':','/')))-1)>.01:warnings.append('画幅不符')
    if 'seconds' in profile and abs(info['frames']/rate-profile['seconds'])>1.05/rate:warnings.append('时长不符')
    if cv is None:
        require(not profile.get("boxes") and not profile.get("checks"),"光流需要当前云端 OpenCV 和 NumPy")
        if profile.get("moving") and not info["changed_pairs"]:warnings.append("预期运动但未检出")
        info.update(warnings=warnings,tracks={},track_gaps={},largest_changes=[],motion_backend="ffmpeg-only",technical="review" if warnings else "decoded")
        return info
    info["motion_backend"]="opencv"
    scale=min(1,480/w,854/h)
    w,h=round(w*scale),round(h*scale)
    boxes={k:rect(v,w,h) for k,v in profile.get('boxes',{}).items()}
    cap=cv.VideoCapture(str(path))
    step=[]; tracks={k:[] for k in boxes}
    try:
        for i in range(info['frames']):
            ok,frame=cap.read()
            require(ok,'视频帧解码失败 '+str(i))
            gray=cv.resize(cv.cvtColor(frame,cv.COLOR_BGR2GRAY),(w,h),interpolation=cv.INTER_AREA)
            if i:
                step.append(round(float(cv.absdiff(gray,prev).mean()),3))
            for k,(x,y,r,b) in list(boxes.items()):
                if i and tracks[k][-1][1] is None:
                    tracks[k].append([i,None,None,None])
                    continue
                if i:
                    # Sparse pyramidal flow, filtered by round-trip error and consensus.
                    score=None;visible=False
                    points=cv.goodFeaturesToTrack(prev[y:b,x:r],50,.012,3)
                    if points is not None and len(points)>=4:
                        points+=np.float32([x,y])
                        nxt,valid,_=cv.calcOpticalFlowPyrLK(prev,gray,points,None)
                        back,reverse,_=cv.calcOpticalFlowPyrLK(gray,prev,nxt,None)
                        delta=(nxt-points).reshape(-1,2)
                        good=(valid.ravel()>0)&(reverse.ravel()>0)&(np.linalg.norm((back-points).reshape(-1,2),axis=1)<1.6)
                        if good.sum()>=4:
                            med=np.median(delta[good],axis=0)
                            inliers=good & (np.linalg.norm(delta-med,axis=1)<3.5)
                            score=round(float(inliers.mean()),4)
                            if score>=.45 and inliers.sum()>=4:
                                dx,dy=np.rint(np.median(delta[inliers],axis=0)).astype(int)
                                if 0<=x+dx and r+dx<=w and 0<=y+dy and b+dy<=h:
                                    x,y=int(x+dx),int(y+dy)
                                    boxes[k]=(x,y,int(r+dx),int(b+dy))
                                    visible=True
                else:
                    visible=gray[y:b,x:r].std()>2;score=None
                tracks[k].append([i,round(x/w,5) if visible else None,round(y/h,5) if visible else None,
                                  round(score,3) if score is not None else None])
            prev=gray
    finally:cap.release()
    if profile.get('moving') and not info['changed_pairs']:warnings.append('预期运动但未检出')
    peaks=sorted(range(len(step)),key=step.__getitem__,reverse=True)[:4]
    info.update(warnings=warnings,largest_changes=[[i+1,step[i]] for i in peaks],tracks=tracks,
                track_gaps={k:[i for i,x,y,q in rows if x is None] for k,rows in tracks.items()})
    for k,rows in tracks.items():
        if any(r[1] is None for r in rows):warnings.append(k+' 局部跟踪缺口，须回看片段')
    for rule in profile.get('checks',[]):
        # Compare displacement in screen height, optionally relative to a static point.
        name=rule['target'];a,b=rule['at']
        require(0<=a<b<len(tracks[name]),'动作检查帧超界')
        def dy(k):
            v=tracks[k]
            if any(r[2] is None for r in v[a:b+1]):return None
            return v[b][2]-v[a][2]
        v=dy(name);base=dy(rule['anchor']) if rule.get('anchor') else 0
        delta=None if v is None or base is None else round(v-base,5)
        info.setdefault('measurements',[]).append(dict(rule=rule,delta_y=delta))
        if delta is None or not rule['range'][0]<=delta<=rule['range'][1]:
            warnings.append(name+' 位移待核对')
    info['technical']='review' if warnings else 'decoded'
    return info

def patch(base,donor,dest,start,stop,offset,region):
    """Exact decoded YUV420 outside the requested window. Lossless review master only."""
    a,b=inspect(base),inspect(donor)
    require('frames' in a and 'frames' in b,'修补文件缺视频轨')
    require(not dest.exists() and dest.suffix=='.mkv','新建 .mkv 审片母版，不可覆盖')
    require(0<=start<stop<=a['frames'] and 0<=offset and offset+stop-start<=b['frames'],'修补帧区间越界')
    require(a['size']==b['size'] and Fraction(a['fps'])==Fraction(b['fps']),'先对齐像素尺寸与时间基准')
    if a.get('audio'):
        probe=run('ffprobe',['-select_streams','a','-show_entries','stream=start_time','-of','csv=p=0',base]).decode().splitlines()
        require(len(probe)==1 and abs(float(probe[0]))<.0011,'仅支持从零开始的单轨音频')
    w,h=a['size'];require(not (w%2 or h%2),'需要偶数尺寸')
    x,y,r,d=rect(region,w,h)
    require(not any(i%2 for i in [x,y,r,d]),'4:2:0 区域边界须落在偶数像素')
    def decode(p,meta):
        f=run('ffprobe',['-select_streams','v:0','-show_entries','stream=pix_fmt:frame=best_effort_timestamp_time','-of','json',p])
        import json
        j=json.loads(f)
        require(j['streams'][0]['pix_fmt']=='yuv420p' and len(j['frames'])==meta['frames'] and
                all(abs(float(t['best_effort_timestamp_time'])-i/float(Fraction(a['fps'])))<.0011 for i,t in enumerate(j['frames'])),
                '需从零开始的恒定帧率 yuv420p')
        return subprocess.Popen([binary('ffmpeg'),'-nostdin','-v','error','-xerror','-i',str(p),'-map','0:v:0',
            '-vsync','0','-pix_fmt','yuv420p','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    size=w*h*3//2
    import hashlib
    expected=hashlib.sha256();diff=0
    with tempfile.TemporaryDirectory(dir=dest.parent) as folder:
        temp=Path(folder)/'patch.mkv'
        readers=[]
        try:
            for path,meta in ((base,a),(donor,b)):readers.append(decode(path,meta))
            left,right=readers
            for _ in range(offset):require(len(right.stdout.read(size))==size,'候选缺帧')
            with subprocess.Popen([binary('ffmpeg'),'-v','error','-f','rawvideo','-s',f'{w}x{h}','-pix_fmt','yuv420p',
                '-r',a['fps'],'-i','pipe:0','-i',str(base),'-map','0:v','-map','1:a:0?','-c:v','ffv1','-c:a','pcm_s16le',str(temp)],stdin=subprocess.PIPE) as enc:
                for i in range(a['frames']):
                    raw=left.stdout.read(size);require(len(raw)==size,'底片缺帧')
                    if start<=i<stop:
                        alt=right.stdout.read(size);require(len(alt)==size,'候选缺帧')
                        buf=bytearray(raw)
                        for s,k in [(1,0),(2,w*h),(2,5*w*h//4)]:
                            for row in range(y//s,d//s):
                                lo=k+row*(w//s)+x//s
                                hi=lo+(r-x)//s
                                buf[lo:hi]=alt[lo:hi]
                        diff+=buf!=raw;raw=buf
                    expected.update(raw);enc.stdin.write(raw)
                enc.stdin.close();require(enc.wait()==0,'编码失败')
        finally:
            for p in readers:
                p.stdout.close()
                if p.poll() is None:p.terminate()
                p.wait()
        require(diff,'候选与底片无变化')
        got=run('ffmpeg',['-i',temp,'-map','0:v:0','-vsync','0','-pix_fmt','yuv420p','-f','hash','-hash','sha256','-']).decode().strip()
        c=inspect(temp)
        require(got=='SHA256='+expected.hexdigest() and c['frames']==a['frames'] and c.get('pcm')==a.get('pcm'),'帧或音频回读不符 '+str([got=='SHA256='+expected.hexdigest(),c['frames'],a['frames'],c.get('pcm')==a.get('pcm')]))
        os.link(temp,dest)
    return dict(base=a['sha256'],donor=b['sha256'],output=c['sha256'],changed_frames=diff,
                interval=[start,stop],xyxy=[x,y,r,d],outside_exact=True,audio_verified=True,review='pending')

def compare(reference,candidate,settings):
    """Two declared event windows. No invented observations or time warping."""
    a=scan(reference,settings['reference']);b=scan(candidate,settings['candidate'])
    def values(meta,config,name):
        points=meta['tracks'][name]
        first,stop=config.get('span',[0,len(points)])
        require(0<=first<stop-1 and stop<=len(points),'动作时窗无效')
        anchor=config.get('anchor')
        def relative(i):
            p=points[i][1:3];q=meta['tracks'][anchor][i][1:3] if anchor else [0,0]
            if None in p+q:return None
            return [p[n]-q[n] for n in range(2)]
        return [relative(i) for i in range(first,stop)], (stop-first)/float(Fraction(meta['fps']))
    rows={}
    for name in settings['compare']:
        x,t=values(a,settings['reference'],name);y,u=values(b,settings['candidate'],name)
        samples=min(len(x),len(y));dist=[]
        for i in range(samples):
            v=x[round(i*(len(x)-1)/(samples-1))];w=y[round(i*(len(y)-1)/(samples-1))]
            if None in (v,w,x[0],y[0]):continue
            dist.append(math.hypot(*[v[n]-x[0][n]-w[n]+y[0][n] for n in range(2)]))
        rows[name]=dict(reference_seconds=t,candidate_seconds=u,matched=len(dist),sampled=samples,
                        mean_normalized_error=round(sum(dist)/samples,6) if len(dist)==samples else None)
    return dict(reference=a['sha256'],candidate=b['sha256'],trajectory=rows,
                gaps=[a['track_gaps'],b['track_gaps']],review='manual')
