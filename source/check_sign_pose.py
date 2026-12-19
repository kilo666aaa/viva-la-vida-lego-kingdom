"""Reopen the actual animation and compare every vertex of the logo with the wand shot."""
import bpy,sys,math,json,hashlib,statistics
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sign_clock import *
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view
def fingerprint(ob):
    data=[[(round(p.co.x,8),round(p.co.y,8))for p in c.points] for c in ob.data.splines]
    return dict(splines=len(data),vertices=sum(map(len,data)),sha256=hashlib.sha256(json.dumps(data).encode('ascii')).hexdigest())
def read(p):
    bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
    a=next(o for o in bpy.context.scene.objects if o.name.startswith('OpenAI | Blossom'))
    return bpy.context.scene,a
op,wand=read(SIGN_BLEND.parent/'序幕 01 白袍与星印.blend')
wand_ref=fingerprint(wand)
s,a=read(SIGN_BLEND);stamp=fingerprint(a)
assert stamp==wand_ref and stamp['vertices']>60
title=next(o for o in s.objects if o.name.startswith(SIGN_WORDS))
assert title.type=='MESH' and len(title.data.vertices)>700
assert s.render.resolution_x==3840 and s.render.resolution_y==2160 and s.render.resolution_percentage==100
assert s.frame_end==N_SIGN and s.render.fps==24 and s['片尾文字']==SIGN_WORDS
particles=[ob for ob in s.objects if '编号' in ob]
assert len(particles)==s['光粒数']==182 and all(len(ob.data.vertices)>7 for ob in particles)
em=lambda ob:next(n for n in ob.data.materials[0].node_tree.nodes if n.type=='EMISSION').inputs[1].default_value
strong=lambda ob:ob.data.materials[0].node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value
allframes=[];pos={}
for f in range(1,N_SIGN+1):
    s.frame_set(f);bpy.context.view_layer.update()
    mark=float(em(a));type_l=float(strong(title))
    live=[ob for ob in particles if em(ob)>.015 and ob.scale.x>.08]
    stats={'frame':f,'mark':round(mark,5),'letters':round(type_l,5),'active':len(live)}
    pos[f]={int(o['编号']):list(o.matrix_world.translation) for o in particles}
    if live:
        stats['mean_world_z']=round(statistics.mean([o.matrix_world.translation.z for o in live]),5)
        stats['low_world_z']=round(min(o.matrix_world.translation.z for o in live),5)
    if f<LIT or f>LIGHT_END:assert mark==type_l==len(live)==0
    if f==LIT:assert len(live)>140
    allframes.append(stats)
first={k:next(q['frame']for q in allframes if q[k]>0)for k in ['mark','letters','active']}
assert list(first.values())==[LIT,LIT,LIT]
drops=[pos[LIT][j][2]-pos[31][j][2] for j in range(len(particles))]
xout=[abs(pos[26][j][0])-abs(pos[LIT][j][0])for j in range(len(particles))]
assert min(drops)>.26 and sum(a>0 for a in xout)>175
result=dict(wording=SIGN_WORDS,signature_equals_wand=wand_ref==stamp,geometry=stamp,text_vertices=len(title.data.vertices),
   total_frames=N_SIGN,particles=len(particles),first=first,downward_after_one_second=sum(d>0 for d in drops),median_fall=statistics.median(drops),
   min_fall=min(drops),spreading_outwards=sum(a>0 for a in xout),median_outward=statistics.median(xout),layers=allframes,
   original_blend=SIGN_BLEND.name,sha256=hashlib.sha256(SIGN_BLEND.read_bytes()).hexdigest())
(QC/'星印三维动作与轮廓.json').write_text(json.dumps(result,ensure_ascii=False,indent=1),'utf8')
print('POSE', {k:v for k,v in result.items()if k!='layers'},flush=True)
