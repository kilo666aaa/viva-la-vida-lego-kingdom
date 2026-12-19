"""Seven meshes become an eye. Original messenger, original materials, new macro photography."""
import sys,bpy,math,random,os
from pathlib import Path
from mathutils import Matrix,Vector,Quaternion
from math import sin,cos,pi,radians as rad
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'source'))
from uhd_camera import prepare
W=R/'work'/'atelier';DOC=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场'
DOC.mkdir(parents=True,exist_ok=True)
full=sys.argv[-1]=='full'
folder=W/('iris' if full else 'iris_test')
folder.mkdir(exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(R/'shots'/'10_guild.blend'),load_ui=False,use_scripts=False)
s=bpy.context.scene;s.frame_set(2665)
root=s.objects['The paper messenger']
props=[x for x in root.children_recursive if x.type=='MESH']
head=s.objects['Hinge | wagtail']
origin=head.matrix_world.inverted()
pins=[(origin@s.objects[k].matrix_world).translation.copy() for k in ['Parchment','Parchment.001']]
base={o.name:(origin@o.matrix_world).copy() for o in props}
eyes=['Inky rim','Honey edge','Amber iris','Obsidian','Lower glint','Window','Reflected star']
assert len(props)==36 and all(x in base for x in eyes)
for o in props:
    o.parent=None;o.animation_data_clear();o.constraints.clear();o.matrix_world=base[o.name]
bpy.data.batch_remove(ids=[o for o in list(s.objects) if o not in props])
bpy.data.orphans_purge(do_recursive=True)
s.animation_data_clear();s.timeline_markers.clear()
s.name='An eye in seven pieces';s.frame_start=1;s.frame_end=144;s.render.fps=24;s.render.fps_base=1
s.render.use_motion_blur=False;s.render.use_sequencer=False;s.render.use_compositing=False
s.render.film_transparent=False
s.world=bpy.data.worlds.new('Midnight enamel');s.world.use_nodes=True
bg=s.world.node_tree.nodes.get('Background')
bg.inputs[0].default_value=(.085,.139,.202,1);bg.inputs[1].default_value=.42
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.12
s.view_settings.gamma=1
def group(name):
    g=bpy.data.collections.new(name);s.collection.children.link(g);return g
model,glass,rig,aura=map(group,['01   /   Bird • original meshes','02   /   Near eye • 7 layers','03   /   Camera & flags','04   /   Brass orrery'])
for o in props:
    for g in list(o.users_collection):g.objects.unlink(o)
    (glass if o.name in eyes else model).objects.link(o)
for c in list(bpy.data.collections):
    if c not in (model,glass,rig,aura) and not len(c.objects):bpy.data.collections.remove(c)
def obj(name,data,collection=rig):
    p=bpy.data.objects.new(name,data);collection.objects.link(p);return p
def at(o,key,t):o.keyframe_insert(data_path=key,frame=t)
def paint(name,col,g=.38,m=.72,e=0):
    mat=bpy.data.materials.new(name);mat.use_nodes=True
    p=mat.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=g;p.inputs['Metallic'].default_value=m
    if e:
        p.inputs['Emission Color'].default_value=(*col,1);p.inputs['Emission Strength'].default_value=e
    return mat
navy=paint('Prussian enamel',(.008,.027,.052),.34,.45)
brass=paint('Brushed brass',(.53,.247,.059),.24,.82)
amber=paint('Filament',(.96,.422,.101),.3,.11,3.2)
ice=paint('Copper oxide',(.063,.509,.663),.34,.44,1.5)
def place(o,name,m):
    o.name=name;o.data.materials.append(m)
    for g in list(o.users_collection):g.objects.unlink(o)
    aura.objects.link(o)
    return o
def plate(name,at,r,d,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=160,radius=r,depth=d,location=at,rotation=rot)
    o=place(bpy.context.object,name,m)
    mod=o.modifiers.new('Turned edge','BEVEL');mod.width=min(d*.14,.017);mod.segments=3
    return o
def rim(loc,r,w,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=w,major_segments=164,minor_segments=8,location=loc,rotation=rot)
    return place(bpy.context.object,'Concentric lathe work',m)
for z,r,d,m in [(-.535,1.17,.192,navy),(-.44,1.133,.024,brass),(-.425,1.103,.021,navy)]:
    plate('Dial',(-.342,0,z),r,d,m)
for r in (.507,.53,.72,.781,1.063):rim((-.342,0,-.414),r,.0032,brass)
for i in range(72):
    a=i*2*pi/72;r=.906
    bpy.ops.mesh.primitive_cube_add(location=(-.342+cos(a)*r,sin(a)*r,-.412),rotation=(0,0,a),scale=(.072 if i%6==0 else .029,.008,.0015))
    place(bpy.context.object,'Graduation',brass)
# Out-of-focus astronomical clock. All reflections and the brass catches are geometry.
for X,Y,Z,rr in [(-2.21,1.414,.05,1.34),(-.47,2.03,.19,1.78),(1.94,1.89,.51,1.09)]:
    plate('Back dial',(X,Y,Z),rr,.132,navy,(pi/2,0,0))
    for sc in (.413,.826,.902,.966):rim((X,Y-.073,Z),rr*sc,.009,brass,(pi/2,0,0))
    for j in range(48):
        a=j*pi/24;r=rr*.861
        bpy.ops.mesh.primitive_cube_add(location=(X+r*cos(a),Y-.076,Z+r*sin(a)),rotation=(0,-a,0),scale=(.026,.006,.008))
        place(bpy.context.object,'Reflection',amber if j%4==0 else brass)
bpy.ops.mesh.primitive_plane_add(size=50,location=(-2,2.4,.25),rotation=(pi/2,0,0));place(bpy.context.object,'Velvet',navy)
bpy.ops.mesh.primitive_plane_add(size=50,location=(-3.8,.5,.25),rotation=(0,pi/2,0));place(bpy.context.object,'Flag',navy)
rng=random.Random(5113)
for i in range(78):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=rng.uniform(.001,.012),location=(rng.uniform(-3.2,1.6),rng.uniform(.66,1.53),rng.uniform(-.65,1.36)))
    place(bpy.context.object,'Reflected pinpoint',amber if i%4 else ice)
def light(n,pos,target,energy,color,size,y):
    l=bpy.data.lights.new(n,'AREA');l.energy=energy;l.color=color;l.shape='RECTANGLE';l.size=size;l.size_y=y
    o=obj(n,l);o.location=pos;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
light('Chimera   /   warm',(.82,-1.1,1.44),(.02,0,.05),46,(1,.813,.544),1.29,.50)
light('Skylight   /   cyan',(-1.54,-.48,.78),(-.18,0,0),34,(.432,.813,1),.44,1.3)
light('Hairlight   /   copper',(-.48,.69,.83),(-.07,0,.05),53,(1,.394,.103),1.06,.17)
light('Edge   /   sky',(.82,.65,.057),(.08,0,0),19,(.25,.693,1),.21,.85)
light('Softbox   /   pupil',(-.55,-1.11,.541),(.1,-.3,.08),6,(.53,.753,1),.31,.068)
light('Strip   /   velvet',(-1.76,-.31,1.22),(-1.97,1.4,.13),11,(.38,.714,.95),1.02,.33)
cam=obj('Macro • the pupil',bpy.data.cameras.new('Floating prime'))
cam.data.sensor_width=36;cam.data.lens=61;cam.data.clip_start=.011;cam.data.clip_end=90
s.camera=cam;cam.data.dof.use_dof=True;cam.data.dof.aperture_blades=8
# Rotating on a real arc means the stacked layers become legible as they drift apart.
def ramp(x):x=max(0,min(1,x));return x*x*(3-2*x)
def ease(a,b,t):return ramp((t-a)/(b-a))
def smooth(points,t):
    for (a,v),(b,w) in zip(points,points[1:]):
        if t<=b:return v+(w-v)*ease(a,b,t)
    return points[-1][-1]
def rot(axis,a,c):
    return Matrix.Translation(c)@Matrix.Rotation(rad(a),4,axis)@Matrix.Translation(-Vector(c))
def shift(x=0,y=0,z=0):return Matrix.Translation((x,y,z))
pivot=Vector((.118,-.177,.085))
dots=[]
for u in range(38):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.00147,location=(.118,-.182-u*.018,.085))
    dots.append(place(bpy.context.object,'Axial guide',amber))
face={o.name for o in props if any(o.name.startswith(k) for k in ['Head','Winged crest','Flick','Lower bill','Upper bill','Nostril','Cheek feather']+eyes)}
for t in range(1,145):
    x=ease(5,54,t);q=ease(73,114,t);h=ease(113,148,t)
    zmove=.004*sin(t*.069)
    bank=rot('Y',-4+4*x-4*h,(0,0,0))@rot('Z',-4*(1-x)+3*h,(0,0,0))
    for u,d in enumerate(dots):
        sc=.0001+ease(21+u*.33,29+u*.33,t)*(1-ease(74+u*.61,79+u*.61,t))
        d.location=Vector((0,0,zmove))+bank@Vector((.118,-.182-u*.018,.085))
        d.scale=(sc,sc,sc);at(d,'location',t);at(d,'scale',t)
    for ob in props:
        n=ob.name;b=base[n].copy()
        M=Matrix.Identity(4)
        if n in eyes:
            idx=eyes.index(n)
            away=ease(17+(6-idx)*1.38,46+(6-idx)*1.04,t)*(1-ease(70+idx*4.7,81+idx*4.7,t))
            length=[.096,.203,.319,.444,.533,.59,.661][idx]
            M=shift(0,-length*away,[0,0,0,0,-.016,.014,-.012][idx]*away)@rot('Z',away*(idx-2.2)*-3.1,b.translation)
            blink=1-.918*(ease(116,118,t)-ease(119,122,t))
            if idx>2:M=shift(.005*(ease(109,117,t)-ease(124,134,t)),0,.0035*ease(111,122,t))@M
            M=Matrix.Translation(pivot)@Matrix.Diagonal((1,1,blink,1))@Matrix.Translation(-pivot)@M
        if n.startswith(('Spar','Reed','Red sail')):
            idx=int(n.endswith('.001'))
            M=rot('X',(1-2*idx)*(41*(ease(6,41,t)-ease(98,134,t))-7*cos(t*.158)*(1-ease(11,38,t)+ease(110,144,t))),pins[idx])@M
        if n=='Lower bill':M=rot('Y',-7+14*(ease(117,124,t)-ease(125,131,t)),(.214,0,0))@M
        if n in face:M=bank@M
        ob.rotation_mode='QUATERNION'
        ob.matrix_world=shift(z=zmove)@M@b
        for key in ('location','rotation_quaternion','scale'):at(ob,key,t)
    # Continuous dolly, then hold on the tiny white enamel highlight.
    az=rad(smooth([(1,12),(51,57),(77,62),(114,18),(144,4)],t))
    el=rad(smooth([(1,11),(57,10),(105,4),(144,3)],t))
    width=smooth([(1,2.157),(33,1.174),(57,1.026),(76,1.006),(109,.483),(121,.499),(144,2.141)],t)
    aim=Vector((smooth([(1,-.313),(39,.085),(86,.098),(110,.117),(144,-.317)],t),
        smooth([(1,-.01),(53,-.482),(75,-.498),(107,-.19),(144,-.06)],t),
        smooth([(1,.03),(37,.079),(76,.091),(109,.093),(144,.04)],t)+zmove))
    dist=width*cam.data.lens/36
    cam.location=aim+Vector((sin(az)*cos(el),-cos(az)*cos(el),sin(el)))*dist
    cam.rotation_euler=(aim-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.dof.focus_distance=dist-.019;cam.data.dof.aperture_fstop=smooth([(1,3.8),(37,9.6),(79,14.5),(110,4.9),(144,3.4)],t)
    for k in ('location','rotation_euler'):at(cam,k,t)
    for k in ('focus_distance','aperture_fstop'):at(cam.data.dof,k,t)
for f,n in [(1,'Turn'),(19,'Release'),(56,'The seven layers'),(81,'Inlay'),(109,'Catch light'),(118,'Blink'),(144,'Alive')]:s.timeline_markers.new(n,frame=f)
prepare(s,14 if full else 5)
s.cycles.adaptive_threshold=.056;s.cycles.max_bounces=5;s.cycles.glossy_bounces=3
s.cycles.sample_clamp_indirect=3.0
s.render.use_overwrite=not full
s.render.filepath=str(folder/'e')
s.frame_set(63)
if full:
    bpy.ops.wm.save_as_mainfile(filepath=str(DOC/'01-Bird-Eye.blend'),compress=True)
    bpy.ops.render.render(animation=True)
else:
    s.render.resolution_x=896;s.render.resolution_y=504
    for i in (1,30,60,85,100,112,118,144):
        s.frame_set(i);s.render.filepath=str(folder/f'e{i:04d}.png');bpy.ops.render.render(write_still=True)
print('IRIS DONE',flush=True)
