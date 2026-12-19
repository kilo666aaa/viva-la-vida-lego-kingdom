"""Direct the wizard against an actual continuous Mandarin performance.

A slate contains measured source ranges in seconds. The pauses between cues
are editorial. Within each cue use the recorded rhythm, with optional small
pitch-preserving speed corrections. No TTS or network access at mix time.
"""
from resonance import S,ROOT,Stage,ff,readwav,write
from gate_timing import GATE
from pathlib import Path
import os,json,hashlib,sys,subprocess,math
import numpy as np
D=ROOT/'work'/'gate'
C=D/'casting'
TAKES=C/'takes'
SELECTED=D/'performance.json'
WORDS=['嘿，看这！','我用 GPT 六点三 Astra 做了一个音乐 MV。','所有场景都是有真实建模的。','请大家慢慢欣赏吧。']
PROC=('highpass=f=68:p=2,equalizer=f=285:width_type=q:width=1.05:g=-0.58,'
      'equalizer=f=3100:width_type=q:width=1.15:g=0.55')
def fil(a,filters):
    cli=[ff,'-hide_banner','-nostdin','-v','error','-xerror','-f','f32le','-ar',str(S),'-ac','1','-i','pipe:0','-af',filters,
        '-ar',str(S),'-ac','1','-f','f32le','pipe:1']
    return np.frombuffer(subprocess.check_output(cli,input=np.ascontiguousarray(a,dtype='<f4').tobytes()),dtype='<f4').astype(np.float64)
def db(x):return 20.*np.log10(np.maximum(x,1.e-9))
def rms(a):return np.mean(a*a)**.5 if len(a)>0 else 0.
def info(a,dt=.01):
    chunk=round(S*dt)
    blocks=np.pad(a,(0,-len(a)%chunk)).reshape(-1,chunk)
    return np.sqrt(np.mean(np.square(blocks),axis=1))
def runs(v,dt=.01):
    edges=np.flatnonzero(np.diff(np.r_[0,np.uint8(v),0]))
    return np.float64(edges.reshape((-1,2)))*dt
def timeline(a,threshold=-37.5):
    r=info(a)
    threshold+=min(0,float(db(np.percentile(r,94)))+16)
    small=runs(db(r)<threshold)
    intervals=[(round(u,3),round(v,3)) for u,v in small if v-u>.083]
    return np.round(intervals,3).tolist()
def normalized(a):
    peak=np.max(np.abs(a))
    assert peak>.0002
    windows=info(a,.04)
    pct=np.percentile(windows,93)
    voice=windows[windows>pct*.25]
    gain=min(.885/peak,.167/rms(voice)) # preserve transient range when comparing timbres
    return a*gain
def listen(key):
    p=TAKES/(key+'.wav')
    raw=readwav(p,True)[:,0].astype(np.float64)
    dry=normalized(raw)
    pauses=timeline(dry)
    print(key,'s',round(len(raw)/S,4),'recorded peak / level',round(db(np.max(np.abs(raw))),1),round(db(rms(raw)),1),'Pauses',pauses)
    write(C/(key+'-listen.wav'),dry[:,None])
    # Readable timeline with a 10-ms envelope and 100-ms grid.
    with (C/(key+'-timing.txt')).open('w',encoding='utf8') as f:
        env=db(info(dry))
        for i in range(0,len(env),100):
            chars=' .:-=+*#%@'
            seq=''.join(chars[max(0,min(9,int((v+43)/4)))] for v in env[i:i+100])
            f.write(f'{i//100:2d}  '+'|'.join(seq[j:j+10] for j in range(0,100,10))+'\n')
def interpolate_visemes(segment,words,level_ref):
    # Vowel height follows the acoustic envelope. Closures, rounding and
    # release are timed against manually measured syllables of the chosen take.
    a=segment
    mm=len(segment)/S
    ctr=[];height=[];rounding=[];times=[];gaps=[]
    for token,st,ln in words:
        st,ln=float(st),float(ln)
        shape,scale=.28,.86
        if token in ('我','用','所','有','做','都','模','音樂','乐','真','音','六','用'):shape,scale=.72,.90
        if token in ('嘿','看','三','大','家','吧','慢','啊','Astra','A','As','tra'):shape,scale=.14,1.042
        if token in ('T','P','G','GPT','欣','请','实','景','V','是','的','一'):shape,scale=.12,.696
        if token in ('这','个','赏','建','场','的','了','乐'):shape,scale=.31,.868
        if token in ('慢','模','吧','P','M','MV'):gaps.append(st+.014)
        if token in ('MV','M'):shape,scale=.22,.814
        times.append(st+ln*.49);rounding.append(shape);height.append(scale)
    n=math.ceil(mm*24)
    levels=[];mean=[];rounds=[]
    for frame in range(n+1):
        # Lead the centre of the syllable by a fraction of a frame.
        t=(frame+.77)/24
        sample=a[max(0,round((t-.033)*S)):round((t+.033)*S)]
        level=rms(sample)
        level=max(0,(level-.0075)/max(.064,level_ref-.0075))
        value=min(1,level**.66)*np.interp(t,times,height)
        # Softer sibilants have a strong noise floor but a nearly closed jaw.
        if len(sample)>40:
            diff=rms(np.diff(sample))/(rms(sample)+1.e-6)
            value*=1-.50*np.clip((diff-.362)/.492,0,1)
        for p in gaps:value*=1-.899*np.exp(-((t-p)/.037)**2)
        levels.append(value);mean.append(t);rounds.append(np.interp(t,times,rounding))
    levels=np.convolve(levels,[.128,.767,.105],'same')
    return [[round(float(min(1,u)),5),round(float(v),5)] for u,v in zip(levels,rounds)]
def loadscore(score):
    if not isinstance(score,dict):score=json.loads(Path(score).read_text('utf8'))
    return score
def cast_perspective(dry,frame):
    # The direct voice loses a little presence as he turns to the gate.
    # The transform is driven by camera reverses in the same 24 fps clock.
    t=frame+np.arange(len(dry))*(24./S)
    facing=np.interp(t,[1,147,158,177,188,189,248,258,259,266,310,321],
                        [0,0,.13,.65,.77,1.,1.,.79,.28,0,0,.59])
    if float(np.max(facing))<.001:return dry
    facing=facing*facing*(3-2*facing)
    softer=fil(dry,'highshelf=f=3500:width_type=q:width=.776:g=-1.63')
    assert len(softer)==len(dry)
    return dry+facing*(softer*.978-dry)
def inhale_gain(row):
    """Optional clip gain on the inhale only, unity *before* the first syllable.
    Endpoints are absolute seconds in the take, not time in the film."""
    low,high=(round(t*S) for t in row['range'])
    curve=np.ones(high-low,dtype=np.float64)
    if 'inhale' not in row:return curve
    start,release,level=row['inhale']
    a,b=round(start*S)-low,round(release*S)-low
    assert 0<=a<b<=len(curve) and -22<=level<=0
    assert release<=row['spans'][0][1]
    x=np.linspace(0.,np.pi,b-a,endpoint=False)
    curve[:a]=10**(level/20)
    curve[a:b]=10**((level/40)*(1.+np.cos(x)))
    return curve
def score_mix(score,save=False):
    score=loadscore(score)
    straight=score.get('direct',False)
    if straight:
        assert score.get('filter','anull')=='anull'
        assert all(row.get('tempo',1.)==1. for row in score['cues'])
    stage=Stage(GATE/24,988)
    rec=[];entry={};clips={};last=0;raws={}
    for row in score['cues']:
        name=row.get('take',score['take']);path=TAKES/(name+'.wav')
        sh=hashlib.sha256(path.read_bytes()).hexdigest()
        assert score['digests'][name]==sh
        meta=json.loads(path.with_suffix('.json').read_text('utf8'))
        assert sh==meta['sha256']
        if name not in raws:
            raws[name]=readwav(path,True,'anull' if straight else score.get('filter',PROC))[:,0].astype(np.float64)
        lo,hi=row['range'];off=row['frame']-1
        assert 0<=lo<hi<=len(raws[name])/S+.0001
        segment=raws[name][round(lo*S):round(hi*S)].copy()
        if 'inhale' in row:segment*=inhale_gain(row)
        # Protect both ends without clipping aspirates or final consonants.
        w=round(.009*S)
        segment[:w]*=np.sin(np.linspace(0,np.pi/2,w))**2
        segment[-w:]*=np.cos(np.linspace(0,np.pi/2,w))**2
        tempo=row.get('tempo',1.0)
        assert .875<=tempo<=1.125
        if abs(tempo-1.)>1.e-4:
            segment=fil(segment,'rubberband=tempo=%.7f:pitch=1:transients=mixed:detector=soft:window=long:formant=preserved:channels=together'%tempo)
        assert off/24>=last-.002,(row,last)
        last=off/24+len(segment)/S
        idx=len(rec)
        clips[idx]=(meta,off,segment,row,name,lo,hi,tempo,sh)
        rec.append(None)
    assert len(clips)==len(WORDS) and last<321/24
    complete=np.concatenate([s[2] for s in clips.values()])
    energy=info(complete,.05)
    level=rms(energy[energy>.25*np.percentile(energy,94)])
    assert level>.003
    calibrate=.17/level
    for idx,(meta,off,segment,row,name,lo,hi,tempo,sh) in clips.items():
        energy=info(segment,.05)
        clip_level=rms(energy[energy>.25*np.percentile(energy,94)])
        adjust=np.clip((level/clip_level)**.62,.83,1.33)
        gain=calibrate*adjust*10**(row.get('trim_db',0.)/20)
        if straight:
            # Camera sync follows the user's chosen performance. The centre channel is
            # an exact gain copy between the anti-click fades. No voice conversion.
            gain=min(gain,.824/(max(abs(segment))+1e-12))
            dry=segment*gain
            panning=row.get('pan',[.01,-.052,-.094,.011][idx])
            stage.put('voice',off/24,dry,1,panning,0.)
        else:
            dry=segment*gain
            dry=fil(dry,'acompressor=threshold=0.243:ratio=2.05:attack=6:release=72:knee=1.8:makeup=1.062')
            hot=np.abs(dry)>.644
            dry[hot]=np.sign(dry[hot])*(.644+.201*np.tanh((np.abs(dry[hot])-.644)/.201))
            if score.get('use_perspective',True):dry=cast_perspective(dry,off+1)
            stage.put('voice',off/24,dry,1,row.get('pan',[.014,-.079,-.123,.012][idx]),row.get('send',[.052,.046,.105,.043][idx]))
        marks=row['spans']
        words=[]
        for token,start,stop in marks:
            a=max(0,(start-lo)/tempo);b=min((stop-lo)/tempo,len(dry)/S)
            assert 0<=a<b,(lo,hi,token,start,stop)
            words.append([token,round(a,5),round(b-a,5)])
        plain=lambda s:''.join(ch for ch in s if ch.isalnum()).lower()
        assert plain(''.join(w[0] for w in words))==plain(WORDS[idx]),words
        animated=interpolate_visemes(dry,words,np.clip(np.percentile(info(dry),90),.139,.235))
        for step,pair in enumerate(animated):entry[off+1+step]=pair
        rec[idx]=dict(id=name+'-'+str(idx+1),frame_zero_based=off,spoken=WORDS[idx],speaker=score['credit'],
                 last_word_s=round(sum(words[-1][1:]),5),peak=float(max(abs(segment))),input_rms=float(clip_level),
                 words=words,source_range_s=[lo,hi],original_sha256=sh,engine=meta.get('model',meta['engine']),
                 direct=straight,inhale=row.get('inhale'),original_download_sha256=meta.get('original_file_sha256'),
                 tempo=tempo,adjust_db=round(float(db(gain)),3),max_output=round(float(max(abs(dry))),4))
    stage.room()
    x=stage.tracks['voice']+stage.tracks['echo']
    assert abs(x).max()<.966 and np.isfinite(x).all()
    if save:
        write(D/'spoken.wav',x)
        (D/'mouth.json').write_text(json.dumps(entry,separators=(',',':')),encoding='utf8')
        (D/'lines.json').write_text(json.dumps(rec,ensure_ascii=False,indent=1),encoding='utf8')
    return x,rec,entry
def screen(p):
    score=loadscore(p);x,rec,entry=score_mix(score)
    name=score['take']
    write(C/(name+'-rehearsal.wav'),x[:round(13.6*S)])
    (C/(name+'-sync.json')).write_text(json.dumps(dict(records=rec,visemes=entry),indent=1,ensure_ascii=False),'utf8')
    print('DIALOGUE',[(r['spoken'],round(r['frame_zero_based']/24+r['words'][0][1],3),round(r['frame_zero_based']/24+r['last_word_s'],3)) for r in rec])
    print('AUDIO',round(float(db(rms(x[:round(13.55*S)]))),2),'dB rms, peak',round(float(db(abs(x).max())),2))
if __name__=='__main__':
    for key in sys.argv[1:]:
        if key.endswith('.json'):screen(key)
        else:listen(key)
