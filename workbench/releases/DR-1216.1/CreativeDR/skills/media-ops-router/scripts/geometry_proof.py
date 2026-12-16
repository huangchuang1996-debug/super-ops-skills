"""Run inside a disposable Blender background session. Never save the source."""
import bpy,sys,math,hashlib,json,argparse
from pathlib import Path
from mathutils import Matrix,Vector
p=argparse.ArgumentParser()
p.add_argument('destination');p.add_argument('--main',nargs='+',required=True);p.add_argument('--frame',type=int);p.add_argument('--target',type=float,nargs=3)
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
s=bpy.context.scene;src=Path(bpy.data.filepath);dst=Path(a.destination).resolve()
if not bpy.app.background or not src.is_file() or not s.camera:raise ValueError('需要已保存且有相机的独立场景')
if a.frame is not None and not s.frame_start<=a.frame<=s.frame_end:raise ValueError('超出时间线')
s.frame_set(a.frame if a.frame is not None else s.frame_current)
def digest(f):
 h=hashlib.sha256()
 with f.open('rb') as z:
  for b in iter(lambda:z.read(1048576),b''):h.update(b)
 return h.hexdigest()
report=dict(scene=src.name,sha256=digest(src),frame=s.frame_current,main=a.main,objects={},views={},needs_visual_review=True)
centers=[]
for obj in s.objects:
 if obj.type!='MESH' or obj.hide_render or not obj.visible_get():continue
 o=obj.evaluated_get(bpy.context.evaluated_depsgraph_get());m=o.data
 if len(m.vertices)<1:continue
 # Distance from an actual mesh plane, invariant to object rotation.
 face=max(m.polygons,key=lambda f:f.area,default=None)
 depth=max((abs(face.normal.dot(v.co-face.center)) for v in m.vertices),default=0) if face else 0
 scale=max((v.co.length for v in m.vertices),default=0)
 solid=bool(face and face.area>0 and depth>scale*1e-5 and abs(o.matrix_world.determinant())>1e-14)
 report['objects'][obj.name]=dict(faces=len(m.polygons),vertices=len(m.vertices),nonplanar=solid,materials=[x.name for x in m.materials if x],world=[list(r) for r in o.matrix_world])
 if obj.name in a.main:centers.append(o.matrix_world@(sum((Vector(x) for x in o.bound_box),Vector())/8))
bad=[n for n in a.main if not report['objects'].get(n,{}).get('nonplanar')]
if bad:raise ValueError('主体缺失、不可见或共面，需复核 '+str(bad))
dst.mkdir(parents=True,exist_ok=False)
target=Vector(a.target) if a.target else sum(centers,Vector())/len(centers)
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=5;s.cycles.use_denoising=True
s.render.resolution_percentage=max(1,min(100,int(64000/max(s.render.resolution_x,s.render.resolution_y))))
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.use_compositing=False;s.render.use_sequencer=False
layer=bpy.context.view_layer
def render(name,mat=None):
 layer.material_override=mat
 s.render.filepath=str(dst/(name+'.png'));bpy.ops.render.render(write_still=True,layer=layer.name)
 report['views'][name]=dict(camera=[list(r) for r in s.camera.matrix_world],sha256=digest(Path(s.render.filepath)))
def material(kind):
 m=bpy.data.materials.new('proof-'+kind);m.use_nodes=True
 t=m.node_tree;t.nodes.clear();node=t.nodes.new;link=t.links.new
 if kind=='clay':
  shader=node('ShaderNodeBsdfDiffuse');shader.inputs[0].default_value=(.56,.56,.56,1)
 else:
  shader=node('ShaderNodeEmission')
  if kind=='wire':
   q=node('ShaderNodeWireframe');q.use_pixel_size=True;q.inputs[0].default_value=.55
   v=node('ShaderNodeMixRGB');v.inputs[1].default_value=(.012,.022,.038,1);v.inputs[2].default_value=(.44,.85,.92,1)
   link(q.outputs[0],v.inputs[0])
  else:
   v=node('ShaderNodeVectorMath');v.operation='MULTIPLY_ADD'
   link(node('ShaderNodeNewGeometry').outputs['Normal'],v.inputs[0])
   for i in (1,2):v.inputs[i].default_value=(.5,.5,.5)
  link(v.outputs[0],shader.inputs[0])
 link(shader.outputs[0],node('ShaderNodeOutputMaterial').inputs[0]);return m
render('material');clay=material('clay');render('clay',clay);render('wire',material('wire'))
color=s.view_settings.view_transform;s.view_settings.view_transform='Raw';render('normal',material('normal'));s.view_settings.view_transform=color
orig=s.camera;camera=bpy.data.objects.new('proof-view',orig.data.copy());s.collection.objects.link(camera);s.camera=camera
v=orig.matrix_world.translation-target
if math.hypot(v.x,v.y)<1e-6:v=Vector((0,-v.length,0))
for deg in (90,180):
 offset=Matrix.Rotation(math.radians(deg),3,'Z')@v
 camera.location=target+offset;camera.rotation_euler=(-offset).to_track_quat('-Z','Y').to_euler()
 bpy.context.view_layer.update();render('angle'+str(deg),clay)
if digest(src)!=report['sha256']:raise RuntimeError('源文件有变动')
(dst/'proof.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
