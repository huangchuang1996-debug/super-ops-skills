"""Small controlled comparison inside Blender. Only on a trusted, local scene copy."""
import bpy,sys,time,json,hashlib
from pathlib import Path
s=bpy.context.scene
dst,num=sys.argv[sys.argv.index('--')+1:]
src=Path(bpy.data.filepath)
if not bpy.app.background or not src.is_file() or not s.camera or not s.frame_start<=int(num)<=s.frame_end:
    raise RuntimeError('需要有相机和目标帧的本地可信场景副本')
def sha(f):
    h=hashlib.sha256()
    with f.open('rb') as stream:
        for b in iter(lambda:stream.read(1<<20),b''):h.update(b)
    return h.hexdigest()
d=Path(dst).resolve();d.mkdir(exist_ok=False)
record=dict(blender=bpy.app.version_string,frame=int(num),source=src.name,source_sha256=sha(src),reviewed=False,engines={})
s.frame_set(int(num))
s.render.use_compositing=False;s.render.use_sequencer=False
s.render.resolution_percentage=max(1,min(100,int(64000/max(s.render.resolution_x,s.render.resolution_y))))
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
if hasattr(s,'eevee') and hasattr(s.eevee,'taa_render_samples'):s.eevee.taa_render_samples=8
s.cycles.device='CPU';s.cycles.samples=5
engines={e.identifier for e in s.render.bl_rna.properties['engine'].enum_items}
for engine in ['CYCLES',('BLENDER_EEVEE' if 'BLENDER_EEVEE' in engines else 'BLENDER_EEVEE_NEXT')]:
    try:
        s.render.engine=engine
        dest=d/(engine+'.png')
        s.render.filepath=str(dest);start=time.monotonic()
        if 'FINISHED' not in bpy.ops.render.render(write_still=True) or not dest.is_file():raise ValueError('无渲染文件')
        record['engines'][engine]=dict(seconds=round(time.monotonic()-start,3),sha256=sha(dest),file=dest.name)
    except Exception as exc:record['engines'][engine]=dict(error=str(exc)[:240])
    (d/'compare.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf8')
if len([v for v in record['engines'].values() if v.get('sha256')])!=2 or sha(src)!=record['source_sha256']:
    raise RuntimeError('测试未完成或源文件变化，核对 compare.json')
