"""Additional undecorated geometry plates, taken from the locked cinematography."""
import sys, time, bpy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'source'))
from plaster import config
w=ROOT/'work'/'atelier'/'wax'
w.mkdir(exist_ok=True,parents=True)
for name,a,b in [('03_flight',443,471),('03_flight',625,640),('10_guild',2590,2629),
                 ('11_gale',2676,2775),('19_return',5400,5555),('19_coda',5556,5670),('17_bridge',4692,4835)]:
    if all((w/f'p{i:04d}.png').exists() for i in range(a,b+1)):continue
    bpy.ops.wm.open_mainfile(filepath=str(ROOT/'shots'/(name+'.blend')),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    config(s,'wax',3840)
    s.display.shading.single_color=(.673,.786,.862)
    s.display.shading.cavity_valley_factor=1.28
    s.display.matcap_ssao_samples=24;s.display.render_aa='8'
    s.render.image_settings.compression=26;s.render.image_settings.color_depth='8'
    s.render.use_overwrite=False;s.render.use_placeholder=False
    s.frame_set(a);s.frame_start=a;s.frame_end=b;s.render.filepath=str(w/'p')
    print('NEW PLATES',name,a,b,flush=True)
    bpy.ops.render.render(animation=True)
print('PLATES DONE',flush=True)
