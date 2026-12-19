"""The last traveler on the Aurora. All coordinates below are ship-local, including the moving props."""
from riverlock import *
from whistle import messenger
from shipwright import seaedge,umber,oldred,blueoak,jadeoak,portlight,scarves,linen0
from regency import plated,porcelain,bluegold
from regency import luminary
from masonry import Batch
PILOT=(2.743,-2.902,3.923)
GIRL=(4.896,-3.065,4.161)
def weave(q,loc,r,h,n=9):
    pts=[]
    for j in range(n*19+1):
        u=j/(n*19);t=u*TAU*n
        pts.append(V(loc)+V((r*cos(t),r*sin(t),h*u)))
    b=Batch('Coils | spun hemp')
    for k in range(len(pts)-1):
        b.rod(pts[k],pts[k+1],h/n*.524,tobacco if k%6<3 else timber,7)
    b.finish(q)
def finial(q,x,y,z,s):
    a=root('Pierced copper lamp',(x,y,z),q);a.scale=(s,)*3
    cyl('Globe | flame',(0,0,.346),.17,.417,portlight,a,n=12,b=.023)
    for zz,r,h,m in [(0,.144,.163,umber),(.111,.239,.113,seaedge),(.177,.214,.051,bronze),(.549,.189,.042,bronze),(.608,.236,.082,seaedge)]:
        cyl('Weather seal',(0,0,zz),r,h,m,a,n=12,b=.014)
    lathe('Port light | crown',(0,0,.612),[(.257,0),(.253,.042),(.18,.083),(.119,.137),(.061,.215)],blueoak,a,12)
    orb('Stud',(0,0,.853),.081,seaedge,a,n=14)
    for i in range(6):
        t=i*TAU/6
        cyl('Fine brass',(.169*cos(t),.169*sin(t),.382),.019,.484,bronze,a,n=10,b=.006)
    return a
def carving(q):
    group('42 | Gilt baulks, a steering flat and a pennant')
    # Real floorboards meet the boat on a shallow raised platform.
    box('Steering sill',(3.806,-2.52,3.755),(4.71,2.54,.237),timber,.031,q)
    for j in range(10):
        x=3.806+(j-4.5)*.466
        box('Holystoned deck',(x,-2.551,3.862),(.457,2.541,.113),planks[j%5],.016,q,seg=2)
        for y in [-1.421,-3.69]:stud('Wooden plug',(x,y,3.923),.032,.018,brass,q,n=12)
    for i in (0,1):
        box('Step',(4.898,-3.012,3.945+i*.131),(1.08-.153*i,1.134-.137*i,.142),planks[i*2],.021,q)
        for s in (-1,1):box('Step | bracket',(4.898+.42*s,-3.012,3.993),(.064,1.098,.166),brass,.009,q)
    for x,z in [(1.664,4.913),(5.964,5.006)]:
        cyl('Belaying pin',(x,-3.881,z-.513),.071,1.169,oak,q,n=16,b=.011)
        weave(q,(x,-3.881,z-.414),.087,.259,7)
        finial(q,x,-3.881,z+.069,.723)
    for j,x in enumerate((1.711,5.891,10.842,-5.318)):
        y=-4.316 if j==0 else -4.041 if j==1 else -3.182 if j==2 else -4.099
        p=root('Votive cloth',(x,y-.149,4.534+.16*j if j<3 else 4.818),q)
        p.rotation_euler.z=R([.8,6.6,22.1,-5][j])
        prism('Forked banner',(0,0,0),[(-.681,0),(.681,0),(.642,-1.509),(.0,-1.946),(-.642,-1.509)],.068,blueoak if j%2 else oldred,p,.021)
        for u in (-1,1):
            line('Goldwork',(u*.647,-.041,-.027),(u*.621,-.041,-1.476),.022,seaedge,p,9)
            line('Edging',(u*.621,-.041,-1.476),(0,-.044,-1.888),.022,seaedge,p,9)
            for k in range(6):stud('Thread',(u*.564,-.037,-.18-k*.224),.016,.02,seaedge,p,(90,0,0),8)
        line('Yard',(-.773,-.011,0),(.773,-.011,0),.043,brass,p)
        star('Needle rose',(0,-.079,-.922),.482,seaedge,p,8,.444,.087)
        cyl('Seal',(0,-.144,-.922),.184,.063,bronze,p,(90,0,0),24,b=.012)
        star('Jade crest',(0,-.191,-.922),.162,jadeoak,p,4,.751,.047)
        for i in range(3):
            stud('Embroidered button',((i-1)*.142,-.069,-1.476),.033,.036,linen0,p,(90,0,0),12)
    # A rack of belayed running ropes, charm and knotted fenders along the side.
    rail=Batch('The mooring ropes')
    for j in range(5):
        x=-4.473+j*3.477
        y=-4.382 if j<3 else -4.223 if j==3 else -3.657
        z=4.688 if j<3 else 4.825 if j==3 else 5.173
        if j:rail.rope(prev,(x,y,z),.536,.043,tobacco,22)
        prev=(x,y,z)
        rail.rod((x,y+.414,z-.299),prev,.085,brass,12)
        rail.rod((x,y+.054,z),(x,y-.074,z),.123,seaedge,14)
        rail.rod((x,y-.076,z),(x,y-.12,z),.071,oldred,12)
    for i in range(7):
        x=-.234+.277*i
        rail.stud((x,-3.617,4.003),.041,.582,tobacco,12)
        rail.stud((x,-3.617,4.485),.065,.117,seaedge,12)
    rail.b((.629,-3.617,4.327),(2.176,.282,.142),oldred)
    rail.finish(q)
    for j in range(5):
        x=.279+.283*j
        weave(q,(x,-3.617,4.388),.051,.097,4)
    # A wet coil of dock line, a red wax seal, and a rolled chart. 
    weave(q,(3.869,-2.269,3.944),.34,.226,5)
    g=root('Map table',(3.837,-1.236,4.366),q,(0,0,13))
    box('Inlaid top',(0,0,0),(1.68,1.153,.107),planks[2],.027,g)
    for s in (-1,1):
        for u in (-1,1):
            box('Foot',(.656*s,.418*u,-.256),(.118,.118,.445),timber,.022,g)
            cyl('Brass foot',(.656*s,.418*u,-.421),.091,.084,brass,g,n=12,b=.011)
    box('Chart',(0,.02,.067),(1.147,.726,.019),linen0,.009,g)
    for s in (-1,1):cyl('Parchment',(.566*s,.02,.142),.093,.766,linen0,g,(90,0,0),n=16,b=.007)
    for j in range(6):box('Meridian',(-.41+.164*j,0,.081),(.009,.638,.006),tobacco,.001,g)
    for j in range(4):box('Line of latitude',(0,-.246+.164*j,.082),(.953,.013,.007),tobacco,.001,g)
    cyl('Wax',(.273,-.127,.113),.136,.043,oldred,g,n=16,b=.008)
    star('An old seal',(.276,-.128,.143),.097,seaedge,g,8,.411,.009,(90,0,0))
    cyl('Nautical dial',(-.714,-.212,.139),.141,.172,brass,g,n=24,b=.01)
    cyl('Glass',(-.714,-.212,.235),.111,.021,bluegold,g,n=24,b=.008)
    star('True north',(-.714,-.212,.253),.093,linen0,g,4,.42,.013,(90,0,0))
    # The smaller boat's wheel and the salt pearls return with the pilot.
    bracket=root('Steering flat',(2.743,-1.775,1.672),q)
    wheel=helm(bracket)
    for f,t in [(5347,-9),(5384,2),(5414,-4),(5440,-1),(5469,9),(5491,5),(5533,-6),(5578,12),(5658,-11),(5743,11),(5795,-12)]:
        at(wheel,f,rot=(0,t,0))
    return wheel


def daughter(q):
    group('43 | The owner of a little bird')
    c=Actor('girl',GIRL,-19,.407);c.base.parent=q;c.face('line')
    perform(c,[
        (5346,dict(head=(7,2,-17),torso=(4,3,1),l=(-25,8,-5),r=(-11,-8,-1),el=(-17,-13),brow=4,grip=(-6,0))),
        (5352,dict(head=(-6,-3,-32),torso=(0,3,-5),l=(-34,13,-6),r=(-13,-12,0),el=(-19,-17),brow=14)),
        (5361,dict(head=(-11,-4,-28),torso=(-3,-3,-6),l=(-48,16,-6),r=(-42,-14,0),el=(-24,-16),brow=16)),
        (5370,dict(head=(-6,0,-26),torso=(-1,-1,-4),l=(-71,11,-8),r=(-56,-8,3),el=(-19,-22),brow=11,grip=(-15,0))),
        (5379,dict(head=(2,-3,-23),torso=(3,1,-5),l=(-89,13,-8),r=(-41,-9,2),el=(-16,-27),brow=14)),
        (5385,dict(head=(4,-6,-19),torso=(3,1,-5),l=(-77,14,-9),r=(-38,-9,2),el=(-17,-24),brow=10)),
        (5391,dict(head=(10,-6,-17),torso=(5,-1,-6),l=(-69,14,-11),r=(-35,-9,2),el=(-15,-27),brow=7,grip=(-9,0))),
        (5398,dict(head=(3,-4,-18),torso=(3,1,-5),l=(-78,13,-9),r=(-41,-11,1),el=(-16,-26),brow=12)),
        (5407,dict(head=(1,-9,-14),torso=(4,-2,-3),l=(-88,14,-9),r=(-52,-9,1),el=(-16,-31),brow=10)),
        (5417,dict(head=(7,-8,-13),torso=(6,-2,-4),l=(-88,12,-10),r=(-51,-7,3),el=(-14,-27),brow=6)),
        (5426,dict(head=(-6,2,-35),torso=(1,1,-6),l=(-73,11,-7),r=(-31,-11,0),el=(-18,-22),brow=14)),
        (5437,dict(head=(-10,6,-39),torso=(-2,2,-6),l=(-78,13,-7),r=(-33,-11,0),el=(-16,-29),brow=12,grip=(-15,0))),
        (5448,dict(head=(-6,1,-31),torso=(1,2,-4),l=(-81,11,-8),r=(-45,-17,-2),el=(-16,-24),brow=8)),
        (5456,dict(head=(-12,1,5),torso=(-2,1,4),l=(-74,11,-7),r=(-61,-17,-5),el=(-16,-23),brow=16)),
        (5469,dict(head=(-16,4,21),torso=(-4,1,7),l=(-72,13,-5),r=(-113,-24,-4),el=(-16,-17),brow=13)),
        (5482,dict(head=(-12,1,23),torso=(-1,4,7),l=(-81,14,-6),r=(-134,-19,-3),el=(-16,-21),brow=8)),
        (5497,dict(head=(-15,2,26),torso=(-2,-3,8),l=(-78,12,-5),r=(-112,-29,3),el=(-17,-26),brow=13)),
        (5512,dict(head=(-11,-4,18),torso=(-1,4,4),l=(-74,13,-7),r=(-129,-16,4),el=(-16,-17),brow=10)),
        (5529,dict(head=(-6,3,22),torso=(1,-2,6),l=(-77,14,-8),r=(-102,-26,2),el=(-19,-24),brow=8)),
        (5557,dict(head=(1,-1,-14),torso=(4,-1,-4),l=(-68,13,-7),r=(-43,-11,1),el=(-13,-16),brow=9))],
        [(5354,'gasp'),(5394,'smile'),(5454,'gasp'),(5468,'smile')],[5349,5388,5448,5488,5525],.457,1.239,stride=2)
    for eye in c.eyes.values():
        for lash in list(eye.parent.children):
            if lash.name.startswith('Lash'):lash.parent=eye
        for f in range(5407,5421):
            t=1-.944*ease(f,5407,5410)*(1-ease(f,5416,5420))
            at(eye,f,size=(1,1,t))
    return c
def watch(q):
    group('44 | The captain returns to sea')
    a=Actor('sailor',PILOT,6,.431);a.base.parent=q;a.face('smile')
    for s in (-1,1):orb('Salt pearl',(.929*s,-.056,-.337),.084,plated,a.head,n=16)
    perform(a,[
        (5346,dict(head=(6,2,-26),torso=(3,2,-2),l=(-42,12,3),r=(-49,-8,-5),el=(-21,-19),brow=7)),
        (5357,dict(head=(-8,-2,8),torso=(-3,-2,4),l=(-45,11,5),r=(-52,-7,-4),el=(-24,-21),brow=16)),
        (5376,dict(head=(3,-4,37),torso=(3,2,6),l=(-43,11,4),r=(-47,-8,-4),el=(-21,-19),brow=13)),
        (5395,dict(head=(6,-3,43),torso=(4,4,8),l=(-43,12,4),r=(-51,-8,-3),el=(-19,-17),brow=7)),
        (5412,dict(head=(3,-2,41),torso=(2,1,6),l=(-41,10,5),r=(-47,-9,-4),el=(-18,-18),brow=10)),
        (5427,dict(head=(5,2,47),torso=(3,3,7),l=(-42,13,6),r=(-56,-7,-7),el=(-19,-23),brow=12)),
        (5436,dict(head=(11,1,43),torso=(6,1,6),l=(-45,17,3),r=(-71,-12,-9),el=(-14,-21),brow=9)),
        (5445,dict(head=(2,-2,35),torso=(2,3,3),l=(-42,14,4),r=(-91,-15,-8),el=(-17,-22),brow=13)),
        (5454,dict(head=(-7,1,14),torso=(0,2,2),l=(-41,10,5),r=(-124,-9,-4),el=(-19,-17),brow=12)),
        (5461,dict(head=(1,2,8),torso=(2,3,1),l=(-42,11,5),r=(-137,-6,-11),el=(-21,-13),brow=6)),
        (5469,dict(head=(4,-1,4),torso=(3,3,1),l=(-44,12,3),r=(-138,-7,-9),el=(-19,-11),brow=8)),
        (5481,dict(head=(-9,2,3),torso=(-2,1,1),l=(-46,9,3),r=(-122,-31,-6),el=(-22,-16),brow=15)),
        (5495,dict(head=(-8,-3,11),torso=(-3,1,4),l=(-42,10,3),r=(-94,-27,3),el=(-22,-19),brow=9)),
        (5512,dict(head=(-12,1,22),torso=(-1,5,4),l=(-44,9,3),r=(-117,-23,1),el=(-18,-17),brow=11)),
        (5532,dict(head=(-9,1,25),torso=(0,1,3),l=(-41,8,2),r=(-74,-19,-4),el=(-18,-19),brow=7)),
        (5557,dict(head=(-3,-1,12),torso=(2,3,3),l=(-44,11,4),r=(-44,-11,-4),el=(-19,-21),brow=9))],
        [(5353,'gasp'),(5379,'smile')],[5368,5418,5441,5466,5503,5538],.621,.387,stride=3)
    group('45 | First watch')
    j=Actor('gardener',(6.227,1.497,3.845),-31,.391);j.base.parent=q;j.face('smile')
    j.wave(5373,5562,1.39,.761)
    for f in (5413,5464,5516):j.blink(f)
    return a
def landing(q,c):
    toy=messenger(5344,5541,settled=5385);toy.parent=q
    reed=root('Peeled reed • the other half',parent=q)
    cyl('Stem',(0,0,0),.0137,.411,tobacco,reed,n=12,b=.003)
    for z in (-.179,.141,.169):cyl('Braided bands',(0,0,z),.018,.024,seaedge,reed,n=12,b=.003)
    for x in [-1,1]:line('Notch',(0,0,.165),(.047*x,0,.226),.011,oak,reed,9)
    for f in range(5346,5559):
        sc.frame_set(f);h=q.matrix_world.inverted()@c.hands[-1].matrix_world.translation
        ang=interp(f,[(5346,-17),(5369,-23.61),(5380,-33.416),(5387,-37),(5398,-34.117),(5406,-29),(5413,-18.22),(5419,-26.4),(5426,-37),(5442,-34.2),(5473,-25),(5496,-31.341),(5559,-25.3)])
        p=h+V((-.014,-.026,.041));at(reed,f,p,(1,ang,0))
        p+=V((.248*sin(R(ang)),-.007,.248*cos(R(ang))))
        if f<5385:continue
        if f==5385:dest=tuple(p)
        r=interp(f,[(5385,(3,-8,1)),(5391,(-6,11,-7)),(5399,(1,-5,-8)),(5409,(3,-9,-6)),(5416,(-6,-4,-6)),(5427,(4,-4,-7)),(5438,(6,0,-10)),(5453,(-3,-6,-18)),(5489,(4,1,-12)),(5522,(1,-5,-13)),(5558,(5,3,6))])
        at(toy,f,p,r,.346)
    path=[(5346,(.829,-4.056,5.358)),(5347,(.95,-4.08,5.363)),(5355,(1.944,-4.325,5.327)),(5362,(2.951,-4.312,5.393)),(5369,(3.786,-3.879,5.51)),(5376,(4.031,-3.633,5.427)),(5381,(4.194,-3.474,5.288)),(5385,dest)]
    rot=[(5347,(-3,-2,-4)),(5355,(8,1,3)),(5361,(7,-9,7)),(5369,(-5,7,21)),(5376,(-6,-5,38)),(5384,(3,-9,5))]
    for f in range(5345,5385):at(toy,f,interp(f,path),interp(f,rot),.346)
    return toy
def lanterns(q):
    group('46 | Light reflected off the bay')
    for name,eye,aim,w,col,r in [('Sun on canvas',(3.881,1.824,7.293),(4.34,-2.741,5.163),442,'FFBE68',2.87),
        ('Harbour cloud',(5.962,-6.588,7.062),(4.731,-3.011,5.147),202,'FFF1D6',3.281),
        ('Foam',(1.971,-6.008,5.976),(3.445,-3.172,4.986),139,'BAE3FF',2.562)]:
        k=light(name,eye,aim,w,col,r);k.parent=q
    for x,z in [(1.664,4.913),(5.964,5.006)]:
        o=luminary('Burning wick',(x,-3.847,z+.291),'FFAC34',3.269,.159);o.parent=q
def furnish(q):
    carving(q)
    a=watch(q);c=daughter(q);toy=landing(q,c)
    shipmates(q)
    lanterns(q)
    return q


def shipmates(q):
    """Different jobs on the same boat, from the mooring line to the poop deck."""
    from scenery import flag
    group('45 | All hands')
    roster=[
        ('vendor',-2.299,-3.579,3.699,26,.391),
        ('baker',-4.911,1.594,3.947,-29,.391),
        ('porter',8.339,-2.522,4.082,-29,.395),
        ('sailor',11.953,-1.219,4.571,46,.383),
        ('watch',-11.738,-2.451,9.851,18,.398),
        ('merchant',-13.229,1.666,9.851,42,.412)]
    for i,(k,x,y,z,b,s) in enumerate(roster):
        a=Actor(k,(x,y,z),b,s);a.base.parent=q;a.face('smile' if i!=4 else 'line')
        for f in range(5346,5576,5):
            u=f*.108+i*2.53
            if i==0:
                # Hauling a rope twice, alternating hands.
                l=(-62+21*sin(u),13+4*cos(u),2)
                r=(-57-18*sin(u),-17+5*sin(u),3)
                T=(5-12*sin(u),3*sin(u),8*cos(u))
            elif i==1:
                l=(-27-7*cos(u),11,1);r=(-17+12*cos(u),-9,1);T=(3,2,8*sin(u))
            elif i==2:
                l=(-106+26*cos(u),17+13*sin(u),3);r=(-27-4*cos(u),-11,-2);T=(-3+2*cos(u),-5*sin(u),9*cos(u*.67))
            elif i==3:
                l=(-69+13*cos(u),17,3);r=(-81+19*sin(u),-15,-4);T=(4+6*cos(u),2,11*sin(u))
            else:
                l=(-16+14*sin(u),14,2);r=(-124+18*sin(u),-19+18*cos(u),-5) if i==4 else (-45+21*sin(u),-11,1)
                T=(2+4*cos(u),4*sin(2*u),5*cos(u))
            a.pose(f,head=(-3+8*sin(u*.294),4*cos(u),17*cos(u*.331)),torso=T,l=l,r=r,el=(-19-6*sin(u),-16+7*cos(u)),brow=6+5*sin(u*.74))
        for f in (5384,5451,5511):a.blink(f+i*3)
    flag(q,(-14.477,1.344,9.874),1.786,scarves,2.75)
    b=Batch('Rings and mooring lines')
    for x,y,z in [(-2.661,-4.153,4.198),(-1.971,-4.221,4.167)]:
        b.rod((x,y,z),(x+.074,-3.391,7.411),.039,tobacco,9)
        b.rod((x+.074,-3.391,7.411),(-1.231,-.101,19.311),.039,tobacco,9)
    for x in [-8.064,-5.228,6.067,9.244]:
        r=.673
        y=-4.373+(.398 if x< -6 else .519 if x>8 else .088)
        z=3.847+.461*(abs(x)-6)/4
        for j in range(2):
            u=x+.418*j;v=z-.446*j
            b.rope((u-.266,y,v+.538),(u+.216,y,v+.566),.817,.043,tobacco,12)
            for l in range(13):
                a0=TAU*l/13
                b.rod((u+.251*cos(a0),y-.014,v-.219+.25*sin(a0)),(u+.251*cos(a0+TAU/13),y-.014,v-.219+.25*sin(a0+TAU/13)),.054,brass,8)
    b.finish(q)

