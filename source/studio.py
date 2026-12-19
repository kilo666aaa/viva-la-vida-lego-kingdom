"""THE LAST GOLD BRICK | a small stop-motion soundstage for Blender 5.3."""
import bpy, bmesh, os, math, sys, random, json
from math import sin,cos,radians as R,pi,sqrt,exp,floor,atan2
from mathutils import Vector, Euler, Matrix
from pathlib import Path
from functools import lru_cache
HOME=Path(__file__).resolve().parents[1]
TAU=2*pi
V=Vector
FPS=24
T=lambda b: .151+60/138*b
F=lambda b: round(T(b)*FPS)+1
def sat(t):return min(1.,max(0.,t))
def smooth(x):
    x=sat(x);return x*x*(3-2*x)
def mix(a,b,k):return a+(b-a)*k
def lerp(a,b,k):return tuple(mix(x,y,k) for x,y in zip(a,b))
def path(t,*pts, linear=False):
    if t<=pts[0][0]:return pts[0][1]
    for (s,a),(e,b) in zip(pts,pts[1:]):
        if t<=e:
            u=(t-s)/(e-s)
            return (lerp if isinstance(a,(tuple,list,Vector)) else mix)(a,b,u if linear else smooth(u))
    return pts[-1][1]
def ease(t,a=0,b=1):return smooth((t-a)/(b-a))
def srgb(h):
    h=h.strip('#')
    def linear(c):return c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
    return tuple(linear(int(h[i:i+2],16)/255) for i in (0,2,4))+(1,)
def namekey(x): return round(x,5)
def init(start=1,end=168,preset='production',mode='day'):
    global sc,coll,style,duration,frac
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene;sc.name='The Last Gold Brick'
    sc.frame_start=start;sc.frame_end=end;sc.frame_set(start);duration=end-start+1
    sc.render.fps=24;sc.render.fps_base=1;sc.render.engine='CYCLES'
    sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100
    sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB';sc.render.image_settings.compression=15
    sc.render.use_file_extension=True;sc.render.film_transparent=False;sc.render.use_persistent_data=True
    sc.render.use_motion_blur=False;sc.render.dither_intensity=1
    sc.render.threads_mode='FIXED';sc.render.threads=12
    sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=3;sc.cycles.transmission_bounces=2
    sc.cycles.transparent_max_bounces=2;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False
    sc.cycles.sample_clamp_indirect=3.5;sc.cycles.blur_glossy=.65;sc.cycles.use_denoising=True
    sc.cycles.use_adaptive_sampling=True
    sc.cycles.use_animated_seed=False;sc.cycles.use_light_tree=True
    sc.cycles.samples=24;sc.cycles.adaptive_threshold=.065;sc.cycles.adaptive_min_samples=5
    sc.view_settings.view_transform='AgX'
    sc.view_settings.look='AgX - Medium High Contrast'
    sc.view_settings.exposure=0
    sc.cycles.device='GPU'
    p=bpy.context.preferences.addons['cycles'].preferences
    try:
        p.compute_device_type='OPTIX';p.refresh_devices()
        for d in p.devices:d.use=d.type=='OPTIX'
        if not any(d.use for d in p.devices):raise Exception('No GPU')
        sc.cycles.denoiser='OPTIX'
    except Exception:sc.cycles.device='CPU';sc.cycles.denoiser='OPENIMAGEDENOISE'
    sc.render.filepath='//../renders/'
    coll=sc.collection;style=mode
    mat.cache_clear();geometry.clear();links.clear();timeline.clear();camera_tracks.clear()
    random.seed(2088)
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
    palette()
    setup_light(mode)
    return sc
def group(name):
    global coll
    if name not in bpy.data.collections:
        coll=bpy.data.collections.new(name);sc.collection.children.link(coll)
    else:coll=bpy.data.collections[name]
    return coll
@lru_cache(None)
def mat(name,h,metal=0,rough=.32,glow=0):
    m=bpy.data.materials.new(name);m.use_nodes=True
    nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
    co=srgb(h);m.diffuse_color=co
    bs.inputs['Base Color'].default_value=co
    bs.inputs['Metallic'].default_value=metal;bs.inputs['Roughness'].default_value=rough
    bs.inputs['IOR'].default_value=1.49
    if glow:
        bs.inputs['Emission Color'].default_value=co;bs.inputs['Emission Strength'].default_value=glow
    return m
def palette():
    global gold,bright,bronze,red,coral,wine,berry,teal,sky,navy,ink,pearl,cream,white,black,stone,slate,iron,leather,oak,sea,gem,glow,leaf,mint,green,coal,skin,azure,sun
    gold=mat('Gilt | rich','F6A826',.63,.245)
    bright=mat('Gilt | edges','FFD461',.58,.23)
    bronze=mat('Gilt | patina','A05A25',.54,.32)
    red=mat('Scarlet enamel','B31324',.06,.28)
    coral=mat('Vermilion','F3341F',.05,.285)
    wine=mat('Carmine velvet','670F29',.01,.4)
    berry=mat('Berry','950D3D',.03,.34)
    teal=mat('Kingfisher','007F89',.035,.3)
    sky=mat('Glacier','56BCD3',.08,.26)
    navy=mat('Indigo','102550',.06,.32)
    ink=mat('Midnight','0D1730',.07,.36)
    azure=mat('Lapis','144885',.09,.29)
    pearl=mat('Champagne','FFE0A9',.02,.3)
    cream=mat('Porcelain','FFF0D5',0,.295)
    white=mat('Porcelain | white','FFF9F1',0,.28)
    black=mat('Graphite ink','150E19',0,.43)
    stone=mat('Castle stone','6D8291',.08,.34)
    slate=mat('Slate','314358',.07,.34)
    iron=mat('Pewter','8CAABB',.58,.25)
    leather=mat('Leather','663123',.04,.37)
    oak=mat('Chestnut','A15128',.04,.36)
    sea=mat('Lagoon','067B90',.19,.205)
    gem=mat('Ruby','DE0A24',.47,.16,.105)
    glow=mat('Candle','FFAE38',.01,.28,4.8)
    leaf=mat('Cypress','19634F',.02,.35)
    mint=mat('Sea mist','73C6A4',0,.33)
    green=mat('Juniper','399357',0,.33)
    coal=mat('Soot','241D28',.01,.33)
    skin=mat('Marigold','FFB62C',0,.35)
    sun=mat('Sunflower','FFD128',0,.31)
geometry={};links={};timeline=[];camera_tracks=[]
def meshdata(sig,verts,faces,bv=0,seg=3,smooth_faces=False):
    if sig in geometry:return geometry[sig]
    me=bpy.data.meshes.new(sig[0]);me.from_pydata(verts,[],faces);me.update()
    bm=bmesh.new();bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    if bv>0:
        edges=[e for e in bm.edges if e.calc_face_angle(0)>.46]
        if edges:bmesh.ops.bevel(bm,geom=edges,offset=bv,segments=seg,affect='EDGES',clamp_overlap=True,profile=.5)
    bm.normal_update()
    if smooth_faces:
        for f in bm.faces:f.smooth=True
        for e in bm.edges:e.smooth=e.calc_face_angle(0)<.84
    bm.to_mesh(me);bm.free();me.update()
    if bv and not smooth_faces and seg>=3:
        # Face-weighted bevel normals preserve flat toy panels at macro scale.
        acc=[Vector((0,0,0)) for i in me.vertices]
        for face in me.polygons:
            n=face.normal*(max(.00001,face.area)**.68)
            for i in face.vertices:acc[i]+=n
            face.use_smooth=True
        me.normals_split_custom_set_from_vertices([n.normalized() for n in acc])
    me.materials.append(None);geometry[sig]=me
    return me
def obj(name,me,loc,m=None,parent=None,rot=None):
    if m is not None:
        k=(me.name,m.name)
        if k not in links:
            linked=me if not me.materials[0] else me.copy()
            linked.materials[0]=m;links[k]=linked
        me=links[k]
    ob=bpy.data.objects.new(name,me);coll.objects.link(ob)
    if parent is not None:ob.parent=parent
    ob.location=loc
    if rot is not None:ob.rotation_euler=tuple(R(a) for a in rot)

    return ob
def root(name,loc=(0,0,0),parent=None,rot=None):
    ob=obj(name,None,loc,None,parent,rot);ob.empty_display_type='PLAIN_AXES';ob.empty_display_size=.18
    return ob
CUBE=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def box(name,loc,size,m,bevel=.038,parent=None,rot=None,seg=3):
    d=tuple(map(namekey,size));b=min(bevel,min(d)*.45)
    sig=('Tile',d,namekey(b),seg)
    me=geometry.get(sig)
    if me is None:
        v=[tuple((1 if i&(1<<a) else -1)*d[a]/2 for a in range(3)) for i in range(8)]
        me=meshdata(sig,v,CUBE,b,seg)
    return obj(name,me,loc,m,parent,rot)
def lathe(name,loc,rings,m,parent=None,n=32,rot=None,smooth_faces=True,angle0=0):
    rings=tuple((namekey(r),namekey(z)) for r,z in rings)
    sig=('Turned',rings,n,smooth_faces,angle0)
    me=geometry.get(sig)
    if me is None:
        v=[(r*cos(TAU*j/n+angle0),r*sin(TAU*j/n+angle0),z) for r,z in rings for j in range(n)]
        f=[list(range(n-1,-1,-1)),list(range(len(v)-n,len(v)))]
        for i in range(0,len(v)-n,n):
            for j in range(n):
                a=i+j;c=i+(j+1)%n;f.append((a,c,c+n,a+n))
        me=meshdata(sig,v,f,smooth_faces=smooth_faces)
    return obj(name,me,loc,m,parent,rot)
def cyl(name,loc,r,h,m,parent=None,rot=None,n=32,b=.015):
    b=min(b,r*.32,h*.36);z=h/2
    return lathe(name,loc,[(r-b,-z),(r-.293*b,-z+.293*b),(r,-z+b),(r,z-b),(r-.293*b,z-.293*b),(r-b,z)],m,parent,n,rot)
def stud(name,loc,radius,height,m,parent=None,rot=None,n=20):
    return cyl(name,loc,radius,height,m,parent,rot,n,min(radius*.105,height*.125))
def orb(name,loc,r,m,parent=None,scale=None,n=24):
    o=lathe(name,loc,[(r*cos(k*pi/16),r*sin(k*pi/16)) for k in range(-7,8)],m,parent,n)
    if scale:o.scale=scale
    return o
def prism(name,loc,pts,depth,m,parent=None,b=.018,rot=None,seg=3):
    # xz silhouette, extruded in depth
    pts=tuple((namekey(a),namekey(c)) for a,c in pts)
    s=('Facet',pts,namekey(depth),b,seg);me=geometry.get(s)
    if me is None:
        n=len(pts);v=[(x,y,z) for y in (-depth/2,depth/2) for x,z in pts]
        f=[list(range(n)),list(range(2*n-1,n-1,-1))]+[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)]
        me=meshdata(s,v,f,b,seg)
    return obj(name,me,loc,m,parent,rot)
def wedge(name,loc,sizes,m,parent=None,b=.022,rot=None):
    x,y,u,v,z=[t*.5 for t in sizes]
    sig=('Slope',tuple(sizes),b);me=geometry.get(sig)
    if me is None:
        pts=[(a*dx,h*dy,w) for dx,dy,w in [(x,y,-z),(u,v,z)] for h in (-1,1) for a in (-1,1)]
        me=meshdata(sig,pts,CUBE,b,3)
    return obj(name,me,loc,m,parent,rot)
def line(name,a,b,r,m,p=None,n=16):
    d=V(b)-V(a)
    o=cyl(name,(V(a)+V(b))*.5,r,d.length,m,p,n=n,b=min(.012,r*.3))
    o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    return o
def brick(name,loc,size,m,p=None,nx=2,ny=1,b=.028,seg=3):
    x,y,z=size;u=min((x+.01)/nx,(y+.01)/ny);r=u*.291;h=u*.17
    ob=box(name,loc,size,m,b,p,seg=seg)
    for j in range(ny):
        for i in range(nx):
            stud('Stud',((i-(nx-1)/2)*u,(j-(ny-1)/2)*u,z/2+h*.48),r,h,m,ob)
    return ob
def star(name,loc,r,m,p,n=4,thin=.54,depth=.034,rot=None):
    pts=[(r*(thin if i%2 else 1)*sin(pi*i/n),r*(thin if i%2 else 1)*cos(pi*i/n)) for i in range(n*2)]
    return prism(name,loc,pts,depth,m,p,min(.012,r*.05),rot)
def key(o,what,v,f):
    setattr(o,what,v);o.keyframe_insert(data_path=what,frame=f)
def at(o,f,loc=None,rot=None,size=None):
    if loc is not None:key(o,'location',loc,f)
    if rot is not None:key(o,'rotation_euler',tuple(map(R,rot)),f)
    if size is not None:key(o,'scale',(size,)*3 if isinstance(size,(float,int)) else size,f)
    return o
def steps(o,poses):
    for pose in poses:at(o,*pose)
    return o
def rising(o,s,e,depth=8,overshoot=.09):
    x,y,z=o.location;d=e-s
    for t,q in [(0,0),(.26,.19),(.67,.88),(.81,1+overshoot),(.9,.985),(1.,1)]:
        at(o,s+d*t,(x,y,z-depth*(1-q)))
    return o
def hide_bef(o,f):
    val=tuple(o.scale)
    at(o,f-1,size=.0001);at(o,f,size=val)
def hide_aft(o,f):
    val=tuple(o.scale)
    at(o,f-1,size=val);at(o,f,size=.0001)
def light(name,loc,look,power,col,size=1,shape='DISK',sizey=None):
    t=bpy.data.lights.new(name,type='AREA');t.energy=power;t.color=srgb(col)[:3]
    t.shape=shape;t.size=size
    if sizey:t.size_y=sizey
    o=obj(name,t,loc);o.rotation_euler=(V(look)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def sunlight(name,loc,strength,col,angle=13):
    t=bpy.data.lights.new(name,'SUN');t.energy=strength;t.color=srgb(col)[:3];t.angle=R(angle)
    o=obj(name,t,loc);o.rotation_euler=(-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def setup_light(mode):
    group('00 | Light stage')
    w=sc.world=bpy.data.worlds.new('Enamel skies');w.use_nodes=True
    tree=w.node_tree;n=tree.nodes;l=tree.links
    bg=n.get('Background')
    # Same environment visible in all directions. Lighting and display are independent.
    presets={
        'day':('6BBAFF','FFE9B0','40AEE3','1952A5','FFF0D3',2.15,.72),
        'sunset':('89ABF4','FFD495','E58480','324FA0','FFD09B',2.55,.73),
        'night':('667FD9','D49A9B','3752A1','080E37','92C0FF',.85,.58),
        'storm':('758BB0','BEC4CF','535981','131836','CBDFFF',1.1,.6),
        'dawn':('9DAFFF','FFE2B4','FF9986','4D81BA','FFE0AF',2.5,.72),
        'interior':('88B8FD','FFE7AB','5988BC','243D7A','FFEAC2',.5,.42),
        'gold':('82A1DA','FFE8A1','EB8356','524589','FFD79C',2.1,.67)}
    ambiance,horizon,mid,top,keycol,ratio,powr=presets[mode]
    coord=n.new('ShaderNodeTexCoord');sep=n.new('ShaderNodeSeparateXYZ');ramp=n.new('ShaderNodeValToRGB')
    l.new(coord.outputs['Normal'],sep.inputs[0])
    rng=n.new('ShaderNodeMapRange');rng.inputs[1].default_value=-.54;rng.inputs[2].default_value=.08
    l.new(sep.outputs['Z'],rng.inputs[0]);l.new(rng.outputs[0],ramp.inputs[0])
    cr=ramp.color_ramp;cr.elements[0].color=srgb(top);cr.elements[1].color=srgb(horizon)
    cr.elements.new(.65).color=srgb(mid);cr.interpolation='EASE'
    mixc=n.new('ShaderNodeMixRGB');l.new(n.new('ShaderNodeLightPath').outputs['Is Camera Ray'],mixc.inputs[0])
    mixc.inputs[1].default_value=srgb(ambiance)
    mult=n.new('ShaderNodeVectorMath');mult.operation='SCALE';mult.inputs[3].default_value=(1.55 if mode not in ('storm','night') else .9)/powr
    l.new(ramp.outputs[0],mult.inputs[0]);l.new(mult.outputs[0],mixc.inputs[2]);l.new(mixc.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=powr
    sunlight('Honey light',(-8,-6,11),ratio,keycol)
    sunlight('Cloud edge',(10,14,8),ratio*1.6,'FFCA7F' if mode not in ('storm','night') else 'B2CBFF',10)
    light('Portrait | softbox',(-5,-6,9),(0,0,2),730 if mode!='night' else 305,'FFE2B9',5.3,'RECTANGLE',4)
    light('Portrait | blue bounce',(5.8,-4,5),(0,0,2.2),385 if mode!='night' else 220,'AAD7FF',3,'RECTANGLE',5)
    light('Portrait | ribbon',(2.2,4,7),(0,0,2.5),1150 if mode!='night' else 730,'FFD193' if mode!='storm' else 'C8E3FF',3.8,'RECTANGLE',1.8)
def cam(name,keys,lens=52,ap=.52,blades=9):
    data=bpy.data.cameras.new(name);o=obj(name,data,(0,0,0))
    data.clip_start=.035;data.clip_end=550;data.lens=lens;data.sensor_width=36
    data.dof.use_dof=bool(ap);data.dof.aperture_fstop=max(ap,.1)
    data.dof.aperture_blades=blades;data.display_size=.38
    if not sc.camera:sc.camera=o
    marker=sc.timeline_markers.new(name,frame=keys[0][0]);marker.camera=o
    prev=None
    for row in keys:
        f,xyz,tgt,*etc=row
        fl=etc[0] if len(etc)>0 else lens
        roll=etc[1] if len(etc)>1 else 0
        focus=etc[2] if len(etc)>2 else tgt
        ft=etc[3] if len(etc)>3 else ap
        xyz=V(xyz);d=V(tgt)-xyz
        q=d.to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(R(roll),3,'Z')
        rot=q.to_euler('XYZ',prev) if prev is not None else q.to_euler('XYZ');prev=rot.copy()
        key(o,'location',xyz,f);key(o,'rotation_euler',rot,f)
        key(data,'lens',fl,f);key(data.dof,'focus_distance',max(.05,(V(focus)-xyz).dot(d.normalized()) if not isinstance(focus,(int,float)) else focus),f)
        if ft:key(data.dof,'aperture_fstop',ft,f)
    camera_tracks.append((keys[0][0],o))
    return o
def camera_at(frame):
    return [o for f,o in sorted(camera_tracks,key=lambda v:v[0]) if f<=frame][-1]
def read_args():
    return sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []

