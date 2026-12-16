"""Build a HyperFrames screenshot walkthrough from explicitly captured local screenshots."""
import argparse,html,json,shutil,sys
from pathlib import Path
from common import home,read,write,fresh

def build(manifest,out):
    spec=read(manifest);out=fresh(out);assets=out/'assets';assets.mkdir();shots=spec['shots']
    if not shots:raise ValueError('缺少真实截图与时间线')
    w,h=int(spec.get('width',1280)),int(spec.get('height',720))
    if min(w,h)<100 or max(w,h)>7680:raise ValueError('画布尺寸无效')
    vendor=home()/'runtimes/media-ops-node/node_modules/hyperframes/dist/vendor/npm'
    gsap=next(iter(vendor.glob('gsap@*/dist/gsap.min.js')),None)
    if not gsap:raise ValueError('固定HyperFrames运行时缺少GSAP素材；先运行依赖安装')
    shutil.copy2(gsap,assets/'gsap.min.js')
    nodes=[];animation=[];duration=0
    for i,shot in enumerate(shots):
        p=Path(shot['image']).resolve();start=float(shot['start']);span=float(shot['duration'])
        if not p.is_file() or start<duration or span<=0:raise ValueError('截图路径、顺序或时长无效')
        if not shot.get('capture_evidence'):raise ValueError('每张截图须记录真实捕获依据，不伪装成实际连续录屏')
        duration=start+span;name=f'shot-{i}{p.suffix.lower()}';shutil.copy2(p,assets/name)
        nodes.append(f'<div class="clip shot" id="shot-{i}" data-start="{start}" data-duration="{span}" data-track-index="{i}"><img id="image-{i}" src="assets/{html.escape(name)}"></div>')
        scale=float(shot.get('zoom',1.0))
        if not 1<=scale<=2:raise ValueError('zoom须在1..2')
        animation.append(f'tl.fromTo("#image-{i}",{{scale:1}},{{scale:{scale},duration:{span},ease:"none"}},{start});')
        cursor=shot.get('cursor')
        if cursor:
            x,y=float(cursor['x']),float(cursor['y'])
            if not 0<=x<=w or not 0<=y<=h:raise ValueError('光标坐标超出画布')
            animation.append(f'tl.to("#cursor",{{x:{x},y:{y},duration:{min(span,0.5)},ease:"power1.out"}},{start});')
    # Images are composited screenshots; the project label explicitly preserves that distinction.
    page=f'''<!doctype html><html><head><meta charset="utf-8"><script src="assets/gsap.min.js"></script><style>
*{{box-sizing:border-box}}html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;background:#101719}}#root{{width:100%;height:100%;position:relative}}.shot{{position:absolute;inset:0;overflow:hidden}}img{{width:100%;height:100%;object-fit:contain}}#cursor{{position:absolute;left:0;top:0;width:20px;height:28px;background:white;clip-path:polygon(0 0,0 95%,30% 68%,53% 100%,71% 90%,48% 59%,100% 59%);z-index:999}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{duration}" data-width="{w}" data-height="{h}">{''.join(nodes)}<div id="cursor" data-layout-ignore="true"></div></div><script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});{''.join(animation)}window.__timelines.main=tl;</script></body></html>'''
    (out/'index.html').write_text(page,encoding='utf-8')
    write(out/'provenance.json',{'type':'screenshot-composite-walkthrough','continuous_recording':False,'source_manifest':str(Path(manifest).resolve()),'duration':duration,'shots':shots})
    return str(out/'index.html')
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('manifest');p.add_argument('--out',required=True);a=p.parse_args()
    try:print(build(a.manifest,a.out))
    except Exception as e:p.exit(2,str(e)+'\n')
if __name__=='__main__':main()
