"""Read the saved Blender files afresh, then verify the visible shot setup and local dependencies."""
from pathlib import Path
import bpy,json,sys
R=Path(__file__).resolve().parents[1];D=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场'
out=D/'交付核查';out.mkdir(exist_ok=True)
report=[];final=sys.argv[-1]=='final'
items=sorted(D.glob('*.blend'))
if final:assert len(items)==6,items
for p in items:
    bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    def dependencies():
        absent=[]
        for im in bpy.data.images:
            if im.users and im.source=='FILE' and im.filepath and not im.packed_file:
                if not Path(bpy.path.abspath(im.filepath)).exists():absent.append(im.filepath)
        for font in bpy.data.fonts:
            if font.users and font.filepath not in ('','<builtin>') and not font.packed_file and not Path(bpy.path.abspath(font.filepath)).exists():absent.append(font.filepath)
        return absent
    it=dict(name=p.name,scene=s.name,range=[s.frame_start,s.frame_end],geometry=[s.render.resolution_x,s.render.resolution_y],
        meshes=len([o for o in s.objects if o.type=='MESH']),missing=dependencies(),packed_images=[im.name for im in bpy.data.images if im.packed_file])
    if p.name.startswith(('01-','04-')):
        assert s.frame_start==1 and s.frame_end==144
        eyes=[o for o in s.objects if o.type=='MESH' and any(g.name.startswith('02   /') for g in o.users_collection)]
        assert len(eyes)==7 and all(o.animation_data for o in eyes)
        it['near_eye']=[o.name for o in eyes]
        s.frame_set(60);d=(s.objects['Inky rim'].matrix_world.translation-s.objects['Obsidian'].matrix_world.translation).length
        s.frame_set(113);d2=(s.objects['Inky rim'].matrix_world.translation-s.objects['Obsidian'].matrix_world.translation).length
        assert d>.25 and d2<.05,(d,d2)
        it['pupil_distance']=[round(d,5),round(d2,5)]
    if p.name.startswith('02-'):
        assert s.frame_end-s.frame_start+1==198
        proxy=next(o for o in s.objects if o.name.startswith('Miniature • projected'))
        orig=next(o for o in s.objects if o.type=='CAMERA' and o!=s.camera and o.name.startswith('03b'))
        err=[]
        for i in range(443,641):
            s.frame_set(i);err.append((proxy.matrix_world.translation-orig.matrix_world.translation).length)
        assert max(err)<.001
        it['camera_deviation_max']=max(err);it['matched_samples']=len(err)
    if p.name.startswith('03-'):assert len(it['packed_images'])>=2
    if p.name.startswith('06-'):
        it['timelines']=[]
        for scene in bpy.data.scenes:
            seq=scene.sequence_editor.strips
            tracks=sorted([o for o in seq if o.type=='MOVIE'],key=lambda z:z.left_handle)
            assert len(tracks)==8 and len([o for o in seq if o.type=='SOUND' and o.sound.packed_file])==2
            for obj in tracks:assert Path(bpy.path.abspath(obj.filepath)).exists()
            assert tracks[0].left_handle==1 and tracks[-1].right_handle==1153 and all(o.right_handle==q.left_handle for o,q in zip(tracks,tracks[1:]))
            it['timelines'].append([scene.name,len(tracks),len(scene.timeline_markers)])
    assert not it['missing'],it
    print('READ',it['name'],it['geometry'],it['meshes'],it['missing'],flush=True);report.append(it)
(out/'三维工程复开记录.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print('SCENE CHECKS COMPLETE',len(report),flush=True)
