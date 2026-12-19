"""The palace guard and the Knights of the Sun. Brass, blue enamel and scarlet plumage."""
from imperial import *
from cast import feather
from wilds import *
from kingdom import prototype
from scenery import dust
steel=surf('Silvered plate','A8B7C8','iron',.245,.685)
frost=mat('Highlights on the armour','DFEDFF',.526,.24)
darksteel=surf('Tempered lamella','48536B','iron',.373,.576)
def knight(a,kind=0):
    c=a.torso;p=a.head
    enamel=[bluegold,kingred,teal][kind%3]
    # A hinged visor with open eyes, brass bosses, moulded cheek flanges and crest.
    lathe('Knights | crown',(0,0,.458),[(1.118,-.028),(1.106,.168),(1.029,.36),(.783,.593),(.50,.692),(.221,.72)],steel,p,32)
    for s in (-1,1):
        cyl('Gorget pin',(1.087*s,-.038,.164),.216,.092,plated,p,(0,90,0),24)
        cyl('Cap',(1.151*s,-.037,.164),.111,.067,bluegold,p,(0,90,0))
        box('Plate | hinge',(s*.893,-.442,-.066),(.241,.516,.851),darksteel,.092,p,(0,-5*s,-19*s))
        box('Plate | cheek',(s*.723,-.692,-.282),(.296,.153,.719),steel,.071,p,(0,-12*s,42*s))
        for j in range(3):
            box('Lames',(.083*s,0,.149-j*.134),(.811,.785,.26),steel if j%2==0 else darksteel,.092,a.arms[s],(0,13*s,0))
        stud('Orders',(.083*s,-.416,.12),.085,.066,edge,a.arms[s],(90,0,0))
    crest=root('Visor | hinge',(0,0,.011),p)
    for a0 in range(-6,7):
        x=sin(R(a0*8));y=-cos(R(a0*8))
        box('Visor | bar',(1.061*x,1.061*y,-.402),(.156,.11,.49-.021*abs(a0)),darksteel if abs(a0)%2 else steel,.024,crest,(0,0,a0*8))
        for z in (-.182,-.603):
            box('Visor | rolled edge',(1.092*x,1.092*y,z),(.184,.107,.071),bright if z<-.45 else steel,.016,crest,(0,0,a0*8))
        box('Helm | gilded brow',(1.097*x,1.097*y,.404),(.179,.142,.105),plated,.017,p,(0,0,a0*8))
    for j in range(1,4):
        feather(p,(.039*j,.115*j,1.147),kingred if j==2 else red,(19*j,-12+j*4,64))
    cyl('Crest pin',(0,0,1.171),.181,.219,edge,p,n=24)
    wedge('Breastplate',(0,-.493,.809),(1.293,.226,1.475,.307,1.062),steel,c,.069)
    prism('Shield • enamel',(0,-.678,.821),[(-.479,.417),(-.474,-.171),(0,-.49),(.474,-.171),(.479,.417)],.125,enamel,c,.037)
    star('Sun of Vesper',(0,-.759,.867),.356,edge,c,8,.475,.058)
    cyl('Sun | core',(0,-.791,.867),.12,.04,gem,c,(90,0,0))
    for s in (-1,1):
        for i in range(3):
            box('Tassets',(s*.042,-.471,-.129-i*.149),(.654,.144,.227),steel if i%2==0 else darksteel,.034,a.legs[s])
        box('Greaves',(0,-.52,-.765),(.689,.188,.24),darksteel,.061,a.legs[s])
    a.visor=crest
    return a
def salute(a,s,i,f0=318,salute=True):
    start=sc.frame_start;end=sc.frame_end
    for f in sorted(set([start,end]+list(range(start,end+1,9))+[f0+i*3-5,f0+i*3+9,f0+i*3+14])):
        u=ease(f,f0+i*3-3,f0+i*3+11) if salute else 0
        v=sin(.067*f+i+s)
        c=(-9-u*81,6*u-8,-17*u)
        a.pose(f,torso=(9*u+.655*v,0,-s*6*u),head=(-3+13*u+2*v,0,-s*(13-8*u)),l=(-7,8,0),r=c,el=(-12,(-10-16*u,-4*u,-41*u)),brow=-7)
def courtguard(full=False,festive=True):
    group('21 | Ceremonial guard • blue files')
    a0=sc.frame_start;b0=sc.frame_end
    for s in (-1,1):
        for i in range(6):
            x=s*(5.398+.353*i);y=.977+3.308*i
            a=Actor('guard',(x,y,-.076),-s*(11+4*i),.971)
            if i==1 or i==5:knight(a,s+1)
            salute(a,s,i,330,festive)
            a.blink(260+i*14+s*4)
        for i in range(3):
            a=knight(Actor('watch',(s*(8.741+i*3.353),-4.417,-.085),-s*5),1)
            salute(a,s,3-i,334,festive)
    if not full:return
    # Each distant rank is an instanced costume with its own timed bow.
    group('22 | Sixty steps')
    def make_knight():
        a=knight(Actor('guard'),1);a.pose(r=(-23,-6,-1),head=(-3,0,-5),brow=-7)
    def make_herald():
        a=Actor('watch');a.pose(l=(-48,14,0),head=(-11,0,5),r=(-27,-10,2))
    A=prototype('Steel | ceremonial guard',make_knight)
    B=prototype('Crimson | heralds',make_herald)
    def bow(q,i,angle):
        f0=354+1.96*i
        at(q,f0-7,rot=(0,0,angle));at(q,f0+6,rot=(16,0,angle));at(q,f0+17,rot=(14,0,angle));at(q,f0+25,rot=(0,0,angle))
    for s in (-1,1):
        for j in range(11):
            i=j*2+1
            z=-.129-(i+1)*.437
            for k in range(2):
                x=s*(7.942+i*.119+4.068*k);y=-8.183-i*1.134
                a=-s*(62 if k==0 else 31)
                ob=[A,B][k]((x,y,z),1,a)
                bow(ob,j+k,a)
        for j in range(20):
            x=s*(10.22+3.946*j)
            for k in range(2):
                o=([A,B][k])((x,-42.456-k*3.964,-10.681),1,-s*11.5)
                bow(o,8+j*.52+k,-s*11.5)
        for j in range(14):
            o=A((s*(35.31+7.79*j),-22.764,-.11),1.,-s*3)
            bow(o,j*.422,-s*3)
    if festive:
        group('23 | A crowd for the new king')
        g=random.Random(749)
        crowd=[]
        for i,r in enumerate(['vendor','weaver','gardener','merchant','florist','lady','sailor','builder','child','mother','baker']):
            def form(i=i,r=r):
                a=Actor(r);a.face('smile')
                a.pose(head=(-16,4*sin(i),3),l=(-22-(i%3)*56,18,0),r=(-142 if i%2 else -24,-16,0),el=(-15,-17))
            crowd.append(prototype('Square • '+r,form))
        for s in (-1,1):
            for k in range(6):
                for i in range(18):
                    x=s*(9.54+i*3.141+g.uniform(-.612,.612));y=-51.76-4.023*k+g.uniform(-.471,.471)
                    z=-10.678;heading=180+s*g.uniform(4,37)
                    c=g.choice(crowd)((x,y,z),g.uniform(.898,1.061),heading)
                    tt=g.random()*TAU
                    for f in range(a0,b0+7,6):
                        at(c,f,(x,y,z+max(0,sin(f*.211+tt))*.387),(2.621*sin(.233*f+tt),4.6*cos(.173*f+tt),heading+7.738*sin(.129*f+tt)))
def gardens():
    group('17 | Gardens of the sun')
    rng=random.Random(73);g=rng
    for s in (-1,1):
        b=Batch('Cypress and fountain')
        for j in range(10):
            x=s*(34.421+j*9.52);y=-17.386+2.41*(j%2)
            r=g.uniform(2.01,3.944)
            b.b((x,y,.743),(7.767,7.549,1.614),porcelain)
            b.b((x,y,1.541),(7.982,7.872,.263),plated)
            b.b((x,y,1.849),(6.914,6.861,.579),herbs[3])
            b.stud((x,y,1.79),.626,4.16,timber)
            for k in range(5):
                banding(b,x,y,3.91+2.741*k,r*(1.28-.199*k),r*(1.076-.24*k),3.957,herbs[[2,0,4,1,0][k]],10)
            for k in range(12):bunch(b,x+sin(k*.5236)*3.173,y+cos(k*.5236)*3.17,2.127,3.285)
        for j in range(8):
            x=s*(14.441+3.551*j);y=-40.933-j*3.623
            b.b((x,y,-6.026),(.359,.359,9.439),brass)
            brocade(b,x,y-.132,-1.513,2.816,6.864,kingred if j%2 else bluegold,False)
            b.stud((x,y,-1.372),.296,.621,edge,8)
        b.finish()
    # Park and surrounding city rise past the edges of the terraces
    for s in (-1,1):
        b=Batch('Hillside | city trees')
        for j in range(14):
            for i in range(4):
                x=(138.667+i*19.26)*s;y=-42.2+j*12.876
                if i>1 and j%3==1:
                    o=facade(72+i*80+j,(x,y,-10.597),-s*13,6+i,8,9,0,store=False);o.scale=(2.253,)*3
                else:pine(b,x,y,-10.753,rng.uniform(11.621,31.893),g,True)
        b.finish()
def procession(wide=False):
    official_screen()
    imperial()
    courtguard(wide)
    dust(92,7.36,4.91,9.261,.024,(0,2.811,1.94))
    if wide:
        gardens()
        group('24 | Shadow of wings')
        flock((-81,2.3,57),(3,-18.563,93),18,3.866,19)
        flock((88,-36.16,67),(165,-7.628,102),13,3.294,24)
        flock((56,36,148),(-26,44,126),9,2.68,46)
    distant_clip()

