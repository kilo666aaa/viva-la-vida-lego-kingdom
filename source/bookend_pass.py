"""Sequential 4K insert roll. Uses no background GPU while a camera is busy.
Standalone usage: blender -b --factory-startup --python-exit-code 1 -P source/bookend_pass.py -- shutter plaster
"""
import bpy,json,sys,os,time,math,traceback
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from book import ROOT
from uhd_camera import prepare,png_is_4k
from hook_ramp import ramp
STORE=ROOT/'work'/'premiere'
def journal(**kw):
    with (STORE/'insert_passes.jsonl').open('a',encoding='utf8') as fp:
        fp.write(json.dumps(dict(when=time.time(),**kw),ensure_ascii=False)+'\n')
def open_shot(name):
    p=ROOT/'shots'/(name+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
    return bpy.context.scene
def motion():
    place=STORE/'shutter'
    place.mkdir(exist_ok=True)
    s=open_shot('12_fall');prepare(s,24)
    s.cycles.adaptive_threshold=.056;s.cycles.adaptive_min_samples=5
    s.render.use_motion_blur=True;s.render.use_overwrite=True
    for i in range(19,65):
        p=place/f'k{i:04d}.png'
        if png_is_4k(p):continue
        tm=ramp(i);v=ramp(i+.5)-ramp(i-.5)
        shutter=min(1.43,max(.16,v*.294))
        if i==64:shutter=.21
        s.render.motion_blur_shutter=shutter
        s.frame_set(math.floor(tm),subframe=tm-math.floor(tm))
        s.render.filepath=str(p)
        beg=time.monotonic()
        print('CAPTURE clock',i,round(tm,3),round(v,2),round(shutter,3),s.camera.name,flush=True)
        bpy.ops.render.render(write_still=True)
        assert png_is_4k(p),p
        journal(action='shutter',frame=i,source='shots/12_fall.blend',at=tm,shutter=shutter,samples=s.cycles.samples,seconds=round(time.monotonic()-beg,3),resolution=[3840,2160])
    print('CLOCK COMPLETE',flush=True)
def plaster():
    from plaster import config
    place=STORE/'clay';place.mkdir(exist_ok=True)
    for name,a,b in [('03_court',339,442),('10_guild',2630,2675),('03_flight',472,624)]:
        s=open_shot(name);config(s,'wax',3840)
        s.display.shading.single_color=(.673,.786,.862);s.display.shading.cavity_valley_factor=1.28
        s.display.matcap_ssao_samples=24;s.display.render_aa='8'
        s.render.image_settings.compression=36;s.render.image_settings.color_depth='8'
        s.render.use_overwrite=False
        s.frame_set(a);s.frame_start=a;s.frame_end=b;s.render.filepath=str(place/'p')
        todo=[i for i in range(a,b+1) if not png_is_4k(place/f'p{i:04d}.png')]
        if not todo:continue
        print('PLASTER UHD',name,a,b,s.render.resolution_x,s.render.resolution_y,flush=True)
        t=time.monotonic()
        bpy.ops.render.render(animation=True)
        for i in range(a,b+1):assert png_is_4k(place/f'p{i:04d}.png'),i
        journal(action='plaster',source=f'shots/{name}.blend',frames=todo,resolution=[3840,2160],engine=s.render.engine,seconds=round(time.monotonic()-t,3))
        print('MODEL PASS',name,len(todo),round(time.monotonic()-t,2),flush=True)
def scenery(name):
    from clockworks import render_model
    render_model(name)
def run(tasks):
    for job in tasks:
        print('ADDITIONAL ROLL',job,flush=True)
        if job=='shutter':motion()
        elif job=='plaster':plaster()
        elif job in ('seal','town'):scenery(job)
        elif job in ('swift','marble'):
            from passerine import render as air
            air(job)
        elif job=='homing':
            from flyhome import shoot
            shoot()
        elif job in ('incantation','keystone','gallop','through'):
            from gate_show import take as portal
            portal(job)
        elif job=='kingdom_pov':
            from gate_flight import take as river
            river()
        elif job=='breath':
            from held_breath import take as pause
            pause()
        elif job in ('host','pace','vista','portico','ensemble','quay','hosttail'):
            from lamplighter import take
            take(job)
        else:raise ValueError(job)
def prereel(schedule,name,slice_id):
    if not schedule.is_file():return
    jobs=json.loads(schedule.read_text('utf8')).get(name+'@'+slice_id,[])
    if not jobs:return
    try:run(jobs)
    except Exception:
        print('EXTRA SHOT NEEDS REVIEW',jobs,flush=True)
        traceback.print_exc()
        journal(action='pending',jobs=jobs,reason=traceback.format_exc())
if __name__=='__main__':run(sys.argv[sys.argv.index('--')+1:])
