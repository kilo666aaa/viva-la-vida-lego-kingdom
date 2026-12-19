"""An inlaid iris. Two enamel catches remain visible through the turn into backlight."""
from studio import *
def button(parent,x,y,z,sgn,facing=1,moving=False):
    cap=root('Black opal | set in resin',(x,sgn*y,z),parent)
    midnight=mat('Whistle | lacquer','071226',.065,.229)
    topaz=mat('Whistle | fire opal','EF8C21',.149,.252,.246)
    honey=mat('Whistle | honey','FFC865',.217,.28,.35)
    glint=mat('Whistle | skylight','FFF9DE',.02,.187,2.091)
    arc=mat('Whistle | moon edge','56D5CB',.02,.23,.402)
    cyl('Inky rim',(0,0,0),.071,.014,ink,cap,(90,0,0),40,.003)
    cyl('Honey edge',(0,.008*sgn,0),.064,.011,honey,cap,(90,0,0),40,.003)
    orb('Amber iris',(0,.014*sgn,0),.059,topaz,cap,(1,.265,1),40)
    gaze=root('Look ahead',(.003*facing,.022*sgn,.004),cap)
    orb('Obsidian', (0,0,0),.0508,midnight,gaze,(1,.341,1.033),40)
    orb('Window',(-.016*facing,.0164*sgn,.021),.0144,glint,gaze,(1,.417,1.01),20)
    orb('Reflected star',(.017*facing,.0167*sgn,-.019),.0069,white,gaze,(1,.503,1.0),18)
    prism('Lower glint',(0,.014*sgn,0),[(-.034,-.022),(-.021,-.036),(.002,-.04),(-.016,-.044),(-.031,-.037)],.002,arc,gaze,.001)
    if moving:
        for f,dx,dz in [(2509,-.002,.004),(2588,-.003,.0),(2604,-.007,-.003),(2616,-.007,-.002),(2623,.001,.008),(2633,.003,.008),(2644,-.002,.005),(2656,.001,.002),(2660,.007,.003),(2676,.008,.001)]:
            at(gaze,f,(dx,.022*sgn,dz))
        for f,t in [(2509,.94),(2603,1),(2618,1),(2620,.073),(2621,.14),(2623,1.034),(2626,1),(2648,1),(2650,.088),(2651,.272),(2653,1.033),(2656,1),(2676,1)]:
            at(cap,f,size=(1,.94+.06*t,t))
    return cap
def fledgling(body):
    p=root('Hinge | wagtail',(.337,0,.122),body)
    box('Head',(.085,0,.052),(.334,.352,.332),leaf,.073,p)
    bill=mat('Whistle | saffron','F6A127',.17,.27)
    base=mat('Whistle | beak shadow','B35320',.102,.333)
    prism('Upper bill',(.237,0,.028),[(-.053,.052),(.043,.061),(.113,.031),(.145,-.012),(.062,-.023),(-.053,-.022)],.237,bill,p,.019)
    jaw=root('Whistle',(.214,0,0),p)
    prism('Lower bill',(0,0,0),[(.004,-.005),(.137,-.008),(.088,-.049),(.019,-.061)],.195,base,jaw,.012)
    for f,a in [(2509,0),(2614,0),(2623,12),(2631,0),(2649,0),(2655,15),(2659,4),(2666,12),(2671,0),(2676,1.1)]:
        at(jaw,f,rot=(0,a,0))
    for s in (-1,1):
        button(p,.118,.177,.085,s,moving=True)
        prism('Winged crest',(-.036,s*.098,.174),[(-.158,.127),(-.117,.055),(-.014,-.01),(.075,.016),(-.024,.035)],.051,bright,p,.01)
        prism('Flick of teal',(-.067,s*.071,.138),[(-.166,.039),(-.035,-.036),(.031,.032)],.07,teal,p,.01)
        for u in range(2):
            x0=.026-u*.038;z0=.017+u*.016
            line('Cheek feather',(x0,s*.176,z0),(x0-.032,s*.176,z0-.027),.008,mint,p,12)
        orb('Nostril',(.297,.115*s,.054),.0097,bronze,p,(1.47,.32,.78),12)
    for f,r in [(2509,(0,0,0)),(2611,(0,0,0)),(2618,(0,7,2)),(2623,(2,-8,5)),(2633,(0,-4,-2)),(2647,(-3,-5,-12)),(2652,(1,3,-11)),(2661,(1,-3,-5)),(2670,(0,0,1)),(2677,(-1,-1,1))]:
        at(p,f,rot=r)
    return p
