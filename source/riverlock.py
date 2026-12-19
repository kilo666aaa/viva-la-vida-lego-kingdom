"""The Sunlark, her pilot, and a navigable canal that rusts from the inside.
Every numbered tile returns to water in the shot after the great bell.
"""
from wings import *
from harbor import pool,streetbank,bridge,wharf,occupation,distant_palace,ship,boat,barrel,crates
from masonry import linen,lead,strut,planks,tobacco,silk,silkblue
from mathutils import Matrix
honey=mat('Honey | electrum','F4B445',.734,.269,.077)
ore=surf('Calamine | goldleaf','D49329','iron',.249,.738,.057)
scalegold=mat('Sunstruck','FFDB81',.659,.186,.127)
sparkgold=mat('Running solder','FFAF34',.23,.17,4.816)
def wharves(uncurl=False):
    group('32 | Deep water')
    pool()
    streetbank(-1,end=91);streetbank(1,end=91)
    bridge(39.812,6.22,11.792,4.61);bridge(88.531,14.311,14.456,5.731,big=True)
    # The second bridge closes the sightline behind the galleon on this reach.
    wharf()
    people=occupation()
    for i,s in enumerate((-1,1)):
        for j in range(11):
            p=people[(5*j+2*i)%len(people)]((s*(11.719+1.305*sin(j)),-29+j*1.847,2.107),.391,-s*87)
            for f in range(sc.frame_start,sc.frame_end+11,10):
                at(p,f,rot=(3.41*sin(f*.12+j),4*cos(.123*f-j),-s*(71+17*sin(f*.091+j))))
    ship((3.76,19.41,.13),52,.869,silk,12,False)
    ship((-3.912,71.427,.08),-24,.695,silkblue,6,False)
    for i,(x,y,z) in enumerate([(-12.712,-15,11),(12.381,-21.094,9.746),(-8.711,10.18,16.17),(7.692,35,14.87),(-8.251,81,11.73)]):
        luminary('Waking windows',(x,y,z),'FFB558',331+83*i,2.413)
    light('Wind over the water',(6.337,-8.03,31.21),(-4.38,-18.616,5.1),6835,'BFE6FF',19.64)
    light('Cloudbreak',(-11.471,-27.928,22.802),(1,-18.517,4.077),5698,'94C8FF',13.11)
    # The missing reflection on empty water comes back before the ship floats again.
    for i in range(5):
        b=Batch('River traffic ripples',rng=i+74)
        for j in range(82):
            x=b.rng.uniform(-9.707,9.707);y=b.rng.uniform(-39,2)
            w=b.rng.uniform(.211,.945)
            b.b((x,y,b.rng.uniform(-.064,.033)),(w,.114,.057),b.rng.choice([teal,deep,sea,sea,sky,foam]),b.rng.uniform(-9,9))
        o=b.finish()
        for f in range(sc.frame_start,sc.frame_end+7,6):
            t=f-sc.frame_start;u=t*.049+i
            at(o,f,(.389*sin(u),-.021*t,.026*cos(u*1.9)))
def goldflow(breaking=False,hold=False):
    # The ship stops when the tessellated wave arrives at her keel. The second pass throws these exact pieces.
    group('49 | Frozen current')
    g=random.Random(8812)
    mats=[ore,honey,honey,honey,scalegold,ore,brass,plated]
    for j in range(-38,24):
        y=-17.745+j*.869
        for i in range(-6,7):
            x=i*1.608+.774*(j%2)
            z=.02+g.uniform(-.05,.036)
            phase=g.random()
            t=round(2912-1.831*(y+18)+2.664*sin(.712*x+.536*y)+phase*3)
            b=Batch('Ingots %02d.%02d'%(j+32,i+6))
            clr=g.choice(mats)
            b.b((0,0,0),(1.583,.847,.224),clr,cap=(1.546,.825))
            for side in (-1,1):
                if j%3 or i%2:
                    b.stud((side*.394,0,.107),.216,.098,clr,14)
                    b.stud((side*.394,0,.206),.103,.012,clr,10)
            if (i+j)%4==1:
                for u in (-1,1):b.b((u*.763,.024,.114),(.022,.743,.009),honey)
            obj=b.finish()
            if not breaking:
                for dt,h,rz in [(-9,-1.01,73),(-4,-.428,38),(-1,.218,16),(2,.389,8),(6,-.02,-2),(11,0,0)]:
                    at(obj,t+dt,(x,y,z+h),(rz,(1-phase*2)*rz*.433,0))
                if (j*4+i)%3!=1 and j<20:
                    s=box('Edge | solder',(x,y-.381,.257),(1.581,.052,.046),sparkgold,.008)
                    for u,h,m in [(-5,.028,0),(-1,.531,1),(1,.618,1),(4,.311,.58),(8,.166,0)]:
                        at(s,t+u,(x,y-.393,h),size=m)
            else:
                d=math.hypot((x-1.45)*1.47,y+22.316)
                t=round(3571+d*1.558+1.619*phase)
                dx=x-1.45;dy=y+22.316
                # Keep the spray at the sides of the hull.
                shore=min(1,d/12)
                submerged=(abs(x)<7.43 and abs(y+17.94-x*.293)<2.316)
                zmax=g.uniform(.614,3.373)*(1-.41*shore)*(.026 if submerged else 1)
                tm=g.uniform(17,32)*(1-.194*shore)
                rx=g.uniform(-314,307);ry=g.uniform(-355,355)
                vx=dx/max(d,.51)*4.74;vy=dy/max(d,.73)*4.11
                for k in range(10):
                    a=k/9;h=4*zmax*a*(1-a)
                    at(obj,t+a*tm,(x+vx*a,y+vy*a,z+h-.859*a*a),(rx*a,ry*a,98*a),max(.001,1-a*a*a))
    if not breaking:
        for i in (-1,0,1):
            l=luminary('A rising price',(i*5,12,1.316),'FFAA49',332,2.468)
            for f in range(2843,3017,9):
                at(l,f,(i*5,-18+(2912-f)/1.831+1.721*sin(i),1.352))
                key(l.data,'energy',422+77*cos(f*.589),f)
def helm(q):
    # Small deck watch station outside the two forward shrouds.
    for s in (-1,1):
        box('Wheel stand',(s*.151,-1.819,2.563),(.119,.216,.813),oak,.023,q,rot=(0,-s*11,0))
        stud('Split pin',(s*.193,-1.826,2.378),.073,.282,bronze,q)
    cyl('Pinion',(0,-1.862,2.946),.097,.738,bronze,q,(90,0,0))
    p=root('The rudder',(0,-1.683,2.946),q)
    cyl('Hub',(0,0,0),.164,.211,timber,p,(90,0,0));cyl('Rose',(0,-.123,0),.112,.064,plated,p,(90,0,0))
    star('Guide',(0,-.161,0),.094,navy,p,4,.451,.021)
    for j in range(8):
        a=j*pi/4
        line('Handle',(.119*sin(a),0,.119*cos(a)),(.603*sin(a),0,.603*cos(a)),.033,oak,p,12)
        line('Handle grip',(.486*sin(a),0,.486*cos(a)),(.633*sin(a),0,.633*cos(a)),.044,brass,p,12)
        orb('Handle pommel',(.626*sin(a),0,.626*cos(a)),.051,plated,p,n=12)
    for j in range(32):
        a=TAU*j/32;u=a+TAU/32
        for d,r in [(0,.439),(-.041,.445)]:
            line('Wheel', (r*sin(a),d,r*cos(a)),(r*sin(u),d,r*cos(u)),.047 if d==0 else .017,tobacco if d==0 else plated,p,10)
    return p
def crew(q,released=False):
    a=Actor('sailor',(0,-1.127,2.251),0,.431)
    a.base.parent=q
    a.face('line')
    for s in (-1,1):
        orb('Salt pearl',(.929*s,-.056,-.337),.084,plated,a.head,n=16)
    wheel=helm(q)
    # Lantern, weathered copper hood, ropes and a four-point star.
    p=root('Hanging lamp',(-1.452,-2.421,4.553),q)
    line('Lamp post',(-1.455,-2.161,2.357),(-1.455,-2.161,4.693),.059,oak,q)
    line('Crook',(-1.462,-2.163,4.593),(-1.46,-2.467,4.595),.039,brass,q)
    line('Hook',(0,0,.048),(0,0,-.363),.029,bronze,p)
    cyl('Stormlamp',(0,0,-.692),.209,.448,amber,p,n=10)
    for j in (-1,1):
        cyl('Gimbal',(0,0,-.694+.253*j),.264,.097,lead,p,n=10)
        for h in (-1,1):
            line('Wire',(j*.172,h*.143,-.466),(j*.172,h*.143,-.934),.022,bronze,p)
    c=luminary('Wick',(0,0,0),'FFAD55',16,.261);c.parent=p;c.location=(.364,-.022,-.662)
    for f in range(sc.frame_start,sc.frame_end+5,5):at(p,f,rot=(4.183*cos(f*.118),14.48*sin(f*.133),2))
    k=light('Moon in the rigging',(0,0,0),(0,1,0),111,'9BD5FF',2.231)
    k.parent=q;k.location=(1.86,-3.7,5.525);k.rotation_euler=(V((0,-1.1,3.461))-k.location).to_track_quat('-Z','Y').to_euler()
    k=light('Backlight',(0,0,0),(0,1,0),163,'FFD7A8',3.01)
    k.parent=q;k.location=(.28,1.672,5.6);k.rotation_euler=(V((0,-1.1,3.461))-k.location).to_track_quat('-Z','Y').to_euler()
    b=Actor('porter',(4.081,-.72,2.524),53,.398);b.base.parent=q
    u=Actor('gardener',(-6.491,-.511,4.751),13,.381);u.base.parent=q
    f=sc.frame_start
    listen(b,f,sc.frame_end,(12,3,-8),(-24,4,-37),f+54,1.547,-38,True)
    listen(u,f,sc.frame_end,(18,3,16),(-32,-1,25),f+42,0.14,-29,True)
    if released:
        motions=[(3511,dict(l=(-75,1,0),r=(-87,0,0),head=(-29,0,-24),brow=12)),(3564,dict(head=(-17,1,26),torso=(-5,-2,2))),(3573,dict(head=(13,3,18),torso=(10,7,7),l=(-56,11,0),r=(-63,-8,0))),(3583,dict(torso=(-7,-5,-5),head=(18,-2,-15),l=(-94,7,0),r=(-82,1,0))),(3607,dict(head=(-22,-6,8),torso=(-1,0,1))),(3632,dict(head=(-15,4,18),brow=1,r=(-145,29,6))),(3657,dict(head=(-26,-1,2),r=(-137,8,3))),(3677,dict(head=(-17,4,-19),r=(-142,29,0)))]
        expressions=[(3511,'disquiet'),(3579,'gasp'),(3614,'smile')];blink=[3573,3603,3650]
        angles=[(3511,0),(3571,0),(3580,-32),(3591,21),(3615,4),(3642,0),(3678,-11)]
    else:
        motions=[
        (2843,dict(l=(-68,4,0),r=(-87,5,0),el=(-14,-11),brow=0,head=(-4,1,9))),
        (2882,dict(l=(-92,-3,0),r=(-56,-3,0),head=(11,2,28),torso=(3,4,5))),
        (2902,dict(l=(-74,-1,0),r=(-82,0,0),head=(19,1,6),brow=10)),
        (2912,dict(head=(17,2,-11),torso=(7,-4,1),l=(-63,11,0),r=(-82,0,0))),
        (2918,dict(torso=(-11,9,-9),head=(7,3,15),l=(-109,-18,0),r=(-63,-18,0),brow=17)),
        (2929,dict(torso=(6,-8,4),head=(13,4,-13),l=(-86,-3,0),r=(-65,-3,0))),
        (2943,dict(torso=(2,4,-3),head=(15,-7,-26),l=(-66,3,0),r=(-86,2,0))),
        (2958,dict(torso=(6,3,1),head=(7,-5,29),l=(-85,1,0),r=(-63,-5,0),brow=10)),
        (2968,dict(torso=(3,1,3),head=(13,4,23))),
        (2979,dict(torso=(-2,-1,1),head=(-23,1,-21),brow=19,l=(-74,2,0),r=(-104,11,0))),
        (2993,dict(torso=(-4,-3,-5),head=(-34,7,-19),r=(-112,-2,0),el=(-18,-41),brow=12)),
        (3009,dict(torso=(-1,1,-4),head=(-29,2,6),l=(-74,2,0),r=(-114,-1,0),el=(-16,-43),brow=7))]
        expressions=[(2892,'disquiet'),(2917,'gasp'),(2939,'disquiet'),(2978,'gasp')];blink=[2871,2918,2949,2971,2996]
        angles=[(2843,22),(2882,-27),(2905,10),(2916,-19),(2923,31),(2936,-13),(2943,-21),(2956,23),(2965,8),(2978,1),(3009,-4)]
    perform(a,motions,expressions,blink,breath=.54)
    for f,v in angles:at(wheel,f,rot=(0,v,0))
    return a
def sunlark(release=False):
    group('43 | Captain of the Sunlark')
    q=ship((0,-18,.12),16,.964,silkblue,76,False)
    crew(q,release)
    if not release:
        for f in range(2843,3014,2):
            u=f-2843
            k=ease(f,2908,2937)
            x=-1.084+min(u,70)*.024-.616*ease(f,2913,2934)
            y=-19.505+min(u,70)*.022
            ang=18+.874*cos(.069*u)
            t0=interp(f,[(2908,0),(2916,1),(2925,-.431),(2934,.153),(2945,0)])
            at(q,f,(x,y,.138+.136*cos(.13*u)*(1-k)+.29*t0),((1-k)*3.15*sin(u*.136)+4.3*t0,(1-k)*1.615*cos(u*.107)+5.864*t0,mix(ang,16.247,k)))
    else:
        for f in range(3511,3682,2):
            u=f-3576;k=ease(f,3571,3608)
            t0=interp(f,[(3573,0),(3582,1),(3594,-.731),(3604,.337),(3615,0)])
            at(q,f,(-.02+max(u,0)*.055,-17.965+max(u,0)*.016,.138+.136*cos(.13*u)*k+.551*t0),(k*3.849*sin(u*.136)-9.277*t0,k*2.373*cos(u*.107)+5.793*t0,16.247+2.148*sin(.048*u)*k))
    return q
def capcam(q,keys,name='11b • The frozen wheel'):
    rows=[]
    for f,eye,target,mm,roll,point,iris in keys:
        sc.frame_set(f)
        A=lambda v:tuple(q.matrix_world@V(v))
        rows.append((f,A(eye),A(target),mm,roll,A(point) if isinstance(point,(tuple,list)) else point,iris))
    driftcam(name,rows)

