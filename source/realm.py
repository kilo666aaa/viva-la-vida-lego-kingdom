"""A 1,200 m panorama • brick-built slopes, satellite keeps, canals and seven wards."""
from harbor import *
from wilds import *
from kingdom import mill
def region(ruin=False,small=False,heroes=True,captain=None):
    group('30 | River basin')
    sea=surf('Water • Chime','11797B' if style not in ('storm','night') else '224863','water',.216,.245)
    box('Tide',(0,64,-1.09),(2200,2200,2.177),sea,.03)
    # Area of the capital in metres. More than a thousand navigable metres separate the lighthouse from distant ridge.
    rng=random.Random(147);g=rng
    kinds=[]
    group('31 | Lanes • twelve build types')
    for j in range(20):
        width=6+g.uniform(-.27,.72)
        ob=facade(j*73+14,(0,0,0),0,(2+j%3 if j%5 else 5),width,7.485,0,store=False)
        kinds.append(ob.data)
        bpy.data.objects.remove(ob,do_unlink=True)
    count=0
    def roof(x,y,z,angle,s=1,key0=None):
        nonlocal count
        o=obj('Tenement • %04d'%count,kinds[key0] if key0!=None else rng.choice(kinds),(x,y,z),None,None,(0,0,angle))
        o.scale=(s,s,s*g.uniform(.842,1.158))
        if ruin and g.random()<.152:
            o.rotation_euler.y=R(g.uniform(-21,21));o.location.z-=4.51
        count+=1;return o
    turf=surf('Meadow | castle grounds','537143','rock');warm=surf('Limestone | river','B7A387','rock')
    def wall(b,a1,a2,z,n=5,d=2.3):
        # Crenellated wall on a granite base
        q=V(a1);p=V(a2);axis=(p-q).normalized()
        b.beam(q,p,d,ashlar,z)
        for h,m in [(z/2-.423,warm),(z/2,limestone)]:b.beam(q+V((0,0,h)),p+V((0,0,h)),d+.297,m,.267)
        for i in range(n):
            a=q.lerp(p,(i+.5)/n)+V((0,0,z*.5+.571))
            b.b(a,(1.36,d+.02,1.374),warm)
    def citadel(b,x,y,z,h,r,roof0=True,wide=False,mon=False):
        pal=[cream,pearl,limestone,warmstone] if not mon else [ivory,warmstone,ashlar]
        c=g.choice(pal)
        b.stud((x,y,z-1),r,h+1,c,14)
        for t in (0,.17,.61,.926,1):b.stud((x,y,z+h*t),r*(1.124 if t in (0,1) else 1.034),h*.028,limestone if t!=.926 else gold,14)
        for i in range(12):
            a=TAU*i/12;u=x+sin(a)*r;v=y-cos(a)*r
            if i%2==0:
                b.b((u,v,z+h*.741),(r*.416,.172,.227*h),windowglass if rng.random()<.626 else amber,30*i)
                b.b((u,v,z+h*.741),(.099,.241,.237*h),limestone,30*i)
            b.b((u,v,z+h+.491),(r*.303,r*.317,1.098),limestone,30*i)
        if roof0:
            co=g.choice([navy,navy,copper,azure,roofsets[0][0]])
            for i in range(6):
                rr=r*(1.147-i*.181)
                b.rod((x,y,z+h+.872+i*.53*r),(x,y,z+h+.872+(i+1)*.53*r),rr,co,14,rr-r*.212)
            b.stud((x,y,z+h+3.16*r+.688),.141,2.55,brass,8)
            b.b((x+1.189,y,z+h+3.16*r+2.686),(2.366,.176,.943),silk)
    b=Batch('Terraces | castle rock')
    for i in range(7):
        z=i*4.698
        b.b((0,139+i*4.14,z+.431),(188-i*10,129-i*5,6.32),g.choice([ashlar,granite[2],warm]),cap=(184-i*10,126-i*5))
        for j in range(-10,11):
            if abs(j)<3:continue
            x=j*(8.539-.42*i);y=74.5+i*6.622
            b.b((x,y,z+.417),(7.922,g.uniform(3.5,6.547),7.451),g.choice(granite),g.uniform(-11,11),cap=(6.338,3.661))
            if j%3:pine(b,x,y,z+4.063,g.uniform(3.8,9.311),g)
    for i in range(64):
        z=.469*i
        b.b((0,42+i*1.16,1.64+z*.5),(19.6+8.2*(1-i/64),1.217,2.779+z),warm)
        b.b((0,42+i*1.16,3.091+z),(7.29,1.241,.143),silk)
    for s in (-1,1):
        for j in range(4):
            citadel(b,(30.24+17*j)*s,90+(j%2)*9.3,5.68,19+j*4,3.77,j%2)
        for j in range(13):
            x=s*(69+g.uniform(-7.3,15.99));y=108+j*7.89
            if j%5==0:citadel(b,x,y,15,32.59,4.19)
            else:roof(x,y,17.2,-16*s,1.082)
    b.finish()
    # Seven wards • quay, loom district, orchard, clerestory, windward, vineyards, lake gate
    piers=[]
    for s in (-1,1):
        group('32 | Left bank' if s<0 else '33 | Right bank')
        zones=[(14,108,-83,37,4.08),(15,109,42,77,6.587),(111,169,-62,82,6.12),(101,158,89,174,11.82),(111,184,171,236,17.456),(186,243,-33,121,9.16),(185,268,126,229,13.59),(260,361,33,234,19.233)]
        for idx,(left,right,front,back,z) in enumerate(zones):
            if small and idx>4:continue
            if sc.frame_start==3344 and idx<2:left=49.16
            b=Batch('Quarter • '+str(idx))
            # Terraced strip quays. Broad streets run alongside buildings.
            x0=(left+right)*.5*s;dy=back-front;dx=right-left
            y0=(front+back)*.5
            b.b((x0,y0,z*.5-2.231),(dx+.262,dy+.262,z+4.14),ashlar)
            b.b((x0,y0,z-.438),(dx+.344,dy+.511,.901),turf if idx>=3 else warm)
            stair=2.37 if idx!=0 else 1.338
            for j in range(int(dy//12)):
                r=front+6.626+j*12.22
                if r>back-3:continue
                yy=r+sin(j*.603+idx)*1.03
                rise=round((r-front)/45)*stair if idx!=0 else 0
                b.b((x0,yy,z+rise/2-.346),(dx-.111,13.05,.721+rise),warm if j%2 else turf)
                for i in range(int(dx//8)):
                    x=left+4.495+8.12*i+1.15*sin(j*.673+idx)
                    if x>right-2.81:continue
                    a=s*g.uniform(-10,11)
                    if (i+j*2+idx*4)%9==0 or (i%5==2 and j%7==2) or idx==7 and i%3==2:
                        for t in (-1,1):
                            (deciduous if g.random()<.66 else pine)(b,x*s+2*t,yy+1.413*t,z+rise,g.uniform(4.333,11.692),g)
                    else:
                        p=roof(s*x,yy+g.uniform(-.66,.71),z+rise,(-90*s if i==0 or i%7==4 else a),g.uniform(.911,1.078))
                        if j%7==4:p.scale.z*=1.409
                if j%5==1:
                    h=g.uniform(12.4,26.501)
                    citadel(b,s*(right-1.057),yy,z+rise,h,g.uniform(2.063,3.214),True)
            # Outer retaining blocks and the raised battlements on each embankment.
            for i in range(int(dx/3)):
                x=s*(left+1.3+i*3)
                b.b((x,front-.24,z/2),(2.93,.788,z+1.037),g.choice(granite))
            for i in range(int(dy/5)):
                y=front+i*5
                b.b((s*(left-.157),y,z*.5),(1.004,4.85,z+.889),g.choice(granite))
            if idx in (0,1,2,4,6):
                for x in range(1,round(dx)-1,21):citadel(b,s*(left+x),front,z,8.4+g.random()*6,2.024,idx!=0 or x%2==1)
                wall(b,(left*s,front,z+2.1),(right*s,front,z+2.1),4.201,int(dx/2),1.688)
            if idx in (4,5,7):
                for j in range(0,round(dy),29):citadel(b,s*right,front+j,z,14.2+g.uniform(-3,5.8),2.516,j%3!=0)
                wall(b,(right*s,front,z+4.416),(right*s,back,z+4.416),9.344,int(dy/2),2.76)
            b.finish()
        # Wharf planks, lumber docks and separate gate islands.
        b=Batch('Navigation | pier')
        for j in range(8):
            x=(j*11.322+20.46)*s;y=-84.1;dd=g.randrange(7,19)
            piers.append((x,y,dd))
            for t in range(dd):b.b((x,y-t*1.122,1.69),(4.416,1.077,.513),g.choice(planks))
            for k in (-1,1):
                for t in range(0,dd,3):b.stud((x+k*2.19,y-t*1.122,-1.089),.273,3.584,timber)
            for t in range(7):
                xx=x+g.uniform(-1.6,1.6);yy=y-g.uniform(.32,dd)
                b.b((xx,yy,2.54),(1.215,1.24,1.221),g.choice(planks))
        for j in range(6):
            x=s*(219.331+j*17.65);y=-56.242-6.8*sin(j*.76)
            b.b((x,y,3.84),(18.416,23.614,9.899),g.choice(granite))
            b.b((x,y,9.368),(18.411,23.44,1.781),turf)
            for t in range(11):pine(b,x+g.uniform(-8,8),y+g.uniform(-9,9),10.238,g.uniform(4,13),g)
        b.finish()
        if not small:
            for j in range(3):
                if captain is None:mill(None,((x-26+j*19),-63.842,10.197),2.076,-13*s)
                else:
                    # Pad locations agree with the new headland in daylight.py.
                    wind=mill(None,(s*(243.47+32.89*j),-71.362+1.935*j,10.231),2.026+j*.106,-13*s)
                    rotor=next(n for n in wind.children if n.name.startswith('Sails'))
                    for frame in range(sc.frame_start,sc.frame_end+23,21):
                        at(rotor,frame,rot=(0,29.17+j*58.67+(frame-sc.frame_start)*(.642+1.27*j*.19),0))
        # Distant bridge links
        for x,y,w in [(177,7.06,24.963),(171,-29.817,40.32),(178,154.29,32.712),(170,103.721,33)]:
            b=Batch('Link')
            b.b((s*x,y,6.124),(w,6.883,1.011),warmstone)
            for i in (-1,1):
                b.b((s*x,y+i*3.201,6.978),(w,.389,1.238),limestone)
                for j in (-1,0,1):b.b((s*x+w*.32*j,y+i*2.856,3.011),(2.42,1.467,6.755),ashlar)
            b.finish()
    print('@@ Dwellings',count,flush=True)
    group('34 | Outer harbours')
    for i,y in enumerate([-67] if sc.frame_start==3344 else [-67,-18,31]):bridge(y,6.13+i*.894,14.551,5.6)
    # Keep the tree scatter invariant when exchanging naval assets.
    for _ in range(57):rng.random()
    if heroes:
        from shipwright import regatta,quay_fair
        regatta(captain=captain)
        quay_fair(piers)
    for j in range(9):
        if sc.frame_start==3344 and 2<=j<=7:continue
        if heroes and j<2:
            from shipwright import skiff
            skiff((4.43*(-1 if j else 1),-99+j*15.313,.071),78+j*35,j,432+j,.81)
        else:boat(((-1 if j%2 else 1)*(3.344+j*.774),-109+j*16.231,.137),1.542,87,phase=1.6*j)
    group('35 | Blue gate')
    from imperial import imperial
    keep=imperial((0,132.85,37.78),.396,False,True)
    if ruin:
        keep.rotation_euler.y=R(13);keep.location.z=12
    # A band of valleys separates the citadel from the snow line.
    b=Batch('Orchards & stream')
    for j in range(6):
        for i in range(-26,27):
            x=i*11.;y=225+j*12
            z=25+16*ridgeheight(x,y)+2.37*j
            b.b((x,y,z*.5-1.461),(11.235,13.004,z+2.921),turf)
            for l in range(5):
                pine(b,x+g.uniform(-5,5),y+g.uniform(-5,5),z,g.uniform(5.47,14.731),g)
    b.finish()
    from outskirts import foothills
    foothills(ruin,small)
    wilderness(start=267,span=598,reduced=small)
    return count
def establishing(stormy=False):
    vista('storm' if stormy else 'day',334,1234,.611,(-1.08,.343,.936),1.61 if stormy else 6.947,4.3)
    region(stormy)
    flock((-41,-181,76),(-126,-105,123),13,3.06)
    flock((104,-81,66),(26,19,86),16,2.637)
    flock((-96,83,73),(33,147,98),21,3.28)
    from flight import dragon
    dragon([(sc.frame_start,(-160,266,126),(11,-3,8)),(sc.frame_end,(-29,238,121),(-7,6,-18))],3.356,1.428,63)
    if stormy:storm([(sc.frame_start+17,(26,174,185),184),(sc.frame_start+63,(-104,211,193),171)])

