"""Native photography for the new invitation, in four portable Blender files."""
import bpy,sys,os,time,json,math,random
from mathutils import Vector as V
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view
sys.path.insert(0,str(Path(__file__).resolve().parent))
from uhd_book import INFO,QC,ROOT
from uhd_camera import prepare,png_is_4k
from gate_timing import *
import studio as st
from bookend_pass import journal
from lamplighter import proof
D=ROOT/'work'/'gate'
TMP=ROOT/'work'/'premiere'
OUT=INFO/'片头片尾三维'
def model(key):return OUT/('序幕 '+SHOTS[key][3]+'.blend')
def design(key):
    a,b,sp,title,frame=SHOTS[key]
    s=st.init(a,b,mode='interior')
    from gate_stage import world,nave,make_hero,sigil,lighting,entrance
    s.name=title
    world(s)
    if key!='through':
        nave(s)
        q=make_hero(a,b)
    else:q=None
    if a<=202:seal=sigil(s)
    else:seal=None
    lighting(q,s)
    if key=='incantation':entrance(s)
    else:
        from gate_arch import build
        build(s,key,q)
    if q:
        from gate_fx import conjure
        conjure(s,key,q,seal)
    s.render.filepath='//../../../../work/premiere/'+key+'/f'
    s.frame_set(a)
    for area in bpy.context.screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active;space.camera=s.camera
            space.region_3d.view_perspective='CAMERA'
            space.overlay.show_overlays=False;space.shading.color_type='MATERIAL'
    s.frame_set(frame)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(model(key)),compress=True,relative_remap=False)
    marks={}
    for f in range(a,b+1):
        s.frame_set(f)
        def uv(w):
            v=world_to_camera_view(s,s.camera,w)
            return [round(float(j),7) for j in (v.x,1.-v.y,v.z)]
        track={'gate':uv(V((17.2,.75,2.72))),'focus':uv(V((17.2,.75,5.862)))}
        if f>=420 and s.camera.matrix_world.translation.x<17.05:
            from gate_arch import archpoint
            # Project a real cutout. No part of the city is visible behind the surrounding pillars.
            gate=[(-4.691,.021),(4.691,.021)]
            gate.extend(archpoint(1,i/24) for i in range(25))
            gate.extend(archpoint(-1,i/24) for i in range(23,-1,-1))
            track['cutout']=[uv(V((17.206,.75-x,z))) for x,z in gate]
        if q:
            for name,o in [('wand',q.source),('head',q.head),('chest',q.torso),('right',q.hands[1]),('left',q.hands[-1]),('foot',q.legs[1])]:track[name]=uv(o.matrix_world.translation)
        if seal:track['mark']=uv(seal.matrix_world.translation)
        marks[f]=track
    record=dict(file=model(key).name,range=[a,b],size=[3840,2160],objects=len(s.objects),meshes=len(bpy.data.meshes),
           cameras=[o.name for o in s.objects if o.type=='CAMERA'],focus_points=marks)
    (QC/(key+'_models.json')).write_text(json.dumps(record,ensure_ascii=False,indent=1),encoding='utf-8')
    print('AVAILABLE',title,len(s.objects),s.camera.name,flush=True)
    return s
def take(key,start=None,last=None):
    a,b,sp,title,frame=SHOTS[key]
    if start is not None:a=max(start,a)
    if last is not None:b=min(last,b)
    folder=TMP/key;folder.mkdir(parents=True,exist_ok=True)
    ids=[i for i in range(a,b+1) if not png_is_4k(folder/f'f{i:04d}.png')]
    if not ids:return
    assert model(key).exists()
    bpy.ops.wm.open_mainfile(filepath=str(model(key)),load_ui=False,use_scripts=False)
    s=bpy.context.scene;prepare(s,sp)
    s.cycles.adaptive_min_samples=5;s.cycles.adaptive_threshold=.061
    s.render.image_settings.color_mode='RGBA';s.render.film_transparent=True
    s.render.filepath=str(folder/'f');s.render.use_overwrite=False;s.render.use_placeholder=False
    s.frame_start=ids[0];s.frame_end=ids[-1];s.frame_set(ids[0])
    print('PHOTOGRAPH',key,len(ids),sp,flush=True)
    beg=time.monotonic();bpy.ops.render.render(animation=True)
    for i in range(a,b+1):assert png_is_4k(folder/f'f{i:04d}.png'),i
    journal(action=key,frames=ids,source=model(key).relative_to(ROOT).as_posix(),device='GPU',engine=s.render.engine,samples=sp,
        seconds=round(time.monotonic()-beg,3),resolution=[3840,2160])
    print('SHOT',key,len(ids),flush=True)
def main():
    key,act,*ids=st.read_args()
    if act=='take':return take(key,*map(int,ids))
    if act=='make':s=design(key)
    elif act=='test':
        bpy.ops.wm.open_mainfile(filepath=str(model(key)),load_ui=False,use_scripts=False)
        s=bpy.context.scene
    if ids:proof(s,key,ids,int(os.getenv('PROOF_W','720')))
if __name__=='__main__':main()

