"""Original stereo punctuation, music-box score and Mandarin narration for the prologue and epilogue.
All audio inside the main 5,795 frames is the supplied recording, at unchanged speed and gain.
"""
from cut import ff
from book import ROOT,MUSIC,FPS,END
from uhd_book import INFO,QC
from pathlib import Path
from prelude_text import LIST
import subprocess,numpy as np,wave,math,sys,json,os
S=44100
P=ROOT/'work'/'premiere'
A=INFO/'片头片尾声音'
A.mkdir(parents=True,exist_ok=True)
pi=np.pi
TAU=2*pi
inside=[(2,'i1'),(96,'i2'),(196,'i3'),(262,'i4'),(401,'i5')]
outside=[(9,'o1'),(138,'o2'),(235,'t7'),(414,'t6'),(552,'o5'),(626,'o6')]
def midi(n):return 440.*2.**((n-69)/12)
def clock(l):return np.arange(round(l*S),dtype=np.float64)/S
def readwav(path,mono=True,af='anull'):
    return np.frombuffer(subprocess.check_output([ff,'-v','error','-nostdin','-xerror','-i',str(path),'-map','0:a:0','-af',af,'-ac','1' if mono else '2','-ar',str(S),'-f','f32le','pipe:1']),dtype='<f4').reshape(-1,1 if mono else 2)
def write(path,st):
    assert np.isfinite(st).all()
    with wave.open(str(path),'wb') as fp:
        fp.setparams((st.shape[1],2,S,0,'NONE',''))
        fp.writeframes(np.int16(np.round(st.clip(-.99995,.99995)*32767)).tobytes())
def noise(rng,t,lo,hi,shape=.9):
    n=len(t)
    w=np.fft.rfftfreq(n,1/S)
    filt=1/(1+(lo/np.maximum(1.,w))**6)/(1+(w/hi)**6)
    z=(rng.standard_normal(len(w))+1j*rng.standard_normal(len(w)))*filt*(np.maximum(w,lo)/lo)**(-shape)
    s=np.fft.irfft(z,n)
    return s/np.maximum(s.std(),1e-6)
def fade(t,l=.035):
    return np.minimum(1,t/l).clip(0,1)**2*(3.-2*np.minimum(1,t/l).clip(0,1))
def taper(t,attack,release):
    return fade(t,attack)*fade((t[-1]-t),release)
class Stage:
    def __init__(self,sec,seed):
        self.sec=sec;self.rng=np.random.default_rng(seed);self.tracks={k:np.zeros((round(S*sec),2),np.float64) for k in ('foley','score','voice','echo')}
    def put(self,key,offset,source,gain=1.,pan=0,rev=.0):
        i=round(S*offset);a=max(0,-i);b=min(len(source),round(self.sec*S)-i)
        if a>=b:return
        buf=source[a:b].reshape(-1,1) if source.ndim==1 else source[a:b]
        pan=max(-1.,min(1.,pan));m=gain*np.float64([np.sqrt(1-pan),np.sqrt(1+pan)])[None,:]
        self.tracks[key][i+a:i+b]+=buf*m
        if rev:
            self.tracks['echo'][i+a:i+b]+=buf*m*rev
    def snap(self,tm,vol=.2,tune=1.,pan=0.):
        r=self.rng
        for dt,g,h in [(0,1.,1.),(.021,.49,1.44)]:
            t=clock(.144)
            v=.346*noise(r,t,1300,8100,.2)*np.exp(-t*216)
            for freq,amp,tau in [(347,.51,65),(891,.5,98),(1743,.35,118),(2337,.34,132),(3871,.19,107),(5838,.15,104)]:
                v+=amp*np.exp(-t*tau)*np.sin(TAU*freq*h*tune*(t+.000029*np.sin(168*t))+r.uniform(0.,TAU))
            self.put('foley',tm+dt,taper(t,.0004,.008)*v,vol*g,pan,.19)
    def toll(self,tm,n,level=.08,length=2.6,pan=0.,reverse=False,mute=False):
        t=clock(length);v=np.zeros(len(t));freq=midi(n)
        for ratio,g,d in [(1,.75,1.),(2.007,.23,1.62),(2.766,.136,1.89),(4.078,.13,2.34),(5.438,.058,4.8),(6.795,.039,5.7)]:
            if ratio*freq>13500:continue
            v+=np.exp(-t*d*3.96/length)*g*np.sin(TAU*ratio*freq*t+(.09 if ratio>1 else 0.))
        v*=taper(t,.004,.16)
        self.put('foley' if mute else 'score',tm,v[::-1] if reverse else v,level,pan,.36)
    def hush(self,tm,l,vol=.044,lo=189,hi=5309,pan=.5,reverse=False):
        t=clock(l);v=noise(self.rng,t,lo,hi,.55)
        u=t/l
        v=v*(u**2.73)*fade(1.-u,.136)
        if reverse:v=v[::-1]
        self.put('foley',tm,v,vol*1.5,-pan,.24)
        self.put('foley',tm+.023,v*.72,vol*1.25,pan,.23)
    def bass(self,tm,vol=.19,f=44.,length=1.86,pan=0.):
        t=clock(length)
        bend=TAU*(f*t+4.53*(1.-np.exp(-t*34))-.9*t*t/length)
        kick=(np.sin(bend)+np.sin(bend*2.01)*.33+np.sin(bend*3.985)*.069)*np.exp(-t*4.2/length)
        air=noise(self.rng,t,49,221)*np.exp(-t*8./length)
        self.put('foley',tm,taper(t,.002,.099)*(kick+.39*air),vol,pan,.084)
    def chord(self,tm,l,notes,level=.025,pan=0.):
        r=self.rng;t=clock(l);env=taper(t,min(.42,l*.23),min(1.24,l*.4))
        for i,k in enumerate(notes):
            v=0;freq=midi(k)
            for j in range(3):
                drift=r.uniform(-.004,.004);p=r.uniform(0,TAU)
                phase=TAU*freq*(t*(1+drift)+.00028*np.sin(12.8*t+j))+.098*np.sin(t*29+p)+p
                for h in range(1,8):
                    amp=1/h**1.86
                    v+=amp*np.sin(h*phase)*(.95+.07*np.sin(t*1.4+h+j))*.52
            self.put('score',tm,env*v,level,pan+(-.63 if i%2 else .54),.29)
    def wind(self,tm,dur,vol=.04):
        t=clock(dur);rng=self.rng
        for j in [-1,1]:
            k=noise(rng,t,51,189,.19)+.32*noise(rng,t,190,613,.8)+.095*noise(rng,t,1200,6800,.55)
            env=taper(t,.019,dur*.43)
            env*=(.65+.29*np.sin(14*t)+.14*np.sin(29*t+.7*j)+.08*np.sin(46*t+3))*np.exp(-t/dur*.93)
            self.put('foley',tm,k*env,vol,j*.65,.08)
    def hook(self):
        r=self.rng
        self.snap(.015,.179,.78,-.28)
        self.bass(.008,.206,59.,.618)
        self.snap(.191,.24,1.16,.17)
        self.toll(.222,73,.091,.73,.13,mute=True)
        self.hush(.141,.658,.082,83,4355,.65)
        self.toll(0.,54,.096,.801,-.23,True,True)
        # Single thunder stroke, then falling plastic tiles striking the stone.
        self.bass(.793,.384,41.25,1.767)
        self.bass(1.053,.156,55.,1.485,.12)
        self.wind(.798,1.799,.107)
        t=clock(.89)
        for p,dt in [(-.45,0),(.43,.0123)]:
            n=noise(r,t,181,11261,.42)
            self.put('foley',.821+dt,n*np.exp(-t*15.)*taper(t,.0012,.08),.14,p,.22)
        for k in range(69):
            z=r.uniform();tm=1.046+1.49*(z**.828)
            self.snap(tm,r.uniform(.019,.072)*(.56+.44*z),r.uniform(.45,1.39),r.uniform(-.96,.96))
        for tm,pitch,pan in [(1.38,61,-.77),(1.686,56,.55),(2.04,68,-.23),(2.204,73,.63)]:
            self.toll(tm,pitch,.055,.695,pan,mute=True)
        self.hush(1.21,1.44,.082,140,2404,-.79)
        self.hush(2.06,.631,.117,68,1096,.34)
        self.toll(1.662,61,.128,1.029,0.,True,True)
        # Vacuum as the crown-stone drops back into its socket.
        a=round(2.588*S);b=round(2.676*S)
        for k in ('foley','echo'):
            data=self.tracks[k];data[a:b]*=np.linspace(1.,0.,b-a)[:,None];data[b:]=0
        self.hush(2.72,.789,.047,245,4617,.71)
        self.toll(2.755,78,.047,.785,.13,True,True)
        self.snap(3.437,.236,.818,-.03)
        self.bass(3.441,.128,69.296,.78)
        self.toll(3.457,73,.111,2.01,.02)
        self.hush(3.61,.478,.021,600,3362,.28)
    def intro(self):
        self.hook()
        for at,l,notes in [(3.88,4.89,[42,49,58,65]),(7.82,3.91,[37,49,53,60]),(10.86,2.71,[39,46,54,61]),(12.8,4.58,[35,47,54,63]),(16.48,3.52,[37,44,53,56]),(18.99,2.81,[37,49,56,61])]:
            self.chord(at,l,notes,.037)
        self.wind(3.94,6.52,.014)
        for i,k in enumerate([73,80,78,77,73,70,68,73,75,80,82,85,80,78,75,73]):
            self.toll(4.075+i*.4325,k,.046 if i%4 else .079,1.59,.38*sin0(i*1.78))
        for u in (4.03,6.74,8.183,10.39,12.277,14.41,16.612,18.545):
            self.hush(u-.41,.54,.025,299,5100,.5)
            self.bass(u,.087,46.25 if u<16.7 else 69.,.786)
        for k in range(25):
            self.snap(8.195+k*.0818,.031+.019*cos0(k*.5),.72+k*.031,sin0(k)*.73)
        for j,a in enumerate([10.71,10.908,11.11,11.36,11.79]):
            self.toll(a,[80,85,89,92,87][j],.055,.852,j*.219-.46)
        for j,a in enumerate([12.3,12.73,13.17,13.59,14.04,14.46,14.91,15.32,15.77,16.18]):
            self.toll(a,[61,68,73,77,78,80,78,75,73,68][j],.052,1.89,(j%3-1)*.59)
            self.snap(a,.027,.97-.06*(j%4),(-1)**j*.57)
        self.hush(15.159,1.472,.045,126,4114,.52)
        self.toll(15.092,68,.11,1.565,-.34,True)
        self.toll(16.645,49,.171,4.55,-.12)
        for k in range(12):
            self.snap(17.352+k*.080,.068 if k%2 else .041,1.32-.052*k,-.67+.12*k)
        for j,k in enumerate([61,68,73,80,85]):
            self.toll(18.494+j*.109,k,.071,2.718,j*.32-.64)
        self.snap(18.54,.106,.74)
        self.hush(20.89,.96,.031,105,1666,-.65)
        self.snap(21.767,.123,1.36)
    def outro(self):
        for t,d,nn in [(0,5.9,[37,49,53,60]),(4.85,5.43,[35,47,54,61]),(9.54,4.84,[34,46,53,61]),(13.621,4.535,[30,42,49,58]),(16.94,4.41,[35,47,54,63]),(20.51,4.55,[32,44,51,60]),(24.16,5.79,[37,49,56,65])]:
            self.chord(t,d,nn,.034)
        for j,(t,k) in enumerate([(0,61),(.56,68),(1.67,73),(2.79,77),(4.2,80),(5.52,78),(6.65,73),(7.723,70),(9.66,65),(10.14,68),(10.855,73),(12.218,80),(13.56,78),(14.23,77),(15.458,73),(16.41,68),(17.24,63),(18.12,70),(18.78,75),(20.08,78),(21.45,73),(22.08,72),(23.051,68),(24.004,73),(25.50,77),(26.57,80),(28.46,73)]):
            self.toll(t,k,.071 if j%3 else .11,2.21 if t<28 else 1.46,.38*cos0(j))
        for tm in [.0,2.42,5.42,9.687,13.814,16.81,19.16,24.17]:
            self.hush(tm-.233,.515,.016,181,2870,.52)
            self.bass(tm,.067,46.25,.94)
        self.wind(0,4.1,.014)
        self.snap(11.79,.075,.85)
        self.snap(14.88,.102,.767)
        for j in range(64):
            u=j/63.;self.snap(16.62+7.85*u,.022+.016*cos0(u*34),.72+.55*u,cos0(u*27)*.667)
        self.hush(23.82,1.158,.032,329,4586,.75)
        self.hush(27.99,.415,.018,353,3621,-.28)
        self.snap(28.442,.139,1.04)
        self.bass(28.447,.073,69.29,.82)
    def voice(self,cues):
        stats=[]
        for frame,stem in cues:
            p=ROOT/'work'/'voices'/(stem+'.mp3')
            d=json.loads(p.with_suffix('.json').read_text('utf8'))
            assert d['params'][0]==LIST[stem][0]
            a=readwav(p,True,'highpass=f=76,equalizer=f=2400:width_type=q:width=1.15:g=1.35,acompressor=threshold=0.10:ratio=2.65:attack=5.0:release=90:makeup=1.2')[:,0]
            peak=float(np.abs(a).max());active=a[np.abs(a)>.018];rms=float(np.sqrt(np.mean(active**2)))
            assert peak>.08
            v=np.tanh(a*(.202/rms))
            self.put('voice',frame/24,v,.978,0,.043)
            stats.append(dict(id=stem,frame_zero_based=frame,spoken=LIST[stem][0],speaker=d['params'][1],last_word_s=round(sum(d['words'][-1][1:]),4),peak=peak,input_rms=rms,words=d['words']))
        return stats
    def room(self):
        dry=self.tracks['echo'].copy();out=self.tracks['echo']*0.
        for t,pan,amp in [(.049,.6,.266),(.078,-.39,.231),(.127,.25,.194),(.149,-.85,.178),(.203,.88,.153),(.284,-.15,.145),(.349,.53,.081),(.481,-.54,.077),(.557,-.23,.063)]:
            i=round(t*S);out[i:]+=dry[:-i]*amp*np.array([1-pan,1+pan])
        self.tracks['echo']=out
    def mix(self,name,cues):
        record=self.voice(cues);self.room()
        data=self.tracks
        v=data['voice'];score=data['score'];fx=data['foley'];space=data['echo']
        env=np.asarray([np.sqrt(np.mean(seg[:,0]**2)) for seg in np.array_split(v,int(self.sec*40))])
        a=np.convolve(env,np.hanning(19)/9,mode='same');duck=np.interp(np.arange(len(v))/(S/40),np.arange(len(a))+.5,a).clip(0,.12)[:,None]/.12
        bed=score*(1.21-.29*duck)+fx*(1.-.21*duck)+space
        secmix=bed+v
        gain=1.26
        result=.93*np.tanh(gain*secmix/.93)
        tail=round(S*(.223 if name=='overture' else 1.04))
        result[-tail:]*=fade(np.arange(tail)[::-1]/tail,1)[:,None]
        for label,buf in [('voice',v),('stage',bed),('final',result)]:
            path=A/(name+'_'+label+'.wav')
            write(path,buf)
            print(name,label,len(buf)/S,'peak',round(np.max(np.abs(buf)),4),'rms',round(np.sqrt(np.mean(buf**2)),4),flush=True)
        (QC/(name+'_voice.json')).write_text(json.dumps(record,indent=1,ensure_ascii=False),encoding='utf8')
        return result
sin0=math.sin;cos0=math.cos
def build():
    op=Stage(22,87);op.intro();intro=op.mix('overture',inside)
    ed=Stage(30,813);ed.outro();outro=ed.mix('epilogue',outside)
    write(P/'impact.wav',intro[:4*S])
    pcm=readwav(MUSIC,False)
    first=round(len(intro)+END*S/24)
    program=np.zeros((first+len(outro),2),dtype=np.float32)
    program[:len(intro)]=intro
    program[len(intro):len(intro)+len(pcm)]=pcm
    program[first:]=outro
    assert first>=len(intro)+len(pcm)
    # The framing extends to a full frame later than the final music sample.
    # Keep float audio for mastering, without re-quantising the FLAC in the middle.
    path=P/'assembled.wav'
    subprocess.run([ff,'-y','-v','error','-xerror','-f','f32le','-ar',str(S),'-ac','2','-i','pipe:0','-c:a','pcm_f32le',str(path)],input=program.tobytes(),check=True)
    print('Program',len(program)/S,'first audio',len(intro),'last audio',len(intro)+len(pcm),'epilogue',first,'gap samples',first-len(intro)-len(pcm),flush=True)
if __name__=='__main__':build()

