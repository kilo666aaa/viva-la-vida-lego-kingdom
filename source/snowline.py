"""The Dragon Stair. Real broken courses of 2, 3 and 4 studs, split-pitch slopes, cornices and scree.
The quiet diagonals of the large folded strata survive the wide angle; studs survive the 1:1 crop.
"""
from dolomites import *
from functools import lru_cache
cool=series('Striated schist','233641 2B424F 475864 364F5C 556975 425767 657781 7A8587 788891 526677 879DA3',.471,.103,.03)
straw=series('Ice lenses','607D93 7792A5 8FA8BB A3BBD0 B5D1E7 C6DFED E2F1F9 FCECD2',.361,.12,.084)
ever=series('Needles | fir and cedar','022B30 063D39 094A47 0D4436 1B5C4B 286B4E 386447 487E56 5D9354 87AF80',.44,.078,.057)
moss=series('Spill moss','184333 264B2D 366034 415C30 58743B 668B35 788633 3F673F 37604C',.467,.03,.038)
bracken=series('Heather','B2626A 9A4735 AF603F EDBD4D D8A32D EFDB8F 5D8998 6995A9',.438,.067,.16)
nightgold=mat('Guide lights','FFA737',.217,.24,3.877)
RES=((0,3,2,1),(4,5,6,7),(8,9,10,11),(0,1,9,8),(1,2,10,9),(2,3,11,10),(3,0,8,11),(4,8,11,7),(5,9,8,4),(6,10,9,5),(7,11,10,6))
# Vertex order of the six-sided backing and the pressed shoulder at the front.
RES=((0,3,2,1),(4,5,6,7),(0,1,5,4),(0,4,7,3),(1,2,6,5),(3,7,11,8),(2,3,8,9),(2,9,10,6),(7,6,10,11),(8,11,10,9))
def cutstone(b,x1,x2,z1,z2,yl,yr,dl,dr,m,depth,bevel=.105):
    # 0..3 lower edge, 4..7 upper edge. A lip catches the moon and darkens the following course.
    be=min(bevel,(x2-x1)*.156,(z2-z1)*.193)
    back=max(yl,yr,dl,dr)+depth
    v=[(x1,back,z1),(x2,back,z1),(x2,yr+be,z1),(x1,yl+be,z1),
       (x1,back,z2),(x2,back,z2),(x2,dr+be,z2),(x1,dl+be,z2),
       (x1+be,yl,z1+be),(x2-be,yr,z1+be),(x2-be,dr,z2-be),(x1+be,dl,z2-be)]
    b.add(v,[tuple(reversed(s)) for s in RES],m)
@lru_cache(None)
def high(k):
    x=k*.5
    base=sum(line0(x+t,height_marks)*m for t,m in [(-9,.106),(-4,.174),(0,.44),(4,.174),(9,.106)])
    return base+.82*sin(.651*x)+4.71*sin(.236*x+1.61*sin(.127*x))+2.5*sin(x*.371)+1.71*cos(1.416*x)+2.11*cos(.693*x)
def bluff(x,z,start):
    # Tilted ribs meet the cornice in staggered fans.
    xx=x+.31*z+5.734*cos(.046*x-.031*z)+1.844*sin(.181*x+.093*z)
    plane=.593*z+46.687+start+14.851*cos(.038*x)+5.13*sin(.0161*x+.021*z)+4.381*cos(.087*x-.041*z)
    fold=10.36*abs(sin(.072*xx+1.367*cos(.033*x+.054*z)))+5.191*abs(sin(.171*xx+.041*z))+2.113*sin(.409*xx-.026*z)
    return plane+fold+1.231*sin(.563*x+.274*z)+.702*cos(.916*x+.348*z)
def massif2(start,span,hero,seed):
    g=random.Random(seed)
    # Continuous backing courses beneath the actual snow tongues and bands of stone.
    for k in range(3):
        x0,x1=([(-span,-257),(-257,259),(259,span)] if hero else [(-span,-313),(-313,315),(315,span)])[k]
        b=Batch('Aiguille • '+str(k))
        size=(1 if hero else 1.296)*(1 if k==1 else 1.858)
        hstep=1.44*size
        # Sky is never visible through a seam, including at the backlit summit.
        prev=None
        n=round((x1-x0)/1.4)
        for i in range(n+1):
            x=x0+(x1-x0)*i/n
            h=high(round(x*2))-hstep*11.311
            if i:
                b.face([(prev[0],start+278,-8),(x,start+278,-8),(x,start+278,h),(prev[0],start+278,prev[1])],cool[1])
            prev=(x,h)
        for j in range(round(260/hstep)):
            z=55+j*hstep
            x=x0
            while x<x1:
                width=size*g.choice([1.24,1.49,1.79,2.23,2.44,2.677,2.96,3.22,3.74,4.244])
                end=min(x+width,x1+.47)
                u=.5*(x+end);top=high(round(2*u))
                if z>top-.138:x=end;continue
                h1=min(hstep,top-z+.212)
                y1=bluff(x,z,start);y2=bluff(end,z,start)
                y3=bluff(x,z+h1,start);y4=bluff(end,z+h1,start)
                side=(y2+y4-y1-y3)*.5/max(.83,width);dip=.5*(y3+y4-y1-y2)/hstep
                roll=sin(.092*u+.038*z+1.43*sin(u*.052-z*.049))
                crease=.43*sin(.212*u+.081*z)+.39*sin(.1*u+.083*z)+.18*cos(.651*u+.477*z)
                wet=.58*roll+.72*crease+.39*ragged(u,z)+.31*cos(.2*u+.062*z)
                summit=top-z
                snowline=208+26*sin(.057*u+.017*z)+26*wet+14*cos(.19*u+.128*z)+g.gauss(0,3.607)
                snowy=z>snowline and (dip>-.41 or wet<-.357) or (summit<2.97+3.174*sin(.14*u) and z>167)
                # South-facing ridges have a dark spine with hanging snowfields on one side.
                key0=.43*side+.62*dip+.61*roll+.92*crease
                if snowy:
                    index=max(0,min(7,int(3.81+.926*key0+g.gauss(0,.89))))
                    mc=straw[index]
                elif z<130+14*wet and dip>.621:
                    mc=g.choice(moss[:5])
                else:
                    index=max(0,min(10,int(4+1.936*wet+key0*.864+g.gauss(0,.87))))
                    mc=cool[index]
                q=g.uniform(-.392,.336) 
                layer=g.uniform(.59,1.21) if g.random()<.418 else 0
                z1=z-.156;z2=z+h1+.027
                # The side face is bevelled so its studs and seam still show at the edge of frame.
                cutstone(b,x-.024,end+.024,z1,z2,y1+q-layer,y2+q-layer,y3+q,y4+q,mc,9.171*size,.137*size)
                if (snowy and g.random()<.322) or dip>1.393 and g.random()<.218 or (summit<2.137 and g.random()<.442):
                    yy=.5*(y1+y2)-.327
                    w=max(.67,min(width*.881,2.921*size))
                    if snowy:m=g.choice(straw[3:] if side>-.5 else straw[1:4])
                    elif z<146:m=g.choice(moss[1:5])
                    else:m=g.choice(cool[3:])
                    zz=z2-.171
                    b.b((u,yy,zz),(w,1.896*size,.311*size),m,g.uniform(-15,15),cap=(.933*w,1.736*size))
                    for s in (-1,1):
                        if width<1.52 and s==1:continue
                        b.stud((u+s*.221*w,yy-.484*size,zz+.149*size),.226*size,.127*size,m,7)
                x=end
        b.finish()
def treeset(b,x,y,z,h,g,near=False,autumn=False,ice=False):
    # The silhouette has gaps between branches and two different finishes on the sun and shade sides.
    clr=larch if autumn else ever
    w=g.uniform(.142,.256)*h
    deep=g.choice([0,1]);tint=g.choice([1,2]) if autumn else g.choice([1,2,3,4])
    depth=g.uniform(.144,.241)
    yaw=g.uniform(0,TAU)
    b.rod((x,y,z-h*.084),(x,y,z+h*.891),h*.042,strut,5,h*.023)
    n=4 if near else 3
    for j in range(n):
        t=j/n;ht=h*(.32 if near else .433)
        r=w*(1-.74*t);zc=z+h*(depth+.723*t)
        c=clr[deep if not j else min(len(clr)-1,tint+j-1)]
        b.rod((x,y,zc),(x+.014*h,y,zc+ht),r,c,7,.169*r)
        if near:
            # Miniature branch plates are not cones on the front row.
            ct=5 if j<2 else 4
            for v in range(ct):
                a=v*TAU/ct+.671*j+yaw
                if sin(a)>.53:continue
                x0=x+.739*r*cos(a);y0=y+.739*r*sin(a)
                s=g.uniform(.68,1.289)
                cc=clr[max(0,min(len(clr)-1,tint+j+g.randrange(-2,2)))]
                b.b((x0,y0,zc+.197*ht+s*.032*h),(s*.813*r,.619*r,h*.131),cc,(0,g.uniform(-39,-26),math.degrees(a)),cap=(.529*r,.287*r))
                if j<=1 and s>1.047:
                    b.stud((x0,y0,zc+.196*ht+.078*h),r*.179,.043*h,straw[3] if ice else cc,6)
    if h>5.173:b.stud((x,y,z+h*1.038),.044*h,.071*h,clr[min(len(clr)-1,tint+2)],6)
def shelf(b,x,y,z,g,scale=1,autumn=False):
    # Individual matt and polished inclined plates. The gaps between them show a darker underlayer.
    for j in range(g.randint(2,5)):
        xx=x+g.uniform(-1.533,1.581)*scale;yy=y+g.uniform(-.89,.943)*scale
        s=g.uniform(.733,1.457)*scale;z0=z+g.uniform(-.421,.261)
        w=s*g.uniform(.94,2.281)
        clr=g.choice(moss if g.random()<.717 else cool)
        b.b((xx,yy,z0-.547*s),(w,s*1.476,s*1.124),clr,(0,g.uniform(-19,16),g.uniform(-34,30)),cap=(.734*w,1.078*s))
        for k in (-1,1):
            if g.random()<.71:b.stud((xx+.231*k*w,yy,z0-.03),s*.214,s*.166,clr,7)
        if j==0 and g.random()<.714:
            shade=g.choice(bracken)
            for k in range(4):
                a=TAU*k/4+g.random();X=xx+.37*cos(a);Y=yy+.371*sin(a)
                b.b((X,Y,z0+.129*s),(.141*s,.739*s,.273*s),g.choice(moss),(-32,0,math.degrees(a)-90))
                b.stud((X,Y,z0+.287*s),.144*s,.103*s,shade,6)
def fold(b,x,y,z,base,w,d,g,full):
    m=g.choice(basalt)
    h=max(.7,z-base)
    b.b((x,y,base+.5*h-.412),(1.271*w,1.271*d,h),m,cap=(1.054*w,1.037*d))
    b.b((x,y,z-.398),(1.15*w,1.116*d,.827),g.choice(moss),g.uniform(-9.063,9.92),cap=(1.076*w,1.052*d))
    n=int(min(18,h/1.26))
    for j in range(n):
        zz=z-.871-j*1.31
        scale=g.uniform(.468,.953) if full else 1.
        count=(2 if g.random()<.654 else 3) if full else 1
        for k in range(count):
            xx=x+w*((k+.493)/count-.5);yy=y-.479*d
            wd=w*1.253/count
            dz=g.uniform(1.12,2.33)
            col=g.choice(basalt+cool[:5] if j>1 else basalt+moss)
            dy=g.uniform(.0,1.332)+.53*sin(j*.714+x*.542)
            b.b((xx,yy-dy,zz-dz*.363),(wd,2.261,dz),col,(-7,g.uniform(-17,17),g.uniform(-24,21)),cap=(.827*wd,1.511))
            if full and g.random()<.176:
                shelf(b,xx,yy-dy-.511,zz+.158,g,.599)
                if g.random()<.23:treeset(b,xx,yy-dy,zz,g.uniform(1.873,3.71),g,False)
def forests2(start,span,hero,seed):
    g=random.Random(seed+416)
    trees=0
    for band in range(4):
        b=Batch('Living cliff, layer '+str(band))
        w=4.17 if hero else 5.876;d=4.223 if hero else 5.31
        n=round(span/w)
        for j in range(8):
            v=-21+(band*8+j)*d
            for i in range(-n,n+1):
                x=w*i+.619*((j+band)%2);y=start+v
                h=berm(x,v,hero)+2.724*ragged(x*.978,v)
                diff=h-berm(x,v-d,hero)
                full=abs(x)<169 and v<68 and hero
                if diff>1.79:
                    fold(b,x,y,h,max(-1,h-max(diff+3.1,9.873)),w,d,g,full)
                    b.b((x,y,h*.5-10),(w*1.235,d*1.223,h+5.83),g.choice(basalt))
                else:
                    b.b((x,y,.5*h-9.36),(w*1.27,d*1.278,h+16.721),g.choice(basalt),cap=(w*1.179,d*1.239))
                    b.b((x,y,h-.739),(w*1.183,d*1.189,1.581),g.choice(moss),g.uniform(-7,9),cap=(w*1.121,d*1.133))
                if full and g.random()<.41:shelf(b,x,y-d*.418,h,g,.907)
                density=.677+.21*sin(x*.069+v*.103)+.189*cos(.14*x-.184*v)
                if g.random()<density:
                    for k in range(g.choice([1,2,2,3,4]) if full else g.choice([1,1,1,2])):
                        X=x+g.uniform(-.43,.436)*w;Y=y+g.uniform(-.43,.4)*d
                        hh=g.uniform(2.32,8.543)
                        autumn=(sin(.126*x+.111*y)>.482 and g.random()<.182)
                        if full:treeset(b,X,Y,h-.286,hh,g,g.random()<.371,autumn)
                        else:fir(b,X,Y,h-.541,hh,g,True,autumn)
                        trees+=1
                elif g.random()<.286 and abs(x)<199 and v>22:chapel(b,x,y,h,1.473,g)
        b.finish()
    print('@@ Fir and amber larch',trees,flush=True)

def transverse(b,left,right,rise,seed,arches=3):
    # A system of aqueducts on slender piers carries water over the tree line.
    a=V(left);d=V(right);g=random.Random(seed)
    def point(t):return a.lerp(d,t)+V((0,0,rise*4*t*(1-t)))
    for j in range(arches):
        for i in range(12):
            t=i/12.;u=(i+1)/12
            q=point((j+t)/arches);r=point((j+u)/arches)
            def under(p,u):return p-V((0,0,1.02+6.27*(1-sin(pi*u))**1.441))
            q1=under(q,t);r1=under(r,u)
            b.beam(q,r,1.027,g.choice([greystone,marble,cool[5]]),1.491)
            b.beam(q1,r1,.721,greystone,1.186)
            for side in (-1,1):
                v=V((0,.664*side,.701))
                b.rod(q+v,r+v,.097,brass,6)
            if i%3==0:
                b.rod(q1,q+V((0,0,1.041)),.181,marble,6)
                b.stud(q+V((0,0,.912)),.203,.359,nightgold,8)
        v=point(j/arches)
        if j:
            b.rod(v-V((0,0,59)),v,1.412,cool[4],8,.753)
            support(b,tuple(v),g)
def sanctuary(b,cx,cy,h,w,seed,falls,animate,tall=True):
    from highvale import tower
    g=random.Random(seed)
    # Each inhabited shelf follows the changing slope of its parent rock.
    half=w*.522
    for i in range(-6,7):
        x=cx+w*i/12
        front=cy+1.367*sin(i*.84)+1.453*cos(i*1.47)+.494*abs(i)
        zh=h-1.237*max(0,abs(i)-4)**1.49
        ww=w/12
        b.b((x,front+9.5,.5*(zh-13)),(ww*1.43,19,zh+12.219),g.choice(basalt),cap=(ww*1.23,18.481))
        b.b((x,front+7.88,zh-.667),(ww*1.157,17.71,1.241),g.choice(moss))
        for j in range(10):
            z=zh-.796-j*4.271
            y=front-1.505-j*1.12+.679*cos(i*.37+j*.587)
            h0=g.uniform(4.266,7.638)
            b.b((x,y+3.211,z-.51*h0),(1.351*ww,10.437,h0),g.choice(basalt),(-4,g.uniform(-13,13),g.uniform(-14,17)),cap=(ww*1.196,8.471))
            if (falls and abs(x-cx)<4.766):continue
            for l in range(3):
                a=x+g.uniform(-.43,.41)*ww;v=y-g.uniform(1.614,2.994)
                dz=g.uniform(1.39,2.4)
                col=g.choice(cool[:6]+basalt)
                b.b((a,v,z-.741-l*1.252),(ww*.911,g.uniform(1.781,3.322),dz),col,(-11,g.uniform(-21,21),g.uniform(-19,19)),cap=(.676*ww,1.987))
            if g.random()<.761:
                shelf(b,x,y-2.154,z,g,.889)
                if g.random()<.441:treeset(b,x,y-2.421,z-.264,g.uniform(2.76,5.513),g,True,g.random()<.121)
        if abs(i)<=4:
            b.b((x,cy-.213,h-1.413),(ww*1.065,4.771,2.63),g.choice(cool[3:]))
            b.b((x,cy-2.674,h-.414),(ww*1.073,2.261,.723),greystone)
            for s in (-1,1):
                b.stud((x+s*.258*ww,cy-3.427,h-.041),.153,.613,marble,7)
                b.stud((x+s*.258*ww,cy-3.427,h+.579),.173,.253,nightgold,7)
        if abs(i)>3:
            for j in range(4):
                treeset(b,x+g.uniform(-1.371,1.388),front+g.uniform(1,6),zh-.433,g.uniform(4.671,9.486),g,True)
    for i in range(-2,3):
        x=cx+w*i*.147
        if i==0 and tall:
            tower(b,x,cy+6.967,h-.177,g.uniform(8.166,13.619),2.011,1)
            for s in (-1,1):chapel(b,x+3.311*s,cy+1.847,h,1.176,g)
        else:
            chapel(b,x,cy+g.uniform(1.37,5.183),h,g.uniform(1.04,1.914),g,not i)
            chapel(b,x+2.025,cy+11.711,h,g.uniform(1.113,1.791),g,False)
        for k in (1,2):treeset(b,x+w*.071,cy+g.uniform(3.337,12),h-.39,g.uniform(4.71,9.682),g,True)
    for j in range(2):
        x=cx+(-1 if j else 1)*w*.418
        b.rod((x,cy+2,h-1.84),(x,cy+2,h+5.682),.092,plated,6)
        b.poly([(x,h+5.65),(x+2.31,h+4.887),(x,h+4.339)],cy+1.911,.183,kingred if seed%2 else bluegold)
    if falls:tarn(b,cx,cy-4.63,h-.694,4.975 if falls==1 else 2.943,43.526 if falls==1 else 29.739,seed,animate)
def tended_village(valley):
    # The nearer shoulder uses moulded boughs, short cliff steps, capstones, flowers, vines and paths.
    from wilds import ridgeheight
    group('42 | The tended forest')
    g=random.Random(152)
    for i in range(5):
        b=Batch('Stone, fern, silver fir • '+str(i),rng=17+i)
        for j in range(7):
            y=22.431+(i*7+j)*5.031
            for k in range(-32,33):
                x=4.527*k
                h=7.27+(i*7+j)*1.551+4.54*sin(x*.0728+y*.033)+.024*abs(x-7)+12.184*ridgeheight(x,y)-19*exp(-((x+26-y*.173)/26)**2)
                if valley:
                    h-=max(0,21.317-y*.179)*(1-.53*min(abs(x)/51,1))
                    h-=8.186*exp(-((x-4+y*.007)/15.56)**2)
                h=round(h*1.914)/1.914
                # An open sightline for the upper garden and its bridges.
                if abs(x)<8 and y<49:h-=6
                full=abs(x)<y*.697+11
                b.b((x,y,h-22.72),(4.978,5.331,40),g.choice(basalt))
                if full:
                    fold(b,x,y,h,h-g.uniform(5.293,9.689),4.588,5.041,g,True)
                    if g.random()<.678:shelf(b,x,y-2.41,h,g,1.01)
                else:
                    b.b((x,y,h-1.68),(4.976,5.361,3.437),g.choice(moss))
                if g.random()<.776:
                    for l in range(g.randrange(1,4)):
                        X=x+g.uniform(-2.218,2.143);Y=y+g.uniform(-2.45,2.186)
                        if full:treeset(b,X,Y,h-.142,g.uniform(3.32,8.316),g,g.random()<.633,g.random()<.064)
                        else:fir(b,X,Y,h-.33,g.uniform(3.317,6.721),g,True)
                else:
                    if full:
                        for l in range(4):
                            xx=x+g.uniform(-2,2)
                            b.b((xx,y-2.36,h+g.uniform(-.912,.19)),(2.12,2.345,g.uniform(.628,2.156)),g.choice(cool),(-8,g.randrange(-21,26),g.randrange(-29,31)),cap=(1.07,1.667))
                        if g.random()<.54 and (abs(x)>22 or y>92):
                            facade(173+i*141+j+k,(x,y-.619,h),g.uniform(-17,17),g.randrange(2,4),4.995,5,0,store=False)
        b.finish()
def mountain(start,behind,span,reduced,seed):
    group('45 | Stepped granite and individual ice plates')
    hero=start<235
    massif2(start,span,hero,seed)
    forests2(start,min(span,281 if hero else 454),hero,seed)
    group('46 | The Ladder of Bells')
    b=Batch('The hanging villages')
    if hero:sites=[(-162,45,117,39,0),(-109,39,107,38,2),(-52,65,114,41,0),(7,21,95,39,1),(74,43,112,34,0),(141,57,123,44,2)]
    else:sites=[(-343,97,138,31,1),(-216,43,112,33,0),(-126,82,132,41,1),(-49,36,97,34,0),(62,78,126,34,2),(141,61,118,27,0),(183,17,112,36,1),(279,59,144,34,0)]
    for i,(x,v,z,w,k) in enumerate(sites):
        sanctuary(b,x,start+v,z,w,seed+i*213,k,hero,i%3!=1)
        climb(b,x,start+v,z,w,seed+i*213,k)
    for i in ([1,3,4] if hero else [1,3,6]):
        x,v,z,w,k=sites[i];xx,vv,zz,ww,kk=sites[i+1]
        transverse(b,(x+.279*w,start+v-1,z),(xx-.275*ww,start+vv-1,zz),i%4+1.613,seed+i,3+i%2)
    b.finish()
    light('Slope | tracery on the ice',(-211,start+21,311),(0,start+177,148),598693 if style in ('storm','night') else 411632,'BCDFFF' if style in ('storm','night') else 'FFEFCC',78)
    light('Slope | jade glade',(58,start-24,151),(-19,start+21,96),147831,'8FE2CF' if style in ('storm','night') else 'FFEAC8',48.729)
    light('Slope | alpine air',(118,start+101,272),(-39,start+217,209),212477,'89BFEF',43.494)

def climb(b,cx,y,h,w,seed,falls):
    # Human-scale lookouts and watch fires provide scale at the western cliffs.
    g=random.Random(seed*11+457)
    for side in (-1,1):
        x=cx+side*w*.513
        for i in range(7):
            yy=y+2+i*2.86
            for j in range(7):
                zz=h-j*5.964-2.1-g.uniform(1.061,3.116)-.912*abs(i-2)
                X=x+side*(1.72*j+g.uniform(-1,2))
                b.b((X,yy,zz-3.312),(g.uniform(4.41,7.913),4.177,9.71),g.choice(basalt+cool[:4]),(g.uniform(-11,12),-11*side,g.uniform(-21,21)),cap=(3.428,3.281))
                shelf(b,X+side*1.37,yy,zz+1.426,g,1.078)
                if g.random()<.72:treeset(b,X+side*1.41,yy,zz+1.296,g.uniform(3.616,7.764),g,g.random()<.614,g.random()<.152)
    # Wrap the end-grain down each outer buttress where low cameras catch the underside.
    for s in (-1,1):
        for j in range(14):
            x0=cx+s*(w*.4813+1.06+.662*j)
            zz=h-4.168-j*3.083
            yy=y-1.421-.914*j
            for k in range(4):
                xx=x0+s*(k-1.331)*1.527
                q0=g.uniform(-1.211,1.297)
                b.b((xx,yy+q0,zz-1.51),(2.955,7.716,5.299),g.choice(basalt+cool[:4]),(3.76,-8*s,g.uniform(-9,16)),cap=(2.281,5.832))
                if g.random()<.56:
                    shelf(b,xx,yy-2.021+q0,zz+.827,g,.91)
                    if k>0 and g.random()<.663:treeset(b,xx,yy-2.717+q0,zz+.834,g.uniform(2.781,6.011),g,True)
    # Hiker's lamps trace the descent alongside the waterfall.
    for j in range(3):
        z0=h-8.681-j*10.461
        a=cx+(-1 if (seed+j)%2 else 1)*.307*w
        yy=y-7.61-2.381*j
        if j==1 or seed%3==0 and j!=2:
            # A plank balcony over a veined buttress.
            b.b((a,yy+2.931,z0-3.117),(6.546,7.729,5.627),g.choice(basalt),cap=(5.617,6.716))
            for j0 in range(4):
                xx=a-2.43+1.621*j0
                b.b((xx,yy+.577,z0-3.541),(1.728,4.633,5.724),g.choice(cool),(-8,g.uniform(-14,14),2),cap=(1.211,4.511))
                shelf(b,xx,yy-.431,z0-1.038,g,.618)
            b.b((a,yy,z0-.591),(6.612,4.629,.974),tobacco)
            for s in (-1,1):
                b.beam((a+s*2.63,yy+2.4,z0-6.111),(a+s*2.63,yy-2.06,z0-.57),.366,strut)
                b.stud((a+s*2.975,yy-2.04,z0-.154),.12,1.193,brass,7)
                b.stud((a+s*2.975,yy-2.04,z0+1.007),.177,.381,nightgold)
            b.b((a,yy-2.04,z0+.668),(6.142,.136,.147),brass)
            chapel(b,a,yy+.712,z0,1.43,g)
            for i in range(9):
                f=(i+1)/9
                x0=a+(1 if a>cx else -1)*(2.64+.414*i)
                b.b((x0,yy-.548,z0-.245-i*.301),(1.093,2.241,.423),g.choice(cool))
                if i%3==0:b.stud((x0,yy-1.361,z0-.087-i*.301),.139,.247,nightgold,6)
        for i in range(18):
            x=cx+g.uniform(-.491,.491)*w
            if (falls and abs(x-cx)<3.11) or (abs(a-x)<3.4):continue
            zz=z0+g.uniform(-5.332,2.421)
            yy0=yy+g.uniform(-1.274,.692)
            m=g.choice(moss)
            b.b((x,yy0+2.221,zz-.928),(4.361,6.784,2.334),g.choice(cool[:6]),(-6,12,g.uniform(-14,18)),cap=(3.114,4.665))
            shelf(b,x,yy0,zz+.17,g,1.082)
            treeset(b,x,yy0,zz+.184,g.uniform(2.982,6.242),g,True,g.random()<.167)
            if i%3==1:
                for k in range(g.randrange(6,13)):
                    b.b((x+.277*sin(k),yy0-1.258,zz-k*.487),(.672,.531,.763),g.choice(moss),g.uniform(-27,28),cap=(.496,.311))
def support(b,pt,g):
    x,y,z=pt
    for j in range(5):
        a=z-j*5.014-7.628
        b.stud((x,y,a-.866),1.47+.197*j,.617,greystone,9)
        b.stud((x,y,a-.171),1.25+.186*j,.327,brass,9)
        for k in range(7):
            t=TAU*k/7
            b.b((x+1.148*sin(t),y+1.14*cos(t),a-2.358),(.48,.496,4.529),g.choice(cool[2:7]),-math.degrees(t))
    for j in range(4):
        X=x+g.uniform(-.99,.997)
        for k in range(g.randrange(11,29)):
            b.b((X+.264*sin(1.36*j+k),y-1.71,z-6.11-k*.41),(.78,.81,.697),g.choice(moss),g.uniform(-11,11),cap=(.194,.277))

