"""Native 3840x2160 pass from the saved cameras. Never touch the 1080p masters or creative files."""
from pathlib import Path
import os,sys,bpy,time,json,shutil,struct
sys.path.insert(0,str(Path(__file__).resolve().parent))
from book import ROOT,OUT,CHECK,reels
FOLDER=ROOT/'work'/os.environ.get('VIVA_PLATES','large_format')
FOLDER.mkdir(exist_ok=True,parents=True)
def png_is_4k(p):
    if not p.is_file() or p.stat().st_size<8000:return False
    with p.open('rb') as fp:
        fp.seek(16)
        if struct.unpack('>II',fp.read(8))!=(3840,2160):return False
        fp.seek(-8,2)
        return fp.read(4)==b'IEND'
def prepare(s,samples):
    pref=bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type='OPTIX';pref.refresh_devices()
    for dev in pref.devices:dev.use=dev.type=='OPTIX'
    assert any(dev.use for dev in pref.devices),'No Optix device'
    s.render.engine='CYCLES';s.cycles.device='GPU';s.cycles.denoiser='OPTIX';s.cycles.use_denoising=True
    s.cycles.samples=samples
    s.cycles.adaptive_min_samples=3 if samples<20 else 4
    if samples<=8:s.cycles.adaptive_min_samples=2
    s.cycles.adaptive_threshold=float(os.environ.get('VIVA_THRESHOLD','.096'))
    s.cycles.use_auto_tile=False
    if 'VIVA_BOUNCES' in os.environ:
        s.cycles.max_bounces=int(os.environ.get('VIVA_BOUNCES','4'))
    s.render.resolution_percentage=100;s.render.resolution_x=3840;s.render.resolution_y=2160
    s.render.image_settings.media_type='IMAGE'
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8'
    s.render.image_settings.compression=32
    s.render.use_overwrite=False;s.render.use_persistent_data=True
    s.render.use_placeholder=False;s.render.use_file_extension=True
    s.render.use_border=False
    if 'SMALL_TILE' in os.environ:
        s.cycles.use_auto_tile=True;s.cycles.tile_size=1024
    if 'CPU_DENOISE' in os.environ:
        s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=False
        if hasattr(s.render,'compositor_device'):s.render.compositor_device='CPU'
def render(name,sp,selection):
    branch=name.startswith('+');name=name.lstrip('+')
    k=next(m for m in reels(branch) if m['code']==name)
    base=FOLDER/('lyric' if branch else 'clean')/name
    base.mkdir(exist_ok=True,parents=True)
    if selection=='-':seq=range(k['a'],k['b']+1)
    elif ':' in selection:
        start,end=map(int,selection.split(':'));seq=range(start,end+1)
    else:seq=list(map(int,selection.split(',')))
    assert k['a']<=min(seq)<=max(seq)<=k['b']
    def path(f):return base/f'f{f:04d}.png'
    wanted=[f for f in seq if not png_is_4k(path(f))]
    if not wanted:return
    assert all(not path(f).exists() for f in wanted),'A partial file is present'
    assert shutil.disk_usage(ROOT).free>12*1024**3,'Check free space'
    print('START',name,sp,selection,len(wanted),flush=True)
    bpy.ops.wm.open_mainfile(filepath=str(k['path']),load_ui=False,use_scripts=False)
    s=bpy.context.scene;prepare(s,sp)
    s.frame_set(wanted[0]);t0=time.perf_counter()
    print('CAMERA', k['code'], s.camera.name, s.render.resolution_x,s.render.resolution_y,s.cycles.samples,s.cycles.device,flush=True)
    if isinstance(seq,range) and len(wanted)>1:
        s.render.filepath=str(base/'f')
        s.frame_start=wanted[0];s.frame_end=wanted[-1]
        last=[time.perf_counter()]
        def progress(sc,*ignored):
            t=time.perf_counter()
            print('FRAME',name,sc.frame_current,round(t-last[0],3),round(t-t0,1),flush=True)
            last[0]=t
        bpy.app.handlers.render_write.append(progress)
        try:bpy.ops.render.render(animation=True)
        finally:bpy.app.handlers.render_write.remove(progress)
    else:
        for f in wanted:
            t=time.perf_counter();s.frame_set(f);s.render.filepath=str(path(f))
            bpy.ops.render.render(write_still=True)
            print('FRAME',name,f,round(time.perf_counter()-t,3),round(time.perf_counter()-t0,1),flush=True)
    for f in seq:assert png_is_4k(path(f)),path(f)
    d=dict(name=name,source=k['path'].relative_to(ROOT).as_posix(),rendered=wanted,samples=sp,resolution=[3840,2160],device=s.cycles.device,denoiser=s.cycles.denoiser,adaptive_threshold=s.cycles.adaptive_threshold,seconds=round(time.perf_counter()-t0,1))
    with (FOLDER/'passes.jsonl').open('a',encoding='utf8') as out:
        out.write(json.dumps(d,ensure_ascii=False)+'\n')
    print('CHECKED',name,len(seq),d['seconds'],flush=True)
def command_line():
    args=sys.argv[sys.argv.index('--')+1:]
    # A finite insert reel can re-order the same native shots to make an opening preview earlier.
    # Load one file at a time. The regular shot list will skip all completed plates.
    q=FOLDER/'opening_order.json'
    if q.exists() and len(args)==1:
        req,_,selection=args[0].split('@')
        inserts=json.loads(q.read_text('utf8')).get(req+'@'+selection,[])
        if inserts:print('PRIORITY PLATES',inserts,flush=True)
        for extra in inserts:
            code,n,rr=extra.split('@')
            render(code,int(n),rr)
    if len(args)==1 and (FOLDER/'inserts.json').exists():
        from bookend_pass import prereel
        req,_,slice_id=args[0].split('@')
        prereel(FOLDER/'inserts.json',req,slice_id)
    for req in args:
        label,sp,frames=req.split('@')
        render(label,int(sp),frames)
if __name__=='__main__':command_line()

