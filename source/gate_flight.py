"""The other side of the portal. All geometry and lens motion are native Blender.
Join the real prologue bridge and the existing crown city in world space at the south arch.
The finished insert is a new camera, and does not contain frames from another film or intro."""
import sys,bpy,os,math,time,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gate_route import *
from uhd_book import ROOT,INFO,QC
from uhd_camera import prepare,png_is_4k
from bookend_pass import journal
import studio as st
from mathutils import Vector as V
from lamplighter import proof
PATH=INFO/'片头片尾三维'/AERIAL_NAME
T=ROOT/'work'/'premiere'/'kingdom_pov'
A=FIRST+CLOCK_SHIFT;B=LAST+CLOCK_SHIFT
def compose_bridge(s):
    # The dressed characters, bridge, standard and the gold two-stud brick are an exact copy from the first musical frame.
    # Import into this new file locally. There is no library dependency once the shot is saved.
    with bpy.data.libraries.load(str(ROOT/'shots'/'01_vow.blend'),link=False) as (raw,data):
        print('Available crossing groups',raw.collections,flush=True)
        data.collections=[k for k in raw.collections if k.startswith(('10 | The Vesper crossing','20 | Witnesses','21 | Finn','22 | Oren','23 | Alder','24 | Crown stone'))]
    assert len(data.collections)==6
    loc=st.group('98 | The first shot • a landing place')
    pivot=st.root('First crossing • capital scale',PORT)
    pivot.scale=(U,)*3
    for coll in data.collections:
        loc.children.link(coll)
        for o in coll.all_objects:
            if o.parent is None:o.parent=pivot
    s.frame_set(1)
    for coll in data.collections:
        for o in coll.all_objects:
            if o.animation_data:
                o.animation_data_clear()
            if o.type=='LIGHT':o.hide_render=True
    s.frame_set(A)
    # Retaining wall and the stepped approaches to the new, raised bridge at y=-67.
    stone=st.mat('Approach | sandstone','D1A064',.05,.42)
    cold=st.mat('Approach | bluestone','637E89',.026,.437)
    rail=st.mat('Handrail | pale','E7D5B1',.049,.338)
    for side in (-1,1):
        for k in range(8):
            x=(6.761+k*.816)*side
            z=7.471-k*.162
            st.box('The flight of steps',(x,-68.113,(z+5.66)/2),(.813,4.991,z-5.66),stone if not k%2 else cold,.023)
            st.box('Limestone tread',(x,-68.104,z-.042),(.832,5.029,.125),rail,.016)
            st.box('Stone baluster',(x,-70.349,z+.236),(.756,.426,.49),cold,.027)
            st.box('Golden handle',(x,-70.356,z+.563),(.813,.493,.164),stone,.019)
    left=st.light('A skim over the brick',(-2.884,-72.38,11.153),(0,-70.4,8.193),124,'FFF4D7',2.75)
    right=st.light('Reflected blue from the river',(3.05,-73.121,8.91),(0,-70.45,8.2),73,'CFEFFF',2.19)
def build():
    bpy.ops.wm.open_mainfile(filepath=str(ROOT/'shots'/'19_coda.blend'),load_ui=False,use_scripts=False)
    s=st.sc=bpy.context.scene;st.coll=s.collection
    st.camera_tracks.clear();st.geometry.clear();st.links.clear();st.mat.cache_clear();st.palette()
    s.timeline_markers.clear();s.camera=None
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
    compose_bridge(s)
    s.camera=None;s.timeline_markers.clear()
    st.group('99 | Straight to the river')
    c=st.cam('V | The river finds the stone',[dive(f) for f in range(FIRST-1,LAST+2)])
    c.data.clip_end=3600;c.data.clip_start=.024
    s.camera=c;s.name='V | From the flight of a knight to the last gold brick'
    s.frame_start=A;s.frame_end=B
    s.render.use_motion_blur=True;s.render.motion_blur_shutter=.181
    s.render.resolution_percentage=100;s.render.resolution_x=3840;s.render.resolution_y=2160
    s.render.filepath='//../../../../work/premiere/kingdom_pov/f'
    s.cycles.samples=AERIAL_SAMPLES;s.cycles.adaptive_min_samples=5;s.cycles.adaptive_threshold=.066
    s.frame_set(CLOCK_SHIFT+491)
    for sc in bpy.data.screens:
        for area in sc.areas:
            if area.type=='VIEW_3D':
                v=area.spaces.active;v.camera=c;v.region_3d.view_perspective='CAMERA'
                v.overlay.show_overlays=False;v.shading.type='SOLID';v.shading.color_type='MATERIAL'
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(PATH),compress=True,relative_remap=False)
    row=dict(file=PATH.name,range=[A,B],size=[3840,2160],camera=c.name,objects=len(s.objects),meshes=len(bpy.data.meshes),
             attachment=PORT,scale=U,source_files=['shots/19_coda.blend','shots/01_vow.blend'])
    (QC/'kingdom_pov_models.json').write_text(json.dumps(row,ensure_ascii=False,indent=1),encoding='utf8')
    print('BOTH SIDES',row,flush=True)
    return s
def take():
    T.mkdir(parents=True,exist_ok=True)
    ids=[i for i in range(A,B+1) if not png_is_4k(T/f'f{i:04d}.png')]
    if not ids:return
    bpy.ops.wm.open_mainfile(filepath=str(PATH),load_ui=False,use_scripts=False)
    s=bpy.context.scene;prepare(s,AERIAL_SAMPLES)
    s.cycles.adaptive_min_samples=5;s.cycles.adaptive_threshold=.066
    s.render.filepath=str(T/'f');s.render.use_overwrite=False;s.render.use_placeholder=False
    s.frame_start=ids[0];s.frame_end=ids[-1];s.frame_set(ids[0])
    print('GATE FLIGHT',A,B,len(ids),flush=True);beg=time.monotonic()
    bpy.ops.render.render(animation=True)
    for i in range(A,B+1):assert png_is_4k(T/f'f{i:04d}.png'),i
    journal(action='kingdom_pov',frames=ids,source=PATH.relative_to(ROOT).as_posix(),device='GPU',engine=s.render.engine,samples=AERIAL_SAMPLES,
        seconds=round(time.monotonic()-beg,3),resolution=[3840,2160])
    print('DIVE',len(ids),flush=True)
if __name__=='__main__':
    act,*ids=st.read_args()
    if act=='take':take()
    else:
        if act=='make':s=build()
        else:
            bpy.ops.wm.open_mainfile(filepath=str(PATH),load_ui=False,use_scripts=False);s=bpy.context.scene
        if ids:proof(s,'kingdom_pov',[int(k)+CLOCK_SHIFT for k in ids],int(os.getenv('PROOF_W','624')))
