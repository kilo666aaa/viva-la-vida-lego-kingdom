"""Vesper rises toward the palace in three terraces. The large square faces the sea."""
from honour import *
from acting import *
from alchemy import aurify,trail,flowring
from arcane import luminary
def gildedhand(a):
    for h in (a.arms[1],a.fore[1],a.hands[1]):
        for o in h.children:
            if o.type!='MESH' or not o.material_slots:continue
            m=o.material_slots[0].material
            if m and m not in (edge,bright,bronze):
                o.material_slots[0].link='OBJECT';o.material_slots[0].material=plated
def lower_square(detail=True):
    group('46 | The square • below the palace')
    g=random.Random(142)
    for s in (-1,1):
        for j in range(10):
            x=s*(17.192+j*15.77);y=-83.466-abs(j-2)*2.91
            q=facade(194+j*27+s*4,(x,y,-10.755),180+s*3.65,4+j%3,7.51,9.044,1 if j<4 else 0,store=j<4)
            q.scale=(2.016,)*3
            if j%2==0:
                t=facade(485+j*31+s,(x,-122.423,-10.712),180-s*6.561,5+(j+1)%4,9.318,10.831,0,store=False)
                t.scale=(3.167,)*3
        for x,y in [(57,-82),(94,-116),(24,-125),(134,-96)]:
            pinnacle(None,s*x,y,-11,6.1,42+g.uniform(1.741,17.994),37,False,1.421,True)
        for j in range(4):
            y=-56.118-6.273*j
            guild_sign(s*(14.009+9.76*j),y,2.15+j*1.952,s,3+j,3.117+j*.327,6.172+j*.931)
        for j in range(12):
            x=s*(10.516+j*6.342)
            lightpost(None,(x,-77.411,-10.627),1.621)
        if detail:
            for y in (-71,-96):
                festoon(None,(s*91.67,y,11.214),(s*11.227,y-1.11,8.379),43,4.14,True)
    # Channel reaching the coast beyond the stairs
    b=Batch('Harbour road')
    for j in range(10):
        d=11.884
        b.b((0,-92.03-j*11.626,-11.026),(19.76,d,.63),cobble[j%6])
    b.finish()
    for j,y in enumerate((-78.104,-105.067,-134.162)):
        festoon(None,(-41,y,12.678+2.16*j),(41,y-2.3,12.28+2.34*j),45,4.18,j==1)
    ship((0,-151.817,-12.617),22,1.821,silk,8)
    b=Batch('Thyme | gardens')
    for i in range(52):
        x=g.choice([-1,1])*g.uniform(24,139);y=g.uniform(-143,-84)
        deciduous(b,x,y,-10.695,g.uniform(8.739,15.146),g,False,i%2)
    b.finish()
def child_dragon(a,s=-1):
    p=root('Whistling dragon | paper toy',(0,-.087,-.401),a.hands[s],(0,7,0))
    p.scale=(.819,)*3
    cyl('Reed',(0,0,-.326),.045,.993,tobacco,p,n=10)
    # At rest in a raised fist the reed points up.
    q=root('Tiny Vael',(0,0,-.902),p,(180,-17,0))
    box('Body',(0,0,0),(.764,.311,.312),teal,.069,q)
    box('Head',(-.446,-.007,.194),(.326,.369,.369),leaf,.056,q)
    prism('Honey bill',(-.594,-.007,.172),[(.047,.067),(-.072,.063),(-.134,.011),(-.069,-.053),(.046,-.049)],.221,skin,q,.015)
    for side in (-1,1):
        from kingfisher import button
        button(q,-.493,.187-.007*side,.233,side,-1)
        wedge('Wings',(0,side*.297,.184),(.399,.087,.792,.079,.511),silk,q,.023,(-28*side,-12,0))
    prism('Feather tail',(0,0,0),[(.35,.14),(.351,-.06),(.742,.083),(.942,.345)],.183,leaf,q,.025)
    return p
def baby(parent):
    q=root('Baby in a sling',(0,-.802,.887),parent.torso,(9,4,0))
    lathe('Papoose',(0,0,-.086),[(.21,-.531),(.381,-.391),(.439,.126),(.463,.212)],teal,q,24)
    orb('Coif',(0,0,.252),.434,cream,q)
    cyl('Baby face',(0,-.324,.276),.291,.299,sun,q,(90,0,0),24,.047)
    for s in (-1,1):
        cyl('Eyes',(.094*s,-.489,.313),.033,.019,ink,q,(90,0,0),12)
        orb('Little hand',(.316*s,-.218,.074),.107,sun,q)
    cyl('Dummy',(0,-.489,.189),.064,.033,coral,q,(90,0,0),14)
    for i in range(sc.frame_start,sc.frame_end+4,4):at(q,i,rot=(11+4*sin(i*.142),7*sin(i*.167),3*cos(i*.174)))
    return q
def cheer(a,t,phase=0,quiet=False):
    st=sc.frame_start;en=sc.frame_end
    a.face('smile')
    T=min(en-24,max(st+6,t))
    for f in range(st,en+3,3):
        v=(f-T)*.164+phase;u=ease(f,T-6,T+7)
        x=max(0.,sin(v))**2
        dx=3.377*cos(.734*v)
        angular=15*sin(v) if quiet else 25*cos(v-2)
        h=-11-6*abs(sin(v))+.67*dx
        shoulder=-19+u*((-41 if quiet else -109)+angular)
        a.pose(f,pos=(a.pos[0]+.037*dx,a.pos[1],a.pos[2]+(.016 if quiet else .152)*x*u),yaw=a.angle+6*cos(v*.817),torso=(-5*u+1.497*sin(v),2*dx,4*sin(v-1.22)),head=(h,-dx,11*cos(v*.617)),l=(shoulder,-24*u if not quiet else 11+11*u,1),r=(-27-79*u+18*sin(v-.81) if not quiet else -17,20*u if not quiet else -15,2),el=(-13-12*sin(v)**2,-11-18*cos(v)**2),brow=7*u,legs=(3.2*x,-1.9*x))
    a.face('gasp',T+2);a.face('smile',T+17)
    a.blink(T-6)
def admiring_crowd():
    group('45 | Bread for everyone')
    z=-10.481
    light('Sun through the alley', (6.5,-45.04,-2.06),(0,-53.31,-7.634),2275,'FFDEB7',5.3)
    light('Sea bounce',(-8.071,-47.135,-6.44),(.5,-53.4,-7.41),1323,'C8EEFF',6.143)
    light('Crowd glint',(-2.731,-57.3,-3.612),(.81,-53.8,-7.17),2511,'FFDC85',4.577)
    for i,(r,x,y,ang) in enumerate([('florist',6.307,-54.61,179),('baker',3.53,-53.342,186),('girl',1.197,-52.879,187),('mother',-1.047,-53.268,171),('sailor',-3.88,-53.946,162),('boy',-5.972,-52.544,181),('merchant',-7.85,-55.246,173),('gardener',-1.965,-57.162,169),('runner',1.065,-58.494,193),('weaver',4.027,-57.312,159),('porter',7.114,-58.027,186)]):
        a=Actor(r,(x,y,z-(.185 if abs(x)>6.16 else 0.)),ang)
        if r=='mother':
            baby(a)
            for f in range(sc.frame_start,sc.frame_end+4,4):
                t=(f-sc.frame_start)*.136
                a.pose(f,head=(11+18*cos(t*.732),6*sin(t),-19-13*cos(t)),torso=(2,3*sin(t*.872),6*cos(t)),r=(-36,2,7),l=(-34,-1,-6),brow=6,el=(-20,-18))
            a.face('smile');a.blink(F(121))
        else:cheer(a,F(119)+int(6*sin(i*1.33)),i*2.54,i in (0,4,9))
        if r=='girl':child_dragon(a,-1)
        if r=='baker':
            p=root('Baguette',(0,-.21,-.244),a.hands[-1],(9,-19,0))
            orb('Crust',(0,0,-.261),.264,oak,p,(1,1,3.263))
            for j in range(4):box('Slit',(.026,-.251,-.53+.216*j),(.317,.036,.068),pearl,.021,p,(0,17,0))
def confetti(center,radius,height,n,first,last,seed=219):
    group('60 | Festivals')
    rng=random.Random(seed)
    for i in range(n):
        p=V((center[0]+rng.uniform(-radius,radius),center[1]+rng.uniform(-.5*radius,.5*radius),center[2]+rng.uniform(height*.722,height*1.21)))
        t=rng.randint(first-41,last-18);d=rng.randint(45,103);scat=rng.uniform(.58,1.684)
        o=box('Silk confetti',(0,0,0),(.153*scat,.023,.369*scat),rng.choice([edge,plated,red,silk,teal,cream,linen,azure]),.013,seg=2)
        for j in range(10):
            u=j/9;v=sin(u*17+i)
            at(o,t+d*u,p+V((scat*3.65*u+v*.321,scat*(-1+j*.15)+.36*sin(7*u),-height*(u*.8+u*u*.2))),(i*51+362*u,v*32+201*u,157*u+i*13),min(1,9*u,6*(1-u)))

