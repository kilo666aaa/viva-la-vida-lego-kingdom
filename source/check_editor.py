"""Open the saved edit, check every reference and render the actual Blender timeline in both modes."""
import bpy,sys,json,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from book import END,EDITOR,ROOT,CHECK,MUSIC,BRANCHES,reels
folder=ROOT/'work'/'editor_check'
folder.mkdir(exist_ok=True,parents=True)
assert Path(bpy.data.filepath).name==EDITOR
assert bpy.context.scene.name.startswith('01')
assert len(bpy.data.scenes)==2
print('Layout',[(a.type,a.spaces.active.view_type) for a in bpy.context.screen.areas if a.type=='SEQUENCE_EDITOR'],flush=True)
report={}
def reference(p):
    assert p.startswith('//'),p
    q=Path(os.path.normpath(bpy.path.abspath(p)))
    assert q.exists(),q
    return q
for s in sorted(bpy.data.scenes,key=lambda x:x.name):
    image=s.name.startswith('02')
    assert (s.frame_start,s.frame_end,s.render.fps,s.render.resolution_x,s.render.resolution_y)==(1,END,24,1920,1080)
    assert len(s.timeline_markers)==36 and s.use_audio and s.render.use_sequencer
    ed=s.sequence_editor
    assert len(ed.strips)==45
    au=next(ob for ob in ed.strips if ob.type=='SOUND')
    assert reference(au.sound.filepath)==MUSIC and au.left_handle==1
    assert au.sound.packed_file and au.sound.packed_file.size==MUSIC.stat().st_size
    verified=0;cnt=0
    for v in (False,True):
        channel=3 if v else 2
        ks=list(reels(v))
        strips=sorted([ob for ob in ed.strips if ob.channel==channel],key=lambda k:k.left_handle)
        assert len(strips)==len(ks)
        assert not ed.channels[channel].mute
        for ob,k in zip(strips,ks):
            assert not ob.mute
            assert ob.left_handle==k['a'] and ob.right_handle==k['b']+1 and ob.blend_type=='REPLACE'
            assert reference(ob['三维工程'])==k['path']
            if image:
                base=reference(ob.directory)
                assert base.name==k['code']
                assert len(ob.elements)==k['b']-k['a']+1
                for i,el in enumerate(ob.elements,k['a']):
                    assert el.filename==f'f{i:04d}.png' and (base/el.filename).is_file()
                    verified+=1
            else:
                p=reference(ob.filepath)
                assert p.name==BRANCHES[0 if v else 1] and ob.content_start==1
                verified+=1
            cnt+=1
    print('VERIFIED',s.name,cnt,verified,au.sound.filepath,au.duration,flush=True)
    report[s.name]={'frame_range':[s.frame_start,s.frame_end],'fps':s.render.fps,'source_segments':cnt,'verified_media':verified,'music':au.sound.filepath,'embedded_flac_bytes':au.sound.packed_file.size,'music_length_rounded_to_frames':au.duration,'markers':len(s.timeline_markers),'stills':[]}
    # Render tests are in memory only, never save test settings back into the .blend.
    s.render.image_settings.media_type='IMAGE';s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=6
    s.render.dither_intensity=0
    bpy.context.window.scene=s
    if not image:
        dest=folder/'vse_mix.flac'
        print('mixdown',bpy.ops.sound.mixdown(filepath=str(dest),check_existing=False,container='FLAC',codec='FLAC',channels='STEREO',format='S16',mixrate=44100),flush=True)
        assert dest.is_file()
    for f,mute in [(371,False),(5278,False),(5278,True),(5398,False),(5556,False),(5744,False)]+([] if image else [(21,False),(442,False),(443,False),(754,False),(2012,False),(2628,False),(4750,False),(5793,False)]):
        ed.channels[3].mute=mute
        s.frame_set(f)
        txt=f"{'raw' if image else 'cut'}_{'clean' if mute else 'verse'}_{f:04d}"
        s.render.filepath=str(folder/(txt+'.png'))
        bpy.ops.render.render(write_still=True,scene=s.name)
        assert Path(s.render.filepath).is_file()
        report[s.name]['stills'].append(txt)
(CHECK/'剪辑工程复开.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('SAVED EDIT CHECK OK',flush=True)

