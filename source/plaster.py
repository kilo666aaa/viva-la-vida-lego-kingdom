"""A clean geometry pass for the making-of reel. All alterations remain in memory."""
import sys,time,bpy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from book import ROOT
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
home=ROOT/'work'/'plaster'
home.mkdir(exist_ok=True,parents=True)
def config(s,kind='sl',size=1920):
    d=s.display;sh=d.shading
    s.render.engine='BLENDER_WORKBENCH'
    s.render.use_compositing=False;s.render.use_sequencer=False;s.render.film_transparent=False
    s.render.use_motion_blur=False
    s.render.resolution_x=size;s.render.resolution_y=round(size*9/16);s.render.resolution_percentage=100
    s.render.image_settings.media_type='IMAGE';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=18
    s.render.dither_intensity=.3;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0
    sh.type='SOLID';sh.color_type='SINGLE';sh.single_color=(.621,.686,.731)
    sh.light='STUDIO';sh.studio_light='studio.sl';sh.show_specular_highlight=True
    sh.show_shadows=False;sh.shadow_intensity=.318
    sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=.77;sh.curvature_valley_factor=.95;sh.cavity_ridge_factor=.563;sh.cavity_valley_factor=1.42
    d.matcap_ssao_distance=.445;d.matcap_ssao_samples=24;d.render_aa='8'
    sh.show_object_outline=False;sh.use_dof=False
    if kind=='wax':
        sh.light='MATCAP';sh.studio_light='clay_studio.exr';sh.single_color=(.764,.865,.927)
    if kind=='shadow':
        sh.studio_light='paint.sl';sh.single_color=(.557,.649,.726)
        sh.show_shadows=True;sh.shadow_intensity=.313;d.light_direction=(-.57,-.41,.717);d.shadow_shift=.164
    if kind=='warm':
        sh.light='MATCAP';sh.studio_light='basic_side.exr';sh.single_color=(.937,.85,.675)
    s.world.color=(.139,.208,.251)
    # Reflection cards and occulting light rigs are not renderable surfaces.
    for ob in s.objects:
        if not ob.visible_camera and ob.type in {'MESH','CURVE','SURFACE'}:ob.hide_render=True
        if ob.type in {'MESH','CURVE','SURFACE'} and any(c.name.startswith('00 | Skylight') for c in ob.users_collection):ob.hide_render=True
    print('PLASTER',kind,len(s.objects),flush=True)
def sample(name,frames,kinds):
    src=ROOT/('lyric_shots' if name.startswith('+') else 'shots')/(name.strip('+')+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    for kind in kinds:
        config(s,kind,960)
        for f in frames:
            s.frame_set(f)
            s.render.filepath=str(home/f'{kind}_{f:04d}.png')
            bpy.ops.render.render(write_still=True)
def tests():
    sample('19_return',[5398,5556],['sl','wax','shadow','warm'])
    sample('03_court',[421],['sl','wax','shadow','warm'])
if not args:tests()

def render_parts():
    from reel_plan import ranges
    for name,a,b in ranges():
        if len(args)>1 and name not in args[1:]:continue
        src=ROOT/('lyric_shots' if name.startswith('+') else 'shots')/(name.strip('+')+'.blend')
        bpy.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
        s=bpy.context.scene;config(s,'wax',1920)
        s.display.shading.single_color=(.673,.786,.862)
        s.display.shading.cavity_valley_factor=1.28
        s.display.matcap_ssao_samples=20
        s.display.render_aa='8'
        s.render.use_overwrite=False
        folder=home/'final';folder.mkdir(parents=True,exist_ok=True)
        s.frame_start=a;s.frame_end=b;s.frame_set(a)
        s.render.filepath=str(folder/'p')
        t=time.perf_counter()
        print('BUILD PASS',name,a,b,s.camera.name,flush=True)
        bpy.ops.render.render(animation=True)
        for i in range(a,b+1):
            p=folder/f'p{i:04d}.png'
            assert p.stat().st_size>25000,p
            with p.open('rb') as fp:
                fp.seek(-8,2);assert fp.read(4)==b'IEND',p
        print('CHECKED PASS',name,a,b,round(time.perf_counter()-t),flush=True)
if args and args[0]=='render':render_parts()

