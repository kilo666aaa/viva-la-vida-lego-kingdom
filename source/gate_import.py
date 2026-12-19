"""Bring a finished read into the project from a normal audio export.
No voice modelling or cloning. Preserve the download bit-for-bit and an
unprocessed mono PCM copy on the 44.1 kHz edit clock. No upload.
"""
from gate_casting import *
from cut import probe
import argparse,shutil,re
def import_audio(source,name,credit,link='',private_test=False):
    if not re.fullmatch('[A-Za-z0-9_-]{1,40}',name):raise ValueError(name)
    p=Path(source).resolve(strict=True)
    assert p.is_file() and p.stat().st_size<1024**3
    fp=digest(p)
    location=C/'originals'/(fp[:16]+p.suffix.lower())
    location.parent.mkdir(exist_ok=True);TAKES.mkdir(exist_ok=True)
    if not location.exists():shutil.copyfile(p,location)
    assert digest(location)==fp
    settings=json.loads(subprocess.check_output([probe,'-v','error','-select_streams','a:0','-show_entries','stream=sample_rate,channels,codec_name,start_time,duration','-of','json',str(location)]))['streams'][0]
    out=TAKES/(name+'.wav');meta=out.with_suffix('.json')
    if out.exists():
        assert json.loads(meta.read_text('utf8'))['original_file_sha256']==fp, 'Different take already uses this name'
    else:
        subprocess.run([ff,'-v','error','-xerror','-nostdin','-n','-i',str(location),'-map','0:a:0','-map_metadata','-1','-vn','-ar',str(S),'-ac','1','-c:a','pcm_f32le',str(out)],check=True)
    direct=readwav(location,True)
    src=readwav(out,True)
    assert src.shape==direct.shape and len(src)>.25*S and np.max(np.abs(src-direct))<1e-6
    assert np.isfinite(src).all() and np.max(abs(src))>.001
    fields=dict(engine=credit,model=credit,original_file_sha256=fp,public_model=link,
        original_name=location.name,sha256=digest(out),input=settings,channels=1,rate=S,
        samples=len(src),duration=len(src)/S,tempo=1.0,voice_conversion=False,
        sample_peak_db=float(db(np.max(abs(src)))),tested_only=private_test)
    meta.write_text(json.dumps(fields,ensure_ascii=False,indent=1),'utf8')
    print('AUDIO INGESTED',name,credit,settings,round(len(src)/S,3),fp,flush=True)
    listen(name)
def straight_copy(score,voice,rec):
    """Check edits on the dialogue stem before it is added to the effects."""
    assert score.get('direct',False)
    checks=[]
    for item,row in zip(rec,score['cues'],strict=True):
        inp=TAKES/(row.get('take',score['take'])+'.wav')
        lo,hi=(round(v*S) for v in row['range'])
        start=round((row['frame']-1)*S/24)
        src=readwav(inp,True)[lo:hi,0].astype(np.float64)
        # Only the boundary de-click and pre-speech inhale have programmed envelopes.
        env=inhale_gain(row)
        voiced_first=round(row['spans'][0][1]*S)-lo
        voiced_last=round(row['spans'][-1][2]*S)-lo
        assert min(env[voiced_first:voiced_last])==1 and max(env)==1
        assert voiced_first>=round(.009*S) and len(env)-voiced_last>=round(.009*S)
        src*=env
        skip=round(.009*S)
        y=np.float64(voice[start:start+hi-lo][skip:-skip]);x=src[skip:-skip]
        ch=[]
        for channel in range(2):
            gain=float(np.sum(x*y[:,channel])/np.sum(x*x))
            e=y[:,channel]-gain*x
            ch.append(dict(scale=round(gain,7),error=float(max(abs(e))),correlation=round(float(np.corrcoef(y[:,channel],x)[0,1]),9)))
            assert max(abs(e))<2.e-6 and ch[-1]['correlation']>.999999
        checks.append(dict(line=item['spoken'],input_sha256=digest(inp),compared_samples=len(x),channels=ch,inhale_dB=row.get("inhale",[0,0,0])[-1],spoken_envelope_unity=True))
    return dict(performance_unstretched=True,input_rate=S,pitch_shift=0,edge_fade_samples=round(.009*S),cues=checks)
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('audio');cli.add_argument('name');cli.add_argument('credit');cli.add_argument('--link',default='')
    p=cli.parse_args()
    import_audio(p.audio,p.name,p.credit,p.link)

