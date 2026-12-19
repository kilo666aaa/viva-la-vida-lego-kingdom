"""Rephotograph the archived kingdom at the same native resolution as the new scan."""
import sys,bpy,math
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'source'))
from uhd_camera import prepare
W=R/'work'/'atelier'
full=sys.argv[-1]=='full'
D= W/('draft' if full else 'draft_test')
D.mkdir(exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(R/'shots'/'03_reign.blend'),load_ui=False,use_scripts=False)
s=bpy.context.scene
prepare(s,9 if full else 3)
s.cycles.max_bounces=4;s.cycles.glossy_bounces=2;s.cycles.adaptive_threshold=.085
s.render.use_motion_blur=False;s.render.use_sequencer=False;s.render.use_compositing=False
s.render.filepath=str(D/'d')
s.render.use_overwrite=not full
if not full:
    s.render.resolution_x=624;s.render.resolution_y=352
    for i in [339,360,376,387,399,407,418,452,480,505]:
        s.frame_set(i);s.render.filepath=str(D/f'd{i:04d}.png');bpy.ops.render.render(write_still=True)
else:
    s.frame_start=357;s.frame_end=418
    s.frame_set(s.frame_start)
    bpy.ops.render.render(animation=True)
print('HISTORY DONE')
