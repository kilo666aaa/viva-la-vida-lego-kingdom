"""The city inside a clock. One camera from the flower to the hand-off.
Coordinates in local brass-stage units, ground at z=0. No projected set or matte painting.
Built through clockworks.make('town') after the materials and the Cycles stage are ready.
"""
from clockworks import *
import cast
from acting import interp,perform
from math import atan2, sqrt
BY=-1.68
DY=-4.868
W=6.0
randomizer=random.Random(25793)
def finish():
    global canal,water,water2,ocean,ladder,snow,quartz,willow,petrol,cedar,pine,claret,umber,amber,halo,patina,emerald
    for k,v in vars(st).items():
        if isinstance(v,bpy.types.Material):setattr(cast,k,v)
    canal=mat('The first canal | azure depth','006578',.39,.223)
    water=mat('The first canal | jade surface','0B8192',.38,.198)
    water2=mat('The first canal | silver ripples','4BC8C9',.39,.221,.15)
    ocean=mat('Deep water at night','075065',.38,.214)
    ladder=mat('Dock timber | oak','9B4926',.09,.345)
    snow=mat('Summit :: pearl','D5F3FD',.08,.289,.13)
    quartz=mat('Rock :: moonstone','406A89',.22,.336)
    willow=mat('Green cliff','236459',.12,.315)
    petrol=mat('Larch | needles','033D44',.08,.339)
    cedar=mat('Fir | needles','0B715C',.08,.321)
    pine=mat('Juniper | needles','27935B',.07,.329)
    emerald=mat('New leaves','55A858',.13,.293)
    claret=mat('Opera house | roof tiles','8B1128',.14,.28)
    umber=mat('Cedar | dark oak','542729',.17,.355)
    amber=mat('A lit hearth','FF932E',.055,.289,3.18)
    halo=mat('Star light','FFF0B9',.08,.28,6.72)
    patina=mat('Verdigris','32857B',.37,.329)
def mark(name,p):p.name=name;return p
def tint(n,a,b):return b if n%2 else a
def stage():
    group('A1   •   The workbench')
    p=root('The music box • fixed backplate')
    box('Underlay',(0,0,-1.73),(260,220,.39),obsidian,.04,p)
    blue_hour(p)
    # A machine is glimpsed between a central cylinder and the outer rails.
    cyl('Mahogany plinth',(0,0,-.933),6.47,1.15,midnight,p,n=184,b=.11)
    cyl('Terraced edge',(0,0,-1.203),6.648,.262,brass,p,n=176,b=.036)
    for x,y,r,m,v in [(-7.46,-1.0,1.11,brass,-221),(7.78,-1.26,1.36,brass,181),(-7.82,2.55,1.69,steel,148),(8.64,3.35,2.2,steel,-125),(-6.46,-4.55,1.196,steel,222),(6.05,-5.07,1.03,steel,-238),(-4.3,-6.44,1.217,bronze,-226),(3.41,-7.283,1.431,bronze,196),(-9.94,-2.,1.582,ink,122),(10.379,-2.47,1.489,ink,-149)]:
        cyl('Axle',(x,y,-1.169),r*.153,.62,steel,p,n=16)
        cog((x,y,-.858),r,round(r*23),m,v,p,False,.718)
    for k,(r,w,h,z,m) in enumerate([(9.9,.79,.28,-1.07,midnight),(9.691,.052,.149,-.874,gilt),(9.13,.017,.061,-.869,pin),(8.99,.019,.068,-.912,brass),(11.01,1.202,.404,-1.119,indigo),(11.06,.061,.081,-.883,honey),(11.38,.035,.04,-.917,brass),(12.969,.021,.082,-1.069,ink),(16.757,.036,.081,-.849,brass)]):
        ring('Engraved outer dial',(0,0,z),r,w,h,m,p,n=192,bv=.016)
    for i in range(84):
        a=TAU*i/84
        box('Minute',(10.34*sin(a),-10.34*cos(a),-.924),(.095 if i%7==0 else .041,.78 if i%7==0 else .49,.073),honey if i%7==0 else brass,.013,p,(0,0,360*i/84))
        stud('Outer screw',(9.419*sin(a),-9.419*cos(a),-.864),.067 if i%3 else .125,.083,bronze if i%3 else gilt,p)
    group('A2   •   The twelve hours')
    # The reflective water is one continuous surface. The tower, boat and bridge cast real reflections.
    cyl('Bed of the sea',(0,0,-.257),6.279,.415,ink,p,n=192,b=.056)
    cyl('The lake',(0,0,-.052),5.938,.109,canal,p,n=224,b=.024)
    ring('Azimuth',(0,0,-.089),6.27,.411,.292,midnight,p,n=192,bv=.029)
    ring('Retaining clip',(0,0,.028),5.946,.069,.117,gilt,p,n=188)
    for z,rr,wd,h,m in [(-.84,6.51,.174,.19,ink),(-.61,6.52,.213,.212,bronze),(-.514,6.58,.19,.065,gilt),(-.379,6.461,.41,.218,indigo),(-.282,6.479,.214,.04,pin),(-.169,6.368,.277,.19,brass),(-.048,6.351,.17,.068,honey),(.052,6.29,.038,.075,gilt),(.06,6.186,.025,.024,brass),(.062,6.02,.015,.029,bronze)]:
        ring('Chamfered edge',(0,0,z),rr,wd,h,m,p,n=200,bv=.02)
    winding=root('Rotating clock • the twelve houses',parent=p)
    for i in range(120):
        a=i*TAU/120.
        q=root('A minute',(6.445*sin(a),-6.445*cos(a),-.394),winding,(0,0,3*i))
        box('Minute engraving',(0.,-.013,.003),(.033 if i%5 else .071,.043,.067 if i%5 else .149),brass if i%5 else gilt,.009,q)
        if i%5==0:
            cyl('Enamel rivet',(0,-.024,.005),.057,.024,glass,q,(90,0,0),16)
        box('Pin holes',(6.107*sin(a),-6.107*cos(a),.059),(.023 if i%5 else .039,.092 if i%5 else .139,.029),brass if i%5 else pin,.005,p,(0,0,i*3))
    for f in range(1,325,3):at(winding,f,rot=(0,0,-18.9*(f-1)/323))
    return p
def flick(o,f,axis,size,h,turn=0,n=16):
    """Seat a rigid cluster. The last two keys are an almost invisible spring in the clutch."""
    x,y,z=o.location
    r=math.degrees(o.rotation_euler.z)
    for k in range(n+7):
        left=1.-ease(k,0,n)
        spring=(sin((k-n)*.87)*exp(-.465*(k-n))*.051 if k>n else 0.)*min(abs(h),1.16)
        shift=math.sin(left*pi)*size*.141
        at(o,k+f,(x+axis[0]*size*left,y+axis[1]*size*left,z+h*left+shift+spring),(0,0,r+turn*left))
    return o
def setpiece(name,start,loc,rot,p,height,twist=9,drift=0,n=15):
    # Installed from below through the table, keeping the air above the town free of flying blocks.
    p0=root(name,loc,p,(0,0,rot))
    return flick(p0,start,(-.41 if loc[0]>=0 else .41,-.25),drift,-height,twist,n)
def block(name,loc,dimensions,m,p=None):
    return box(name,loc,dimensions,m,.009,p,seg=3)
def bead(pos,r,h,m,p,n=16):return stud('Knob',pos,r,h,m,p,None,n)
def arch(p,where,r,thick,depth,m,coarse=18,each=0):
    if each:
        for i in range(coarse):
            a=pi*(i+.012)/coarse;b=pi*(i+.988)/coarse
            pts=[(l*cos(k),l*sin(k)) for k,l in ((a,r),(a,r+thick),(b,r+thick),(b,r))]
            prism('Carved voussoir %02d'%(i+1),where,pts,depth,m if i%2 else each,p,.005)
    else:
        pts=[(r*cos(pi*i/coarse),r*sin(pi*i/coarse)) for i in range(coarse+1)]
        pts+=[((r+thick)*cos(pi*i/coarse),(r+thick)*sin(pi*i/coarse)) for i in range(coarse,-1,-1)]
        prism('Round arch',where,pts,depth,m,p,min(.007,thick*.19))
def bridge():
    group('B1   •   A city for everyone')
    p=root('The bridge • start on the ruby',(0,BY,0))
    # Voussoirs built to an elliptical arch. The arch has a real opening.
    shape=[(-1.396,-.061),(-1.396,.627),(1.396,.627),(1.396,-.061),(1.012,-.061),(1.012,.022)]
    shape.extend((1.012*cos(k*pi/36.),.474*sin(k*pi/36.)+.022) for k in range(1,37))
    shape+=[(-1.012,-.061)]
    prism('Tyrian arch',(0,0,0),shape,.588,pale,p,.015)
    for s in (-1,1):
        box('Pier',(1.197*s,.0,.268),(.551,.84,.593),quartz,.017,p)
        box('Fillet',(1.212*s,0,.436),(.604,.856,.083),gilt,.011,p)
        box('Bollard footing',(1.18*s,0,.115),(.673,.952,.236),ink,.022,p)
        for n in range(3):
            box('Dressed course',(1.233*s,-.427,.202+.1125*n),(.492,.064,.105),pale if n%2 else mist,.008,p)
        for k in range(2):
            xx=s*(.97+.42*k)
            bead((xx,-.336,.763),.074,.197,ink,p)
            bead((xx,-.336,.863),.088,.041,brass,p)
            bead((xx,-.336,.912),.052,.078,pin,p)
    for i in range(21):
        a=pi*(i+.021)/21;b=pi*(i+.979)/21
        pts=[((1.012+.129*j)*cos(t),.022+(.474+.086*j)*sin(t)) for t,j in ((a,0),(a,1),(b,1),(b,0))]
        prism('One stone of the bridge',(0,-.294,0),pts,.091,st.sky if i%3==1 else pale,p,.007)
    box('Deep reveal',(0,-.306,.59),(2.83,.08,.057),ink,.006,p)
    box('Sun line',(0,-.353,.571),(2.77,.029,.018),gilt,.004,p)
    for i in range(13):
        x=(i-6)*.215
        box('Floor tile',(x,0,.631),(.211,.692,.061),ivory if i%3==1 else pale,.007,p)
        for ss in (-1,1):
            if abs(x)<.195 and ss<0:continue
            block('Bridge parapet',(x,ss*.299,.701),(.209,.109,.097),water2 if i%2 else jade,p)
            bead((x,ss*.295,.757),.036,.021,water2 if i%2 else jade,p)
            if i%2:stud('Guard stone',(x,ss*.356,.698),.025,.019,gilt,p,(90,0,0),20)
    cast.jewel(p,(0,-.337,.698),.207)
    for s in (-1,1):
        for i in range(3):
            a=root('Vine',(s*(.477+.195*i),-.365,.67),p)
            for j in range(4):
                q=TAU*(j+.5)/4.
                orb('Leaf',(cos(q)*.04,0,sin(q)*.026),.022,cedar if j%2 else pine,a,(1.,.66,1.2),12)
            for j in range(5):
                q=TAU*j/5.
                stud('Petal',(.022*cos(q),-.021,.022*sin(q)),.015,.019,[snow,coral,ivory][i],a,(90,0,0),12)
            stud('Stamen',(0,-.035,0),.014,.013,honey,a,(90,0,0),16)
    for s in (-1,1):
        for x,y in ((.952,.294),(1.4,-.34)):
            beacon(p,(s*x,y,.66),.86)
    return p
def beacon(parent,loc,k=1):
    p=root('Lamplighter',loc,parent);p.scale=(k,)*3
    lathe('Lamp base',(0,0,0),[(.095,0),(.093,.063),(.054,.126),(.043,.147),(.028,.512),(.042,.585),(.094,.62)],ink,p,16)
    for z,r in [(.111,.068),(.468,.04),(.592,.088),(.839,.111)]:
        bead((0,0,z),r,.031,gilt,p)
    lathe('Milk glass',(0,0,.593),[(.062,.02),(.089,.178),(.076,.267)],lamp,p,6,None,False)
    for i in range(4):
        a=i*pi*.5+.7854
        line('Lantern rib',(.07*sin(a),.07*cos(a),.622),(.104*sin(a),.104*cos(a),.827),.012,brass,p,8)
    lathe('Witch cap',(0,0,.846),[(.142,0),(.083,.064),(.03,.149)],rich,p,8,None,False)
    orb('Finial',(0,0,1.016),.035,gilt,p,n=14)
def musicians():
    group('B2   •   Still here together')
    for k in ('child','old'):
        child=k=='child'
        s=1 if child else -1
        a=cast.Actor(k,(-.214*s,BY-.073,.661),26*s,.129 if child else .112,False,True)
        a.face('smile')
        beats=[(1,dict(head=(-s*7.,3*s,24*s),torso=(-1.,2*s,2*s),l=(-7,7,0),r=(-8,-7,0),el=(-14,-14),brow=6)),
               (10 if child else 14,dict(head=(-s*5.,2*s,19*s),brow=8)),
               (20 if child else 24,dict(head=(-8,2*s,-17*s+6),torso=(-3,-3*s,-12*s),brow=3)),
               (36,dict(head=(-12,s*6,-17*s+13),brow=7)),
               (71,dict(head=(-13,-s*3,-14*s+14),torso=(1,s*3,-12*s),brow=4)),
               (103,dict(head=(-5,s*4,7*s),torso=(-2,-s,1*s))),
               (174,dict(head=(-4,-s,10*s))),
               (205,dict(head=(11,s*3,-8*s))),
               (324,dict(head=(6,1,-11*s)))]
        if child:
            for f,k,l in ((24,-11,11),(34,-52,18),(46,-123,37),(54,-123,18),(62,-126,36),(69,-120,19),(76,-117,39),(82,-101,31),(95,-12,7),(100,-16,8)):
                beats.append((f,dict(l=(k,l,4))))
        else:
            for f,k,l in ((17,-15,9),(31,-54,17),(43,-69,12),(76,-63,16),(100,-19,7)):
                beats.append((f,dict(l=(k,l,3))))
        perform(a,sorted(beats,key=lambda q:q[0]),blinks=(15 if child else 8,77 if child else 98,198),phase=3.36*s,stride=3)
    # The flower at the heart of the film, now fixed to the hand rail.
    p=root('Amity',(0.,BY-.032,.664))
    line('Stem',(0,0,0),(.013,0,.245),.013,cedar,p)
    for s in (-1,1):orb('Sprig',(.03*s,0,.078+.023*s),.047,pine,p,(1.,.46,.574),14).rotation_euler.y=-s*.374
    for i in range(6):
        a=i*TAU/6
        orb('A porcelain petal',(.017+.037*cos(a),0,.236+.037*sin(a)),.027,snow,p,(1.,.575,1.),16)
    stud('Ochre heart',(.017,-.016,.234),.024,.025,gilt,p,(90,0,0),20)

def applique(where,r,m,p):
    """Inlaid six-lobed escutcheon, facing south."""
    x,y,z=where
    stud('Decorative bezel',where,r,.039,brass,p,(90,0,0),24)
    stud('Enamel face',(x,y-.021,z),r*.864,.031,m,p,(90,0,0),24)
    star('The royal star',(x,y-.038,z),r*.79,honey,p,6,.469,.017)
    stud('Jewel',(x,y-.054,z),r*.165,.019,st.gem,p,(90,0,0),12)
def flag(p,where,size,m=scarlet,sign=1):
    q=root('Pennant',where,p);q.scale=(size,)*3
    line('Hoist',(0,0,-.04),(0,0,.747),.021,gilt,q,12)
    orb('Top knot',(0,0,.746),.054,honey,q,n=16)
    cays=root('Double V flag',(0.,0.,.64),q)
    pts=[(.011*sign,.023),(.676*sign,.028),(.545*sign,-.109),(.689*sign,-.249),(.014*sign,-.24)]
    prism('Flag',(0,0,0),pts,.039,m,cays,.009)
    star('Flag star',(.212*sign,-.027,-.103),.098,honey,cays,4,.431,.025)
    block('Golden edge',(.064*sign,-.024,-.102),(.026,.024,.261),gilt,cays)
    phase=randomizer.random()*TAU
    for f in range(1,326,5):
        at(cays,f,rot=(2.5*sin(f*.161+phase),4.62*cos(f*.123+phase),12.31*sin(f*.117+phase)+4.2))
    return q
def lantern_window(p,x,y,z,w,h,glaze,m=None,bar=True):
    if m is None:m=umber
    box('Frame',(x,y,z),(w+.032,.053,h+.032),m,.013,p)
    box('Light',(x,y-.013,z-.001),(w,.055,h),glaze,.007,p)
    if bar:
        box('Mullion',(x,y-.041,z),(.018,.022,h+.016),m,.004,p)
        box('Transom',(x,y-.043,z+.03),(w+.021,.02,.015),m,.003,p)
    box('Sill',(x,y-.018,z-.5*h-.019),(w+.051,.079,.035),mist,.007,p)
def lancet(p,x,y,z,w,h,glaze,surround=brass):
    """Round headed lights, each with a projecting sill and a deep reveal."""
    for k in range(2):
        r=w*.5+.023*(1-k);h0=h-w*.5
        points=[(-r,-h0),(r,-h0)]+[(r*cos(i*pi/10.),r*sin(i*pi/10.)) for i in range(11)]
        prism('Lead light',(x,y-.016*k,z+h0),points,.061 if not k else .07,glaze if k else surround,p,.006)
    block('Sill',(x,y-.008,z),(w+.092,.11,.041),surround,p)
    box('Glazing bar',(x,y-.056,z+h*.469),(.016,.013,h*.923),surround,.003,p)
def waking(p,f,h,side,size=.69):
    """An already rigid roof falls into its sockets, then rebounds on the latch."""
    x,y,z=p.location
    r=math.degrees(p.rotation_euler.z)
    for i in range(0,19):
        u=ease(i,0,12)
        dz=h*(1.-u)+(0. if i<=12 else .032*sin((i-12)*.913)*exp(-.583*(i-12)))
        at(p,i+f,(x+side*(1.-u)*.107,y+.05*(1.-u),z+dz),(0,side*6.3*(1.-u),r-9.2*(1.-u)),size*(.0001+.9999*ease(i,0,6)))
    return p
def house(p,pos,t,pattern,sgn,sz=1.,rot=0):
    ink0=[pale,st.teal,coral,patina,st.cream,mist,st.sky,scarlet,pearl][pattern%9]
    roofm=[claret,jade,rich,brass,st.wine,scarlet,cobalt][(pattern*11+1)%7]
    f=t+randomizer.randint(-2,3)
    w,h,d=.694,.736+.144*(pattern%3),.738
    o=setpiece('Guild %02d | walls and clock'%pattern,f,pos,rot,p,1.67,-sgn*7,.099,14)
    o.scale=(sz,)*3
    block('Stucco',(0,0,h/2),(w,d,h),ink0,o)
    for z in (.043,h*.49,h-.046):
        box('Oak lintel',(0,0,z),(w+.049,d+.052,.057),umber,.008,o)
    for i in (-1,1):
        for j in (-1,1):block('Angle brace',(i*w*.473,j*d*.48,h/2),(.073,.077,h),ladder if pattern%3==1 else umber,o)
        lantern_window(o,.152*i,-.375,h*.714,.142,.199 if h>.831 else .145,amber if (pattern+i)%3 else lamp,umber,True)
        q=root('Alley window',(.349*i,.0,h*.707),o,(0,0,90*i))
        for j in (-1,1):lantern_window(q,.173*j,0,0,.135,.151,lamp if (pattern+j+i)%2 else jade,umber,False)
    lancet(o,.103*sgn,-.385,.029,.145,.261,ink,brass)
    lantern_window(o,-.141*sgn,-.371,h*.272,.115,.141,lamp if pattern%3 else amber,umber,False)
    if pattern%3!=0:
        for i in range(-2,3):
            box('Shop awning',(.0+i*.106,-.467,h*.439),(.104,.212,.037),jade if i%2 else pearl,.011,o,(19,0,0))
    roof=root('Guild • the last tile',(0,0,h-.008),o)
    prism('Gable wall',(0,0,0),[(-.341,0),(.341,0),(0,.431)],.708,pale,roof,.009)
    box('King post',(0,-.359,.162),(.034,.038,.331),umber,.006,roof)
    stud('Loft eye',(0,-.395,.151),.062,.04,amber,roof,(90,0,0),16)
    for i in (-1,1):
        for j in range(4):
            box('Ridge tile',(i*(.356-.098*j),.0,.029+.117*j),(.206,.882,.089),roofm if j%2==0 else [roofm,roofm,umber][pattern%3],.016,roof,(0,50.3*i,0))
        line('Eave support',(.359*i,-.431,.015),(0,-.431,.45),.025,umber,roof,8)
    box('Ridge rail',(0,0,.458),(.127,.879,.096),roofm,.033,roof)
    for j in range(3):bead((0,(j-1)*.269,.513),.048,.035,roofm,roof)
    if pattern%4>0:
        box('Chimney',(.205*sgn,.154,.361),(.111,.151,.439),[ladder,mist,pale][pattern%3],.008,roof)
        box('Chimney lid',(.205*sgn,.154,.589),(.165,.191,.072),umber,.011,roof)
        bead((.205*sgn,.154,.63),.044,.022,black,roof)
    waking(roof,f+11,.51,sgn,1.)
def spruce(p,pos,sz,k,start):
    q=setpiece('Pine grove',start,pos,k*55,p,sz*1.43,9.75,0.,11)
    q.scale=(sz,)*3
    cyl('Bark',(0,0,.18),.091,.371,umber,q,n=10)
    key0=[petrol,cedar,pine,willow][k%4]
    for j,(r,h,bot) in enumerate([(.311,.412,.182),(.263,.409,.401),(.192,.397,.637)]):
        lathe('Fir tier',(0,0,bot),[(r*.894,0),(r,.036),(r*.243,h)],key0 if j<2 else [cedar,pine,emerald][k%3],q,8,None,False,angle0=j*pi/8.)
    bead((0,0,1.028),.059,.072,key0,q)
def shore():
    group('C1   •   The two wards, the quay and the water stairs')
    # Six cut-stone sections on each bank, with individual paths following the shape of the dial.
    for s in (-1,1):
        for n,(width,ys,base) in enumerate([(2.932,-2.899,.437),(3.435,-1.903,.66),(3.619,-.907,.658),(3.714,.089,.691),(3.537,1.085,.789),(3.188,2.081,.912),(2.263,3.077,1.052)]):
            t0=[37,5,22,35,48,63,84][n]+max(0,s*4)
            x0=1.328 if n<3 else (1.217 if n<5 else 1.086)
            p=root('Quayside %d'%n,(s*(x0+width*.5),ys,0))
            if n!=1:flick(p,t0,(.12*s,-.1),.25,-1.462,1.338*s,14)
            # Feet sink below the waterline, tiles lap the granite by 1/100th of a unit.
            box('Stone quay',(0,0,(base-.091)*.5),(width,1.,base+.017),quartz,.026,p)
            box('Ashlar course',(0,0,base-.115),(width+.067,.963,.081),ink,.014,p)
            box('Street',(0,0,base-.039),(width+.052,.997,.088),pale if n%3==0 else mist,.016,p)
            for j in range(3):
                d=-.331+.331*j
                block('Promenade',(-s*(width*.5-.109),d,base+.016),(.243,.326,.05),pearl if j%2 else pale,p)
                block('Ashlar bond',(-s*width*.5,d,base-.219),(.088,.316,.143),ink if j%2 else mist,p)
                if j%2:
                    stud('Mooring eye',(-s*(width*.5+.051),d,base-.212),.059,.041,gilt,p,(0,90,0))
            if n!=1:
                for k in (-1,1):
                    x=-s*(width*.5-.113)
                    if n%2 and k>0:beacon(p,(x,.34*k,base+.019),.52)
                    else:
                        bead((x,.34*k,base+.088),.069,.169,ink,p)
                        bead((x,.34*k,base+.19),.074,.044,brass,p)
            elif n==1:
                for k in range(5):
                    block('Step',(-s*(width*.5-.081),-.5-.097*k,.634-.048*k),(.791,.123,.076),ivory,p)
        # Houses appear in a wave away from the bridge. Each roof lands on a different snap.
        for row,(y,base,xs,sizes,t) in enumerate([
            (-2.928,.441,[2.472,3.24,3.94],[.816,.758,.668],51),
            (-1.955,.664,[2.51,3.438,4.229],[1.02,.92,.78],24),
            (-.937,.66,[1.977,2.947,3.954],[.79,1.03,.96],42),
            (.098,.691,[2.308,3.189,4.106],[.818,.83,1.06],52),
            (1.093,.789,[2.735,3.609,4.377],[.906,.919,.773],68),
            (2.114,.914,[3.00,3.839],[.883,.871],87),
            (3.052,1.057,[3.008],[.724],99)]):
            for j,(x,m) in enumerate(zip(xs,sizes)):
                k=11*row+3*j+(0 if s<0 else 7)
                house(None,(s*x,y,base),t+3*j+(4 if s<0 else 0),k,s,m,randomizer.uniform(-8.,4.)-s*18.)
        for j in range(12):
            x=s*(1.314+.216*j)
            box('Mooring',(x,-3.391,.208),(.147,.103,.405),ladder,.008,rootcap:=root('Pier pile'))
            bead((x,-3.403,.414),.082,.067,brass,rootcap)
            at(rootcap,38,(0,0,-.59));at(rootcap,53+int(j*.4),(0,0,0))
        for j in range(9):
            col=(j%3);row=j//3
            pr=setpiece('Partition of the pier',45+j,(s*(1.65+.79*col),-3.632-.267*row,.272+(2-row)*.061),0,None,.733,3.,.03,10)
            if j!=8:
                box('Pier planks',(0,0,0),(.784,.262,.091),ladder if (j+s)%3 else bronze,.019,pr)
                for dx in (-.275,.275):bead((dx,0,.056),.038,.029,gilt,pr)
    group('C2   •   The foothills')
    docks()
    for s in (-1,1):
        for i,(x,y,w,b,h,tm) in enumerate([(4.32,1.886,1.26,1.43,2.291,68),(3.699,3.012,1.287,1.334,2.738,85),(2.635,4.026,1.511,1.539,3.344,91),(1.276,4.647,1.645,1.467,3.638,94),(.416,4.97,.913,1.306,3.254,98)]):
            hill=setpiece('Cliff • granite',tm+(s+1)*3,(x*s,y,-.062),s*(i*12-2),None,4.041,7*s,.055,32)
            for k in range(5):
                q=[1,.946,.785,.544,.271,.055];d=h/5
                wedge('Slate ledge',(s*.071*(k-1),0,d*(k+.5)),(w*q[k],b*q[k],w*q[k+1]*.949,b*q[k+1]*.918,d+.037),[willow,petrol,quartz,st.stone,snow][k],hill,.032,(0,0,3*k))
            crags(hill,w,b,h,i,s)
            for k in range(5):
                x0=(x+randomizer.uniform(-.48*w,.42*w))*s
                y0=y-randomizer.uniform(.35,1.12)*b*.74
                if x>4 and y0<2.1:continue
                z0=h*(.21+(.31 if k<2 else .123))-randomizer.random()*.299
                spruce(hill,(x0-s*x,y0-y,z0),randomizer.uniform(.494,1.102),i+k,46+6*k)
        for k,(x,y,z,sz) in enumerate([(1.798,-2.86,.44,.57),(1.964,-1.937,.663,.79),(1.528,-.392,.677,.78),(1.735,.217,.69,.973),(2.048,1.145,.789,.76),(2.39,1.008,.789,.69),(4.658,-.479,.652,.71),(4.483,.657,.721,.78),(4.423,-1.499,.651,.689),(2.046,-3.243,.441,.63)]):
            spruce(None,(x*s,y,z),sz,k+s,60+k*2+(s+1)*2)

def steeple(p,pos,k,size,beg):
    """Clutch a square keep, a machicolated gallery and a five-piece spire."""
    s=1 if pos[0]>0 else -1
    q=setpiece('North tower %d'%k,beg,pos,0,p,3.81,3.081*s,.0,22)
    q.scale=(size,)*3
    lathe('Guard tower',(0,0,0),[(.332,0),(.331,.115),(.269,.263),(.255,1.43),(.273,1.45),(.288,1.646),(.296,1.684),(.298,1.711)],pale,q,16,None,False)
    for i,(z,r,h,m) in enumerate([(.11,.34,.101,quartz),(.215,.304,.025,gilt),(.64,.276,.043,mist),(1.211,.28,.055,mist),(1.332,.324,.075,gilt),(1.54,.339,.276,rich),(1.666,.36,.069,brass),(1.728,.341,.068,ivory)]):
        cyl('String course',(0,0,z),r,h,m,q,n=24,b=.009)
    for j in range(9):
        a=j*TAU/9.
        r=root('Lantern gallery',(.334*sin(a),-.334*cos(a),1.53),q,(0,0,40*j))
        block('Firelight',(0,0,0),(.124,.042,.169),lamp if j%3 else amber,r)
        block('Pier',(.091,-.003,0),(.058,.069,.23),pale,r)
        block('Merlon',(0,-.003,.267),(.13,.089,.134),pearl,r)
    for j in range(-2,3):
        r=root('Tower lancet',(.251*sin(j*.79),-.251*cos(j*.79),.774),q,(0,0,45*j))
        lancet(r,0,0,0,.107,.317,amber,brass)
    cap=root('Fitted spire',(0,0,1.74),q)
    for j in range(5):
        r=.415-.073*j
        lathe('Sapphire slate',(0,0,.151*j),[(r-.041,.0),(r,.021),(r,.044),(r-.081,.187)],rich if (j+k)%3 else cobalt,cap,12,(0,0,15),False)
        cyl('Edge course',(0,0,.151*j+.019),r-.003,.018,brass if j!=2 else gilt,cap,(0,0,15),12,b=.004)
    orb('Ball finial',(0,0,.826),.068,gilt,cap,n=12)
    if k%2==0:flag(cap,(0,0,.822),.657,scarlet,s)
    else:line('Needle',(0,0,.818),(0,0,1.128),.02,gilt,cap)
    waking(cap,beg+16,.651,s,1.)
def palace():
    group('D1   •   The palace at the head of the canal')
    k=setpiece('Vesper Hill',71,(0.,2.863,.0),0,None,1.52,0.,0.,20)
    for i,(w,d,h,m) in enumerate([(4.386,2.352,.32,quartz),(4.219,2.233,.14,ink),(4.148,2.131,.189,pale),(4.097,2.076,.216,quartz),(4.034,2.017,.058,gilt),(4.027,1.996,.146,pearl)]):
        z=[.124,.353,.51,.702,.838,.931][i]
        box('Lower bastion',(0,0,z),(w,d,h),m,.043,k)
    for s in (-1,1):
        for j in range(5):
            x=s*(.826+.28*j)
            lancet(k,x,-1.1,.122,.132,.334,amber,ink)
    # A red stairwell descends into the water, with alternating pilasters and lights.
    for i in range(10):
        z=.245+i*.076
        y=.748+.106*i
        n=setpiece('Red steps',67+i*2,(0,y,.0),0,None,1.431,0.,0.,12)
        box('Limestone step',(0,0,z/2),(1.298,.151,z),pale,.012,n)
        block('Carpet',(0,-.017,z-.024),(.58,.163,.076),scarlet,n)
        for s in [-1,1]:
            block('Gilt braid',(.29*s,-.021,z+.007),(.028,.162,.025),gilt,n)
            if i%3==0:
                block('Pier',(.615*s,0,z+.054),(.142,.154,.175),mist,n)
                bead((.615*s,0,z+.162),.055,.064,lamp,n)
    for s in (-1,1):
        wing=setpiece('Ambulatory',84+5*s,(1.191*s,2.675,.982),0,None,2.851,4.*s,0.,22)
        box('Ivory gallery',(0,0,.542),(1.477,1.484,1.116),ivory,.026,wing)
        for j in range(3):
            x=(j-1)*.343
            lancet(wing,x,-.748,.174,.175,.558,warm,brass)
            box('Respond',(x+.165,-.8,.496),(.047,.081,.883),pearl,.009,wing)
            block('Battlement',(x,-.755,1.163),(.235,.166,.205),pale,wing)
        for i,z in enumerate([.093,.776,.932,1.06]):
            box('Portico band',(0,0,z),(1.53,1.653,.052),[brass,mist,gilt,rich][i],.008,wing)
        for j in range(4):
            dx=1.58-.334*j;dy=1.319-.218*j
            wedge('Wing roof',(0,.117,1.102+.129*j),(dx,dy,dx-.292,dy-.247,.147),cobalt if j%2==1 else rich,wing,.014)
        steeple(None,(1.782*s,1.886,.829),0,.763,97+(s+1)*4)
        steeple(None,(1.61*s,3.045,1.007),2,1.118,113-(s+1)*3)
        steeple(None,(.883*s,2.061,.946),1,.892,121+(s+1)*5)
    center=setpiece('The golden hall',90,(0,2.788,.994),0,None,4.686,0.,0.,30)
    box('Great hall',(0,0,.901),(1.943,1.643,1.831),pale,.042,center)
    for z,w,d,h,m in [(.095,2.131,1.732,.099,mist),(.791,2.003,1.706,.057,gilt),(1.382,1.98,1.771,.101,mist),(1.66,2.072,1.716,.113,pearl),(1.777,2.086,1.741,.09,gilt)]:
        box('Great hall course',(0.,0.,z),(w,d,h),m,.019,center)
    lancet(center,0,-.827,.019,.611,.927,umber,brass)
    arch(center,(0,-.869,.646),.337,.088,.127,ivory,13,gilt)
    for s in (-1,1):
        cyl('Portal column',(.384*s,-.889,.361),.064,.719,ivory,center,n=16)
        bead((.384*s,-.889,.129),.093,.167,brass,center)
        bead((.384*s,-.889,.634),.089,.105,gilt,center)
        for j in range(3):
            box('Wood panel',((.056+j*.095)*s,-.886,.355),(.071,.035,.538),ladder,.009,center)
        for i in range(3):
            block('Hinge',(.212*s,-.907,.12+.226*i),(.161,.036,.046),brass,center)
        stud('Door pull',(.066*s,-.917,.324),.049,.037,gilt,center,(90,0,0))
        prism('Hanging banner',(.55*s,-.962,.901),[(-.096,.483),(.096,.483),(.096,-.263),(0,-.367),(-.096,-.263)],.061,scarlet,center,.011)
        star('Device',(.55*s,-1.,1.121),.089,gilt,center,6,.451,.021)
    applique((0,-.936,1.284),.246,rich,center)
    for i in range(-5,6):
        lancet(center,.159*i,-.828,1.477,.073,.152,lamp,ink)
    for j in range(3):
        w=2.167-.376*j;d=1.859-.291*j
        wedge('Upper roof',(0,0,1.859+.143*j),(w,d,w-.293,d-.281,.176),cobalt if j==1 else rich,center,.021)
    drum=setpiece('Dome • open rotunda',113,(0,2.81,2.864),0,None,4.426,37.,0.,22)
    cyl('Lapis drum',(0,0,.46),.697,1.037,ink,drum,n=24)
    for j in range(16):
        a=j*pi/8
        q=root('High gallery',(.692*sin(a),-.692*cos(a),.34),drum,(0,0,j*22.5))
        lancet(q,0,0,.006,.147,.474,warm,pearl)
        box('Rib',(.13,-.021,.21),(.049,.069,.598),gilt,.008,q)
    for z,r,m in [(.329,.768,gilt),(.278,.799,rich),(.834,.734,gilt),(.903,.779,pale),(.979,.794,brass)]:cyl('Drum rim',(0,0,z),r,.063,m,drum,n=32)
    dome=root('Vault of the sun',(0,0,.982),drum)
    profile=[(.811,.0),(.795,.108),(.758,.212),(.688,.341),(.591,.496),(.435,.621),(.252,.713),(.122,.752)]
    lathe('Blue dome',(0,0,0),profile,rich,dome,32,None,True)
    for j in range(12):
        phi=TAU*j/12
        def pt(r,h):return (r*sin(phi),r*cos(phi),h)
        for a,b in zip(profile,profile[1:]):line('Copper rib',pt(*a),pt(*b),.022,gilt if j%3==0 else brass,dome,8)
    for r,z,m in [(.819,.036,gilt),(.439,.634,brass),(.204,.756,gilt)]:
        ring('Rib',(0,0,z),r,.054,.052,m,dome,n=60)
    line('Spire',(0,0,.703),(0,0,1.12),.06,gilt,dome)
    orb('Pendant',(0,0,.917),.112,honey,dome,n=20)
    flag(dome,(0,0,1.004),.98,scarlet,1)
    waking(dome,139,.744,1,1.)
    for s in (-1,1):
        steeple(None,(s*.763,3.551,1.199),1,1.206,127+5*s)
    return center

def hull(loc,yaw,size,i,t0):
    """A planked clinker hull, keel, gunwales, belaying pins, rigging, two curved sails and a fly."""
    q=root('Lake sloop %02d'%i,loc)
    q.scale=(size,)*3
    hull=root('Bow',parent=q)
    def clinker(coords,m):
        pos=[]
        for z,w,k in coords:
            for x,y in [(-.772,0),(-.447,-.21),(-.18,-.292),(.391,-.28),(.667,-.161),(.751,0),(.667,.161),(.391,.28),(-.18,.292),(-.447,.21)]:
                pos.append((x*k,y*w,z))
        rings=len(coords);poly=[list(range(9,-1,-1)),list(range((rings-1)*10,rings*10))]
        for j in range(rings-1):
            for k in range(10):
                a=j*10+k;b=j*10+(k+1)%10
                poly.append((a,b,b+10,a+10))
        obj('Sheer line',meshdata(('Lake hull',tuple(coords)),pos,poly,.009,2),(.0,.0,.0),m,hull)
    clinker([(-.16,.47,.701),(.092,.871,.894),(.206,.919,1.),(.284,.927,1.032)],ladder)
    clinker([(.117,.91,.936),(.192,.931,.986)],umber)
    clinker([(.254,.958,1.03),(.292,.963,1.066)],gilt)
    clinker([(.297,.832,.94),(.309,.821,.937)],bronze)
    wedge('High stern',(.467,0,.358),(.331,.31,.429,.374,.156),umber,hull,.019)
    block('Stern boards',(.491,.0,.451),(.45,.391,.046),brass,hull)
    for s in (-1,1):
        for j in range(5):
            stud('Cabin light',(-.365+j*.191,s*.252,.165),.035,.028,lamp if j%3==1 else gilt,hull,(90,0,0),12)
        line('Rope',(.526,.145*s,.439),(0,0,1.138),.009,umber,hull,8)
        line('Rope',(-.637,.121*s,.289),(0,0,1.138),.008,umber,hull,8)
        line('Prow',(-.78,.0,.262),(-.98,.0,.368),.018,brass,hull)
    c=[scarlet,cobalt,jade][i%3]
    for j,(x,h,w,r,d) in enumerate([(-.043,1.32,.759,.91,.27),(.458,.974,.376,.54,-.19)]):
        line('Mast',(x,0,.251),(x,0,h),.036 if not j else .024,umber,hull,n=12)
        c0=root('Round sail',(x,-.031,h-.152),hull,(0,0,math.degrees(d)))
        line('Yard',(-.618*w,0,0),(.618*w,0,0),.021,brass,c0)
        for n in range(6):
            angle=rad(-18.+n*7.2)
            box('Canvas',(.0,-.012-.104*r*sin(pi*(n+.5)/6),-r*(n+.5)*.138),(w*(1.-n*.031),.028,r*.156),pearl if n not in (0,5) else c,.008,c0,(math.degrees(angle)*-1,0,0))
        if not j:
            star('The star of the city',(.0,-.151,-.36),.152,c,c0,6,.49,.035)
            bead((x,0,h+.025),.046,.097,honey,hull)
            flag(hull,(x,0,h+.01),.298,c)
    for f in range(1,325,3):
        enter=ease(f,t0,t0+22)
        tide=.526*math.sin(i*1.08+f*.016)
        at(q,f,(loc[0]+.187*tide,loc[1]+.109*sin(.019*f+.415*i),loc[2]+.01*sin(.104*f+i)+.119*sin(pi*enter)),(.0,0,yaw+5.*tide+41*(1.-enter)),size*max(.0001,min(1.+.072*sin(pi*enter),1.37*enter)))
        at(hull,f,(0,0,.02*sin(f*.101+i)),(1.969*sin(.085*f+i),2.4*sin(.079*f+4.1*i),0))
    for j in range(7):
        dx=randomizer.uniform(-.78,.83);dy=randomizer.uniform(.313,.514)*(-1 if j%2 else 1)
        box('Wake',(dx,dy,-.006),(.202+randomizer.random()*.24,.046,.019),water2,.009,q)
def harbor():
    group('E1   •   Canal boats • cut timber, crossed stays & lacquer sails')
    for i,(x,y,s,a,t0) in enumerate([(-3.35,-4.289,.43,-17,81),(-2.249,-4.749,.57,-12,73),(-.253,-2.841,.587,12,63),(1.739,-4.658,.469,7,103),(3.159,-4.408,.443,22,94),(.682,-.116,.41,73,54),(-.814,-.716,.35,-55,44)]):
        hull((x,y,.019),a,s,i,t0)
    for i in range(342):
        x=randomizer.uniform(-5.58,5.58);y=randomizer.uniform(-5.72,4.251);r=(x*x+y*y)**.5
        if r>5.761 or ((x*x+(y-DY)**2)<1.079):continue
        if abs(x)>1.14 and abs(x)<3.833 and -.4>y>-3.4:continue
        if y>1.5 and abs(x)<4.01:continue
        m=randomizer.choices([water,ocean,water2,ink],[9,8,1.8,1])[0]
        l=randomizer.uniform(.091,.56)
        q=box('Tile of water',(x,y,.008),(l,.037 if i%3 else .09,.023 if i%5 else .037),m,.009)
        if i%4==0:
            for f in range(1,327,9):
                w=f*.086+i*1.24;at(q,f,(x+.057*sin(w),y,.008+.011*cos(w)),(0,1.89*cos(w),0))
    # The fan is embedded in the watch case until the last movement.
def hatch():
    group('F1   •   The invitation • two sliding gates and a brass lift')
    p=root('Northern star • cartridge',(0,DY,0))
    cyl('Mantle',(0,0,.073),.997,.178,ink,p,n=112,b=.035)
    for r,width,z,h,m in [(1.029,.061,.074,.136,brass),(.994,.04,.178,.073,gilt),(.947,.117,.188,.039,indigo),(.906,.009,.212,.021,pin),(.841,.029,.215,.041,gilt),(.818,.049,.202,.073,brass)]:
        ring('Bezel',(0,0,z),r,width,h,m,p,n=110,bv=.01)
    cyl('Well',(0,0,.053),.773,.041,obsidian,p,n=96)
    ring('Inner drum',(0,0,.132),.793,.026,.158,bronze,p,n=98)
    for j in range(40):
        a=TAU*j/40
        box('Heading indicator',(.873*sin(a),-.873*cos(a),.217),(.026 if j%5 else .043,.061 if j%5 else .096,.019),brass if j%5 else honey,.004,p,(0,0,j*9))
        if j%5==0:bead((.965*sin(a),-.965*cos(a),.217),.031,.018,glass,p,20)
    fan=root('Sunburst • turning catch',parent=p)
    for f in range(163,261,2):at(fan,f,rot=(0,0,21*ease(f,163,218)+67*ease(f,214,242)))
    for s in [-1,1]:
        # Each door folds down into the case. The travel is contained inside the metal bezel.
        pivot=root('Hinge • '+str(s),(.756*s,0,.24),fan)
        slide=root('Latch • '+str(s),(-.756*s,0,-.24),pivot)
        path=[(.756*s*cos(pi*j/42),.756*sin(pi*j/42)) for j in range(-21,22)]
        prism('Empire blue hatch',(s*.006,0,.24),path,.079,rich,slide,.012,(90,0,0))
        for k in range(-4,5):
            a=(k/4.73)*pi*.5
            box('Sunrays',(.41*s*cos(a),.41*sin(a),.281),(.496,.018,.027),gilt if k%2==0 else brass,.006,slide,(0,0,math.degrees(a)*s))
            bead((.656*s*cos(a),.656*sin(a),.296),.038,.025,honey if k%2==0 else brass,slide)
        block('Seam',(.033*s,0,.286),(.026,1.347,.029),brass,slide)
        for f in range(197,244):
            u=ease(f,212,236);b=ease(f,198,214)
            at(pivot,f,(s*(.756+.011*u),0,.24+.153*b-.281*ease(f,225,243)),(.0,-s*90.4*u,0))
    lift=root('Rising tray',parent=p)
    for z,r,h,m in [(-.44,.404,.92,brass),(-.203,.446,.256,ink),(-.157,.603,.086,gilt),(-.083,.693,.129,midnight),(-.036,.723,.048,brass),(-.009,.689,.039,rich)]:
        cyl('Telescopic pedestal',(0,0,z),r,h,m,lift,n=84,b=.017)
    ring('Top ring',(0,0,.015),.658,.019,.021,gilt,lift,n=100,bv=.006)
    for s in (-1,1):
        for t in (-1,1):stud('Well button',(.379*s,.285*t,.018),.029,.024,brass,lift)
    # This is a second casting. The brick in the bridge never moves.
    nxt=cast.jewel(lift,(0,0,.256),1.134)
    mark('The next brick • fresh from the mould',nxt)
    for f in range(212,325):
        u=ease(f,220,268);dy=ease(f,237,303);k=ease(f,244,287)
        at(lift,f,(0,0,-.614+1.292*u+.007*cos(f*.061)),(0,0,-112.+106.*dy+5.4*ease(f,281,324)))
        dist=0. if f<=244 else (.132*sin(pi*k)+.065*sin((f-287)*.737)*exp(-.41*(f-287)) if f>287 else .195*sin(pi*k))
        at(nxt,f,(0,0,.237+dist),(2.31*sin(pi*k),-5.81*sin(pi*k),-4.85*sin(pi*k)))
    return p
def stars():
    group('G1   •   The hanging firmament')
    # Each point in the sky has a physical location and a real out-of-focus circle.
    random0=random.Random(8184)
    for i in range(342):
        phi=random0.uniform(-1.121,1.67)
        r=random0.uniform(8.44,18.39)
        x=-sin(phi)*r;y=r*cos(phi);z=random0.uniform(-1.28,8.13)
        sz=.009+.028*random0.random()**2
        m=random0.choices([pin,halo,glass,amber,brass],[10,3,1.75,2,5])[0]
        stud('Fixed star',(x,y,z),sz,.021,m,None,(90,0,0),10)
    for i,(xx,y,z,k) in enumerate([(-8.77,3.81,3.598,.69),(-7.133,6.173,3.01,.343),(-5.917,5.726,4.446,.821),(-4.371,7.406,3.91,.39),(5.702,6.171,3.238,.51),(7.341,5.172,4.009,.78),(8.017,4.671,2.472,.361),(-10.649,2.116,2.311,.414),(9.522,2.93,2.115,.882)]):
        p=root('Constellation',(xx,y,z))
        p.scale=(k,)*3
        line('Suspended wire',(0,0,.22),(0,0,13),.008,brass,p,8)
        star('North Star',(0,0,0),.384,brass,p,4,.368,.096)
        star('North Star | inlay',(0,-.051,0),.321,pin,p,4,.359,.044)
        stud('Core',(0,-.087,0),.072,.048,halo,p,(90,0,0),16)
        for f in range(1,326,6):
            at(p,f,rot=(0,0,18.*cos(i+.032*f)))
    # A warm, slowly revolving flock of lit brass dust. Taller groups stay to the outside.
    cloud=root('Winding stars')
    for i in range(154):
        phi=random0.uniform(0,TAU)
        r=random0.uniform(3.7,6.912)
        x=r*cos(phi);y=r*sin(phi)
        z=random0.uniform(.21,4.03)
        if y<-1.1 and abs(x)<2.66:continue
        sz=random0.uniform(.004,.021)
        o=orb('Ember',(x,y,z),sz,random0.choice([halo,honey,warm]),cloud,n=8)
    for f in range(1,326,3):
        at(cloud,f,(0,0,-4.97+5.123*ease(f,63,182)+.128*sin(.052*f)),(0,0,.109*f))
def illumination():
    group('G2   •   Dusk on the workbench')
    light('Linen softbox • left',(-5.986,-6.241,9.761),(0,-1.,1.06),1278,'FFE0A5',5.1,'RECTANGLE',3.06)
    light('Vault of the sky',(4.024,3.644,10.689),(1.017,0,1.426),1955,'91C7FF',5.294,'RECTANGLE',4.381)
    light('Warm return',(-6.667,5.777,4.501),(1.8,.36,1.333),1073,'FF9947',4.411,'RECTANGLE',1.339)
    light('Harbour light',(4.201,-7.12,3.618),(0,-2.981,1.061),324,'AFDDFF',4.114,'RECTANGLE',1.71)
    light('Light under the eyelids',(-.069,-5.716,2.056),(0,BY,1.043),59,'FFD7AB',2.217,'RECTANGLE',.881)
    gl=light('A shaft of afternoon sun',(-7,-4,5),(0,DY,.978),288,'FFF4C8',.415,'RECTANGLE',4.654)
    for f in range(1,326,3):
        t=ease(f,192,324)
        pos=(-6.951+13.45*t,-7.818+.235*sin(t*pi),3.386+1.279*sin(t*pi))
        gl.location=pos;gl.rotation_euler=(Vector((0,DY,.892))-gl.location).to_track_quat('-Z','Y').to_euler()
        gl.keyframe_insert(data_path='location',frame=f);gl.keyframe_insert(data_path='rotation_euler',frame=f)
        gl.data.energy=42.+268.*ease(f,203,276)
        gl.data.keyframe_insert(data_path='energy',frame=f)
    bg=st.sc.world.node_tree.nodes.get('Background')
    # Separate the low blue horizon from the reflection card.
    nt=st.sc.world.node_tree
    path=nt.nodes.new('ShaderNodeLightPath');mix=nt.nodes.new('ShaderNodeMixRGB')
    mix.inputs[1].default_value=srgb('7CAAE0');mix.inputs[2].default_value=srgb('10213B')
    nt.links.new(path.outputs['Is Camera Ray'],mix.inputs[0]);nt.links.new(mix.outputs[0],bg.inputs[0])
    bg.inputs[1].default_value=.196
def unspool():
    group('H1   •   The hand-off • a single unbroken dolly')
    # Independent focus and pivot. The focus leaves the bridge only once the new tile is visible.
    knots=[
        (1,((-.026,-5.021,1.684),(0,BY-.155,.873),83.5,-.21,(0,BY-.172,.884),2.11)),
        (16,((.326,-5.398,1.763),(0,BY-.14,.917),78.,-.46,(.0,BY-.117,.904),1.612)),
        (37,((1.889,-7.777,3.114),(.0,BY+.181,.852),64.,-1.36,(0,BY,.912),1.148)),
        (64,((5.288,-13.477,6.517),(.056,-.631,.817),52.43,-1.131,(0,-.71,.93),1.12)),
        (91,((7.132,-18.007,7.511),(.0,-.037,.922),45.77,-.3,(0,.84,1.818),1.291)),
        (129,((4.61,-20.837,7.227),(.0,.04,1.189),43.47,.296,(0,1.17,1.287),1.504)),
        (167,((.721,-21.578,6.775),(.0,.036,1.321),43.683,.018,(0,1.53,1.73),1.616)),
        (193,((-1.874,-21.192,6.631),(.0,.011,1.296),44.01,-.038,(0,1.46,1.62),1.33)),
        (212,((-3.484,-19.005,6.438),(.0,-.461,1.03),45.27,.216,(0,.327,1.757),.842)),
        (229,((-3.621,-15.518,5.444),(.0,-2.024,.77),49.31,.35,(0,-2.016,.865),.72)),
        (244,((-2.521,-12.118,3.65),(.0,-4.05,.613),53.12,.118,(0,-4.193,.685),.742)),
        (258,((-1.468,-10.234,2.227),(.0,DY+.239,.796),58.77,-.156,(0,DY,.904),1.212)),
        (277,((-.486,-9.417,1.776),(.0,DY,.938),64.5,-.157,(0,DY-.197,.959),1.561)),
        (300,((-.04,-9.087,1.891),(.0,DY,.969),68.81,.0,(0,DY-.262,.951),1.712)),
        (324,((.143,-9.035,1.918),(.0,DY,.962),69.361,.0,(0,DY-.27,.954),1.723))]
    keys=[]
    for f in range(1,325):keys.append((f,*interp(f,knots)))
    cam('Next • stargazer lens',keys)
    for f,label in [(1,'The flower'),(25,'The two banks'),(73,'The hills'),(116,'The gallery'),(151,'Last dome'),(197,'All lit'),(221,'Release'),(287,'The invitation')]:
        st.sc.timeline_markers.new(label,frame=f)
def town():
    finish()
    stage();bridge();musicians();shore();palace();harbor();hatch();stars();illumination();unspool()


def blue_hour(back):
    """Sweep the work surface into the sky. Deep, star-speckled velvet without a horizon seam."""
    velvet=mat('Horizon | dyed velvet','11233D',.015,.978,.125)
    path=[(13.02,-1.54),(16.051,-1.513)]
    for i in range(1,37):
        a=pi*.5*i/36
        path.append((16.051+13.35*sin(a),-1.513+13.35*(1-cos(a))))
    path+=[(29.401,41.91)]
    n=128
    verts=[(r*sin(TAU*i/n),r*cos(TAU*i/n),z) for r,z in path for i in range(n)]
    quads=[]
    for j in range(len(path)-1):
        for i in range(n):
            u=j*n+i;v=j*n+(i+1)%n
            quads.append((u,v,v+n,u+n))
    obj('Cyclorama',meshdata(('The farthest sky',),verts,quads,smooth_faces=True),(0,0,0),velvet,back)
    light('Blue hour',(-4.83,9.054,5.331),(-5.806,21.162,1.172),2916,'6A99F8',13.269,'RECTANGLE',2.122)
    light('Blue hour • return',(8.963,8.605,4.942),(12.077,20.141,1.41),1703,'447ACE',12.781,'RECTANGLE',3.473)
def crags(hill,w,b,h,k,s):
    rng=random.Random(1498+24*k+77*s)
    q=hill
    for j in range(4):
        x=(j-1.5)*w*.19
        z=h*rng.uniform(.352,.598)
        d=rng.uniform(.31,.49)*w
        e=b*rng.uniform(.271,.407)
        m=rng.choice([petrol,quartz,willow,st.stone])
        wedge('Basalt cluster',(x,-.253*b,z*.5),(d+.075,e+.048,d*.835,e*.844,z),m,q,.025,(0,0,rng.uniform(-21,24)))
        wedge('Rockfall cap',(x,-.253*b,z+.14),(d*.881,e*.925,d*.557,e*.592,.313),quartz if j%2 else cedar,q,.024,(0.,0.,-7.))
        for i in range(3):
            xx=x+rng.uniform(-.1,.1)
            if (j+i)%4==2:continue
            zz=z+rng.uniform(.181,.272)
            spruce(q,(xx,-b*.393+rng.uniform(-.11,.08),zz),rng.uniform(.211,.477),k+j+i,66)
        if j==1:
            xx=x+.166*s
            wedge('Wind carved peak',(xx,-.154*b,z+.57),(.632,.512,.188,.143,.964),quartz,q,.029,(0,0,17))
            wedge('Snowfield',(xx,-.154*b,z+1.168),(.225,.187,.061,.046,.246),snow,q,.021,(0,0,17))
    for j in range(6):
        x=s*.096+(.137*(j-2.5));r=rng.uniform(.065,.146)
        zz=h*(.728+.123*math.sin(j*.634))
        wedge('Fir line',(x,-.162*b,zz),(r*2,r*2,r*.358,r*.528,r*2.388),quartz if j%2 else st.stone,q,.019,(0,0,21*j))
def docks():
    group('C3   •   The merchants at the harbour')
    for s in (-1,1):
        p=setpiece('Harbour trim',48+3*s,(0,0,.0),0,None,1.042,0.,0.,14)
        for k in range(7):
            x=s*(1.519+.406*k)
            # At the outside of the quay the piles join the bottom of the walk.
            y=-4.224 if k<4 else -3.95
            h=.33 if k<4 else .383
            block('Oak footing',(x,y,h*.5-.023),(.105,.118,h+.045),umber,p)
            block('Mooring post',(x,y,h+.044),(.104,.124,.151),ladder,p)
            bead((x,y,h+.131),.069,.039,brass,p)
            stud('Copper pin',(x,y-.063,h-.049),.023,.018,pin,p,(90,0,0),12)
            if k==4 or k==0:
                bead((x,y,h+.216),.056,.13,warm,p)
                lathe('Rain hood',(x,y,h+.269),[(.084,.0),(.086,.021),(.018,.084)],ink,p,8,None,False)
        for j in range(4):
            h=.439
            x=s*(1.611+.49*j);y=-3.656
            if j%3!=2:
                lathe('Ale keg',(x,y,h),[(.104,.0),(.123,.071),(.126,.148),(.102,.25)],ladder,p,12,None,False)
                for z in [.048,.19]:bead((x,y,h+z),.124,.025,steel,p)
                bead((x,y,h+.256),.092,.018,bronze,p)
            else:
                block('Chest',(x,y,h+.116),(.271,.237,.229),ladder,p)
                for u in (-1,1):box('Binding',(x+u*.088,y,h+.116),(.032,.245,.239),brass,.004,p)
                box('Cross bracing',(x,y-.124,h+.113),(.026,.02,.246),mist,.004,p,(0,s*36,0))
        for j in range(9):
            x=s*(1.522+j*.327)
            block('Quay stone',(x,-3.423,.159),(.322,.083,.113),st.stone if j%2 else quartz,p)
            block('Weathered cornice',(x,-3.427,.32),(.326,.12,.053),pale,p)
        # Loose stalls have striped roofs and baskets of fruit.
        for j,(x,y,z,angle) in enumerate([(.0,.0,.0,0.),(.51,.664,.211,17.)]):
            hut=setpiece('Fish market',73+j*3+s,(s*(2.077+x),-3.093+y,.435+z),-s*angle,None,1.37,0.,.0,20)
            if j==1:hut.scale=(.854,)*3
            block('Counter',(0,0,.093),(.381,.204,.192),ladder,hut)
            for i in (-1,1):
                block('Post',(i*.201,.014,.233),(.031,.037,.466),umber,hut)
            for i in range(5):
                block('Fruit',((i-2)*.065,-.021,.211),(.059,.065,.057),[coral,honey,pine,st.coral,emerald][i],hut)
                box('Sunshade',((i-2)*.098,0,.438),(.093,.374,.054),ivory if i%2 else (scarlet if s<0 else jade),.011,hut,(11,0,0))
        for j in range(3):
            x=s*(3.55+.22*j)
            xx=x+.057*s
            for k in range(3):
                block('Border hedge',(x,-3.32+.132*k,.491),(.214,.147,.146),[cedar,pine,petrol][k],p)
            for k in range(2):
                bead((x+(-1)**k*.042,-3.3+.129*k,.598),.05,.089,[scarlet,pin,ivory][(k+j)%3],p)
        # Strings of light from roofline to tower. All the bulbs are in space, with lens defocus.
        for i in range(2):
            a=Vector((s*1.853,1.698,2.15+i*.457))
            z=Vector((s*4.24,-.147,1.92+i*.266))
            chain=setpiece('Feast of lanterns',123+i*7+s,(0,0,0),0,None,3.34,0.,0.,22)
            prev=a
            for j in range(1,16):
                t=j/15.;point=a.lerp(z,t)
                point.z-=.577*4*t*(1-t)
                line('String',prev,point,.009,umber,chain,8)
                orb('Lamp',point-Vector((0,0,.041)),.039 if j%3 else .059,amber if j%3 else halo,chain,n=10)
                prev=point

