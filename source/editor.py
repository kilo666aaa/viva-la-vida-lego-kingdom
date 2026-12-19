"""Build the Video Editing workspace with two independent, editable conform timelines.
Run using blender -b --factory-startup --app-template Video_Editing --python-exit-code 1 --python source/editor.py
"""
from pathlib import Path
import bpy,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from book import OUT,ROOT,END,MUSIC,BRANCHES,EDITOR,reels
bpy.context.preferences.filepaths.save_version=0
title='最后一块金砖'
dest=OUT/EDITOR
movies=[OUT/x for x in BRANCHES]
assert all(x.exists() and x.stat().st_size>10**7 for x in movies)
def build_conform(s,images):
    s.name='02  原始渲染序列' if images else '01  成片剪辑'
    s.render.fps=24;s.render.fps_base=1.
    s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
    s.render.pixel_aspect_x=1;s.render.pixel_aspect_y=1
    s.render.use_sequencer=True;s.render.use_compositing=False
    s.render.image_settings.media_type='VIDEO'
    s.render.image_settings.file_format='FFMPEG'
    ff=s.render.ffmpeg;ff.format='MPEG4';ff.codec='H264';ff.constant_rate_factor='PERC_LOSSLESS'
    ff.audio_codec='AAC';ff.audio_bitrate=320;ff.audio_mixrate=44100;ff.gopsize=72
    s.render.filepath='//另存输出/'+('渲染序列_' if images else '剪辑_')
    s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0.;s.view_settings.gamma=1.
    s.sequencer_colorspace_settings.name='sRGB'
    s.frame_start=1;s.frame_end=END;s.frame_step=1
    s.use_preview_range=False;s.use_audio=True;s.use_audio_scrub=False;s.sync_mode='AUDIO_SYNC'
    s['说明']='第三轨为带立体积木字的完整替换画面。静音第三轨可切回无字版，静音单个条带可仅跳过一个词组。'
    s['时间线']='未统一调色的原始渲染。源文件见每条素材的自定义属性。' if images else '使用两份已完成调色的 MP4 作为画面，原始 FLAC 作为声音。'
    if s.sequence_editor:s.sequence_editor_clear()
    ed=s.sequence_editor_create()
    ed.use_prefetch=False;ed.use_cache_final=True;ed.use_cache_raw=False
    for num,lab in enumerate(['','原曲  ·  FLAC','画面  ·  无字','飞字  ·  替换画面']):
        if num:ed.channels[num].name=lab
    au=ed.strips.new_sound('Coldplay  |  Viva La Vida',str(MUSIC),1,1)
    au.show_waveform=True;au.volume=1.;au.color_tag='COLOR_04';au.select=False
    assert abs(au.duration-END)<=1
    ed.channels[1].lock=True
    s.timeline_markers.clear()
    for alt in [False,True]:
        for j,k in enumerate(reels(alt),1):
            a=k['a'];b=k['b'];ch=3 if alt else 2
            if not alt:s.timeline_markers.new(f"{k['n']:02d}  {k['title']}",frame=a)
            label=f"字 {j:02d}  {k['title']}" if alt else f"{j:02d}  {k['title']}"
            if images:
                folder=ROOT/('lyric_renders' if alt else 'renders')/k['code']
                ob=ed.strips.new_image(label,str(folder/f'f{a:04d}.png'),ch,a)
                for f in range(a+1,b+1):ob.elements.append(f'f{f:04d}.png')
                ob.colorspace_settings.name='sRGB'
                assert len(ob.elements)==b-a+1
            else:
                ob=ed.strips.new_movie(label,str(movies[0 if alt else 1]),ch,1)
                assert ob.content_duration==END and ob.fps==24.
                ob.left_handle=a;ob.right_handle=b+1
                assert ob.content_start==1.
            assert ob.duration==b-a+1 and ob.left_handle==a and ob.right_handle==b+1,(label,a,b,ob.left_handle,ob.right_handle)
            ob['三维工程']='//../'+k['path'].relative_to(ROOT).as_posix()
            ob['动作']=k['desc']
            ob.blend_type='REPLACE';ob.blend_alpha=1.
            ob.color_tag='COLOR_03' if alt else ('COLOR_05' if j<=12 else 'COLOR_06' if j<=18 else 'COLOR_07' if j<=26 else 'COLOR_02')
            ob.select=False
    ed.active_strip=None
    s.frame_set(1)
    print('EDIT',s.name,len(ed.strips),len(s.timeline_markers),s.render.filepath,flush=True)
primary=bpy.context.scene
second=bpy.data.scenes.new('02');second.use_fake_user=True
build_conform(second,True)
build_conform(primary,False)
# A single shared, embedded FLAC keeps the graded edit portable with just the two picture files.
sound=next(strip.sound for strip in primary.sequence_editor.strips if strip.type=='SOUND')
assert sound.users==2
if not sound.packed_file:sound.pack()
assert sound.packed_file and sound.packed_file.size==MUSIC.stat().st_size
print('EMBEDDED FLAC',sound.packed_file.size,flush=True)
intro=bpy.data.texts.new('使用说明.txt')
intro.write("""Viva La Vida  |  最后一块金砖

01 成片剪辑
两份 MP4 和这个工程放在同一文件夹，就能使用成片剪辑。按原剪辑切成 36 个段落和 8 段立体飞字。第一轨锁定，已内嵌原始 FLAC。静音第三轨可以关掉全部飞字，也可以单独静音某一个条带。

02 原始渲染序列
这一条时间线需保留同级项目中的 renders 和 lyric_renders 两个目录。使用 Blender 渲染出的全分辨率 PNG 序列。画面保留三维灯光和场景合成，未经过最后的统一调色、叠化、闪白和片尾渐隐。修改三维模型后可在这里替换对应序列。

画面为每秒 24 帧，第一帧是 1。所有场景都使用同一时间码。条带的自定义属性中记录了对应的三维工程。编辑前建议另存副本。查看 deliver/工程资料/分镜索引.csv 可以直接定位镜头。
""")
for area in bpy.context.screen.areas:
    if area.type!='SEQUENCE_EDITOR':continue
    space=area.spaces.active
    area_region=next((r for r in area.regions if r.type=='WINDOW'),None)
    if not area_region:continue
    with bpy.context.temp_override(window=bpy.context.window,area=area,region=area_region):
        if space.view_type=='SEQUENCER':
            if hasattr(space,'show_region_channels'):space.show_region_channels=True
            if hasattr(space,'show_markers'):space.show_markers=True
            if bpy.ops.sequencer.view_all.poll():print('timeline fit',bpy.ops.sequencer.view_all())
        elif space.view_type=='PREVIEW' and not bpy.app.background:
            if bpy.ops.sequencer.view_all_preview.poll():print('preview fit',bpy.ops.sequencer.view_all_preview())
bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,relative_remap=False)
bpy.ops.file.make_paths_relative()
bpy.ops.wm.save_mainfile(compress=True)
print('CONFORM SAVED',dest,flush=True)

