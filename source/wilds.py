"""Contours of the river country. Hand-seeded alpine shelf, stepped crags, meadow and woodland."""
from masonry import *
from air import *
from flight import *
def pine(b,x,y,z,h,rng,near=False):
    g=rng;radius=g.uniform(.146,.245)*h
    m=g.choice([0,0,1,2,3,4])
    hues=[('143D35','1D5945','316946'),('153F3A','245247','397C65'),('194036','366640','629247'),('213C30','42692E','628544'),('133A42','1E5950','2D6A51')]
    p=[mat('Forest | '+c,c,0,.47) for c in hues[m]]
    b.stud((x,y,z-h*.088),h*.046,h*.679,timber,7)
    for k in range(3 if not near else 5):
        a=k/(5 if near else 3)
        r=radius*(1-.76*a)
        ht=h*(.38 if near else .458)
        low=z+h*(.217+a*.668)
        d=g.random()*.084*h
        b.rod((x,y,low),(x+d*.192,y,low+ht),r,p[0 if k==0 else 1 if k<=2 else 2],7,r*.117)
        if near:
            for i in range(7):
                A=TAU*i/7+k*.651
                xx=x+.676*r*cos(A);yy=y+.676*r*sin(A)
                b.b((xx,yy,low+.423),(.693*r,.548*r,.197*h),p[g.choice([0,1,1,2])],math.degrees(A),cap=(.216*r,.324*r))
                if i%2:b.stud((xx,yy,low+.426+.098*h),.114*r,.084,p[2])
    if near:b.stud((x+.02,y,z+1.111*h),.073*h,.129,p[2])
def deciduous(b,x,y,z,h,rng,near=False,fall=False):
    g=rng;mats=[mat('Canopy '+c,c,0,.448) for c in (['C2521F','D9902E','EDAD26','A83716','937127'] if fall else ['276244','65972E','4B7D38','63913A','3A843C'])]
    b.stud((x,y,z-.17),h*.067,h*.697,timber)
    for j in range(7 if near else 4):
        a=TAU*j/4+g.uniform(-.39,.39)
        x1=x+h*.193*cos(a);y1=y+h*.194*sin(a);z1=z+h*g.uniform(.47,.846)
        if near:b.beam((x,y,z+.264*h),(x1,y1,z1),h*.062,timber)
        s=h*g.uniform(.267,.451)
        co=g.choice(mats);b.b((x1,y1,z1),(s,s,.764*s),co,math.degrees(a))
        if near:
            for k in range(3):
                b.stud((x1+(k-1)*s*.272,y1,z1+.383*s),s*.127,s*.087,co)
    b.b((x,y,z+h*.843),(.39*h,.37*h,.25*h),g.choice(mats))
def ridgeheight(x,y):
    return (sin(.033*x+1.48*cos(y*.027)) + .78*cos(.041*y+.0139*x) + .433*sin(.068*x-.053*y) + .228*sin(.144*y-.118*x) + .147*cos(.263*x+.149*y))*.39
def peaks(x,y):
    t=max(.0,(y-113)/521)
    main=20+225*t+87*sin(.0202*x+.006*y)*t+61*cos(x*.042-.067*y)*t
    high=65*exp(-((x+138)/184)**2-((y-338)/59)**2)+111*exp(-((x-183)/116)**2-((y-405)/78)**2)
    fold=ridgeheight(x*.391,y*.337)*65+ridgeheight(x*.959,y*.795)*22
    course=54+sin(y*.022)*79
    creek=max(0,1-abs(x-course)/109)
    return max(-5,(main+high+fold)*(1-.759*creek*max(0,1-t)))
def wilderness(start=220,behind=0,span=630,reduced=False,seed=825):
    from snowline import mountain
    return mountain(start,behind,span,reduced,seed)
def early_blockout(start=220,behind=0,span=630,reduced=False,seed=825):
    group('40 | The wild • Alps & firs')
    g=random.Random(seed)
    stone1=[mat('Rock '+c,c,0,.774) for c in ('596267','535861','746E6A','696963','6C787A','797972','606565')]
    grass=[mat('Grass '+c,c,0,.752) for c in ('57733B','566D36','647C42','7B8E44','457047','759A53','3F7043')]
    snow=[mat('Ice '+c,c,0,.557) for c in ('DEE6EB','FFF9E2','C8D5E3','ABC6E1')]
    step=14 if reduced else 9
    count=0
    for section in range(0,5):
        b=Batch('Escarpment %d'%section,(0,behind,0),rng=seed+section)
        y0=start+section*step*9
        for row in range(9):
            y=y0+step*row
            for x in range(-span,span,step):
                X=x+step*.27*(row%2)
                def alt(u,v):
                    e=ease(v,start-11,start+112)
                    h=max(0,21+12*ridgeheight(u,v)+.193*(v-start))
                    return mix(h,peaks(u,v)*.79,e)
                H=alt(X,y)
                front=alt(X,y-step);left=alt(X-step,y)
                z=round(H/1.48)*1.48
                snowing=z>148+22*sin(.037*x)
                steep=abs(front-H)+abs(left-H)>step*2.42
                iswood=(not steep and z<106 and z>1)
                m=g.choice(snow if snowing else grass if iswood else stone1)
                base=-22.0
                w=step*1.043
                z1=z-(1.3 if iswood else 2.3)
                b.b((X,y,(base+z1)*.5),(w,step*1.057,z1-base),g.choice(stone1))
                if z>37 and z-front>6.9:
                    for level in range(1,1+min(5,int((z-front)/6))):
                        v=g.uniform(4.9,9.8);q=z1-level*6.85
                        b.b((X+g.uniform(-.9,.9),y-.43*step,q),(w*1.11,v,7.7),g.choice(stone1),g.uniform(-6,6),cap=(w*.957,.73*v))
                        if q<131 and g.random()>.33:pine(b,X,y-.755*step,q+3.12,g.uniform(4,9),g)
                b.b((X,y,(z+z1)/2),(w,1.067*step,z-z1),m,cap=(step*.927,step))
                if z>6 and not iswood:
                    for k in range(g.choice([1,2,3])):
                        s=g.uniform(.36,.641)*step
                        h=g.uniform(.35,1.73)*step
                        b.b((X+g.uniform(-.28,.27)*step,y+g.uniform(-.32,.23)*step,z+h*.193),(s,s,h),m if k==0 else g.choice(stone1) if not snowing else g.choice(snow),g.uniform(-21,19),cap=(s*g.uniform(.62,.951),s*g.uniform(.66,.931)))
                if iswood and g.random()<.86:
                    for k in range(g.choice([1,2,2,3,4])):
                        dx=X+g.uniform(-.383,.386)*step;dy=y+g.uniform(-.4,.35)*step
                        pine(b,dx,dy,z-.55,g.uniform(4.1,11.448),g);count+=1
                elif not snowing and z<141 and g.random()<.31:
                    pine(b,X,y,z,g.uniform(4.181,9),g);count+=1
        b.finish()
    print('@@ canopy',count,flush=True)
def flowers(b,x,y,z,g,ss=1):
    for j in range(g.randint(3,7)):
        h=g.uniform(.133,.413)*ss
        dx=x+ss*g.uniform(-.292,.292);dy=y+ss*g.uniform(-.219,.278)
        t=g.choice(herbs)
        b.beam((dx,dy,z),(dx+.028,dy,z+h),.019*ss,t)
        b.b((dx+.013,dy,z+.39*h),(.051*ss,.184*ss,.038*ss),t,(29,g.randrange(-42,30),g.randrange(180)))
        m=g.choice(petals)
        for k in range(5):
            a=k*TAU/5
            b.stud((dx+.053*ss*cos(a),dy+.053*ss*sin(a),z+h),.049*ss,.037*ss,m,6)
        b.stud((dx,dy,z+h+.01*ss),.042*ss,.057*ss,bright,7)
def meadow(pos=(0,0,0),near=True,trees=True):
    group('41 | Alpine garden')
    moss=surf('Sod','618B38','plaster')
    m=[surf('Sod • '+c,c) for c in ('7B9F49','8C9F44','4C7D33','5B822F','4A843D','718536')]
    b=Batch('Wildflowers and thyme',pos,rng=1176);g=b.rng
    b.b((0,1,-2.583),(48,35,5.097),moss)
    for i in range(-12,13):
        for j in range(-6,10):
            x=i*1.939;y=j*1.875
            z=0 if abs(x)<4.72 and abs(y)<3.05 else round((.333*sin(i*.715)+.331*cos(j*.812)+.07*abs(i)+.037*j)*4)*.205
            z=max(0,z)
            if abs(x)<4 and y<-3:z=0
            ground=g.choice(m)
            b.b((x,y,z-.359),(1.93,1.86,.698),ground)
            if abs(x)<1.646 and abs(y)<2.3:continue
            if abs(x)<6 and -6.2<y<5.2:
                if g.random()<.716:flowers(b,x+g.uniform(-.59,.55),y+g.uniform(-.38,.381),z,g,g.uniform(1.065,1.751))
                for j0 in range(19):
                    p=x+g.uniform(-.93,.93);q=y+g.uniform(-.91,.91)
                    h=g.uniform(.068,.372)
                    b.b((p,q,z+.388*h),(.043,.084,h),g.choice(herbs),(g.randrange(-38,40),g.randrange(-23,37),g.randrange(180)),cap=(.023,.061))
            elif g.random()<.283:
                bunch(b,x,y,z+.162,g.uniform(1.36,2.229))
            if trees and abs(x)>6.86 and g.random()<.183:
                if i%3==0:deciduous(b,x,y,z,g.uniform(3.16,6.514),g,True,i%2==0)
                else:pine(b,x,y,z,g.uniform(4.61,9.132),g,True)
            for s in (-.5,.5):
                if g.random()<.39:b.stud((x+s,y+.477,z-.012),.212,.078,ground,12)
    return b.finish()
def ridge_village(valley=False):
    from snowline import tended_village
    return tended_village(valley)
def earlier_village(valley=False):
    group('42 | The high passes')
    g=random.Random(152)
    for i in range(5):
        b=Batch('Slopes • '+str(i),rng=17+i)
        for j in range(6):
            y=21+i*36+j*6
            for k in range(-28,29):
                x=6*k
                h=7.27+(i*6+j)*1.964+4.54*sin(x*.0728+y*.033)+.024*abs(x-7)+12.184*ridgeheight(x,y)-19*exp(-((x+26-y*.173)/26)**2)
                if valley:
                    h-=max(0,21.317-y*.179)*(1-.53*min(abs(x)/51,1))
                    h-=8.186*exp(-((x-4+y*.007)/15.56)**2)
                h=round(h*.45)/.45
                cliff=g.choice(granite);green0=g.choice(herbs)
                b.b((x,y,h-21.118),(6.117,6.124,40),cliff)
                b.b((x,y,h-.861),(6.146,6.063,1.724),green0)
                if g.random()<.712:
                    for l in range(g.randrange(1,5)):pine(b,x+g.uniform(-2.418,2.343),y+g.uniform(-2.412,2.376),h,g.uniform(3,9),g)
                else:
                    for l in range(2):
                        b.b((x+g.uniform(-2,2),y-2.618,h+g.uniform(-.373,.35)),(3.935,2.135,g.uniform(.76,4.908)),cliff,g.randrange(-19,18),cap=(2.08,1.927))
                    if g.random()<.26 and (abs(x)>22 or y>92):
                        facade(173+i*173+j+k,(x,y-1.021,h),g.uniform(-23,24),g.randrange(2,4),5,5,0,store=False)
        b.finish()
def bright_sky(p,mode='day'):
    # The sphere provides a visible solar limb in the same direction as the sun.
    o=orb('Solar limb',p,11.67,mat('Daystar','FFF5B4' if mode!='night' else 'C3E6FF',0,.27,7.15),n=72)
    o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False
    return o

