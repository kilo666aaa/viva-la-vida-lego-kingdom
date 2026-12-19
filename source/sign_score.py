"""One sound, beginning at frame 7 together with the returning wand emblem.
Recorded from synthesized modal resonators. No music sample or third-party sound effect.
"""
from resonance import *
from gate_audio import fit
from gate_casting import loudness
from roomtone import facet
from sign_clock import N_SIGN,LIT,SIGN_SOUND,SIGN_DIR
import hashlib
def strike(version='wand'):
    entry=(LIT-1)/24
    g=Stage(N_SIGN/24,632504);r=g.rng
    # Same little plastic contact and three bright partials used by the wand.
    g.snap(entry,{'glass':.066,'velvet':.046,'wand':.077}[version],1.221,-.065)
    facet(g,entry+.002,1.183,{'glass':.042,'velvet':.023,'wand':.064}[version],.04)
    # The head of the sound has weight. No lead-in or reverse air before the frame.
    t=clock(1.52)
    lows=np.sin(TAU*(69.2956*t+.2996*(1.-np.exp(-t*57))))*.134*np.exp(-t*4.161)
    lows+=np.sin(TAU*(138.5913*t+.041*(1.-np.exp(-t*43))))*.084*np.exp(-t*4.26)
    lows+=np.sin(TAU*(207.65*t+.026*(1.-np.exp(-t*37))))*.042*np.exp(-t*5.26)
    lows+=.037*noise(r,t,57,355,.618)*np.exp(-t*10.08)
    g.put('foley',entry,lows*taper(t,.004,.25),1.,.009,.194)
    # A struck prism. The fifth and the octave emerge from one attack.
    for ch in (-1,1):
        v=clock(2.987);q=np.zeros_like(v)
        for ix,(n,loud,life) in enumerate([(49,.014,1.26),(56,.012,1.675),(61,.051,2.16),(68,.024,1.917),(73,.084,2.147),(80,.038,1.916),(85,.022,1.48),(92,.012,1.014),(97,.008,.866)]):
            freq=midi(n)*(1.+(r.uniform(.00014,.00061)*ch))
            delayed=(.002 if n>=73 else .015)+r.uniform(0.,.012)
            z=(v-delayed).clip(0,None)
            trace=np.sin(TAU*freq*z+.042*np.sin(TAU*3.19*z+.13*ch))
            trace+=.124*np.sin(TAU*freq*2.0149*z+.227)*np.exp(-4.24*z)
            trace+=.071*np.sin(TAU*freq*3.6634*z+.128)*np.exp(-15.46*z)
            swell=.009 if n>=73 else .071
            if version=='wand':
                swell*=1.68 if n>73 else 1.29
                loud*=.47 if n in (61,68,80) else .67 if n<80 else 1.08
                if n>=85:life*=1.23
            if version=='velvet':
                swell*=2.9
                if n<73:loud*=1.28
                else:loud*=.71
            q+=trace*np.exp(-z*(3.563/life))*fade(z,swell)*loud
        g.put('foley',entry,q*taper(v,.003,.54),.9,ch*.849,.39)
        k=clock(1.646);h=noise(r,k,947,7738,.49)
        body=noise(r,k,189,1351,.187)*.73
        g.put('foley',entry,(h*.64+body)*np.exp(-k*3.39)*taper(k,.047,.382),.033 if version=='wand' else .021,ch*.774,.318)
    # Descending, progressively softer sparks. Tails widen while losing energy.
    for j in range(47):
        u=(j+r.uniform(.11,.928))/47;tm=entry+.049+1.77*u**1.43
        n=r.choice([73,80,85,89,92])+12-12*(u>.315)-12*(u>.708)
        f=midi(n)*r.uniform(.994,1.006)
        p=(1 if j%2 else -1)*r.uniform(.232,.961)*(.61+.39*u)
        t=clock(r.uniform(.185,.482));a=TAU*f*(t-.0132*t*t)
        partial=np.sin(a)*.621+.295*np.sin(2.0143*a)+.179*np.sin(3.733*a)
        q=partial*taper(t,.006,.064)*np.exp(-t*16.71)
        g.put('foley',tm,q,(.015 if version=='wand' else .013)*r.uniform(.61,1.181)*(1.-u)**.92,p,.617)
    g.room()
    y=g.tracks['foley']+.833*g.tracks['echo']
    # Keep the end of the black interval entirely clean.
    y[-round(.311*S):]*=fade(np.arange(round(.311*S))[::-1]/S,.31)[:,None]
    assert not y[:round(entry*S)].any() and not g.tracks['score'].any()
    return fit(y*(.691/np.max(np.abs(y))),.809)
def make(version='wand',final=False):
    m=strike(version)
    p=SIGN_SOUND if final else SIGN_DIR/('chime-'+version+'.wav')
    write(p,m)
    stats=loudness(p);x=readwav(p,False)
    rise=int(np.flatnonzero(np.abs(x).max(axis=1)>.00005)[0]);peak=int(np.argmax(np.abs(x).max(axis=1)))
    assert not np.any(x[:round((LIT-1)*S/24)])
    assert 0<=rise-round((LIT-1)*S/24)<52 and peak<len(m)
    report=dict(file=p.name,colour=version,geometry_and_sound_frame=LIT,first_sample=rise,first_seconds=rise/S,peak_seconds=peak/S,
            original_firm_contact=True,voice=False,song=False,stereo=True,rate=S,frames=N_SIGN,
            duration=len(m)/S,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),**stats)
    print('SOUND',report,flush=True)
    if final:(QC/'落款音效.json').write_text(json.dumps(report,ensure_ascii=False,indent=1),'utf8')
    return m
if __name__=='__main__':
    if len(sys.argv)>1:make(sys.argv[1],True)
    else:
        for v in ('glass','velvet','wand'):make(v)
