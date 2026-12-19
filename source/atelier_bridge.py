"""Measure bridge animation from the published set. Pin a few trajectories with the actual shot matrices."""
from pathlib import Path
import sys,bpy,json,collections,csv
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
R=Path(__file__).resolve().parents[1];D=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场'
bpy.ops.wm.open_mainfile(filepath=str(R/'shots'/'17_bridge.blend'),load_ui=False,use_scripts=False)
s=bpy.context.scene;s.frame_set(4721)
obs=[o for o in s.objects if o.type=='MESH' and o.animation_data and o.animation_data.action]
print('KEYED',len(obs),collections.Counter(o.name.split('.')[0] for o in obs).most_common(30),flush=True)
print('PARENTS',collections.Counter(str(o.parent.name) if o.parent else '-' for o in obs).most_common(15),flush=True)
s.frame_set(4835);end={o.name:o.matrix_world.translation.copy() for o in obs}
s.frame_set(4702)
parts=[o for o in obs if o.parent and o.parent.name=='Viaduct']
assert len(parts)==107 and all((o.matrix_world.translation-end[o.name]).length>.5 for o in parts)
with (D/'金桥-107个活动部件.csv').open('w',encoding='utf-8-sig',newline='') as f:
    wr=csv.writer(f);wr.writerow(['部件','所属','初始 X','初始 Y','初始 Z','归位 X','归位 Y','归位 Z','位移'])
    for o in parts:
        wr.writerow([o.name,o.parent.name,*[round(k,5) for k in o.matrix_world.translation],*[round(k,5) for k in end[o.name]],round((o.matrix_world.translation-end[o.name]).length,5)])
print('RETURN',len(parts),collections.Counter(o.name.split('.')[0] for o in parts).most_common(25),flush=True)
print('ROOT',collections.Counter(str(o.parent.name) if o.parent else '-' for o in parts).most_common(15),flush=True)
print('COLLS',collections.Counter(o.users_collection[0].name for o in parts).most_common(12),flush=True)
archive={o.name:[] for o in parts}
cams=[]
for n in range(4692,4836):
    s.frame_set(n);cam=s.camera
    c=cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=3840,y=2160)@cam.matrix_world.inverted()
    cams.append([list(r) for r in c])
    for o in parts:
        x=o.matrix_world.translation.copy();archive[o.name].append([round(v,6) for v in x])
(D/'金桥-机位与运动数据.json').write_text(json.dumps(dict(frames=[4692,4835],matrices=cams,coords=archive),ensure_ascii=False),encoding='utf-8')
print('EXPORTED',len(archive))
