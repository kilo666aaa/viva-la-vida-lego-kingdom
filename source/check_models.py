"""Reopen the actual saved models in a fresh background Blender, never render over the reels."""
from pathlib import Path
import bpy,sys,json,gc,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from book import ROOT,CHECK,reels
CHECK.mkdir(exist_ok=True,parents=True)
out=[]
for verse in [False,True]:
    for k in reels(verse):
        p=k['path'];a=k['a'];b=k['b']
        t=time.perf_counter()
        bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
        s=bpy.context.scene
        assert (s.frame_start,s.frame_end,s.render.fps,s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage)==(a,b,24,1920,1080,100),p
        assert s.camera and len(s.objects)>0 and len(bpy.data.actions)>0,p
        assert len(s.objects)==k['meta']['objects'],(p,len(s.objects),k['meta']['objects'])
        files=list(bpy.utils.blend_paths(absolute=True,packed=False))
        need=[x for x in files if x and not Path(x).exists()]
        # The render destination is an output, not a missing asset.
        need=[x for x in need if Path(x)!=Path(bpy.path.abspath(s.render.filepath))]
        sampleframes=sorted(set([a,(a+b)//2,b]+[c['at'] for c in k['meta']['camera_keys'] if a<=c['at']<=b]))
        cameras=[]
        for f in sampleframes:
            s.frame_set(f)
            assert s.camera and s.camera.type=='CAMERA',(p,f)
            cameras.append([f,s.camera.name])
        cur={'source':str(p.relative_to(ROOT).as_posix()),'first':a,'last':b,'objects':len(s.objects),'materials':len(bpy.data.materials),'actions':len(bpy.data.actions),'samples':s.cycles.samples,'positions':cameras,'external_references':files,'missing':need}
        print('MODEL',cur['source'],cur['objects'],len(bpy.data.actions),len(files),len(need),round(time.perf_counter()-t,2),flush=True)
        out.append(cur)
        (CHECK/'三维工程复开.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
        gc.collect()
assert len(out)==44
print('CHECKED',len(out),'MISSING',sum(len(k['missing']) for k in out),flush=True)

