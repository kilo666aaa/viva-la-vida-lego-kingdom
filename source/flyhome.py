"""The messenger banks over the canal. A separate, fully animated continuation of the guild camera."""
import sys,time,math,json,bpy
from pathlib import Path
from math import radians,sin,cos,pi,exp,log
sys.path.insert(0,str(Path(__file__).resolve().parent))
from passerine import BASE,W,uv,unproject,png_is_4k,prepare,journal,proof,QC,INFO,ROOT,st,V
A=2671
B=2704
SRC=INFO/'片头片尾三维'/'00e-掠过河谷的青鸟.blend'
def build():
    st.init(A,B,mode='interior')
    from acting import interp
    bpy.ops.wm.open_mainfile(filepath=str(BASE),load_ui=False,use_scripts=False)
    s=bpy.context.scene;s.frame_set(2676)
    root=s.objects['The paper messenger']
    eyes=[o for o in root.children_recursive if o.name.startswith('Obsidian')]
    wings=[o for o in root.children_recursive if o.name.startswith('Parchment')]
    assert len(eyes)==len(wings)==2
    keep={root,*root.children_recursive}
    bpy.data.batch_remove(ids=[o for o in s.objects if o not in keep and o.type not in ['LIGHT','CAMERA']])
    bpy.data.orphans_purge(do_recursive=True)
    s.frame_start=A;s.frame_end=B
    for m in list(s.timeline_markers):
        if m.frame<2591 or m.frame>B:s.timeline_markers.remove(m)
    for f,title in [(2671,'The eye'),(2676,'The rooftops'),(2682,'Bank'),(2691,'Above the canal'),(2702,'The palace')]:
        s.timeline_markers.new(title,frame=f)
    # The last four positions of the market take are untouched. The bird leaves
    # the camera sled, gains height and crosses from right of frame to the palace.
    path=[
        (2675,(.501165,.588234,2.22300,-6.04,-5.,-8.)),
        (2676,(.507884,.588101,2.22029,-7.77,-5.,-8.)),
        (2678,(.548,.581,2.386,-12.,-6.6,-1.3)),
        (2681,(.657,.562,3.074,-22.,-13.,24.5)),
        (2684,(.704,.515,4.187,-27.,-17.,59.)),
        (2687,(.677,.430,6.31,-17.,-14.,87.)),
        (2691,(.598,.309,10.81,-5.,-8.,105.)),
        (2695,(.552,.211,17.903,7.,-8.,99.)),
        (2698,(.538,.184,26.618,11.,-7.,91.)),
        (2701,(.534,.177,38.88,4.,-3.,87.)),
        (2705,(.531,.178,68.66,-1.,1.,88.))]
    path=[(f,(x,y,log(d),r,p,t)) for f,(x,y,d,r,p,t) in path]
    for f in range(2677,B+2):
        s.frame_set(f)
        x,y,z,r,p,t=interp(f,path);d=exp(z)
        root.location=unproject(s,x,y,d)
        root.rotation_euler=tuple(map(radians,(r,p,t)))
        root.scale=(.896,)*3
        for key in ('location','rotation_euler','scale'):root.keyframe_insert(data_path=key,frame=f)
        # The travelling camera holds the last pose. The real lens changes focus
        # into the middle distance without making the wings unnaturally sharp.
        cam=s.camera.data;cam.dof.focus_distance=d-.112+min(.05,(f-2676)*.007)
        cam.dof.aperture_fstop=min(3.2,1.36+.14*(f-2676))
        for key in ('focus_distance','aperture_fstop'):cam.dof.keyframe_insert(data_path=key,frame=f)
        for w in wings:
            sign=1. if w.location.y>0 else -1.
            phase=(f-2676)/13.-.000422*(f-2676)**2+2676/13.
            sweep=24+53*sin(phase*2*pi)
            w.rotation_euler=(sign*radians(sweep),radians(7*cos(f*.413)),sign*radians(-11.))
            w.keyframe_insert(data_path='rotation_euler',frame=f)
    # Sky light from the far canal catches just the gilt spars after the turn.
    ld=bpy.data.lights.new('Light on the river | rim','SUN')
    ld.color=(1.0,.844,.627);ld.angle=.186
    light=bpy.data.objects.new('Light on the river',ld);s.collection.objects.link(light)
    light.rotation_euler=(radians(-29.),radians(34.),radians(12.))
    for f,pwr in [(2670,0.),(2676,0.),(2681,1.27),(2688,2.52),(2705,2.67)]:
        ld.energy=pwr;ld.keyframe_insert(data_path='energy',frame=f)
    r=s.render
    r.resolution_x=3840;r.resolution_y=2160;r.resolution_percentage=100;r.use_border=False
    r.image_settings.media_type='IMAGE';r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA'
    r.image_settings.color_depth='8';r.image_settings.compression=22
    r.film_transparent=True;r.use_compositing=False;r.use_sequencer=False
    r.use_motion_blur=True;r.motion_blur_shutter=.344;r.use_persistent_data=True
    r.filepath='//../../../../work/premiere/homing/f';r.use_overwrite=False;r.engine='CYCLES'
    s.cycles.samples=22;s.cycles.adaptive_min_samples=5;s.cycles.adaptive_threshold=.048
    s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=False
    s.cycles.device='CPU';s.name='03c | The roofs, the canal, the palace'
    track=[]
    for f in range(A,B+1):
        s.frame_set(f)
        track.append([f,uv(s,root.matrix_world.translation),*[uv(s,eye.matrix_world.translation) for eye in eyes]])
    assert abs(track[4][1][0]-.5011647)<.0002 and track[-1][1][2]>52
    s.frame_set(2684)
    for scr in bpy.data.screens:
        for area in scr.areas:
            if area.type=='VIEW_3D':area.spaces.active.camera=s.camera
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(SRC),compress=True,relative_remap=False)
    (QC/'homing_models.json').write_text(json.dumps(dict(file=SRC.name,camera=s.camera.name,range=[A,B],focus_points=track,
        source=BASE.relative_to(ROOT).as_posix(),size=[3840,2160],objects=len(s.objects)),ensure_ascii=False,indent=1),encoding='utf8')
    print('RIVER',track[4],track[15],track[-1],flush=True)
    return s
def shoot():
    store=W/'homing';store.mkdir(exist_ok=True)
    ids=[f for f in range(A,B+1) if not png_is_4k(store/f'f{f:04d}.png')]
    if not ids:return
    bpy.ops.wm.open_mainfile(filepath=str(SRC),load_ui=False,use_scripts=False)
    s=bpy.context.scene;prepare(s,22)
    s.cycles.adaptive_min_samples=5;s.cycles.adaptive_threshold=.048
    r=s.render;r.image_settings.color_mode='RGBA';r.use_overwrite=False;r.use_placeholder=False
    r.filepath=str(store/'f')
    s.frame_start=ids[0];s.frame_end=ids[-1];s.frame_set(ids[0])
    t=time.monotonic()
    bpy.ops.render.render(animation=True)
    for f in ids:assert png_is_4k(store/f'f{f:04d}.png'),f
    journal(action='homing',source=SRC.relative_to(ROOT).as_posix(),frames=ids,samples=s.cycles.samples,
        seconds=round(time.monotonic()-t,3),device='GPU',resolution=[3840,2160],engine=s.render.engine)
    print('OVER THE RIVER',len(ids),flush=True)
if __name__=='__main__':
    op,*frames=sys.argv[sys.argv.index('--')+1:]
    if op=='make':
        s=build()
        if frames:proof(s,'homing',frames,768)
    elif op=='shoot':shoot()

