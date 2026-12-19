"""Offline headwear collision check. Read the actual saved scene, test evaluated vertices
in the rigid head space, and compare the same meshes to the first camera test.
No geometry is changed while this inspection runs.
"""
import bpy,sys,math,json,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gate_show import model,ROOT,QC
BASE=ROOT/'work/gate/before_fit'
def fingerprint(p):
    with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def inspect(key,original):
    f=dict(incantation=58,keystone=282,gallop=344)[key]
    path=model(key)
    if original:path=BASE/path.name
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    sc=bpy.context.scene
    sc.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
    band=next(o for o in sc.objects if o.name.startswith('Silk headband'))
    head=band.parent.parent
    band_o=band.evaluated_get(dg)
    hinv=head.evaluated_get(dg).matrix_world.inverted()
    def verts(o):
        q=o.evaluated_get(dg)
        m=hinv@q.matrix_world
        return [m@v.co for v in q.data.vertices]
    ring=verts(band)
    z0,z1=min(v.z for v in ring),max(v.z for v in ring)
    radius=max(math.hypot(v.x,v.y) for v in ring)
    hair=[o for o in head.children_recursive if o.type=='MESH' and o.name.startswith(('Tress','Quiff','Curl','Cowlick','Hair | nape','Hair • molded','Molded ridge'))]
    assert len(hair)==20
    points=[v for o in hair for v in verts(o)]
    high=max(v.z for v in points)
    top=max(math.hypot(v.x,v.y)for v in points if v.z>.69)
    affected=[(o.name,v.z,math.hypot(v.x,v.y)) for o in hair for v in verts(o) if z0<=v.z<=z1 and math.hypot(v.x,v.y)>=radius-.004]
    clearance=radius-top
    result={'frame':f,'name':path.name,'sha256':fingerprint(path),'headband_radius':round(radius,6),
        'height_range':[round(z0,5),round(z1,5)],'objects':len(hair),'vertices':len(points),
        'max_hair_z':round(high,6),'max_hair_radius_above_069':round(top,6),
        'radial_clearance_above_069':round(clearance,6),'piercing_vertices':len(affected),
        'touched_objects':sorted({name for name,*_ in affected})}
    print('FIT',key,'ORIGINAL' if original else 'CURRENT',result,flush=True)
    assert abs(radius-1.101)<.002
    if not original:
        assert clearance>.08 and high<.89 and len(affected)==0
    return result
if __name__=='__main__':
    log={}
    for key in ('incantation','keystone','gallop'):
        before=inspect(key,True);after=inspect(key,False)
        assert before['sha256']!=after['sha256'] and before['vertices']==after['vertices']
        assert before['max_hair_radius_above_069']>after['max_hair_radius_above_069']
        log[key]={'first_fit':before,'fitted':after}
    (QC/'白袍法师帽带与发束.json').write_text(json.dumps(log,indent=1,ensure_ascii=False),'utf8')
    print('CLEARANCE VERIFIED',flush=True)
