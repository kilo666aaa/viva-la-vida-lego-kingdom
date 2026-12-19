"""Lanterns up the canal. A dragon makes one last, unhurried pass on the morning tide."""
from wings import *
from shipwright import seaedge,oldred,linen0
from flight import flock

def lamp_forms():
    forms=[]
    for j,(tint,lit) in enumerate([('FF761F','FFD477'),('FFB449','FFF5BD'),('F65731','FFBB3E'),('FFDB82','FFFFCD')]):
        b=Batch('Sun seed | paper lantern')
        lo=mat('Folded paper • '+tint,tint,.066,.431,2.937)
        hi=mat('Firelight • '+lit,lit,.049,.521,5.221)
        rings=[(-.707,.249),(-.551,.426),(-.288,.541),(.339,.541),(.576,.413),(.66,.306)]
        for k in range(5):
            z,r=rings[k];v,w=rings[k+1]
            b.rod((0,0,z),(0,0,v),r,hi if k==2 else lo,8,w)
        for z,r in [(-.721,.293),(-.542,.434),(.596,.409),(.656,.327)]:
            b.stud((0,0,z),r,.079,oldred if z<-.6 or z>.63 else seaedge,8)
        for k in range(8):
            a=TAU*k/8
            b.rod((.54*sin(a),.54*cos(a),-.326),(.54*sin(a),.54*cos(a),.36),.018,lo,6)
            u=TAU*(k+.5)/8
            if k%2==0:
                b.rod((.521*sin(u),.521*cos(u),-.27),(.521*sin(u),.521*cos(u),.27),.029,seaedge,5)
        b.stud((0,0,-.981),.047,.296,brass,8)
        b.stud((0,0,-1.06),.097,.163,oldred,8)
        b.stud((0,0,.718),.141,.072,hi,8)
        temp=b.finish();forms.append(temp.data);bpy.data.objects.remove(temp,do_unlink=True)
    return forms
def festival():
    group('48 | Over a thousand windows')
    forms=lamp_forms()
    g=random.Random(71916)
    for i in range(172):
        s=(-1 if i%2 else 1)
        x=s*g.uniform(29,188)
        y=g.uniform(-92.7,117.4)
        if i<31:
            y=g.uniform(-145,-95)
            x=s*g.uniform(25,166)
        z=27.9 if y>=-79 else 8.173
        f=g.randint(5502,5688)
        d=g.uniform(165,277)
        r=g.uniform(.821,2.011) if i>30 else g.uniform(1.391,2.199)
        lift=g.uniform(36,137)
        phase=g.random()*TAU;wx=g.uniform(2,24)
        o=obj('Wishing light | %03d'%i,g.choice(forms),(x,y,z))
        o.visible_shadow=False;o.visible_diffuse=False
        for j in range(14):
            t=j/13;h=t*(.493+.624*t)
            at(o,f+t*d,(x+wx*t+1.93*sin(t*5+phase),y+6.791*t+2.343*cos(t*3+phase),z+lift*h),
               (11.57*cos(t*9+phase),11.6*sin(t*7+phase)-4,68*phase+71*t),r*min(1,t*6.01))
    # Four near paper lights drift through the lower corners as the crane clears the harbour.
    for i,(x,y,z,s,f,lift) in enumerate([(-142,-221,18,2.613,5616,79),(-101,-268,19,2.088,5650,88),(101,-242,12,2.487,5649,83),(131,-219,18,3.016,5596,96)]):
        o=obj('A wish for the traveller',forms[i],(x,y,z));o.visible_shadow=False;o.visible_diffuse=False
        for j in range(13):
            t=j/12;u=t*7.7+i
            at(o,f+t*191,(x+8.331*t+1.577*sin(u),y+11.419*t+3*cos(u*.67),z+lift*t*(.711+.337*t)),(9.761*cos(u),10.311*sin(u),124*t+74*i),s*min(1,t*4.67))

def dragons():
    # Rising from the water to the skyline lets the moving dragon stay clear of the palace dome.
    air=[
        (5347,(-461,-121,109),(-12,0,-5)),(5493,(-324,-153,92),(7,4,-13)),
        (5566,(-248,-198,76),(19,2,-16)),(5607,(-199,-222,71),(15,-3,-8)),
        (5634,(-156,-235,71),(-11,-7,-1)),(5658,(-113,-239,82),(-26,-12,3)),
        (5680,(-72,-234,96),(-32,-6,14)),(5702,(-25,-224,111),(-28,-9,18)),
        (5726,(22,-201,125),(-22,-12,31)),(5752,(66,-163,135),(-19,-6,49)),
        (5798,(112,-85,148),(-14,-3,65))]
    q=vael(air,3.747,.24,54.11,True);vael_light(q,1.411)
    # The smaller pearl dragon carries the colours of the Elven settlement, far behind the first.
    tracks=[(5347,(367,67,126),(-14,6,167)),(5582,(161,141,119),(3,3,166)),(5663,(90,153,124),(-7,0,178)),(5741,(41,159,137),(-9,-4,174)),(5796,(-1,167,139),(3,1,166))]
    baby=vael(tracks,2.691,.817,68.312,False)
    colors={'Dragon | petroleum':mat('Silver tide | pearl','488E90',.407,.254),'Dragon | lapis':mat('Silver tide | rim','BDE4CF',.429,.236),
            'Dragon | sail':mat('Silver tide | wings','18A79C',.238,.312),'Dragon | belly':mat('Silver tide | belly','FEAF64',.287,.358)}
    for o in baby.children_recursive:
        if o.type!='MESH':continue
        for slot in o.material_slots:
            if slot.material and slot.material.name in colors:
                m=colors[slot.material.name];slot.link='OBJECT';slot.material=m

def ships_of_the_sky():
    headlands();festival();dragons()
    flock((-181,-167,38),(-95,-51,97),8,1.374,401,(5481,5683))
    flock((-139,77,79),(34,182,121),14,2.387,212,(5386,5734))
    flock((104,-36,53),(-69,41,98),18,1.459,982,(5543,5791))
    flock((176,-164,37),(56,-91,89),9,1.934,411,(5593,5799))
    flock((-152,-266,82),(-15,-246,117),8,1.146,171,(5661,5796))


def headlands():
    """The camera looks westward while backing out to sea. Finish the side of the map behind the windmills."""
    from snowline import shelf,treeset,heath,basalt,moss,cool
    from masonry import facade
    group('36 | The millers’ coast')
    g=random.Random(13017);arr=[]
    for n in range(6):
        o=facade(29+n*29,levels=2+n%2,rich=0,store=False)
        arr.append(o.data);bpy.data.objects.remove(o,do_unlink=True)
    for s in (-1,1):
        b=Batch('Vineyards | the leeward road',rng=55+s)
        for j in range(3):
            x=s*(243.47+j*32.89);y=-71.362+1.935*j
            b.b((x,y,3.811),(33.01,22.698,10.898),g.choice(basalt),cap=(32.913,20.042))
            b.b((x,y,9.533),(32.995,19.986,1.402),g.choice(heath),cap=(32.932,19.143))
            b.b((x,y-5.733,10.234),(32.936,1.392,.147),warmstone)
            for k in range(14):
                u=x+g.uniform(-15.732,15.732);v=y+g.uniform(-6.973,7.137)
                if abs(u-x)<6.25:continue
                if k%4==1:treeset(b,u,v,10.143,g.uniform(3.77,8.31),g,False)
                else:shelf(b,u,v,10.179,g,1.241)
            if j!=2:
                o=obj('Cider store',arr[j],(x+12.173*s,y+.51,10.208),rot=(0,0,16*s))
                o.scale=(.79,)*3
        # Tidal retaining walls. Every stone is laid in bond and the quays carry wood and baskets.
            edge0=y-10.334
            for row in range(5):
                for kk in range(11):
                    u=x+(kk-5)*3.12+1.39*(row%2)
                    zz=.711+row*1.776
                    b.b((u,edge0+g.uniform(-.371,.236),zz),(3.089,1.936,1.739),g.choice(cool[:9]),g.uniform(-4,4),cap=(3.011,1.767))
                    if row==4 and kk%2:
                        shelf(b,u,edge0-.256,zz+.941,g,.957)
                    if row==0:
                        b.b((u,edge0-g.uniform(1.541,4.476),.49),(g.uniform(2.65,5.79),g.uniform(3.117,6.661),g.uniform(2.313,4.449)),g.choice(basalt),(g.uniform(-18,21),g.uniform(-18,23),g.uniform(-22,22)),cap=(1.913,2.773))
            b.b((x,edge0,9.417),(32.995,2.147,.599),warmstone)
            for k in range(12):
                b.b((x+2.778*(k-5.5),edge0,10.261),(1.596,1.926,1.241),g.choice(cool[5:9]))
            for u in (-12.38,10.564):
                xx=x+u
                b.b((xx,edge0-1.414,4.846),(2.041,2.091,10.664),g.choice(cool[:8]))
                for z in (2.441,8.231,10.114):
                    b.b((xx,edge0-1.523,z),(2.376,2.288,.401),warmstone)
                b.stud((xx,edge0-1.373,10.431),.174,3.376,brass,8)
                b.poly([(xx,13.84),(xx,12.189),(xx+2.493*s,13.014)],edge0-1.373,.144,oldred)
            if j!=0:
                for k in range(17):
                    xx=x+g.uniform(-14.184,14.218)
                    b.b((xx,edge0-4.06,.436),(1.77,4.547,2.333),g.choice(basalt),g.uniform(-17,21),cap=(1.122,2.843))
        # Low, inclined blocks at the waterline veil the joins in the underlying terrace.
        for i in range(48):
            x=(193.141+i*4.587)*s
            v=-63.511-19.336*exp(-((i-18)/10.42)**2)-6.67*sin(i*.396)-.651*i
            if i<7:v=-48.843-i*3.346
            for j in range(4):
                y=v+j*6.428
                z=1.163+2.28*j+g.uniform(-.814,1.284)+1.646*cos(i*.366)
                if j==0:z=g.uniform(.57,3.246)
                if j>1 and 225<abs(x)<324:z=min(9.791,z)
                b.b((x,y,z*.5-1.936),(6.96,9.39,z+4.09),g.choice(basalt),g.uniform(-13,13),cap=(5.753,8.76))
                b.b((x,y,z+.078),(5.643,7.898,.408),g.choice(heath if j>0 else basalt))
                for t in range(3):
                    w=g.uniform(1.721,4.973)
                    b.b((x+g.uniform(-2.1,2.1),y-3.709,z-w*.454),(g.uniform(1.958,5.467),3.699,w+1.478),g.choice(cool[:7]),(g.uniform(-19,11),g.uniform(-25,14),g.uniform(-41,23)),cap=(2.204,2.143))
                if j>0 and (abs(x)<224 or abs(x)>324 or y<-79) and g.random()<.761:
                    treeset(b,x+g.uniform(-1.781,1.711),y,z,g.uniform(3.362,12.631),g,False,g.random()<.221)
                if j==2 and i%3==0:shelf(b,x-2,y,z+.186,g,.992)
        b.finish()
        b=Batch('The far coast • out past the orchards')
        for i in range(28):
            x=(279.023+i*12.241)*s
            for j in range(10):
                y=-48.17+14.531*j+.311*i+4.38*sin(i*.311+j)
                if i<6 and j>5:continue
                h0=9.751+.877*i+4.116*j+9.79*sin(.352*i+.218*j)+5.38*cos(.596*j-.673*i)
                if i<5:h0*=.69
                h=max(5.18,h0*.941+g.uniform(-4.66,5.78))
                b.b((x,y,h*.5-2.81),(14.974,21.591,h+5.73),g.choice(basalt),cap=(13.79,18.892))
                b.b((x,y,h+.183),(13.82,18.796,1.139),g.choice(moss if i>7 else heath),cap=(12.746,17.641))
                for u in range(g.randint(2,5)):
                    treeset(b,x+g.uniform(-5.6,5.6),y+g.uniform(-7,7),h+.056,g.uniform(4.721,14.731),g,False,g.random()<.091)
                if (i+j*3)%8==0:
                    ob=obj('The hill farms',arr[(i+j)%6],(x,y-4.831,h+.58),rot=(0,0,g.uniform(-31,30)))
                    ob.scale=(.827,.827,.867)
        b.finish()

