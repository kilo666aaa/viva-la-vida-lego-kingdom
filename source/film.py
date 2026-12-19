import sys,bpy,os,importlib,traceback,time,json
from pathlib import Path
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
import studio as st
argv=st.read_args()
name=argv[0] if argv else 'fitting'
mode,first,last=('day',1,8)
if name!='fitting':
    from sheet import chapters
    mode,first,last=chapters[name]
sc=st.init(first,last,mode=mode)
if 'cpu' in argv:
    sc.render.threads=8
    sc.cycles.device='CPU'
    sc.cycles.denoiser='OPENIMAGEDENOISE'
from studio import *
from cast import *
def fitting():
    group('Portrait')
    actors=['king','child','builder','old','queen','guard','advisor','weaver']
    for n,k in enumerate(actors):
        a=Actor(k,(n*15,0,0),-8);a.face('disquiet' if k=='old' else 'smile')
        a.pose(head=(-4,3,-5),l=(-18,12,0),r=(-64,-22,18),brow=-17 if k=='king' else 10)
        box('Plinth',(15*n,0,-.213),(12,12,.42),teal,.05)
        z=2.41 if k!='child' else 1.799
        cam(k,[(n+1,(n*15-3.8,-12.1,4.66),(n*15,0,z),39,0,(n*15,-.61,3.24))],39,.56)
if name=='fitting':fitting()
else:
    mod=importlib.import_module('ch_'+name)
    mod.build()
verse='verse' in argv
renders='lyric_renders' if verse else 'renders'
blend='lyric_shots' if verse else 'shots'
if verse:
    from letters import title
    first,last=title(name)
    sc.frame_start=first;sc.frame_end=last
if 'plain' not in argv:
    from finish import lived_in
    lived_in()
if 'cpu' in argv:sc.render.compositor_device='CPU'
sc.frame_set(first);sc.camera=st.camera_at(first)
print('@@ CREATED',name,len(sc.objects),len(bpy.data.meshes),sc.cycles.device,flush=True)
def save():
    sc.render.filepath='//../'+renders+'/'+name+'/f'
    (HOME/blend).mkdir(exist_ok=True)
    sc.frame_set(first);sc.camera=st.camera_at(first)
    for screen in bpy.data.screens:
        for ar in screen.areas:
            if ar.type=='VIEW_3D':
                ar.spaces.active.region_3d.view_perspective='CAMERA'
                ar.spaces.active.overlay.show_overlays=False
                ar.spaces.active.shading.color_type='MATERIAL'
                ar.spaces.active.clip_end=1000
    data={'chapter':name,'first':first,'last':last,'total':last-first+1,'camera_keys':[{'at':x,'name':ob.name} for x,ob in st.camera_tracks],
        'objects':len(sc.objects),'meshes':len(bpy.data.meshes),'materials':len(bpy.data.materials)}
    (HOME/blend/(name+'.json')).write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf8')
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(HOME/blend/(name+'.blend')),compress=True)
what=argv[1] if len(argv)>1 else 'test'
if what=='production' and len(argv)>4:
    sc.cycles.samples=int(argv[4])
    sc.cycles.adaptive_min_samples=3 if int(argv[4])<12 else 4
if what in ('save','all','production'):save()
if what=='save':sys.exit(0)
if 'batch' in argv:
    from cache import batch
    batch(sc)
frames=(argv[2] if len(argv)>2 else '-')
px=int(argv[3]) if len(argv)>3 else 960
samp=int(argv[4]) if len(argv)>4 else 8
sc.render.resolution_x=px;sc.render.resolution_y=round(px*9/16)
sc.cycles.samples=samp;sc.cycles.adaptive_min_samples=3 if samp<12 else 4
if what=='production':
    folder=HOME/renders/name;folder.mkdir(parents=True,exist_ok=True)
else:folder=HOME/'review'
if frames=='-':seq=range(first,last+1)
elif ':' in frames:seq=range(*map(int,frames.split(':')))
else:seq=[int(i) for i in frames.split(',')]
t0=time.time()
if what in ('production','bench') and isinstance(seq,range) and seq.step==1:
    sc.render.filepath=str(folder/('f' if what=='production' else 'bench_'))
    sc.render.use_overwrite=False if what=='production' else True
    sc.frame_start=seq.start; sc.frame_end=seq.stop-1
    def report(sc0,*_):
        print('@@',sc0.frame_current,round(time.time()-t0,2),flush=True)
    bpy.app.handlers.render_write.append(report)
    sc.frame_set(seq.start)
    bpy.ops.render.render(animation=True)
    seq=[]
for n,i in enumerate(seq):
    fn=folder/(('f' if what=='production' else ('words_' if verse else '')+name+'_')+str(i).zfill(5)+'.png')
    if what=='production' and fn.exists() and fn.stat().st_size>2400:continue
    t1=time.time()
    sc.frame_set(i);sc.camera=st.camera_at(i)
    sc.render.filepath=str(fn)
    bpy.ops.render.render(write_still=True)
    print('@@ DONE',name,i,n+1,len(seq),round(time.time()-t1,3),round(time.time()-t0,2),flush=True)

