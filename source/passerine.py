"""Bridge the applause and the sculpt demonstration with one continuous 3-D performance.
An actual camera, articulated wings, blinking eyes and a new flight path take the same hero bird
from the spectator's left to the exact pose of the guild shot. The original film is never changed."""
import bpy,sys,json,os,math,time
from pathlib import Path
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view
sys.path.insert(0,str(Path(__file__).resolve().parent))
from uhd_book import *
import studio as st
from uhd_camera import prepare
from bookend_pass import journal
from uhd_camera import png_is_4k
from lamplighter import proof
W=ROOT/'work'/'premiere'
MASTER=INFO/'片头片尾三维'/'00d-飞入白模的青鸟.blend'
BASE=ROOT/'shots'/'10_guild.blend'
CROWD=INFO/'片头片尾三维'/'00c-全城挥手.blend'
A=2605;B=2643;START=2630;SHIFT=2307
def uv(s,w):
    c=world_to_camera_view(s,s.camera,w)
    return tuple(round(float(x),7) for x in (c.x,1-c.y,c.z))
def unproject(s,x,y,d):
    c=s.camera
    pts=c.data.view_frame(scene=s);x0,x1=min(p.x for p in pts),max(p.x for p in pts);y0,y1=min(p.y for p in pts),max(p.y for p in pts)
    q=V((x0+(x1-x0)*x,y1-(y1-y0)*y,pts[0].z))
    return c.matrix_world.normalized()@(q*(-d/q.z))
def camera_pass():
    st.init(2605,2643,mode='interior')
    from acting import interp
    bpy.ops.wm.open_mainfile(filepath=str(BASE),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    s.frame_set(2630)
    root=s.objects['The paper messenger']
    eyes=[x for x in root.children_recursive if x.name.startswith('Obsidian')]
    keep={root,*root.children_recursive}
    assert len(eyes)==2
    required=[o for o in s.objects if o not in keep and o.type not in ('LIGHT','CAMERA')]
    bpy.data.batch_remove(ids=required)
    bpy.data.orphans_purge(do_recursive=True)
    s.frame_start=A;s.frame_end=B
    for m in list(s.timeline_markers):
        if m.frame<2591 or m.frame>B:s.timeline_markers.remove(m)
    for n,l in [(2606,'Arrive'),(2620,'The hand'),(2630,'The guild'),(2637,'Colour')]:
        s.timeline_markers.new(l,frame=n)
    # Position in the camera frustum, distance and bank. Follow a rising arc just above the outstretched hand.
    path=[(2603,(-.186,.383,9.805,-5.,11.,-27.)),
        (2606,(-.064,.374,8.909,-10.,6.,-22.)),
        (2610,(.073,.412,8.177,-4.,9.,-17.)),
        (2615,(.202,.534,7.51,16.,14.,-16.)),
        (2619,(.289,.594,6.924,12.,1.,-21.)),
        (2622,(.334,.57,6.471,7.,-13.,-18.)),
        (2626,(.376,.526,6.127,-5.,-18.,-10.)),
        (2628,(.386,.49,5.892,-9.5,-16.,-8.11)),
        (2629,(.3887,.4678,5.73404,-8.48,-16.,-8.42)),
        (2630,(.38569,.43715,5.55048,-6.97,-16.,-8.93))]
    for f in range(2603,START):
        s.frame_set(f)
        x,y,z,rx,ry,rz=interp(f,path);p=unproject(s,x,y,z)
        root.location=p;root.rotation_euler=tuple(map(math.radians,(rx,ry,rz)))
        root.scale=(.786,)*3
        for prop in ('location','rotation_euler','scale'):root.keyframe_insert(data_path=prop,frame=f)
        cam=s.camera.data
        cam.dof.focus_distance=z-.165
        cam.dof.aperture_fstop=2.64 if f<2623 else 1.11+(2629-f)*.235
        for prop in ('focus_distance','aperture_fstop'):cam.dof.keyframe_insert(data_path=prop,frame=f)
        # Keep the flapping rhythm through the drop, with one short glide just over the child.
        for wing in [q for q in root.children_recursive if q.name.startswith('Parchment')]:
            t=1. if wing.location.y>0 else -1.
            a=min(1.,max(0.,(f-2622)/7.))
            flap=24+53*math.sin(f*2*math.pi/13)
            orig=math.degrees(wing.rotation_euler.x)*t
            wing.rotation_euler=(t*math.radians((1-a)*flap+a*orig),math.radians(7*math.cos(f*.413)),t*math.radians(-11))
            wing.keyframe_insert(data_path='rotation_euler',frame=f)
    r=s.render
    r.resolution_x=3840;r.resolution_y=2160;r.resolution_percentage=100;r.use_border=False
    r.image_settings.media_type='IMAGE';r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA'
    r.image_settings.color_depth='8';r.image_settings.compression=22
    r.film_transparent=True;r.use_compositing=False;r.use_sequencer=False
    r.use_motion_blur=True;r.motion_blur_shutter=.364;r.use_persistent_data=True
    r.filepath='//../../../../work/premiere/swift/f';r.use_overwrite=False
    r.engine='CYCLES'
    s.cycles.samples=18;s.cycles.adaptive_min_samples=4;s.cycles.adaptive_threshold=.054
    s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=False
    s.cycles.device='CPU';s.name='03b | From a hand to a new world'
    s.frame_set(2630)
    for scr in bpy.data.screens:
        for a in scr.areas:
            if a.type=='VIEW_3D':
                a.spaces.active.camera=s.camera
    path=[]
    for f in range(A,B+1):
        s.frame_set(f)
        eye=min([uv(s,q.matrix_world.translation) for q in eyes],key=lambda m:m[-1])
        path.append([f,uv(s,root.matrix_world.translation),eye])
    assert abs(path[2630-A][2][0]-.4462)<.002,path[2630-A]
    s.frame_set(2625)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER),compress=True,relative_remap=False)
    meta=dict(file=MASTER.name,camera=s.camera.name,range=[A,B],objects=len(s.objects),mesh_count=len(bpy.data.meshes),materials=len(bpy.data.materials),
        focus_points=path,source=BASE.relative_to(ROOT).as_posix(),size=[3840,2160])
    (QC/'swift_models.json').write_text(json.dumps(meta,ensure_ascii=False,indent=1),encoding='utf8')
    print('BIRD',len(keep),path[2628-A:2632-A],flush=True)
    return s
def render(kind):
    wax=kind.startswith('marble');trial=kind.endswith('draft')
    src=CROWD if wax else MASTER
    bpy.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    if wax:
        from plaster import config
        config(s,'wax',848 if trial else 3840)
        s.display.shading.single_color=(.673,.786,.862);s.display.shading.cavity_valley_factor=1.28
        s.display.matcap_ssao_samples=24;s.display.render_aa='8'
        s.render.image_settings.compression=36;s.render.image_settings.color_depth='8'
        a,b=126,143
    else:
        a,b=A,B
        prepare(s,20)
        s.render.image_settings.color_mode='RGBA'
        s.cycles.adaptive_min_samples=5;s.cycles.adaptive_threshold=.049
        s.cycles.use_auto_tile=False
    slot=W/kind;slot.mkdir(parents=True,exist_ok=True)
    ids=[i for i in range(a,b+1) if not png_is_4k(slot/f'f{i:04d}.png')]
    if not ids:return
    s.render.filepath=str(slot/'f');s.render.use_overwrite=False;s.render.use_placeholder=False
    s.frame_start=ids[0];s.frame_end=ids[-1];s.frame_set(ids[0])
    t=time.monotonic();bpy.ops.render.render(animation=True)
    if trial:return
    for f in ids:assert png_is_4k(slot/f'f{f:04d}.png')
    journal(action=kind,source=src.relative_to(ROOT).as_posix(),frames=ids,samples=None if wax else s.cycles.samples,
        seconds=round(time.monotonic()-t,3),device='GPU',resolution=[3840,2160],engine=s.render.engine)
    print('BRIDGE DONE',kind,len(ids),flush=True)
if __name__=='__main__':
    op,*frames=sys.argv[sys.argv.index('--')+1:]
    if op=='make':
        s=camera_pass()
        if frames:proof(s,'swift',frames,int(os.getenv('PROOF_W',832)))
    else:render(op)

