"""Direct CPU camera rehearsals for judging the entire choreography before OptiX capture.
The rushes are segregated from both the 4K plates and the film."""
from pathlib import Path
import os,sys,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bpy
from gate_show import model,ROOT,SHOTS
from gate_route import *
import gate_flight
OUT=ROOT/'work'/'gate'/'dailies'
def shoot(name):
    if name=='kingdom_pov':
        p=gate_flight.PATH;a=FIRST+CLOCK_SHIFT;b=LAST+CLOCK_SHIFT
    else:
        p=model(name);a,b=SHOTS[name][:2]
    folder=OUT/name;folder.mkdir(exist_ok=True,parents=True)
    ids=[i for i in range(a,b+1) if not (folder/f'f{i:04d}.png').exists()]
    if not ids:return
    bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    s.render.resolution_x=640;s.render.resolution_y=360;s.render.resolution_percentage=100
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB' if name=='kingdom_pov' else 'RGBA'
    s.render.image_settings.color_depth='8';s.render.image_settings.compression=13
    s.render.use_overwrite=False;s.render.use_placeholder=False;s.render.use_persistent_data=True
    s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=False;s.cycles.device='CPU'
    s.cycles.samples=3 if name!='kingdom_pov' else 4;s.cycles.adaptive_min_samples=2
    s.cycles.max_bounces=3;s.cycles.glossy_bounces=1;s.cycles.diffuse_bounces=1
    s.render.threads_mode='FIXED';s.render.threads=5
    if hasattr(s.render,'compositor_device'):s.render.compositor_device='CPU'
    s.render.filepath=str(folder/'f');s.frame_start=ids[0];s.frame_end=ids[-1]
    s.frame_set(ids[0]);beg=time.monotonic()
    print('REHEARSAL',name,len(ids),flush=True)
    bpy.ops.render.render(animation=True)
    print('DONE',name,len(ids),round(time.monotonic()-beg,3),flush=True)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    for key in args:shoot(key)

