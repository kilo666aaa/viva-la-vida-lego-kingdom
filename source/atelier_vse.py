"""An editable project with local relative media. Run Blender with --app-template Video_Editing."""
import bpy,sys,shutil,hashlib,csv,json,os
from pathlib import Path
R=Path(__file__).resolve().parents[1];W=R/'work'/'atelier';S=W/'online'
D=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场'
clips=[('court','王宫初试与重建',0,152),('track','运河上空的摄影机',152,350),('spell','女孩和报信鸟',350,416),('print','工作台上的试印照',416,468),('eye','七件眼睛与一次眨眼',468,612),('wings','一次振翅',612,732),('bridge','一百零七件金桥',732,876),('city','女孩还在船上',876,1152)]
preview=sys.argv[-1]=='test'
target=(W/'vse' if preview else D);target.mkdir(exist_ok=True)
M=target/'剪辑片段';M.mkdir(exist_ok=True)
out=target/'06-花絮双版剪辑.blend';bpy.context.preferences.filepaths.save_version=0
def checksum(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest() if hasattr(hashlib,'file_digest') else hashlib.sha256(f.read()).hexdigest()
def setup(sc,prefix):
    v=prefix=='V'
    sc.name='01  竖屏  ·  9x16' if v else '02  宽银幕  ·  16x9'
    sc.use_fake_user=True
    if sc.sequence_editor:sc.sequence_editor_clear()
    sc.timeline_markers.clear();ed=sc.sequence_editor_create()
    r=sc.render;r.resolution_x=1080 if v else 3840;r.resolution_y=1920 if v else 2160
    r.pixel_aspect_x=r.pixel_aspect_y=1;r.resolution_percentage=100;r.fps=24;r.fps_base=1;r.use_sequencer=True;r.use_compositing=False
    r.use_overwrite=False;r.image_settings.media_type='VIDEO';r.image_settings.file_format='FFMPEG'
    r.ffmpeg.format='MPEG4';r.ffmpeg.codec='H264';r.ffmpeg.audio_codec='AAC';r.ffmpeg.audio_bitrate=288;r.ffmpeg.audio_mixrate=48000
    r.ffmpeg.gopsize=48;r.ffmpeg.constant_rate_factor='PERC_LOSSLESS'
    r.filepath='//另存输出/'+('竖屏_' if v else '横屏_')
    sc.view_settings.view_transform='Standard';sc.view_settings.look='None';sc.view_settings.exposure=0;sc.view_settings.gamma=1.
    sc.sequencer_colorspace_settings.name='sRGB';sc.frame_start=1;sc.frame_end=1152
    sc.use_audio=True;sc.use_audio_scrub=False;sc.sync_mode='AUDIO_SYNC'
    for j,n in enumerate(['01-镜头之外-室内乐.wav','02-镜头之外-拟音.wav']):
        snd=D/'配乐与音效'/n
        st=ed.strips.new_sound(n[3:-4],str(snd),j+1,1)
        st.volume=1;st.show_waveform=True;st.select=False;st.color_tag=['COLOR_04','COLOR_05'][j]
        assert st.duration==1152,(st.name,st.duration)
    for seq,(key,label,lo,hi) in enumerate(clips):
        if preview and key not in ('track','spell','wings','bridge','city'):continue
        p=S/(prefix+'-'+key+'.mp4')
        assert p.with_suffix('.ok').is_file(),p
        dst=M/p.name
        if not preview:
            if not dst.exists() or checksum(p)!=checksum(dst):shutil.copyfile(p,dst)
            assert checksum(p)==checksum(dst)
        else:dst=p
        x=ed.strips.new_movie('%02d | %s'%(seq+1,label),str(dst),3,lo+1)
        assert x.content_duration==hi-lo and x.fps==24 and x.channel==3 and int(x.left_handle)==lo+1 and int(x.right_handle)==hi+1,(x.name,x.fps,x.content_duration,x.channel,x.left_handle,x.right_handle)
        x.select=False;x.color_tag=['COLOR_03','COLOR_07','COLOR_04','COLOR_02'][seq%4];x.blend_type='REPLACE'
        sc.timeline_markers.new(label,frame=lo+1)
    sc.frame_set(221 if preview else 1)
    print('VSE',sc.name,len(ed.strips),[r.resolution_x,r.resolution_y],flush=True)
primary=bpy.context.scene;other=bpy.data.scenes.new('Secondary')
setup(other,'H');setup(primary,'V')
for sound in bpy.data.sounds:
    if sound.users and not sound.packed_file:sound.pack()
if bpy.context.window:
    bpy.context.window.scene=primary
    for area in bpy.context.screen.areas:
        if area.type!='SEQUENCE_EDITOR':continue
        space=area.spaces.active;reg=next((q for q in area.regions if q.type=='WINDOW'),None)
        if not reg:continue
        with bpy.context.temp_override(window=bpy.context.window,area=area,region=reg):
            if space.view_type=='SEQUENCER':
                if hasattr(space,'show_region_channels'):space.show_region_channels=True
                if bpy.ops.sequencer.view_all.poll():bpy.ops.sequencer.view_all()
            # Preview framing is initialised by the desktop when the window has a real drawable area.
notes=bpy.data.texts.new('先读我.txt')
notes.write('《最后一块金砖》制作手记 · 48 秒 · 24 帧/秒\n上方切换竖屏和横屏场景。第一轨是室内乐，第二轨是拟音，第三轨是八段成片。第三轨已含字卡，可调整镜头顺序和时长。字幕底稿、机位数据及重新出片的代码在同级文件夹里。\n随工程保留「剪辑片段」文件夹。声音已嵌入工程。\n')
bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False)
bpy.ops.file.make_paths_relative();bpy.ops.wm.save_mainfile(compress=True)
bpy.ops.wm.open_mainfile(filepath=str(out),load_ui=False,use_scripts=False)
assert len(bpy.data.scenes)==2
for scene in bpy.data.scenes:
    strips=list(scene.sequence_editor.strips);movies=sorted((m for m in strips if m.type=='MOVIE'),key=lambda s:s.left_handle)
    for x in movies:
        assert Path(bpy.path.abspath(x.filepath)).is_file() and x.filepath.startswith('//'),x.filepath
    if not preview:
        assert len(movies)==8 and movies[0].left_handle==1 and movies[-1].right_handle==1153
        assert all(x.right_handle==y.left_handle for x,y in zip(movies,movies[1:]))
    assert len([x for x in strips if x.type=='SOUND' and x.sound.packed_file])==2
    scene.frame_set(218)
    scene.render.resolution_percentage=25
    scene.render.image_settings.media_type='IMAGE';scene.render.image_settings.file_format='PNG'
    scene.render.filepath=str(W/('timeline_'+scene.name[:2]+'.png'))
    bpy.ops.render.render(write_still=True,scene=scene.name)
print('VSE VERIFIED',str(out),flush=True)
