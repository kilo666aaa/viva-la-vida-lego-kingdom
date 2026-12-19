"""World-space measurements of foot plant, latch distance, occlusion and takeoff.""" 
import bpy,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gate_show import *
def examine(which):
    bpy.ops.wm.open_mainfile(filepath=str(model(which)),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    parts=['Boot','Boot welt','Leg','Boot toe','Steel toe','The toe catches the gate']
    toes=[o for o in s.objects if any(o.name.split('.')[0]==n for n in parts) and o.type=='MESH']
    def bound(o,t):
        vals=[(o.matrix_world@V(v))[t] for v in o.bound_box]
        return min(vals),max(vals)
    data=[]
    for f in range(s.frame_start,s.frame_end+1):
        s.frame_set(f)
        row={'frame':f}
        for q,d in [('left',-1),('right',1)]:
            items=[]
            for o in toes:
                p=o.parent
                while p and ' | Hip' not in p.name:p=p.parent
                if p is not None and d*p.location.x>0:items.append(o)
            z=min((min((o.matrix_world@v.co).z for v in o.data.vertices) for o in items))
            x=max(max((o.matrix_world@v.co).x for v in o.data.vertices) for o in items)
            row[q]=[round(z,4),round(x,4)]
        row['heel_min']=min(row[k][0] for k in ['left','right'])
        row['toe_max']=max(row[k][1] for k in ['left','right'])
        if 389<=f<=429:
            ob=[o for o in s.objects if o.type=='MESH' and o.name.startswith(('P | solid','D | solid'))]
            row['lock_face']=round(min(bound(o,0)[0] for o in ob),4)
        data.append(row)
    (D/(which+'_footing.json')).write_text(json.dumps(data,indent=1))
    print(which,'LOW',min(v['heel_min'] for v in data),'HIGH',max(v['toe_max'] for v in data),flush=True)
for k in st.read_args():examine(k)

