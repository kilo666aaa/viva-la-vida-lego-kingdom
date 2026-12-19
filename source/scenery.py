"""Floating city of Vesper • studio scenery built from studded snap units."""
from studio import *
from cast import Actor,jewel,beacon
def lite(m,x,rough=.38):
    return mat(x[0],x[1],0,rough,m)
def move(o,x=0,y=0,z=0,dr=0):
    p=tuple(o.location);r=tuple(math.degrees(a) for a in o.rotation_euler)
    at(o,sc.frame_start,p,r);at(o,sc.frame_end,(p[0]+x,p[1]+y,p[2]+z),(r[0],r[1],r[2]+dr));return o
def beam(a,b,w,m,p=None,d=None,name='Timber',bevel=.026):
    v=V(b)-V(a);ob=box(name,(V(a)+V(b))*.5,(w,d or w,v.length),m,bevel,p)
    ob.rotation_euler=v.to_track_quat('Z','Y').to_euler()
    return ob
def arch(p,loc,w,h,d,m,name='Roman arch',b=.018):
    pts=[(-w*.5,-h*.5),(w*.5,-h*.5)]
    pts.extend((w*.5*cos(a*pi/14),h*.5-w*.5+w*.5*sin(a*pi/14)) for a in range(15))
    return prism(name,loc,pts,d,m,p,b)
def skybox(sunpos=(-38,74,24),glints=True,clr=1,horizon=-7,ring=True):
    group('01 | A sky made of porcelain')
    rng=random.Random(201)
    isdark=style in ('storm','night')
    sunmat=mat('Distant sun','FFF3B8' if style!='night' else 'CCEEFF',0,.75,5.8 if not isdark else 2.4)
    cloudA,cloudB,far,near={
        'day':('FFFBEC','D8E4FF','8CB7D7','5789A6'),
        'dawn':('FFE4CA','DBBAD4','B59BAA','777898'),
        'sunset':('FFCA99','D69BA3','AE87A6','635E8A'),
        'gold':('FFE1BE','E5BED3','BD8994','855D83'),
        'storm':('8291B3','515B81','646C8B','384568'),
        'night':('515D99','343B6C','424B7B','282A5A'),
        'interior':('FFE1BD','E3AB9F','CE8A8A','996572')}[style]
    if sunpos is not None:
        o=orb('Pearl moon' if style=='night' else 'Honey sun',sunpos,5.75 if not isdark else 4.35,sunmat,n=72)
        o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False
    ca=mat('Cloud | highlights',cloudA,0,.53,.44)
    cb=mat('Cloud | shade',cloudB,0,.55,.37)
    for i in range(29 if ring else 15):
        a=(i/(29 if ring else 30)-.25)*TAU
        r=rng.uniform(74,102)
        z=rng.uniform(10,39) if i%2 else rng.uniform(1.6,17)
        if i%4==0:z+=12
        p=root('Cloud bank %02d'%i,(r*sin(a),r*cos(a),z),None,(0,0,-math.degrees(a)))
        s=rng.uniform(.55,1.58);p.scale=(s,)*3
        for j in range(rng.choice([2,3,3,4])):
            x=(j-1)*4.53;u=rng.choice([1,2,2,3])
            for k in range(u):
                b=box('Cloud tile',(x,.11*k,1.465*k),(4.5,2.76,1.45),ca if k or j==2 else cb,.152,p,seg=2)
                b.visible_shadow=False
                if k==u-1:
                    for t in (-1,1):
                        c=stud('Cloud puff',(x+t*1.052,.11*k,1.465*k+.838),.674,.36,ca,p,n=12);c.visible_shadow=False
                if k==0 and j==0:
                    b=box('Cloud streamer',(x-4.66,0,-.27),(5.15,2.17,.818),cb,.13,p,seg=2);b.visible_shadow=False
        move(p,duration/24*(1.63 if style=='storm' else .62))
    for j,col in enumerate((far,near)):
        cm=mat('Mist • range %d'%j,col,0,.87,.37)
        N=37-j*4
        for i in range(N if ring else (N//2+1)):
            a=(i/N-.25)*TAU
            r=(76-18*j)+rng.uniform(-4,4);h=rng.uniform(3,14)-2*j;dx=TAU*r/N
            p=root('Cliffs',(r*sin(a),r*cos(a),horizon),None,(0,0,-math.degrees(a)))
            box('Blue distance',(0,0,-6),(dx*1.4,7.7,12),cm,.22,p,seg=2)
            for k in range(3):
                w=dx*(1.37-.369*k)
                block=wedge('Foothills',(0,0,h*(k+.5)/3),(w,8,w*.754,6,h/3+.025),cm,p,.133)
                if k==2 and h>9:
                    wedge('Snow',(0,0,h+.557),(w*.757,6.09,w*.437,3.72,1.147),cb,p,.14)
    if glints and style in ('night','sunset','dawn','gold'):
        m=mat('Evening planets','FFF1B5',0,.75,3.2)
        for i in range(170):
            a=rng.uniform(-1.93,1.93);r=96
            o=orb('Pin star',(r*sin(a),r*cos(a),rng.uniform(12,66)),rng.uniform(.031,.149),m,n=8)
            o.visible_shadow=False;o.visible_diffuse=False
def dust(n=60,rx=6,ry=5,h=8,spark=.025,loc=(0,0,0),fall=False):
    group('02 | Dust • catchlights')
    rng=random.Random(109);m=mat('Firefly','FFF3A6',0,.67,3.73)
    for i in range(n):
        x,y,z=(rng.uniform(-rx,rx)+loc[0],rng.uniform(-ry,ry)+loc[1],rng.uniform(.15,h)+loc[2])
        a=orb('Dust mote',(x,y,z),rng.uniform(spark*.31,spark),m,n=8)
        a.visible_diffuse=False;a.visible_shadow=False
        e=duration/FPS
        move(a,rng.uniform(.07,.37)*e,.01,(-.3 if fall else .258)*rng.uniform(.5,1.35)*e)
def water(level=-2.8,size=110,detail=300,origin=(0,0),rough=False):
    group('03 | Canals • studded lagoon')
    rng=random.Random(84)
    dark=style in ('storm','night')
    m=mat('Cerulean enamel','163764' if dark else '087E9B',.25,.174)
    box('Lake',(0,0,level-.43),(size*2,size*2,.85),m,.05)
    ms=[mat('Crest | deep','164573' if dark else '108896',.23,.216),mat('Crest | sparkle','1D5389' if dark else '219FA9',.25,.19),mat('Crest | blue','1D4579' if dark else '007C9F',.26,.21),mat('Crest | mint','66B2DC' if dark else '7AE4D9',.36,.18)]
    used=set();fronts=[]
    for w in range(6):
        p=root('Current | '+str(w))
        fronts.append(p)
        for j in range(10):
            k=TAU*j/6+1.12*w
            at(p,sc.frame_start+duration*j/9,(.33*sin(k),.186*cos(k),(.13 if rough else .056)*sin(k)))
    for i in range(detail):
        x=rng.randrange(-44,45)*.972+origin[0];y=rng.randrange(-43,46)*.78+origin[1]
        if (x,y) in used:continue
        used.add((x,y));p=rng.choice(fronts)
        r=rng.choice([.48,.95,1.94,2.91]);z=level+rng.uniform(-.08,.006)
        a=box('Ripple',(x,y,z),(r,rng.choice([.14,.39,.756]),.27),rng.choices(ms,[4,4,3,1])[0],.022,p,seg=2)
        if i%6==0:stud('Foam stud',(x,y,z+.144),.188,.143,ms[i%4],p,n=12)
def tree(p,loc,scale=1,typ=0):
    q=root('Topiary',loc,p);q.scale=(scale,)*3
    cyl('Tree trunk',(0,0,.887),.213,1.814,leather,q,n=12)
    if typ==0:
        for j in range(4):
            w=1.88-.336*j;wedge('Pine',(0,0,1.333+j*.656),(w,w,w*.57,w*.57,.808),[leaf,green,leaf,green][j],q,.081)
        stud('Tip',(0,0,3.77),.214,.193,green,q)
    else:
        for j,(x,y,z) in enumerate([(0,0,1.49),(.612,.18,1.494),(-.537,.152,1.898),(.174,-.326,1.888),(.111,.052,2.46)]):
            brick('Leaves',(x,y,z),(1.015,1.015,.7),[leaf,green,mint,green,leaf][j],q,2,2,.087,2)
    return q
def banner(p,loc,m=red,l=2.1,w=1.03,side=1,crest=True):
    q=root('House colours',loc,p)
    box('Banner',(0,0,-l*.5),(w,.127,l),m,.027,q)
    for s in (-1,1):
        box('Braid',(s*(w*.5-.055),-.069,-l*.5),(.069,.023,l*.98),gold,.01,q)
    prism('Swallowtail',(0,0,-l+.01),[(-w/2,0),(0,-w*.49),(w/2,0)],.109,m,q)
    if crest:
        star('Crest',(0,-.089,-l*.45),.36*w,bright,q,8,.51,.052)
        stud('Enamel',(0,-.122,-l*.45),w*.119,.067,wine,q,(90,0,0))
    cyl('Rod',(0,0,0),.065,w+.258,gold,q,(0,90,0))
    return q
def flag(p,loc,scale=1,col=red,phase=0,animated=True):
    q=root('Wind vane',loc,p);q.scale=(scale,)*3
    cyl('Standard',(0,0,1.05),.064,2.1,bronze,q,n=16)
    orb('Finial',(0,0,2.13),.134,bright,q,n=16)
    part=q
    for j in range(5):
        part=root('Pennant | link',(.329 if j else .036,0,0 if j else 1.531),part,(0,0,15))
        h=[.828,.809,.727,.53,.309][j]
        box('Silk',(.164,0,0),(.353,.096,h),col,.024,part)
        if j==1:star('Company',(.083,-.06,0),.25,bright,part,4,.6,.022)
        if j==0:box('Pole braid',(.057,-.059,0),(.055,.051,.828),gold,.011,part)
        if animated:
            for f in range(sc.frame_start,sc.frame_end+8,7):
                a=f*.172+phase-j*1.14
                at(part,f,rot=(0,5*sin(a),19*sin(a)+(10 if j==0 else 0)))
    return q
def lightpost(p,loc,scale=1):
    q=root('Coach lantern',loc,p);q.scale=(scale,)*3
    cyl('Iron post',(0,0,1.53),.082,3.08,ink,q,n=16)
    for j,z in enumerate((.153,.408,2.587,2.78)):cyl('Ferrule',(0,0,z),[.32,.193,.129,.246][j],[.303,.391,.131,.142][j],bronze if j%2 else slate,q,n=16)
    wedge('Lantern',(0,0,3.05),(.343,.343,.458,.458,.575),glow,q,.034)
    for x in (-.184,.184):
        for y in (-.184,.184):
            box('Lantern frame',(x,y,3.049),(.04,.04,.59),ink,.012,q)
    wedge('Lantern roof',(0,0,3.466),(.671,.671,.125,.125,.368),slate,q,.028)
    stud('Top',(0,0,3.733),.094,.121,gold,q)
    return q
def festoon(p,a,b,n=12,drop=1.35,bulbs=False):
    last=None
    for j in range(n+1):
        t=j/n;x,y,z=lerp(a,b,t);z-=4*drop*t*(1-t)
        if last is not None:line('Festoon cable',last,(x,y,z),.024,leather,p,8)
        last=(x,y,z)
        if j==n:continue
        if bulbs:
            cyl('Socket',(x,y,z-.083),.088,.208,bronze,p,n=10)
            orb('Lamplight',(x,y,z-.273),.163,glow,p,n=12)
        else:
            u=.397
            prism('Bunting',(x,y,z),[(-u,0),(0,-.946),(u,0)],.068,[red,bright,sky,cream,teal][j%5],p,.019,(6,0,0))
def window(p,loc,s=1,lit=False,gothic=False):
    q=root('Window',loc,p);q.scale=(s,)*3
    col=glow if lit else mat('Lead glass','173858',.18,.197,.056)
    if gothic:
        arch(q,(0,0,0),.757,1.315,.179,pearl)
        arch(q,(0,-.083,-.022),.578,1.133,.097,col)
    else:
        box('Frame',(0,0,0),(.812,.179,1.09),cream,.023,q)
        box('Pane',(0,-.097,0),(.625,.088,.952),col,.018,q)
    for x in (0,):
        box('Mullion',(x,-.157,-.032),(.064,.057,.906),oak,.009,q)
    box('Transom',(0,-.157,.067),(.642,.056,.057),oak,.01,q)
    box('Sill',(0,-.065,-(.636 if gothic else .565)),(.939,.286,.135),pearl,.02,q)
    return q
def house(pos,idx=0,scale=1,angle=0,rich=True,parent=None):
    rng=random.Random(7731+idx*21)
    q=root('No. %02d | Vesper borough'%idx,pos,parent,(0,0,angle));q.scale=(scale,)*3
    walls=[('Loaf','EEC391'),('Pearl plaster','FFE2B8'),('Boulangerie','FFC66B'),('Mauve','DA897D'),('Mintwash','84C9BD'),('Butter','FBBD6C'),('Porcini','E69F78'),('Blue bell','9CBFDE')]
    wall=mat(*walls[idx%len(walls)])
    roof=[mat('Clay','AC4129'),teal,navy,azure,mat('Clay','AC4129'),wine,slate][idx%7]
    tr=leather if idx%3 else slate
    h=3.883 if idx%4 else 4.212;d=2.919
    box('Plaster',(0,0,h/2),(3.154,d,h),wall,.044,q)
    for z in (.149,1.823,h-.09):
        box('Sill beam',(0,0,z),(3.367,3.063,.174),tr,.023,q,seg=2)
    for x in (-1.484,1.484):
        for y in (-1.449,1.449):
            box('Post',(x,y,h/2),(.174,.141,h),tr,.023,q,seg=2)
    prism('Gable',(0,0,h-.065),[(-1.553,0),(0,1.955),(1.553,0)],d,wall,q)
    for j in range(5):
        w=3.797-j*.649
        row=box('Glazed tile',(0,0,h+.095+j*.399),(w,3.491,.376),roof,.052,q,seg=2)
        if rich:
            for s in (-1,1):
                for t in (-1.419,-.711,0,.711,1.419):
                    if j<4:stud('Tile pins',(s*(w/2-.17),t,.211),.113,.091,roof,row,n=12)
        if j<4:
            for s in (-1,1):
                box('Fascia',(s*(w/2-.219),-1.763,h+.086+j*.399),(.438,.135,.379),tr,.017,q,seg=2)
    brick('Chimney',(.935,.674,h+1.196),(.559,.593,2.174),wall,q,1,1,.029,2)
    brick('Capstone',(.935,.674,h+2.23),(.745,.714,.247),tr,q,1,1,.025,2)
    for j,x in enumerate((-.765,.765)):window(q,(x,-1.489,h-.986),.892,rng.random()>.53 or style in ('night','storm'))
    arch(q,(-.623,-1.482,.841),1.07,1.649,.148,tr)
    arch(q,(-.623,-1.56,.78),.883,1.467,.092,oak if idx%2 else teal)
    orb('Door pull',(-.315,-1.622,.741),.072,gold,q,n=12)
    window(q,(.736,-1.496,.972),.793,style in ('night','sunset','gold'))
    if rich:
        box('Keystone',(0,-1.519,h-.92),(.139,.147,1.72),tr,.016,q)
        for s in (-1,1):
            beam((s*1.323,-1.535,h+.066),(s*.09,-1.535,h+1.442),.098,tr,q)
            wallside=root('Oriel',(s*1.588,0,0),q,(0,0,s*90))
            window(wallside,(0,0,h-.99),.946,idx%3==1,True)
        for i in range(5):
            box('Awning',(.142+i*.31,-1.88,1.569),(.317,.756,.118),red if i%2==0 else cream,.019,q,(22,0,0))
            box('Fringe',(.142+i*.31,-2.231,1.35),(.317,.132,.246),red if i%2==0 else cream,.026,q)
    return q

def tilefloor(p,loc,nx,ny,u=1,tones=None,studded=.2,seed=19):
    rng=random.Random(seed)
    tones=tones or [stone,iron,slate]
    q=root('Pavers',loc,p)
    box('Foundation',(0,0,-.25*u),(nx*u,ny*u,.29*u),tones[-1],.046,q)
    for j in range(ny):
        i=0
        while i<nx:
            w=min(rng.choice([1,2,2,3]),nx-i)
            a=box('Paving',((i+(w-nx)/2)*u,(j+.5-ny*.5)*u,-.076*u),((w-.018)*u,.979*u,.152*u),rng.choice(tones),.024*u,q,seg=2)
            if rng.random()<studded:
                for k in range(w):stud('Paver | peg',((k+.5-w/2)*u,0,.124*u),.278*u,.146*u,a.material_slots[0].material,a,n=16)
            i+=w
    return q
def walkway(full=True,court=True,bg=True,signs=True,damaged=False):
    group('10 | The Vesper crossing')
    p=root('Viaduct')
    fl=[mat('Bluestone','7794A2'),mat('Pewter tile','90A6AF'),mat('Teal tile','62848C'),mat('Shadows','557181')]
    blockm=[mat('Sandstone','D69961'),mat('Salt','FAD090'),mat('Ochre','D5834C'),pearl]
    rng=random.Random(436)
    for s in [-1,1]:
        n=6.01 if full else 8.65
        w=12 if full else 7
        q=root('East' if s==1 else 'West',(s*n,0,0),p)
        tilefloor(q,(0,.481,0),w,5,1,fl,.129)
        for j in (0,1,2):
            for k in range(int(w/2)):
                x=2*(k+.5)-w/2
                if j!=2 and abs(x+s*n)<2.6:continue
                box('Arch spandrel',(x,-1.536,-1.631+j*.465),(1.978,1,.458),rng.choice(fl),.04,q)
        for j in range(w):
            x=(j+.5)-w/2
            box('Cornice',(x,-1.846,-.351),(.986,.855,.389),blockm[(j+2)%4],.035,q)
            if abs(x+s*n)>2.88:
                brick('Rail',(x,-1.55,.289),(.979,.78,.558),blockm[j%4],q,1,1)
                brick('Rail',(x,-1.55,.758),(.98,.768,.357),pearl,q,1,1)
    if full:
        for j in range(-3,4):
            brick('Bridge parapet',(j,-1.53,.222),(.991,.723,.439),blockm[abs(j)%3],p,2,1,.031)
            box('Rail center',(j,-1.529,.71),(.989,.713,.533),pearl,.029,p)
            box('Rail | ribbon',(j,-1.529,1.034),(.994,.774,.117),teal,.021,p)
            if j:
                b=brick('Rail | cap',(j,-1.543,1.3),(.982,.52,.393),fl[1],p,2,1,.039)
                stud('Rail | enamel',(j,-1.889,.691),.138,.056,teal,p,(90,0,0))
            else:
                for x in (-.244,.244):stud('Anchor',(x,-1.533,1.134),.117,.092,bronze,p)
    for s in (-1,1):
        for x in [3.88,7.86,11.22]:
            if not full and x<5:continue
            box('Buttress',(x*s,-1.563,-1.076),(1.238,1.17,4.12),fl[2],.059,p)
            brick('Keystone',(x*s,-1.55,.968),(1.344,1.21,.398),blockm[1],p,2,2)
            if x!=3.88:lightpost(p,(x*s,-1.518,1.269),.881)
            else:orb('Ball end',(x*s,-1.55,1.48),.325,gold,p,n=20)
    if full:
        for i in range(15):
            a=(i-7)*pi/15
            box('Arch stone',(3.819*sin(a),-1.947,-3.82+3.016*cos(a)),(.763,1.073,.542),fl[1 if i%2 else 0],.032,p,(0,math.degrees(a),0))
    if court:
        stage=root('King’s dais',(3.9,4.92,0),p)
        for i in range(4):
            box('Stair',(0,.248*i,.24+i*.494),(5.864-i*.52,4.64-.488*i,.49),fl[1] if i%2 else pearl,.052,stage)
            box('Carpet',(0,-2.3+.493*i,.264+i*.494),(2.439,.061,.49),red,.015,stage)
            box('Scarlet stair',(0,-2.015+.493*i,.51+i*.494),(2.439,.568,.071),red,.014,stage)
        box('Dais rug',(0,1.103,2.004),(2.516,3.75,.092),red,.021,stage)
        for s in (-1,1):
            x=s*2.072
            cyl('Court pole',(x,1.505,4.667),.089,5.59,gold,stage)
            banner(stage,(x,1.38,7.099),red,2.59,1.293)
            orb('Bright finial',(x,1.505,7.504),.14,bright,stage)
    if bg:
        street(damaged,signs)
    return p
def street(damaged=False,signs=True):
    group('11 | The old town')
    q=root('Market square')
    box('Esplanade',(0,11,-.408),(52,16,.785),slate,.05,q)
    for i in range(-5,6):
        if i in (-1,0,1):continue
        o=house((5.64*i+.53,10.905,-.054-(1.2 if damaged else 0)),i+9,1.65,(i%3-1)*4,abs(i)<4,q)
        if damaged:o.rotation_euler.y=R(7*(i%3-1))
    for i in range(-3,4):
        house((6.6*i-1.25,18.94,-.15),i+26,1.916,4,False,q)
    for i in range(-5,6):
        if i in (0,1):continue
        tree(q,(i*3.761,6.563,0),1.271+abs(i)%3*.272,i%2)
    for x in (-8.6,-4.25,8.6,14.25):
        lightpost(q,(x,4.23,0),1.405)
    if signs:
        festoon(q,(-11.9,6.36,8.999),(10.3,7.06,8.483),19,1.763)
        festoon(q,(-13,8.53,7.88),(12.346,9.48,9.394),23,2.465,True)
    return q

