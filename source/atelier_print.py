"""Physical archive table with the original, unmodified rejected test exposure."""
import math,sys,bpy,random
from pathlib import Path
from math import pi,sin,cos,radians as rad
from mathutils import Vector
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'source'))
from uhd_camera import prepare
W=R/'work'/'atelier';DOC=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场'
full=sys.argv[-1]=='full';D=W/('print' if full else 'print_test')
D.mkdir(exist_ok=True);DOC.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
s.frame_start=1;s.frame_end=52;s.render.fps=24;s.render.fps_base=1
s.world=bpy.data.worlds.new('Ink');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.081,.127,.2,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.42
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-.15
s.render.use_compositing=False;s.render.use_sequencer=False;s.render.film_transparent=False
def mat(n,c,m=0,r=.32,emit=0):
    a=bpy.data.materials.new(n);a.use_nodes=True;p=a.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m
    if emit:
        p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=emit
    return a
midnight=mat('Shellac',(.011,.033,.054),.21,.4)
navy=mat('Blueprint',(.012,.039,.064),.02,.876)
grid=mat('Vellum lines',(.051,.159,.217),0,.86)
gold=mat('Cast brass',(.83,.444,.105),.84,.243)
foil=mat('Brushed gold',(.94,.567,.155),.44,.307)
steel=mat('Machined black',(.018,.023,.031),.28,.27)
white=mat('Ivory paper',(.887,.756,.534),0,.69)
red=mat('Crimson',(.604,.028,.011),.051,.278)
aqua=mat('Kingfisher',(.012,.401,.371),.041,.249)
teal=mat('Blueprint ink',(.014,.104,.15),0,.72)
yellow=mat('Ochre',(.819,.27,.018),.031,.243)
chalk=mat('Soft chalk',(.788,.596,.327),.1,.55)
rng=random.Random(8391)
def finish(n,m,b=0,par=None):
    o=bpy.context.object;o.name=n;o.data.materials.append(m)
    if b>0:
        mod=o.modifiers.new('Pressed','BEVEL');mod.width=b;mod.segments=3
    if par is not None:o.parent=par
    return o
def box(n,p,d,m,b=0,parent=None,a=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p,rotation=(0,0,a))
    o=bpy.context.object
    from mathutils import Matrix
    o.data.transform(Matrix.Diagonal((*d,1)));return finish(n,m,b,parent)
def circle(n,p,r,h,m,pr=None,b=.002):
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=h,location=p)
    return finish(n,m,b,pr)
def ring(n,p,r,h,m,pr=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=h,major_segments=136,minor_segments=10,location=p)
    return finish(n,m,0,pr)
def empty(n,p,a=0):
    ob=bpy.data.objects.new(n,None);s.collection.objects.link(ob);ob.location=p;ob.rotation_euler.z=a;return ob
def text(n,p,size,m,pr=None,a=0):
    f=bpy.data.curves.new('Lead type','FONT');f.body=n;f.size=size;f.space_character=1.109;f.align_x='CENTER';f.align_y='CENTER'
    f.font=letters;o=bpy.data.objects.new(n,f);s.collection.objects.link(o);o.location=p;o.rotation_euler.z=a;o.data.materials.append(m)
    if pr is not None:o.parent=pr
    return o
letters=bpy.data.fonts.load('C:/Windows/Fonts/consolab.ttf')
box('The workbench',(0,0,-.075),(9,7,.13),midnight,.014)
box('Cutting mat',(0,0,-.003),(4.54,2.82,.014),navy,.006)
for i in range(-21,22):
    w=.0012 if i%5 else .0024
    box('Vertical guide',(i*.1,0,.0042),(w,2.79,.0002),grid)
    if abs(i)<=13:box('Horizontal guide',(0,i*.1,.0042),(4.52,w,.0002),grid)
for x,y in [(-.832,.271),(.823,-.24)]:
    for r in (.437,.54,.563,.722,1.024,1.057):
        ring('Blue pencil',(x,y,.0046),r,.0009,grid)
for i in range(78):
    box('Top rule',((i-39)*.05,.926,.005),(.0026,.041 if i%5 else .083,.0001),chalk)
# One genuine review image is set into the contact print.
def sheet(dx,dy,z,angle,is_main):
    f=empty('Test exposure' if is_main else 'Contact sheet',(dx,dy,z),rad(angle))
    box('Cotton stock',(0,-.045,0),(1.864,1.185,.006),white,.0025,f)
    path=R/'review'/('10_guild_02667.png' if is_main else '03_reign_00477.png')
    im=bpy.data.images.load(str(path));im.pack()
    a=mat('Test print',(.186,.176,.07),0,.81);t=a.node_tree;p=t.nodes.get('Principled BSDF')
    tx=t.nodes.new('ShaderNodeTexImage');tx.image=im;tx.interpolation='Linear'
    t.links.new(tx.outputs[0],p.inputs['Base Color']);t.links.new(tx.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=.242
    p.inputs['Specular IOR Level'].default_value=.107
    bpy.ops.mesh.primitive_plane_add(size=2,location=(0,0,.0033),scale=(.891,.5012,1));o=finish('Unretouched exposure',a,0,f);o.scale=(.891,.5012,1)
    text('TEST   /   02667      +      KINGFISHER' if is_main else 'TEST   /   00477',(-.406,-.56,.0037),.034,teal,f)
    text('VIVA  LA  VIDA    •    01',(.598,-.56,.0037),.031,teal,f)
    for x in (-.79,.81):
        for j in range(3):box('Tape',(x+.014*j,.525,.004),(.008,.015,.0002),teal,0,f)
    return f
sheet(-.161,-.023,.012,7,False);main=sheet(-.035,.048,.025,-3.6,True)
def brick(x,y,z,angle,c,u,v):
    t=empty('Loose brick',(x,y,z+.067),rad(angle));d=.168
    box('ABS', (0,0,0),(u*d-.003,v*d-.003,.134),c,.009,t)
    for i in range(u):
        for j in range(v):
            a=((i-(u-1)/2)*d,(j-(v-1)/2)*d,.086)
            circle('Stud',a,.052,.041,c,t,.004)
            ring('Polished lip',(a[0],a[1],.1055),.039,.0013,c,t)
for x,y,z,a,c,u,v in [(-1.276,.411,.007,19,red,2,2),(-1.119,.707,.008,17,yellow,2,1),(.878,.785,.007,-14,aqua,3,1),(1.353,-.475,.007,24,red,2,1),(1.21,-.742,.007,-18,aqua,3,1),(-1.339,-.415,.007,-24,aqua,1,3),(-1.176,-.681,.006,-17,gold,2,1),(.234,-.81,.006,13,red,2,1)]:brick(x,y,z,a,c,u,v)
for x,y,r,h in [(1.21,.155,.116,.05),(-1.27,.03,.093,.061),(-.82,.721,.062,.052),(.493,.771,.077,.051),(.922,-.677,.075,.04)]:
    circle('Button',(x,y,.006+h/2),r,h,foil,b=.009)
    ring('Coin bevel',(x,y,.006+h),r*.759,.003,gold)
# The workshop loupe glides over the old, flat gold eye. Its centre is deliberately open.
bpy.context.view_layer.update()
center=main.matrix_world@Vector((.891*(2*492/770-1),.5012*(1-2*106/434),0))
loupe=empty('Brass loupe',center)
for r,w,m,z in [(.187,.009,gold,0),(.201,.014,steel,0),(.212,.005,foil,.004),(.194,.003,foil,.013),(.19,.003,steel,-.018)]:ring('Drawn bezel',(0,0,z),r,w,m,loupe)
for j in range(48):
    a=pi*j/24
    box('Knurl',(.201*cos(a),.201*sin(a),.014),(.013 if j%6==0 else .006,.0028,.0018),foil,0,loupe,a)
box('Tang',(.268,0,0),(.137,.046,.031),gold,.009,loupe)
box('Handle',(.589,0,0),(.562,.073,.062),steel,.024,loupe)
for u in (.33,.349,.38,.815,.84):box('Ferrule',(u,0,0),(.016,.078,.067),gold,.009,loupe)
def camera_light(n,loc,pow,col,size,sy):
    a=bpy.data.lights.new(n,'AREA');a.shape='RECTANGLE';a.size=size;a.size_y=sy;a.energy=pow;a.color=col
    o=bpy.data.objects.new(n,a);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler();return o
camera_light('North window',(-1.22,.72,1.97),55,(.67,.833,1),1.72,1.04)
camera_light('Copper lamp',(1.652,-.241,1.274),38,(1,.626,.298),1.026,.35)
camera_light('Reflection',(-.242,-1.031,1.64),24,(1,.814,.689),.268,1.375)
cam=bpy.data.objects.new('Above the record',bpy.data.cameras.new('Overhead'));s.collection.objects.link(cam);s.camera=cam
cam.data.lens=57;cam.data.dof.use_dof=True;cam.data.dof.aperture_fstop=4.9;cam.data.dof.aperture_blades=8
def tag(o,field,i):o.keyframe_insert(data_path=field,frame=i)
def ease(t):t=max(0,min(1,t));return 1-(1-t)**3
for i in range(1,53):
    x=(i-1)/51;u=ease(x*.92);v=ease((i-2)/28)
    p=Vector((-.092+.217*u,-.067+.127*u,.039))
    cam.location=p+Vector((.078-.067*u,-.625+.489*u,4.738-1.129*u))
    cam.rotation_euler=(p-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.dof.focus_distance=(cam.location-p).length
    tag(cam,'location',i);tag(cam,'rotation_euler',i);tag(cam.data.dof,'focus_distance',i)
    loupe.location=center+Vector((1.339*(1-v),-.423*(1-v),.087+.079*(1-v)))
    loupe.rotation_euler.z=rad(-32+17*v+3*x);tag(loupe,'location',i);tag(loupe,'rotation_euler',i)
s.render.use_motion_blur=False
prepare(s,11 if full else 4);s.cycles.max_bounces=4;s.cycles.adaptive_threshold=.063
s.render.filepath=str(D/'a');s.render.use_overwrite=not full;s.frame_set(34)
if full:
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(DOC/'03-Archive-Print.blend'),compress=True)
    bpy.ops.render.render(animation=True)
else:
    s.render.resolution_x=800;s.render.resolution_y=450
    for k in (1,10,30,52):
        s.frame_set(k);s.render.filepath=str(D/f'a{k:04d}.png');bpy.ops.render.render(write_still=True)
print('PRINT DONE')
