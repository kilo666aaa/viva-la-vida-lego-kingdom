"""One 449-frame final move, copied to an independent file with timing bookmarks."""
import sys
import bpy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from book import OUT,ROOT
scene=bpy.context.scene
assert Path(bpy.data.filepath).name=='19_return.blend'
assert (scene.frame_start,scene.frame_end)==(5347,5555)
scene.name='万家灯火  |  尾奏长镜头'
scene.frame_start=5347;scene.frame_end=5795;scene.use_preview_range=False
scene['段落']='原剪辑 19_return 与 19_coda 共用一条摄影机轨迹。该副本把完整 449 帧放在同一个播放区间。'
scene['时间码']='从 00:03:42:18 到 00:04:01:10，24 fps'
for f,n in [(5398,'小鸟与女孩'),(5450,'领航员的敬礼'),(5518,'越过甲板'),(5556,'帆船全景'),(5620,'港湾'),(5744,'双龙与天灯')]:
    scene.timeline_markers.new(n,frame=f)
scene.cycles.samples=30
scene.render.filepath='//另存输出/尾奏/f'
scene.render.use_overwrite=False
scene.frame_set(5556)
scene.render.fps=24
for screen in bpy.data.screens:
    for a in screen.areas:
        if a.type=='VIEW_3D':
            sp=a.spaces.active
            sp.clip_end=2400;sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
            sp.region_3d.view_perspective='CAMERA'
bpy.context.preferences.filepaths.save_version=0
dst=OUT/'04-万家灯火-尾奏长镜头.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(dst),compress=True,relative_remap=False)
print('WROTE',dst,len(scene.objects),scene.frame_start,scene.frame_end,scene.camera.name)

