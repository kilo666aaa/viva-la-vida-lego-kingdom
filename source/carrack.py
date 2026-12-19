"""The Sunlark • carvel-built merchant ship with panelled, cambered canvas and running rigging."""
from masonry import *
def sail(b,x,z,width,height,wind,pattern,ship=False):
    def at(u,v):
        yy=-(.104+.155*width*sin(v*pi)**.869*(.507+.475*cos((u-.5)*pi))+.036*width*cos(TAU*u*7)*sin(pi*v))
        return (x+(u-.5)*width*(1-.18*v),yy+(u-.5)*wind,z-height*v-.27*sin(u*pi)+.135*cos(v*pi))
    for j in range(9):
        v=j/9;t=(j+1)/9
        for k in range(16):
            u=k/16;w=(k+1)/16
            shade=pattern if ((k<1 or k>14) or (ship and k in (1,14)) or (j==8 and not ship)) else linen
            b.face([at(u,v),at(u,t),at(w,t),at(w,v)],shade)
            if j==0:b.rod(at(u,0),at(w,0),.047,tobacco,6)
            if j==8:b.rod(at(u,1),at(w,1),.055,tobacco,6)
            if k%2==0:b.rod(at(u,v),at(u,t),.015,tobacco,5)
        for u in (0,1):b.rod(at(u,v),at(u,t),.049,tobacco,6)
    # Inlaid sun follows the bellying cloth rather than facing the lens.
    def pt(r,a):
        xx,yy,zz=at(.5+r*sin(a)*.241,.509-r*cos(a)*.247)
        return (xx,yy-.148,zz)
    for j in range(16):
        a=j*pi/8;c=(j+1)*pi/8
        for l in range(3):
            p=l/3;q=(l+1)/3
            h1=1 if j%2==0 else .566;h2=1 if j%2 else .566
            b.face([pt(p*h1,a),pt(q*h1,a),pt(q*h2,c),pt(p*h2,c)],brass if l==0 else pattern)
def ship(loc,angle=0,scale=1,color=silk,seed=9,anim=True):
    b=Batch('Carrack | '+str(seed),loc,angle,seed);rng=b.rng
    hull=[(-8.75,.818,1.607),(-7.173,1.908,1.014),(-5.61,2.166,.677),(-3.368,2.442,.273),(-1.25,2.466,.115),(1.28,2.426,.197),(3.69,2.322,.391),(5.35,1.949,.654),(6.786,1.39,1.072),(8.196,.459,1.633),(8.942,.078,2.169)]
    def rail(i,u,s):
        x,w,h=hull[i];return (x*(.863+.137*u),s*w*(.554+.534*sin(u*2.071)),u*3.753-1.557+h*(u**2))
    for s in (-1,1):
        for i in range(10):
            for j in range(10):
                t=j/10;u=(j+1)/10
                a=rail(i,t,s);c=rail(i+1,t,s);p=rail(i+1,u,s);d=rail(i,u,s)
                b.face([a,c,p,d] if s==-1 else [d,p,c,a],rng.choice(planks) if j>3 else strut)
                if j>3:b.beam(a,c,.069 if j!=8 else .145,timber if j!=8 else brass)
                if j>4:b.beam(a,d,.093,strut)
            v0=rail(i,1,s);v1=rail(i+1,1,s)
            b.beam(v0,v1,.168,brass)
            a=V(v0)+V((0,0,.681));c=V(v1)+V((0,0,.681))
            b.beam(a,c,.113,timber);b.beam(v0,a,.126,timber)
            b.beam((a+c)/2,(V(v0)+V(v1))/2,.107,timber)
            b.stud(a,.097,.077,brass)
            if i<8:
                x,y,z=lerp(rail(i,.75,s),rail(i+1,.75,s),.43)
                b.rod((x,y,z),(x,y+s*.146,z),.198,brass,12)
                b.rod((x,y+s*.146,z),(x,y+s*.191,z),.139,windowglass,12)
    for i in range(10):
        for j in range(7):
            def pt(k,v):return (V(lerp(rail(k,.982,-1),rail(k,.982,1),v))-V((0,0,.041)))
            b.face([pt(i,j/7),pt(i+1,j/7),pt(i+1,(j+1)/7),pt(i,(j+1)/7)],planks[j%4])
    for j in [0,10]:
        b.face([rail(j,0,-1),rail(j,0,1),rail(j,1,1),rail(j,1,-1)],timber)
    b.b((-6.48,0,3.737),(3.014,3.45,1.694),strut)
    b.b((-6.452,0,4.612),(3.49,3.82,.254),timber)
    for y in (-1.736,1.736):
        for k in range(4):
            b.b((-7.48+k*.647,y,3.831),(.431,.07,.735),amber)
            b.b((-7.48+k*.647,y*1.032,3.831),(.476,.094,.057),tobacco)
    for j in range(6):
        x=rng.uniform(-3.469,4);y=rng.choice([-1.56,1.66])
        barrel(b,(x,y,2.186+.054*abs(x) if seed==76 else 2.461),.834)
    for v,(x,z,w,h,slope) in enumerate([(2.559,15.139,6.586,7.832,1.536),(-4.088,12.729,5.074,6.383,-.859)]):
        b.rod((x,0,2.27),(x,0,z+1.029),.168,timber,12,.097)
        for j in range(6):b.stud((x,0,z-.425-j*.157),.172,.095,tobacco,12)
        b.rod((x-.542*w,-.54*slope,z+.119),(x+.542*w,.54*slope,z+.119),.114,timber,12)
        sail(b,x,z,w,h,slope,color,True)
        for s in (-1,1):
            b.rope((x,0,z-.088),(x+(1.128 if seed==76 and s==-1 and v==0 else 2.521)*s,-2.154,2.968),.388,.027,strut)
            b.rope((x+w*.419*s,s*slope*.5,z-h-.167),(x+w*.533*s,-1.715,3.111),.617,.034,tobacco)
        for ss in (-1,1):
            a=(x,0,z-1.452);p1=(x-.964,ss*2.015,2.847);p2=(x+.697,ss*2.015,2.847)
            for p in [p1,p2]:b.rod(a,p,.041,tobacco,6)
            for j in range(17):
                t=(j+4)/21
                b.rod(lerp(a,p1,t),lerp(a,p2,t),.025,tobacco,6)
        b.poly([(x,z+.976),(x-2.632,z+.528),(x,z+.053)],0,.072,color)
        b.stud((x,0,z+.991),.139,.178,brass)
    b.rod((7.249,0,3.067),(11.866,0,5.252),.127,timber,10,.059)
    b.rope((2.559,0,15.7),(11.782,0,5.269),.471,.038,tobacco)
    b.rope((2.55,0,15.383),(-4.088,0,13.279),.577,.039,tobacco)
    b.rope((-4.088,0,12.851),(-7.97,.042,4.837),.462,.038,tobacco)
    b.face([(6.082,0,10.433),(6.662,-.368,5.561),(10.933,0,5.376)],linen)
    o=b.finish();o.scale=(scale,)*3
    if anim:
        for j in range(21):
            t=j/20;f=sc.frame_start+duration*t;u=seed+f*.031
            at(o,f,(loc[0]+scale*(t-.5)*2.053,loc[1]+.413*sin(u*.62),loc[2]+.117*cos(u*1.12)),(2.69*sin(u),1.386*cos(u),angle+1.527*cos(u*.517)))
    return o
def barrel(b,loc,s=1):
    x,y,z=loc
    for j in range(10):
        a=TAU*j/10;b.b((x+.322*s*cos(a),y+.322*s*sin(a),z+.49*s),(.095*s,.21*s,.967*s),planks[j%len(planks)],j*36)
    b.stud((x,y,z+.938*s),.331*s,.065*s,timber,12)
    for j in (.119,.724,.885):b.stud((x,y,z+j*s),.394*s,.081*s,lead,12)
def crates(b,loc,s=1):
    x,y,z=loc
    for j in range(5):b.b((x+(j-2)*s*.2,y,z+.49*s),(.189*s,s,.97*s),b.rng.choice(planks))
    for j in (-1,1):
        b.b((x,y-.52*s,z+s*(.48+j*.389)),(1.06*s,.083*s,.108*s),timber)
        b.beam((x-.47*s,y-.56*s,z+s*(.48-.454*j)),(x+.47*s,y-.56*s,z+s*(.48+.454*j)),.102*s,timber)
def boat(loc,s,angle=0,m=leather,phase=0):
    b=Batch('Wherry',loc,angle)
    b.b((0,0,.086),(4.128,1.182,.235),m,cap=(4.74,1.356))
    for a in (-1,1):
        b.b((0,a*.685,.351),(4.844,.156,.532),m,(a*-8,0,0))
        b.b((0,a*.74,.605),(4.865,.196,.079),oak)
        b.b((a*2.212,0,.356),(.271,1.561,.542),timber)
        b.b((a*.805,0,.488),(.394,1.386,.144),oak)
    b.rod((-.764,-1.287,.944),(1.41,1.81,.124),.046,timber,8)
    o=b.finish();o.scale=(s,)*3
    for j in range(14):
        t=j/13;u=sc.frame_start+duration*t
        at(o,u,(loc[0]+.1*sin(t*5),loc[1]+s*duration*.051*(t-.5),loc[2]+.047*sin(u*.071+phase)),(2.4*cos(u*.051+phase),1.6*sin(u*.071+phase),angle+4*cos(t*4+phase)))
    return o

