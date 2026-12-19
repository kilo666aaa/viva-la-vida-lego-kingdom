"""Save non-destructive native camera copies, then open them in Blender for a second check."""
import bpy,sys,os,json,hashlib,math,gc,csv,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shelf import *
def digest(p):
    with p.open('rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
def solid_type():
    # Turn the two display inscriptions into geometry, preserving their actions and bevels.
    # An opened copy needs neither the original fonts nor externally linked font files.
    labels=[q for q in bpy.context.scene.objects if q.type=='FONT']
    if not labels:
        for ft in list(bpy.data.fonts):
            if ft.filepath and ft.filepath!='<builtin>':bpy.data.fonts.remove(ft,do_unlink=True)
        return
    bpy.ops.object.select_all(action='DESELECT')
    for q in labels:
        q['铭文']=q.data.body;q.select_set(True)
    bpy.context.view_layer.objects.active=labels[0]
    assert 'FINISHED' in bpy.ops.object.convert(target='MESH')
    for q in list(bpy.data.curves):
        if q.users==0 and hasattr(q,'body'):bpy.data.curves.remove(q)
    for ft in list(bpy.data.fonts):
        if ft.users==0 and ft.filepath and ft.filepath!='<builtin>':bpy.data.fonts.remove(ft)
def inspect(m):
    s=bpy.context.scene
    assert (s.frame_start,s.frame_end,s.render.fps,s.render.fps_base)==(m.a,m.b,24,1.0),(m.key,s.frame_start,s.frame_end,s.render.fps)
    assert s.camera and len(s.objects)>0 and len(bpy.data.actions)>0,m.key
    files=list(bpy.utils.blend_paths(absolute=True,packed=False))
    files=[x for x in files if x and Path(x)!=Path(bpy.path.abspath(s.render.filepath))]
    if m.key=='kingdom_pov':
        # The prologue bridge was appended with link=False. The weak import history is metadata.
        assert len(bpy.data.libraries)==0
        co=next(x for x in MODELS if x.key=='01_vow')
        assert all(Path(t).name in {co.src.name,co.dst.name} for t in files)
        files=[]
    assert not files,(m.key,files[:3])
    poses=[]
    for i in sorted({m.a,m.frame,m.b,*[v.frame for v in s.timeline_markers if v.camera and m.a<=v.frame<=m.b]}):
        s.frame_set(i)
        assert s.camera and s.camera.type=='CAMERA'
        lens=s.camera.data
        pose=[*sum([list(r) for r in s.camera.matrix_world],[]),lens.lens,lens.clip_start,lens.clip_end,lens.dof.focus_distance]
        poses.append([i,s.camera.name,[round(float(x),4) for x in pose]])
    s.frame_set(m.frame)
    geometry=hashlib.sha256()
    types={}
    for o in sorted(s.objects,key=lambda x:x.name):
        types[o.type]=types.get(o.type,0)+1
        geometry.update((o.name+'|'+o.type+'|'+(o.data.name if o.data else '-')+'\n').encode())
    return dict(objects=len(s.objects),types=types,meshes=sum(x.users>0 for x in bpy.data.meshes),actions=sum(x.users>0 for x in bpy.data.actions),materials=sum(x.users>0 for x in bpy.data.materials),
        external=files,object_list=geometry.hexdigest(),poses=poses)
def openfile(p):
    bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=True,use_scripts=False)
    assert Path(bpy.data.filepath)==p
    return bpy.context.scene
def setup(m,s):
    # Keep the saved camera, geometry and timing intact. File Output goes to a separate local folder.
    if m.key=='kingdom_pov':
        co=next(x for x in MODELS if x.key=='01_vow')
        for ids in [bpy.data.collections,bpy.data.meshes,bpy.data.materials,bpy.data.lights]:
            for x in ids:
                if x.library_weak_reference:x.library_weak_reference.filepath='//../'+co.location()
    r=s.render;r.resolution_x=3840;r.resolution_y=2160;r.resolution_percentage=100
    r.image_settings.media_type='IMAGE';r.image_settings.file_format='PNG';r.image_settings.color_depth='8'
    r.image_settings.color_mode='RGBA' if r.film_transparent else 'RGB'
    r.filepath='//复渲/'+m.dst.stem+'/f'
    r.use_overwrite=False;r.use_placeholder=False;r.use_file_extension=True
    r.use_border=False;r.use_simplify=False;r.use_sequencer=False
    assert r.engine=='CYCLES'
    s.cycles.samples=max(s.cycles.samples,32)
    s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=False
    s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=min(s.cycles.adaptive_threshold,.06)
    s.frame_step=1;s.use_preview_range=False;s.frame_set(m.frame)
    s['分镜']=m.title;s['动作']=m.note
    s['时码']=f'本镜第 {m.a} 帧对应电影第 {m.film} 帧。每秒 24 帧。'
    s['使用']='打开时在摄影机视角。按小键盘 0 切换自由视角。F12 按 3840 × 2160 渲染一帧。'
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type!='VIEW_3D':continue
            sp=area.spaces.active
            sp.shading.type='SOLID';sp.shading.color_type='MATERIAL';sp.shading.light='STUDIO'
            sp.overlay.show_overlays=False
            sp.show_gizmo=False;sp.clip_start=.01;sp.clip_end=2000
            if sp.region_3d:
                sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=19
                sp.region_3d.view_camera_offset=(0.,0.)
    m.dst.parent.mkdir(exist_ok=True,parents=True)
    bpy.context.preferences.filepaths.save_version=0
    tmp=m.dst.with_suffix('.stage.blend')
    bpy.ops.wm.save_as_mainfile(filepath=str(tmp),compress=True,relative_remap=False)
    tmp.replace(m.dst)
def verify(m,source):
    s=openfile(m.dst)
    assert s.frame_current==m.frame and s.render.filepath.replace('\\','/')=='//复渲/'+m.dst.stem+'/f',(s.frame_current,m.frame,s.render.filepath)
    assert (s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage)==(3840,2160,100)
    assert not s.render.use_overwrite and s.render.image_settings.file_format=='PNG'
    proof=inspect(m)
    for k in proof:
        assert proof[k]==source[k],(m.key,k,str(source[k])[:350],str(proof[k])[:350])
    return dict(source=m.src.relative_to(ROOT).as_posix(),saved=m.location(),first=m.a,last=m.b,entry=m.frame,
        film_start=m.film,sha256=digest(m.dst),source_sha256=digest(m.src),native=[3840,2160],**proof)
def main():
    params=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    storage=ROOT/'work'/'check_4k'/'models'
    storage.mkdir(exist_ok=True,parents=True)
    result=[]
    for m in MODELS:
        if params and m.key not in params:continue
        p=storage/(m.key+'.json')
        if p.exists() and m.dst.exists():
            proof=json.loads(p.read_text('utf-8'))
            if (proof['source_sha256'],proof['sha256'])==(digest(m.src),digest(m.dst)) and proof.get('film_start')==m.film and proof.get('entry')==m.frame:
                result.append(proof);continue
        print('PREP',m.key,flush=True)
        s=openfile(m.src);solid_type();source=inspect(m)
        setup(m,s);proof=verify(m,source)
        result.append(proof)
        p.write_text(json.dumps(proof,ensure_ascii=False,indent=1),encoding='utf-8')
        print('SAVED AND REOPENED',m.key,proof['objects'],proof['actions'],flush=True)
        gc.collect()
    if not params:
        assert len(result)==len(MODELS)==51
        (QC/'三维分镜复开与机位.json').write_text(json.dumps(result,ensure_ascii=False,indent=1),encoding='utf-8')
        with (SHELF/'分镜索引.csv').open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.writer(f)
            w.writerow(['场景','本镜首帧','本镜尾帧','打开帧','电影对应首帧','电影时码','物体','网格','材质','动作数据块','剧情','可编辑文件','建模原件','SHA256'])
            for m,k in zip(MODELS,result):
                w.writerow([m.title,m.a,m.b,m.frame,m.film,tc(m.film),k['objects'],k['meshes'],k['materials'],k['actions'],m.note,m.location(),k['source'],k['sha256']])
    print('ALL MODELS',len(result),flush=True)
if __name__=='__main__':main()

