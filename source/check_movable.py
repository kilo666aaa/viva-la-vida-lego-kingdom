"""Open just the four movie files and the edit from an otherwise isolated two-level folder.
All test media are read-only to this script. No default output or scene file is resaved.
"""
from pathlib import Path
import bpy,sys,hashlib,os,json,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from uhd_editor import *
workspace=ROOT/'work'/'check_4k'
def digest(p):
    with p.open('rb') as g:return hashlib.file_digest(g,'sha256').hexdigest()
def norm(path):
    assert path.startswith('//'),path
    return Path(os.path.normpath(bpy.path.abspath(path)))
def run():
    trial=workspace/'portability'/str(time.time_ns())/'媒体'/'剪辑'
    trial.mkdir(parents=True,exist_ok=False)
    for p in [*MASTERS,TRACK,EDITOR,FILM]:
        os.link(p,trial/p.name)
    bpy.ops.wm.open_mainfile(filepath=str(trial/EDITOR.name),load_ui=True,use_scripts=False)
    assert len(list(trial.iterdir()))==5
    out=dict(staging=str(trial.relative_to(workspace)),editor=EDITOR.name,content_sha256=digest(EDITOR),raw_present=False,test_method='Isolated directory, local hard links, no raw frames or audio folder',scenes=[])
    assert not (trial.parents[1]/'audio').exists() and not (trial.parents[1]/'work').exists()
    scenes=sorted(bpy.data.scenes,key=lambda s:s.name)
    for idx,s in enumerate(scenes[:2],1):
        bpy.context.window.scene=s
        ed=s.sequence_editor
        movies=[st for st in ed.strips if st.type=='MOVIE']
        sounds=[st for st in ed.strips if st.type=='SOUND']
        for st in movies:
            p=norm(st.filepath)
            assert p.is_file() and p.parent==trial,p
        for st in sounds:
            assert not norm(st.sound.filepath).is_file()
            assert st.sound.packed_file and st.sound.packed_file.size>100_000
        mix=workspace/f'moved{idx}.flac'
        bpy.ops.sound.mixdown(filepath=str(mix),check_existing=False,container='FLAC',codec='FLAC',channels='STEREO',format='S16',mixrate=44100)
        s.render.image_settings.media_type='IMAGE';s.render.image_settings.file_format='PNG'
        s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=10;s.render.use_overwrite=True;s.render.dither_intensity=0
        checks=[]
        pad=NHEAD if idx==1 else 0
        tasks=[(371+pad,3),(371+pad,4),(2849+pad,2)]
        if idx==1:tasks+=[(44,2),(240,2),(OUTRO+621,2),(SIGNAL_AT+13,2),(SIGNAL_AT+31,2)]
        for f,ch in tasks:
            ed.channels[3].mute=ch!=3;ed.channels[4].mute=ch!=4
            s.frame_set(f)
            reference=workspace/f's{idx}_ch{ch}_{f:04d}.png'
            tmp=workspace/('moved_'+reference.name)
            s.render.filepath=str(tmp)
            bpy.ops.render.render(write_still=True,scene=s.name)
            assert png_ok(tmp)
            checks.append([reference.name,tmp.name])
        out['scenes'].append(dict(index=idx,movies=len(movies),packed_tracks=len(sounds),stills=checks))
        print('MOVE',s.name,len(movies),len(sounds),len(checks),flush=True)
    (workspace/'moved.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),encoding='utf8')
if __name__=='__main__':run()

