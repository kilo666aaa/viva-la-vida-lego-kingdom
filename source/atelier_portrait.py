"""A different 9:16 lens and arc for the seven-piece demonstration. No digital upscaling."""
import bpy,sys,math
from mathutils import Vector,Quaternion
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'source'))
from uhd_camera import prepare
W=R/'work'/'atelier';D=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场'
patch_run=sys.argv[-1]=='repair';full=sys.argv[-1] in ('full','repair');target=W/('vertical_fixed' if patch_run else 'vertical' if full else 'vertical_test');target.mkdir(exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(D/'01-Bird-Eye.blend'),load_ui=False,use_scripts=False)
s=bpy.context.scene;old=s.camera
cam=bpy.data.objects.new('Hand-held macro • 9×16',old.data.copy());s.collection.objects.link(cam)
cam.data.animation_data_clear();cam.data.sensor_fit='HORIZONTAL';cam.data.sensor_width=36;cam.rotation_mode='QUATERNION'
def smooth(t,pts):
    for (a,v),(b,w) in zip(pts,pts[1:]):
        if t<=b:
            x=max(0,min(1,(t-a)/(b-a)))
            return v+(w-v)*x*x*(3-2*x)
    return pts[-1][1]
for i in range(1,145):
    s.frame_set(i)
    x=smooth(i,[(1,.135),(21,.141),(37,.031),(54,-.044),(76,-.052),(96,.011),(114,.018),(124,.015),(134,.142),(144,.134)])
    z=smooth(i,[(1,-.091),(32,-.093),(62,-.089),(99,-.067),(119,-.049),(144,-.079)])
    a=smooth(i,[(1,5),(17,6),(56,32),(80,35),(111,2),(127,0),(144,6)])
    w=smooth(i,[(1,.492),(16,.528),(37,.697),(53,.734),(79,.764),(111,.649),(125,.702),(134,.623),(144,.537)])
    prev=old.matrix_world.to_quaternion()
    span=(old.data.dof.focus_distance+.019)*36/old.data.lens
    cam.location=old.matrix_world.translation+prev@Vector((x*span,z*span,0))
    cam.rotation_quaternion=prev@Quaternion((0,0,1),-math.radians(a))
    cam.data.lens=old.data.lens/w
    if i>=108:
        orb=s.objects['Obsidian'].matrix_world.translation.copy()
        local=cam.rotation_quaternion.inverted()@(orb-cam.location)
        fw=-local.z*cam.data.sensor_width/cam.data.lens
        measured=.5+local.x/fw
        wanted=smooth(i,[(108,.54),(117,.537),(124,.548),(136,.591),(144,.558)])
        blend=smooth(i,[(108,0.),(115,1.),(144,1.)])
        cam.location=cam.location+cam.rotation_quaternion@Vector(((measured-wanted)*fw*blend,0,0))
    cam.data.dof.focus_distance=old.data.dof.focus_distance
    cam.data.dof.aperture_fstop=old.data.dof.aperture_fstop/w**2
    for attr in ('location','rotation_quaternion'):cam.keyframe_insert(data_path=attr,frame=i)
    cam.data.keyframe_insert(data_path='lens',frame=i)
    for attr in ('focus_distance','aperture_fstop'):cam.data.dof.keyframe_insert(data_path=attr,frame=i)
s.camera=cam
prepare(s,13 if full else 4);s.cycles.adaptive_threshold=.061
s.render.resolution_x=1080 if full else 360;s.render.resolution_y=1920 if full else 640
s.render.filepath=str(target/'v');s.render.use_overwrite=not full;s.frame_set(67)
if full:
    s.render.filepath=str(W/'vertical'/'v')
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(D/'04-Portrait-Macro.blend'),compress=True)
    if patch_run:
        s.render.filepath=str(target/'v')
        s.frame_start=109;s.frame_end=144
        s.render.use_overwrite=True
    bpy.ops.render.render(animation=True)
else:
    for t in (107,108,110,112,115,117,118,120,121,122,124,126,128,130,133,137,141,144):
        s.frame_set(t);s.render.filepath=str(target/f'v{t:04d}.png');bpy.ops.render.render(write_still=True)
print('PORTRAIT DONE')
