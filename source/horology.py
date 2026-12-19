"""City clockworks. A brass key, the choir mechanism, slatted brass wings and the weight of a bell."""
from regency import *
from parade import gildedhand,trail,aurify
def ward_key(parent=None,s=1):
    q=root('The key of seven wards',(0,0,0),parent);q.scale=(s,)*3
    # Wards on the bit are the skyline of Vesper turned on its side.
    cyl('Shank',(0,0,-.055),.071,1.114,edge,q,n=24,b=.012)
    cyl('Steel core',(0,-.044,-.035),.032,1.006,plated,q,n=16,b=.011)
    for j,(z,r) in enumerate([(-.621,.096),(-.487,.1),(-.193,.091),(.253,.106),(.357,.148),(.44,.091)]):
        cyl('Chased band',(0,0,z),r,.092 if j==4 else .052,bronze if j in (2,5) else bright,q,n=20,b=.013)
    for j,z in enumerate((-.582,-.438,-.345)):
        w=(.381,.242,.322)[j]
        box('Ward',(w*.5,0,z),(w,.107,.081),plated,.015,q)
    box('Membrane',(.126,0,-.47),(.143,.088,.209),golden,.014,q)
    loop(q,(0,0,.727),.301,.064,bright)
    loop(q,(0,0,.727),.25,.022,plated)
    for j in (-1,1):
        loop(q,(.264*j,.006,.644),.128,.031,plated)
        cyl('Bead',(.282*j,-.032,.644),.069,.078,gem,q,(90,0,0),12)
    star('Bow',(0,0,.731),.239,plated,q,8,.55,.092)
    star('Bow • light',(0,-.052,.731),.18,bright,q,4,.513,.034)
    cyl('The eye of Alder',(0,-.09,.731),.097,.065,gem,q,(90,0,0),12,b=.018)
    loop(q,(0,0,1.046),.075,.025,bronze)
    return q
def gear(base,pos,r,n,a,b,sgn=1,index=0,h=1):
    # Negative-Y face. Open spokes and a real toothed rim cast broken light.
    p=root('Governor %02d'%n,pos,base)
    c=Batch('Eight spokes')
    w=r*.127
    for i in range(n):
        t=TAU*i/n;x=r*sin(t);z=r*cos(t)
        c.b((x,0,z),(r*pi/n, .376*h,r*.21),plated if index%2 else brass,(0,math.degrees(t),0))
        t2=t+TAU/n
        c.beam((x*.926,0,z*.926),(.926*r*sin(t2),0,.926*r*cos(t2)),w,bronze,.427*h)
        c.beam((x*.849,-.207*h,z*.849),(.849*r*sin(t2),-.207*h,.849*r*cos(t2)),.024*r,edge,.05*h)
        if i%3==0:disc(c,x*.913,-.29*h,z*.913,.019*r,.093*h,bright,10)
    for j in range(8):
        t=TAU*j/8
        c.beam((0,0,0),(.909*r*sin(t),.01,.909*r*cos(t)),.091*r,plated if index%2 else brass,.299*h)
    for j,rad in enumerate((.243,.191,.099)):
        disc(c,0,-j*.117*h,0,rad*r,.452*h,[bronze,edge,iron][j],20)
    c.finish(p)
    for f,u in [(a-1,0),(a+3,-.011),(a+13,.152),(b-16,.801),(b-6,1.022),(b,1)]:
        at(p,f,rot=(0,index*13+sgn*8280/n*u,0))
    return p
def reliquary():
    group('16 | The royal vault')
    for i in (-1,1):
        p=root('Iris | '+str(i))
        b=Batch('Sliding walls')
        w=7.441
        b.b((i*w*.5,0,10.607),(w,.796,21.396),ink)
        for t in range(8):
            x=(.517+t)*w/8*i
            for j in range(8):
                z=.758+j*1.553
                b.b((x,-.451,z),(.901,.187,1.494),[bluegold,silkblue,smoke][(j+3*t)%3])
                disc(b,x,-.587,z,.077,.079,plated,12)
        for j,z in enumerate([.238,.532,1.039,4.911,5.131,8.631,9.113,9.871]):
            b.b((i*w*.5,-.685,z),(w,.216,.098 if j%2 else .241),brass if j%2 else plated)
        shaft(b,i*.312,-.73,0,.231,15.534,True,plated)
        for x in (1.386,4.788,6.778):
            b.b((i*x,-.713,7.984),(.18,.227,16.041),plated)
        for t in range(7):
            x=(t+.615)*i
            for z in (1.061,5.021,8.672,9.841):disc(b,x,-.817,z,.089,.203,edge,12)
        for j in range(4):
            t=.529+j*2.273
            b.star((i*.863,-.669,t),.436,plated,8,.41)
            disc(b,i*.863,-.779,t,.131,.168,gem,12)
        b.finish(p)
        for j,(x,z,r,n) in enumerate([(2.772,3.17,1.672,36),(1.592,1.005,.715,16),(4.863,4.917,.978,21),(2.941,7.02,1.986,43),(6.48,2.544,1.811,39)]):
            gear(p,(x*i,-1.004-.161*(j%2),z),r,n,1566,1664,i*(-1 if j in (1,2) else 1),j)
        for t,d in [(1507,10.62),(1563,10.62),(1568,10.71),(1578,9.858),(1594,6.45),(1609,3.937),(1627,1.473),(1642,.953),(1652,.628),(1660,.307),(1664,.059),(1666,.161),(1670,.025),(1674,.025)]:
            at(p,t,(i*d,-2.274,0))
        for k in range(8):
            ang=R(k*16);x=(.33+.061*k)*i
            box('Foil', (x,-.827,6.088+.132*k),(.574,.07,.043),edge,.016,p,(0,-37*i,0))
def crank_in_hand(k):
    o=ward_key(None,.868)
    for f in range(1507,1669):
        sc.frame_set(f)
        p=k.hands[1].matrix_world @ V((0,-.044,.037))
        if f<=1605:
            roll=interp(f,[(1507,22),(1519,8),(1530,-17),(1540,-8),(1549,38),(1562,88),(1568,106),(1577,81),(1587,62),(1598,77),(1605,71)])
            angle=interp(f,[(1507,46),(1526,9),(1541,-10),(1555,-23),(1567,13),(1579,7),(1591,33),(1605,57)])
            at(o,f,p,(-10+5*cos(f*.178),roll,angle));start=p.copy()
        else:
            u=(f-1605)/11.4
            x=mix(start.x,1.711,min(1.1,u));y=mix(start.y,-1.742,min(1.107,u))
            if u<1:
                z=mix(start.z,.135,u*u)+.48*u*(1-u)
            else:
                v=sat((u-1)*1.29)
                z=.135+.249*4*v*(1-v)
            at(o,f,(x,y,z),lerp((-9,71,57),(-8,89,31),sat(u*.611)))
    sc.frame_set(1507)
    return o
def chime_body(loc,s=1,details=True):
    """Sound bow with internal hollow flare and a hanging free clapper."""
    q=root('Great Bell of Vesper',loc);q.scale=(s,)*3
    patina=surf('Verdigris bronze','67411D','iron',.289,.767)
    cup=surf('Hammered bronze','D98432','iron',.254,.772)
    ring=surf('Burnished rim','FCBD5D','iron',.191,.721)
    rings=[(.067,-.003),(.309,-.009),(.476,-.104),(.515,-.252),(.533,-.487),(.563,-.824),(.618,-1.138),(.685,-1.369),(.776,-1.558),(.855,-1.676),(.9,-1.72),(.944,-1.746),(.958,-1.812),(.89,-1.857),(.786,-1.791),(.659,-1.553),(.533,-1.221),(.472,-.882),(.43,-.396),(.405,-.223),(.262,-.131),(.061,-.131)]
    lathe('The hollow cup',(0,0,0),rings,cup,q,64)
    for j,(z,r,h) in enumerate([(-.241,.514,.054),(-.36,.529,.036),(-.401,.535,.016),(-.657,.556,.037),(-.712,.563,.018),(-1.42,.716,.03),(-1.495,.756,.054),(-1.667,.856,.039),(-1.789,.962,.057)]):
        lathe('Milled band',(0,0,z),[(r-.023,-h/2),(r,-.673*h),(r+.018,-.259*h),(r+.013,.49*h),(r-.026,.702*h)],patina if j in (1,3,5,7) else ring,q,48)
    for i in range(4):
        loop(q,(0,0,.093),.179,.051,patina,(0,0,i*45),24)
    if details:
        for j in range(24):
            a=j*15;t=R(a)
            p=root('Border',(.544*sin(t),-.544*cos(t),-.521),q,(0,0,a))
            star('Rosette',(0,0,0),.083,ring,p,4,.46,.024)
            cyl('Pin',(0,-.014,0),.032,.028,bright,p,(90,0,0),10,b=.005)
        for j in range(8):
            a=j*45;t=R(a)
            p=root('The sun engraved',(.601*sin(t),-.601*cos(t),-1.041),q,(-10,0,a))
            if j%2==0:
                star('Ray',(0,0,0),.258,ring,p,8,.5,.052)
                cyl('Medallion',(0,-.037,0),.137,.059,patina,p,(90,0,0),36,.013)
                star('Inlaid diamond',(0,-.073,.0),.113,ring,p,4,.571,.031)
                cyl('Red glass',(0,-.101,0),.062,.041,gem,p,(90,0,0),12)
            else:
                loop(p,(0,-.026,0),.166,.019,patina,(0,0,0),16)
                box('Engraving',(0,-.027,0),(.118,.033,.124),ring,.012,p,(0,45,0))
    c=root('Tongue',(0,0,-.14),q)
    cyl('Tongue | shaft',(0,0,-.814),.055,1.612,bronze,c,n=16)
    orb('Tongue | end',(0,0,-1.69),.209,patina,c,(1,1,1.22))
    cyl('Knop',(0,0,-1.894),.082,.134,ring,c,n=16,b=.02)
    return q,c
def peal(q,c,t0,t1,period=41.74,amp=42,phase=0,axis='Y'):
    for f in range(t0-2,t1+4,2):
        t=(f-t0)*TAU/period+phase
        swing=amp*sin(t)
        clapper=-min(13.6,abs(cos(t-.417)*18))*(1 if cos(t-.417)>0 else -1)
        at(q,f,rot=(swing if axis=='X' else 0,swing if axis=='Y' else 0,0))
        at(c,f,rot=(clapper if axis=='X' else 0,clapper if axis=='Y' else 0,0))

