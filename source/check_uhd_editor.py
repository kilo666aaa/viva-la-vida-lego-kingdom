"""Re-open the UHD edit and prove source links, time codes, channel switching and actual VSE decoding."""
from pathlib import Path
import bpy,sys,json,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
from uhd_editor import *
folder=ROOT/'work'/'check_4k'
folder.mkdir(exist_ok=True)
def locate(p):
    assert p.startswith('//'),p
    x=Path(os.path.normpath(bpy.path.abspath(p)))
    assert x.exists(),x
    return x
def test(s,idx):
    full=idx==1;raw=idx==3
    end=TOTAL if full else END
    offset=NHEAD if full else 0
    assert (s.frame_start,s.frame_end,s.render.fps,s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage)==(1,end,24,3840,2160,100)
    assert len(s.timeline_markers)==(54 if full else 36)
    assert s.use_audio and s.render.use_sequencer
    ed=s.sequence_editor
    tracks={k:sorted([x for x in ed.strips if x.channel==k],key=lambda x:x.left_handle) for k in range(1,6)}
    assert len(tracks[1])==1 and len(tracks[2])==(54 if full else 36) and len(tracks[3])==8
    assert len(tracks[4])==(0 if raw else 44) and len(tracks[5])==(3 if full else 0)
    assert ed.channels[1].lock and not ed.channels[1].mute and not ed.channels[2].mute and not ed.channels[3].mute
    if not raw:assert ed.channels[4].mute
    assert locate(tracks[1][0].sound.filepath)==MUSIC and tracks[1][0].left_handle==1+offset and tracks[1][0].right_handle==END+1+offset
    for sound_strip in tracks[1]+tracks[5]:
        sound=sound_strip.sound;src=locate(sound.filepath)
        assert sound.packed_file and sound.packed_file.size==src.stat().st_size
    assert tracks[2][0].left_handle==1 and tracks[2][-1].right_handle==end+1
    assert all(a.right_handle==b.left_handle for a,b in zip(tracks[2],tracks[2][1:]))
    checked=0
    for ch in (2,3,4):
        for ob in tracks[ch]:
            assert not ob.mute and ob.blend_type=='REPLACE'
            assert locate(ob['三维工程']).suffix=='.blend'
            for tag in ('前景三维','远景三维','背景三维'):
                if tag in ob:assert locate(ob[tag]).suffix=='.blend'
            if raw:
                source=locate(ob.directory)
                assert source.parent in [PLATES/'lyric',PLATES/'clean']
                for k,el in enumerate(ob.elements,int(ob.left_handle)):
                    assert el.filename==f'f{k:04d}.png' and png_ok(source/el.filename),el.filename
                    checked+=1
            else:
                p=locate(ob.filepath)
                cover=ob.left_handle<=offset or ob.left_handle>offset+END
                assert p==(FILM if cover else {2:MASTERS[1],3:MASTERS[0],4:TRACK}[ch]),(p,ch,ob.name)
                assert ob.content_start==(1 if cover else offset+1)
                checked+=1
    if raw:assert checked==6396
    for alt in (False,True):
        pk=[o for o in tracks[2+int(alt)] if offset<o.left_handle<=offset+END]
        for o,k in zip(pk,reels(alt),strict=True):
            assert o.left_handle==k['a']+offset and o.right_handle==k['b']+offset+1 and locate(o['三维工程'])==editable(k['path'])
    for o,q in zip(tracks[4],SCORE if not raw else [],strict=True):
        assert o.left_handle==q.a+offset and o.right_handle==q.b+offset+1 and o['内容']==q.words
    result=dict(scene=s.name,frames=end,markers=len(s.timeline_markers),strips=len(ed.strips),checked_sources=checked,stills=[])
    print('CHECKED',result,flush=True)
    bpy.context.window.scene=s
    if not raw:
        dst=folder/f's{idx}_mix.flac'
        print('MIXDOWN',bpy.ops.sound.mixdown(filepath=str(dst),check_existing=False,container='FLAC',codec='FLAC',channels='STEREO',format='S16',mixrate=44100),flush=True)
        assert dst.is_file()
    s.render.image_settings.media_type='IMAGE';s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=10
    s.render.use_overwrite=True;s.render.dither_intensity=0
    plan=[(offset+371,3),(offset+5278,3),(offset+5278,2),(offset+5744,2)]
    if not raw:plan.extend([(offset+371,4),(offset+5322,4),(offset+2849,2),(offset+751,2)])
    if full:plan.extend([(t,2) for t in [13,44,108,209,240,270,352,380,410,430,478,NHEAD,NHEAD+1,OUTRO+12,OUTRO+192,OUTRO+621,SIGNAL_AT+3,SIGNAL_AT+7,SIGNAL_AT+13,SIGNAL_AT+31,SIGNAL_AT+57,SIGNAL_AT+83]])
    for at,ch in plan:
        ed.channels[3].mute=ch!=3
        if not raw:ed.channels[4].mute=ch!=4
        s.frame_set(at)
        name=f's{idx}_ch{ch}_{at:04d}.png'
        s.render.filepath=str(folder/name)
        bpy.ops.render.render(write_still=True,scene=s.name)
        assert png_ok(folder/name),name
        result['stills'].append([name,ch,at])
    return result
def main():
    bpy.ops.wm.open_mainfile(filepath=str(EDITOR),use_scripts=False,load_ui=True)
    assert Path(bpy.data.filepath)==EDITOR and bpy.context.scene.name.startswith('01') and len(bpy.data.scenes)==3
    data=[test(s,i) for i,s in enumerate(sorted(bpy.data.scenes,key=lambda s:s.name),1)]
    (QC/'剪辑工程复开.json').write_text(json.dumps(data,ensure_ascii=False,indent=1),encoding='utf-8')
    print('REOPENED UHD OK',flush=True)
if __name__=='__main__':main()

