"""Ledger of the Sun • the royal hall seen during the golden bargain and at its end."""
from imperial import *
from acting import *
from arcane import loop,fate_cube,luminary,ice,spark,stardust,conjurer
from honour import knight,steel
from kingdom import prototype
top=2.057
golden=mat('Sun metal','FFB936',.692,.232,.184)
sunlit=mat('Living gold','FFBC41',.426,.191,1.039)
hot=mat('Glint','FFEB9A',.079,.163,4.76)
poolcoat=mat('Inset | river','137C83',.269,.202)
def candelabrum(loc,s=1,arcs=5):
    q=root('Hanging light',loc);q.scale=(s,)*3
    cyl('Brass trunk',(0,0,1.513),.093,2.923,plated,q,n=16)
    for j,z in enumerate([.13,.324,.513,2.136,2.888]):
        cyl('Ring',(0,0,z),[.533,.351,.233,.19,.331][j],.193,brass if j%2 else edge,q,n=16)
    for j in range(arcs):
        a=j*TAU/arcs;x=.831*cos(a);y=.831*sin(a)
        line('Sconce',(0,0,2.494),(x,y,2.882),.061,plated,q,10)
        cyl('Drip',(x,y,2.864),.214,.138,brass,q,n=12)
        cyl('Candle',(x,y,3.181),.134,.544,linen,q,n=16)
        lathe('Taper',(x,y,3.465),[(.072,0),(.131,.089),(.117,.215),(.036,.415)],hot,q,n=9)
    return q
def throne(loc=(0,9.196,1.38),broken=False):
    p=root('The seat of gold',loc)
    b=Batch('Seat | enamel and gold')
    for j,(z,w,d,h,m) in enumerate([(.236,5.05,3.2,.496,smoke),(.581,4.79,3.006,.244,plated),(.856,4.47,2.831,.32,porcelain),(1.19,4.11,2.867,.36,plated),(1.489,3.808,2.715,.371,kingred)]):
        b.b((0,0,z),(w,d,h),m)
    for j in range(-5,6):
        x=j*.377;h=7.98-.433*abs(j)
        b.b((x,1.029,h*.5+.483),(.385,.71,h),plated)
        b.b((x,.682,h*.5+.58),(.321,.2,h-.413),silkblue)
        banding(b,x,1.037,h+.615,.307,.025,.86,edge,8)
    for s in (-1,1):
        x=s*1.88
        for y in (-1.061,1.068):
            shaft(b,x,y,.393,.213,2.259,True,plated)
        b.b((x,0,2.477),(.833,3.168,.389),plated)
        b.stud((x,-1.104,2.57),.292,.312,bright)
        b.b((x,1.12,4.496),(.27,.872,4.869),bronze)
    b.star((0,.421,5.634),1.524,edge,12,.484)
    disc(b,0,.388,5.634,.789,.239,bluegold)
    disc(b,0,.191,5.634,.586,.201,golden)
    b.star((0,.061,5.634),.445,gem,6,.683)
    b.finish(p)
    if broken:p.rotation_euler.y=R(-19)
    return p
def chamber(mode='gold',broken=False,with_throne=True):
    group('11 | The inlaid pavement')
    storm0=mode in ('night','storm')
    # Lighting in a closed hall, with amber glass contrasted against deep lapis.
    for obj0 in sc.objects:
        if obj0.type=='LIGHT':obj0.data.energy=0
    sc.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.25
    g=random.Random(326)
    b=Batch('Gallery and ambulatory')
    b.b((0,2,-.437),(51,67,.682),smoke)
    for i in range(-11,12):
        for j in range(-13,14):
            x=2.033*i;y=2.032*j
            b.b((x,y,-.118),(2.016,2.017,.217),blues[0] if (i+j)%2 else smoke)
            if j%3==0:b.b((x,y,-.009),(.31,.31,.028),brass,45)
    b.b((0,1,.004),(6.447,44.914,.028),silk)
    for s in (-1,1):
        for j in (3.03,2.881,5.983,8.441):b.b((s*j,1,.022),(.094,43,.024),plated)
        for j in range(4):
            b.b((0,8.921+.541*j,.127+j*.357),(12.581-.577*j,8.433-j*.931,.384),bricks[j%5])
            b.b((0,8.924+.537*j,.33+j*.357),(5.612,8.442-j*.926,.034),silk)
    b.b((0,20.17,16),(49,3.573,33.256),greystone)
    b.b((0,18.16,14.61),(18.33,.616,29.589),bluegold)
    rose(b,0,17.486,15.671,6.744,True)
    for t in (0,1,2):
        for s in (-1,1):
            tracery(b,s*(10.311+4.544*t),18.237,2.969,3.011,17.87,not storm0,True)
    for s in (-1,1):
        brocade(b,7.54*s,15.854,17.701,3.62,14.042,kingred,True)
        for j in range(7):
            y=-17.25+j*5.767
            x=11.412*s
            shaft(b,x,y,0,.851,16.714,j>=2)
            for t in (-1,1):
                x2=x+t*.771
                shaft(b,x2,y-.026,.011,.356,16.719,False,plated)
            b.b((x,y,16.877),(3.92,3.297,.887),marble)
            X0=x
            # Ribs rise overhead to a repeated keystone. Narrow vaults leave space for slanted light.
            for i in range(12):
                a0=pi*.5*i/12;a1=pi*.5*(i+1)/12
                def pt(a):return (X0*cos(a),y,16.411+11.56*sin(a))
                b.beam(pt(a0),pt(a1),.671,bricks[(i+j)%6],.761)
                b.rod(V(pt(a0))-V((0,.476,.217)),V(pt(a1))-V((0,.476,.217)),.116,plated)
            b.b((s*19.564,y,14.998),(2.434,5.723,30.231),smoke)
            if j%2==1:brocade(b,9.687*s,y-.83,12.772,3.357,8.544,bluegold if j==3 else kingred,True)
            else:
                for h in range(4):b.stud((x,y,3.75*h+.372),1.016,.177,edge,16)
            for k in range(7):
                b.b((s*17.346,y,4.138+k*2.892),(.531,4.932,2.734),azureglass if (j+k)%3 else (amber if not storm0 else bluegold))
                for i in (-1,1):b.b((s*17.01,y+.951*i,4.138+k*2.892),(.144,.19,2.853),plated)
            if j in (2,4,6):candelabrum((s*7.9,y,.058),1.22)
    b.b((0,0,29.16),(47,43,1.667),bluegold)
    b.finish()
    if with_throne:chair=throne(broken=broken)
    else:chair=None
    group('12 | Luminous glass')
    for s in (-1,1):
        light('Clerestory',(s*10.969,4,10.631),(0,0,3.37),2077 if storm0 else 4868,'436DFF' if storm0 else ('98D9FF' if s<0 else 'FFC477'),5.22)
        light('Raking light',(s*6.01,12.519,7.789),(0,12.088,2.787),1164 if storm0 else 2126,'5F7FB2' if storm0 else 'FFB653',3.736)
        for y in (-5.164,5.93,17.57):luminary('Tapers',(s*8.32,y,4.719),'FF9D4D',79 if storm0 else 196,1.127)
    light('Eye reflection',(-4.523,-6.481,7.363),(.048,-1.562,2.285),453 if storm0 else 1084,'92BDFF' if storm0 else 'FFE8BF',5.149)
    light('Carpet bounce',(4.711,-5.802,4.662),(.138,-1.637,2.346),274 if storm0 else 455,'EB8842' if storm0 else 'FFEBD9',4.217)
    light('Gold caustic',(1.992,3.406,7.844),(0,0,2.976),834 if storm0 else 1992,'96C4FF' if storm0 else 'FFCB7A',3.421)
    dust(132,9,11,12,.024,(0,4.11,0))
    return chair
def golden_table(spread=None,complete=False):
    group('17 | Compass of the seven wards')
    p=root('A map of the realm',(0,-4.311,0))
    g=random.Random(238)
    for r,z,h,m in [(2.433,.128,.227,smoke),(2.224,.348,.223,plated),(1.861,.489,.189,lead),(1.122,.918,.85,brass),(1.361,1.371,.171,plated),(3.221,1.615,.311,timber),(3.681,1.773,.166,edge),(3.718,1.886,.154,strut),(3.741,1.99,.103,plated),(3.601,2.03,.054,bluegold),(3.271,2.046,.025,poolcoat)]:
        cyl('Inlaid oak',(0,0,z),r,h,m,p,n=64,b=.019)
    b=Batch('Table | ivory rays')
    for j in range(96):
        a=TAU*j/96;x,y=sin(a),cos(a)
        b.b((x*3.437,y*3.437,2.062),(.046 if j%6 else .086,.111 if j%4 else .222,.024),edge if j%3 else pearl,-360*j/96)
        if j%8==2:b.stud((x*3.662,y*3.662,2.032),.072,.056,gem if j%24 else bright,10)
        if j%2:b.rod((x*3.717,y*3.717,1.88),(x*3.749,y*3.749,1.88),.051,plated,8)
    for j in range(16):
        t=j*pi/8
        def uv(a,r,z=2.066):return (r*sin(a),r*cos(a),z)
        b.face([uv(t-.127,.576),uv(t,2.647 if j%2==0 else 1.992),uv(t+.127,.576),uv(t,.237)],plated if j%2==0 else brass)
        b.b((3.068*sin(t),3.068*cos(t),2.071),(.095,.095,.022),edge,j*22.5)
    b.finish(p)
    # The gold wave leaves the river channel and overtakes each borough one stone at a time.
    for j in range(9):
        for k in range(-8,9):
            x=k*.36;y=(j-4)*.59
            if x*x+y*y>8.212 or abs(x)<1.39:continue
            h=g.uniform(.052,.25)
            m=g.choice([granite[1],marble,slate,planks[1]])
            ob=box('Hillside | tile',(x,y,top+h/2),(.349,.563,h),golden if complete else m,.029,p)
            if g.random()<.658:
                a1=g.uniform(.15,.58)
                ob2=box('Model | home',(x,y,top+h+a1*.5),(.249,.369,a1),golden if complete else g.choice([marble,porcelain,limestone]),.019,p)
                wedge('Model | roof',(x,y,top+h+a1+.098),(.326,.429,.021,.435,.221),plated if complete else g.choice([*blues,silk]),p,.013)
    if spread:
        for j in range(9):
            r0=j*.371;r1=(j+1)*.37
            for k in range(20):
                t=k*TAU/20;step=TAU/20
                b=Batch('Light on water • '+str(j))
                pt=lambda theta,r:(r*sin(theta),r*cos(theta),top+.018)
                b.face([pt(t,r0),pt(t+step,r0),pt(t+step,r1),pt(t,r1)],sunlit if (j+k)%3 else edge)
                o=b.finish(p)
                t0=spread[0]+(spread[1]-spread[0])*j/10+g.uniform(-1.36,1.36)
                at(o,t0-1,(0,0,-.171));at(o,t0+1,(0,0,.087));at(o,t0+3,(0,0,.008))
        for i,(x,y,h) in enumerate([(-2.302,.095,1.17),(-1.975,.164,1.64),(-1.682,.062,.839),(2.193,-1.191,1.62),(1.833,-1.287,1.07),(2.537,-1.053,.954),(-2.076,-1.426,.931),(2.133,1.465,1.149)]):
            q=root('Gilt tower '+str(i),(x,y,top),p)
            cyl('Wall',(0,0,h/2),.183,h,golden,q,n=12)
            cyl('Parapet',(0,0,h),.231,.184,edge,q,n=12)
            lathe('Spire',(0,0,h+.076),[(.284,0),(.078,.364),(.038,.416)],gold,q,n=12)
            a0=spread[1]-8+i*1.17
            for u,s in [(0,.001),(.421,.73),(.777,1.063),(.873,.978),(1,1)]:at(q,a0+u*12,size=(1,1,s))
    return p
def court_extra():
    group('20 | Palace guard • interior')
    for i in (-1,1):
        for j in range(3):
            o=knight(Actor('guard',(i*(7.13+(.964 if j%2 else .127)),3.081+j*4.791,.023),-i*22,.977),j%2)
            t=F(100)+j*7+i*3
            listen(o,sc.frame_start,sc.frame_end,(.7,0,-i*8),(8,3,-i*18),min(max(t,sc.frame_start+14),sc.frame_end-17),j*1.2+i,arm=-14)
def roll_cube(k):
    # Dynamic grasp, free parabolic flight, rolling contact on the filleted edges of the die.
    o=fate_cube(enchanted=True)
    size=.746;o.scale=(size,)*3
    anchor=[]
    a=F(92);drop=F(96)+4
    for f in range(a,drop+1):
        sc.frame_set(f)
        m=k.hands[1].matrix_world
        d=V((-.115,-.307,.237))
        hand=m.translation+d
        u=ease(f,drop-11,drop)
        rx=-7+2*sin((f-a)*.2)+u*64
        ry=3+14*sin((f-a)*.079)+u*24
        rz=17-11*sin((f-a)*.097)+u*13
        at(o,f,tuple(hand),(rx,ry,rz))
        anchor.append(hand)
    sc.frame_set(a)
    loc=anchor[-1]
    def cubeheight(ang):
        q=Euler(tuple(map(R,ang))).to_matrix()
        return top+.029+size*(.13+.357*sum(abs(q[2][j]) for j in range(3)))
    # The front face shows the sun in the hand. The same face points upwards at rest.
    for f in range(drop+1,F(104)+1):
        n=f-drop
        if n<=19:
            u=n/19
            X=mix(loc.x,.508,u);Y=mix(loc.y,-3.856,u)
            ang=(mix(rx,257,u),mix(ry,173,u),mix(rz,129,u))
            z=mix(loc.z,cubeheight((257,173,129)),u)+.5*24.74*(19/24)**2*u*(1-u)
        elif n<=29:
            u=(n-19)/10;X=mix(.508,-.084,u);Y=mix(-3.856,-4.431,u)
            ang=lerp((257,173,129),(340,190,172),u)
            z=cubeheight(ang)+1.914*u*(1-u)
        elif n<=40:
            u=(n-29)/11;X=mix(-.084,-.217,u);Y=mix(-4.431,-4.917,u)
            ang=lerp((340,190,172),(448,175,204),u)
            z=cubeheight(ang)+.56*u*(1-u)
        else:
            u=ease(n,40,54);X=mix(-.217,-.174,u);Y=mix(-4.917,-5.013,u)
            ang=(interp(n,[(40,448),(43,461),(48,445),(52,451.5),(57,450)]),mix(175,180,u),mix(204,201,u))
            z=cubeheight(ang)
        z=max(z,cubeheight(ang))
        at(o,f,(X,Y,z),ang)
        anchor.append(V((X,Y,z)))
    return o,anchor
def fixed_die():
    q=fate_cube((-.174,-5.013,2.45),.746,True)
    q.rotation_euler=(R(450),R(180),R(201))
    return q

