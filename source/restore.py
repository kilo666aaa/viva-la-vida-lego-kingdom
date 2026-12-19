"""Re-render the saved shots without re-running any procedural model generator.
Run with a normal Python interpreter. Blender calls back into this file in background mode.
"""
from pathlib import Path
import sys,os,subprocess,shutil,argparse
sys.path.insert(0,str(Path(__file__).resolve().parent))
from book import ROOT,reels
def within_blender():
    import bpy
    s=bpy.context.scene
    pos=sys.argv.index('--')+1
    assert sys.argv[pos]=='render_saved'
    base=Path(sys.argv[pos+1])
    frame=int(sys.argv[pos+2])
    pref=bpy.context.preferences.addons['cycles'].preferences
    if sys.argv[pos+3]!='cpu':
        try:
            pref.compute_device_type='OPTIX';pref.refresh_devices()
            for d in pref.devices:d.use=(d.type=='OPTIX')
            if any(d.use for d in pref.devices):
                s.cycles.device='GPU';s.cycles.denoiser='OPTIX'
            else:raise RuntimeError()
        except Exception:s.cycles.device='CPU'
    else:s.cycles.device='CPU'
    if s.cycles.device=='CPU':
        s.cycles.denoiser='OPENIMAGEDENOISE'
        if hasattr(s.render,'compositor_device'):s.render.compositor_device='CPU'
    print('Rendering saved shot',Path(bpy.data.filepath).name,s.cycles.device,flush=True)
    s.render.use_overwrite=False
    if frame:
        assert s.frame_start<=frame<=s.frame_end
        s.frame_set(frame)
        s.render.filepath=str(base/f'f{frame:04d}.png')
        bpy.ops.render.render(write_still=True)
    else:
        s.render.filepath=str(base/'f')
        bpy.ops.render.render(animation=True)
def verify_png(p):
    if not p.is_file() or p.stat().st_size<400:return False
    with p.open('rb') as stream:
        stream.seek(16)
        if stream.read(8)!=(1920).to_bytes(4,'big')+(1080).to_bytes(4,'big'):return False
        stream.seek(-8,2)
        return stream.read(4)==b'IEND'
def main():
    p=argparse.ArgumentParser(description='Re-render the locked 3D shots. No saved Blender file is modified.')
    p.add_argument('shot',nargs='?',help='Such as 10_guild. Add --verse for a fly-type shot.')
    p.add_argument('--frame',type=int,help='One test frame, written to work/single/')
    p.add_argument('--all',action='store_true',help='Rebuild every missing production frame in both picture branches.')
    p.add_argument('--cpu',action='store_true')
    p.add_argument('--verse',action='store_true')
    p.add_argument('--blender',default=os.getenv('BLENDER') or shutil.which('blender') or r'E:\steam\steamapps\common\Blender\blender.exe')
    arg=p.parse_args()
    all_shots=[(v,k) for v in [False,True] for k in reels(v)]
    if not arg.shot and not arg.all:
        for v,k in all_shots:print(k['code'],k['a'],k['b'],'--verse' if v else '')
        return
    if arg.all and (arg.shot or arg.frame or arg.verse):p.error('Choose --all or a single shot.')
    if not Path(arg.blender).is_file():p.error('Pass --blender and the path to Blender 5.3.')
    jobs=[(v,k) for v,k in all_shots if arg.all or (arg.shot==k['code'] and arg.verse==v)]
    if not jobs:p.error('Unknown shot. Run without options to list all shots.')
    for v,k in jobs:
        a,b=k['a'],k['b']
        if arg.frame is not None and not a<=arg.frame<=b:p.error(f"Use a frame inside {a}..{b}.")
        base=ROOT/('lyric_renders' if v else 'renders')/k['code']
        if arg.frame:base=ROOT/'work'/'single'/('verse' if v else 'clean')/k['code']
        base.mkdir(exist_ok=True,parents=True)
        seq=range(a,b+1) if not arg.frame else [arg.frame]
        dest=[base/f'f{i:04d}.png' for i in seq]
        if not arg.frame:
            broken=[str(q) for q in dest if q.exists() and not verify_png(q)]
            if broken:raise ValueError('Move any partial PNG aside before resuming: '+broken[0])
            if all(verify_png(q) for q in dest):continue
        cmd=[arg.blender,'-b','--factory-startup',str(k['path']),'--python-exit-code','1','--python',str(Path(__file__).resolve()),'--','render_saved',str(base),str(arg.frame or 0),'cpu' if arg.cpu else 'auto']
        subprocess.run(cmd,check=True)
        for q in dest:
            if not verify_png(q):raise ValueError(f'Incomplete image {q}')
        print('Verified',k['code'],len(dest),'frames',flush=True)
if __name__=='__main__':
    if '--' in sys.argv and 'render_saved' in sys.argv:within_blender()
    else:main()

