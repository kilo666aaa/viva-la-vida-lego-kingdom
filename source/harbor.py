"""Vesper Sound | view from inside the city."""
from carrack import *
from air import *
from scenery import lightpost,tree,festoon,flag,banner
from palace import palace,clock,turret
from flight import flock
def pool(half=194,loc=(0,34,0),extent=494):
    group('30 | Cut-glass waterways')
    rng=random.Random(632)
    w=surf('Jade | the sound','107A77' if style=='day' else '195059','water',.18,.275)
    box('Navigable water',(loc[0],loc[1],loc[2]-.576),(half*2,extent*2,1.15),w,.03)
    mats=[mat('Wake'+str(i),h,.265,.25) for i,h in enumerate(['1B8F8C','46ABA2','83CFC2','2A999A','96E4D5'])]
    for t in range(4):
        b=Batch('Broken ripples',loc,rng=t)
        for j in range(135):
            x=rng.uniform(-9.63,9.63);y=rng.uniform(-28,109);z=rng.uniform(-.057,.006)
            w=rng.uniform(.183,1.139)
            b.b((x,y,z),(w,.049,.073),rng.choice(mats),rng.uniform(-11,11))
        o=b.finish()
        for j in range(9):
            at(o,sc.frame_start+duration*j/8,(loc[0]+.193*sin(j+t),loc[1]-.421*j,loc[2]+.022*cos(j+t)))
def bridge(y,h=6,w=10.5,depth=4.8,z0=0,big=False):
    p=root('Viaduct',(0,y,z0))
    b=Batch('Arch | dressed stones')
    rng=b.rng
    # A flattened masonry ring, with individual tapered voussoirs.
    span=w*.611;rise=h-2.093
    for s in (-1,1):
        x=s*(span+w)*.5
        b.b((x,0,(h-2.)*.5),((w-span)+.113,depth,h+1.643),ashlar)
        for j in range(int(h/.45)):
            for k in range(3):
                x=s*(span+.75+1.448*k)
                b.b((x,-depth/2-.06,.45*j+.063),(1.425,.276,.416),rng.choice(granite))
        for dx in (.331,1.147):
            b.b((s*(span+dx),-depth/2,.484*h),(.781,.816,h-.209),warmstone)
        b.b((s*span*1.098,-depth/2,.464), (2.134,1.625,1.433),granite[1])
    for j in range(29):
        a,b0=pi*j/29,pi*(j+.99)/29
        def at0(a,r):return ((span+r)*cos(a),.83+(rise+r)*sin(a))
        shape=[at0(a,0),at0(b0,0),at0(b0,.746),at0(a,.746)]
        b.poly(shape,0,depth+.164,rng.choice(cobble))
        b.poly(shape,-depth/2-.138,.291,limestone if j%3==0 else rng.choice(cobble))
        x,t=at0(a,.667);u,v=at0(b0,.667)
        b.poly([(x,t),(u,v),(u,h+.01),(x,h+.01)],0,depth-.042,rng.choice(granite))
    b.b((0,0,h-.216),(w*2+.422,depth+.508,.445),limestone)
    for s in (-1,1):
        for j in range(39):
            x=(j-19)*w/19
            b.b((x,s*(depth/2+.041),h+.395),(.207,.209,.891),timber if not big else warmstone)
        for k in range(2):
            b.b((0,s*(depth/2+.05),h+.354+k*.535),(w*2+.265,.276,.125),timber if not big else limestone)
        for j in range(7):
            x=(j-3)*w/3
            b.b((x,s*(depth/2+.035),h+.564),(.48,.486,1.139),warmstone)
            b.stud((x,s*(depth/2+.035),h+1.135),.216,.167,brass)
    b.finish(p)
    for i in (-1,1):
        banner(p,(i*span,-depth/2-.616,h+.251),red if i==1 else navy,2.37,1.268)
        lightpost(p,(i*span,-depth/2+.177,h+.1),.959)
    return p
def streetbank(side,begin=-43,end=148):
    s=side;g=random.Random(313+side)
    b=Batch('Quay '+str(s),rng=s+2)
    mid=(end+begin)/2
    b.b((s*29.62,mid,-.344),(39.44,end-begin,4.769),ashlar)
    for j in range(6):
        for k in range(round((end-begin)/1.425)):
            y=begin+k*1.425+(.68 if j%2 else 0)
            b.b((s*9.964,y,.137+j*.341),(.379+g.random()*.082,1.403,.324),g.choice(granite))
    for j in range(round((end-begin)/1.32)):
        y=begin+j*1.32
        b.b((s*9.927,y,2.046),(.667,1.308,.201),g.choice(cobble))
        for k in range(10):b.b((s*(10.569+.661*k),y+.441*(k%2),2.038),(.637,1.281,.122),g.choice(cobble))
        if j%3==0:
            b.stud((s*9.653,y,-.573),.178,3.117,strut)
            b.stud((s*9.653,y,2.412),.214,.157,lead)
        if j%7==0:b.stud((s*10.35,y,2.124),.247,.731,timber)
    b.finish()
    # Arcaded strip and terraces. Lower working street and tall dwellings above.
    y=begin;idx=0
    while y<end:
        w=g.uniform(7.894,10.507)
        floor0=2.031
        x=s*g.uniform(15.935,17.535)
        levels=g.randrange(4,8)
        if -18<y<4:levels+=3
        if y>39:levels+=2
        if not (abs(y+w/2-40)<6 or abs(y+w/2-89)<6):
            facade(idx*19+s*17+91,(x,y+w/2,floor0),-90*s,levels,w,g.uniform(8.113,13.389),1 if y<43 else 0,store=y<55)
        y+=w+g.uniform(.46,1.378);idx+=1
    for j in range(12 if end>106 else 5):
        y=-24+j*13.698
        facade(317+j*11+s,(s*30,y,2),-90*s,g.randrange(7,13),12.665,15.716,0)
    for k in range(13):
        y=-12+k*10.477
        lightpost(None,(s*10.581,y,2.11),1.084)
def distant_palace(loc=(0,203,23),scale=.396):
    from imperial import imperial
    q=imperial(loc,scale,False,True)
    box('King’s hill',(loc[0],loc[1]+10,loc[2]-28),(142,92,26),ashlar,.14)
    return q
def canal():
    group('30 | Harbours')
    pool()
    group('31 | Eastern ward')
    streetbank(1)
    group('32 | Western ward')
    streetbank(-1)
    group('33 | High crossings')
    bridge(39.812,6.22,11.792,4.61)
    bridge(88.531,14.311,14.456,5.731,big=True)
    ship((3.76,19.41,.13),52,.869,silk)
    ship((-3.912,71.427,.08),-24,.695,silkblue,6)
    boat((-5.78,9.42,.187),1.135,91)
    boat((-2.442,-1.556,.151),.912,84)
    boat((6.605,4.811,.105),1.042,95)
    distant_palace()

def occupation():
    from kingdom import prototype
    from cast import Actor
    group('35 | Guild life')
    rng=random.Random(1103);people=[]
    for i,k in enumerate(('builder','gardener','girl','weaver','watch','sailor','florist','child','porter','vendor','merchant','musician','lady','baker')):
        def form(i=i,k=k):
            a=Actor(k);a.face('smile')
            a.pose(head=(-7,3,-6+i%5*3),l=(-26,14,0),r=((-127 if i%5==0 else -29),-14,0),el=(-14,-21),legs=((i%3-1)*13,(1-i%3)*13))
        people.append(prototype('Citizen • '+k,form))
    def ped(i,x,y,z,yaw,walk=0,s=.396):
        scale=s*rng.uniform(.92,1.13)
        q=people[i%len(people)]((x,y,z),scale,yaw)
        phase=rng.uniform(0,TAU);dx,dy=sin(R(yaw)), -cos(R(yaw))
        for j in range(0,duration+8,7):
            d=walk*(j/24-duration/48);t=j*.17+phase
            at(q,sc.frame_start+j,(x+dx*d,y+dy*d,z+(.08*abs(sin(t)) if walk else 0)),(2*sin(t),3.4*sin(t),yaw+9*cos(t*.77)))
        return q
    for s in (-1,1):
        for j in range(32):
            x=s*rng.uniform(10.98,13.72);y=j*1.389-11+rng.uniform(-.346,.346)
            ped(j+(4 if s==1 else 0),x,y,2.106,s*90+rng.randrange(-34,35))
        for j in range(25):
            y=j*2.38+3.37
            if 34<y<46:continue
            ped(3*j+s,s*(11.3+1.245*(j%2)),y,2.103,0 if j%2 else 180,rng.uniform(.639,1.281))
    for n,y,h,wd in [(17,39.81,6.21,10.65),(18,88.53,14.308,11.95)]:
        for i in range(n):
            ped(i+1,-wd+i*2*wd/n,y+rng.uniform(-1.424,1.471),h,(-90 if i%2 else 90),.873 if i%4 else 0)
    return people
def guild_sign(x,y,z,s,k,width,ht):
    b=Batch('Trade | '+str(k),(x,y,z),-s*9,k)
    col=[silk,silkblue,teal,wine,leaf][k%5];w=width;h=ht
    b.b((s*w*.462,0,h*.653),(w*2.333,.164,.167),strut)
    b.rod((s*w*1.649,0,h*.65),(s*w*1.649,0,h*1.203),.113,timber)
    b.beam((s*w*1.661,0,h*1.041),(-s*w*.276,0,h*.657),.123,timber)
    for a in (-1,1):
        b.rod((a*w*.335,0,h*.654),(a*w*.335,0,h*.494),.045,lead)
        b.b((a*w*.451,-.026,0),(.118,.184,h),brass)
    b.poly([(-w*.5,h*.5),(w*.5,h*.5),(w*.5,-h*.34),(0,-h*.597),(-w*.5,-h*.34)],0,.137,col)
    for a in (-1,1):
        b.beam((a*w*.462,-.106,-h*.331),(0,-.106,-h*.569),.124,bright)
        for j in range(6):
            b.rod((a*w*.434,-.107,-h*.282+j*h*.143),(a*w*.434,-.178,-h*.282+j*h*.143),.061,bright,8)
    if k%3==0:
        b.star((0,-.177,.015*h),w*.366,bright,8,.542)
        b.rod((0,-.178,h*.015),(0,-.214,h*.015),w*.163,wine,16)
        b.star((0,-.24,h*.015),w*.144,linen,4,.7)
    elif k%3==1:
        b.poly([(w*X,h*Z) for X,Z in [(-.408,.087),(-.183,.196),(.093,.189),(.236,.101),(.369,.182),(.358,-.128),(.197,-.018),(-.139,-.093),(-.347,.016)]],-.156,.124,bright)
        b.rod((-.21*w,-.236,.104*h),(-.21*w,-.271,.104*h),.092,lead)
        for i in range(3):
            for j in range(6):
                b.beam(((j-3)*w*.116,-.192,h*(-.136-i*.045+.023*(j%2))),((j-2)*w*.116,-.192,h*(-.136-i*.045+.023*((j+1)%2))),.052,linen)
    else:
        b.poly([(w*X,h*Z) for X,Z in [(-.33,.198),(-.162,.104),(0,.291),(.174,.105),(.341,.192),(.271,-.071),(-.26,-.071)]],-.168,.104,bright)
        b.star((0,-.238,h*.028),w*.118,gem,4,.57)
        for j in (-1,0,1):b.star((w*j*.196,-.184,-h*.186),.127,bright,4)
    o=b.finish()
    for j in range(12):
        f=sc.frame_start+duration*j/11
        at(o,f,rot=(2*sin(f*.072+k),0,-s*9+3.4*cos(f*.039+k)))
    return o
def wharf():
    group('34 | Pulley blocks, heraldry, chandlery')
    b=Batch('Working waterfront',rng=8771);rng=b.rng
    for s in (-1,1):
        for j in range(18):
            y=-8.7+2.36*j
            if j%3==1:continue
            x=s*(10.89+rng.uniform(-.118,.248))
            if j%2==0:barrel(b,(x,y,2.121),rng.uniform(.637,1.286))
            if j%3==0:
                crates(b,(s*10.989,y+.851,2.107),.84)
                crates(b,(s*10.983,y+.851,2.972),.576)
            if j%4==2:
                for k in range(4):bunch(b,x,y+.082,2.664+k*.383,2.81)
        # dock ladders, ropes, iron moorings
        for y in (6.666,21.273,28.713,55.94,78.456):
            for j in (-1,1):
                b.rod((s*9.422,y+j*.366,.193),(s*9.422,y+j*.366,2.487),.057,lead)
            for k in range(7):
                b.rod((s*9.418,y-.368,.416+k*.316),(s*9.418,y+.368,.416+k*.316),.054,timber)
        # Rich exterior details on the side returns above the shops
        for j in range(16):
            y=-10+j*6.715
            for z in (6.136,10.377,15.122):
                b.rope((s*15.983,y,z),(s*15.953,y+6.743,z-.114),.746,.032,tobacco)
            if j%3==0:
                tree(None,(s*12.97,y,2.118),1.361,1)
        # Bridges are connected by lateral stone steps. Quays have a second, higher street.
        for y,ht in [(39.81,6.22),(88.53,14.312)]:
            n=int((ht-2.102)/.233)
            for j in range(n):
                x=s*(11.187+(j+.5)*.314);z=ht-(j+.5)*(ht-2.102)/n
                b.b((x,y,(z+1.97)*.5),(.334,4.686,z-1.97),rng.choice(granite))
        for y,z in [(53,18.73),(82,25.39),(113,19.803)]:
            b.b((s*14.534,y,z),(.35,.441,5.518),timber)
        # Ornamental towers in the guild quarter.
        for j,(x,y,h) in enumerate([(19.55,37.46,21.53),(22.41,91.39,35.571),(29.715,121.44,42.066)]):
            q=turret(None,(s*x,y,2.11),1.27,h/3.7,True,True,j+2,True)
            q.scale=(3.81,)*3
    for x,y,z,s,k,w,h in [(-12.036,-3.456,16.872,-1,0,4.906,7.25),(12.54,.954,18.252,1,1,3.451,5.813),(12.118,13.456,11.43,1,2,3.608,5.675),(-12.441,23.823,11.851,-1,4,2.635,4.673),(-11.841,54.667,18.728,-1,3,4.1,7.1),(11.533,64.11,17.776,1,5,3.897,6.451)]:
        guild_sign(x,y,z,s,k,w,h)
    for z,y in [(24.71,11.413),(17.818,28.317),(20.375,61.822),(27.281,106.899)]:
        festoon(None,(-15.045,y-3.14,z+2.743),(15.491,y+6.182,z),27,3.939,y<20)
        b.rope((-16.371,y-3,z+2.94),(16.782,y+6.198,z+.252),3.616,.048)
    # Two quay cranes with diagonal braces, chains and cargo.
    for s,y in [(-1,15.737),(1,30.073)]:
        x=s*10.509
        b.b((x,y,6.447),(.49,.616,8.793),timber)
        for z in (2.27,5.549,9.757,10.671):b.b((x,y,z),(.647,.761,.251),lead)
        b.beam((x+s*1.117,y,9.286),(x-s*4.139,y,11.536),.378,timber)
        b.beam((x,y,5.201),(x-s*3.281,y,11.041),.306,timber)
        b.rod((x-s*3.74,y-.419,11.206),(x-s*3.74,y+.419,11.206),.389,brass,16)
        b.rod((x-s*3.77,y,11.241),(x-s*3.77,y,6.396),.058,strut)
        for xd in (-1,1):
            b.rod((x-s*3.77,y,6.446),(x-s*3.77+xd*.663,y,5.516),.036,tobacco)
        crates(b,(x-s*3.77,y,4.232),1.29)
    # The base of the palace is multiple buildings deep, not a backdrop.
    for j in range(11):
        x=(j-5)*9.184
        facade(192+j,(x,137+abs(x)*.236,1.44),0,4+j%3,8.879,8.446,0)
    b.finish()
    flock((-16,34,27),(17,54,33),7,1.45,14)
    flock((19,98,47),(-31,129,34),14,2.063,12)

