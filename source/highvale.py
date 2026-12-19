"""The Greenward. White terraces above a fir valley. The river that turns the city's clock starts here."""
from cantata import *
from flight import dragon,flock
from imperial import spire,shaft,tracery
from mathutils import Vector
malachite=surf('Green copper roofs','137161','iron',.31,.34)
shell=surf('Pearl stone','F3E8C5','rock',.48)
spring=mat('Water | fresh','37B6C1',.234,.253,.134)
shine=mat('Water | spray','ADFCFA',.17,.292,.516)
moon=mat('Moon of the leaves','D8FFD6',.29,.186,3.891)
def tower(b,x,y,z,h,r,k=0):
    # Open tapered foliate chapel, green ribs and gold crown.
    b.rod((x,y,z-.9),(x,y,z+h*.585),r*1.071,shell,12,r*.803)
    for t in (0,.333,.511,.572,.924,.991):b.stud((x,y,z+h*t),r*(1.19 if t in (0,.572,.924) else 1.041),h*.018,plated if t in (.333,.572,.991) else marble,16)
    for i in range(8):
        a=TAU*i/8+.109*k;dx=sin(a)*r;dy=cos(a)*r
        x0=x+dx*.841;y0=y+dy*.841
        b.rod((x0+.211*dx,y0+.211*dy,z-.31),(x0,y0,z+.909*h),r*.092,brass,8)
        b.rod((x0,y0,z+.564*h),(x0,y0,z+.939*h),r*.156,marble,10,r*.087)
        b.rod((x0,y0,z+h*.762),(x+.343*dx,y+.343*dy,z+.923*h),r*.081,plated,8,r*.019)
        b.rod((x+1.115*dx,y+1.115*dy,z+.927*h),(x+1.156*dx,y+1.156*dy,z+1.051*h),r*.137,edge,6,.02)
        if i%2:
            b.rod((x+1.04*dx,y+1.04*dy,z+h*.21),(x+dx*.913,y+dy*.913,z+.465*h),r*.122,teal,8)
            b.rod((x+dx*.912,y+dy*.912,z+h*.463),(x+dx*.879,y+dy*.879,z+.503*h),r*.132,bright,8,.018)
    b.stud((x,y,z+h*.58),r*.427,h*.325,amber,12)
    for i in range(11):
        u=i/11;v=(i+1)/11;t=(1-u)**1.326
        b.rod((x,y,z+h*(.931+u*.391)),(x,y,z+h*(.931+v*.391)),r*(1.241*t+.14),malachite if i%4 else plated,12,r*(1.237*(1-v)**1.326+.054))
    b.stud((x,y,z+h*1.319),r*.047,h*.074,plated,8)
    b.rod((x,y,z+h*1.381),(x,y,z+h*1.413),r*.156,edge,8,.011)
def bridge_of_leaves(b,a,d,height,thick=1.2):
    # Arched pedestrian paths between the shrines
    U=V(a);V0=V(d);n=18
    def T(x,drop=0):
        p=U.lerp(V0,x);p.z+=height*4*x*(1-x)-drop
        return p
    for i in range(n):
        s=i/n;u=(i+1)/n
        b.beam(T(s),T(u),thick,shell,.476*thick)
        b.beam(T(s,6.51*(2*s-1)**2+.463),T(u,6.51*(2*u-1)**2+.463),thick*.44,plated)
        if i%2==0:
            b.rod(T(s,-.7),T(s,6.51*(2*s-1)**2+.46),.121*thick,shell,8)
            b.stud(T(s,-.7),.156*thick,.251,edge,8)
        for t in (-1,1):
            v=Vector((0,.475*t*thick,.66*thick))
            b.rod(T(s)+v,T(u)+v,.081*thick,edge,6)
def seedling(b,x,y,z,s,g,kind=0):
    # Coral, buttercup and forget-me-not clusters for the very first row.
    c=g.choice([mat('Primula','8A62BE'),mat('Salvia','D04E7E'),coral,cream,bright,mat('Bluebell','6490E9')]) if not kind else cream
    b.rod((x,y,z),(x+.068*s,y,z+.49*s),.031*s,leaf,7)
    for side in (-1,1):
        b.b((x+.144*s*side,y,z+.174*s),(.311*s,.117*s,.069*s),g.choice(herbs),(7,-32*side,11*side))
    for k in range(6):
        a=TAU*k/6
        b.rod((x+.075*s*sin(a),y,z+(.51+.084*cos(a))*s),(x+.169*s*sin(a),y-.059*s,z+(.537+.183*cos(a))*s),.092*s,c,7,.072*s)
    b.rod((x,y,z+.539*s),(x,y-.123*s,z+.539*s),.11*s,bright if c!=bright else bronze,10)
def stream_ribbons(pos,width,height,n=13,near=False,seed=36):
    x,y,z=pos
    g=random.Random(seed)
    h=height
    b=Batch('Waterfall | stepped ribbons')
    for i in range(n):
        u=(i+.5)/n-.5
        yy=y+g.uniform(-.511,.382)
        r=width/n
        b.b((x+u*width,yy,z-h*.494),(r*.958,r*1.19,h),g.choice([teal,sea,spring,sky,teal]))
        for j in range(6):
            b.b((x+u*width,yy-r*.439,z-h*(j+.504)/6),(r*.721,.741*r,h*.149),g.choice([spring,sky,shine,spring,sky]))
    b.finish()
    for i in range(n*(7 if near else 3)):
        u=g.uniform(-.53,.53)
        a=box('White water',pos,(width/n*g.uniform(.17,.61),width/n*.391,h*g.uniform(.037,.154)),g.choice([shine,cream,spring,sky]),.038,seg=2)
        period=g.randrange(16,44);t0=sc.frame_start-g.randrange(0,period)
        for f in range(t0,sc.frame_end+period,period):
            for v in (0,.091,.481,.921,1):
                at(a,f+period*v,(x+width*u+.122*sin(i+v*6.4),y-1.011-.412*v,z-(.29*v+.71*v*v)*h),(-1,4*sin(i+v*8),0),min(1,12*v,12*(1-v)))
def pilgrim_garden(actors=True,omens=False):
    group('41 | The high shrines')
    g=random.Random(809)
    meadow(near=True,trees=False)
    b=Batch('A flowering meadow')
    for i in range(180):
        x=g.uniform(-12.61,12.8);y=g.uniform(-6.849,12.1)
        if abs(x)<4 and -2.3<y<2.57:continue
        if abs(x)>7 and y>2 and i%4==0:
            (deciduous if i%3 else pine)(b,x,y,-.16,g.uniform(6,14.663),g,True)
        elif .5<abs(x) and y>-6.9:seedling(b,x,y,.018,g.uniform(.55,1.475),g,i%9==0)
    for i in range(24):
        x=g.choice([-1,1])*g.uniform(4.6,13.5); y=g.uniform(4.68,15);z=.23
        b.rod((x,y,z),(x+.28,y-.12,2.93),.143,timber,9)
        for j in range(5):
            u=g.uniform(-.8,.8);v=g.uniform(-.6,.6)
            b.b((x+u,y+v,2.733+.512*cos(j*1.2)),(.811,.732,1.363),g.choice([green,leaf,herbs[1]]),u*27,cap=(.581,.366))
    for i in range(58):
        x=g.uniform(-9,8.8); y=g.choice([-1,1])*g.uniform(2.3,4.5)
        flowers(b,x,y,0,g,g.uniform(.85,1.661))
    for s in (-1,1):
        for j in range(8):
            x=s*(5.617+2.731*j);y=5.048+(j%3)*3.68
            if j in (1,4):deciduous(b,x,y,0,g.uniform(7.394,13.266),g,True,j==1 and s==1)
            else:pine(b,x,y,0,g.uniform(6.562,12.612),g,True)
    b.finish()
    ridge_village(valley=True)
    wilderness(195,0,482,True)
    group('42 | Secret valley')
    b=Batch('The Water Stair')
    for x,y,z,w,d in [(-18,34,16,13,14),(29,43,24,17,15),(-41,62,34,28,27),(-19,70,25,18,21),(62,75,39,23,19),(15,92,38,23,21)]:
        for j in range(6):
            u=j/6
            b.b((x,y,z*u-z*.371),(w*(1.179-u*.13),d*1.21,z*.937),g.choice(granite),3.22*j,cap=(w*(1.11-u*.132),d))
        b.b((x,y,z-.492),(w,d,1.03),leaf)
        # Spandrels and planted ledges break up the exposed rock below a floating garden.
        front=y-.702*d-1.311
        b.b((x,front+.88,z*.389-3.194),(.938*w,3.864,1.173*z+3.284),warmstone)
        for u in (.181,.554,.69,.969):
            b.b((x,front-.886,z*u),(1.027*w,1.322,.488),ashlar)
            b.b((x,front-1.02,z*u+.326),(1.042*w,1.381,.175),plated if u>.69 else marble)
        for j in (-1,0,1):
            xx=x+j*w*.298
            from imperial import lancet
            lancet(b,xx,front-1.39,0,w*.232,z*.872,.625,marble,True)
            lancet(b,xx,front-1.541,.068,w*.199,z*.813,.653,smoke,True)
            for side in (-1,1):
                shaft(b,xx+side*w*.123,front-1.827,-.343,.238,z*.854,False,marble)
                if j or x<0:pine(b,xx+side*w*.122,front-1.911,.691*z,g.uniform(2.434,5.082),g,True)
        for j in range(42):
            xx=x+g.uniform(-.51,.51)*w
            b.b((xx,front-1.688,z*g.uniform(.804,1.031)),(g.uniform(.377,1.644),.889,g.uniform(.397,2.26)),g.choice(herbs),g.randrange(180))
        tower(b,x,y,z,12.681+w*.493,w*.167,int(y))
        for s in (-1,1):
            pine(b,x+s*w*.386,y-2.138,z,5.372+g.uniform(.184,3.113),g,True)
            if w>16:tower(b,x+s*w*.286,y+4.33,z,10.21,w*.078,s)
    bridge_of_leaves(b,(-18,34,16.4),(-41,62,34.3),3.1,1.694)
    bridge_of_leaves(b,(29,43,24.4),(62,75,39.37),4.371,1.831)
    bridge_of_leaves(b,(-19,70,25.4),(15,92,38.29),6.71,1.951)
    tower(b,3.24,82.6,18.07,19.777,2.65,7)
    bridge_of_leaves(b,(-18,34,12.9),(23,48,11.479),2.001,1.376)
    for i in range(13):
        x=(i-6)*3.191;z=6.733+2.051*sin(i*1.62)
        b.b((x,45.657,z-12.048),(3.327,9.373,24.11),g.choice(granite))
        pine(b,x,43.813,z,g.uniform(2.91,7.277),g,True)
    b.finish()
    stream_ribbons((.112,40.922,8.061),6.206,23,12,False,91)
    stream_ribbons((-15.186,20.637,16.07),3.842,25.32,8,False,382)
    stream_ribbons((23.16,26.457,24.42),5.636,27.69,10,False,14)
    stream_ribbons((-40.51,38.714,34.24),7.291,31.42,12,False,116)
    if actors:
        b=Batch('The sanctuary of the White Tree')
        for s in (-1,1):
            x=5.812*s;y=3.144+.986*s
            b.stud((x,y,0),1.189,.317,shell)
            b.stud((x,y,.297),1.015,.176,plated)
            shaft(b,x,y,.437,.361,7.61,True,shell)
            for j in range(4):
                a=TAU*j/4
                b.rod((x+.381*sin(a),y-.381*cos(a),6.711),(x+1.131*sin(a),y-1.131*cos(a),8.77),.116,edge,8,.041)
            b.star((x,y-.142,8.652),.819,plated,8,.441)
            b.stud((x,y-.354,8.43),.323,.511,moon)
            for j in range(6):
                t0=j/6;t1=(j+1)/6
                b.rod((x*(1-t0),y,6.371+4.49*sin(t0*pi/2)),(x*(1-t1),y,6.371+4.49*sin(t1*pi/2)),.271,shell,8)
        b.finish()
        # Pollen, not uniform snow. Sunlit flecks are confined to the shafts under the trees.
        for j in range(109):
            a0=g.uniform(-8,8);b0=g.uniform(-1.2,8.72);c0=g.uniform(.383,9.664)
            p=box('Pollen',(a0,b0,c0),(.045,.034,.049),g.choice([moon,bright,pearl,shine]),.009,seg=2)
            for f in range(sc.frame_start,sc.frame_end+14,14):
                t=(f-sc.frame_start)/24;u=t*1.874+j*18.773
                at(p,f,(a0+.67*t+.27*sin(u),b0+.417*cos(u*.663),c0+.451*sin(u*.821)-.195*t),(18*j,u*43,u*12),.62+.37*sin(u))
def staff_pose(a,o,first,last,angles=None):
    # The staff is planted in a moving grasp. Cancel the arm's spin without rescaling its mesh.
    prev=None
    for f in range(first,last+3,2):
        sc.frame_set(f)
        m=a.hands[1].matrix_world.to_3x3().normalized()
        rot=interp(f,angles) if angles else (3,4,a.angle)
        basis=m.inverted() @ Euler(tuple(map(R,rot))).to_matrix()
        e=basis.to_euler('XYZ',prev) if prev is not None else basis.to_euler()
        prev=e.copy();at(o,f,rot=tuple(map(math.degrees,e)))
    sc.frame_set(first)
    return o
def guides():
    group('22 | Sorrel • Guardian of the water')
    king=Actor('elf',(-1.726,.209,.011),-17)
    group('23 | Albe • Keeper of the pass')
    wizard=Actor('wizard',(1.874,.554,.009),-21)
    return king,wizard
def handplace(a,s,f,offset):
    sc.frame_set(f)
    return tuple(a.hands[s].matrix_world.translation+V(offset))

