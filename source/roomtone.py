"""A small acoustic stage. Only air, water, moving cloth, hard surfaces and the bird.
No music file is opened by this module. The clock starts at the first frame of the long walk."""
from resonance import Stage,S,clock,taper,fade,noise,pi,TAU,np
def cloth(g,at,length,gain,pan):
    t=clock(length)
    x=.58*noise(g.rng,t,310,2200,.51)+.33*noise(g.rng,t,2100,7950,.51)
    env=taper(t,.42*length,.575*length)
    g.put('foley',at,env*(.72+.27*np.sin(22*t+pan*11))*x,gain,pan,.143)
def scatter(g,at,n,span,gain,pan):
    # Tiny hard, dissimilar cast pieces moving together and settling at different times.
    for i in range(n):
        j=g.rng.uniform(0,1)
        t=clock(.084);phi=g.rng.uniform(0,TAU)
        v=.34*noise(g.rng,t,432,5000,.24)*np.exp(-t*168)
        for f,a in ((517.,.54),(894.,.36),(2937.,.29),(4572.,.12)):
            v+=a*np.sin(TAU*f*g.rng.uniform(.745,1.345)*t+phi)*np.exp(-t*(83+f*.014))
        v*=taper(t,.00044,.006)
        g.put('foley',at+span*j,v,gain*g.rng.uniform(.25,1.)*(1-j*.51),pan+g.rng.uniform(-.28,.28),.26)
def facet(g,at,d,loud,pan):
    # The tiny bright edge of the gold piece. A single, decaying inharmonic impact.
    t=clock(d);v=t*0.
    for hz,vol,tau in [(673.,.46,4.9),(1168.,.73,4.1),(1963.,.47,5.4),(2820.,.35,9.6),(4271.,.19,14.4),(6703.,.081,21.)]:
        v+=np.sin(TAU*hz*t+.045*np.sin(t*32.))*np.exp(-t*tau/d)*vol
    g.put('foley',at,v*taper(t,.0019,d*.21),loud,pan,.58)
def water(g,at,l,level,pan):
    t=clock(l)
    face=noise(g.rng,t,209,2786,.91)
    spray=noise(g.rng,t,817,8642,.64)
    body=noise(g.rng,t,77,403,.55)
    var=noise(g.rng,t,.34,2.27,.33)
    swell=(.67+.224*np.sin(t*4.74+1.932*pan)+.087*np.sin(t*11.84+pan)+.184*var).clip(.083,1.46)
    env=taper(t,.42,l*.27)
    g.put('foley',at,(.5*body+.62*face+.28*spray*swell)*env*swell,level,pan,.126)
    for i in range(round(l*5)):
        u=g.rng.random();t=clock(g.rng.uniform(.024,.105));f=g.rng.uniform(440,2820)
        v=np.sin(TAU*f*(t+t**2*g.rng.uniform(2.37,6.71)))*np.exp(-t*79)
        g.put('foley',at+u*l,taper(t,.00086,.014)*v,level*g.rng.uniform(.23,.87)*np.sin(pi*u),pan+g.rng.uniform(-.34,.34),.048)
def sail(g,when,vol,pos):
    t=clock(.52)
    rate=np.exp(-((t-.208)*6.52)**2)
    k=256+105*rate+17*np.sin(t*54)
    a=np.cumsum(TAU*k/S)
    timbre=.428*np.sin(a)+.128*np.sin(a*2.17)+.164*np.sin(3.7*a)+.295*noise(g.rng,t,125,1892,.4)
    v=timbre*taper(t,.139,.243)*(.33+.45*np.sin(31*t)**2+.171*np.sin(67*t))
    g.put('foley',when,v,vol,pos,.15)
def footsteps(g,early=False):
    # Two planted boots. The small shuffle is from the toe resting on the disc.
    steps=[(.046,.039,.11,.85),(.4197,.168,-.17,1.02),(.9207,.196,.15,.932),(1.179,.055,-.083,1.14)]
    if early:steps=[(.034,.101,-.12,1.03),(.303,.159,.121,.94),(.48,.049,-.11,1.17)]
    for tm,lvl,pan,sp in steps:
        t=clock(.228)
        a=noise(g.rng,t,267,2527,.17)*np.exp(-t*82)*.258
        for hz,amp,tau in [(128.,.65,43),(241,.184,48),(354,.319,61),(882,.216,85),(1964,.237,177),(3187,.117,217)]:
            a+=np.sin(TAU*hz*sp*t)*amp*np.exp(-tau*t)
        g.put('foley',tm,a*taper(t,.00061,.017),lvl,pan,.46)
        g.snap(tm+.016,lvl*.346,1.07*sp,pan)
        if tm>.3:cloth(g,tm-.23,.224,.0103,pan)
    g.wind(0.,3.011 if early else 3.846,.0072)
def courtyard(g):
    # Off-axis pendants, clothing and plastic hands. Several small pockets of
    # motion start answering one another, with a very damp reflection from the doors.
    for pan in (-.84,.71):
        t=clock(5.255);v=noise(g.rng,t,142,667,.4)
        w=noise(g.rng,t,661,2068,.32)
        env=taper(t,.573,.722)*(.78+.27*np.sin(4.75*t+pan*6)+.132*np.sin(9.1*t+2*pan))
        g.put('foley',7.573,(.82*v+.143*w)*env,.0124,pan,.336)
    groups=[(8.427,-.611,.50),(8.784,.553,.61),(9.177,.18,.67),(9.604,-.34,.82),(10.133,.78,.68),
            (10.513,-.57,.92),(11.068,.186,.778),(11.553,-.26,.564)]
    for at,p,weight in groups:
        cloth(g,at-.085,g.rng.uniform(.271,.508),.031*weight,p)
        scatter(g,at,9,.372,.037*weight,p)
        g.snap(at+.037,.029*weight,g.rng.uniform(.87,1.13),p)
    for at,pan,amp in [(8.567,.099,.071),(9.508,-.248,.039),(10.341,.296,.047),(11.629,.078,.049)]:
        g.snap(at,amp,1.317,pan)
        cloth(g,at-.144,.282,.033,pan)
def course(g):
    cloth(g,1.189,.564,.021,-.307)
    g.hush(1.477,.427,.017,106,2403,.086)
    g.snap(1.81,.085,1.428,.23)
    facet(g,1.885,1.59,.082,.286)
    g.hush(1.676,.567,.096,68,1116,-.197)
    g.hush(2.077,1.017,.049,88,460,.62,reverse=True)
    g.bass(2.011,.227,47.6,1.734,.001)
    g.wind(2.058,5.94,.023)
    for j in range(2):water(g,2.565+.175*j,4.81,.0218,-.81 if j==0 else .83)
    sail(g,3.483,.029,-.653);sail(g,4.182,.019,.72)
    # A single line under tension, then a wooden block striking the mast.
    g.snap(4.108,.048,.567,-.615)
    g.hush(5.747,.937,.021,73,1095,.387)
    g.wind(5.887,3.319,.025)
    g.hush(6.612,.71,.032,97,1634,-.592)
    for tm,p in [(6.84,-.74),(7.136,.61),(7.411,-.84),(7.642,.744),(7.807,-.397)]:
        cloth(g,tm,.337,.036,p)
    courtyard(g)
    # A wing comes in from the audience's left and drops over the boy's hand.
    cloth(g,11.672,.286,.036,-.9)
    g.snap(12.121,.048,1.437,.044)
    g.hush(11.855,.488,.031,259,3411,-.58)
def finish(g):
    for at,p,gain in [(12.264,-.44,.036),(12.792,-.21,.031),(13.343,.18,.03),(13.884,.48,.023),
                      (14.427,.51,.047),(14.977,.329,.049),(15.521,-.048,.024)]:
        cloth(g,at,.263,gain,p);cloth(g,at+.163,.132,gain*.47,p)
        g.snap(at+.093,gain*.44,1.574,p)
    facet(g,12.416,.617,.035,-.22)
    g.hush(14.239,.548,.024,294,3107,.287)
    water(g,14.427,3.799,.0129,.544)
    g.wind(14.398,3.264,.014)
    g.hush(14.724,.756,.019,93,1094,.57,True)
    g.hush(16.187,1.847,.0177,274,1547,-.515)
    scatter(g,16.382,11,1.11,.019,-.404)
    start=453/24
    # Two small gears describe the two halves of the gold title.
    g.bass(start+.014,.113,49.6,.913)
    for j in range(7):
        t=start+.012+j*.117
        for p in [-1,1]:
            g.snap(t+.016*p,.049 if j<6 else .088,.637+.033*j,p*.448)
    g.hush(start+.714,.584,.017,84,2702,.248)
    for i in range(10):
        g.snap(start+1.33+.072*i,.068,1.145-.037*i,-.728+i*.158)
    g.bass(start+2.053,.071,63.3,.586)
    scatter(g,start+2.106,10,.295,.021,.136)
    facet(g,start+2.117,1.194,.029,-.148)
    g.wind(start+1.925,2.87,.009)
    # The latch closes. Leave the end of the sentence and the room before the downbeat.
    g.snap(start+5.072,.107,.739,.021)
    g.snap(start+5.133,.039,.573,.139)

