"""All effects start from silence. No song, beat bed, loop or music track is used in the introduction."""
from gate_voice import *
from roomtone import cloth,facet,scatter,water,sail
import hashlib
def sec(f):return (f-1.)/24.
def step(g,f,vol,pan,pitch=1.,steel=False):
    t=clock(.273);sp=g.rng.uniform(.98,1.04)*pitch
    a=noise(g.rng,t,381,2411,.23)*np.exp(-t*68)*.279
    for hz,amp,tau in [(101.,.58,37),(233,.286,44),(339,.464,61),(763,.287,87),(1863,.283,186),(3241,.151,214)]:
        a+=np.sin(TAU*hz*sp*t)*amp*np.exp(-tau*t)
    g.put('foley',sec(f),a*taper(t,.00051,.022),vol,pan,.476)
    g.snap(sec(f)+.0148,vol*.424,1.11*sp,pan)
    if steel:
        clang(g,sec(f)+.011,.231,.244*vol,pan,1.36)
        scatter(g,sec(f)+.084,3,.078,vol*.192,pan)
    cloth(g,sec(f)-.167,.206,(.052 if f<320 else .091)*vol,pan)
def clang(g,when,d,v,p,tune=1.,crystal=False):
    # Dispersive metal and the thin, much higher edge of the breaking enamel.
    rng=g.rng;t=clock(d);x=np.zeros_like(t)
    table=([1363.,2313.,3313.,5431.,7782.,10113.] if crystal else [186.,429.,734.,1221.,2617.,3713.])
    for j,hz in enumerate(table):
        fr=hz*tune
        if fr>15930:continue
        tau=rng.uniform(4.25,8.25)/d
        for off,gain in [(1.,.6),(1.0046,.33)]:
            x+=np.sin(TAU*off*fr*(t+.000044*np.sin(58.26*t))+rng.uniform(0,pi))*gain*np.exp(-tau*t)/(1.+.36*j)
    x+=.481*noise(rng,t,483.,7170.)*np.exp(-136*t)
    g.put('foley',when,x*taper(t,.00077,d*.228),v,p,.578)
def lift(g,f,l,level,pan,reverse=False):
    t=clock(l);rng=g.rng;u=t/l;H=fade(u,.772)*(1.-fade(u-.783,.217))
    for i in (-1,1):
        v=noise(rng,t,180,739,.25)*.524+noise(rng,t,1148,5618,.511)*.218
        g.put('foley',sec(f), (H*v)[::-1] if reverse else H*v,level,pan+.41*i,.43)
def glass(g,f,amount,length,volume):
    rng=g.rng
    for _ in range(amount):
        u=rng.uniform(0,1);pos=rng.uniform(-.938,.938)*(.39+.67*u)
        t=sec(f)+length*(u**1.234)
        clang(g,t,rng.uniform(.067,.371),volume*rng.uniform(.36,.941)*(1.-u*.553),pos,rng.uniform(.604,1.46),True)
        if rng.random()<.24:
            g.snap(t+.036,.347*volume,rng.uniform(.783,1.569),pos)
def drama():
    g=Stage(GATE/24.,20261215)
    rng=g.rng
    # Air in the chapel and a soft first foot. Each boot lands on the actual floor contact.
    for p in (-.82,.82):
        t=clock(17.15);e=taper(t,.619,.865)
        dry=.743*noise(rng,t,69.,286.)+.264*noise(rng,t,277.,1430.)
        g.put('foley',.0,dry*e*(.84+.166*np.cos(t*1.591+2.7*p)),.00565,p,.48)
    g.wind(.0,2.938,.0117)
    for f,v,p,h in [(2,.048,-.147,1.076),(13,.204,.14,.924),(28,.236,-.134,1.032),(35,.057,.073,1.16)]:
        step(g,f,v,p,h)
    for f,p,v,l in [(37,-.413,.041,.371),(47,-.477,.027,.183),(54,-.413,.022,.228),(62,-.153,.034,.436),(68,.059,.034,.341)]:
        cloth(g,sec(f),l,v*({37:.43,47:.17,54:.20,62:.46,68:.29}[f]),p)
    # The wand rises. A solitary resonant surface then a spreading shower of plastic glints.
    lift(g,63,.582,.077,-.2);g.hush(sec(70),.364,.043,441,5231,-.49)
    g.snap(sec(76),.111,1.231,-.129);facet(g,sec(76)+.036,1.261,.078,.125)
    g.bass(sec(77),.142,54.82,.844,.167);g.wind(sec(78),1.22,.032)
    glass(g,79,13,.511,.0178)
    g.hush(sec(79),.661,.032,131,1288,.413,True)
    scatter(g,sec(85),9,.35,.038,.415)
    for f,p in [(97,-.299),(110,-.372),(129,.074),(144,-.29)]:
        cloth(g,sec(f),.319,{97:.0047,110:.0032,129:.0056,144:.0062}[f],p)
    # The inscription follows the tip, recedes past the actor and meets the crown stone.
    cloth(g,sec(149),.542,.017,-.11)
    lift(g,152,.691,.042,-.207)
    g.hush(sec(161),.366,.038,189,3662,.361)
    g.snap(sec(165),.074,.978,.071);facet(g,sec(166),.69,.034,.043)
    g.wind(sec(166),1.46,.037);g.hush(sec(170),.681,.016,256,1700,-.421,True)
    for k in range(10):
        u=k/9.;tm=sec(176+k*3)+rng.uniform(-.018,.012)
        scatter(g,tm,3,.14,.026-.01*u,.119+.48*u)
    lift(g,188,.987,.051,.282)
    g.bass(sec(209),.162,44.1,1.37,.2)
    clang(g,sec(209),.96,.058,.25,.857)
    # Each step of the arch assembly has an actual left/right spatial location.
    for f,pos,vol in [(201,-.137,.071),(203,.762,.084),(211,-.026,.063),(213,.679,.067),(219,.493,.101),(224,.293,.079),(228,.287,.109)]:
        scatter(g,sec(f),8,.212,vol*.496,pos)
        g.snap(sec(f),vol,.632+rng.uniform(-.11,.153),pos)
    g.wind(sec(229),2.423,.017);clang(g,sec(231),.8,.034,.23,1.09)
    for f,pos,l in [(253,-.264,.492),(266,.064,.426),(283,-.223,.373),(306,-.185,.438),(318,.136,.39)]:
        cloth(g,sec(f),l,{253:.018,266:.009,283:.0048,306:.0052,318:.023}[f],pos)
    # Strides accelerate. A steel overtone arrives only once the greaves have locked.
    for i,f in enumerate((329,335,344,353,361,370,378,386,394)):
        step(g,f,.131+i*.009,-.279+i*.051,.878+(i%2)*.108,f>351)
    lift(g,326,.543,.079,.07)
    glass(g,336,15,.781,.019)
    facet(g,sec(337),.841,.045,.007)
    for i,(f,p) in enumerate([(350,-.14),(354,.174),(360,.34),(363,-.267),(368,.221),(372,-.172),(377,.144),(381,.09),(385,.184)]):
        g.snap(sec(f),.107 if i<7 else .201,.898+(i%3)*.157,p)
        clang(g,sec(f)+.008,.162 if i<7 else .361,.052 if i<7 else .112,p,rng.uniform(.823,1.242))
        cloth(g,sec(f)-.101,.21,.032,p)
    g.wind(sec(340),2.351,.027)
    g.bass(sec(385),.069,86.,.322,-.102)
    # Takeoff, a short silence at full reach, a heavy brass catch, cracks, the fall and the burst.
    g.hush(sec(391),.624,.076,164,3211,.71)
    cloth(g,sec(398),.435,.12,-.37)
    g.hush(sec(401),.37,.061,171,1994,-.349)
    g.snap(sec(410),.269,.518,.109)
    clang(g,sec(410)+.003,.67,.176,.139,.537)
    g.bass(sec(410),.357,39.171,1.006,.017)
    g.wind(sec(410),.681,.066)
    g.snap(sec(413),.119,.71,-.137)
    for k in range(19):
        f=412+round(k*.86)+rng.uniform(-.46,.48)
        p=(-.84 if k%2 else .94)*(.113+.822*k/19.)
        g.snap(sec(f),rng.uniform(.047,.097),rng.uniform(1.051,1.831),p)
        clang(g,sec(f)+.012,.214,rng.uniform(.019,.049),p,rng.uniform(.581,1.144),True)
    step(g,426,.244,-.268,.926,True)
    lift(g,424,.603,.14,.044)
    g.bass(sec(435),.245,39.28,1.27,.14)
    g.wind(sec(435),1.176,.078)
    glass(g,433,82,1.068,.042)
    for p in (-.716,.677):
        t=clock(.586);n=noise(rng,t,353,13736,.217)
        g.put('foley',sec(437)+rng.uniform(0,.029),n*np.exp(-t*9.883)*taper(t,.004,.184),.069,p,.29)
        scatter(g,sec(437),43,1.14,.053,p)
    # Hear the room close around the ear and the wind beyond it.
    g.hush(sec(445),.387,.074,99,983,-.681)
    g.bass(sec(454),.184,47.177,.454)
    g.wind(sec(456),2.41,.069)
    for p in (-.79,.823):water(g,sec(456),2.61,.036,p)
    step(g,464,.211,-.086,.753,True)
    cloth(g,sec(464),.547,.102,.393)
    g.hush(sec(464),.591,.106,143,3421,-.514)
    g.wind(sec(474),1.484,.088)
    g.hush(sec(475),.948,.077,161,1607,.64,True)
    glass(g,466,17,.824,.015)
    # Two sides of the harbour pass the listener, then the close-up has room to breathe.
    sail(g,sec(485),.064,-.716);sail(g,sec(493),.044,.78)
    g.hush(sec(488),.707,.087,83,1978,-.778)
    g.hush(sec(498),.754,.082,193,4160,.836)
    g.bass(sec(505),.133,48.241,.683)
    cloth(g,sec(509),.239,.053,-.743)
    g.snap(sec(519),.116,.744,.112)
    # The first steps ring in the vaulted room, then the sound comes closer.
    # Use the existing boot transients so the reverberant space has one perspective.
    source=g.tracks['foley'].copy()
    for f,level in [(13,1.),(28,.78),(35,.25)]:
        v=source[round(sec(f)*S):round((sec(f)+.18)*S)].mean(axis=1)
        for delay,amp,pan in [(.062,.091,-.75),(.089,.083,.62),(.119,.046,.89),(.139,.039,-.35),(.164,.035,-.529),(.201,.026,.65),(.249,.018,-.71)]:
            g.put('foley',sec(f)+delay,v,level*amp,pan,.26)
    # Small fastening sounds made by the gem pin and cuff. No tonal bed.
    for f,pan,amp in [(36,-.143,.011),(44,-.36,.0062),(65,.14,.008),(80,.19,.0049),(152,-.24,.0083),(254,-.096,.014),(271,.13,.007),(312,.038,.012)]:
        bias=rng.uniform(.86,1.18)
        t=clock(.087)
        c=noise(rng,t,488,3998,.47)*np.exp(-t*314)
        for hz,val,dc in [(492,.32,91),(1123,.37,136),(3417,.25,128)]:
            c+=val*np.sin(TAU*hz*t*bias)*np.exp(-dc*t)
        g.put('foley',sec(f),c*taper(t,.0004,.017),amp,pan,.43)
        g.put('foley',sec(f)+.043,c,amp*.25,pan+.138,.12)
    g.room()
    assert not g.tracks['score'].any() and not g.tracks['voice'].any()
    return g.tracks['foley'],g.tracks['echo']
def strength(x):return float(np.sqrt(np.mean(x*x)))
def fit(track,level=.922):
    t=track.copy()*1.037;heavy=np.abs(t)>.702
    t[heavy]=np.sign(t[heavy])*(.702+(level-.702)*np.tanh((np.abs(t[heavy])-.702)/(level-.702)))
    return t
def make_mix(tryout=None):
    if tryout is not None:
        voice,records=tryout
    else:
        voice,records=speech()
    foley,room=drama()
    loud=np.array([np.sqrt(np.mean(block[:,0]**2)) for block in np.array_split(voice,int(GATE/24*40))])
    a=np.convolve(loud,np.hanning(19)/9,mode='same')
    duck=np.interp(np.arange(len(voice))/(S/40),np.arange(len(a))+.5,a).clip(0,.091)[:,None]/.091
    # Preserve stem headroom before the final true-peak limit.
    foley=np.tanh(foley*.861)*1.104
    fx=fit((foley+room)*(1.137-.403*duck),.904)
    hold=round(.125*S);out=round(.127*S)
    for layer in [fx,voice]:
        layer[-out-hold:-hold]*=fade(np.arange(out)[::-1]/out,1.)[:,None]
        layer[-hold:]=0.
    whole=fit(voice+fx)
    if tryout is not None:return whole,fx
    for name,arr in [('voice',voice),('foley',foley),('stage',fx),('final',whole)]:
        write(A/f'overture_{name}.wav',arr)
        print('AUDIO',name,arr.shape,round(strength(arr),4),round(np.max(np.abs(arr)),4),flush=True)
    write(P/'welcome.wav',whole[:round(INTRO_A/24*S)])
    (QC/'overture_voice.json').write_text(json.dumps(records,indent=1,ensure_ascii=False),encoding='utf8')
    assert np.array_equal(whole,fit(voice+fx)) and not whole[-hold:].any()
    return whole
if __name__=='__main__':make_mix()
