"""The hand-opener of the Kingdom. A vaulted arch, a gilded bolt and a breakaway lapis door."""
from gate_stage import *
from gate_timing import *
import itertools
R0=4.697
EAVE=6.581
IMPACT=2.739
CROWN=5.862
def archpoint(side,t,off=0):
    rad=R0+off;a=t*pi/2
    return (side*rad*cos(a), EAVE+rad*sin(a)+.628*t**3)
def trace(side,k):
    if k<=.427:return side*R0,k/.427*EAVE
    return archpoint(side,(k-.427)/.573)
def paint(n):return mat('Arch | '+n,*{
 'black':('101D30',.192,.277),'bluestone':('173552',.267,.343),'lapis':('0B4876',.197,.239),
 'ivory':('EACF95',.17,.298),'wood':('4D1D2D',.137,.364),'gold':('CE7620',.697,.244),
 'sea':('047586',.31,.252),'green':('068EA2',.139,.174),'ink':('101A2B',.397,.302),
 'violet':('32274C',.493,.292),'copper':('974019',.574,.264),'tile':('152C45',.213,.343)}[n])
def wake(o,frame,diff=(0,0,-2.7),ticks=13,twist=(0,0,0)):
    p=V(o.location);r=tuple(degrees(v) for v in o.rotation_euler)
    for dt,k,v in [(-1,1,.00001),(0,1,.00001),(4,.68,.348),(ticks-3,.057,.941),(ticks,-.018,1.011),(ticks+3,0,1)]:
        at(o,frame+dt,p+V(diff)*k,[a+b*k for a,b in zip(r,twist)],v)
def emerge(p,atf,side=1):
    wake(p,atf,(side*.731,-.612,-1.373),12,(0,5*side,1))
def burst(o,start,dx,dz,end_y,angular,spin=None,delay=.0):
    rng=RNG
    p=V(o.location)
    # Delay, spring, pull, then gravity. The opening clears in front of the lens.
    for df,u,sc in [(-1,0,1),(0,0,1),(2,.032,1),(6,.208,1),(12,.514,1),(19,.801,1),(27,1.036,1),(40,1.359,.916),(52,1.69,.34),(55,1.721,.00001)]:
        time=max(df,0)/24.
        v=p+V((u*dx,u*end_y,u*dz-4.901*time*time))
        at(o,start+df,v,tuple(u*ang for ang in angular),sc)
def letter(text,where,height,zmaterial,p,tracking=1.08,tt='GARABD.TTF',deep=.039,b=.008):
    return phrase(text,where,height,zmaterial,p,tracking,tt,deep,b)
def sconce(side,holder,lum):
    o=root('Pilgrim lantern',(0,0,0),holder)
    lathe('Blue bowl',(0,0,-.542),[(.095,-.26),(.241,-.17),(.36,-.021),(.376,.076)],paint('black'),o,8,smooth_faces=False)
    lathe('Gilded hood',(0,0,.419),[(.407,-.06),(.418,-.01),(.346,.044),(.223,.165),(.135,.309),(.029,.486)],m('gold'),o,8,smooth_faces=False)
    lathe('Cut crystal',(0,0,0),[(.247,-.501),(.284,-.31),(.307,.31),(.246,.397)],lum,o,8,smooth_faces=False)
    for i in range(8):
        a=TAU*i/8
        line('Gilt frame',(.292*sin(a),.292*cos(a),-.49),(.319*sin(a),.319*cos(a),.392),.018,m('gold'),o,8)
    for z in (-.479,.382):cyl('Rim',(0,0,z),.368,.054,m('edge'),o,n=8,b=.017)
    lamp('Lamp on the arch',(0,-.314,.019),'FF942E',[(175,0),(219,0),(227,23.6),(248,16.7),(391,17.1),(414,18),(431,5)],.53,o)
def wall(g):
    group('20 | Vault • stone beginning at the touch of a wand')
    pulse=flashmat('The inner portal','2CE2FF',[(180,0),(199,.013),(212,4.3),(221,2.26),(256,1.76),(403,1.63),(414,3.7),(436,8.),(457,3.29)])
    amber=flashmat('The golden edge','FFE0A3',[(182,0),(201,.01),(212,3),(226,1.4),(262,.96),(412,1.64),(425,3.1),(447,5.64)])
    honey=flashmat('Lantern flame','FFAE48',[(187,0),(221,.01),(228,6.7),(239,4.83),(406,4.58),(446,7.8)])
    for side in (-1,1):
        q=root('Column | footings',(side*5.334,0,0),g)
        emerge(q,193+(side>0)*1,side)
        for i,(z,h,w,d,c) in enumerate([(.161,.316,2.335,2.216,'tile'),(.442,.286,2.121,2.026,'ivory'),(.632,.133,2.246,1.961,'gold'),
            (.938,.51,1.988,1.761,'bluestone'),(1.216,.083,1.927,1.816,'gold'),(1.41,.305,1.699,1.71,'ivory')]):
            box('Large ashlar',(0,0,z),(w,d,h),paint(c),.037,q)
        for j in range(-2,3):
            stud('Foundation stud',(j*.337,-.935,.941),.081,.129,m('gold'),q,(90,0,0),24)
        for j in range(9):
            sub=root('Course • fluted stone',(side*.081,0,1.557+j*.548),g)
            sub.location.x+=side*5.334
            emerge(sub,195+j,side)
            box('Pillar | binding stone',(0,0,.273),(1.492,1.284,.532),paint('ivory' if j%3==1 else 'bluestone'),.022,sub)
            for i in range(-1,2):
                cyl('Rib',(i*.43,-.648,.264),.242 if not i else .164,.556,paint('ivory' if i==0 else 'black'),sub,n=16,b=.015)
                if j in [0,4,8]:cyl('Fillet',(i*.43,-.648,.444),.291 if not i else .202,.066,m('gold'),sub,n=16,b=.012)
            box('Recessed light',(-.721*side,-.681,.245),(.052,.091,.535),pulse,.018,sub)
            if j%2==0:stud('Sun nail',(.558*side,-.797,.283),.098,.091,m('edge'),sub,(90,0,0),16)
        q=root('Corbel',(side*5.404,0,6.58),g)
        emerge(q,203,side)
        for j in range(4):
            box('Capital',(0,0,-.144+.169*j),(1.75+.142*j,1.57+.124*j,.163),m('sun') if j in [0,3] else paint('ivory'),.026,q)
        for i in (-1,0,1):
            box('Teeth',(i*.531,-.852,-.348),(.395,.241,.566),m('gold'),.036,q)
        for i in range(5):
            stud('Lantern arch',(-.727+i*.366,-1.018,.11),.113,.104,m('edge') if i%2 else pulse,q,(90,0,0),20)
        pillar=root('Outrider',(side*6.721,.218,0),g)
        wake(pillar,208,(side*.414,.374,-1.392),17)
        for z,h,wide,c in [(1.026,2.049,.606,'black'),(2.189,.316,.627,'ivory'),(4.581,4.552,.452,'lapis'),(6.979,.25,.503,'gold'),
                             (7.921,1.729,.376,'black'),(8.9,.239,.432,'gold')]:
            cyl('Turret',(0,0,z),wide,h,paint(c),pillar,n=10,b=.029)
        lathe('Slender spike',(0,0,9.021),[(.55,0),(.44,.17),(.292,.42),(.068,1.49)],m('gold'),pillar,10,smooth_faces=False)
        orb('Star ball',(0,0,10.51),.121,amber,pillar,n=15)
        for a in (-1,1):line('Filigree',(a*.251,-.421,2.374),(a*.251,-.421,6.91),.038,m('gold'),pillar,10)
        # The pennants carry an eight-point star rather than the title.
        cloth=root('Officer banner',(side*6.484,-.869,6.532),g)
        wake(cloth,211+int(side),(.184*side,0,2.049),15)
        prism('Banner | cut silk',(0,0,0),[(-.559,.074),(.559,.074),(.559,-2.992),(0,-3.84),(-.559,-2.992)],.073,m('royal'),cloth,.023)
        for i in (-1,1):
            box('Sun stitching',(.494*i,-.039,-1.451),(.041,.041,2.982),m('gold'),.009,cloth)
            line('Trim',(.494*i,-.057,-2.926),(0,-.061,-3.696),.023,m('edge'),cloth,10)
        for j in range(3):
            star('Constellation',(0,-.06,-.624-1.022*j),.414 if j==1 else .134,m('sun'),cloth,8 if j==1 else 4,.41,.073)
        gem(cloth,(0,-.161,-1.646),.157)
        lantern=root('Hanging sun',(side*5.465,-1.219,4.211),g)
        wake(lantern,213+side,(0,0,.992),11)
        line('Chain',(0,0,.866),(0,.37,2.024),.034,m('gold'),lantern,10)
        sconce(side,lantern,honey)
        # Layered arch moulding. Every radial stone is a discrete fitted element.
        for i in range(17):
            t0,t1=(i+.018)/17,(i+.982)/17
            cx,cz=archpoint(side,.5*(t0+t1),.627)
            seg=root('Voussoir %02d'%i,(cx,0,cz),g)
            wake(seg,202+round(.673*i),(side*.545,.269,-.991),11,(-5,side*13,3))
            for k,(r0,r1,y,dep,material) in enumerate([(-.022,1.327,.116,1.489,paint('bluestone') if i%2 else paint('tile')),
                 (-.061,.024,-.757,.121,pulse),(.073,.219,-.689,.282,m('gold')),(.226,.336,-.782,.176,m('edge')),
                 (.403,.821,-.594,.276,paint('lapis' if i%2 else 'sea')),(.868,1.127,-.671,.389,paint('ivory')),
                 (1.146,1.243,-.459,.437,m('gold')),(1.277,1.347,-.322,.229,amber)]):
                pts=[archpoint(side,t,r) for t,r in [(t0,r0),(t0,r1),(t1,r1),(t1,r0)]]
                prism('Chamfered voussoir',(0,y,0),[(x-cx,z-cz) for x,z in pts],dep,material,seg,.013,seg=2)
            if i%3:
                stud('Rosette',(0,-.783,0),.119,.083,m('edge') if i%2 else amber,seg,(90,0,0),16)
            else:star('Lodestar',(0,-.807,0),.212,m('edge'),seg,4,.349,.072,(0,i/17*90*side,0))
        for i in [1,3,5,8,11,14]:
            x,z=archpoint(side,i/17,1.283)
            o=root('Treetop',(x,.016,z),g,(0,side*(90-i*5.294)*.326,0))
            wake(o,211+round(i*.461),(-side*.197,.213,-.927),13,(0,7*side,0))
            length=1.73 if i in (3,8,14) else .885
            lathe('Finial',(0,0,0),[(.286,-.115),(.309,.051),(.186,length*.31),(.147,length*.435),(.038,length)],m('gold'),o,8,smooth_faces=False)
            orb('Grain',(0,0,length),.079,amber,o,n=12)
    boss=root('Crown | at the apex',(0,-.188,12.421),g)
    wake(boss,215,(0,.044,-1.313),11)
    for r,y,col in [(1.084,-.368,'gold'),(.967,-.413,'black'),(.834,-.53,'sea')]:
        prism('Keystone',(0,y,0),[(0,r*1.31),(r*.701,0),(0,-r*.997),(-r*.701,0)],.46,paint(col),boss,.039)
    star('The sentinel',(0,-.844,0),.682,m('edge'),boss,8,.399,.101)
    gem(boss,(0,-.919,0),.294)
    for s in (-1,1):
        line('Gilt guard',(s*.22,-.61,.732),(s*.883,-.447,1.467),.044,m('gold'),boss)
        orb('Lamp',(s*.88,-.447,1.464),.084,amber,boss,n=14)
    return pulse,amber

def shatter(g,pulse,amber):
    group('22 | Individually cut dark glass and gold seams')
    global RNG
    rng=random.Random(13567)
    # Contiguous polar mesh, cut by an irregular fan from the exact sole / lock contact.
    origin=V((0,0,IMPACT))
    perimeter=[]
    for x in [-4.697,-3.441,-2.171,-.907,.116,1.479,2.831,3.833]:
        perimeter.append((x,.036))
    for side in [1,-1]:
        row=[(side*R0,.036),(side*R0,1.376),(side*R0,2.979),(side*R0,4.199),(side*R0,5.571)]
        row.extend(archpoint(side,i/9) for i in range(10))
        if side<0:row=row[-2:0:-1]
        perimeter.extend(row)
    perimeter=[V((x,0,z)) for x,z in perimeter]
    n=len(perimeter)
    # Ring level 0 is the contact. All neighbouring pieces share the very same cut edges.
    layers=[[origin.copy() for v in perimeter]]
    for j,u in enumerate([.161,.351,.564,.782,1.]):
        layer=[]
        for k,target in enumerate(perimeter):
            if u==1:layer.append(target.copy());continue
            d=target-origin;unit=V((-d.z,0,d.x)).normalized()
            gap=min((target-perimeter[k-1]).length,(target-perimeter[(k+1)%n]).length)
            layer.append(origin+(u+rng.uniform(-.073,.075))*d+unit*gap*u*rng.uniform(-.35,.35))
        layers.append(layer)
    light=flashmat('Shining from the other side','FFF5CE',[(410,2.39),(414,4.38),(427,5.87),(438,8.36),(449,5.94),(463,3.11)])
    for k in range(n):
        nextk=(k+1)%n
        for j in range(5):
            pts=[layers[j][k],layers[j+1][k],layers[j+1][nextk]]
            if j:pts.append(layers[j][nextk])
            center=sum(pts,V((0,0,0)))/len(pts)
            offset=center-origin;direction=offset.normalized()
            base=root('Glass leaf %02d • %02d'%(k,j),tuple(center),g)
            surface=rng.choice(['black','ink','tile','tile','tile','black','bluestone'])
            prism('Kiln-fired lapis',(0,.0,0),[((v.x-center.x)*.998,(v.z-center.z)*.998) for v in pts],.216,paint(surface),base,.009,seg=2)
            dd=min(1.,offset.length/8)
            when=198+round(5.32*dd)+rng.randint(1,7)
            wake(base,when,(float(direction.x*.308),.683,float(direction.z*.633-.41)),11,(rng.uniform(-12,12),rng.uniform(-9,9),rng.uniform(-11,11)))
            # First a narrow propagating slit. Then the independently rotating glass.
            start=409+round(j*2.57+max(0,dd*4.63))+rng.randint(0,3)+(k*3%5)
            detach=433+rng.randint(-2,3)+round(5.842*dd)
            segments=[(pts[0],pts[1])] if k%4 else [(pts[0],pts[1]),(pts[1],pts[2])]
            if (k+j)%3==2:segments.append((pts[1],pts[2]))
            for idx,(v1,v2) in enumerate(segments):
                aa,bb=v1-center,v2-center;aa.y=bb.y=-.118
                if (bb-aa).length<.01:continue
                # A slight dogleg in the fracture lets the fan read as broken glass.
                mid=(aa+bb)*.5
                if (bb-aa).length>.367:
                    side=V((bb.z-aa.z,0,-(bb.x-aa.x))).normalized()
                    mid+=side*rng.uniform(-.047,.061)
                for n0,(p1,p2) in enumerate([(aa,mid),(mid,bb)]):
                    line0=line('Incandescent edge',p1,p2,.021 if k%3 else .026,light,base,7)
                    w=start+idx+n0
                    for f0,d,h in [(w-1,.00001,.00001),(w,.12,.11),(w+2,.59,1),(w+6,1,1),(430+(k%5),1.534,1),(detach+4,2.041,1),(detach+13,.00001,1)]:
                        f0=max(w+7,f0) if f0==430+k%5 else f0
                        at(line0,f0,p1+(p2-p1)*h*.5,size=(d,d,h))
            if j>=2 and k%4==2:
                stud('Inlay',(0,-.118,0),.055,.039,m('gold'),base,(90,0,0),12)
            # Force a side clear if an upper/lower fragment would otherwise cross the lens.
            dx=(1 if direction.x>=0 else -1)*(3.17+abs(direction.x)*3.83+rng.uniform(-1.,1.31))
            dz=2.38+direction.z*3.337+rng.uniform(-2.881,3.24)
            dy=rng.uniform(-3.49,7.951)
            if abs(center.x)<1.74:dy=max(dy,2.99)
            burst(base,detach,dx,dz,dy,tuple(rng.uniform(-165,165) for _ in range(3)))
    group('23 | Rose window and the inscription in relief')
    # Relief in the centre is made of twelve pieces. Their individual joints separate.
    for k in range(12):
        ang=(k+.5)*pi/6
        r=1.194
        x,z=r*sin(ang),CROWN+r*cos(ang)
        p=root('Petal of the day',(x,-.178,z),g)
        wake(p,207+k%4,(.147*sin(ang),-.31,.147*cos(ang)),10,(0,16,-3))
        leaf=root('Wing of the rose',(0,0,0),p,(0,degrees(ang),0))
        pts=[(0,-.84),(.283,-.222),(.308,.271),(.0,.781),(-.308,.271),(-.282,-.222)]
        prism('Shadow of the rose',(0,-.036,.01),pts,.089,m('sun'),leaf,.026)
        prism('Stained enamel',(0,-.089,.055),[(x*.81,z*.867) for x,z in pts],.038,paint('lapis' if k%2==0 else 'sea'),leaf,.012)
        prism('A thread of dawn',(0,-.115,.081),[(0,-.488),(.074,.149),(0,.45),(-.074,.149)],.041,amber if k%3 else pulse,leaf,.013)
        stud('Opal',(0,-.137,-.15),.086,.065,m('edge'),leaf,(90,0,0),18)
        for r1,thick,y,mat0 in [(1.924,.042,-.031,m('gold')),(2.038,.054,-.021,amber),(2.228,.097,.024,m('gold'))]:
            def point(t):
                phi=(k+t)*pi/6
                return (r1*sin(phi)-x,y,r1*cos(phi)+CROWN-z)
            for j in range(3):line('Rosette band',point(j/3),point((j+1)/3),thick,mat0,p,10)
        burst(p,436+k%3,(1 if x>0 else -1)*(4.6+1.9*abs(x)),4.93*cos(ang)+3.8,3.17+sin(ang)*2.736,(-83+73*sin(ang),163*cos(ang),110.))
    center=root('The pupil of the gate',(0,-.275,CROWN),g)
    wake(center,201,(0,-.542,.469),11,(0,-52,0))
    for j,(r,h,col) in enumerate([(1.013,.26,'gold'),(.898,.231,'royal'),(.756,.23,'edge'),(.648,.232,'ink')]):
        cyl('Oculus',(0,-.074*j,0),r,h,m(col),center,(90,0,0),n=48,b=.022)
    gem(center,(0,-.382,0),.522)
    for i in range(8):
        a=i*TAU/8;orb('Light nail',(.842*sin(a),-.222,.842*cos(a)),.046,amber,center,n=12)
    burst(center,434,5.612,6.117,2.453,(113,204,28))
    # Engraving held on two wrought brackets above the rose window, cut to a shallow arch.
    text='VIVA LA VIDA'
    dxs=[.644 if c!=' ' else .407 for c in text]
    half=sum(dxs)*.5;x=-half
    for j,(c,adv) in enumerate(zip(text,dxs)):
        x+=adv*.5
        if c!=' ':
            level=9.204-.0587*x*x
            pl=root('Anthem | '+c,(x,-.275,level),g)
            wake(pl,213+j%7,(.206*(1 if x>0 else -1),.568,-.417),10,(0,16,0))
            local=root('Aligned serif',parent=pl,rot=(0,degrees(math.atan(.1174*x)),0))
            letter(c,(0,.039,.0),.996,m('gold'),local,1.05,'GARABD.TTF',.092,.012)
            letter(c,(0,-.046,.0),.965,mat('Ivory | anthem','FFF0C4',.21,.214,.474),local,1.05,'GARABD.TTF',.043,.008)
            burst(pl,439+(j%4),(1 if x>.0 else -1)*(5.8-abs(x)*.42),3.4+RNG.random()*6,RNG.uniform(.631,4.17),(137,RNG.uniform(-181,181),-87))
        x+=adv*.5
    # Each gold pin is a separate mesh, including those in the upper dark spandrels.
    for side in (-1,1):
        p=root('Wild vine',(side*3.765,-.212,4.867),g)
        wake(p,208+side,(side*.631,.548,-.617),12)
        for k in range(5):
            v=(k-2)*1.366
            line('Gilt inlay',(.361*side,0,v),((-.37 if k%2 else -.525)*side,0,v+.671),.037,m('gold'),p)
            line('Gilt inlay',((-.37 if k%2 else -.525)*side,0,v+.671),(.361*side,0,v+1.347),.037,m('gold'),p)
            star('Star on the vine',(-.371*side,-.05,v+.671),.14,m('edge'),p,4,.472,.088)
        burst(p,439,side*6.211,3.0,-.634,(34,41*side,-59))
    for j in range(17):
        ag=pi*j/16
        sub=root('The upper vault',(3.998*cos(ag),-.174,6.766+4.121*sin(ag)),g)
        wake(sub,219+j%5,(.0,.161,-.622),10)
        star('Quiet point',(0,0,0),.123 if j%2 else .207,amber if j%2 else m('edge'),sub,4,.327,.064)
        burst(sub,440+j%4,(1 if cos(ag)>.0 else -1)*4.38,6.,1.,(-65,21,42))
def latch(g,amber):
    group('24 | COLDPLAY • the gold latch')
    for side in (-1,1):
        p=root('Lock | left' if side==-1 else 'Lock | right',(side*1.953,-.359,IMPACT),g)
        wake(p,214,(side*1.688,.227,.117),12,(2,5*side,7*side))
        for w,h,y,dep,ma in [(3.911,1.51,.012,.278,paint('gold')),(3.863,1.37,-.116,.107,m('edge')),(3.811,1.283,-.165,.112,paint('ink'))]:
            box('The bolt',(0,y,0),(w,dep,h),ma,.067,p,seg=4)
        for q in [-1,1]:
            box('Bolt | bright edge',(0,-.228,q*.533),(3.811,.025,.024),m('gold'),.007,p)
            stud('Bolt | rivet',(side*1.775,-.251,q*.409),.062,.046,m('edge'),p,(90,0,0),20)
        sub='COLD' if side==-1 else 'PLAY'
        for j,c in enumerate(sub):
            xx=(j-1.5)*.862-side*.137
            letter(c,(xx,-.257,.008),1.001,m('gold'),p,1.05,'arialbd.ttf',.074,.014)
            letter(c,(xx,-.307,.008),.981,mat('Lock face | chased ivory','FFE7AC',.32,.223,.57),p,1.05,'arialbd.ttf',.044,.008)
        holder=root('End shoe',(side*2.091,-.001,.002),p)
        cyl('Hinge',(0,0,0),.242,1.693,m('gold'),holder,n=16,b=.022)
        for z in (-.618,0,.618):cyl('Pin ring',(0,0,z),.273,.129,m('edge'),holder,n=16,b=.021)
        for z in (-.911,.911):orb('Finial',(0,0,z),.132,m('edge'),holder,n=12)
        for t,y,d in [(390,-.359,0),(409,-.359,0),(410,-.297,.006),(412,-.215,.058),(415,-.291,.121),(420,-.312,.133),(426,-.294,.257),(431,-.362,.438)]:
            at(p,t,(side*(1.953+d),y,IMPACT-.081*d),(0,side*.91*d,side*2.19*d))
        burst(p,432,side*6.91,-1.134,-2.27,(131*side,69*side,38*side))
    strip=root('Vitreous seal over the gap',(0,-.594,IMPACT),g)
    wake(strip,215,(0,-.17,0),12)
    box('Inlaid enamel • free of lettering',(0,0,0),(.174,.043,1.221),paint('ink'),.014,strip)
    for z in (-.529,.529):box('Thread of gilt',(0,-.027,z),(.191,.019,.022),m('gold'),.004,strip)
    for f,sz in [(407,1),(410,1),(412,.00001)]:at(strip,f,size=sz)
    # The first fracture is exactly where left boot and latch meet.
    for j in range(3):
        p=root('Scar',(0,-.419,.612+j*.318),g)
        wake(p,221+j,(0,0,-.325),8)
        star('Compass',(0,0,0),.177 if j==1 else .088,amber,p,4,.36,.066)
        burst(p,433,3.177 if j%2 else -3.977,2.73,3.117,(120,64,121))
def kick_dust(s,key):
    if key not in ['through','gallop']:return
    from gate_fx import sparkle,throw
    rng=random.Random(6853)
    group('31 | In the cracks')
    for first,cnt,width,lo,hi,delay in [(410,83,.378,2,8,4),(428,51,1.481,2,7,8),(435,176,3.187,4,14,10)]:
        for j in range(cnt):
            phi=rng.uniform(0,TAU);r=width*rng.random()**.43;origin=V((16.528+rng.uniform(-.66,.1),.75+r*cos(phi),2.791+r*sin(phi)))
            f=first+rng.randint(0,delay)
            sp=rng.uniform(lo,hi);v=V((rng.uniform(-.81,.13)*sp,sp*cos(phi),sp*sin(phi)+rng.uniform(1.3,4.4)))
            q=sparkle('Prisms',origin,rng.uniform(.008,.043),rng.choice([m('edge'),m('star'),m('sky'),m('sun')]),j)
            throw(q,f,origin,rng.randint(9,43),v,9.81,rng.uniform(-1.,1.))
def door(s,key):
    global RNG
    RNG=random.Random(2732)
    g=root('The arch • hinge line',(PORTAL_X,PORTAL_Y,0),None,(0,0,-90))
    pulse,amber=wall(g)
    shatter(g,pulse,amber);latch(g,amber);kick_dust(s,key)
    return g

def keystone(s):
    group('90 | A floating key and a living arch')
    camkeys('II | Along the path of light',[
      (189,((-6.018,-7.937,3.13),(5.297,.216,3.883),32.707,.638,15.888,2.816)),
      (195,((-7.383,-6.859,3.224),(6.847,.259,4.222),31.565,.453,18.78,3.296)),
      (205,((-9.187,-5.813,3.286),(8.569,.474,4.869),32.453,.371,22.153,4.822)),
      (213,((-9.892,-5.384,3.133),(8.592,.512,5.187),33.917,.288,23.761,5.626)),
      (227,((-10.147,-4.862,2.966),(8.228,.462,5.197),35.413,.121,24.731,5.962)),
      (245,((-9.624,-4.484,2.869),(8.427,.488,5.204),35.487,-.091,24.712,6.227)),
      (258,((-8.973,-4.244,2.847),(8.871,.478,5.27),34.839,-.183,24.136,5.912))])
    camkeys('IIb | His invitation',[
      (259,((-3.508,-10.311,3.126),(-.723,.441,3.426),39.196,-.416,10.162,1.734)),
      (270,((-3.024,-10.004,3.22),(-.841,.467,3.505),39.518,-.203,9.757,1.967)),
      (284,((-2.388,-9.789,3.267),(-.891,.484,3.53),39.863,.164,9.335,1.872)),
      (301,((-1.865,-9.693,3.231),(-.86,.472,3.557),40.921,.206,9.165,1.777)),
      (310,((-1.285,-9.583,3.16),(-.788,.481,3.492),40.313,.141,9.132,1.979)),
      (315,((-.649,-9.527,2.936),(-.582,.507,3.372),38.886,.461,9.605,2.729)),
      (321,((.994,-9.553,2.368),(-.223,.511,3.113),35.821,.976,9.721,3.256))])
def gallop(s):
    group('90 | A wing at his heels')
    camkeys('III | Step, spring and fly',[
       (322,((1.336,-9.601,2.251),(-.149,.523,3.067),35.426,1.037,9.79,3.257)),
       (328,((3.412,-9.478,1.541),(.33,.612,2.798),34.86,1.416,10.333,2.721)),
       (338,((6.31,-9.051,.887),(1.438,.786,2.652),34.55,1.52,10.931,2.374)),
       (350,((8.317,-8.593,1.062),(3.547,.942,2.618),33.823,1.075,10.421,2.431)),
       (361,((8.675,-8.79,1.46),(6.04,.971,2.728),31.674,.338,9.947,2.969)),
       (374,((8.778,-9.384,1.718),(9.181,1.092,2.749),31.954,-.627,9.881,2.718)),
       (382,((8.786,-9.137,1.972),(11.494,1.058,2.992),33.463,-1.405,10.377,2.615)),
       (391,((8.977,-8.376,2.037),(13.848,.943,2.889),34.532,-1.816,10.128,2.571)),
       (399,((9.463,-6.989,1.78),(15.382,.825,2.967),34.996,-2.368,9.18,3.233)),
       (406,((10.217,-5.759,1.62),(16.146,.63,3.012),35.221,-2.491,8.73,3.122)),
       (409,((10.619,-5.274,1.794),(16.261,.639,3.013),35.967,-2.495,8.151,3.172)),
       (411,((10.798,-5.054,1.913),(16.434,.567,3.125),36.257,-3.37,7.969,3.121)),
       (413,((10.864,-5.044,1.836),(16.339,.649,2.987),36.009,-1.706,7.94,3.029)),
       (417,((10.796,-5.037,1.941),(16.239,.616,2.941),34.987,-1.957,7.653,3.045)),
       (424,((10.276,-4.947,2.042),(16.0,.571,2.956),32.722,-1.223,8.34,3.112)),
       (431,((9.773,-4.043,2.144),(15.681,.498,3.22),30.317,-.721,8.216,2.846)),
       (437,((9.553,-2.917,2.576),(15.554,.443,3.527),29.353,.37,7.97,2.512)),
       (445,((10.615,-1.324,3.172),(15.755,.462,3.931),28.627,.761,6.304,1.986)),
       (451,((11.961,-.407,3.547),(16.775,.513,3.852),26.071,.223,5.227,1.594)),
       (454,((12.778,-.102,3.656),(16.831,.585,3.707),23.312,-.531,4.162,1.588))])
def build(s,key,q):
    g=door(s,key)
    if key=='keystone':keystone(s)
    elif key=='gallop':
        gallop(s)
        last_fragments()
    elif key=='through':plunge(s,g)
    return g

def gauntlet(cam,side):
    # Negative local Z looks straight down the axis of the camera. The wrist and shoulder
    # are separate pivots. The two arms lead at different times when leaving the ground.
    from cast import claw
    p=root('Gauntlet | left' if side<0 else 'Gauntlet | right',(0,0,0),cam)
    grip=root('Hinge | palm',(0,.139,.748),p)
    fingers=claw(grip,side,m('face'))
    cyl('Peg | riveted',(0,-.12,-.546),.141,.239,m('face'),grip,(-14,0,0),36,.023)
    cyl('Ring | leather',(0,-.105,-.482),.183,.107,m('leather'),grip,(-14,0,0),36,.013)
    lathe('Steel gauntlet',(0,-.07,-.289),[(.245,-.232),(.339,-.19),(.344,.166),(.292,.233)],m('steel'),grip,40,(-14,0,0))
    for z in (-.101,-.432):
        cyl('Bracer | chased band',(0,z*.246,z),.348,.067,m('edge'),grip,(-14,0,0),40,.013)
    for j in range(9):
        a=j*TAU/9
        r=.343
        line('Enamel piping',(r*sin(a),r*cos(a)-.025,-.124),(r*sin(a),r*cos(a)-.098,-.416),.012,m('deep'),grip,10)
        orb('Pin',(r*sin(a),r*cos(a)-.061,-.264),.024,m('gold'),grip,n=10)
    cyl('Shadow | joint',(0,-.019,-.028),.285,.16,m('night'),grip,(-14,0,0),32,.018)
    cyl('White undercoat',(0,.051,.318),.324,.691,m('glaze'),grip,(-13,0,0),44,.043)
    cyl('Blue binding',(0,.033,.136),.336,.123,m('royal'),grip,(-13,0,0),40,.013)
    for z in (.068,.207):cyl('Piping',(0,z*.238,z),.342,.024,m('gold'),grip,(-13,0,0),40,.007)
    orb('Elbow',(0,.122,.628),.349,m('deep'),grip,n=32)
    # The position of the open hand is animated independently from the twist of the forearm.
    poses=[
       (451,(1.16,-.97,1.19,31.,18.,13.,16.)),
       (456,(1.104,-.842,1.336,33.,21.,11.,23.)),
       (461,(1.001,-.653,1.546,34.,24.,17.,22.)),
       (466,(1.066,-.931,1.442,32.,25.,10.,33.)),
       (470,(.985,-.797,1.637,35.,23.,12.,39.)),
       (475,(.878,-.459,1.773,36.,26.,16.,42.)),
       (481,(.796,-.268,1.864,37.,23.,19.,47.)),
       (486,(.851,-.293,1.898,33.,29.,16.,37.)),
       (494,(.924,-.348,1.83,31.,31.,18.,29.)),
       (501,(1.016,-.381,1.867,26.,24.,16.,33.)),
       (507,(1.077,-.465,1.892,27.,25.,16.,41.)),
       (512,(1.233,-.629,1.671,27.,27.,21.,44.)),
       (517,(1.387,-.819,1.419,31.,31.,17.,28.)),
       (524,(1.522,-1.315,1.164,35.,31.,17.,20.))]
    for f in range(453,530):
        x,y,z,rx,ry,rz,turn=interp(f-(2.06 if side>0 else -.75),poses)
        w=sin((f-453)*.209+side*1.171)
        shift=(.149*exp(-((f-457)/4.17)**2)-.113*exp(-((f-475)/5.32)**2)+.138*exp(-((f-493)/6.836)**2))
        at(p,f,(side*(x+.029*w),y-side*shift+.022*w,-z+.03*w+.312*side*shift),
           (rx+2.393*w,side*ry,side*rz+3.241*w))
        at(fingers,f,rot=(.36*w,turn*side+7.81*w,4.116*side*w))
    return p
def last_fragments():
    # Fragments left in the air by the advancing split in the door.
    # The centre is kept clear. Different depths produce true parallax across the near lens.
    group('33 | A shower of broken enamel')
    rng=random.Random(1161)
    ice=flashmat('Refracted sunlight','99F4FF',[(431,.022),(439,.412),(448,3.1),(473,2.37),(488,.572)])
    metal=flashmat('A trail of copper sparks','FFCB74',[(430,.013),(440,.334),(452,3.72),(472,4.614),(491,2.29)])
    for j in range(235):
        phi=rng.uniform(0,TAU);d=rng.uniform(0.,1.06)
        x=17.27+9.24*d
        r=(1.424+2.57*d)*rng.uniform(.815,1.581)
        y=.75+r*cos(phi);z=3.711+r*sin(phi)*.81
        a=V((x,y,z))
        u=rng.uniform(.025,.139)*(1+.51*d)
        if j%9==0:
            o=prism('The reverse of the arch',a,[(-1.37*u,-.848*u),(.919*u,-1.3*u),(1.483*u,1.203*u),(-.787*u,.719*u)],u*1.376,paint('lapis' if j%2 else 'tile'),b=.011)
            box('Light caught in the cut',(0,-.751*u,.643*u),(2.08*u,.208*u,.231*u),m('gold'),.007,o,(0,-18,0))
        elif j%7==3:
            o=stud('Stray rivet',a,.63*u,.744*u,paint('gold'),n=16)
        elif j%11==5:
            o=star('The last compass point',a,.762*u,metal,None,4,.27,.126*u)
        else:
            o=orb('Hot splinter',a,.016+rng.random()**2*.016,ice if j%3==0 else metal,n=9)
        v=V((rng.uniform(.006,.029),.0134*cos(phi),.017*sin(phi)+.0091))
        w=V((rng.uniform(-6.,9.),rng.uniform(-14.,7.),rng.uniform(-7.,9.)))
        start=rng.randint(437,446)+round(d*5.)
        for f0 in (start-1,start+5,455,464,473,481,490,503):
            elapsed=f0-455;sc=ease(f0,start-1,start+9)*(1-ease(f0,479,499))
            at(o,f0,a+v*elapsed-V((0,0,max(elapsed,0)**2*.000351)),tuple(w*elapsed+V((17,61,17))),max(sc,.00001))
def plunge(s,g):
    from gate_route import dive
    group('90 | His eyes • the leap')
    spring=[
       (453,(14.354,.987,3.487,1.97,-.66)),(456,(14.588,.963,3.351,1.19,-1.64)),
       (460,(14.761,.918,3.087,.07,-4.28)),(464,(15.009,.864,2.873,-1.39,-5.93)),
       (467,(15.432,.819,3.182,-1.144,-2.96)),(471,(16.489,.719,3.731,-.313,1.61)),
       (475,(18.214,.639,4.092,.147,1.317)),(480,(21.324,.691,4.368,.513,.48)),
       (485,(25.497,.727,4.497,1.105,-1.91)),(493,(34.739,.814,4.426,1.12,-3.54)),
       (506,(51.213,1.267,4.21,1.022,-4.711)),(529,(79.33,1.771,2.825,.0,-8.317))]
    poses=[]
    for f in range(453,530):
        x,y,z,az,el=interp(f,spring)
        v=V((x,y,z));d=V((cos(R(az))*cos(R(el)),sin(R(az))*cos(R(el)),sin(R(el))))
        _,_,_,mm,roll,_,_=dive(f)
        poses.append((f,v,v+d*8.,mm,roll,2.579+3.112*(1-ease(f,457,479)),5.13+2.46*ease(f,453,480)))
    c=st.cam('IV | Beyond the threshold',poses);c.data.clip_start=.026
    group('32 | The hands of the visitor')
    for side in (-1,1):gauntlet(c,side)
    bright=lamp('Sun catching the left sleeve',(-1.459,1.217,-2.69),'FFF0D1',[(453,3),(467,14),(476,52),(489,68),(512,39)],.664,c)
    blue=lamp('Riverlight in the shadow',(1.371,.217,-2.579),'C0ECFF',[(453,5),(474,27),(490,39),(512,29)],.852,c)
    # One piece of the floor remains in sight during the crouch.
    for x in (14.644,15.649,16.655):
        for y in range(-4,6):
            box('Last step',(x,y,-.101),(1.,.999,.222),paint('tile'),.021)
    box('The threshold',(17.122,.75,.029),(.154,9.696,.112),paint('gold'),.015)
    last_fragments()
    return c

