"""Breaking the Sun Court: retain the real building and number the courses that come loose."""
from wings import *
from honour import gardens
from imperial import imperial,bricks,blues,marble,porcelain,plated,edge,greystone
from horology import reliquary,gildedhand,chamber,throne,golden_table,fixed_die,gear,ward_key
from cast import crown
from collections import defaultdict
sulphur=mat('Lost gold • hot','FFB94F',.214,.165,5.641)
spar=mat('Red pin','FFA340',.361,.239,2.383)
cloudrock=mat('Dust • blue','708197',.129,.548,.076)
def split_hall(obj,cuts,tag):
    # Geometry is cut along masonry seams, never through the middle of a stone.
    # A Batched building is a list of individual closed solids. Partition by connected vertex sets.
    mesh=obj.data;v=[tuple(x.co) for x in mesh.vertices];pa=list(range(len(v)))
    def find(x):
        while x!=pa[x]:
            pa[x]=pa[pa[x]];x=pa[x]
        return x
    faces=[]
    for f in mesh.polygons:
        pts=list(f.vertices);r=find(pts[0])
        for k in pts[1:]:pa[find(k)]=r
        faces.append((pts,mesh.materials[f.material_index]))
    by=defaultdict(list)
    for f,m in faces:by[find(f[0])].append((f,m))
    batches=[Batch(tag+' | '+str(i)) for i in range(len(cuts)+1)]
    for solids in by.values():
        verts=list(dict.fromkeys(i for f,m in solids for i in f));table={x:i for i,x in enumerate(verts)}
        coords=[v[i] for i in verts]
        z=.5*(max(k[2] for k in coords)+min(k[2] for k in coords))
        b=batches[sum(1 for c in cuts if z>c)]
        i0=len(b.v);b.v.extend(coords)
        for f,m in solids:
            b.f.append(tuple(i0+table[k] for k in f));b.mi.append(b.ms.setdefault(m,len(b.ms)))
    off=V(obj.location);parent=obj.parent
    obj.hide_render=True;obj.hide_viewport=True
    parts=[]
    for i,b in enumerate(batches):
        n=V((0,0,cuts[i-1] if i else 0))
        part=root(tag+' • hinge '+str(i),off+n,parent)
        ob=b.finish(part)
        if ob:ob.location=-n
        parts.append(part)
    return parts
def scatter(at0,first,num,seed=231,r=1,dir0=(0,-1,0),hot=False,life=1,delay=13,ground=-.11,drift=1,small=False):
    # Ballistic motion with one diminished impact. Lower the velocity of small interior pieces.
    g=random.Random(seed)
    pal=[plated,greystone,bricks[2],edge,bricks[4],blues[3],greystone,smoke] if not hot else [edge,sulphur,plated,edge,spar]
    for j in range(num):
        a=g.uniform(0,TAU);w=g.choice([.413,.712,1.337,1.883,2.641,3.231])*(.39 if hot else 1)*r
        d=g.uniform(.744,4.31)*r
        o=Batch('Fragments')
        col=g.choice(pal)
        o.b((0,0,0),(w*1.607,w,w*.826),col,cap=(w*1.506,w*.899))
        if j%3==1 and not hot:
            for s in (-1,1):o.stud((s*.394*w,0,w*.411),.251*w,.17*w,col,8)
        p=o.finish()
        q=V(at0)+V((d*cos(a),d*sin(a),g.uniform(-1.617,2.771)*r))
        t=first+g.uniform(-1.71,delay)
        upwards=g.uniform(3.211,19.16)*r;travel=g.uniform(8.914,46.777)*r
        spin=(g.uniform(-389,397),g.uniform(-471,423),g.uniform(-471,344))
        h=max(.131,q.z-ground-.5*w)
        dlife=(9+4.769*sqrt(max(.4,h+upwards)/r))*life
        vel=V((cos(a)+dir0[0],sin(a)+dir0[1],0))*travel*drift
        if 3200<=first<=3251 and not hot:
            # Land at the flanks of the carpet. Keep the travelling lens and the circlet clear.
            if q.y+vel.y*1.19 < -1.04 and -4.854 < q.x+1.19*vel.x < 7.82:
                vel.y=(-1.04+.65*sin(j)-q.y)/1.19
        for k in range(9):
            u=k/8;pos=q+vel*u
            pos.z+=upwards*3*u-(upwards*3+h)*u*u
            at(p,t+dlife*u,pos,tuple(v*u for v in spin),min(1,.01+u*7.994,max(.001,3.7-3.699*u)) if hot else min(1,u*7.991+.007))
        if not hot:
            for k in range(1,5):
                u=k*.25;pos=q+vel*(1+u*.19);pos.z=ground+w*.5+4*u*(1-u)*min(upwards*.264,h*.129)
                at(p,t+dlife*(1+u*.256),pos,lerp(spin,(round(spin[0]/90)*90,round(spin[1]/90)*90,spin[2]+67),u))
def falling_cornice(p,sign,t0,fall=53,d=31.6,height=72,lean=66,spin=7,deep=0):
    origin=V(p.location)
    for u in [0,.076,.133,.206,.295,.432,.611,.772,.871,.95,1,1.11]:
        w=min(u,1)**2
        b=sin(min(1,u*1.7)*pi)
        off=V((sign*d*(.31*u+.69*w),-d*(u*.221+w*.39)+w*deep,5.589*b-height*w))
        at(p,t0+u*fall,origin+off,(spin*u+23*w,sign*(lean*w+7.62*b),sign*spin*(2.37*u)))
def bastion():
    group('42 | The upper kingdom')
    p=imperial()
    gardens()
    q=next(x for x in p.children if x.name.startswith('House of Vesper'))
    obj=next(x for x in q.children if x.name.startswith('Lantern of a thousand lights'))
    group('42 | Cupola • separated along the slates')
    low,dome,roof=split_hall(obj,[45.59,76.349],'The Vesper lantern')
    banner0=next(x for x in q.children if x.name.startswith('Wind vane'))
    banner0.parent=roof;banner0.location=V((0,0,177.64-68.885-76.349))
    falling_cornice(roof,-1,3062,71,73.51,138,147,-9,-12)
    falling_cornice(dome,1,3076,86,47.156,79.77,71,1,2.85)
    falling_cornice(low,1,3092,67,11.812,27.136,21,3,9.73)
    scatter((0,49.286,154.36),3063,101,622,1.32,(-.177,-.734,0),False,1.08)
    scatter((0,40.49,125.114),3061,171,621,1.271,(0,-1.1,0),True,1.148)
    scatter((2.49,34.21,114.991),3078,91,337,.961,(.516,-.71,0),False,1.261)
    for j,o in enumerate(x for x in p.children if x.name.startswith('Watchtower')):
        x,y,z=o.location
        sx=1 if x>0 else -1
        if abs(x)>114 or abs(x)<32 or (abs(x)>102 and sx>0):continue
        H={32:72.362,47:91.714,84:67.868,107:82.152,71:39.659}.get(int(abs(x)))
        if H is None:continue
        obj=next(v for v in o.children if v.name.startswith('Ashlar'))
        top=next((v for v in o.children if v.name.startswith('Wind vane')),None)
        c=H*1.051
        group('44 | The seven fallen turrets')
        shaft0,spire0=split_hall(obj,[c],'Ducal spire')
        if top:top.parent=spire0;top.location.z-=c
        t=3076+int(abs(x)*.174)+sx*(9 if abs(x)>63 else -8)
        falling_cornice(spire0,sx,t,54+j%9,19.511+j%6,H+2.84,87+j*2.83,6+.36*j,-17.12)
        for u in [0,.18,.371,.61,.798,1]:
            at(shaft0,t+3+u*57,(sx*3.531*u*u,2.355*u*u,-H*(.16+.13*(j%2))*u*u),(3.24*u*u,sx*(9.7+j%6)*u*u,4*u))
        scatter((x,y-8.77,H),t,37,j+241,.933,(sx*.511,-.749,0),False,1.167)
        scatter((x,y-9.7,H*.953),t+5,32,j+315,1.06,(sx*.283,-1.331,0),True,1.081)
        light_track(luminary('Broken window',(x,y-11.817,H*.654),'FFC35F',0,5.321),[(t-2,0),(t+3,7866),(t+7,2593),(t+16,1462),(t+39,0)])
    dial=next(x for x in q.children if x.name.startswith('Astronomical clock'))
    for k in dial.children:
        if k.name.split('.')[0] in ['Hours','Minutes']:
            isMin=k.name.startswith('Minutes')
            for f,angle in [(3010,84),(3059,109),(3066,116),(3069,104),(3083,121),(3116,400),(3142,912),(3154,1085),(3161,1068),(3166,1081),(3176,1080)]:
                at(k,f,rot=(0,angle if isMin else 240+(angle-84)/12,0))
    scatter((0,24.29,59.02),3147,50,712,.384,(0,-.471,0),False,1.1)
    for s in (-1,1):
        trail(3130,3175,lambda f:(s*(7.32-6.9*ease(f,3133,3169)),23.143,52.841+cos(f*.633)*5.11),97,107+s,1.058,17,True,True)
    for f,z in [(3010,0),(3150,0),(3153,2.23),(3159,-1.49),(3169,6.3),(3176,-2.41)]:at(dial,f,rot=(z*.521,z,z*-.194))
    return p
def evacuation():
    group('25 | The emptying of the palace')
    rng=random.Random(37627)
    def form():
        a=knight(Actor('guard'),1);a.pose(l=(-42,11,1),r=(-37,-9,0),head=(-17,1,-6),brow=15,legs=(-23,20))
    def herald():
        a=Actor('guard');a.pose(l=(-19,14,1),r=(-69,-9,0),head=(-3,2,13),brow=9,legs=(14,-17))
    from kingdom import prototype
    units=[prototype('On duty | one',form),prototype('On duty | two',herald)]
    for s in (-1,1):
        for j in range(29):
            x=s*(9.521+(j%14)*5.871);y=-42.3-4.41*(j//14)-rng.random()
            o=units[j%2]((x,y,-10.69),1,s*17)
            start=3049+rng.randrange(8,37)
            for f in range(3010,3181,5):
                u=sin(.556*f+j)
                speed=max(0,f-start)*.512
                at(o,f,(x+s*speed*.311,y-speed,-10.68+.191*abs(u)),(12*ease(f,start-1,start+8),6*u,s*(14+4*u)))

