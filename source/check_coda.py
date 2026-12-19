"""Reopen the long take in a fresh Blender and render proof frames on either side of the packaging boundary."""
import bpy,sys,json,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from book import ROOT,CHECK
sc=bpy.context.scene
assert (sc.frame_start,sc.frame_end,sc.render.fps)==(5347,5795,24)
assert not [p for p in bpy.utils.blend_paths(absolute=True,packed=False) if p and not Path(p).exists() and Path(p)!=Path(bpy.path.abspath(sc.render.filepath))]
print('REOPENED',sc.name,len(sc.objects),len(bpy.data.actions),flush=True)
devices=bpy.context.preferences.addons['cycles'].preferences
try:
    devices.compute_device_type='OPTIX'
    devices.refresh_devices()
    for d in devices.devices:d.use=d.type=='OPTIX'
    assert any(d.use for d in devices.devices)
    sc.cycles.device='GPU';sc.cycles.denoiser='OPTIX'
except Exception:
    sc.cycles.device='CPU';sc.cycles.denoiser='OPENIMAGEDENOISE'
data={'file':Path(bpy.data.filepath).name,'range':[sc.frame_start,sc.frame_end],'camera':sc.camera.name,'frames':[],'objects':len(sc.objects),'actions':len(bpy.data.actions)}
for f in range(sc.frame_start,sc.frame_end+1):
    sc.frame_set(f)
    assert sc.camera.name==data['camera']
    data['frames'].append([f,*[round(float(t),7) for t in sc.camera.matrix_world.translation],round(float(sc.camera.data.lens),7)])
(CHECK/'尾奏摄影机.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
folder=ROOT/'work'/'editor_check'
for f in [5398,5555,5556,5744]:
    sc.frame_set(f);sc.cycles.samples=29 if f<5556 else 30
    sc.render.filepath=str(folder/f'coda_{f:04d}.png')
    bpy.ops.render.render(write_still=True)
    print('CODA',f,sc.camera.name,flush=True)

