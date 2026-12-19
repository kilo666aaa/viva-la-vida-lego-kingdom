"""All the palace can give. Deconstruct the chair itself and track the Queen's turquoise tile."""
from ransom import *
from regency import bluegold,smoke,golden,hot,plated,porcelain,silkblue,kingred
from imperial import disc,banding,shaft
from arcane import apothecary,conjurer
from highvale import staff_pose
from cast import beacon
from honour import knight
sea=mat('Verdigris | the queen’s signet','1BC3B5',.418,.223,.293)
creamgold=mat('Hammered gold | lacing','FFE19A',.56,.239)
def tribute(loc=(0,0,0),s=1):
    p=root('Gift | nine pieces from the diadem',loc)
    b=brick('The queen’s bond',(0,0,0),(.976,.489,.389),gold,p,nx=2,b=.041,seg=4)
    for side in (-1,1):
        for z in [-.121,.12]:box('Filigree | line',(.326*side,-.249,z),(.196,.014,.021),creamgold,.006,p)
        for j in range(3):
            cyl('Seed pearls',((.236+.077*j)*side,-.254,.016),.027 if j!=1 else .041,.026,teal if j!=1 else creamgold,p,(90,0,0),16,b=.005)
    star('Morning star | bezel',(0,-.252,.0),.191,bronze,p,8,.614,.037)
    star('Morning star | gold',(0,-.271,.0),.168,creamgold,p,8,.561,.032)
    lathe('The turquoise', (0,-.316,0),[(.087,-.038),(.095,-.009),(.061,.039)],sea,p,10,(90,0,0),False)
    # Open anti-stud pattern and the double leaf on the reverse are seen as it tumbles.
    for side in (-1,1):
        cyl('Anti-stud | rim',(side*.242,.0,-.201),.163,.024,creamgold,p,n=28,b=.007)
        cyl('Anti-stud | recess',(side*.242,.0,-.216),.122,.01,bronze,p,n=28,b=.004)
        cyl('Stop',(side*.242,.0,-.222),.058,.011,gold,p,n=24,b=.003)
        box('Recessed end',(side*.486,.0,.0),(.014,.331,.251),bronze,.006,p)
        box('End plate',(side*.496,.0,.0),(.012,.283,.202),gold,.005,p)
        cyl('Hallmark',(side*.51,.0,.0),.061,.024,sea,p,(0,90,0),20,b=.004)
        star('Willow mark',(side*.252,.248,0),.138,creamgold,p,4,.456,.026)
    star('The Queen’s badge',(0,.249,.0),.174,bronze,p,6,.533,.038)
    cyl('The Queen’s badge',(0,.27,0),.088,.033,sea,p,(90,0,0),16)
    p.scale=(s,)*3
    return p
def diadem(a):
    sc.frame_set(4345)
    q=root('The diadem comes off')
    xyz=(0,0,.994)
    parts=[u for u in a.head.children if u.name.startswith('Tiara')]
    assert len(parts)==8
    for u in parts:
        u.parent=q;u.location-=V(xyz)
    h0=[]
    for f in range(4344,4381):
        sc.frame_set(f)
        B=a.head.matrix_world
        h=B@V(xyz);e=tuple(map(math.degrees,B.to_euler()))
        h0.append((f,h,e));at(q,f,h,e)
    m=h0[-1]
    # Leave a clear arc above the swept hair, then descend to the offered hands.
    poses=[m,(4385,m[1]+V((.016,-.073,.46)),(-4.421,4.731,3.127)),
       (4390,(.154,2.74,5.47),(6,-4,7)),(4398,(.057,1.306,4.918),(9.764,-9.58,8.486)),
       (4406,(-.037,1.141,3.382),(7.17,-5.158,9.776)),
       (4414,(-.068,1.711,2.536),(-3.93,.995,2.18)),(4421,(-.077,1.669,2.632),(-4.149,1.242,2.513)),
       (4430,(-.433,1.196,3.381),(-3.76,1.319,-7.687)),(4440,(-.328,1.311,5.039),(11.45,3.681,30.531)),
       (4448,(.516,2.791,6.388),(34.75,-7.166,119.382)),(4451,(.667,2.94,6.663),(42,1.622,166.39))]
    for f in range(4381,4453):
        x,r=interp(f,[(u,(v,w)) for u,v,w in poses]);at(q,f,x,r,max(.0001,1-ease(f,4442,4451)))
    return q
def unseat(chair):
    # Keep the exact dimensions, profile, and final tilt from the storm.
    group('17 | The price of the river')
    for o in chair.children:o.hide_render=True;o.hide_viewport=True
    b=Batch('What remains of the seat')
    for z,w,d,h,col in [(.236,5.05,3.2,.496,smoke),(.581,4.79,3.006,.244,plated),(.856,4.47,2.831,.32,porcelain),(1.19,4.11,2.867,.36,plated),(1.489,3.808,2.715,.371,kingred)]:
        b.b((0,0,z),(w,d,h),col)
    for s in (-1,1):
        x=s*1.88
        for y in (-1.061,1.068):shaft(b,x,y,.393,.213,2.259,True,plated)
        b.b((x,0,2.477),(.833,3.168,.389),plated)
        b.stud((x,-1.104,2.57),.292,.312,bright)
        b.b((x,1.12,1.733),(.27,.872,2.195),bronze)
    b.finish(chair)
    crest=Batch('Sunwheel')
    crest.star((0,0,0),1.524,edge,12,.484)
    disc(crest,0,-.033,0,.789,.239,bluegold)
    disc(crest,0,-.23,0,.586,.201,golden)
    crest.star((0,-.36,0),.445,gem,6,.683)
    r=crest.finish(chair)
    for f,xyz,rot,s in [(4344,(0,.421,5.634),(0,0,0),1),(4427,(0,.421,5.634),(0,0,0),1),(4434,(0,.091,5.689),(0,8,0),1),(4446,(.421,-.167,6.21),(-5,90,1),1),(4457,(1.347,-.723,6.837),(2,216,14),.883),(4467,(2.417,-1.118,7.653),(16,357,21),.249),(4473,(2.683,-1.235,8.163),(8,442,84),.00001)]:at(r,f,xyz,rot,s)
    # The individual uprights and their enamel fronts become loose two-stud bricks.
    tiles=[]
    g=random.Random(93423)
    for j in range(-5,6):
        x=j*.377;h=7.98-.433*abs(j)
        count=round((h-1.049)/.746)
        edge0=1.583
        dz=(h+.551-edge0)/count
        for i in range(count):
            p=root('Riser %02d | %02d'%(j+5,i),(x,1.029,edge0+dz*(i+.5)),chair)
            box('Upright | gold',(0,0,0),(.372,.706,dz-.009),plated,.023,p)
            box('Upright | lapis',(0,-.327,.0),(.313,.147,dz-.055),silkblue,.02,p)
            for s in (-1,1):cyl('Nacre stud',(0,s*.163,.5*dz),.097,.136,edge,p,n=14,b=.011)
            if i==count-1:
                cyl('Cap',(0,0,dz*.5+.059),.273,.118,gold,p,n=12)
                lathe('Point',(0,0,dz*.5+.09),[(.304,0),(.022,.815)],edge,p,8,smooth_faces=False)
            if i or j%2:
                t=4429+int(abs(j)*1.932+4.11*(count-1-i)+g.uniform(-2,3))
                tiles.append((p,t,j,i))
    sc.frame_set(4420)
    for n,(o,f0,j,i) in enumerate(tiles):
        start,r0,s=world_pose(o);o.parent=None
        side=(1 if (j>0 or j==0 and i%2) else -1)
        a=n*2.991
        v0=V((side*(2.91+1.53*cos(a)),g.uniform(-1.38,.27),g.uniform(1.22,3.43)))
        p2=V((side*g.uniform(4.57,9.41)+.8*cos(a),3.92+g.uniform(-1.946,1.342),g.uniform(6.831,12.62)))
        p3=V((side*g.uniform(7.97,13.43),-9.667,6.37+g.uniform(-2.,5.5)))
        startrot=V(r0);w=V((g.uniform(-181,174),side*g.uniform(89,539),g.uniform(-214,260)))
        dt=g.uniform(39,65)
        for q in range(14):
            u=q/13;v=u**1.459;z=1-v
            p=start*z**3+(start+v0)*3*v*z**2+p2*3*v*v*z+p3*v**3
            at(o,f0+u*dt,p,startrot+w*v)
    return r
DONA=(3.348,2.297,.034)
FACE=-17.26
OFFER=dict(head=(12,3,-12),torso=(5,1,-5),l=(-55.61,-3,1),r=(-47,4,-3),el=(-27,-34),legs=(0,0),brow=11)
def draw_gift(a):
    group('44 | One turquoise tile')
    p=tribute()
    end=V(point_at(a.hands[-1],4506))+V((.378,-.086,.211))
    path=[(4440,(.317,2.378,5.32)),(4448,(.542,2.799,6.418)),(4457,(.916,3.468,7.283)),(4464,(1.572,3.893,7.525)),(4473,(1.831,3.272,6.318)),(4483,(1.862,1.953,4.347)),(4493,(2.077,1.334,2.726)),(4503,tuple(end))]
    ang=[(4440,(8,-45,-126)),(4453,(32,-182,-87)),(4464,(11,-338,13)),(4476,(-19,-379,52)),(4488,(17,-349,16)),(4502,(8,-363,3)),(4512,(5,-362,1))]
    for f in range(4440,4514):
        pos=V(interp(f,path))
        if f>4486:
            v=V(point_at(a.hands[-1],f))+V((.378,-.086,.211))
            pos=pos.lerp(v,ease(f,4489,4501))
        at(p,f,pos,interp(f,ang),max(.0001,.994*ease(f,4443,4452)))
    trail(4446,4498,lambda f:interp(f,path),83,4231,.417,18)
    return p

