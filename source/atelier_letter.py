"""Small metal-and-porcelain title die photographed on a transparent film gate."""
import bpy,math,sys
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1];W=R/'work'/'atelier';D=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场'
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;bpy.context.preferences.filepaths.save_version=0
s.render.engine='CYCLES';s.cycles.device='CPU';s.render.threads_mode='FIXED';s.render.threads=3
s.cycles.samples=10;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=3
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
s.render.film_transparent=True;s.render.resolution_x=3120;s.render.resolution_y=654;s.render.resolution_percentage=100
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.view_settings.exposure=.41
s.world=bpy.data.worlds.new('Silver flag');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.15,.193,.28,1.)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.753
def make(name,data):
    o=bpy.data.objects.new(name,data);s.collection.objects.link(o);return o
def enamel(name,c,rough,m):
    a=bpy.data.materials.new(name);a.use_nodes=True;p=a.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=m
    p.inputs['Roughness'].default_value=rough
    return a
ivory=enamel('Porcelain',(.91,.916,.868),.30,.135)
cream=enamel('Champagne',(.981,.773,.44),.29,.365)
gold=enamel('Gold leaf',(.972,.474,.064),.206,.683)
shadow=enamel('Dark brass',(.133,.048,.008),.229,.81)
edge=enamel('Blue steel',(.012,.027,.047),.273,.49)
font=bpy.data.fonts.load('C:/Windows/Fonts/STZHONGS.TTF')
font.pack()
for j,c in enumerate('从白模到王国'):
    for k,(z,extrude,bevel,offset,m) in enumerate([(-.098,.028,.009,.028,edge),(-.048,.032,.008,.018,shadow),(.018,.049,.008,.008,ivory if 1<=j<=2 else cream if j in (0,3) else gold)]):
        f=bpy.data.curves.new(c,'FONT');f.body=c;f.size=1;f.font=font;f.align_x='CENTER';f.align_y='CENTER'
        f.offset=offset;f.extrude=extrude;f.bevel_depth=bevel;f.bevel_resolution=3;f.resolution_u=12
        f.materials.append(m);ob=make('Pressed • '+c,f);ob.location=((j-2.5)*1.065,.011,z)
def area(name,loc,lum,c,d,dy):
    a=bpy.data.lights.new(name,'AREA');a.energy=lum;a.color=c;a.shape='RECTANGLE';a.size=d;a.size_y=dy
    o=make(name,a);o.location=loc;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
area('Crown',(-1,2.46,3.73),233,(1,.878,.656),6.3,1.102)
area('Cold bevel',(-3.42,.42,1.793),72,(.421,.717,1),1.19,3.22)
area('Gold strip',(4.48,-1.1,1.87),127,(1,.613,.213),1.633,3.4)
area('Fill',(1.68,-.763,4.633),103,(1,.945,.841),5,.286)
cam=make('Press camera',bpy.data.cameras.new('Orthographic'));cam.data.type='ORTHO';cam.data.ortho_scale=6.606
cam.location=(0,-.747,8);cam.rotation_euler=(-cam.location).to_track_quat('-Z','Y').to_euler();s.camera=cam
s.render.filepath=str(W/'title-die.png')
bpy.ops.wm.save_as_mainfile(filepath=str(D/'05-Title-Die.blend'),compress=True)
bpy.ops.render.render(write_still=True)
print('TITLE DONE')
