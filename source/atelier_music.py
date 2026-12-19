"""A pocket orchestra for 'What the camera can't see'. The film's song is never opened.
The scattered gold at the workbench answers the brass in the large city shot."""
import csv,json,math,sys,time,hashlib,cv2
from pathlib import Path
import numpy as np
from lantern_concert import (trigger,line,key,box,skin,Stage,events,hall,USED,DB,BANK,REV,REPO)
from resonance import S,clock,taper,fade,write,noise,midi,TAU
from roomtone import sail,water,cloth,scatter,facet
from gate_casting import loudness
cv2.setNumThreads(1)
R=Path(__file__).resolve().parents[1];W=R/'work'/'atelier'
D=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场'/'配乐与音效';D.mkdir(exist_ok=True,parents=True)
END=48.;MX=D/'00-镜头之外-混音.wav'
OR=D/'01-镜头之外-室内乐.wav';FX=D/'02-镜头之外-拟音.wav'
g=Stage(END,49077);f=Stage(END,1947681)
def harp(t,n,v=.024,d=1.03,p=-.25):
    trigger(g,'harp',t,n,v,d,p,.0018,.213,.587,.94,'strike',.5)
def cl(t,n,d,v=.029,p=.12):
    trigger(g,'clarinet',t-.024,n,v,d+.09,p,.038,.133,.61,variation=.42)
def sounds(t,ns,amt,d=1.935,k='bow'):
    for k0,n in enumerate(ns):line(g,t+.014*k0,n,d,amt*(.743 if k0>1 else .939),-.05+k0*.03,k,.64)
def beats(t,lo,mids,mel,v=.045,tri=False):
    # Slightly late string upbeats, asymmetrically voiced across the stage.
    line(g,t,lo,.373,v*.83,.05,'spic')
    for k,n in enumerate(mids):
        for p,a in [(.254,.57),(.767,.41),(1.251,.537),(1.784,.35)]:
            line(g,t+p+.012*k,n,.167,v*a/(1+k*.353),-.28+.319*k,'spic')
    for i,n in enumerate(mel):
        if n:harp(t+i*.25+(.017 if i%2 else 0),n,v*(.459 if i%4==0 else .329),.783,-.279+.081*i)
    if tri:skin(g,t,.091,114,.394,.08)
def sing(t,seq,v=.058,k='brass'):
    for delay,n,d,a in seq:
        if k=='clarinet':cl(t+delay,n,d,v*a,.21)
        elif k=='harp':harp(t+delay,n,v*a,d)
        else:line(g,t+delay,n,d,v*a,.088,k,.89)
# The first two seconds are a slightly lopsided wooden-toy fanfare.
harp(.018,50,.046,1.124);line(g,.029,50,.41,.068,.18,'spic')
for i,n in enumerate((69,74,73,69)):
    cl([.065,.487,.765,1.175][i],n,[.288,.21,.31,.491][i],.036 if i<2 else .027)
for i,n in enumerate([62,57,54,57]):line(g,.268+.38*i,n,.231,.046,-.35,'spic')
box(g,.051,81,.052,.9,-.23)
for j,n in enumerate((57,61,64,69,73)):harp(1.529+j*.091,n,.021,.91,.26-.09*j)
# Court. The three-note leap is kept for the final harbour view.
for idx,(lo,c,notes) in enumerate([(38,[50,57,62,66],[62,69,74,76,78,76,74,69]),(43,[50,55,59,62],[59,62,67,71,74,71,69,66])]):
    t=2+idx*2;sounds(t,[lo,*c],.031,2.272)
    for j,n in enumerate(notes):harp(t+.25*j,n,.024 if j%4==0 else .017,1.097,-.302+.064*j)
    skin(g,t,.139,90+idx*26,1.114)
    skin(g,t+1.515,.066,142,.476,-.13)
sing(2,[(0,62,.747,1),(.76,66,.191,.76),(1,69,.88,1.11),(2,71,.692,.938),(2.75,69,.431,.94),(3.25,66,.609,.85)],.051)
box(g,3.74,81,.048,1.141,-.29);box(g,4.04,83,.037,1.429,.16)
# Camera track • four bars of spiccato, a breathing woodwind answer.
for j,(lo,m,a) in enumerate([
    (35,[54,62],[59,66,71,74,78,74,71,66]),
    (40,[52,59],[55,59,64,67,71,67,66,64]),
    (43,[55,62],[59,62,67,71,74,71,67,62]),
    (45,[57,64],[57,61,64,69,73,76,73,69])]):
    t=6.25+j*2;beats(t,lo+12,m,a,.055,True);sounds(t,[lo,m[0],m[1]],.023,2.081)
    for k in [0,1,1.53]:key(g,t+k,lo+(0 if k==0 else 12),.039 if k==0 else .028,.982,.01)
sing(6.25,[(.208,66,.342,.81),(.74,69,.266,.731),(1.,71,.597,1),(1.75,74,.19,.73),(2.,76,.547,.924),(2.75,74,.38,.84),(3.25,71,.387,.866),(3.75,69,.243,.721),(4,67,.931,.91),(5,66,.38,.83),(5.5,62,.27,.791),(6,64,.526,.855),(6.73,69,.944,.88)],.031,'clarinet')
for t,n in [(7.48,83),(9.48,88),(11.51,86),(13.25,85)]:box(g,t,n,.022,.736,.264)
# Magic above the counter. Brass is replaced by glass and muted strings.
sounds(14.25,[38,54,57,62],.027,2.38)
for k,n in enumerate([62,66,69,74,78,81,86]):harp(14.435+.109*k,n,.022-.00077*k,1.29,-.428+.133*k)
box(g,14.561,86,.066,1.703,.167);box(g,15.367,83,.042,1.441,-.319)
sing(15.25,[(0,71,.485,.98),(.512,69,.338,.75),(1,66,.75,.73)],.026,'clarinet')
key(g,16.25,47,.043,1.414);sounds(16.199,[47,54,62],.021,1.669)
# Loupe. Leave the paper shuffle alone for a beat.
for j,n in enumerate([59,66,74,78]):harp(17.696+j*.24,n,.018,.847,.344-.158*j)
cl(18.182,66,.381,.023);cl(18.742,64,.323,.019)
# The seven separate elements have seven quiet pitched inlay sounds underneath the dry clicks.
sounds(19.5,[40,52,55,59],.018,2.177)
for j,n in enumerate([52,59,64,66,67,71,76,78]):harp(19.5+.242*j,n,.0198,1.087,-.29+.06*j)
sounds(21.442,[43,55,62,66],.019,1.491);key(g,21.51,43,.038,1.653)
cl(20.438,71,.497,.02);cl(21.046,69,.386,.017);cl(21.474,67,.587,.018)
for j,n in enumerate([57,61,64,69,73,76,81]):
    tm=19.5+(80+4.7*j)/24
    harp(tm,n,.0193+.0011*j,.977,-.441+.109*j)
    if j in (0,4,6):box(g,tm,n+12,.034,.928,.067*j-.18)
key(g,22.795,45,.038,1.3)
key(g,24.029,50,.039,.98);box(g,24.057,86,.049,1.272,.227)
for j,n in enumerate([71,74,78,81,86]):harp(24.879+j*.124,n,.0197,1.147,-.26+.132*j)
# One flap, a different scale. A minor passage over the storm.
sounds(25.489,[35,50,54,59],.023,1.432)
for j,(lo,c,theme) in enumerate([(35,[47,54,59,62],[(0,59,.71,.96),(.741,62,.29,.73),(1,66,.82,1.01)]),(31,[43,50,55,59],[(0,67,.979,1.06),(1,66,.433,.88),(1.5,62,.409,.86)])]):
    t=26.5+j*2;sounds(t,[lo,*c],.032,2.167);sing(t,theme,.052)
    for p,a in [(0,.161),(.757,.061),(1.,.101),(1.536,.075)]:skin(g,t+p,a,88 if p==0 else 134,.91,-.11)
    for k in range(8):line(g,t+.25*k,c[k%4],.201,.056 if k%4==0 else .031,.28,'spic')
# The bridge goes up to a six-second ostinato.
for j,(lo,c,a) in enumerate([(40,[55,59],[52,55,59,64,67,71,76,71]),(38,[54,57],[50,54,57,62,66,69,74,78]),(33,[52,57],[57,61,64,69,73,76,81,85])]):
    t=30.5+j*2;beats(t,lo+12,c,a,.059,True);sounds(t,[lo,*c],.0255,2.162)
    key(g,t,lo,.041,.977);key(g,t+1,lo+12,.025,.674)
    box(g,t+1.508,a[-2]+12,.028,.842,.141)
sing(30.5,[(.12,64,.596,1),(.73,67,.271,.757),(1.,71,.667,1),(1.75,69,.171,.68),(2,66,.711,.888),(2.745,69,.193,.639),(3.,74,.734,.912),(3.75,73,.201,.613),(4.,69,1.274,.813)],.031,'clarinet')
# Back on deck: two calm woodwind notes leave room for the messenger.
key(g,36.524,50,.049,1.882);sounds(36.469,[38,54,57],.021,2.16)
box(g,36.78,81,.025,1.385,-.269);cl(36.846,69,.484,.0232);cl(37.5,66,.595,.023)
for j,n in enumerate([62,66,69,74,78,81]):harp(37.767+j*.115,n,.0197,1.42,.23-j*.098)
for j,(lo,c,m,theme) in enumerate([
    (38,[50,57,62,66],[62,66,69,74,76,78,74,69],[(0,62,.759,1),(.756,66,.202,.783),(1,69,.791,1.043)]),
    (43,[50,55,59,62],[59,62,67,71,74,78,76,71],[(0,71,.882,1.08),(1,69,.433,.83),(1.5,67,.387,.922)]),
    (35,[47,54,59,62],[59,62,66,71,74,76,78,74],[(0,66,.768,1),(.762,69,.194,.721),(1,71,.807,.873)]),
    (33,[52,57,61,64],[57,61,64,69,73,76,73,69],[(0,69,.695,.996),(.768,64,.186,.69),(1,61,.74,.823)])]):
    t=38.25+2*j;sounds(t,[lo,*c],.0295 if j<3 else .023,2.316)
    sing(t,theme,.044 if j<3 else .0345)
    for k,n in enumerate(m):harp(t+.25*k,n,.021 if k%2==0 else .0146,1.148,-.38+k*.091)
    if j<3:
        skin(g,t,.144 if j==0 else .103,90,1.169)
        line(g,t+.012,c[-1]+12,1.837,.018,.12,'bow',.47)
        box(g,t+1.012,m[4]+5,.024,1.308,.328)
for i,n in enumerate([38,50,57,62,66,69,74]):key(g,46.212+.037*i,n,.043 if i<3 else .028,1.7,.18-.059*i)
box(g,46.504,86,.025,1.21,-.193)
# Foley. Relative frame references line the release of each piece up with its click.
def chirp(at,freq,amp,d,pan):
    t=clock(d);z=t/d
    pitch=freq*(.927+.262*np.sin(np.pi*(z**.76))+.018*np.sin(21*z))
    a=TAU*np.cumsum(pitch)/S;env=np.sin(z*np.pi)**1.74
    f.put('foley',at,(np.sin(a)+.131*np.sin(2*a)+.038*np.sin(3*a))*env,amp,pan,.391)
def wing(at,vol,pan,l=.43):
    cloth(f,at,l,vol,pan)
    t=clock(l);v=noise(f.rng,t,52,541,.754)*np.sin(t*pi/l)**1.754
    f.put('foley',at+.031,v,vol*.711,pan,.24)
    cloth(f,at+l*.52,l*.596,vol*.46,pan*.85)
pi=np.pi
def flash(at,p=-.26):
    f.snap(at,.139,.726,p);f.snap(at+.077,.068,1.13,-p);scatter(f,at+.032,4,.09,.03,p)
def whiff(t,d,v,p):f.hush(t,d,v,153,4248,p);f.hush(t+d*.857,d*.744,v*.57,221,6372,-p,True)
flash(.017);cloth(f,.135,.325,.019,.02);scatter(f,.322,6,.588,.027,-.05)
f.wind(.021,1.88,.008);whiff(1.46,.65,.047,.422)
f.bass(2.03,.172,57,1.618);f.snap(2.0,.108,.683,-.042)
whiff(2.481,1.503,.041,.43);facet(f,3.994,1.341,.043,.21);scatter(f,3.628,23,.812,.027,.02)
f.wind(3.168,3.818,.018)
for i in range(3):chirp(4.85+i*.159,1848+178*i,.014,.153,-.36+.209*i)
water(f,6.083,7.923,.0138,-.39);water(f,8.172,5.1,.009,.54)
sail(f,6.854,.045,.443);flash(7.055,-.472)
for j in range(13):f.snap(7.508+j*.438,.0153,.692+.081*(j%3),-.221)
whiff(9.211,1.213,.028,.256);whiff(10.233,1.534,.042,-.35)
cloth(f,12.134,1.047,.029,.628);scatter(f,12.713,13,1.719,.024,-.42)
facet(f,13.699,1.117,.029,.198);whiff(14.127,.504,.042,-.181)
f.toll(14.629,86,.034,1.153,.353,mute=True);scatter(f,14.603,35,1.083,.023,-.217)
for j in range(3):wing(15.909+j*.286,.017,.08*j,.286)
flash(17.337);cloth(f,17.366,.811,.053,.43);facet(f,18.183,.74,.026,-.12);f.snap(18.248,.078,.94,.182)
whiff(19.115,.469,.025,.183);f.snap(19.527,.081,.797,.017)
for j in range(7):f.snap(20.197+j*.065,.032+(.015 if j==0 else 0),1.127+.111*j,.28-j*.128)
whiff(20.19,.978,.016,.33)
for j in range(7):
    t=19.5+(80+4.7*j)/24
    f.snap(t,.086-.0033*j,.782+.131*j,-.28+.052*j)
    if j>3:facet(f,t+.009,.24,.011+.004*(j-3),.29-.05*j)
f.snap(24.379,.067,1.703,.236);cloth(f,24.438,.111,.029,.217)
chirp(24.593,1542,.047,.188,.17);chirp(24.767,1838,.034,.107,.209)
for i in range(4):wing(25.274+.261*i,.032,.315,.215)
whiff(26.246,.323,.062,.294);f.bass(26.463,.188,43,2.31,.062);f.wind(26.478,4.087,.042)
for i in range(4):wing(26.412+.991*i,.051-.005*i,-.18+.094*i,.794)
water(f,30.182,6.271,.022,-.237);water(f,31.089,5.538,.011,.59)
whiff(30.169,.417,.053,-.163)
for j in range(28):
    t=30.91+j*.159+f.rng.uniform(-.05,.049)
    pos=(-1)**j*(.619-j*.018)
    f.snap(t,f.rng.uniform(.043,.099),f.rng.uniform(.653,1.197),pos)
    if j%4==0:scatter(f,t,7,.374,.031,pos)
for j in range(7):
    tm=31.739+.514*j;f.bass(tm,.068 if j!=6 else .119,75+4*(j%3),.466)
    if j in (0,3,6):facet(f,tm,.939,.032,.221)
flash(35.599,.187);f.wind(36.619,10.911,.0151)
chirp(36.879,1540,.039,.184,-.366);chirp(37.059,1868,.024,.111,-.352)
water(f,37.279,8.934,.018,-.33);water(f,38.143,8.82,.013,.548)
sail(f,38.251,.062,-.57);sail(f,40.332,.046,.442)
whiff(38.39,1.127,.028,-.156)
for i in range(3):wing(40.564+i*1.14,.035-i*.007,.293-i*.24,.93)
f.snap(46.446,.087,.854,.16);facet(f,46.538,1.163,.018,-.092)
assert np.max(np.abs(g.tracks['voice']))==0 and np.max(np.abs(f.tracks['voice']))==0
score=g.tracks['score']+hall(g.tracks['echo'],53161,2.088,.615)
foley=f.tracks['foley']+hall(f.tracks['echo'],51062,1.296,.425)
edges=taper(clock(END),.004,.578)
foley*=.868
total=(score+foley)*edges[:,None]
post=.76/np.max(np.abs(total))
write(W/'level.wav',total*post)
goal=-15.1;gain=post*10**((goal-loudness(W/'level.wav')['lufs'])/20)
for j in range(4):
    peak=np.max(np.abs(total),axis=1).astype('f')*gain
    cap=cv2.dilate(peak[:,None],np.ones((971,1),np.uint8)).ravel()
    duck=1/(1+(cap/.783)**6)**(1/6)
    stage=cv2.blur(duck[:,None],(1,715)).ravel()
    common=(edges*gain*stage)[:,None]
    music=score*common;sounds=foley*common;master=music+sounds
    assert all(np.max(np.abs(x))<.999 for x in [music,sounds,master])
    write(MX,master);meter=loudness(MX)
    if abs(meter['lufs']-goal)<.21:break
    gain*=10**((goal-meter['lufs'])/20)
write(OR,music);write(FX,sounds)
with (D/'乐器演奏记录.csv').open('w',encoding='utf-8-sig',newline='') as stream:
    wr=csv.writer(stream);wr.writerow(['时间 s','乐器','MIDI 音高','长度 s','增益','声像','混响发送','本地样本','播放速率']);wr.writerows(sorted(events))
report=dict(title='镜头之外',seconds=END,sample_rate=S,samples=len(master),notes=len(events),
    source=REPO,revision=REV,files=[DB[k]['file'] for k in sorted(USED)],meter=meter,
    mix_sha256=hashlib.sha256(MX.read_bytes()).hexdigest(),stereo=float(np.corrcoef(master.T)[0,1]),levels=[])
for t in range(0,48,2):
    z=slice(t*S,(t+2)*S);report['levels'].append([t,*[round(20*float(np.log10(np.mean(buf[z]**2)**.5)),2) for buf in (music,sounds,master)]])
(D/'混音核查.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(len(events),len(USED),meter,report['stereo'],report['levels'],flush=True)
