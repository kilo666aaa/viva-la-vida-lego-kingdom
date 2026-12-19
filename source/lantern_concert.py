"""Record the original 'Bridge Stone' cues with a sampled chamber orchestra.
The instruments are single notes from Versilian Studios Community Edition under CC0.
No part of the reference song or narration is used in this cut. 44.1kHz stereo.
"""
import numpy as np, wave, os, json, hashlib, time, sys, csv, math, struct, shutil
from functools import lru_cache
from collections import defaultdict
from lantern_players import B,BANK,ART,REV,REPO
import lantern_music as composer
from lantern_music import S,Stage,clock,taper,fade,write,DUR,TEMP,hall,pi
CUES=B/'concert'
PRINT=B/'solo_mix'
PRINT.mkdir(exist_ok=True)
CUES.mkdir(exist_ok=True)
DB=json.loads((B/'players.json').read_text(encoding='utf8'))
SECTIONS=defaultdict(list)
USED=set()
events=[]
def root(row):
    n=row['note'];name=row['type']
    if name=='drum':return 69.+12*np.log2([0.,89.7,122.,142.,169.,191.][int(n)]/440.)
    i=12*(int(n[-1])+2)+{'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[n[0]]+('#' in n)
    if name in ('harp','piano'):i-=12
    adjust={'harp':{'D2':-.07,'D4':-.134,'G3':-.088,'B3':-.138,'A4':-.116,'C5':-.108,'E5':-.09}.get(n,0.),'glock':.092,'piano':-.023}.get(name,0.)
    return i+adjust
for ix,row in enumerate(DB):
    if row['type']!='info':SECTIONS[row['type']].append((root(row),ix))
@lru_cache(maxsize=27)
def instrument(idx):
    row=DB[idx]
    p=BANK/row['file']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256']
    with wave.open(str(p),'rb') as w:
        assert w.getframerate()==S and w.getnchannels()==2 and w.getsampwidth() in [2,3]
        buf=w.readframes(w.getnframes())
        if w.getsampwidth()==2:s=np.frombuffer(buf,'<i2').astype('f')/32768.
        else:
            v=np.frombuffer(buf,'u1').reshape(-1,3).astype(np.int32)
            s=((v[:,2]<<24)|(v[:,1]<<16)|(v[:,0]<<8)).astype('f')/2147483648.
    s=s.reshape(-1,2);s=s-s.mean(axis=0)
    # Keep a little of the rosin and breath before the note instead of quantizing the attack.
    shape=np.max(abs(s[:len(s)//95*95]).reshape(-1,95,2),axis=(1,2))
    onset=np.where(shape>.044*shape.max())[0][0]*95
    s=s[max(0,onset-395):]
    each=np.sqrt(np.mean(s[:len(s)//1323*1323].reshape(-1,1323,2)**2,axis=(1,2)))
    level=max(.0003,float(np.quantile(each,.795)),float(each.max())*.679)
    mid=.5*s.mean(axis=1,keepdims=True)
    s=(s*.5+mid)/level
    return np.ascontiguousarray(s.astype('f'))
occurrences=defaultdict(int)
def trigger(g,name,at,n,vol,d,p,attack=.02,off=.16,send=.52,drop=0,style='sustain',variation=.0):
    r=g.rng
    pool=SECTIONS[name]
    base=min(pool,key=lambda pair:abs(pair[0]-n))[0]
    ids=[ix for line,ix in pool if line==base]
    o=occurrences[name,base];idx=ids[o%len(ids)]
    occurrences[name,base]+=1
    USED.add(idx)
    rate=2**((n-base+r.uniform(-.009,.009)*variation)/12.)
    raw=instrument(idx)
    count=min(round(S*d),math.floor((len(raw)-2)/rate))
    if count<100:return
    at=max(0,at)
    slide=np.arange(count)*rate;lo=slide.astype('i')
    mix=(slide-lo).astype('f')[:,None]
    samp=raw[lo]+(raw[lo+1]-raw[lo])*mix
    t=np.arange(count,dtype='f')/S
    u=t/t[-1]
    env=taper(t,min(attack,t[-1]*.37),min(off,t[-1]*.52))
    if style=='sustain':
        env*=.867+.182*np.sin(np.pi*u)**2+.034*np.sin(2*np.pi*1.071*t+r.uniform(-3.14,3.14))
    elif drop:env*=np.exp(-u*drop)
    g.put('score',at,samp*env[:,None],vol,p,send)
    events.append((round(float(at),6),name,round(float(n),4),round(count/S,6),round(float(vol),7),round(float(p),4),round(float(send),4),int(idx),round(float(rate),8)))
def key(g,at,n,vol,l=1.92,p=0,soft=0.,hall=.51):
    main=(at<2.4 or 13.6<at<14.84 or 30.<at<37.8 or 44.69<at<48.3 or at>55.)
    gain=.685 if main else .604
    pulse=vol*gain
    d=min(3.8,l*1.22+.168)
    trigger(g,'piano',at,n,pulse*(.827 if main else .629),d,p*.676,.00135,.256,.517,.454,'strike')
    if n>=52 or n<42:
        trigger(g,'harp',at+.011,n,pulse*(.558 if main else .725),d*.877,.23+p*.581,.00089,.242,.682,.496,'strike')
    if main and n>=71:
        trigger(g,'glock',at+.006,n,.087*vol,1.376,-.26+p*.35,.00131,.303,.724,2.023,'strike')
def box(g,at,n,vol=.052,l=1.3,p=0):
    trigger(g,'glock',at,n,.471*vol,l+.313,p*.7,.00068,.246,.712,.936,'strike')
    trigger(g,'harp',at+.006,n,.3*vol,l,p*.387-.26,.00166,.217,.619,.562,'strike')
def line(g,at,n,length,v,pan=0,kind='bow',accent=0.,rev=.44):
    r=g.rng
    amt=v*r.uniform(.958,1.057)
    if kind=='spic':
        trigger(g,'spiccato',at-.015+r.uniform(-.006,.006),n,amt*.598,length+.077,.245+pan*.39,.00251,.096,.41,.644,'pluck',1)
    elif kind=='brass':
        spot=n>=58
        # The melody is placed on horn, with a quiet answer from the solo woodwinds.
        brass='trombone' if n<49 else 'horn'
        factor=.699 if spot else (.387 if n<39 else .494)
        trigger(g,brass,at-.032+r.uniform(-.009,.009),n,amt*factor,length+.152,(-.204 if spot else .176)+pan*.293,.061 if spot else .147,.23,.61)
        if spot and (at<14 or 39.<at<45 or at>50.):
            trigger(g,'clarinet' if n<68 else 'flute',at+.012,n,amt*.279,length+.08,.232+pan*.12,.047,.148,.485)
        if n<40:trigger(g,'bass',at-.066,n,.413*amt,length+.215,.157,.153,.297,.314)
    elif kind=='reed':
        trigger(g,'clarinet' if n<64 else 'oboe',at-.021,n,amt*.591,length+.135,.04+pan*.58,.053,.154,.55)
        trigger(g,'flute',at+.031,n+12,.229*amt,length,.145,.117,.19,.72)
    else:
        inst='bass' if n<40 else 'cello' if n<54 else 'viola' if n<62 else 'violin'
        pos={'bass':.187,'cello':.331,'viola':.083,'violin':-.449}[inst]
        onset=.317-.179*accent
        is_solo=n>=73
        std=.692 if n<53 else .641
        trigger(g,inst,at-.06+r.uniform(-.022,.019),n,amt*std,length+.108,pos+pan*.319,onset,min(.59,length*.376),.537,variation=1)
        if is_solo:
            trigger(g,'flute',at-.027,n,amt*.456,length+.151,.191,.094,.263,.657)
        if inst=='bass' and length>.47:
            trigger(g,'cello',at-.02,n+12,amt*.363,length+.219,.243,.133,.281,.394)
def skin(g,at,v,f=89,d=.637,p=0):
    n=69.+12.*np.log2(f/440.)
    trigger(g,'drum',at-.004,n,v*.452,d+.151,p+.074,.000713,min(.271,d*.46),.352,1.247,'strike',1)
    composer.skin(g,at,v*.343,f,d,p)
def play():
    # All three passes read the same note events, never interpolated song audio.
    import types
    score_env=dict(vars(composer))
    score_env.update(key=key,box=box,line=line,skin=skin)
    for name in ('arpeggio','bed','melody','score'):
        func=getattr(composer,name)
        score_env[name]=types.FunctionType(func.__code__,score_env,name,func.__defaults__)
    g=Stage(DUR,172863)
    score_env['score'](g)
    assert not np.any(g.tracks['voice']) and not np.any(g.tracks['foley'])
    # Additional far horn answer as the wings cross the moon.
    trigger(g,'horn',18.676,57,.0217,1.185,-.232,.146,.183,.778)
    trigger(g,'horn',19.763,60,.021,1.345,-.286,.117,.213,.82)
    trigger(g,'flute',35.669,76,.0098,1.286,.214,.142,.368,.629)
    trigger(g,'flute',37.099,74,.0082,.897,.36,.169,.187,.688)
    with (CUES/'events.csv').open('w',newline='',encoding='utf-8-sig') as f:
        wr=csv.writer(f);wr.writerow(['入点秒','乐器','音高MIDI','时长秒','音量','左右声像','空间混响','录音索引','音高比率'])
        wr.writerows(sorted(events))
    (CUES/'sample_ids.json').write_text(json.dumps(sorted(USED)),encoding='utf8')
    st,send=[g.tracks[name].astype('f') for name in ('score','echo')]
    print('INSTRUMENTS',len(USED),'NOTES',len(events),'LEVEL',np.abs(st).max(),np.std(st),flush=True)
    np.save(CUES/'performed.npy',np.stack([st,send]),allow_pickle=False)
    return st,send
def finish(playback=False,blend=.129,air=.653,fxgain=.741):
    if playback:st,send=np.load(CUES/'performed.npy')
    else:st,send=play()
    dt,ds=np.load(B/'orchestral.npy')
    fx,fe=np.load(B/'fx.npy')
    # Retain the resonators of the little box under the live attacks.
    k=.0622/np.std(st)
    print('SAMPLED RATIO',k,flush=True)
    m=st*k*(1.-blend)+dt*blend
    d=send*k*(1.-blend)+ds*blend
    # Table-top cloth is quieter than wood. Keep only a hint of the coat under the three notes.
    t=np.arange(len(fx))/S
    ride=np.ones_like(t)
    for a,b,amt,shoulder in [(0,1.61,.308,.146),(2.21,3.921,.59,.213),(4.745,5.165,.471,.078),
            (5.71,6.841,.347,.146),(13.481,14.332,.344,.119),(17.107,18.433,.711,.152),
            (21.983,25.51,.903,.252),(34.71,36.338,.373,.23),(36.9,37.409,.48,.08),
            (44.84,47.934,.439,.277),(48.236,48.674,.588,.137),(51.13,55.772,.698,.535)]:
        low=max(0,int((a-shoulder)*S));high=min(len(t),round((b+shoulder)*S))
        ride[low:high]*=np.interp(t[low:high],[a-shoulder,a,b,b+shoulder],[1.,amt,amt,1.])
    music=m+hall(d,7053,3.08,air)
    music=music*.818+music.mean(axis=1,keepdims=True)*.182
    fxmix=fx*ride[:,None]+hall(fe*ride[:,None],9198,1.73,.664)
    for key0 in ['ORCH','FOL','MIX']:
        setattr(composer,key0,PRINT/getattr(composer,key0).name)
    composer.ART=PRINT
    composer.mix(music,fxmix*fxgain)
if __name__=='__main__':
    finish('playback' in sys.argv)

