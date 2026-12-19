"""Blender 5 native UHD master. Launch with --app-template Video_Editing. No proxies, no remapped media.
The film opens at the first footstep. Two further scenes preserve the song cut and the camera rolls.
"""
from pathlib import Path
import bpy,sys,json,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
from uhd_book import *
from gate_timing import GATE,INTRO_A,SHOTS,EDIT
from english_cues import SCORE,TRACK
from shelf import MODELS,editable
NHEAD=GATE;NCALL=INTRO_A
from sign_clock import N_SIGN,SIGN_BLEND,SIGN_SOUND
NTAIL=720;OUTRO=NHEAD+END;SIGNAL_AT=OUTRO+NTAIL;TOTAL=SIGNAL_AT+N_SIGN
FILM=DEST/'00-最后一块金砖-电影版-原生4K.mp4'
MODEL=INFO/'片头片尾三维'
AUDIO=INFO/'片头片尾声音'
def find_model(key):
    return next(x.src for x in MODELS if x.key==key)
MAGIC,GATEWAY,KNIGHT,LEAP,CITY=[find_model(key) for key in [*SHOTS,'kingdom_pov']]
TOWN=MODEL/'02-下一块积木-尾声.blend'
WAIT=MODEL/'03-等孩子点头-桥上的一秒.blend'
def references():
    for m in MODELS:
        assert m.dst.is_file() and m.dst.stat().st_size>100_000,m.dst
    for x in (*MASTERS,TRACK,FILM,MAGIC,GATEWAY,KNIGHT,LEAP,CITY,TOWN,WAIT,SIGN_BLEND,SIGN_SOUND,MUSIC,AUDIO/'overture_final.wav',AUDIO/'epilogue_final.wav'):
        assert x.is_file() and x.stat().st_size>100_000,x
    for span in slate():
        for i in span.frames():assert png_ok(span.file(i)),span.file(i)
def rel(path):
    path=editable(path)
    assert path.is_file(),path
    return '//'+os.path.relpath(path,EDITOR.parent).replace('\\','/')
def movie(ed,label,p,ch,base,a,b,n):
    r=ed.strips.new_movie(label,str(p),ch,base)
    assert r.content_duration==n and r.fps==24.,(label,r.content_duration,r.fps,n)
    r.left_handle=a;r.right_handle=b+1
    # Blender can move a newly added full-length strip above an occupied lane.
    # Return it once the handles have been cut and the slot is demonstrably clear.
    if r.channel!=ch:
        assert not any(x!=r and x.channel==ch and x.left_handle<=b and x.right_handle>a for x in ed.strips),(ch,a,b,label)
        r.channel=ch
    assert r.channel==ch and r.content_start==base and r.duration==b-a+1,(label,r.content_start,a,b,r.duration)
    return r
def style(ob,col,k=None,body=''):
    ob.select=False;ob.blend_type='REPLACE';ob.blend_alpha=1.;ob.color_tag='COLOR_'+col
    if k:ob['三维工程']=rel(k)
    if body:ob['内容']=body
    return ob
def sound(ed,p,label,start,ch,end):
    a=ed.strips.new_sound(label,str(p),ch,start)
    a.show_waveform=True;a.volume=1.;a.color_tag='COLOR_04';a.select=False
    assert abs(a.duration-(end-start+1))<=1,(p,a.duration,start,end)
    # The song lasts 5794.24 frames. Blender rounds it to 5794 and would cut its last 10 ms.
    if a.right_handle!=end+1:a.right_handle=end+1
    assert a.left_handle==start and a.channel==ch and a.right_handle==end+1,(a.left_handle,a.right_handle,ch,end)
    return a
def setup(s,idx):
    raw=idx==3;full=idx==1;pad=NHEAD if full else 0
    s.name={1:'01  电影版 · 穿过魔法门',2:'02  原曲 MV · 可切换英文',3:'03  相机原始渲染 · PNG'}[idx]
    r=s.render;r.resolution_x=3840;r.resolution_y=2160;r.resolution_percentage=100
    r.fps=24;r.fps_base=1.;r.pixel_aspect_x=1.;r.pixel_aspect_y=1.
    r.use_sequencer=True;r.use_compositing=False
    r.image_settings.media_type='VIDEO';r.image_settings.file_format='FFMPEG'
    v=r.ffmpeg;v.format='MPEG4';v.codec='H264';v.constant_rate_factor='PERC_LOSSLESS'
    v.audio_codec='AAC';v.audio_bitrate=320;v.audio_mixrate=44100;v.gopsize=72
    r.filepath='//另存输出/'+('电影_' if full else 'MV_' if not raw else '原始序列_')
    r.use_overwrite=False
    s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0.;s.view_settings.gamma=1.
    s.sequencer_colorspace_settings.name='sRGB'
    s.frame_start=1;s.frame_end=TOTAL if full else END;s.frame_step=1
    s.use_preview_range=False;s.use_audio=True;s.use_audio_scrub=False;s.sync_mode='AUDIO_SYNC'
    s['说明']='第三轨为立体飞字画面。静音第三轨即可看到无字画面。'+('' if raw else '如需整首英文歌词，请同时打开第四轨。')
    s['时间线']='未统一调色的相机原始渲染。每条素材有相应的三维工程路径。' if raw else '每段实拍式三维场景可在条带的自定义属性里找到。'
    if s.sequence_editor:s.sequence_editor_clear()
    ed=s.sequence_editor_create()
    ed.use_prefetch=False;ed.use_cache_final=True;ed.use_cache_raw=False
    for num,lab in enumerate(['','原曲  ·  FLAC','画面  ·  无字','飞字  ·  场景内','英文  ·  逐句','片头与片尾声音']):
        if num:ed.channels[num].name=lab
    s.timeline_markers.clear()
    sound(ed,MUSIC,'Coldplay | Viva La Vida',pad+1,1,pad+END)
    # Two independent cover tracks. Empty space on either shows the uncaptioned take.
    for alt in (False,True):
        for j,k in enumerate(reels(alt),1):
            a=k['a'];b=k['b'];ch=3 if alt else 2
            if not alt:s.timeline_markers.new(f"{k['n']:02d}  {k['title']}",frame=a+pad)
            label=f"字 {j:02d}  {k['title']}" if alt else f"{j:02d}  {k['title']}"
            if raw:
                folder=PLATES/('lyric' if alt else 'clean')/k['code']
                ob=ed.strips.new_image(label,str(folder/f'f{a:04d}.png'),ch,a)
                for i in range(a+1,b+1):ob.elements.append(f'f{i:04d}.png')
                ob.colorspace_settings.name='sRGB'
                assert len(ob.elements)==b-a+1
            else:
                ob=movie(ed,label,MASTERS[0 if alt else 1],ch,pad+1,a+pad,b+pad,END)
            style(ob,'03' if alt else ('05' if j<=12 else '06' if j<=18 else '07' if j<=26 else '02'),k['path'],k['desc'])
            assert ob.channel==ch and ob.duration==b-a+1 and ob.left_handle==a+pad and ob.right_handle==b+pad+1,(label,a,b,ob.left_handle,ob.right_handle)
    if not raw:
        for q in SCORE:
            label='EN %02d   '%q.n+q.words[:28]
            ob=movie(ed,label,TRACK,4,pad+1,pad+q.a,pad+q.b,END)
            assert ob.channel==4
            style(ob,'01' if q.arc else '04',INFO/'积木英文'/'英文积木字模.blend',q.words)
            ob['飞字']=str(q.arc or '').strip()
        ed.channels[4].mute=True
    if full:
        sound(ed,AUDIO/'overture_final.wav','嘿，看这！ ·  对白与拟音',1,5,NHEAD)
        sound(ed,AUDIO/'epilogue_final.wav','下一块积木  ·  同一位法师',OUTRO+1,5,SIGNAL_AT)
        sound(ed,SIGN_SOUND,'星印重现  ·  魔法音效',SIGNAL_AT+1,5,TOTAL)
        intro=[(a,b,title,find_model(k),desc) for a,b,title,k,desc in EDIT]
        end=[(1,16,'号令山海','02_ascend'),(17,58,'居高临下','06_chant'),(59,70,'桥心相遇','17_chain'),(71,130,'等他点头','18_home'),(131,243,'那一秒',WAIT),(244,323,'一个人的王冠','02_ascend'),(324,389,'每一个人的桥','18_home'),(390,396,'回到人群','18_heal'),(397,NTAIL,'下一块积木',TOWN),(NTAIL+1,NTAIL+N_SIGN,'GPT 6.3 ASTRA · 星印重现',SIGN_BLEND)]
        extra=intro+[(a+OUTRO,b+OUTRO,title,ROOT/'shots'/(k+'.blend') if isinstance(k,str) else k,'尾声') for a,b,title,k in end]
        for i,(a,b,title,k,desc) in enumerate(extra,1):
            s.timeline_markers.new(title,frame=a)
            ob=movie(ed,'序  '+title if a<END else '跋  '+title,FILM,2,1,a,b,TOTAL)
            assert ob.channel==2,(title,a,b,ob.channel,ob.left_handle,ob.right_handle)
            style(ob,'08' if a<END else '09',k,desc)
            if a in (410,455):
                ob['远景三维']=rel(CITY)
                ob['远景帧号']='王都工程帧号等于电影帧号加 5227。第 423 帧起看见门后的远景。'
        ed.channels[5].lock=True
    ed.channels[1].lock=True;ed.active_strip=None
    s.frame_set(1)
    print('EDIT',s.name,len(ed.strips),len(s.timeline_markers),s.render.filepath,flush=True)
def save():
    references()
    bpy.context.preferences.filepaths.save_version=0
    primary=bpy.context.scene
    for idx in [3,2]:
        s=bpy.data.scenes.new(f'0{idx}');s.use_fake_user=True;setup(s,idx)
    setup(primary,1)
    for snd in bpy.data.sounds:
        if snd.users>0:
            if not snd.packed_file:snd.pack()
            assert snd.packed_file and snd.packed_file.size==Path(bpy.path.abspath(snd.filepath)).stat().st_size
            print('EMBEDDED',snd.name,snd.packed_file.size,flush=True)
    text=bpy.data.texts.new('先读我.txt')
    text.write("""最后一块金砖  /  3840 × 2160  /  24 fps
电影版从白袍法师的脚步开始，前 22 秒只有人声与拟音。片头、MV、片尾可以分别剪辑。第 529 帧是原曲第一帧。原曲、片头、片尾和黑幕落款的立体声音效已嵌入。落款从 7044 帧开始，第 7050 帧文字、标志、魔法光点和音效同时出现。
纯 MV 保留 36 段剪辑。第二轨是无字底片，第三轨是八段立体飞字。第四轨是 44 条英文歌词，默认静音。只播第二轨即可无字，播第二、四轨可看全英文。
前两条时间线使用同目录 00、01、02 和 05 的成片，复制工程时请保留这些文件。对白和拟音的独立文件放在工程资料里。
第三条时间线使用项目 work/large_format 里的全部相机渲染，保留同样的时间码。没有做最终调色、叠化、闪白与渐隐，适合修改模型后替换。
每个视频条带的自定义属性记有对应三维工程。工程资料下的可编辑三维文件夹收齐了片头、正片、替换画面和片尾。建议另存副本后编辑。
""".replace('第 529 帧',f'第 {NHEAD+1} 帧'))
    for area in bpy.context.screen.areas:
        if area.type!='SEQUENCE_EDITOR':continue
        space=area.spaces.active
        region=next((r for r in area.regions if r.type=='WINDOW'),None)
        if not region:continue
        with bpy.context.temp_override(window=bpy.context.window,area=area,region=region):
            if space.view_type=='SEQUENCER':
                if hasattr(space,'show_region_channels'):space.show_region_channels=True
                if hasattr(space,'show_markers'):space.show_markers=True
                if bpy.ops.sequencer.view_all.poll():bpy.ops.sequencer.view_all()
            elif space.view_type=='PREVIEW' and not bpy.app.background:
                if bpy.ops.sequencer.view_all_preview.poll():bpy.ops.sequencer.view_all_preview()
    target=EDITOR.with_suffix('.stage.blend')
    bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True,relative_remap=False)
    bpy.ops.file.make_paths_relative();bpy.ops.wm.save_mainfile(compress=True)
    assert target.is_file()
    target.replace(EDITOR)
    print('CONFORM SAVED',EDITOR,flush=True)
if __name__=='__main__':save()
