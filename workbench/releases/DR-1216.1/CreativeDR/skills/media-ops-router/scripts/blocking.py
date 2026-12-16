"""Use factory-startup Blender in a fresh directory for original 3D blocking tests.
Input is a declarative JSON scene, never downloaded Python or a pre-existing blend.
"""
from pathlib import Path
import json,sys,math
import bpy
from mathutils import Vector
src,out=sys.argv[sys.argv.index('--')+1:]
spec=json.loads(Path(src).read_text());root=Path(out).resolve()
fps,count,w,h=[int(spec[k]) for k in ('fps','frames','width','height')]
if not (1<=fps<=60 and 2<=count<=720 and 64<=min(w,h) and max(w,h)<=1920 and w%2==h%2==0 and 0<len(spec['objects'])<=160):
    raise ValueError('preview bounds')
root.mkdir(exist_ok=False,parents=True);(root/'frames').mkdir()
s=bpy.context.scene;bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False
s.render.resolution_percentage=100;s.render.resolution_x=w;s.render.resolution_y=h
s.render.fps=fps;s.render.fps_base=1;s.frame_start=1;s.frame_end=count
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.world.color=(.37,.39,.43);s.render.threads_mode='FIXED';s.render.threads=4
def aim(o,target):
    o.rotation_mode='QUATERNION';o.rotation_quaternion=(Vector(target)-o.location).to_track_quat('-Z','Y')
for pos,power in [((-2,-3,5),380),((3,0,4),280),((0,2,3),165)]:
    bpy.ops.object.light_add(type='AREA',location=pos);l=bpy.context.object;l.data.energy=power;l.data.size=3;aim(l,[0,0,1])
materials={}
for name,color in spec['colors'].items():
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1)
    p.inputs['Roughness'].default_value=.76;materials[name]=m
def key(o,d):
    for item in d['keys']:
        f=int(item[0]);o.location=item[1:4];o.keyframe_insert(data_path='location',frame=f)
        if len(item)>4:
            if o.type=='CAMERA':aim(o,item[4:7]);o.keyframe_insert(data_path='rotation_quaternion',frame=f)
            else:o.rotation_euler=tuple(map(math.radians,item[4:7]));o.keyframe_insert(data_path='rotation_euler',frame=f)
obs={}
for d in spec['objects']:
    shape=d['shape']
    if shape=='box':bpy.ops.mesh.primitive_cube_add(size=1)
    elif shape=='sphere':bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.5)
    elif shape=='cylinder':bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.5,depth=1)
    else:raise ValueError('unsupported geometry')
    o=bpy.context.object;o.name=d['name'];o.dimensions=d['dimensions']
    if o.name!=d['name'] or o.name in obs:raise ValueError('unique short object name required')
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if shape!='box':
        for poly in o.data.polygons:poly.use_smooth=len(poly.vertices)<6
    if d.get('bevel'):
        b=o.modifiers.new('edge','BEVEL');b.width=d['bevel'];b.segments=3
    if 'parent' in d:o.parent=obs[d['parent']]
    o.data.materials.append(materials[d['color']]);obs[o.name]=o;key(o,d)
bpy.ops.object.camera_add();cam=s.camera=bpy.context.object;cam.data.lens=spec['camera']['lens_mm'];key(cam,spec['camera'])
# Check the entire camera path before rendering a single frame.
for f in range(1,count+1):
    s.frame_set(f);bpy.context.view_layer.update()
    projection=cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=w,y=h)@cam.matrix_world.inverted()
    for name in spec.get('in_frame',[]):
        obj=obs[name]
        for pt in obj.bound_box:
            uv=projection@(obj.matrix_world@Vector(pt)).to_4d()
            if uv.w<=0 or abs(uv.z)>uv.w or max(abs(uv.x),abs(uv.y))>0.94*uv.w:
                raise ValueError(f'{name} outside safe frame at {f}')
s.frame_set(1);s.render.filepath='//frames/';bpy.ops.wm.save_as_mainfile(filepath=str(root/'scene.blend'))
data=[]
for f in range(1,count+1):
    s.frame_set(f);bpy.context.view_layer.update()
    data.append({'frame':f,'seconds':(f-1)/fps,'camera_to_world':[list(r) for r in cam.matrix_world],
                 'lens_mm':float(cam.data.lens),'xyz':{k:list(o.matrix_world.translation) for k,o in obs.items()}})
    s.render.filepath=str(root/'frames'/f'{f:04d}.png');bpy.ops.render.render(write_still=True)
(root/'camera_tracks.json').write_text(json.dumps(data))
(root/'scene.json').write_text(json.dumps(spec,indent=2))
