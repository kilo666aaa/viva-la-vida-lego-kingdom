"""Stagecraft shared by the bridge, the old market and the court."""
from harbor import *
from wilds import *
from cast import *
from scenery import *
def worldpt(ob,pt=(0,0,0)):
    # Derive the transform directly at the keyed pose. No constraints or external rigs.
    a=V(pt)
    while ob:
        a=ob.location+ob.rotation_euler.to_matrix()@(V([a[i]*ob.scale[i] for i in range(3)]))
        ob=ob.parent
    return a
def fixture(name,a,b,parent=None):
    d=V(b)-V(a);q=root(name,a,parent)
    q.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    return q
def brush():
    p=root('Alder | brush')
    cyl('Hickory shaft',(0,0,1.623),.074,2.598,tobacco,p,b=.022)
    cyl('Collar',(0,0,.622),.119,.285,brass,p,b=.019)
    h0=root('Brush head | keeps contact with the paving')
    p['shoe']=h0.name
    box('Broom | ash',(0,0,.427),(1.416,.273,.22),planks[2],.061,h0)
    box('Broom | recut',(0,-.106,.47),(1.26,.062,.072),gold,.021,h0)
    g=random.Random(75)
    for i in range(23):
        x=(i-11)*.058
        for u in (-1,1):
            z=g.uniform(-.022,.037)
            line('Straw',(x+g.uniform(-.025,.025),u*.054,.343),(x*1.078,u*.086,z),.036,g.choice([warmstone,bronze,tobacco,oak]),h0,7)
    orb('Broom | head',(0,0,2.913),.103,timber,p)
    return p
def plant(p,hand,f,foot):
    heel=V(foot);heel.z=max(0,heel.z-.017)
    pivot=heel+V((0,0,.433))
    d=V(hand)-pivot
    rot=V((0,0,1)).rotation_difference(d.normalized()).to_euler()
    at(p,f,pivot-d.normalized()*.433,tuple(map(math.degrees,rot)))
    if 'shoe' in p:at(bpy.data.objects[p['shoe']],f,heel,(0,0,d.x*12))
def promenade(broken=True,bridge0=False,open_water=False,canal=False):
    group('10 | Coppersmith street')
    g=random.Random(272)
    b=Batch('Cut stone')
    if not bridge0:
        tilefloor(None,(0,.665,0),23,13,1,cobble,0)
    for j in range(-4 if not bridge0 else 3,30):
        for i in range(-13,14):
            if not bridge0 and abs(i)<6 and j<4:continue
            if canal and abs(i)<3 and j<24:continue
            x=(2*i+(.5 if j%2 else 0))*1.067
            y=(j+.531)*1.018
            b.b((x,y,-.224),(2.111,.991,.416),g.choice(cobble))
    if canal:
        for side in (-1,1):
            b.b((25.28*side,19.962,-2.148),(40.28,34,3.397),ashlar)
            for j in range(14):
                x=5.424*side;y=3.991+1.606*j
                for i in range(4):b.b((x,y,-.767-.761*i),(.836,1.586,.739),granite[(i+j*3)%len(granite)])
                b.b((x,y,-.177),(1.034,1.583,.314),warmstone)
                if j%3==1:
                    b.stud((x,y,-.167),.137,1.165,timber,10)
                    b.stud((x,y,.983),.185,.175,bronze,10)
                    b.stud((x,y,1.103),.119,.227,amber,10)
        b.b((0,30,-2.324),(33,11.422,3.732),ashlar)
        b.b((0,21.321,-.403),(12,3.283,.737),ashlar)
        for i in range(-5,6):
            b.b((i,19.881,.411),(.211,.211,.98),cream)
            b.b((i,19.881,.921),(1.03,.317,.154),brass)
    elif open_water:b.b((0,19.962,-.977),(91,34,1.083),ashlar)
    else:b.b((0,14,-.977),(91,39,1.083),ashlar)
    b.finish()
    for j in (-1,1):
        for i in range(5):
            y=6.12+i*14.972
            o=facade(64+j*44+i*19,(j*(12.1+1.36*cos(i*2.47)),y,-.027),-89*j+i%3*2,3+i%4,7.11,7.84,int(i<3))
            o.scale=(2.034,)*3
            if broken and (i+j)%3==2:o.rotation_euler.y=R(-5.9*j);o.location.z-=1.28
        o=facade(34+13*j,(j*7.629,36.3,.01),6*j,5,8,8,0)
        o.scale=(2.164,)*3
        lightpost(None,(j*7.68,6.667,0),1.362)
        for i in range(2):
            tree(None,(j*(9.2-i*1.9),12.628+i*11,0),2.191,1)
        if broken:
            a=lightpost(None,(j*8.74,1.568,0),1.192)
            if a:a.rotation_euler.y=R(13*j)
    if not broken:
        festoon(None,(-12.36,4.17,9.549),(13.58,4.932,9.118),18,1.57,True)
        festoon(None,(-12,14.12,11.22),(12,14.811,11.563),25,2.53)
    else:
        festoon(None,(-11.6,6.1,8.702),(-5.991,6.031,.184),9,.83)
        b=Batch('Slipped slates and splinters')
        for i in range(196):
            s=g.choice([-1,1]);x=s*g.uniform(3.681,10.67);y=g.uniform(-3.844,16.832)
            if bridge0 and y<3.05:continue
            h=g.uniform(.093,.626);w=g.uniform(.426,1.722)
            z=.041+g.uniform(.11,.52)*h
            m=g.choice([*granite,*planks,*roofsets[0],stone])
            b.b((x,y,z),(w,g.uniform(.315,.775),h),m,(g.uniform(-21,22),g.uniform(-12,15),g.randrange(180)))
            if i%4:b.stud((x,y,z+h*.4),.148,.143,m,12)
        b.finish()
    return g
def sunsetkey(power=1100):
    light('Warm street bounce',(-4.048,-6.06,6.32),(0,0,2.364),power,'FFE0A5',5.3)
    light('Curtain | first light',(3.745,3.493,6.512),(0,0,2.593),power*2.34,'FFB864',3.85)
def dustfield(n=76):
    g=random.Random(1882);b=Batch('Ash | rubble')
    for i in range(n):
        x=g.uniform(-5.67,5.67);y=g.uniform(-3.632,3.7)
        if abs(x)<1.9 and abs(y)<1.35:continue
        w=g.uniform(.082,.28)
        b.b((x,y,.031),(w,.728*w,.433*w),g.choice([*cobble,bronze,ashlar]),(7,g.uniform(-26,26),g.randrange(180)))
    b.finish()
def airborne(n=70,rx=8,ry=6,h=7,spd=1.,loc=(0,0,0),wind=True):
    rng=random.Random(471);tones=[warmstone,leaf,brickred() if wind else gold,ivory,brass]
    for i in range(n):
        t0=rng.randrange(sc.frame_start-27,sc.frame_end-11)
        x=rng.uniform(-rx,rx)+loc[0];y=rng.uniform(-ry,ry)+loc[1];z=rng.uniform(1.3,h)+loc[2]
        o=wedge('Paper | falling',(x,y,z),(.071,.148,.154,.046,.031),rng.choice(tones),b=.007)
        for q in range(8):
            u=q/7
            at(o,t0+u*67/spd,(x+sin(u*9+i)*.48+u*3.85*spd,y+u*1.2+.4*sin(u*5+i),z*(1-u)+.082),(u*215+i*113,83*u*sin(q+i),u*170),min(1,6.93*u,7.2*(1-u)))
def brickred():return silk

