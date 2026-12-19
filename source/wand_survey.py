import bpy,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import studio as st
s=st.init(1,1,mode='interior')
from gate_forge import *
from gate_stage import world,nave
tree=bpy.data.node_groups.new('Optics','CompositorNodeTree')
for cls in ['CompositorNodeGlare','CompositorNodeBlur','ShaderNodeMix','CompositorNodeRLayers']:
    try:
        n=tree.nodes.new(cls)
        if cls.endswith('Glare'):print('GLARES',[(x.name,str(getattr(x,'default_value',''))) for x in n.inputs],list(n.bl_rna.properties.keys()))
        print('FXNODE',cls,[(x.name,str(getattr(x,'default_value',''))[:22]) for x in n.inputs],[(x.name) for x in n.outputs],flush=True)
    except Exception as ex: print('FXERR',ex)
print('DEVICE',s.cycles.device)
world(s)
group('01 | Hero')
a=Actor('youth')
regalia(a);staff(a)
voiceprint(a,1,1,[(1,.203,.017,.102,-.008,0.)])
a.pose(None,(-1.48,.14,0),-15,(1,2,5),(-5,2,12),(-32,18,-23),(-59,-33,14),(-13,-21),(0,-14),brow=7,swing=14)
s.frame_set(1)
bpy.context.view_layer.update()
for o in (a.base,a.torso,a.head,a.arms[1],a.fore[1],a.hands[1],a.hands[-1],a.staff,a.source,a.legs[1]):
 print('PIVOT',o.name,list(o.matrix_world.translation), tuple(degrees(k) for k in o.rotation_euler),o.animation_data is None,flush=True)
print('MODEL',len(s.objects),flush=True)