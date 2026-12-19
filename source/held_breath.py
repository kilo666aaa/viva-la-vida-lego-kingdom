"""The last look back, on the reverse angle. Travel around a moment of consent.
The same bridge, flower, actors and lighting as 18_home, re-photographed through a new lens.
"""
import os,sys,math,bpy,json,time,random
from pathlib import Path
from math import sin,cos,radians,pi
from mathutils import Vector as V
sys.path.insert(0,str(Path(__file__).resolve().parent))
from uhd_book import ROOT,INFO,QC
from uhd_camera import prepare,png_is_4k
import studio as st
from studio import cam,light,group,star,orb,mat,at,ease
MASTER=INFO/'片头片尾三维'/'03-等孩子点头-桥上的一秒.blend'
HOME=ROOT/'work'/'premiere'
SOURCE=ROOT/'shots'/'18_home.blend'
N=113
def reenact(s):
    # Evaluate the source keys with Blender itself; neither pixels nor meshes are retimed in post.
    # The master take runs at 24 fps. Here even the faint breath and changes to the eyebrows are kept.
    cues=[(1,5007.5),(11,5014.71),(27,5021.5),(43,5024.38),(57,5024.97),(76,5025.46),(92,5027.887),(106,5037.485),(113,5043.173)]
    objects=[o for o in s.objects if o.animation_data and o.type!='CAMERA']
    channels={o:[[],[],[]] for o in objects}
    paths=('location','rotation_euler','scale')
    freq=range(1,N+1,2)
    stamps=[]
    for f in freq:
        m=interp(f,cues);v=int(m)
        s.frame_set(v,subframe=m-v);stamps.append((f,m))
        for o in objects:
            for tr,which in zip(channels[o],paths):
                tr.append(tuple(getattr(o,which)))
    s.frame_set(5025)
    tracks=0
    for o in objects:
        o.animation_data_clear()
        for tr,which in zip(channels[o],paths):
            if any(abs(a-b)>.00001 for i in tr[1:] for a,b in zip(tr[0],i)):
                for f,v in zip(freq,tr):
                    setattr(o,which,v);o.keyframe_insert(data_path=which,frame=f)
                tracks+=1
    for l in bpy.data.lights:
        if l.animation_data:l.animation_data_clear()
    print('PERFORMANCE',len(objects),tracks,flush=True)
    for marker in list(s.timeline_markers):s.timeline_markers.remove(marker)
    for c in list(s.objects):
        if c.type=='CAMERA':bpy.data.objects.remove(c,do_unlink=True)
    s.frame_start=1;s.frame_end=N;s.camera=None
    for f,n in [(1,'His eyes'),(24,'A child in the frame'),(58,'One breath'),(89,'A gift'),(112,'The very first brick')]:
        s.timeline_markers.new(n,frame=f)
    return stamps
def atmosphere():
    group('Epilogue | A glimmer over the bridge')
    # A warm eye light with subtle falloff. No replacement of the original lanterns or the daylight rig.
    e=light('A glimmer',(-4.384,-3.071,5.734),(.67,-.739,3.137),74,'FFD3A2',2.252,'RECTANGLE',.77)
    e.data.spread=radians(72)
    sw=light('Sun on the bevel',(2.64,-3.837,4.696),(0,-1.421,1.977),8.73,'FFEDC4',.379,'RECTANGLE',1.462)
    for f in range(1,N+1,2):
        u=ease(f,51,119)
        sw.data.energy=6.1+22.75*u
        sw.data.keyframe_insert(data_path='energy',frame=f)
        sw.location=(2.64-3.85*u,-3.837-.52*u,4.696-1.47*u)
        sw.rotation_euler=(V((0,-1.421,1.977))-sw.location).to_track_quat('-Z','Y').to_euler()
        sw.keyframe_insert('location',frame=f);sw.keyframe_insert('rotation_euler',frame=f)
    gold=mat('Held | dust in the afternoon','FFC75C',.21,.357,1.31)
    pearl=mat('Held | particles of light','FFF1C5',.102,.343,1.8)
    rng=random.Random(733459)
    for i in range(99):
        x=rng.uniform(-4.74,5.411);y=rng.uniform(-.1,3.679);z=rng.uniform(.83,5.443)
        o=orb('Dust of light',(x,y,z),.006+.016*rng.random()**3,pearl if i%7 else gold,n=8)
        for f in range(1,N+4,8):
            t=(f-1)/112.
            at(o,f,(x-.36*t+.06*sin(i+3*t),y+.09*t,z+.19*t+.041*sin(i+4*t)))
def lens():
    group('Epilogue | One second')
    keys=[
      (1,((-4.402,-4.719,3.291),(.372,-.802,3.436),63.14,-.432,(.655,-.72,3.28),.646)),
      (17,((-4.148,-4.869,3.341),(.368,-.759,3.402),60.54,-.256,(.641,-.679,3.288),.717)),
      (36,((-3.463,-5.211,3.374),(.29,-.676,3.221),53.63,.312,(.72,-.727,3.307),.814)),
      (54,((-2.471,-5.913,3.479),(.206,-.633,2.947),49.421,.282,(.698,-.811,3.166),1.261)),
      (68,((-1.283,-5.984,3.545),(.114,-.871,2.813),49.89,.007,(.133,-.816,2.932),1.544)),
      (80,((-.376,-5.552,3.409),(.097,-1.241,2.519),53.192,-.712,(.074,-1.311,2.183),1.23)),
      (91,((.106,-5.067,2.987),(.061,-1.369,2.159),59.662,-2.018,(.063,-1.528,2.114),1.066)),
      (104,((.404,-4.756,2.569),(.051,-1.384,2.066),68.163,-4.951,(.045,-1.558,2.084),1.084)),
      (113,((.487,-4.712,2.351),(.052,-1.401,2.041),70.14,-6.361,(.045,-1.572,2.072),1.106))]
    c=cam('In the pause • Alder and Finn',[(f,*interp(f,keys)) for f in range(1,N+1)])
    c.data.clip_end=2800.
    return c
def create():
    global interp
    bpy.ops.wm.open_mainfile(filepath=str(SOURCE),use_scripts=False,load_ui=False)
    s=bpy.context.scene;st.sc=s;st.camera_tracks.clear();st.geometry.clear();st.links.clear();st.mat.cache_clear()
    st.palette()
    from acting import interp
    stamps=reenact(s);atmosphere()
    s.camera=lens();s.render.use_motion_blur=True;s.render.motion_blur_shutter=.243
    prepare(s,24);s.cycles.adaptive_threshold=.067;s.cycles.adaptive_min_samples=4
    s.name='Alder • A pause before the answer'
    s.frame_set(38);s.render.filepath='//../../../../work/premiere/breath/f'
    for scr in bpy.data.screens:
        for ar in scr.areas:
            if ar.type=='VIEW_3D':
                v=ar.spaces.active;v.overlay.show_overlays=False;v.shading.type='SOLID';v.shading.color_type='MATERIAL'
                v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=8.34
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER),compress=True,relative_remap=False)
    data=dict(file=MASTER.name,source=SOURCE.name,camera=s.camera.name,range=[1,N],objects=len(s.objects),meshes=len(bpy.data.meshes),materials=len(bpy.data.materials),size=[3840,2160],time_map=stamps)
    (QC/'breath_models.json').write_text(json.dumps(data,ensure_ascii=False,indent=1),encoding='utf8')
    print('A PAUSE',s.camera.name,len(s.objects),flush=True)
    return s
def take():
    target=HOME/'breath';target.mkdir(exist_ok=True)
    assert MASTER.is_file()
    ids=[i for i in range(1,N+1) if not png_is_4k(target/f'f{i:04d}.png')]
    if not ids:return
    bpy.ops.wm.open_mainfile(filepath=str(MASTER),use_scripts=False,load_ui=False)
    s=bpy.context.scene;prepare(s,24);s.cycles.adaptive_threshold=.067;s.cycles.adaptive_min_samples=4
    s.render.filepath=str(target/'f');s.frame_start=ids[0];s.frame_end=ids[-1];s.frame_set(ids[0])
    print('BREATH',s.name,s.camera.name,len(ids),flush=True)
    t=time.monotonic();bpy.ops.render.render(animation=True)
    for f in ids:assert png_is_4k(target/f'f{f:04d}.png'),f
    from bookend_pass import journal
    journal(action='breath',source=MASTER.relative_to(ROOT).as_posix(),frames=ids,samples=s.cycles.samples,seconds=round(time.monotonic()-t,3),resolution=[3840,2160],engine=s.render.engine)
if __name__=='__main__':
    action,*args=st.read_args()
    if action=='take':take()
    else:
        s=create()
        if action=='proof':
            from lamplighter import proof
            proof(s,'breath',args,int(os.getenv('PROOF_W','768')))

