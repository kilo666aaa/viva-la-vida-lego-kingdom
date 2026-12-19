"""Build and measure each original Blender set, then rehearse the final choreography on the CPU."""
from pathlib import Path
import sys,os,json,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bpy
from gate_show import design,st,model,SHOTS,D
from gate_rush import shoot
for scene in st.read_args():
    if scene=='kingdom_pov':continue
    design(scene)
    print('REBUILT',scene,flush=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
print('CAMERA PACK READY',flush=True)
for scene in st.read_args():shoot(scene)

