"""Introduction, the user's complete recording and the original epilogue.
The audio clock has one hard boundary. The recording is first read in assemble()."""
from resonance import *
from gate_timing import INTRO_A,GATE
from gate_audio import make_mix,fit,strength
from uhd_book import DEST,INFO
import hashlib
N_HEAD=GATE
N_CALL=INTRO_A
N_TAIL=720
def savefloat(path,x):
    q=[ff,'-y','-v','error','-xerror','-f','f32le','-ar',str(S),'-ac','2','-i','pipe:0','-c:a','pcm_f32le',str(path)]
    subprocess.run(q,input=np.float32(x).tobytes(),check=True)
def tail():
    from coda_performance import commit
    return commit()
def digest(x):return hashlib.sha256(np.ascontiguousarray(x,dtype='<f4')).hexdigest()
def assemble(x,y):
    song=readwav(MUSIC,False);first=round((N_HEAD+END)/24*S)
    out=np.zeros((first+len(y),2),np.float32)
    out[:len(x)]=x;out[len(x):len(x)+len(song)]=song;out[first:]=y
    assert len(x)==S*N_HEAD/24 and len(y)==S*N_TAIL/24 and first>=len(x)+len(song)
    assert np.array_equal(out[len(x):len(x)+len(song)],song)
    dest=P/'assembled.wav'
    savefloat(dest,out)
    decoded=readwav(dest,False)
    assert np.array_equal(decoded,out)
    assert not decoded[len(x)-round(S*.125):len(x)].any()
    # The film edit is float32. WAV stems correspond to 16-bit print masters.
    v=readwav(A/'overture_voice.wav',False);e=readwav(A/'overture_stage.wav',False)
    residue=np.abs(fit(np.float64(v)+np.float64(e))-decoded[:len(x)])
    assert np.max(residue)<.000115
    assert digest(song)==digest(decoded[len(x):len(x)+len(song)])
    stats=dict(intro_frames=N_HEAD,intro_seconds=N_HEAD/24,first_music_frame=N_HEAD+1,first_music_sample=len(x),sample_rate=S,
        music_samples=len(song),music_duration_s=len(song)/S,last_exclusive=len(x)+len(song),tail_start=first,pcm_duration_s=len(out)/S,
        intro_score_tracks=0,voice_and_effects_only=True,voice_effects_sum_max_error=float(np.max(residue)),
        intro_silent_tail_samples=round(S*.125),unchanged_music_float32=True,source_pcm_sha256=digest(song),
        film_music_pcm_sha256=digest(decoded[len(x):len(x)+len(song)]),intro_pcm_sha256=digest(decoded[:len(x)]),
        film_pcm_sha256=digest(decoded),boundaries_are_zero_based_samples=True)
    (QC/'片头无配乐与正片入点.json').write_text(json.dumps(stats,indent=1,ensure_ascii=False),encoding='utf8')
    print('MUSIC LIMITS [samples]',len(x),len(x)+len(song),first,len(out),'duration',len(out)/S,flush=True)
    print('INTRO CHECK',stats,flush=True)
if __name__=='__main__':
    x=make_mix()
    if 'head' not in sys.argv:assemble(x,tail())

