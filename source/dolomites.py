"""The Ladder of Bells • bespoke cylindrical watershed and miniature sanctuary villages.
Measured from the floor of the valley. The same skyline is used behind the port.
"""
from masonry import *
from imperial import marble,brass,plated,bluegold,edge,greystone,kingred,spire,blues
from math import hypot
def series(prefix,cols,rough=.53,metal=.018,glow=0):
    return [mat(prefix+' '+c,c,metal,rough,glow) for c in cols.split()]
slatebeds=series('Gneiss','35444C 3E4F5A 576A70 687680 526267 58636C 8A8A82 756E6A 626969')
basalt=series('Schist','18373D 22393C 18323C 112F39 2A3C47 3F5359 455961 4D6667')
heath=series('Turf','194138 355437 3A6541 53733D 596F30 60813A 5C8444 395C3B')
firs=series('Forest','092A24 114137 185647 266B56 135348 21594A 2C7262 4B8849 75A259',.447,.085,.023)
larch=series('Amber larch','974025 BF6A1D D79129 FBC363 FBAD53',.417,.089,.057)
snowbeds=series('Snow and shadow','889DAF ABC6D3 FDF3D4 BED5E3 DFEFFD 6D879E',.39,.087,.055)
fastwater=series('Cascade','177598 3ABCBE 98E9FF DAFFFF 527C97',.301,.26,.325)
lamps=series('Light in the pass','FF922D FFC959 FFB347 FFDCA0',.311,.052,3.676)
roof=series('Shrine','115666 843C28 884135 1D4645 1F5A57')
height_marks=[(-760,146),(-645,246),(-539,165),(-472,279),(-424,210),(-395,241),(-358,153),(-317,211),(-284,185),(-250,237),(-219,177),(-189,207),(-172,229),(-154,291),(-141,274),(-132,282),(-122,242),(-111,265),(-98,223),(-82,216),(-67,181),(-37,201),(-14,163),(9,186),(22,170),(37,191),(56,181),(71,198),(96,225),(113,287),(123,253),(137,266),(152,226),(182,319),(209,245),(225,269),(261,177),(278,217),(315,164),(341,283),(375,171),(421,231),(455,199),(534,292),(629,194),(761,259)]
def line0(x,knots):
    for (a,z),(c,t) in zip(knots,knots[1:]):
        if x<c:return mix(z,t,sat((x-a)/(c-a)))
    return knots[-1][1]
def ragged(x,y):
    return .48*sin(.113*x+.095*y)+.258*cos(.243*x-.154*y)+.172*cos(.329*x+.32*y)+.101*sin(.754*x-.544*y)+.06*cos(.881*x+.716*y)+.081*sin(1.973*x+.646*y)
def height(x,v):
    # Narrow ribs run down the mountain, broken by several changes of bedding.
    xx=x+7*sin(v*.022+x*.041)+.112*(v-244)+4.83*sin(x*.14+.068*v)
    topline=line0(xx,height_marks)+ragged(xx,v)*13.83
    t=sat((v-64)/181)
    shoulders=49+29*cos(x*.037-v*.034)+21*sin(x*.071+v*.043)+6.5*ragged(x,v)
    gully=abs(sin(xx*.072-.009*v+1.21*cos(xx*.025+.066*v)))
    rib=.49*sin(xx*.241+v*.012)+.313*cos(xx*.464+v*.036)+.176*cos(.812*xx+.114*v)
    r=24+11*ragged(x,v)+7*sin(v*.104-x*.161)
    u=topline*(.136+.864*(t**1.295))+(21.48*gully+18.6*rib+5.48*ragged(x,v))*min(1,t*2)
    return max(3.,mix(shoulders+r,u,sat((v-71)/72)))
def face3(b,a,c,d,m):
    b.face([a,c,d],m)
def massif(b,xmin,xmax,start,dx,dy,seed,hero):
    g=random.Random(seed)
    rows=round(183/dy)
    cols=round((xmax-xmin)/dx)
    # Triangular and trapezoidal slope pieces share a continuous back wall.
    # Snow follows aspect, loose rock and sheltered gullies, never the vertical faces.
    nodes=[]
    for j in range(rows+1):
        row=[]
        for i in range(cols+1):
            x=xmin+i*dx;v=66+179*j/rows
            xx=x+dx*(.173*sin(.416*x+j*.49)+.113*sin(.289*x-j*.54))
            v+=dy*.181*cos(.133*x-.23*j)
            y=start+v+13.117*sin(x*.036)+6.411*cos(x*.058+v*.047)
            z=height(xx,v)
            if j==rows:
                z+=3.27*sin(x*.948)+5.15*cos(x*.336)
            row.append((xx,y,round(z*2)/2))
        nodes.append(row)
    for j in range(rows):
        for i in range(cols):
            a=nodes[j][i];c=nodes[j][i+1];d=nodes[j+1][i+1];e=nodes[j+1][i]
            x=a[0];z=(a[2]+c[2]+d[2]+e[2])*.25
            dz0=(d[2]+e[2]-a[2]-c[2])*.5
            slope=abs(dz0/dy)
            across=(c[2]+d[2]-a[2]-e[2])/(2*dx)
            band=sin(.482*z+.127*x)+.627*cos(.085*x-.08*z)
            frost=(z-171+21*sin(x*.061+z*.036)+22*ragged(x,z*.25))/54
            rough=g.random()
            if frost>0 and (slope<.79+frost*1.581 or across>2.34 and slope<2.34) and frost+slope*.093>.27*rough:
                k=3 if across>0 else 1
                m=snowbeds[g.choice([k,k,4 if slope<.732 else 0,3,5] if across>0 else [5,5,0,1,3])]
                m2=g.choice([m,m,m,snowbeds[1],snowbeds[0],slatebeds[4]])
            elif z<122+18*ragged(x,z) and slope<1.238:
                m=heath[g.randrange(7)];m2=g.choice([m,m,basalt[6]])
            else:
                idx=round(max(0,min(8,3+.85*band-.44*slope+.694*across+.61*ragged(x,z))))
                m=slatebeds[idx] if slope<2.741 else basalt[g.choice([3,4,5,6])]
                m2=g.choice([m,m,slatebeds[max(0,idx-1)],basalt[5],slatebeds[min(8,idx+2)]])
            if (i+j+int(3*ragged(x,z)))%2:
                face3(b,a,c,d,m);face3(b,a,d,e,m2)
            else:
                face3(b,a,c,e,m);face3(b,c,d,e,m2)
            if j==rows-1:
                b.face([e,d,(d[0],d[1]+47,d[2]-132),(e[0],e[1]+47,e[2]-132)],slatebeds[3])
            # A few individual cuts of the cliff catch the grazing light. Irregular spacing avoids a picket fence.
            if abs(dz0)>dy*1.127 and g.random()<.173 and z>73 and (abs(x)<293 or i%3):
                pt=lerp(lerp(a,c,.549),lerp(e,d,.553),.5)
                wd=g.uniform(.37,1.313)*dx
                dep=g.uniform(.603,1.34)*dy
                h=max(1.417,abs(dz0)*.462)
                n=g.choice([m,basalt[5],slatebeds[4],slatebeds[3]])
                b.b(pt,(wd,dep,h),n,(-8,g.uniform(-23,26),g.uniform(-18,18)),cap=(wd*g.uniform(.27,.831),dep*.84))
                if g.random()<.45:b.b((pt[0],pt[1]-.115*dep,pt[2]+h*.411),(wd*.912,dep*.874,.174*h),snowbeds[1] if z>192 else slatebeds[7],g.uniform(-7,11))
    print('@@ Connected crags',cols,rows,flush=True)
def fir(b,x,y,z,h,g,far=False,fall=False):
    r=g.uniform(.14,.237)*h
    palette=larch if fall else firs
    a=g.randrange(2,5) if not fall else 1
    deep=g.choice([0,1,1]) if not fall else 0
    if not far:b.rod((x,y,z-.227*h),(x,y,z+.734*h),.044*h,timber,5,.037*h)
    layers=2 if far else 4
    for k in range(layers):
        t=k/layers;rr=r*(1-.72*t);e=z+h*(.146+.729*t)
        hue=deep if k==0 else a if k==1 else min(len(palette)-1,a+g.choice([0,1,2]))
        b.rod((x,y,e),(x+.018*h,y,e+h*(.521 if far else .372)),rr,palette[hue],5 if far else 6,rr*.095)
    if not far and h>7.64 and g.random()<.34:
        for j in range(4):
            angle=j*pi/2+g.uniform(-.221,.296);u=r*.63*cos(angle);v=r*.63*sin(angle)
            b.rod((x+u,y+v,z+h*.228),(x+.619*u,y+.63*v,z+h*.481),.413*r,palette[a-1],4,.058*r)
def chapel(b,x,y,z,s,g,tall=False):
    a=g.randrange(3)
    w=s*(1.36 if tall else 1.93);d=s*1.551;ht=s*(4.071 if tall else g.uniform(1.247,2.117))
    col=g.choice([marble,greystone,slatebeds[7],slatebeds[2]])
    b.b((x,y,z+ht*.5),(w,d,ht+.041),col)
    for k in range(2 if not tall else 4):
        zz=z+(.5+k)*ht/(2 if not tall else 4)
        for side in (-1,1):
            b.b((x+side*.214*w,y-.51*d,zz),(.185*w,.073*s,.411*s),g.choice(lamps))
            b.b((x+side*.496*w,y-.527*d,zz),(.094*w,.088*s,.927*s),tobacco)
        b.b((x,y-.524*d,zz-.402*s),(1.077*w,.137*s,.089*s),tobacco)
    cl=roof[a]
    for k in range(4 if tall else 3):
        t=k/(4 if tall else 3);c=min(1.,(k+1)/(4 if tall else 3));h=s*(.573 if tall else .259)
        b.b((x,y,z+ht+h*(k+.5)),(w*1.266*(1-.78*t),d*1.255*(1-.78*t if tall else 1),h*1.184),cl,cap=(w*1.123*(1-.944*c),d*1.119*(1-.944*c if tall else 1)))
    if tall:
        b.rod((x,y,z+ht+2.121*s),(x,y,z+ht+3.026*s),.081*s,edge,7,.035*s)
        b.stud((x,y,z+ht+2.68*s),.148*s,.253*s,lamps[2])
def tarn(b,x,y,z,w,drop,seed,animate):
    g=random.Random(seed)
    for i in range(14):
        t=(i-6.5)/14
        h=drop*g.uniform(.894,1.057)
        a=x+w*t
        d=g.uniform(.81,2.283)
        m=g.choice([0,0,1,1,1,2,4,4])
        for j in range(6):
            z0=z-h*(j+.5)/6
            q=y-d-.81*j-.19*j*j
            b.b((a+.84*t*j,q,z0),(w*.104,3.442,h*.184),fastwater[g.choice([m,m,m,1,2])],(-7,1.66*t,0))
        if i%3==0:
            b.b((a,y-d-2.54,z-h*.298),(.204*w,1.071,h*.441),fastwater[3 if i in (3,12) else 2],(-6.347,0,0))
    for i in range(49):
        b.b((x+g.uniform(-.83,.83)*w,y-g.uniform(6,13),z-drop+g.uniform(-2,2)),(g.uniform(.61,2.879),1.95,g.uniform(.613,2.448)),g.choice(fastwater[1:4]),g.uniform(-22,22))
    if animate:
        for j in range(14):
            u=g.uniform(-.44,.441);ch=g.uniform(.67,1.43)
            o=box('Cascade • splinter',(0,0,0),(w*.061,.687,3.116*ch),fastwater[2+j%2],.041,seg=2)
            p=g.randint(27,44);t0=sc.frame_start-g.randrange(p)
            for f in range(t0,sc.frame_end+p,p):
                for v in (0,.093,.4,.711,.941,1):
                    v2=v*(.522+.478*v)
                    at(o,f+p*v,(x+w*u+2.4*v2*u,y-3.77-v2*8.417,z-drop*v2),(-7,4*u,0),min(1,10.752*v,16*(1-v))+.001)
def berm(x,v,hero):
    base=38 if hero else 27
    m=base+.374*(v+33)
    ridges=15*sin(.027*x-.061*v)+8*cos(.067*x+.049*v)+13*ragged(x*.54,v*.42)
    ridge2=23*exp(-((x-36+v*.17)/48.)**2-((v-86)/23)**2)
    return round(max(13,m+ridges+ridge2)*1.29)/1.29
def high_street(b,cx,cy,h,w,seed,falls,animate,tall=True):
    g=random.Random(seed)
    for j in range(5):
        z=h-9.26-j*13.814
        for i in range(-4,5):
            x=cx+w*(i/8)+g.uniform(-1.4,1.4);y=cy+2.181-2.38*j
            d=g.uniform(19,34);z0=z+g.uniform(-2.991,.356)-abs(i)*1.12
            b.b((x,y+.5*d,z0),(w*.187,d,24.213),g.choice(basalt),g.uniform(-13,17),cap=(w*.149,d*.893))
            if falls and abs(i)<2:continue
            b.b((x,y+.91,z0+10.693),(w*.157,6.373,1.819),g.choice(heath),g.uniform(-16,16),cap=(w*.147,5.572))
            if g.random()<.763:fir(b,x,y-.393,z0+11.427,g.uniform(4.541,8.116),g,False,g.random()<.157)
    b.b((cx,cy+9,h-3.49),(w*.873,18.811,6.814),slatebeds[4])
    b.b((cx,cy+8.7,h-.72),(w*.943,18.611,1.431),heath[4])
    b.b((cx,cy-.841,h-.624),(w*.961,1.399,.97),slatebeds[7])
    for i in range(-6,7):
        x=cx+i*w*.061
        b.stud((x,cy-.841,h-.451),.494,1.243,slatebeds[5])
        b.stud((x,cy-.841,h+.792),.283,.311,g.choice(lamps))
    for i in range(-2,3):
        x=cx+w*i*.162
        if i==0 and tall:
            chapel(b,x,cy+7,h,2.34,g,True)
            for s in (-1,1):chapel(b,x+2.6*s,cy+3.71,h,1.194,g)
        else:chapel(b,x,cy+g.uniform(2.46,6),h,g.uniform(1.317,2.33),g,False)
        for k in (1,2):
            fir(b,x+w*.067,cy+g.uniform(3,12),h-.287,g.uniform(3.41,9.428),g)
    if falls:tarn(b,cx,cy-1.631,h-.41,6.113,42.36,seed,animate)
def forest(start,span,hero,seed):
    g=random.Random(seed+334);trees=0
    # Broken rock ledges, irregular belts of larch, open heath and four headwater cascades.
    for band in range(4):
        b=Batch('Planted ridges • '+str(band))
        dw=6.65 if hero else 7.84;dy=7.04
        n=round(span/dw)
        for j in range(6):
            v=-28+(band*6+j)*dy
            for i in range(-n,n+1):
                x=dw*(i+.151*((band*6+j)%2));y=start+v
                h=berm(x,v,hero)
                diff=h-berm(x,v-dy,hero)
                shade=g.choice(heath)
                x1=x+g.uniform(-.253,.261)
                b.b((x1,y,.5*h-9.36),(dw*1.28,dy*1.234,h+16.311),g.choice(basalt),cap=(dw*1.18,dy*1.205))
                b.b((x1,y,h-1.139),(dw*1.217,dy*1.196,2.35),shade,g.uniform(-8,8),cap=(dw*1.134,dy*1.122))
                if diff>3.336:
                    for k in range(1+int(diff/4.6)):
                        w=g.uniform(1.771,5.617);z=h-k*3.862-1.379
                        b.b((x+g.uniform(-2.421,2.581),y-dy*.48,z-2.161),(w,5.583,5.449),g.choice(basalt+slatebeds[:3]),(-7,g.uniform(-26,26),g.uniform(-29,28)),cap=(w*.787,3.772))
                        if k and g.random()<.517:
                            b.b((x,y-dy*.63,z+.578),(w*1.04,4.273,.684),g.choice(heath),g.uniform(-26,27))
                            fir(b,x,y-dy*.71,z+.66,g.uniform(2.982,4.917),g,True)
                density=.62+.26*sin(x*.062+v*.098)+.17*cos(.12*x-.183*v)
                if g.random()<density:
                    for k in range(g.choice([2,2,3,4,5]) if abs(x)<229 else g.choice([1,2,2,3])):
                        X=x+g.uniform(-.39,.394)*dw;Y=y+g.uniform(-.473,.438)*dy
                        far=(abs(x)>236 or v>95 or g.random()<.553)
                        hh=g.uniform(3.514,10.611)*(.946 if far else 1.038)
                        fall=(sin(.126*x+.112*y)>.634 and g.random()<.28)
                        fir(b,X,Y,h-.814,hh,g,far,fall);trees+=1
                elif g.random()<.33 and abs(x)<255 and v>37:chapel(b,x,y,h,1.56,g)
        b.finish()
    print('@@ Fir and amber larch',trees,flush=True)
def alpine(start,behind,span,reduced,seed):
    group('45 | The Ladder of Bells • the alpine frontier')
    hero=start<235
    dx=2.93 if hero else 4.01
    b=Batch('The icefall / gneiss couloirs',(0,behind,0))
    massif(b,-span,span,start,dx,3.63 if hero else 4.68,seed,hero)
    b.finish()
    forest(start,min(span,340 if hero else 478),hero,seed)
    group('46 | Lantern roads and high water')
    b=Batch('Hermitages along the snow road')
    if hero:sites=[(-161,37,124,33,0),(-104,41,111,31,1),(-43,63,119,29,0),(8,21,96,30,1),(67,39,109,28,1),(139,47,127,38,0)]
    else:sites=[(-343,97,138,31,1),(-216,43,112,33,1),(-126,82,132,41,1),(-49,36,97,34,0),(62,78,126,34,1),(141,61,118,27,0),(183,17,112,36,1),(279,59,144,34,0)]
    for i,(x,v,z,w,k) in enumerate(sites):high_street(b,x,start+v,z,w,seed+i*213,k,hero,i%3!=1)
    b.finish()
    light('Slope | the moon on ice',(-190,start+43,332),(4,start+176,167),443918 if style in ('storm','night') else 343183,'ACE7FF' if style in ('storm','night') else 'FFE5B8',112.91)
    light('Slope | an opening in the weather',(84,start-21,179),(-23,start+27,96),98106,'85D2DF' if style in ('storm','night') else 'FFE7C7',84.628)
    light('Slope | distant glints',(105,start+121,268),(-51,start+231,201),172666,'B6DAFF',37.019)

