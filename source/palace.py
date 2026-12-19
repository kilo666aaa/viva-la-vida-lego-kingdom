"""The palace above Vesper Sound. All moving turrets and ribs retain their pivots."""
from scenery import *
def clock(p,loc,s=1,animated=True,hours=(8,53),face=navy):
    q=root('Astronomical clock',loc,p);q.scale=(s,)*3
    for radius,y,col,z in [(1.814,.014,bronze,.383),(1.728,-.196,bright,.106),(1.59,-.253,face,.074),(1.172,-.293,gold,.029),(1.135,-.315,ink,.032),(.813,-.326,azure,.037)]:
        cyl('Dial | enamel',(0,y,0),radius,z,col,q,(90,0,0),64,.022)
    for i in range(24):
        a=i*pi/12;x,z=sin(a),cos(a)
        box('Minute',(x*1.407,-.313,z*1.407),(.089 if i%2==0 else .039,.078,.252 if i%2==0 else .136),cream if i%2==0 else bright,.01,q,(0,i*15,0))
        if i%2==0:stud('Rivet',(x*1.692,-.26,z*1.692),.056,.093,bright,q,(90,0,0),12)
        if i%3==0:star('Planet',(x*.944,-.365,z*.944),.13,bright,q,4,.366,.066)
    star('The sundial',(0,-.36,0),.761,gold,q,12,.524,.059)
    for i in range(2):
        k=root('Minutes' if i else 'Hours',(0,-.465-.138*i,0),q)
        length=1.477 if i else .923
        prism('Needle | chasing',(0,0,0),[(-.103,-.23),(-.059,length-.304),(-.125,length-.284),(0,length),(.125,length-.284),(.059,length-.304),(.103,-.23),(0,-.478)],.087,cream if i else gold,k,.017)
        v=hours[i]*(6 if i else 30)
        if animated:
            at(k,sc.frame_start,rot=(0,v,0));at(k,sc.frame_end,rot=(0,v+duration*(.687 if i else .05725),0))
        else:k.rotation_euler.y=R(v)
    stud('Axis',(0,-.701,0),.194,.185,bronze,q,(90,0,0))
    stud('Cap',(0,-.83,0),.127,.1,gem,q,(90,0,0))
    return q
def shingled(q,z,r,h,col,levels=7,finial=True):
    for j in range(levels):
        a=j/levels;b=(j+1)/levels
        rr=r*(1-.88*a);r2=r*(1-.88*b);depth=h/levels
        lathe('Azure shingle',(0,0,z+j*depth),[(rr+.063,0),(rr+.063,.059),(rr,.096),(r2,depth+.02)],col if j%3!=2 else mat('Lapis tile','1959A0',.12,.286),q,16,smooth_faces=False,angle0=pi/16)
        if j in (0,levels-1):cyl('Sun stripe',(0,0,z+j*depth+.017),rr+.069,.085,gold,q,n=32)
    if finial:
        cyl('Gilded finial',(0,0,z+h+.07),.166,.289,gold,q,n=24)
        orb('Orb',(0,0,z+h+.258),.212,bright,q,n=16)
def turret(parent,pos,r=1.62,h=7.15,cap=True,flutter=False,seed=1,crest=False,close=False):
    q=root('Turret %02d'%seed,pos,parent)
    tr=random.Random(seed)
    wall=mat('Sandstone | royal','FFE7C2');alt=mat('Bisque','EDC294')
    for z,rad,H,m in [(.292,r+.23,.569,slate),(.688,r+.141,.229,stone),(.905,r+.086,.209,pearl),(h*.5+.358,r,h-.962,wall),(h-2.836,r+.05,.174,pearl),(h-.504,r+.123,.298,pearl),(h-.263,r+.176,.141,gold),(h-.054,r+.257,.285,wall)]:
        cyl('Ashlar ring',(0,0,z),rad,H,m,q,n=32,b=.036)
    if close:
        for row in range(5):
            z=h-3.06-row*.506
            if z<1.:break
            for i in range(7):
                a=(i-3)*27+(row%2)*13
                if tr.random()<.35:
                    box('Patching',(sin(R(a))*r,-cos(R(a))*r,z),(.611,.051,.286),alt,.02,q,(0,0,a))
    for j in range(10):
        a=36*j;b=R(a)
        if j in (0,2,4,6,8):
            e=root('Alcove',(sin(b)*r,-cos(b)*r,h-1.736),q,(0,0,a))
            window(e,(0,0,0),1.241,style!='day' or j==0,True)
        box('Crenel',(sin(b)*(r+.028),-cos(b)*(r+.028),h+.343),(.475*r,.451,.751),wall,.04,q,(0,0,a))
        stud('Shoulder pin',(sin(b)*(r+.028),-cos(b)*(r+.028),h+.757),.157,.135,wall,q,n=12)
    if crest:banner(q,(0,-r-.091,h-3.006),red,2.519,1.301)
    if cap:
        shingled(q,h+.627,r+.291,r*2.103,navy)
        if flutter:flag(q,(0,0,h+.78+r*2.103),1.271,red,seed,True)
    else:
        cyl('Walkway',(0,0,h+.068),r-.087,.161,slate,q)
        if flutter:flag(q,(0,0,h+.13),1.826,red,seed,True)
    return q
def walls(p,x0,x1,y,h=4.5,stairs=False):
    w=x1-x0
    q=root('Curtain wall',((x0+x1)/2,y,0),p)
    wall=mat('Plasterwork','FFDAAC')
    box('Corps',(0,0,h*.5),(w,1.752,h),wall,.042,q)
    for z,d,m in [(.161,.442,stone),(.613,.47,slate),(h-.514,.21,pearl),(h-.226,.123,bronze),(h+.021,.265,cream)]:
        box('Coping',(0,0,z),(w,1.95,d),m,.033,q)
    n=round(w/.92)
    for j in range(n):
        a=box('Merlon',((j-(n-1)/2)*w/n,-.592,h+.411),(.529,.622,.577),pearl,.032,q)
        if j%2==0:stud('Stud',(0,0,.324),.162,.144,pearl,a,n=12)
    for j in range(int(w/2.25)):
        x=2.25*(j-(int(w/2.25)-1)/2)
        window(q,(x,-.894,h-1.954),.982,j%2==1 or style!='day',True)
    return q
def gate(parent,pos,withclock=True):
    q=root('Porta Solaris',pos,parent)
    box('Keep',(0,0,4.376),(8.124,4.05,8.752),pearl,.066,q)
    for x in (-3.7,3.7):
        box('Buttress',(x,-2.009,4.54),(.762,.429,9.09),cream,.055,q)
        banner(q,(x,-2.274,7.658),red,2.619,1.163)
    for i,z in enumerate((.37,5.99,8.35,8.855)):
        box('Rib',(0,0,z),(8.43,4.5,.31 if i!=3 else .461),[stone,cream,bronze,cream][i],.041,q)
    arch(q,(0,-2.17,2.825),5.037,5.65,.283,mat('Ashlar','CB945E'))
    arch(q,(0,-2.35,2.647),4.489,5.323,.229,slate)
    arch(q,(0,-2.501,2.573),4.151,5.15,.227,leather)
    for i in range(9):
        x=(i-4)*.439;h=3.04+sqrt(max(0,1.984**2-x*x))
        box('Door panel',(x,-2.625,h/2),(.399,.098,h),oak,.026,q)
        for z in (.989,2.879):stud('Boss',(x,-2.74,z),.099,.066,gold,q,(90,0,0),16)
    for s in (-1,1):
        for z in (.73,3.224):
            box('Ironwork',(s*1.039,-2.707,z),(1.969,.105,.161),slate,.026,q)
        stud('Handle',(s*.283,-2.792,2.051),.174,.143,gold,q,(90,0,0))
    for i in range(11):
        x=(i-5)*.757;brick('Battlement',(x,-1.879,9.415),(.561,.774,.72),cream,q,1,1,.039,2)
    if withclock:clock(q,(0,-2.43,7.54),.971)
    else:
        for i in range(-3,4):window(q,(i*1.018,-2.052,7.155),1.109,True,True)
    return q
def palace(detail=True,stage=True,lift=None,fall=None,halls=True,banners=True):
    group('12 | Citadel • outer ring')
    q=root('Castle island')
    box('Cliffs',(0,12,-3.876),(44,32,6.561),slate,.276,q)
    box('Parade deck',(0,12,-.384),(44.6,32.47,.752),stone,.108,q)
    box('Gilt piping',(0,12,-.642),(44.85,32.67,.142),gold,.049,q)
    if stage:
        tilefloor(q,(0,1,.019),13,10,1,[mat('Terrace | pearl','F9CDA3'),pearl,cream],.06)
        box('Processional carpet',(0,1,.062),(3.23,10.012,.086),red,.01,q)
        for s in (-1,1):
            box('Velvet braid',(s*1.406,1,.11),(.07,10,.019),gold,.006,q)
            for j in range(8):
                x=(j+.5)*.872*s
                box('Rib',(x,-4.144,-.292),(.845,.321,.504),pearl,.018,q)
            lightpost(q,(s*4.633,-2.58,.012),1.368)
        banner(q,(0,-4.394,-.22),red,2.793,2.141)
    g=gate(q,(0,10.7,0),True)
    pieces=[g]
    for s in (-1,1):
        hut=walls(q,min(s*5.8,s*15.025),max(s*5.8,s*15.025),10.5,5.739)
        pieces.append(hut)
        for j,(x,y,r,h) in enumerate([(5.427,9.806,1.717,9.88),(10.657,13.22,1.955,11.804),(15.694,8.64,1.751,8.669),(8.611,3.242,1.776,5.666),(3.458,15.595,1.427,13.284),(18.085,16.218,1.539,10.824)]):
            if not detail and j in (2,5):continue
            o=turret(q,(s*x,y,0),r,h,j!=3,banners and j in (0,2,3),j*6+s,j in (0,2,3),detail and j==0)
            pieces.append(o)
        if detail:
            for j in range(6):
                tree(q,(s*(10.722+j*1.522),1.834+(j%2)*3.863,0),1.175+(j%3)*.355,j%2)
            for j in range(3):
                house((s*(9.596+4.768*j),20,2.13),5+j,1.4,-8*s,False,q)
        if stage:
            for j in range(2):
                x=s*(3.627+j*2.519);y=3.398+j*2.196
                cyl('Flagstaff',(x,y,3.564),.103,7.11,gold,q,n=16);orb('Finial',(x,y,7.085),.196,bright,q)
                banner(q,(x,y-.012,6.822),red,2.583,1.28)
            if banners:festoon(q,(-8.822,4.301,5.689),(-3.664,3.442,6.705),6,.986) if s==-1 else festoon(q,(3.662,3.442,6.705),(8.822,4.301,5.689),6,.986)
    if halls:
        group('13 | Citadel • the high hall')
        h=root('House of the sun',(0,17.612,0),q)
        box('Lantern tower',(0,0,7.8),(5.758,6.01,15.62),cream,.077,h)
        for j in range(4):
            z=9.985+1.693*j
            box('Band',(0,0,z),(6.002,6.352,.256),[gold,pearl,gold,pearl][j],.04,h)
            for i in range(-2,3):window(h,(1.037*i,-3.044,z+.79),.908,j%2 or style!='day',True)
        for i in range(7):
            w=6.865-.794*i;wedge('Lapis',(0,0,15.987+i*.569),(w,w,w-.759,w-.759,.594),navy if i%2 else azure,h,.048)
        tower=turret(h,(0,0,18.755),1.044,4.251,True,banners,29)
        pieces.append(h)
    if lift:
        a,b=lift
        for j,o in enumerate(pieces):
            t=a+(b-a)*(.17 if j==0 else .65 if j==len(pieces)-1 else .55*((j*7)%13)/13)
            rising(o,t,min(b,t+(b-a)*.38),26 if j==len(pieces)-1 else 18,.018)
    if fall:
        a,b=fall
        for j,o in enumerate(pieces):
            t=a+(b-a)*(.17 if j==0 else .43 if j==len(pieces)-1 else .34*((j*7)%13)/13)
            x,y,z=o.location
            end=min(b,t+(b-a)*.559)
            for u,v in [(0,0),(.18,.014),(.42,.087),(.71,.36),(1,1)]:
                at(o,t+u*(end-t),(x+v*3*(1 if x>0 else -1),y+v*2,z-28*v),(8*v,(-1 if x<0 else 1)*(v**.63)*34,8*v))
    return q

