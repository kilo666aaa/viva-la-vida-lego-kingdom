"""Vesper Sound • Merchant houses of the noon, the tide, the reed and the lantern.
All ropes, hull strakes, figureheads, castellated cabins, spars, flags and crew are geometry.
Hull centre at sea level, bow points along local +X. Dimensions before trim are in metres.
"""
from carrack import *
from math import atan2
oldred=surf('Ship • claret lacquer','962028','wood',.293,.124)
blueoak=surf('Ship • blue galley','123759','wood',.295,.122)
jadeoak=surf('Ship • river jade','066769','wood',.319,.147)
scarves=surf('Madder silk • standard','D12830','canvas',.321,.059)
stormcloth=surf('Sunset indigo • standard','174F90','canvas',.351,.07)
saffron=surf('Saffron • woven','E78828','canvas',.371,.077)
seasilk=surf('Grass silk • blown','0E9185','canvas',.339,.066)
winecloth=surf('Strawberry • woven','802140','canvas',.349,.075)
linen0=surf('Canvas • bleached','FFE5AF','canvas',.387,.033)
seaedge=surf('Ship • honey-gold','FEBC55','iron',.241,.472)
umber=surf('Ship • hull under tar','271F26','wood',.366,.136)
portlight=mat('Ship • lantern behind glass','FFB454',.041,.178,4.454)
moonfoam=mat('Wake • glazed salt','B1DFD9',.137,.25,.216)
tealfoam=mat('Wake • spindrift','64BEB8',.131,.273,.094)
glintsea=mat('Wake • quiet','2DACAD',.194,.239)
sunlash=mat('Wake • sunlit flakes','FFDA91',.112,.205,.286)
sea0=surf('Ship • copper bottom','453129','wood',.36,.28)
def postlight(b,x,y,z,r=.32):
    for i,h,c in [(0,.31,strut),(.26,.11,seaedge),(.412,1.371,portlight),(1.755,.171,seaedge)]:
        b.stud((x,y,z+r*i),r*(.663 if i==.412 else .834),h*r,c,8)
    b.rod((x,y,z+1.824*r),(x,y,z+2.611*r),.96*r,brass,8,.127*r)
    b.stud((x,y,z+r*2.49),.208*r,.353*r,seaedge,8)
    for u,v in [(1,0),(-1,0),(0,1),(0,-1)]:
        b.stud((x+u*r*.67,y+v*r*.67,z+r*.271),r*.076,r*1.54,lead,6)
def sailor(b,p,col,angle=0,size=1,wave=False):
    t=basis(angle);q=V(p);s=size
    def tr(x,y,z):return q+t@V((x*s,y*s,z*s))
    def plate(x,y,z,w,d,h,m,c=None):
        b.b(tr(x,y,z),(w*s,d*s,h*s),m,angle,cap=((c*s,d*s) if c else None))
    for i in (-1,1):
        plate(.146*i,-.018,.251,.271,.374,.513,navy)
        plate(.146*i,-.061,.085,.295,.416,.171,umber)
        a=tr(i*.294,0,.97);j=tr(i*.475,-.101,1.427 if wave and i>0 else .726);k=tr(i*.421,-.336,1.671 if wave and i>0 else .617)
        b.rod(a,j,.121,col,7);b.rod(j,k,.112,col,8);b.rod(k,k+t@V((0,-.114*s,.046)),.122*s,skin,9)
    plate(0,0,.787,.666,.37,.593,col,.508);plate(0,-.002,.568,.676,.378,.116,brass)
    b.stud(tr(0,0,1.093),.293*s,.477*s,skin,12)
    for i in (-1,1):b.rod(tr(i*.109,-.257,1.334),tr(i*.109,-.28,1.334),.028*s,black,7)
    b.stud(tr(0,0,1.493),.382*s,.068*s,umber,12)
    b.stud(tr(0,0,1.557),.291*s,.16*s,col,12)
    b.stud(tr(0,0,1.702),.102*s,.064*s,brass,10)
def banner_at(parent,at0,length,width,cloth,emblem,seed,alive=True):
    b=Batch('Silk | streaming guidon',at0)
    def pt(u,v):
        return (-length*u,.093*length*(sin(u*6.3+seed)-sin(seed))+.049*length*sin(v*pi)*u,-width*(v*(1-u*.291)+.15*u)+.071*length*sin(u*4.267))
    for k in range(13):
        for j in range(4):
            if k>10 and j in (1,2):continue
            u0=k/13;u1=(k+1)/13;v0=j/4;v1=(j+1)/4
            b.face([pt(u0,v0),pt(u1,v0),pt(u1,v1),pt(u0,v1)],emblem if k in (1,2,9) else cloth)
    o=b.finish(parent)
    if alive:
        for i in range(19):
            f=sc.frame_start+duration*i/18;u=.127*f+seed
            at(o,f,rot=(9*cos(u*.71),5.7*sin(u),12.61*cos(u*.6)))
    return o
def square_canvas(b,x,z,w,h,oblique,c,e,pattern=0,full=True):
    # Sail billow is strongest in its belly. Spar, boltrope, stitched stripes and heraldry follow it.
    def pt(u,v,relief=0):
        return (x+w*(u-.5)*(1-.143*v)+v*.237,
                oblique*(u-.5)-w*(.036+.146*sin(v*pi)**.86*(.67+.33*sin(pi*u))+.016*cos(u*TAU*6)*sin(pi*v))-.049-relief,
                z-h*v-.237*sin(pi*u)+.117*cos(v*pi)+.239*(1-v)*(u-.5))
    def patch(uv,c0,s=.055):b.face([pt(a,k,s) for a,k in uv],c0)
    for k in range(16):
        for j in range(10):
            u=k/16;v=j*.1;du=u+.0625;dv=v+.1
            t=c if (k in (0,15) or j in (0,9)) else linen0
            if pattern==0 and (k in (1,14) or j in (1,8)):t=c
            if pattern==1:t=linen0 if j in (0,9) or k in (0,15,1,14) else c
            if pattern==2:t=(c if ((k//2)%2) else linen0)
            if pattern==3:t=(e if j in (8,9) else c if k in (0,1,14,15) else linen0)
            if j==9 and k%4 in (0,3) and pattern==1:t=e
            patch([(u,v),(u,dv),(du,dv),(du,v)],t,0)
            if full and k%2==0:b.rod(pt(u,v,.009),pt(u,dv,.009),.021,brass if k in (2,14) else tobacco,5)
            if j in (0,9):
                v0=1 if j==9 else 0
                b.rod(pt(u,v0),pt(du,v0),.059,seaedge if j==9 else tobacco,6)
            if k in (0,15):
                uu=0 if not k else 1
                b.rod(pt(uu,v),pt(uu,dv),.065,tobacco,6)
    if pattern!=2:
        m=linen0 if pattern==1 else c
        def badge(rad,shape,col,dy):
            n=24
            for i in range(n):
                def mark(j,k):
                    a=j*TAU/n;f=rad*(1. if j%2==0 else shape)*k
                    return (.5+sin(a)*f,.497+cos(a)*f*min(1.29,w/h))
                for k in range(3):
                    a=k/3;d=(k+1)/3
                    patch([mark(i,a),mark(i,d),mark(i+1,d),mark(i+1,a)],col,dy)
        badge(.265,.567,m,.088);badge(.116,1,seaedge,.131);badge(.056,.94,oldred if pattern!=1 else c,.18)
    a0=V(pt(0,0));a1=V(pt(1,0));a0.z=z+.12;a1.z=z+.12
    vec=(a1-a0).normalized()
    b.rod(a0-.571*vec,a1+.571*vec,.121 if w<6 else .188,timber,10)
    for i in (-1,1):
        endp=a1 if i==1 else a0
        b.rod(endp+.389*i*vec,endp+.591*i*vec,.208,seaedge,10)
        b.rope(pt(.5+.5*i,1),(x+i*w*.475,-2.591,4.761),.481,.053,tobacco)
        b.rope((x,0,z+1.119),tuple(endp+.371*i*vec),.237,.056,umber)
def mast(b,x,h,mark,lookout=True,full=True):
    b.rod((x,0,3.103),(x,0,h),.284,timber,12,.124)
    for v in [4.9,h-1.321,h-.294,h, h*.648]:
        b.stud((x,0,v),.29 if v<h*.72 else .205,.191,seaedge,10)
    for side in (-1,1):
        top=(x,0,h*.846);base1=(x-1.966,side*2.951,4.316);base2=(x+1.021,side*2.951,4.316)
        for k in range(4):
            foot=lerp(base1,base2,k/3)
            b.rod(top,foot,.061 if k%3==0 else .033,umber,6)
            b.rod(foot,V(foot)+V((0,0,.346)),.114,tobacco,6)
        if full:
            for j in range(22):
                u=.134+.866*j/22;b.rod(lerp(top,base1,u),lerp(top,base2,u),.032,tobacco,6)
    if lookout:
        z=h*.656
        b.rod((x,0,z),(x,0,z+.511),.661,umber,14,1.324)
        b.stud((x,0,z+.511),1.337,.686,mark,14)
        for zz in (.512,1.19):b.stud((x,0,z+zz),1.37,.134,seaedge,14)
        for i in range(14):
            a=i*TAU/14
            b.stud((x+1.323*cos(a),1.323*sin(a),z+.573),.076,.64,brass,8)
def tapestry(b,x,z,w,h,cloth,kind=1):
    # Raked junk and lateen rig. Fans are radial rather than repeated square sails.
    A=[(0,-.173,0),(.38,-.262,.019),(.805,-.123,.207),(1,.191,.693),(.741,.104,.941),(.296,-.192,1),(0,-.174,.942)]
    if kind==0:A=[(0,0,0),(1,-.096,.096),(.08,-.017,1)]
    def atp(u,v,a):
        return (x+(u-.521)*w, v*w*.42-.084*w*sin(u*pi)*sin(a*pi)-.121,z+h*a)
    hub=(.052,-.132,.02)
    for j in range(1,len(A)):
        v1=A[j];v2=A[(j+1)%len(A)] if j+1<len(A) else A[0]
        for u in range(5):
            for v in range(4):
                def p(t,k):return atp(*lerp(hub,lerp(v1,v2,t/5),k/4))
                m=cloth if j%3 or kind==0 else saffron
                if v==3 and j in (1,2,3):m=linen0
                b.face([p(u,v),p(u+1,v),p(u+1,v+1),p(u,v+1)],m)
                if u==0:b.rod(p(0,v),p(0,v+1),.087,timber,7)
                if v==3:b.rod(p(u,4),p(u+1,4),.083,seaedge,7)
    b.rod(atp(*A[0]),atp(*A[-1]),.117,strut,8)
    b.rod(atp(*A[0]),atp(*A[1]),.122,timber,8)
    b.rope(atp(*A[-1]),atp(*A[1]),.353,.039,tobacco)
def ocean_hull(b,mark,kind,portrait=False):
    ribs=[(-14.5,2.971,2.228),(-13.8,3.456,2.),(-11,3.783,1.378),(-8,3.997,.691),(-5,4.116,.373),(-1.42,4.217,.049),(2.26,4.193,.097),(5.561,4.022,.271),(8.747,3.463,.515),(11.677,2.696,1.013),(13.976,1.471,1.666),(15.593,.279,2.346),(16.071,.076,2.677)]
    def pt(i,u,s,over=0):
        x,w,d=ribs[i]
        return (x*(.838+.162*u)+u**5*.39,s*(w*(.52+.509*sin(1.768*u))+over),5.49*u-1.862+d*u**3)
    for s in (-1,1):
        for i in range(len(ribs)-1):
            for j in range(12):
                u=j/12;v=(j+1)/12
                a=pt(i,u,s);c=pt(i+1,u,s);d=pt(i+1,v,s);f=pt(i,v,s)
                m=(sea0 if j<4 else umber if j in (4,8) else mark if j>8 else b.rng.choice(planks))
                b.face([a,c,d,f] if s<0 else [a,f,d,c],m)
                if j>=4:
                    b.beam(a,c,.15 if j in (5,8,9,11) else .054,seaedge if j in (5,9,11) else strut)
                    b.beam(a,f,.145,timber if j<9 else brass)
            a=V(pt(i,1,s));c=V(pt(i+1,1,s))
            b.beam(a,c,.24,seaedge)
            for z in (.393,.884):b.beam(a+V((0,0,z)),c+V((0,0,z)),.117 if z<.8 else .193,brass if z<.8 else mark)
            n=max(1,int((c-a).length/.721))
            for k in range(n):
                q=a.lerp(c,k/n);b.stud(q,.093,.955,timber,8);b.stud(q+V((0,0,.935)),.129,.118,seaedge,8)
            if i<10:
                for u in ((.245,.749) if i not in (0,1,9) else (.489,)):
                    a=V(lerp(pt(i,.814,s,.033),pt(i+1,.814,s,.033),u))
                    d=V((0,s,0))
                    for r,t,m in [(.292,.079,umber),(.245,.109,seaedge),(.171,.141,portlight if (i+int(7*u))%4 else windowglass)]:
                        b.rod(a,a+d*t,r,m,12)
            if i in (2,4,6,8,9):
                x,y,z=pt(i,.583,s,.059)
                b.beam((x,y,z-.463),(x+.373,y*1.026,z+2.313),.211,mark)
                b.star((x+.137,y*1.053,z+1.251),.273,seaedge,4)
        for i in (0,len(ribs)-1):
            for j in range(10):
                k=j/10;t=(j+1)/10
                if s<0:b.face([pt(i,k,-1),pt(i,k,1),pt(i,t,1),pt(i,t,-1)],mark if j>6 else strut)
    for i in range(len(ribs)-1):
        def deck(k,t):return V(lerp(pt(k,.994,-1),pt(k,.994,1),t))+V((0,0,-.046))
        for j in range(13):
            b.face([deck(i,j/13),deck(i+1,j/13),deck(i+1,(j+1)/13),deck(i,(j+1)/13)],planks[(j+3*i)%5])
            b.rod(deck(i,j/13),deck(i+1,j/13),.035,strut,6)
    # Stern gallery • timber lattice, three tiers of mouldings, leaded panes and two lanterns.
    for j in range(2 if kind==0 else 1):
        z=5.144+j*2.3;x=-10.977-j*1.115;w=6.229-j*1.321
        b.b((x,0,z+.961),(w,6.469-.323*j,2.112),mark)
        for v in (0,1.869,2.141):
            b.b((x,0,z+v),(w+.831,6.931-.323*j,.184),seaedge if v<2.1 else timber)
        for side in (-1,1):
            y=side*(3.291-j*.162)
            for k in range(6-j):
                xx=x+(k-(5-j)/2)*.984
                b.b((xx,y,z+1.02),(.732,.118,1.293),portlight if (k+j)%4 else windowglass)
                b.b((xx,y+side*.08,z+1.062),(.828,.086,.093),timber)
                b.b((xx,y+side*.08,z+1.059),(.092,.085,1.366),timber)
                b.b((xx+.449,y+side*.086,z+.991),(.149,.138,1.711),seaedge)
            postlight(b,x-w*.54,y,z+2.24,.491)
            for k in range(3):
                b.beam((x+k*.77-w*.496,y,z+.033),(x+k*.77-w*.496+1.045,y*.886,z-1.21),.264,brass)
        for k in range(-3,4):
            b.b((x-w*.507,k*.857,z+1.034),(.13,.571,1.238),portlight if k%2 else amber)
            b.b((x-w*.526,k*.857,z+1.069),(.09,.687,.124),lead)
        z2=z+2.328
    for i in range(13):
        b.b((x+(i-6)*(w+.61)/13,0,z2),((w+.61)/13-.014,6.344,.131),planks[i%4])
    for side in (-1,1):
        for k in range(9):
            xx=x+(k-4)*w/8
            b.stud((xx,side*3.111,z2),.099,.818,brass,8)
        b.b((x,side*3.111,z2+.809),(w+.488,.171,.13),seaedge)
    # Bow ornaments. Dual swept volutes support the sunbird above the runner.
    b.rod((11.699,0,4.595),(20.512,0,9.737),.242,timber,12,.134)
    b.rod((19.722,0,9.271),(20.577,0,9.78),.198,brass,12,.15)
    for s in (-1,1):
        pts=[(10.76,2.986,4.12),(13.29,2.01,3.331),(15.438,1.13,4.448),(16.641,.641,6.555),(17.632,.318,7.122),(18.566,.134,6.811)]
        pts=[(x,s*y,z) for x,y,z in pts]
        for i,(p,q) in enumerate(zip(pts,pts[1:])):
            b.rod(p,q,.285,seaedge,10,.323)
            b.rod(V(p)+V((0,0,-.584)),V(q)+V((0,0,-.584)),.192,mark,10)
            if i<4:b.rod(p,V(p)+V((0,0,-.633)),.092,brass,8)
        for k in range(4):
            p=(17.449-.226*k,s*.323,6.446-.513*k)
            b.beam(p,(p[0]-1.773+.312*k,s*(1.979-.195*k),p[2]+1.165),.293,seaedge if k%2==0 else brass,.164)
        b.rod((17.788,.223*s,7.107),(17.788,.479*s,7.107),.143,ink,10)
    b.b((17.652,0,7.044),(.947,.77,.773),seaedge,(0,13,0),(.729,.666))
    b.poly([(18,7.23),(19.07,6.839),(18.103,6.875)],0,.501,brass)
    for i in range(4):
        for s in (-1,1):
            barrel(b,(-6.17+i*1.394,s*(2.76 if i!=3 else 2.12),4.032),.882+(i%2)*.131)
            crates(b,(7.835+i*.94,s*1.492,4.124+.21*i),.884)
    for i in range(6):
        crates(b,(-.436+(i%2)*1.05,-1.557+(i//2)*1.193,3.643),1.083)
    for j in range(8):
        b.b((-6.208-j*.414,-.541,4.156+j*.411),(.591,1.677,.227),planks[j%5])
    for i,(x0,y0,z0) in enumerate([(-2.262,-2.866,3.68),(-4.332,1.692,3.907),(2.96,-3.29,3.709),(8.229,-2.591,4.163),(6.33,1.618,3.913),(11.924,-1.122,4.647),(-11.73,-2.416,z2+.086),(-13.24,1.67,z2+.083)]):
        ak=b.rng.uniform(-67,46)
        if portrait:continue
        sailor(b,(x0,y0,z0),[silk,linen0,teal,silkblue][i%4],ak,1.057,i%3==0)
def waterline(parent,seed,scale=1,long=True,strong=1):
    rng=random.Random(19010+seed);p=root('The wake',parent=parent);p.scale=(scale,scale,1)
    for j in range(3):
        b=Batch('Porcelain spray • '+str(j))
        for s in (-1,1):
            for i in range(63 if long else 31):
                u=rng.random()
                if j==0:
                    x=14.681-31*u;y=(.431+(1-(1-u)**3)*4.198)+rng.uniform(-.249,.489)
                elif j==1:
                    x=12.681-40*u;y=1.626+5.968*u**.641+rng.uniform(-.32,.473)
                else:
                    x=-11.721-u*22;y=3.681+u*4.427+rng.uniform(-1.039,1.423)
                l=rng.uniform(.327,2.096)*(1.5 if j==2 else 1.)
                m=rng.choice([moonfoam,tealfoam,tealfoam,glintsea,glintsea,tealfoam]) if j!=2 else rng.choice([glintsea,glintsea,tealfoam])
                b.b((x,s*y,rng.uniform(.029,.092)),(l,rng.uniform(.081,.326),.081),m,-s*(7+16*(1-u) if j<2 else 8))
        o=b.finish(p)
        for i in range(15):
            t=i/14;u=(sc.frame_start+duration*t)*.088+3.83*j+seed
            at(o,sc.frame_start+duration*t,(-.473+.724*cos(u*.518),.171*sin(u),-.019+.046*sin(u*.783)),size=(1+.022*sin(u*.634),1+.037*cos(u*.634),1))
    return p
def coursing_ship(pos,heading,scale,kind,seed,run=6,near=True,portrait=False):
    cloth,mark=[(scarves,oldred),(stormcloth,blueoak),(seasilk,jadeoak),(winecloth,oldred),(saffron,blueoak)][kind]
    name=['Aurora • customs barque','Celestine • lateen scout','The twin rivers • trader','The fox • junk rig','Kingfisher • flotilla tender'][kind]
    path0=root(name+' • underway')
    hull=root(name,parent=path0)
    b=Batch(name,rng=seed)
    ocean_hull(b,mark,kind,portrait)
    plans=[
        [(-10.551,21.19,7.111,8.457,1.953,1),(-1.242,30.78,10.766,10.276,-1.437,0),(8.558,24.11,7.552,8.766,1.541,2)],
        [(-9.731,18.913,8.591,8.83,1.97,4),(-.437,26.11,11.38,11.657,-2.483,1),(9.78,21.938,9.467,11.918,-1.713,4)],
        [(-6.638,23.78,11.174,10.341,-1.632,3),(5.873,28.431,11.378,12.68,2.384,0)],
        [(-9.08,18.59,8.917,9.183,1,5),(-.293,25.617,11.38,16.257,-1.68,5),(9.884,20.78,8.57,12.077,2.141,5)],
        [(-7.7,21.36,9.317,11.164,-2.443,2),(4.27,23.34,12.27,11.966,1.667,1)]][kind]
    for i,(x,h,w,d,ob,design) in enumerate(plans):
        low=h-2.276
        mast(b,x,h,mark,h>=22.6,near)
        if design<4:
            if h>22:
                low=h*.657-.187
                square_canvas(b,x,h-2.16,w*.768,h*.343-3.411,ob*.766,cloth,seaedge,2 if (i+kind)%2 else 1,near)
                d=min(d,low-6.715)
            square_canvas(b,x,low,w,d,ob,cloth,seaedge,design,near)
        else:tapestry(b,x+(2.551 if design==4 else .323),low-d,w,d,cloth,1 if design==5 else 0)
        if i:
            x0,h0=plans[i-1][:2]
            b.rope((x0,0,h0-.936),(x,0,h-.875),1.48,.075,tobacco,12)
            for j in range(7):
                u=(j+1)/8;v=lerp((x0,0,h0-.936),(x,0,h-.875),u);a,b0,c=v;c-=1.48*4*u*(1-u)
                b.poly([(a-.369,c+.04),(a+.374,c+.04),(a+.122,c-.84)],b0,.051,[linen0,seaedge,cloth][j%3])
        banner_at(hull,(x,.019,h+.145),4.141 if i!=1 else 6.64,1.443 if i!=1 else 1.976,cloth,linen0,seed+i,near)
    first=plans[0];last=plans[-1]
    for s in (-1,1):
        b.rope((first[0],0,first[1]-1.451),(-14.546,s*2.41,7.804),.448,.057,tobacco)
        b.rope((last[0],0,last[1]-.85),(20.512,s*.117,9.72),.487,.071,tobacco)
    if kind in (0,2,4):
        a=V((last[0]+.886,0,last[1]-3.063));c=V((19.615,-.003,9.442));d=V((last[0]+3.934,-.54,7.794))
        for i in range(10):
            for j in range(5):
                def pt(k,l):
                    u=k*.1;t=l*.2;p=a.lerp(d,u).lerp(a.lerp(c,u),t)
                    p.y-=1.41*sin(t*pi)*u
                    return p
                b.face([pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)],cloth if i==9 or j==4 else linen0)
    b.finish(hull)
    u=V((cos(R(heading)),sin(R(heading)),0))
    for k in range(29):
        t=k/28;f=sc.frame_start+t*duration;v=.057*f+.617*seed
        at(path0,f,V(pos)+u*(t-.5)*run,(0,0,heading+1.173*sin(v*.456)),scale)
        at(hull,f,(0,0,.097*cos(v*.823)),(1.327*sin(v*.743),.647*cos(v*.639),0))
    waterline(path0,seed,1,near)
    return hull
def skiff(pos,angle,style,seed,scale=1,moored=False):
    rng=random.Random(991+seed)
    body=[jadeoak,oldred,blueoak,strut,planks[1]][style]
    cloth=[seasilk,scarves,stormcloth,saffron,linen0][style]
    b=Batch(['Fish auction','The wine boat','Mail run','Fruit barge','Canal packet'][style],pos,angle,seed)
    lengths=[(-5.39,1.066,1.67),(-4.11,1.597,1.391),(-2.5,1.784,1.196),(1.057,1.876,1.234),(3.279,1.463,1.567),(4.951,.692,2.05),(5.787,.069,2.494)]
    for k in range(6):
        for s in (-1,1):
            def pt(i,t):
                x,y,z=lengths[i]
                return (x*(.841+.159*t),s*y*(.562+.438*t),-1.48+(z+1.48)*t)
            for j in range(4):
                t=j*.25
                b.face([pt(k,t),pt(k+1,t),pt(k+1,t+.25),pt(k,t+.25)],body if j>=2 else umber)
                b.beam(pt(k,t+.25),pt(k+1,t+.25),.123 if j!=3 else .163,brass if j in (2,3) else timber)
            b.beam(pt(k,.58),pt(k,1),.128,timber)
            a=pt(k,1);b.stud(a,.081,.284,brass)
        x0,u,z0=lengths[k];x1,v,z1=lengths[k+1]
        for j in range(3):
            b.face([(x0,u*(j/1.5-1),z0-.38),(x1,v*(j/1.5-1),z1-.38),(x1,v*((j+1)/1.5-1),z1-.38),(x0,u*((j+1)/1.5-1),z0-.38)],planks[(j+k)%4])
    b.b((-5.171,0,.528),(.378,2.023,2.238),body)
    if style in (0,1,4):
        for s in (-1,1):
            for x in (-4.361,-1.14):b.stud((x,1.374*s,1.297),.129,2.412,timber)
            postlight(b,-4.378,s*1.371,2.14,.236)
        for j in range(7):
            b.b((-4.371+j*.529,0,3.773),(.531,3.477,.183),linen0 if j%2 else cloth)
            for s in (-1,1):b.b((-4.371+j*.529,s*1.686,3.464),(.531,.13,.584),linen0 if j%2 else cloth,(-11*s,0,0))
        for j in range(4):barrel(b,(-3.425+.92*(j//2),-.726+1.239*(j%2),1.14),.918)
    if style in (0,2) or not moored:
        h=6.667 if moored else 10.376
        x=1.382 if style!=2 else -.38
        b.stud((x,0,1.014),.173,h-1,timber,10)
        b.rod((x,0,h-.169),(x-2.063,.111,h-2.41),.126,brass,8)
        for u in (-1,1):b.rope((x,0,h-.437),(u*4.154,-.479,1.72),.356,.038,tobacco)
        if moored:
            b.rod((x-.026,0,h-1.712),(x+.177,0,h-4.349),.458,cloth,10,.33)
            for u in (2.08,3.822):b.stud((x+.046,0,h-u),.461,.153,linen,9)
        else:
            tapestry(b,x+.81,2.923,5.757,6.436,cloth,0 if style%2 else 1)
        b.poly([(x,h),(x-2.677,h-.56),(x,h-1.266)],0,.08,cloth)
    for i in range(4):
        x=(i%2)*1.023+(1.687 if style!=2 else -3.722);y=(i//2-.5)*1.287
        if style%2:crates(b,(x,y,1.097),1.04)
        else:barrel(b,(x,y,1.117),.863)
        if style==3:bunch(b,x,y,2.284,1.394,True)
    if style==3:
        for i in range(6):
            crates(b,(-3.878+1.079*(i%3),-.8+1.417*(i//3),1.077),1.111)
            b.stud((-3.878+1.079*(i%3),-.8+1.417*(i//3),2.183),.368,.258,[leaf,coral,skin][i%3])
    sailor(b,(-.626 if style!=2 else 1.427,-.99,1.045),[teal,linen0,silk,navy,slate][style],rng.uniform(-64,89),.986,style==0)
    o=b.finish()
    for j in range(13):
        t=j/12;f=sc.frame_start+t*duration;u=.047*f+seed
        drift=0 if moored else 4.763*(t-.5)
        at(o,f,(pos[0]+drift*cos(R(angle)),pos[1]+drift*sin(R(angle)),pos[2]+.053*cos(u)),(2.027*sin(u*.851),1.139*cos(u*.641),angle+1.49*sin(u*.456)),scale)
    if not moored:waterline(o,seed,.354,False)
    return o
def quay_fair(piers,night=False):
    group('34 | Mooring rings and tide cranes')
    g=random.Random(397)
    b=Batch('Ropes, flags, moving goods')
    for j,(x,y,d) in enumerate(piers):
        end=y-(d-1)*1.122
        for k in (-1,1):
            postlight(b,x+1.995*k,end,2.466,.47)
            for n in range(0,d-3,3):
                b.rope((x+2.153*k,y-n*1.122,2.468),(x+2.153*k,y-(n+3)*1.122,2.468),.42,.066,tobacco)
        if j%3==0 or j==7:
            # A dockside treadwheel lifts a slung crate.
            u=1 if x<0 else -1;z=1.93;cy=end+2.117
            b.stud((x,cy,z),1.029,.591,lead,12);b.stud((x,cy,z+.552),.42,7.616,timber,10)
            for v in (2.73,6.738,9.721):b.stud((x,cy,v),.541,.327,seaedge,10)
            p=(x+u*5.149,cy-1.262,10.557)
            b.beam((x-1.433*u,cy+.231,7.984),p,.404,timber)
            b.beam((x,cy,4.786),p,.302,timber)
            b.rope((x,cy,10.52),p,.293,.097,tobacco)
            b.rod(p,(p[0],p[1],5.873),.06,umber,8)
            for k in (-1,1):b.rod((p[0],p[1],5.873),(p[0]+k*.732,p[1],4.618),.064,tobacco)
            crates(b,(p[0],p[1],3.243),1.395)
            b.rod((x,cy-.691,5.09),(x,cy+.706,5.09),1.55,strut,16)
            for k in range(6):
                a=k*pi/6;dx,dz=1.426*sin(a),1.426*cos(a)
                b.beam((x+dx,cy-.738,5.09+dz),(x-dx,cy-.738,5.09-dz),.149,brass)
            b.poly([(x,11.66),(x+3.672*u,10.867),(x,10.259)],cy,.132,[scarves,stormcloth,seasilk][(j//3)%3])
            b.stud((x,cy,9.783),.126,2.037,brass)
        if j%4!=0:
            for s in (-1,1):
                for t in (0,1):b.stud((x+s*1.52,y-1.41-t*2.573,1.874),.094,3.178,timber)
            for i in range(6):b.b((x+(i-2.5)*.61,y-2.716,5.144),(.622,3.478,.213),linen0 if i%2 else [seasilk,saffron,scarves][j%3],(11,0,0))
        for t in range(3):
            sailor(b,(x+(-1)**t*1.433,end+1.171+t*1.799,1.962),g.choice([oldred,teal,skin,navy,linen0]),g.randrange(340),.96,t==2 and j%2)
            barrel(b,(x-.373,end+t*1.145,1.961),.984)
        side=-1 if x<0 else 1
        if j not in (3,13):
            skiff((x+side*5.338,end+2.169+g.uniform(-1,1),.07),-91+g.uniform(-5,5),[0,3,2,4,1][(j+j//5)%5],j+93,.911,True)
        if j in (3,8,10,13):skiff((x-side*5.137,end-1.211,.07),-111+g.uniform(-9,12),j%5,j+141,.87,True)
    b.finish()
def regatta(heroes=True,captain=None):
    group('34 | The fleet • sails in the sound')
    if not heroes:return
    # The navigation lane facing the imperial stair is left open.
    for i,(x,y,a,s,k,v) in enumerate([
        (-99,-154,14,1.366,0,6.72),(52,-163,-15,1.271,1,5.79),
        (-41,-136,-21,.913,2,4.22),(103,-133,28,.967,3,4.317),
        (160,-168,159,1.403,4,4.641),(-157,-123,26,.92,3,7.919),
        (7,-115,13,.714,4,5.216),(-86,-112,173,.674,1,3.72)]):
        guided=i==0 and captain is not None
        ship=coursing_ship((x,y,.035),a,s,k,717+i,v if captain is None else v*2.393,i<4,guided)
        if guided:captain(ship)
    for j,(x,y,a,k,s) in enumerate([(-121,-118,-33,1,1.09),(-66,-117,-18,0,.881),(-23,-114,44,3,1.133),(26,-123,-54,2,1.13),(65,-118,21,4,.934),(88,-110,-17,1,1.064),(-64,-158,36,1,1.084),(-15,-143,22,2,1.231),(19,-159,151,0,1.274),(88,-175,123,1,.941),(125,-155,-73,3,1.211),(-139,-149,173,4,1.166),(-5,-183,27,3,.983)]):
        skiff((x,y,.084),a,k,300+j,s)
    g=random.Random(8011)
    for k in range(4):
        b=Batch('Scatter of light along the tide')
        for j in range(661):
            x=g.uniform(-238,232);y=g.uniform(-239,-86 if abs(x)<107 else -74)
            if abs(x)>110 and abs(x)<169 and y>-67:continue
            if sin(.277*x+.192*y)+sin(.123*x-.248*y)<-.277:continue
            w=g.uniform(.511,3.69)
            b.b((x,y,.027+g.uniform(-.012,.02)),(w,g.uniform(.083,.341),.033),g.choices([glintsea,moonfoam,tealfoam,sunlash],[70,4,22,4])[0],g.uniform(-9,9))
        o=b.finish()
        for j in range(12):
            t=j/11;f=sc.frame_start+duration*t;a=f*.051+k*1.572
            at(o,f,(3.49*t,.369*sin(a),-.03+.037*cos(a)))
