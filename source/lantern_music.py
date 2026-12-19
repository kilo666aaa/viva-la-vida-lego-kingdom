"""‘桥心石’ — small original overture for the 1,428 frame silent picture cut.
Compose at the picture changes.  No audio is loaded here.  Notes are in concert MIDI numbers.
The opening question leaps a fifth and settles a fourth lower. A single stone,
the crown, then the two sides of the bridge answer in different registers."""
from resonance import Stage,S,clock,noise,midi,TAU,taper,fade,write,np,pi,ROOT
from gate_audio import clang,glass
from roomtone import scatter,water,sail,cloth,facet
from gate_casting import loudness
from pathlib import Path
import os,json,time,hashlib
DUR=1428/24
ART=ROOT/'deliver'/'独立预告'/'预告工程'
TEMP=ROOT/'work'/'lantern'
MIX=ART/'桥心石-预告混音.wav'
ORCH=ART/'桥心石-器乐.wav'
FOL=ART/'桥心石-环境与动作.wav'
def key(g,at,n,vol,l=1.92,p=0,soft=0.,hall=.51):
    """A felt hammer, a stretched wire and a darker second string.
    Shorter upper-partial lifetimes let the wood sound through."""
    t=clock(l);f=midi(n);u=t/l;omega=TAU*f*t
    pp=g.rng.uniform(-.03,.03)
    root=f/440;dec=2.4+.43*root
    v=np.zeros_like(t)
    for j,(a,w) in enumerate([(1.,1.),(.48,1.41),(.238,1.97),(.092,2.43),(.116,2.72),(.043,3.92),(.059,4.34),(.032,5.43)],1):
        if j*f>11800:continue
        phase=omega*j*np.sqrt(1+.000098*j**2)+pp*j+.39*np.sin(1.44*j)
        y=np.sin(phase)
        if j<4:y=.69*y+.31*np.sin(phase*(1.00091+j*.00011)+.24)
        v+=y*np.exp(-u*dec*w)*(a/(1+soft*(j-1)*.5))
    h=clock(min(.137,l));tap=noise(g.rng,h,460,3750,.36)*np.exp(-h*96)
    v[:len(h)]+=tap*.125*(1.-soft*.58)
    env=taper(t,.0021+soft*.009,min(l*.26,.337))
    g.put('score',at,v*env,vol,p,hall)
def box(g,at,n,vol=.052,l=1.3,p=0):
    t=clock(l);u=t/l;phase=TAU*midi(n)*t
    v=.735*np.sin(phase)*np.exp(-u*3.21)
    for k,gain,tau in [(2.012,.187,6.8),(3.179,.121,13.1),(4.142,.068,10),(5.55,.051,19)]:
        v+=gain*np.sin(k*phase+.44)*np.exp(-tau*u)
    g.put('score',at,v*taper(t,.002,.17*l),vol,p,.655)
def line(g,at,n,length,v,pan=0,kind='bow',accent=0.,rev=.44):
    """Individual bows, brass and low stopped strings. Independent drift and chair pan."""
    t=clock(length);f=midi(n);r=g.rng;u=t/length
    if kind=='brass':
        coeff=[.91,.464,.427,.221,.131,.137,.111,.082,.056,.066,.031,.026,.016];a=.115;rel=.268;start=1.55;parts=2
    elif kind=='reed':
        coeff=[.922,.21,.283,.094,.107,.038,.038,.008,.018];a=.101;rel=.235;start=.77;parts=1
    elif kind=='spic':
        coeff=[.859,.447,.336,.186,.13,.109,.059,.041,.021];a=.019;rel=length*.65;start=.641;parts=2
    else:
        coeff=[.851,.593,.36,.251,.193,.162,.119,.094,.086,.053,.062,.043];a=.346;rel=.69;start=.65;parts=3
    attack=min(a*(1.-accent*.52),length*.31)
    if kind=='spic':
        base=taper(t,attack,rel)*np.exp(-t/length*1.62)
    else:
        base=taper(t,attack,min(rel,length*.38))*(.797+.242*np.sin(pi*u)**2+.069*np.sin(u*4.781+1.2))
    swell=fade(t,attack*1.58)*fade(length-t,min(rel,length*.36))
    for k in range(parts):
        ph=r.uniform(-pi,pi)
        drift=(k-(parts-1)*.5)*(.0021 if kind!='brass' else .0014)+r.uniform(-.00083,.00083)
        vib_hz=r.uniform(4.32,5.83);bend=.00227 if kind=='bow' else .00148
        tt=t*(1+drift)+(.000135 if kind=='bow' else .000048)*np.sin(6.8*t+ph)
        tt+=np.sin(t*TAU*vib_hz+ph)*bend/TAU/vib_hz*swell
        tt-=start*.00081*(1.-np.exp(-32*t))
        phase=TAU*f*tt+ph
        # Fourier pressure wave with separate breath / brassy attack.
        y=np.zeros_like(t);z=np.zeros_like(t)
        for j,amp in enumerate(coeff,1):
            if j*f>12400:continue
            fac=np.sin(j*phase+.199*j*j+ph*.69)*(amp*r.uniform(.79,1.154))
            if j<3:y+=fac
            else:z+=fac
        stem=y+z*((.18+.82*swell) if kind=='brass' else (.46+.54*swell))
        if kind=='brass':stem=.94*np.tanh(stem*1.34)
        if kind=='spic':stem=stem*(1+.43*np.exp(-t*21))
        g.put('score',at+(k*.011 if kind!='spic' else k*.004),stem*base,v/(parts**.63),pan+(.114*(k-1) if parts>1 else 0),rev)
def bed(g,at,length,chord,level,kind='bow',acc=0):
    for j,n in enumerate(chord):
        pos=(.039,-.352,.391,-.559,.511,-.212)[j%6]
        if n<=44:pos*=.43
        line(g,at+.008*j,n,length*(1.-j*.005),level*(1 if j==0 else .858 if j<4 else .714),pos,kind,acc)
def skin(g,at,v,f=89,d=.637,p=0):
    t=clock(d);bend=TAU*f*(t+.0127*(1.-np.exp(-t*43.)))
    x=.757*np.sin(bend)+.392*np.sin(bend*1.589-.3)*np.exp(-t*5.7)+.247*np.sin(bend*2.14)*np.exp(-t*12)
    y=noise(g.rng,t,227,3759,.342)*.34*np.exp(-t*66)+noise(g.rng,t,76,322,.54)*.16*np.exp(-t*15)
    g.put('score',at,(x*np.exp(-t*4./d)+y)*taper(t,.00128,.19*d),v,p,.336)
def arpeggio(g,when,step,notes,volume,decay=.884,pan=-.25):
    for j,n in enumerate(notes):
        if not n:continue
        v=volume*(1,.674,.517,.858,.714,.639)[j%6]*g.rng.uniform(.938,1.064)
        a=when+j*step+g.rng.uniform(-.005,.006)
        key(g,a,n,v,decay,pan+.091*(j%5),.43)
def melody(g,start,step,pitches,amp,voice='reed',p=-.137):
    for offset,n,d,gain in pitches:
        line(g,start+offset*step,n,d*step+.067,amp*gain,p,voice,.827,.563)
def score(g):
    # The question and a faint countervoice from the far end of the bridge.
    key(g,.019,50,.083,3.665,-.13,.872)
    key(g,.056,74,.129,2.27,-.324,.28)
    key(g,.621,81,.093,1.81,.223,.28)
    key(g,1.316,76,.101,2.13,.041,.37)
    bed(g,.15,2.945,[38,57,64],.0243)
    key(g,1.98,77,.063,1.52,-.42,.427)
    key(g,2.344,74,.056,1.84,.084,.315)
    bed(g,2.036,2.483,[34,53,60,62],.031)
    arpeggio(g,2.489,.272,[46,53,60,65,69,74,77],.057,1.504,-.294)
    g.toll(3.606,69,.056,.78,.362,True)
    box(g,4.403,81,.089,1.317,.238)
    bed(g,4.197,1.532,[33,52,61,67],.031)
    key(g,4.451,45,.068,1.127,.04,.71)
    box(g,4.79,76,.046,1.019,-.211)
    box(g,5.284,73,.038,.61,-.04)
    # A twelve-pulse court dance across each pair of camera moves.
    step=(10+2/24-5.75)/12
    for m,notes,chord in [(0,[38,57,62,69,65,57],[38,50,57,65]),(1,[36,55,64,67,65,62],[36,55,58,64]),
                          (2,[34,53,62,65,69,72],[34,53,62,69]),(3,[31,50,57,64,62,57],[31,50,57,60])]:
        here=5.75+step*6*m
        le=step*6+.192 if m<3 else 1.285
        bed(g,here-.049,le,chord,.041 if m<2 else .034,'bow',.824)
        arpeggio(g,here,step,notes if m<3 else notes[:3],.077,1.135)
        n=6 if m<3 else 3
        for j in range(n):
            if j in (0,2,3,5):
                line(g,here+j*step,notes[0]+(12 if j in (0,3) else 19),.292,.069 if j==0 else .043,.236,'spic',.8)
            if j in (0,3,5):skin(g,here+j*step,.152 if j==0 else .102 if j==3 else .059,73.413 if j==0 else 110,.795 if j==0 else .373,-.12 if j==5 else .063)
            if j in (1,2,4):box(g,here+j*step,notes[j]+12,.032,.837,.285)
    melody(g,5.765,step,[(0,62,2.11,1.),(2,69,1.06,.945),(3,64,1.88,.87),(5,65,1.06,.84),
                         (6,67,3.13,1.),(9,64,1.49,.83),(10.5,62,1.138,.72)],.068,'brass')
    melody(g,10.097,step,[(0,65,1.73,1.),(2,69,1.02,.835),(3,72,1.753,1.),(4.73,70,1.237,.91),(6,69,1.578,.913),(7.5,67,1.02,.543)],.045,'reed',.174)
    g.toll(6.809,50,.046,3.811,-.564)
    g.toll(8.943,57,.041,2.897,.513)
    box(g,11.146,84,.041,1.303,-.402)
    # A flower in the missing block. Break the meter before the crack.
    key(g,13.633,74,.089,1.712,-.327,.639)
    key(g,14.375,81,.045,.84,.326,.388)
    bed(g,13.998,2.95,[33,52,58,64],.021)
    line(g,15.528,37,1.52,.043,-.026,'bow',.188)
    key(g,16.281,34,.071,1.42,.1,.81)
    for j,n in enumerate((74,81,76,79,86,88)):
        box(g,17.026+j*.202,n,.073*(1.-.089*j),1.28,-.51+j*.192)
    g.toll(17.557,62,.036,1.069,.132,True)
    # The dragon glides across a sustained, open fifth. Violins respond across the left bank.
    bed(g,18.436,2.871,[26,45,53,62],.049,'brass',.11)
    bed(g,18.442,2.858,[38,50,57,65,69],.035,'bow',.241)
    line(g,18.651,74,1.327,.037,.381,'bow',.44)
    line(g,19.87,76,1.181,.033,.287,'bow',.39)
    for i,tone in enumerate((38,38,45,38,48,45)):
        line(g,18.625+i*.396,tone,.353,.066,-.231,'spic',.433)
    for j,chord in enumerate([[34,53,62,69],[31,50,58,65],[33,52,58,61]]):
        when=21.+j*2.
        bed(g,when-.065,2.334,chord,.047 if j<2 else .055,'bow',.883)
        bed(g,when,1.502,[chord[0],chord[1]-12,chord[2]-12],.047,'brass',.751)
        for k in range(8):
            n=chord[0]+[12,19,24,12,19,12,12,24][k]
            line(g,when+.25*k,n,.299,.062 if k not in (0,3,5) else .098,(-.25,.34)[k%2],'spic',1.)
            if k in (0,3,5,6,7):
                skin(g,when+.25*k,[.174,.09,.14,.151,.078,.148,.066,.075][k],(73.4,110.,146.83)[k%3],.745 if k in (0,3,5) else .318,.22 if k in (3,7) else -.25)
    melody(g,21.,.5,[(0,65,1.83,.89),(2,64,1.981,.873),(4,62,1.901,1.),(6,58,1.897,.871),(8,61,3.82,1.)],.047,'brass',.107)
    # The metronome is lost with the crown.
    key(g,27.016,38,.117,3.247,-.046,.56)
    bed(g,26.913,3.121,[38,45,53,64],.033,'bow',.511)
    for at,n,v in [(27.17,81,.087),(27.754,76,.077),(28.525,69,.058),(29.358,65,.041)]:box(g,at,n,v,1.93,.063)
    # The crown no longer sounds above the player. Its three notes are picked up by the child.
    key(g,30.348,50,.066,2.983,-.501,.813)
    key(g,31.074,57,.042,2.121,.057,.796)
    key(g,31.55,64,.044,1.45,.284,.67)
    bed(g,31.913,3.478,[34,53,62,69],.023)
    for i,n in enumerate([62,69,64,65,62]):
        key(g,32.119+i*.531,n,.081*(1,.736,.942,.741,.681)[i],1.879,-.08+.071*i,.645)
    bed(g,34.585,3.601,[43,50,59,64],.0245)
    key(g,34.846,74,.083,2.462,-.263,.52)
    key(g,35.389,81,.078,2.201,.19,.36)
    key(g,35.99,76,.086,2.413,.097,.453)
    key(g,36.489,78,.075,2.568,-.213,.377)
    key(g,37.194,74,.064,2.142,.26,.582)
    line(g,34.923,59,1.007,.041,-.39,'reed',.25)
    line(g,35.923,64,1.861,.033,-.33,'reed',.12)
    # Gold brick by gold brick. A work song rhythm becomes the bridge.
    bed(g,37.698,2.389,[33,52,57,62,66],.034,'bow',.363)
    arpeggio(g,37.833,.243,[45,52,57,62,64,66,69,76],.081,1.398,-.465)
    for t,v,n in [(37.834,.147,82.),(38.56,.091,112.),(39.074,.11,146.),(39.501,.066,166.)]:skin(g,t,v,n,.47,.054)
    up=117/24/18
    for k,(h,c) in enumerate([([38,54,57,64,69],[50,57,62,64,66,69]),([35,54,62,69],[47,54,59,62,66,69]),([31,50,59,64],[43,50,57,59,62,67])]):
        t=955/24+6*k*up
        bed(g,t-.078,up*6+.276,h,.0371,'bow',.744)
        arpeggio(g,t,up,c,.063,1.065,-.34)
        for j in range(6):
            if j in (0,3,5):skin(g,t+j*up,.141 if j==0 else .089 if j==3 else .064,73.4 if j==0 else 109.94,.761 if j==0 else .489,.132)
            if j!=4:line(g,t+j*up,h[0]+(12 if j%2==0 else 19),up+.059,.078 if j in (0,3) else .053,.308,'spic',.866)
    melody(g,955/24,up,[(0,62,2.37,.872),(2.5,69,1.69,.95),(4,64,1.692,.84),(6,66,3.08,1.),(9,69,2.971,.88),(12,71,2.469,.987),(14.5,69,1.394,.87),(16,67,1.721,.772)],.053,'brass')
    # The question is left hanging until the nod. No cadence underneath his eyes.
    key(g,44.724,74,.071,2.664,-.222,.703)
    key(g,45.478,81,.049,2.693,.117,.78)
    bed(g,46.07,2.874,[33,52,59,62],.016)
    box(g,47.154,76,.074,1.674,.047)
    key(g,47.209,64,.041,1.441,.152,.747)
    g.toll(48.098,57,.038,1.426,-.245,True)
    for j,n in enumerate([45,52,57,62,64,69]):
        key(g,48.317+j*.212,n,.045,1.471,-.535+j*.17,.422)
    box(g,49.501,78,.101,2.261,.013)
    # Open sea, rising major sixth, all the ports have light.
    bed(g,50.29,3.391,[38,50,57,64,66,69],.044,'bow',.381)
    bed(g,50.424,2.784,[26,45,54,62],.051,'brass',.647)
    skin(g,50.5,.224,73.414,1.38)
    arpeggio(g,50.51,.401,[50,57,62,66,69,76],.087,1.952,-.48)
    melody(g,50.501,.398,[(0,74,1.854,.953),(2,81,1.047,.877),(3,76,1.783,.92),(5,78,2.335,.89),(7.5,74,3.38,.831)],.044,'bow',-.181)
    melody(g,50.515,.398,[(0,62,1.967,.873),(2,69,1.151,.797),(3,64,1.847,.826),(5,66,2.416,.815),(7.5,62,3.616,.665)],.049,'brass',.226)
    bed(g,52.926,2.957,[31,50,59,62,69],.032,'bow',.463)
    arpeggio(g,52.916,.401,[43,50,59,62,69,74],.062,1.864,-.4)
    box(g,54.285,81,.045,2.526,.413)
    bed(g,54.683,2.317,[38,45,54,64],.021,'bow',.381)
    key(g,55.036,76,.063,2.12,-.219,.44)
    box(g,56.796,69,.056,1.292,-.122)
    for j,n in enumerate([38,50,57,66,74]):
        key(g,57.199+j*.008,n,(.123,.073,.053,.054,.077)[j],2.218,(.0,-.171,.284,-.411,.228)[j],.497)
    box(g,57.23,86,.067,1.816,.147)


def actions(g):
    r=g.rng
    def contact(at,tune,level,pos,weight=.54):
        g.snap(at,level,tune,pos)
        g.bass(at+.003,level*weight,79*tune,.326,pos*.55)
    def force(at,pos,vol,low=43,d=1.67):
        g.bass(at,vol,low,d,pos*.341)
        g.wind(at+.018,d*.822,vol*.279)
        clang(g,at+.008,.728,vol*.246,pos,.673)
        scatter(g,at+.038,12,.622,.222*vol,pos)
    def wing(at,vol,p,rate):
        t=clock(.482/rate);u=t/len(t)*S
        y=noise(r,t,128*rate,1247*rate,.56)*.528+noise(r,t,625*rate,5830*rate,.271)*.183
        y+=noise(r,t,55*rate,332*rate,.373)*.664
        amp=np.exp(-((u-.383)*5.51)**2)+.392*np.exp(-((u-.692)*14.16)**2)
        g.put('foley',at-.18/rate,taper(t,.031,.058)*amp*y,vol,p,.345)
    def insect(t0,f0,vol,pos):
        t=clock(.262);u=t/.262
        a=TAU*f0*(t+.149*np.sin(t*18.421)/18.421-.09*t*t)
        g.put('foley',t0,(np.sin(a)+.18*np.sin(2.02*a))*taper(t,.062,.183),vol,pos,.441)
    # His hand, the separation, spinning and the bolt engaging in the crown.
    water(g,0.,2.938,.0121,.564)
    cloth(g,.061,.317,.046,-.188);cloth(g,.64,.36,.033,.29)
    contact(.367,1.352,.042,-.22,.21)
    cloth(g,1.233,.493,.026,-.117)
    g.hush(1.417,.497,.018,97,1264,.227)
    contact(1.866,.957,.137,.126)
    g.snap(1.923,.096,1.486,-.191);facet(g,1.946,.867,.042,-.13)
    g.bass(1.94,.129,54.944,1.162)
    for here,pos,amp in [(2.465,.335,.022),(3.096,-.377,.036),(3.75,.352,.046)]:
        wing(here,amp,pos,1.47);scatter(g,here-.044,4,.181,.027,pos)
    g.hush(3.012,1.359,.038,153,2931,-.566)
    contact(4.351,1.025,.137,.061)
    clang(g,4.36,.928,.061,.023,1.072)
    contact(4.461,.592,.097,-.071)
    cloth(g,4.786,.447,.038,.017)
    contact(5.268,.809,.165,.0)
    scatter(g,5.284,17,.341,.046,.062)
    g.hush(5.246,1.765,.063,54,1793,.712)
    # The backward camera clears the palace at frame 371.
    for side in [-.688,.688]:
        for j in range(4):
            tm=5.891+.279*j+r.uniform(-.033,.033)
            clang(g,tm,.192,.041-.004*j,side,.967+.105*j);cloth(g,tm-.091,.221,.042,side)
    force(7.038,.117,.154,48.9,1.954)
    g.wind(7.273,3.212,.041)
    sail(g,8.066,.043,-.518)
    for at,f,p in [(8.436,1863,.424),(8.611,2076,.567),(9.097,1539,.381)]:insect(at,f,.013,p)
    water(g,9.947,3.863,.023,.63);water(g,10.156,3.402,.016,-.357)
    sail(g,10.466,.064,-.688);sail(g,11.503,.046,.672)
    g.snap(11.568,.059,.482,-.683)
    for j in [0,1,2]:scatter(g,11.21+.684*j,9,.53,.017,.714-j*.611)
    # The low crack starts below the flower, not on the high flower note.
    water(g,13.243,2.618,.0104,-.47)
    cloth(g,13.55,.48,.043,.087)
    contact(13.888,1.462,.048,-.26,.277)
    g.hush(14.618,.867,.052,93,1127,-.392)
    g.bass(14.959,.114,48.91,1.259,.11)
    for j,(when,pos) in enumerate([(15.271,.181),(15.552,-.26),(15.788,.127),(16.271,-.147),(16.686,.273)]):
        contact(when,.51+j*.092,.092+.014*j,pos)
        scatter(g,when,7+j,.217,.044+j*.008,pos)
    force(15.639,-.136,.193,46.25,1.201)
    glass(g,379,22,.885,.0174)
    # Several tiny wings become one large, much slower downstroke.
    glass(g,408,15,.836,.022)
    facet(g,17.037,.841,.053,-.27)
    for j in range(6):
        wing(17.139+.25*j,.046+.008*j,-.413+j*.134,2.51-j*.112)
    insect(17.581,1552,.022,.411);insect(17.866,2076,.023,.472)
    g.hush(18.259,.469,.041,39,1105,-.422)
    for t,v,p in [(18.734,.137,-.482),(19.598,.124,.024),(20.456,.081,.62)]:wing(t,v,p,.614)
    force(18.689,-.17,.163,36.714,1.943)
    g.wind(18.754,2.557,.031)
    # The knight catching him, retreating footfalls, a collapsing span.
    cloth(g,20.845,.287,.075,-.222)
    clang(g,21.035,.482,.087,-.221,1.146)
    for i,at in enumerate([21.188,21.521,21.809,22.093,22.35,22.701]):
        contact(at,.69 if i%2 else .792,.123-i*.007,-.346+i*.052)
        clang(g,at+.027,.24,.031,-.42,.786)
    water(g,22.237,3.551,.058,-.714);water(g,22.408,3.088,.069,.63)
    for t,p in [(22.303,.61),(22.626,.125),(22.948,-.26),(23.168,.196),(23.738,-.1)]:
        force(t,p,.155 if t!=22.948 else .231,41.21+r.random()*11.,1.017)
        scatter(g,t,19,.726,.0616,p)
    g.hush(24.17,.925,.054,61,821,.722)
    for t,p,h in [(25.,.254,.283),(25.476,-.514,.153),(26.121,.527,.109)]:
        force(t,p,h,36.708+r.random()*5.5,2.036)
        scatter(g,t,42,1.032,.077,p);glass(g,1+round(t*24),12,.812,.023)
    g.hush(26.873,.454,.062,131,3049,-.348)
    contact(27.023,.821,.13,.094,.491)
    g.wind(27.074,1.489,.043)
    clang(g,27.536,.549,.046,.272,.903)
    g.hush(27.796,.93,.052,93,2117,.408)
    wing(28.725,.102,.225,.841)
    scatter(g,28.809,16,.769,.045,-.046)
    glass(g,697,12,.79,.015)
    # Three rebounds on the stone floor before the room becomes quiet.
    for t,amp,f0,p in [(30.259,.167,.801,-.17),(30.609,.088,.987,.166),(30.837,.051,1.164,.09)]:
        contact(t,f0,amp,p)
        clang(g,t+.006,1.27 if t<30.4 else .371,amp*.691,p,f0*.841)
    scatter(g,30.426,13,.874,.031,-.314)
    cloth(g,32.107,.361,.028,-.253)
    contact(32.738,1.171,.123,.089)
    g.snap(32.792,.059,1.457,-.19);facet(g,32.85,.729,.043,.064)
    g.hush(32.824,.571,.016,283,3119,.47)
    water(g,34.19,4.147,.0137,-.464)
    cloth(g,34.934,.561,.036,.322)
    cloth(g,35.759,.841,.022,-.164)
    contact(36.624,1.469,.041,.084,.131)
    cloth(g,37.012,.391,.029,-.341)
    # From hand to hand. The gold falls just beyond the edge and the river breathes in.
    for t,p in [(37.875,-.54),(38.358,-.193),(38.789,.201)]:
        contact(t,.857,.087,p);clang(g,t+.047,.292,.036,p,1.062)
    g.hush(38.488,.799,.058,87,2899,.495)
    wing(39.491,.099,.044,1.177)
    g.hush(39.289,.676,.073,177,2942,-.271)
    g.snap(39.941,.153,.837,.026);g.bass(39.941,.235,48.99,1.533)
    water(g,39.713,2.562,.072,.539);water(g,39.812,2.213,.053,-.561)
    glass(g,960,21,1.245,.0211)
    for i in range(17):
        u=i/16.;p=(1 if i%2 else -1)*(.911-.754*u)
        tm=40.136+u*3.942+r.uniform(-.056,.061)
        contact(tm,.73+.478*u,.078+.033*u,p)
        scatter(g,tm+.017,8,.224,.037,p)
        if i%3==1:facet(g,tm+.027,.43,.018,p)
    g.hush(42.757,1.218,.025,82,1688,-.455)
    g.wind(43.641,1.068,.033)
    # He waits for the child's assent. The single nested lugs meet 19 frames into shot 19.
    water(g,44.367,5.106,.011,-.687)
    cloth(g,44.855,.671,.017,.189);cloth(g,45.794,.393,.021,-.278)
    cloth(g,46.942,.325,.024,-.37)
    g.snap(47.112,.021,1.641,-.285)
    cloth(g,48.267,.666,.032,.31)
    g.hush(48.446,.729,.034,194,2786,-.229)
    contact(49.167,.986,.175,.022,.851)
    g.snap(49.224,.108,1.314,-.12);facet(g,49.263,1.682,.061,.056)
    glass(g,1198,18,.712,.019)
    g.hush(49.324,1.24,.061,68,1365,.537)
    g.bass(50.51,.207,36.709,2.702,.0)
    water(g,50.262,5.784,.021,-.644);water(g,50.397,5.6,.017,.714)
    for i in range(3):wing(51.157+i*1.23,.087-i*.023,-.413+i*.268,.707)
    sail(g,51.256,.056,.589);sail(g,52.943,.033,-.712)
    g.wind(51.112,5.204,.029)
    # A dry close-up of the film's last sound, on the title animation contact.
    g.hush(56.706,.525,.021,212,3637,-.197)
    hit=(1361+12)/24.
    contact(hit,1.041,.176,.073,.838)
    facet(g,hit+.007,1.238,.042,-.089)
    scatter(g,hit+.087,12,.739,.023,.111)


def hall(raw,seed,length,density):
    """Seeded diffuse hall. Low and high end decay more quickly than the string band."""
    r=np.random.default_rng(seed)
    count=len(raw);n=1<<(count+round(length*S)-1).bit_length()
    stereo=np.zeros_like(raw)
    t=clock(length)
    for channel in range(2):
        tail=noise(r,t,155.,6300.,.07)*np.exp(-t*6.87/length)
        tail+=.514*noise(r,t,96.,1639.,.22)*np.exp(-t*6.14/length)
        tail*=fade(t-.036,.069)
        tail/=max(np.linalg.norm(tail),1.e-8)
        for delay,gain in [(.025,.25),(.036,-.201),(.053,.189),(.077,.103),(.129,-.138)]:
            tail[round(S*(delay+r.uniform(-.006,.005)))]+=gain
        send=.797*raw[:,channel]+.203*raw[:,1-channel]
        convolved=np.fft.irfft(np.fft.rfft(tail,n)*np.fft.rfft(send,n),n)[:count]
        stereo[:,channel]=convolved*density
    return stereo
def mix(st,fx,write_receipt=True):
    # Smooth linked limiting preserves direction. One envelope for both printable stems.
    import cv2
    cv2.setNumThreads(1)
    prev=TEMP/'meter.wav'
    total=st+fx
    edges=taper(clock(DUR),.003,.318)
    total*=edges[:,None]
    orig=abs(total).max()
    post=.764/orig;write(prev,total*post)
    pre=loudness(prev)
    target=-16.3
    gain=post*10.**((target-pre['lufs'])/20)
    for j in range(3):
        peak=np.max(np.abs(total),axis=1).astype('f')*gain
        # maximum over a 21ms window, then smooth it over 16ms, no overshoot.
        cap=cv2.dilate(peak[:,None],np.ones((915,1),np.uint8)).ravel()
        duck=1/(1+(cap/.802)**6)**(1/6)
        envelope=cv2.blur(duck[:,None],(1,699)).ravel()
        common=(edges*gain*envelope)[:,None]
        base,acts=st*common,fx*common
        joined=base+acts
        assert max(abs(acts).max(),abs(base).max(),abs(joined).max())<.995
        write(MIX,joined)
        actual=loudness(MIX)
        if abs(actual['lufs']-target)<.25 or j==2:break
        gain*=10**((target-actual['lufs'])/20)
    write(ORCH,base);write(FOL,acts)
    print('MASTER',actual,'gain',round(gain,5),'stereo correlation',round(float(np.corrcoef(joined.T)[0,1]),3),flush=True)
    stats=dict(title='桥心石',duration=DUR,picture_frames=1428,rate=S,channels=2,bits=16,master=actual,sources={},stems='Two synchronized layers. Add at unity gain.',events=[])
    for p in (MIX,ORCH,FOL):
        stats['sources'][p.name]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'level':loudness(p)}
    for title,s,e in [('拿走金砖',0,5.75),('加冕与王城',5.75,13.625),('桥裂',13.625,17.),('鸟翼与龙翼',17.,21.),('塌陷',21.,27.),('坠落',27.,32.08),('花',32.08,37.83),('起桥',37.83,44.667),('等待',44.667,48.375),('锁入',48.375,50.5),('重生',50.5,56.708),('片名',56.708,DUR)]:
        block=joined[round(S*s):round(S*e),:]
        rms=20*np.log10(np.sqrt(np.mean(block**2)))
        peak=20*np.log10(abs(block).max())
        stats['events'].append([title,s,e,round(float(rms),3),round(float(peak),3)])
    print(stats['events'],flush=True)
    if write_receipt:(ART/'混音记录.json').write_text(json.dumps(stats,ensure_ascii=False,indent=1),'utf8')
    assert actual['true_peak_dbfs']<=-1.35
def remaster(st,echo,fx,fxecho):
    music=st+hall(echo,8115,2.88,.784)
    action=fx+hall(fxecho,9198,1.88,.923)
    mix(music,action)
if __name__=='__main__':
    import sys
    t0=time.monotonic()
    if 'cache' in sys.argv:
        st,echo=np.load(TEMP/'orchestral.npy')
    else:
        g=Stage(DUR,5242801);score(g)
        st,echo=g.tracks['score'],g.tracks['echo']
        np.save(TEMP/'orchestral.npy',np.stack([st,echo]).astype('f'),allow_pickle=False)
        del g
    print('ORCHESTRA',round(time.monotonic()-t0,2),flush=True)
    if 'reuse' in sys.argv:
        fx,fxecho=np.load(TEMP/'fx.npy')
    else:
        g=Stage(DUR,9375402);actions(g)
        fx,fxecho=g.tracks['foley'],g.tracks['echo']
        assert not np.any(g.tracks['voice']) and not np.any(g.tracks['score'])
        np.save(TEMP/'fx.npy',np.stack([fx,fxecho]).astype('f'),allow_pickle=False)
        del g
    print('SOUNDSTAGE',round(time.monotonic()-t0,2),flush=True)
    remaster(st,echo,fx*.88,fxecho*.88)
    print('DONE',round(time.monotonic()-t0,2),flush=True)

