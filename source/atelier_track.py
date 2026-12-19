"""Photograph the active 198-frame camera move from a second, travelling witness camera."""
import sys,bpy,math,csv,json
from pathlib import Path
from math import sin,cos,pi,radians
from mathutils import Vector, Matrix
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'source'))
from plaster import config
W=R/'work'/'atelier';DOC=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场'
DOC.mkdir(parents=True,exist_ok=True)
full=sys.argv[-1]=='full'
folder=W/('rig' if full else 'rig_test')
folder.mkdir(exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(R/'shots'/'03_flight.blend'),load_ui=False,use_scripts=False)
s=bpy.context.scene
K=list(range(443,641))
points=[];angles=[];focal=[];records=[]
for f in K:
    s.frame_set(f)
    c=s.camera
    points.append(c.matrix_world.translation.copy())
    angles.append(c.matrix_world.to_quaternion())
    focal.append(c.data.lens)
    records.append([f,c.name,*[round(v,6) for v in points[-1]],*[round(v,6) for v in angles[-1]],round(c.data.lens,5)])
assert len(set(a[1] for a in records))==1 and len(points)==198
with (DOC/'02-运河长镜头-每帧机位.csv').open('w',encoding='utf-8-sig',newline='') as fp:
    writer=csv.writer(fp);writer.writerow(['正片帧','摄影机','X','Y','Z','四元数 W','四元数 X','四元数 Y','四元数 Z','焦距 mm']);writer.writerows(records)
config(s,'wax',3840 if full else 1024)
s.timeline_markers.clear();s.name='Canal • witness camera'
s.render.image_settings.compression=21;s.render.image_settings.color_depth='8'
s.frame_start=K[0];s.frame_end=K[-1]
s.display.shading.color_type='OBJECT';s.display.shading.show_object_outline=False
s.display.shading.light='STUDIO';s.display.shading.studio_light='paint.sl'
s.display.shading.show_specular_highlight=False
s.display.shading.cavity_valley_factor=1.62;s.display.shading.curvature_ridge_factor=.59
s.display.matcap_ssao_samples=18;s.display.render_aa='8' if full else '5'
s.world.color=(.057,.095,.136)
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=-.04
for o in list(s.objects):
    line=o.users_collection[0].name if o.users_collection else ''
    o.color=(.331,.422,.478,1)
    if line.startswith(('30','31','32')):o.color=(.32,.395,.454,1)
    if line.startswith(('33','34')):o.color=(.425,.496,.506,1)
    if line.startswith(('35','36','37')):o.color=(.619,.637,.57,1)
    if o.name.startswith(('Navigable water','Broken ripples')):o.color=(.053,.164,.202,1)
    if line.startswith(('00','02','05')):o.hide_render=True
    if line.startswith(('31 | Eastern','32 | Eastern')):o.hide_render=True
rig=bpy.data.collections.new('95 | Witness • 198 camera positions')
s.collection.children.link(rig)
def make(name,data):
    o=bpy.data.objects.new(name,data);rig.objects.link(o);return o
def color(c):return (*c,1.)
ink=(.013,.019,.033);gold=(1.0,.523,.059);red=(.965,.056,.009);glass=(.055,.675,.829);cream=(1.,.918,.7)
def link(o,par,name,mat,bev=0):
    for g in list(o.users_collection):g.objects.unlink(o)
    rig.objects.link(o);o.name=name;o.color=color(mat);o.parent=par
    if bev>0:
        m=o.modifiers.new('Soft corners','BEVEL');m.segments=3;m.width=bev
    return o
def box(par,name,loc,size,mat,b=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    o=bpy.context.object;o.data.transform(Matrix.Diagonal((*size,1)));return link(o,par,name,mat,b)
def disc(par,name,loc,dim,mat,axis='x',b=.009):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=dim[0],depth=dim[1],location=loc,rotation=(0,pi/2,0) if axis=='x' else (pi/2,0,0))
    return link(bpy.context.object,par,name,mat,b)
def line(par,name,pts,diam,mat):
    curve=bpy.data.curves.new(name,'CURVE');curve.dimensions='3D';curve.resolution_u=1;curve.bevel_depth=diam;curve.bevel_resolution=2;curve.use_fill_caps=True
    st=curve.splines.new('POLY');st.points.add(len(pts)-1)
    for p,v in zip(st.points,pts):p.co=(*v,1.)
    ob=make(name,curve);ob.parent=par;ob.color=color(mat);return ob
def stud(p,r,mat):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=p)
    return link(bpy.context.object,None,'Camera tic',mat)
def key(o,attr,t):o.keyframe_insert(data_path=attr,frame=t)
cart=make('Miniature • projected optical axis',None);cart.rotation_mode='QUATERNION'
box(cart,'Signal red enamel',(0,0,0),(1.06,1.84,1.11),red,.13)
box(cart,'Lens hood',(0,.876,0),(1.02,.25,1.),ink,.05)
box(cart,'Fluted base',(0,-.02,-.581),(1.09,1.57,.138),ink)
box(cart,'Hot shoe',(0,-.02,.573),(.679,1.43,.119),gold)
box(cart,'Film door',(0,-.966,.011),(.798,.113,.64),ink,.08)
box(cart,'Red light',(0,-1.028,.049),(.327,.063,.123),gold)
for u in (-1,1):
    box(cart,'Side door',(u*.539,-.005,0),(.055,1.517,.73),ink,.079)
    box(cart,'Crimson inlay',(u*.57,-.005,0),(.038,1.421,.624),red,.047)
    for i in range(3):box(cart,'Mark',(u*.602,-.441+i*.222,.03),(.019,.091,.29),gold,.007)
for y in (-.491,.461):
    disc(cart,'Film spool',(0,y,.932),(.475,.39),ink)
    for side in (1,-1):
        disc(cart,'Brass trim',(.2*side,y,.932),(.444,.046),gold)
        disc(cart,'Black rim',(.23*side,y,.932),(.384,.036),ink)
        disc(cart,'Axle',(.26*side,y,.932),(.065,.05),cream)
        for i in range(5):
            a=2*pi*i/5
            disc(cart,'Slots',(.25*side,y+cos(a)*.237,.932+sin(a)*.237),(.078,.03),gold)
for y,r,w,m in [(1.061,.364,.29,gold),(1.35,.326,.35,ink),(1.504,.429,.152,red),(1.63,.47,.15,ink),(1.702,.428,.048,gold),(1.74,.368,.039,glass)]:
    disc(cart,'Focus barrel',(0,y,0),(r,w),m,'y')
# The rail is sampled from the original animation, with beads every half second.
rail=line(None,'The uncut move',points,.054,red)
for i in list(range(0,len(points),12))+[197]:
    stud(points[i],.122 if i%24 else .183,cream if i%24 else gold)
trail=line(None,'Travelled',points,.067,gold)
aim=make('Lens • field guide',None);aim.parent=cart
for a in (-1,1):
    for b in (-1,1):
        line(aim,'Frustum',[(a*.279,1.77,b*.17),(a*1.119,3.41,b*.625)],.022,gold)
line(aim,'Frame',[(1.119,3.41,.625),(1.119,3.41,-.625),(-1.119,3.41,-.625),(-1.119,3.41,.625),(1.119,3.41,.625)],.028,gold)
eye=make('Witness • above the quay',bpy.data.cameras.new('Witness • new prime'))
eye.data.clip_start=.13;eye.data.clip_end=520;eye.data.sensor_width=36
s.camera=eye
def ease(t):t=min(1,max(t,0));return t*t*(3-2*t)
log=[]
for j,t in enumerate(K):
    V=points[j];p=j/197;h=ease((j-49)/129);q=ease((j-108)/89)
    cart.location=V;cart.rotation_quaternion=angles[j]@Matrix.Rotation(pi/2,4,'X').to_quaternion().inverted()
    # Local +Y must point down the same optical axis as -Z in Blender's camera space.
    assert ((cart.rotation_quaternion@Vector((0,1,0)))-(angles[j]@Vector((0,0,-1)))).length<.001
    cart.scale=(1.27-.46*h,)*3
    for k in ('location','rotation_quaternion','scale'):key(cart,k,t)
    aim.scale=(26/focal[j],1,26/focal[j]);key(aim,'scale',t)
    trail.data.bevel_factor_end=max(.0001,j/197);key(trail.data,'bevel_factor_end',t)
    # The operator crosses over the east bank, then descends toward the stall.
    follow=points[min(j+32,197)]
    T=V*.65+follow*.35+Vector((-.86*(1-h),2.63-h,-1.46*(1-h)+.17*h))
    D=Vector((19.1-10.3*h,-11.4+5.16*h,14.7-8.1*h))
    eye.location=T+D;eye.rotation_euler=(T-eye.location).to_track_quat('-Z','Y').to_euler()
    eye.data.lens=34.7-3.6*math.sin(pi*p)+4.33*q
    key(eye,'location',t);key(eye,'rotation_euler',t);key(eye.data,'lens',t)
for f,n in [(443,'Palace vista'),(515,'Bank left'),(547,'Descent'),(585,'West quay'),(640,'At the counter')]:s.timeline_markers.new(n,frame=f)
s.render.filepath=str(folder/'c');s.render.use_overwrite=not full
s.frame_set(539);s.camera=eye
if full:
    bpy.ops.wm.save_as_mainfile(filepath=str(DOC/'02-Canal-Camera.blend'),compress=True)
    bpy.ops.render.render(animation=True)
else:
    for i in (443,505,535,555,583,621,640):
        s.frame_set(i);s.render.filepath=str(folder/f'c{i:04d}.png');bpy.ops.render.render(write_still=True)
print('TRACK DONE',flush=True)
