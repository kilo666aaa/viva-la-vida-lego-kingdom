"""Six bells across the river. The piece stays in one pair of hands at a time."""
from assent import *
from scenery import festoon,lightpost,flag
from arcane import phial,luminous
BAYS=[-6.632,-3.316,0,3.316,6.632]
NAMES=('builder','baker','chemist','florist','knight')
TIMES=(4528,4559,4591,4622,4653)
def relay_actor(j,loc,first,last,tempo=31.31):
    k=NAMES[j]
    if k=='chemist':a=apothecary(loc,0)
    elif k=='knight':a=knight(Actor('guard',loc,0),1)
    else:a=Actor(k,loc,0)
    a.face('smile' if j in (0,1,3) else 'line')
    pivot=TIMES[j]
    side=1 if j%2 else -1
    # Motion overlaps the next beat. Look toward the giver, cushion the weight, look ahead.
    beats=[
      (-51,dict(head=(-4,side*3,-24),torso=(2,1,-5),l=(-24,15,-2),r=(-21,-13,2),el=(-11,-14),brow=11)),
      (-34,dict(head=(3,-side*3,-39),torso=(4,3,-10),l=(-38,11,-4),r=(-19,-11,-1),el=(-18,-17),brow=13)),
      (-23,dict(head=(9,2,-23),torso=(4,2,-14),l=(-53,7,-4),r=(-28,-13,-5),el=(-21,-17),brow=8)),
      (-16,dict(head=(14,-4,-14),torso=(6,2,-11),l=(-65.5,1.67,-4.33),r=(-39,-11,-2),el=(-23.7,-19),brow=11,grip=(14,0))),
      (-11,dict(head=(18,2,-12),torso=(8,-2,-9),l=(-57,-1,1),r=(-47,-3,-6),el=(-21,-24),brow=6)),
      (-5,dict(head=(13,side*6,-1),torso=(4,-1,-5),l=(-63,-2,13),r=(-60,2,-16),el=(-26,-21),brow=8,grip=(8,0))),
      (0,dict(head=(10,side*3,12),torso=(3,0,0),l=(-62.1,-2.9,24),r=(-62,3,-24),el=(-24.47,-25),brow=12,grip=(0,0))),
      (6,dict(head=(1,side*2,26),torso=(4,2,7),l=(-53,-1,17),r=(-66,4,-14),el=(-26,-23),brow=11,grip=(0,-9))),
      (11,dict(head=(7,-side*4,24),torso=(6,1,11),l=(-44,4,5),r=(-69,-1,-2),el=(-19,-20),brow=7)),
      (16,dict(head=(11,-2,12),torso=(4,-2,13),l=(-32,9,3),r=(-67.59,-1.27,2.1),el=(-13,-17.55),brow=11,grip=(0,-17))),
      (22,dict(head=(8,-3,27),torso=(2,-2,16),l=(-22,14,1),r=(-56,-4,-2),el=(-17,-23),brow=13,grip=(0,-9))),
      (34,dict(head=(2,3,37),torso=(1,3,9),l=(-16,11,0),r=(-24,-11,4),el=(-11,-21),brow=4,grip=(0,0))),
      (45,dict(head=(4,side*6,-16),torso=(1,2,-3),l=(-28,14,0),r=(-17,-14,1),brow=9)),
      (56,dict(head=(1,-4,-37),torso=(3,1,-8),l=(-41,11,-5),r=(-12,-11,-1),brow=8)),
      (131,dict(head=(-13,4,26),torso=(-1,2,4),l=(-27,14,-1),r=(-92,-27,2),brow=11))]
    if j==0:
        beats=[(-16,dict(OFFER,grip=(0,0))),(-11,dict(head=(14,1,-6),torso=(4,-1,-7),l=(-60,-3,1),r=(-47,-3,-6),el=(-24,-25),brow=6))]+beats[5:]
    if j==4:
        beats=beats[:7]+[
          (6,dict(head=(-9,-3,8),torso=(-3,-4,-4),r=(-63,4,-18),l=(-51,3,13),brow=5,el=(-17,-29))),
          (11,dict(head=(-3,-4,4),torso=(10,3,2),r=(-49,1,-14),l=(-33,7,-1),el=(-17,-22),brow=-9,legs=(9,-7))),
          (15,dict(head=(-13,1,7),torso=(-5,-2,4),r=(-86,-2,-8),l=(-19,17,-2),el=(-16,-21),brow=-4,legs=(-6,4))),
          (20,dict(head=(-19,3,9),torso=(-12,-3,6),r=(-139,-9,9),l=(-23,22,5),el=(-17,-17),brow=10,legs=(-9,6))),
          (26,dict(head=(-22,4,13),torso=(-4,-2,8),r=(-120,-17,1),l=(-16,14,-2),el=(-11,-16),brow=14,legs=(-6,3)))]
    bs=[(pivot+t,state) for t,state in beats]
    moods=[(pivot-27,'gasp'),(pivot-18,'line'),(pivot-3,'smile'),(pivot+23,'gasp'),(pivot+35,'smile')]
    if j==0:moods=[(4539,'gasp'),(4550,'smile')]
    if j==2:moods=[(4568,'gasp'),(4579,'line'),(4593,'smile'),(4621,'line')]
    if j==3:moods=[(4601,'line'),(4613,'smile'),(4621,'gasp'),(4631,'smile')]
    perform(a,bs,moods,[pivot-30,pivot-9+(j%3)*2,pivot+25+j,pivot+46+j],.563,.914*j,first,last,stride=2)
    return a

def pass_tile(cast):
    # A single object throughout. Its contact point slides from the left claw to the right.
    p=tribute()
    g={}
    for f in range(4512,4679):
        sc.frame_set(f)
        hands=[]
        for j,a in enumerate(cast):
            l=a.hands[-1].matrix_world.translation
            r=a.hands[1].matrix_world.translation
            t=f-TIMES[j]
            q=(l+V((.388,-.099,.207))).lerp(r+V((-.387,-.095,.207)),ease(t,-4,4))
            if j==4:
                q.x+=.288*ease(t,3,13);q.y-=.116*ease(t,7,14)
            hands.append(q)
        master=hands[0]
        for j in range(1,5):
            cross=.5*(TIMES[j-1]+TIMES[j])
            master=master.lerp(hands[j],ease(f,cross-3,cross+3))
        g[f]=master
    launch=4669;p0=g[launch].copy()
    def fly(f):
        if f<=launch:return g[max(4512,int(f))]
        t=(f-launch)/24
        return p0+V((2.941*t,-5.66*t,15.715*t-9.81*t*t))
    for f in range(4512,4681):
        u=f-4512
        ang=(4.87+4.342*sin(.211*u),-2+7.217*sin(.201*u),1.246+9.312*sin(.201*u+.114))
        if f>launch:ang=lerp(ang,(31,-113,36.6),sat((f-launch)/10))
        at(p,f,fly(f),ang)
    trail(4547,4677,fly,128,851,.186,14)
    return p,fly

def tribute_street():
    g=random.Random(1974)
    vista('dawn',7,148,.668,(-.724,.55,.433),4.337,5.72)
    promenade(False,False,False,False)
    light('Blue wildflowers',(-5.411,-5.661,6.118),(-4.514,.07,2.354),617,'A0E6FF',4.217)
    light('From the sea',(4.518,-6.749,5.426),(3.55,.558,2.364),887,'D7F5FF',5.786)
    light('The sun over the smithy',(-5.95,4.661,7.983),(-4.01,.488,3.22),1481,'FFBF6C',4.478)
    light('Behind the fountain',(6.213,3.798,7.013),(5.66,.135,3.513),1473,'FFBD71',4.196)
    group('14 | Our city wakes')
    for j,s in enumerate((-1,1)):
        x=8.974*s
        banner(None,(x,2.7,7.838),teal if s>0 else silk,3.314,1.945)
        cyl('Mast',(x,2.814,4.14),.102,8.37,plated,n=20,b=.214)
        orb('Mast | finial',(x,2.814,8.414),.201,edge,n=16)
        flag(None,(s*7.919,9.55,8.202),1.44,teal if j else silk,j)
        lightpost(None,(s*8.859,1.164,.021),1.211)
    for j in range(8):
        x=-8.311+j*2.467;y=5.7+.44*sin(j*4.224)
        if j in [2,5,6]:continue
        o=root('A basket for the rubble',(x,y,0),rot=(0,0,7*sin(j)))
        for i in range(4):box('Cooper’s slat',(0,0,.216+.253*i),(2.086,1.211,.232),planks[(i+j)%len(planks)],.024,o)
        for s in [-1,1]:
            for y0 in [-.61,.61]:box('Brace',(s*.869,y0,.598),(.11,.06,1.169),strut,.021,o,(0,s*8,0))
        for i in range(11):
            co=g.choice([gold,porcelain,bronze,blues[1],gold,stone])
            brick('Salvage',(g.uniform(-.75,.75),g.uniform(-.41,.41),1.169+i*.071),(.578,.286,.214),co,o,2,1,.021).rotation_euler=tuple(map(R,(g.uniform(-11,11),g.uniform(-21,21),g.randrange(180))))
    group('20 | Side streets')
    for i,(role,x,y,endx,endy) in enumerate([('worker',-6.324,8.127,4.617,8.236),('weaver',6.417,10.811,-6.623,10.915),('guard',1.016,13.773,6.442,13.834),('porter',-5.178,17.87,4.543,14.231),('girl',-6.763,4.111,-5.386,4.126),('gardener',4.931,4.215,4.73,4.143),('mother',-3.187,6.396,-3.014,6.538),('watch',2.147,6.317,2.111,6.596),('boy',-1.831,4.662,-.264,4.732),('lady',1.036,20.717,1.631,24.924)]):
        a=Actor('vendor' if role=='worker' else role,(x,y,.023),(-1 if x>endx else 1)*(72 if i<4 else 13),.96)
        a.face('smile')
        if i<4:
            walking(a,4512-12*i,4680+5*i,(endx,endy,.023),look=(-4,1,21 if x>endx else -21),carry=((-52,8,1),(-54,-7,-2)),blinks=(4549+i*7,4620+i*6))
            o=root('Building materials',(0,-1.244,1.01),a.torso)
            for n in range(4):brick('A gift',(.113*sin(i+n),0,.33*n),(1.913,.713,.301),[granite[0],plated,silkblue,edge][n],o,4,1)
        else:
            a.wave(4512,4679,i*.617,.735,-1 if i%2==0 else 1)
            for f in (4529+i*8,4613+i*2):a.blink(f)
    group('31 | Aerial relay')
    for i in range(86):
        m=g.choice([bright,edge,plated,porcelain,silkblue,amber]);z=g.uniform(5.756,12.133);y=g.uniform(4.23,15.616)
        w=g.uniform(.381,1.04);b=brick('From the court',(-15,y,z),(w,.489*w,.413*w),m,nx=2,b=.022)
        t=g.uniform(4441,4676);d=g.uniform(68,169)
        for j in range(8):
            v=j/7
            at(b,t+d*v,(-15+30*v,y+1.37*sin(3.72*v),z+1.021*sin(8*v+i)),(i*4+v*67,i*189+v*208,151*v+i*3.12))
    dust(146,10,6,9,.025,(0,1.62,0),True)

