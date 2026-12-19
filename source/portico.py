"""Keep all 67 principal cast members and both rows of pennants in the same shot as the city.
The final approach and the greeting use identical objects and a common optical axis.
"""
from pathlib import Path
import sys,bpy,os,math,json,bmesh
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lamplighter import OUT,NAMES,LIMIT,WORK,QC,proof,take
from glidepath import ORIGIN,SCALE
from mathutils import Vector as V
from uhd_camera import prepare
A,B,SP=LIMIT['portico']
DEST=OUT/NAMES['portico']
def offset_action(action,delta):
    n=0
    for layer in action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for line in bag.fcurves:
                    for p in line.keyframe_points:
                        left=p.handle_left.copy();right=p.handle_right.copy()
                        p.co.x+=delta;p.handle_left=(left[0]+delta,left[1]);p.handle_right=(right[0]+delta,right[1]);n+=1
                    line.update()
    return n
def carpentry(s):
    stair=s.objects['The stairway to the upper city']
    m=stair.data;b=bmesh.new();b.from_mesh(m)
    def vertex(p):
        x,y,z=p.co
        # The two plates meeting the square are replaced by a single flush runner.
        return ((abs(abs(x)-3.6455)<.008 and abs(abs(y-112.541)-7.604)<.008 and abs(z-33.659)<.063)
           or (abs(abs(x)-10.1795)<.008 and abs(abs(y-111.463)-6.813)<.008 and abs(z-33.371)<.232))
    kill=[v for v in b.verts if vertex(v)]
    print('OLD PLATES',len(kill),flush=True)
    assert 16<=len(kill)<=80
    bmesh.ops.delete(b,geom=kill,context='VERTS')
    b.to_mesh(m);b.free();m.update()
def assemble():
    bpy.ops.wm.open_mainfile(filepath=str(OUT/NAMES['vista']),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    s.frame_set(5744)
    old={} 
    for c in list(s.collection.children):
        if c.name[:2] in ('12','13','14','88'):old[c.name[:2]]=c
    before=[o for o in old['88'].objects if not o.parent and o.matrix_world.translation.y>117 and not o.hide_render]
    print('REPLACED EXTRAS',len(before),flush=True)
    assert 61<=len(before)<=80
    for o in before:
        for q in (*o.children_recursive,o):
            q.hide_render=True;q.hide_viewport=True
    for key in ['12','13']:
        for o in old[key].objects:
            if o.type=='EMPTY':continue
            o.hide_render=True;o.hide_viewport=True
    carpentry(s)
    actions=set(bpy.data.actions)
    with bpy.data.libraries.load(str(OUT/NAMES['ensemble']),link=False) as (src,stage):
        stage.collections=[c for c in src.collections if c[:2] in ('12','13','16','17','20','21','22','23','24','25','02')]
    edits=[v for v in bpy.data.actions if v not in actions]
    moved=sum(offset_action(a,5729) for a in edits)
    assert moved>500
    root=bpy.data.objects.new('THE FORECOURT | palace coordinates',None)
    s.collection.objects.link(root)
    root.location=ORIGIN;root.scale=(SCALE,)*3
    cast=[];tiles=[];lamps=[];groups=[]
    for c in stage.collections:
        s.collection.children.link(c)
        number=c.name[:2];c.name='89 | '+c.name
        groups.append(c.name)
        for ob in list(c.objects):
            if ob.parent:continue
            if number=='16' and ob.location.y< -66:ob.hide_render=True;ob.hide_viewport=True;continue
            if number=='17' and not ob.name.startswith('Cypress and fountain'):ob.hide_render=True;ob.hide_viewport=True;continue
            if ob.type=='LIGHT':
                ob.data.energy*=SCALE*SCALE
                if ob.data.type=='AREA':ob.data.size*=SCALE
                lamps.append(ob.name)
            if number=='16':tiles.append(ob.name)
            if number in ('20','21','22','23','24','25'):cast.append(ob.name)
            ob.parent=root
    assert len(cast)==67
    print('REUNITED',len(cast),len(edits),moved,len(tiles),lamps,len(groups),flush=True)
    s.frame_start=A;s.frame_end=B
    s.name='02b | The harbour and the people'
    s.frame_set(5742);s.render.filepath='//../../../../work/premiere/portico/f'
    prepare(s,SP);s.cycles.adaptive_min_samples=5;s.cycles.adaptive_threshold=.069
    s.render.use_overwrite=False;s.render.use_persistent_data=True
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(DEST),compress=True,relative_remap=False)
    meta=dict(file=DEST.name,camera=s.camera.name,range=[A,B],objects=len(s.objects),meshes=len(bpy.data.meshes),
        materials=len(bpy.data.materials),size=[3840,2160],cast_count=len(cast),timing_offset=5729,keys_shifted=moved,source_collections=groups,lights=lamps)
    (QC/'portico_models.json').write_text(json.dumps(meta,indent=1,ensure_ascii=False),encoding='utf8')
    return s
if __name__=='__main__':
    name,*frames=sys.argv[sys.argv.index('--')+1:]
    if name=='take':take('portico')
    else:
        if name=='make':s=assemble()
        else:
            bpy.ops.wm.open_mainfile(filepath=str(DEST),load_ui=False,use_scripts=False);s=bpy.context.scene
        proof(s,'portico',frames,int(os.getenv('PROOF_W','896')))

