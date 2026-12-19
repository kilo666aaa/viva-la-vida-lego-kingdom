"""Read-only facial animation check against the actual screen rig, no rendered reference needed."""
from pathlib import Path
import bpy,sys,json,hashlib,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gate_show import model,ROOT,SHOTS,QC,D,world_to_camera_view,V
def digest(p):
    with p.open('rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
def sample(key,path,visemes):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    sc=bpy.context.scene
    a,b,*_=SHOTS[key];items=[]
    mesh=next(o for o in sc.objects if o.type=='MESH' and o.name.split('.')[0]=='Printed smile')
    assert len(mesh.data.vertices)==66 and mesh.data.shape_keys
    for f in range(a,b+1):
        sc.frame_set(f)
        obj=mesh.evaluated_get(bpy.context.evaluated_depsgraph_get())
        vb,vt=[obj.data.vertices[i].co for i in [32,33]]
        # Ink thickness at the central pair is 0.035 plus a closed gap of 0.006.
        opened=(vt.z-vb.z-.041)/.173
        target=visemes.get(str(f),[0,.53])[0]
        pt=obj.matrix_world@((vt+vb)*.5)
        proj=world_to_camera_view(sc,sc.camera,pt)
        front=(obj.matrix_world.to_3x3()@V((0,-1,0))).normalized()
        angle=front.dot((sc.camera.matrix_world.translation-pt).normalized())
        on=angle>.4 and 0<proj.x<1 and 0<proj.y<1
        items.append([f,round(target,6),round(opened,6),round(abs(target-opened),6),
                      bool(on),round(proj.x,6),round(1-proj.y,6),round(angle,6)])
    return dict(scene=path.name,sha256=digest(path),start=a,end=b,frames=items,shapes=len(mesh.data.shape_keys.key_blocks)-1)
def run():
    testing='--rehearsal' in sys.argv
    visemes=json.loads((D/'mouth.json').read_text('utf8'))
    takes=[]
    for key in ['incantation','keystone']:
        p=model(key)
        if testing:p=D/'casting'/'rehearsals'/p.name
        t=sample(key,p,visemes)
        takes.append(t)
    sequence=[x for t in takes for x in t['frames']]
    # The last three frames include a deliberately drawn inhale before his sprint.
    audible=[x for x in sequence if str(x[0]) in visemes and x[0]<318]
    tr=[x for x in audible if x[4]]
    worst=max(audible,key=lambda x:x[3])
    error=max(x[3] for x in tr)
    print('IN SHOT',len(tr),'KEYED POSES',len(audible),'WORST',worst,'SCREEN',error,flush=True)
    data=dict(columns=['frame','target','mesh','difference','facing_camera','x','y','facing_dot'],
              scenes=takes,max_on_camera_error=error,max_error=worst[3],visible=len(tr),spoken=len(audible),
              visemes_sha256=digest(D/'mouth.json'),voice_sha256=digest(D/'spoken.wav'))
    dest=(D/'casting'/'rehearsals' if testing else QC)/'对白与三维面部动作.json'
    dest.write_text(json.dumps(data,indent=1,ensure_ascii=False),encoding='utf8')
    assert [q[0] for q in sequence]==list(range(1,322))
    assert len(tr)>93 and worst[3]<.0002
    print('PERFORMANCE VERIFIED',dest,flush=True)
if __name__=='__main__':run()

