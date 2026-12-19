"""A bridge made of removable courses. On the far bank a child is caught in time."""
from weather import *
from mathutils import Vector
foam=mat('Foam | sea glass','9CE7E4',.246,.21,.236)
deep=surf('Bottle glass','126C82','water',.214,.361)
def splash(loc,t0,scale=1,count=46,seed=634,mats=None,period=1):
    # Independent droplets and radial sheet jets. All trajectories return to the waterline.
    g=random.Random(seed)
    group('37 | Water • impact')
    colors=mats or [foam,deep,sky,teal,deep,foam,cream]
    p=root('Crown splash',loc);p.scale=(scale,)*3
    for j in range(count):
        u=g.random()*TAU
        t=t0+g.uniform(-1,3.8)*period
        r=g.uniform(.059,.177)
        h=g.uniform(.25,2.167) if j%5 else g.uniform(.33,3.23)
        v=g.uniform(.374,2.149);life=(12.9+4.751*h)*period
        m=g.choice(colors);tall=j%3==0
        o=box('Splash',(0,0,0),(r*1.471,r*.987,r*(3.619 if tall else .883)),m,min(.029,.22*r),p,seg=2)
        for k in range(9):
            a=k/8;d=.119+v*a
            at(o,t+life*a,(d*sin(u),d*cos(u),4*h*a*(1-a)-.062),( (-31+167*a) if tall else 230*a,23+169*a,37*u),min(1,8.13*a,4.77*(1-a)))
    for j in range(24):
        a=TAU*j/24;v=g.uniform(.873,1.173)
        o=box('Ring | wavelet',(0,0,0),(.441,.233,.119),g.choice(colors),.039,p,seg=2)
        for k in range(6):
            u=k/5;r=.381+u*v*2.371
            at(o,t0+u*29*period,(r*sin(a),r*cos(a),.044+.063*sin(2*pi*u)),(0,0,-15*j),min(1,4.12*u,2.12*(1-u)))
    return p
def quay_water(level=-3.135,turbulent=True):
    water(level,detail=98,origin=(0,-2),rough=turbulent)
    g=random.Random(550)
    for k in range(5):
        b=Batch('Wet brick ripples',rng=754+k)
        for j in range(71):
            x=g.uniform(-19,19);y=g.uniform(-13,2.67)
            z=level+g.uniform(-.089,.031)
            w=g.uniform(.33,1.632);d=g.uniform(.109,.411)
            m=g.choice([deep,sea,sea,teal,deep,sky,foam]) if turbulent else g.choice([deep,sea,sea,teal,deep,sky])
            b.b((x,y,z),(w,d,.131),m,g.uniform(-7,7))
            if j%5==0:b.stud((x,y,z+.061),.112,.071,m)
        o=b.finish()
        for f in range(sc.frame_start,sc.frame_end+4,4):
            t=f-sc.frame_start;u=t*.127+k
            at(o,f,(.061*t-2.15+.184*sin(u*.621),.218*sin(u),.089*sin(u+k*.1)))
def fracture_set(status='fall',drop=2412,rest=4899,seed=2236):
    # Construct every element in its undamaged position first so later packs can rebuild the identical object.
    g=random.Random(seed)
    p=walkway(court=False,bg=False)
    if status not in ('whole','repaired'):
        for o in list(p.children_recursive):
            if o.name.startswith('Foundation'):
                # Leave only the foundation at the bank, with a deep support footing.
                s=1 if worldpt(o).x>0 else -1
                o.scale.x=.613;o.location.x+=s*2.322
                box('Bank footing',(s*8.351,.411,-1.675),(7.34,4.796,2.619),slate,.051,p)
                for j in range(3):
                    for i in range(5):
                        box('Bank bricks', (s*(5.544+1.437*i),-1.978,-.79-j*.949),(1.411,.424,.918),granite[(i+j)%len(granite)],.03,p)
        parts=unpack_bridge(p)
    else:parts=[]
    # Carry the bridge metal across the middle acts. In the last scene normal stone returns.
    stones=list(p.children_recursive)
    group('33 | The little white flower')
    da=daisy((-.322,-1.598,1.061),None,.972);da.rotation_euler.y=R(-21)
    if status=='fall':
        aurify(stones+list(da.children_recursive),(0,-1,0),18.77,.524,.471,True,exclude=['Candle','Firefly'])
    elif status=='heal':
        # A point source at the red stone. Color returns outwards along the quay.
        aurify(stones,(0,-1.54,1.302),[(rest-1,-.67),(rest+5,.45),(rest+14,1.533),(rest+27,3.352),(rest+44,7.394),(rest+66,16.81)],.529,1.484,exclude=('Candle','Firefly','Lantern'),release=True)
        da.scale=(.00001,)*3
    else:da.scale=(.00001,)*3
    if status in ('fall','ruin','rise','held','rising'):
        for j,(o,pt,rot) in enumerate(parts):
            x,y,z=pt;s=1 if x>0 else -1
            co=o.name.split('.')[0]
            israil=co.startswith(('Rail','Anchor','Bridge parapet','Keystone','Ball end'))
            isarch=co.startswith(('Arch','Buttress'))
            weight=1-min(1,abs(x)/4.62)
            delay=(abs(x)*5.79 + (.0 if israil else 4 if isarch else 14)+g.uniform(-2.944,3.168)+max(0,y+1.61)*1.88)
            t=int(drop+delay)
            dx=g.uniform(-1.372,1.384)-s*.621
            dy=g.uniform(-2.192,.717) if israil or isarch else g.uniform(-1.521,.571)
            rotv=V((g.uniform(-127,119),g.uniform(-130,130),g.uniform(-89,81)))
            if status=='fall':
                initial=pt+V((.084*weight*s,-.045*weight,-.097*weight)) if israil else pt
                a0=V(rot)+V((0,-5.747*weight*s,0)) if israil else V(rot)
                at(o,sc.frame_start,initial,a0)
                at(o,drop-54,initial,a0)
                at(o,t-17,initial+V((.036*s,-.053,-.021)),a0+V((0,1.54*s,0)))
                at(o,t-9,initial+V((.118*s,-.093,.072)),a0+V((-6.272,4.668*s,0)))
                at(o,t-3,initial+V((.19*s,-.162,-.13)),a0+V((2.389,6.228*s,.99)))
                fstart=initial+V((.187*s,-.19,-.213))
                v0=g.uniform(-1.008,1.515)
                for l in range(0,32,2):
                    u=l/24
                    pos=fstart+V((dx*u*1.38,dy*u*1.38,v0*u-12.61*u*u))
                    at(o,t+l,pos,a0+rotv*u)
                    if pos.z<-6.53:break
                if (j%6==2 or (abs(x)<.28 and israil)) and j%2!=1:
                    tf=t+max(4,int(24*sqrt(max(.03,(3.076+fstart.z)/12.61))))
                    splash((fstart.x+.58*dx,fstart.y+.58*dy,-3.037),tf,g.uniform(.512,.991),22,18+j)
            elif status=='ruin':
                o.scale=(.000001,)*3
            elif status in ('rise','held','rising'):
                # Build from the springings of the arch toward the middle. Separate rows rise between the beats.
                offset=(4.621-abs(x))*7.657
                family=30 if isarch else 65 if israil else 49
                if israil:family+=max(z,0)*17.41
                ts=drop+int(family+offset*(.696 if isarch else .842)+g.uniform(-2,4)+.78*y)
                sd=1 if y<0 else -1
                home=V(pt);frompos=home+V((s*(6.779+abs(y)), -4.109*sd,4.211+1.741*weight))
                if isarch:frompos=V((x*.87,-2.57,-4.11))
                elif israil:
                    frompos=V((x*.311+s*(.877+.44*cos(j*2.134)),-3.761-.711*sin(j*2.71),z+6.473+1.367*sin(j*1.746)))
                elif y<0:
                    frompos=V((x*.46+s*(.53+.41*cos(j*1.39)),-3.413+.73*sin(j*1.293),z+4.19+.377*cos(j*.73)))
                rot1=V(rot)+rotv
                for l in range(0,34,2):
                    u=min(1,l/32);d=smooth(u)
                    v=frompos.lerp(home,d)+V((0,.45*sin(u*TAU),(.625 if isarch else 2.214)*sin(u*pi)))
                    if not isarch:v.z=max(home.z,v.z)
                    at(o,ts-32+l,v,rot1.lerp(V(rot),d),min(1,5.314*u))
                at(o,ts+2,home+V((0,0,.086)),rot)
                at(o,ts+5,home,rot)
    if status=='fall':
        for f,t in [(2342,0),(2373,0),(2390,.05),(2407,.139),(2410,.317)]:
            at(da,f,(-.322+.21*t,-1.598-.503*t,1.061+.089*t),(0,-21+77*t,-9*t))
        for j in range(29):
            u=j/24
            at(da,2412+j,(-.234+.819*u,-1.899-1.461*u,1.063+1.642*u-11.21*u**2),(278*u,7+264*u,91*u))
        splash((.314,-2.804,-3.013),2429,.799,56,121)
    return p,parts,da
def broken_endcap():
    b=Batch('Loose bricks and broken studs')
    for s in (-1,1):
        for j in range(4):
            x=s*(4.716+j*.57)
            b.stud((x,-1.576,-.519),.139,.361,brass,10)
            b.b((x,-1.656,-1.163),(.477,.846,1.172),ashlar,(0,4*s,0))
            for z in (-1.94,-2.41):
                b.b((x,-1.657,z),(.596,.886,.517),b.rng.choice(granite))
    b.finish()
def landslide(ws=True):
    group('37 | Powder and falling gold')
    g=random.Random(624)
    for j in range(83):
        t=g.randint(2365,2447)
        x=g.uniform(-1,1)*max(1,(t-2365)/16)
        pt=V((x,-1.761+g.uniform(-.18,.251),g.uniform(-.913,.929)))
        v=V((g.uniform(-2.631,2.131),g.uniform(-2.89,1.148),g.uniform(.367,4.43)))
        w=g.uniform(.069,.246)
        o=box('Tumbling grain',pt,(w,1.371*w,.716*w),g.choice([brass,gold,stone,ashlar,bronze]),w*.16,seg=2)
        for k in range(12):
            u=k/12
            at(o,t+k*2,pt+u*v-V((0,0,11.281*u*u)),(387*u+17*j,306*u,j*63+237*u),min(1,7.72*u,6.134*(1-u)))


def causeway():
    group('33 | The road behind the crossing')
    g=random.Random(783)
    for i in range(5):
        for j in range(7):
            x=(i-2)*2.051;y=j*1.126+3.572
            o=box('Wet paving',(x,y,-.273),(2.031,1.117,.536),g.choice(cobble),.031)
            t=2405+j*4+int(abs(i-2)*2.6)
            at(o,t-5,(x,y,-.273))
            at(o,t,(x,y,-.521),(7,6*math.sin(i),1))
            for q in range(1,12):
                u=q/10;at(o,t+q*2,(x+u*.571*cos(i),y+u*.293*sin(j),-.52-8.19*u*u),(7+111*u*sin(j),6*sin(i)+126*u*cos(i),35*u))
            if (i+j)%3==0:splash((x,y,-3.061),t+11,1.31,16,148+i*3+j)
    b=Batch('Loose old cobbles under the lamps')
    for i in (-1,1):
        for j in range(6):
            b.b((i*4.963,4+3.012*j,-.084),(.471,2.976,.227),porcelain)
            b.b((i*6.033,4.361+3.121*j,-.416),(1.951,3.322,.652),granite[j%3])
    b.finish()

