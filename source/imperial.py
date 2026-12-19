"""Vesper • the emperor's residence. Close, street and aerial cameras share a single building kit.
All dimensions here are in the hero rig units. 1 U = 0.396 city metres.
"""
from masonry import *
from scenery import banner,flag,lightpost,festoon,Actor,arch
from palace import clock
from air import vista,distant_clip

marble=surf('Pale travertine | worked stone','E8D0AA','rock',.368)
honey=surf('Hewn ochre','C49056','rock',.434)
porcelain=surf('New stone','FFF1CF','rock',.335)
greystone=surf('Carved | cool','8B8680','rock',.553)
smoke=surf('Dark marble','243344','rock',.218)
bluegold=surf('Ultramarine enamel','0E3155','iron',.202,.337)
eaves=surf('Eaves | oxblood','441D27','wood',.392)
plated=surf('Gold leaf | sun','EFA635','iron',.272,.609)
edge=mat('Gilded bevel','FFD075',.589,.227)
azureglass=mat('Nacre | blue','276397',.255,.191,.395)
vermilion=mat('Nacre | red','C82C27',.283,.179,.474)
giltglass=mat('Nacre | ochre','FF9D23',.227,.166,1.867)
lightglass=mat('Nacre | day','FFE6A0',.152,.159,2.313)
kingred=surf('Woven crimson damask','9D0D1E','canvas',.469)
blues=[surf('Lapis | '+str(i),c,'slate',.278,.152) for i,c in enumerate(['0C294A','194976','143964','215287','13365A','1A4679','1F537A'])]
bricks=[surf('Marble course '+str(i),h,'rock',.38) for i,h in enumerate(['F2DDB8','EBD1A8','FFDFA9','E7C8A4','E4CBA1','EDD5AE'])]
def disc(b,x,y,z,r,d,m,n=24):
    b.rod((x,y+.5*d,z),(x,y-.5*d,z),r,m,n)
def bead(b,p,q,r,m,n=8):
    b.rod(p,q,r,m,n)
def banding(b,x,y,z,r,a,h,m,n=24):
    b.rod((x,y,z),(x,y,z+h),r,m,n,a)
def lancet(b,x,y,z,w,h,d,m,gothic=False):
    # z at sill
    points=[(x-w*.5,z),(x+w*.5,z)]
    for k in range(13):
        u=pi*k/12
        points.append((x+cos(u)*w*.5,z+h-w*.5+.5*w*sin(u)+(w*.185*(1.-abs(cos(u))) if gothic else 0)))
    b.poly(points,y,d,m)
def tracery(b,x,y,z,w,h,night=False,fine=True):
    # Face towards -Y. Drawn with real reveal depth, mirrored lancets and an oculus.
    lancet(b,x,y,z,w*1.24,h+w*.15,.51,warmstone,True)
    lancet(b,x,y-.158,z+w*.02,w*1.06,h,.416,porcelain,True)
    lancet(b,x,y-.322,z+w*.061,w*.916,h-w*.08,.186,bluegold,True)
    co=amber if night else azureglass
    for s in (-1,1):
        lancet(b,x+s*w*.207,y-.428,z+w*.125,.341*w,h-.467*w,.094,co,True)
        if fine:
            b.b((x+s*w*.497,y-.463,z+.436*h),(.085*w,.183,.839*h),edge if night else marble)
            b.b((x+s*w*.19,y-.5,z+.414*h),(.039*w,.077,.691*h),brass)
    if fine:
        disc(b,x,y-.493,z+h-.102*w,.176*w,.102,edge,16)
        disc(b,x,y-.557,z+h-.102*w,.104*w,.105,lightglass if night else bluegold,12)
        for t in (.26,.521,.696):
            b.b((x,y-.535,z+t*h),(.93*w,.077,.118),brass)
    b.b((x,y-.212,z-.069*w),(1.423*w,.831,.184*w),porcelain)
    b.b((x,y-.323,z-.143*w),(1.264*w,.676,.068*w),plated)
def shaft(b,x,y,z,r,h,flute=True,base=porcelain):
    b.stud((x,y,z),r*.77,h,base,20)
    for f,w,w1,hh,m in [(0,1.421,1.421,.055,smoke),(.05,1.39,1.131,.037,plated),(.087,1.118,1,.064,base),(.148,1.039,1,.017,edge),(.178,.977,.896,.644,base),(.806,1,1.115,.035,plated),(.841,1.105,1.106,.037,base),(.878,1.128,1.584,.058,plated),(.934,1.589,1.553,.028,edge),(.962,1.614,1.779,.04,base)]:
        banding(b,x,y,z+f*h,r*w,r*w1,h*hh,m,16)
    if flute:
        for j in range(12):
            a=TAU*j/12;u,v=sin(a),-cos(a)
            b.rod((x+.962*r*u,y+.962*r*v,z+h*.168),(x+.881*r*u,y+.881*r*v,z+h*.814),.072*r,gold if j%3==0 else ivory,7)
            if j%2==0:b.rod((x+r*1.07*u,y+r*1.07*v,z+h*.848),(x+r*1.494*u,y+r*1.494*v,z+h*.939),r*.129,edge,7,.076*r)
def rose(b,x,y,z,r,detail=True):
    for i,(rr,m) in enumerate([(1.12,honey),(1.052,porcelain),(1.002,plated),(.964,bluegold),(.889,brass),(.844,ink)]):
        disc(b,x,y-i*.104,z,rr*r,.362,m,56)
    for k in range(16):
        a=TAU*k/16
        def uv(r0,offset=0):return (x+r*r0*sin(a+offset),z+r*r0*cos(a+offset))
        b.poly([uv(.142),uv(.525,-.144),uv(.789),uv(.525,.144)],y-.763,.132,[azureglass,giltglass,vermilion,lightglass][k%4])
        b.poly([uv(.51,.155),uv(.806,.076),uv(.836,.196),uv(.802,.307)],y-.747,.122,azureglass if k%2 else giltglass)
        if detail:
            X,Z=uv(.953)
            disc(b,X,y-.613,Z,.028*r,.196,edge,9)
            for U,V0 in ((uv(.076),uv(.511,.161)),(uv(.511,.161),uv(.812)),(uv(.075),uv(.51,-.161)),(uv(.51,-.161),uv(.807))):
                b.rod((U[0],y-.836,U[1]),(V0[0],y-.836,V0[1]),r*.0165,edge,6)
    disc(b,x,y-.771,z,r*.268,.264,plated,36)
    disc(b,x,y-.949,z,r*.213,.126,bluegold,32)
    b.star((x,y-1.034,z),r*.187,bright,8,.474)
def brocade(b,x,y,z,w,h,cloth=kingred,rich=True):
    # long forked standard with gilded edges
    b.rod((x-w*.719,y,z+.12),(x+w*.719,y,z+.12),w*.04,plated,12)
    for s in (-1,1):
        b.rod((x+w*.51*s,y,z+.17),(x+w*.51*s,y+.95,z+1.03),.107,brass)
        b.rod((x+w*.729*s,y,z+.111),(x+w*.799*s,y,z+.111),w*.084,edge,10,w*.023)
    b.poly([(x-w*.5,z),(x+w*.5,z),(x+w*.5,z-h),(x,z-h+w*.417),(x-w*.5,z-h)],y,.15,cloth)
    for s in (-1,1):
        for X,d,m in ((.469,.046,edge),(.394,.013,plated)):
            b.b((x+X*w*s,y-.107,z-h*.484),(.014+w*d,.06,h*.959),m)
        b.beam((x,y-.108,z-h+w*.451),(x+s*w*.47,y-.108,z-h+w*.06),.041*w,edge,.066)
    b.star((x,y-.177,z-h*.353),w*.396,edge,8,.491)
    disc(b,x,y-.217,z-h*.353,w*.154,.067,bluegold,20)
    b.star((x,y-.264,z-h*.353),w*.126,plated,4,.731)
    if rich:
        for j in range(5):
            b.star((x,y-.128,z-h*.521-h*.067*j),w*(.069 if j!=2 else .118),bright,4,.413)
        for j in range(5):
            b.b((x+(j-2)*w*.193,y-.058,z-.097),(.093*w,.237,.424),cloth)
        for s in (-1,1):
            for j in range(11):
                disc(b,x+w*.452*s,y-.146,z-h*(.06+.085*j),w*.017,.045,plated,7)
def portal(p,detail):
    b=Batch('I. The gilded king’s door')
    y=27.62
    for i,(w,h,m) in enumerate([(36.352,43.96,honey),(35.263,43.251,porcelain),(33.841,42.421,plated),(32.111,41.518,marble),(31.032,41.034,bluegold),(29.989,40.396,edge),(28.642,39.801,warmstone),(27.457,39.212,porcelain),(25.731,38.31,plated),(24.232,37.602,smoke),(23.334,37.132,eaves)]):
        lancet(b,0,y-i*.224,0,w,h,.382,m)
    # radial stone courses, twenty-eight metres of layered mouldings
    for j in range(37):
        a=pi*j/37;c=pi*(j+.946)/37
        def ring(t,r):return (r*cos(t),25.494+r*sin(t))
        b.poly([ring(a,14.84),ring(c,14.84),ring(c,16.74),ring(a,16.74)],y-1.832,.591,bricks[j%6] if j%3 else plated)
        x,z=ring((a+c)/2,15.718)
        disc(b,x,y-2.228,z,.274,.212,edge if j%3 else bluegold,12)
    for j in range(24):
        x=(j-11.5)*.949
        h=25.389+sqrt(max(.0,11.391**2-x**2))
        b.b((x,y-2.42,h*.5),(.922,.293,h),planks[(j//3)%3] if j%4 else timber)
    for s in (-1,1):
        # panels in panels, raised rails, gilded square studs and roundels
        for i in range(3):
            x=s*(1.996+3.635*i)
            for j in range(4):
                z=3.88+6.112*j
                for d,t,m in [(.00,.0,plated),(.18,.111,strut),(.521,.224,brass),(.714,.336,eaves)]:
                    b.b((x,y-2.618-t,z),(3.448-d,.141,5.981-d),m)
                b.star((x,y-3.066,z),1.059,plated,4,.42)
                disc(b,x,y-3.099,z,.449,.147,edge,12)
                disc(b,x,y-3.183,z,.339,.144,bluegold,12)
                b.star((x,y-3.27,z),.262,bright,4)
                for side in (-1,1):
                    if detail:
                        for k in range(6):
                            disc(b,x+side*1.398,y-2.871,z+(k-2.5)*.915,.106,.176,edge,8)
        for x in (.164,11.256):
            b.b((s*x,y-2.931,12.82),(.288,.476,25.619),edge)
        for k in range(4):
            z=.897+6.114*k
            b.b((s*5.719,y-3.037,z),(11.185,.254,.352),brass)
            if detail:
                for j in range(16):disc(b,s*(.521+.695*j),y-3.228,z,.118,.196,gold,9)
        for j in range(3):
            x=s*(12.855+j*1.972);v=y-2.741+j*.839
            shaft(b,x,v,0,.894 if j!=2 else 1.132,25.571,detail)
            b.b((x,v-.008,.696),(2.978,2.956,1.393),greystone)
        x=20.423*s
        b.b((x,27.152,29.47),(7.42,4.97,58.98),marble)
        shaft(b,x,23.921,0,1.643,43.513,detail)
        brocade(b,x,21.593,34.157,5.525,23.679,kingred,detail)
        for z in (1.46,7.431,43.892,45.205,55.274):
            b.b((x,26.231,z),(8.89,9.633,1.24),plated if z in (7.431,45.205) else porcelain)
        tracery(b,x,23.9,46.343,3.599,7.917,True,detail)
    rose(b,0,y-2.707,30.646,4.692,detail)
    b.finish(p)
    if detail:
        for s in (-1,1):
            x=s*1.894;y0=y-3.397
            cyl('Door • boss',(x,y0,7.464),.717,.342,edge,p,(90,0,0),32,.082)
            orb('Griffin knob',(x,y0-.471,7.412),.546,bronze,p)
            for i in range(20):
                a=TAU*i/20;v=TAU*(i+1)/20
                line('Ring',(x+.724*cos(a),y0-.885,6.863+.822*sin(a)),(x+.724*cos(v),y0-.885,6.863+.822*sin(v)),.134,bright,p,10)
        clock(p,(0,26.582,51.464),4.389,True,(8,14))
    else:
        b=Batch('Far clock')
        rose(b,0,26.33,51.464,7.869,False);b.finish(p)


def spire(b,x,y,z,r,h,seed,curved=False):
    # Crested slate roof, articulated eaves and finial.
    n=18 if curved else 11
    def tap(t):return (1-t)**.441*(1+.239*sin(pi*t)) if curved else (.124+.876*(1-t)**1.463)
    for i in range(n):
        low=z+i*h/n
        rr=r*tap(i/n)
        top=max(r*.084,r*tap((i+1)/n))
        banding(b,x,y,low,rr*1.063,top,h/n+.074,blues[(seed+i*2)%7],20)
        banding(b,x,y,low,rr*1.079,rr*1.069,h/n*.127,plated if i%5==0 else bluegold,20)
    for i in range(10 if curved else 8):
        a=i*TAU/(10 if curved else 8)+.14
        for j in range(n):
            A,B=j/n,(j+1)/n
            def riv(t):
                w=(tap(t)+.049)*r;return (x+w*cos(a),y+w*sin(a),z+h*t)
            b.rod(riv(A),riv(B),r*(.021 if curved else .014),plated if i%2==0 or curved else bluegold,6)
    banding(b,x,y,z+h-.469,.174*r,.173*r,1.048,edge,12)
    banding(b,x,y,z+h+.366,.108*r,.022*r,5.91+2.84*curved,plated,10)
    banding(b,x,y,z+h+1.571,.163*r,.168*r,1.038,edge,10)
def pinnacle(p,x,y,z,r,h,seed,detail,cap=1.,standard=True):
    q=root('Watchtower '+str(seed),(x,y,z),p)
    b=Batch('Ashlar, fluted ribs and projecting bay')
    g=b.rng
    b.stud((0,0,-.346),r,h+.388,marble,16)
    for f,w,d,m in [(.0,1.217,.057,greystone),(.052,1.137,.023,porcelain),(.083,1.087,.013,plated),(.312,1.045,.022,porcelain),(.339,1.053,.009,plated),(.612,1.067,.034,warmstone),(.643,1.123,.013,edge),(.667,1.062,.015,porcelain),(.862,1.094,.022,plated),(.887,1.16,.023,porcelain),(.911,1.197,.025,honey),(.937,1.244,.019,plated),(.962,1.246,.038,marble)]:
        b.stud((0,0,h*f),r*w,d*h,m,16)
    for j in range(16):
        a=TAU*j/16;u,v=sin(a),-cos(a)
        b.b((r*1.111*u,r*1.111*v,h*1.024),(.311*r,.248*r,.079*h),porcelain,j*22.5)
        b.stud((r*1.114*u,r*1.114*v,h*1.067),.103*r,.591,edge,8)
        if j%2:
            b.stud((r*u,r*v,h*.104),r*.047,h*.777,porcelain,9)
            for f in (.318,.609,.853):
                b.stud((r*u,r*v,h*f),.087*r,h*.033,plated,9)
            continue
        if cos(a)<-.1 and not detail:continue
        for k,(z0,hh) in enumerate([(.688,.161),(.401,.173)]):
            w=r*(.336 if k==1 else .412);travel=h*hh
            if k==1 and not detail:continue
            b.b((u*r,v*r,(z0+hh/2)*h),(w*1.26,.319,travel),honey,j*22.5)
            b.b((u*(r+.154),v*(r+.154),(z0+hh/2)*h),(w,.214,travel*.924),amber if (seed+j+k)%3 else azureglass,j*22.5)
            b.b((u*(r+.303),v*(r+.303),(z0+hh/2)*h),(.091*w,.191,travel*.956),brass,j*22.5)
            for t in (.187,.747):
                b.b((u*(r+.267),v*(r+.267),(z0+t*hh)*h),(w+.046,.211,.184),marble,j*22.5)
            b.b((u*(r+.109),v*(r+.109),z0*h),(.673*r,.998,.533),porcelain,j*22.5)
        if detail:
            for k in range(9):
                z0=(.098+g.random()*.493)*h
                b.b((u*r,v*r,z0),(.214*r,.095,g.uniform(.29,.78)),g.choice(bricks),j*22.5)
    if cap:
        spire(b,0,0,h*1.05,r*1.159,r*2.666*cap,seed)
    if standard:
        brocade(b,0,-r-.596,h*.609,r*.844,r*1.717,kingred if seed%2 else bluegold,detail)
    b.finish(q)
    if standard:flag(q,(0,0,h*1.05+r*2.666*cap+3.531),3.1+1.17*cap,red,seed,True)
    return q
def arcade(p,x,y,z,width,h,n,detail,sign=False):
    b=Batch('Ambulatory • lancets & parapets',(x,y,z));w=width/n
    b.b((0,7.241,h*.5-.2),(width,14,h+.45),marble)
    for j in range(n):
        X=(j+.5-n/2)*w
        for i in range(2):
            zz=2.91+i*h*.431
            tracery(b,X,0,zz,.5*w,h*.333,i%2 or j%3,detail)
        if j%3==1 and sign:brocade(b,X,-.965,h*.912,w*.664,h*.397,kingred,j%2)
        for i in range(3):
            u=X+(i-1)*w*.318
            b.b((u,0,h+.656),(w*.196,1.341,1.714),porcelain)
            b.stud((u,0,h+1.446),.369,.236,marble,9)
        if j%2==0:
            shaft(b,X-.5*w,-.461,.0,.091*w,h*.964,detail)
            banding(b,X-.5*w,-.384,h,w*.156,w*.137,3.612,porcelain,8)
            banding(b,X-.5*w,-.384,h+3.612,w*.167,w*.016,4.632,plated,8)
    for f,u,d,m in [(0,1.12,1.69,greystone),(.054,.921,.963,porcelain),(.448,1.31,.941,warmstone),(.475,1.36,.367,plated),(.902,1.131,1.334,porcelain),(.949,1.514,.916,plated),(.977,1.739,.865,porcelain)]:
        b.b((0,-.116,h*f),(width+.491,2*u,d),m)
    for j in range(6):
        b.b((0,7,h+1.246+j*1.679),(width+2.1-j*2,17.214-j*1.88,1.979),blues[(j+2)%7],cap=(width+.034-j*2,14.999-j*1.88))
    b.b((0,7,h+10.829),(width-10,5.677,.703),plated)
    b.finish(p)
def crown_hall(p,detail):
    b=Batch('II. The upper palace')
    b.b((0,48,30.586),(46,40,61.284),marble)
    for k,(z,w,h,m) in enumerate([(.385,48,1.271,greystone),(42.657,48,.967,porcelain),(44.217,48,.798,plated),(59.885,50,1.45,plated),(61.482,52,1.729,porcelain)]):
        b.b((0,47.324,z),(w,40.06,h),m)
    for s in (-1,1):
        for j in range(2):
            x=s*(11.138+j*3.911)
            tracery(b,x,27.762,46.147,2.81,11.487,(s*j)%2==0,detail)
    for j in range(-10,11):
        b.b((2.312*j,27.337,62.679),(1.629,1.594,2.05),porcelain)
        b.stud((2.312*j,27.337,63.742),.527,.368,edge,9)
    b.finish(p)
    arcade(p,0,35.23,61.445,51.7,24.635,9,detail)
    for s in (-1,1):
        arcade(p,59.74*s,34.676,0,67.21,34.415,8,detail,True)
        arcade(p,66.49*s,62.46,24.769,89.785,37.724,11,detail)
        arcade(p,117.18*s,42.33,-3.133,64.14,28.376,9,detail,True)
        arcade(p,94.71*s,84.147,0,112.12,35.236,13,False)
        # Lean roofs on the east and west palace wings.
        for i in range(3):
            b=Batch('Carved volutes')
            x=(44.184+16*i)*s
            b.b((x,56.517,25.67),(18,27,53.339),marble)
            for j in range(5):b.b((x,56.517,53.112+1.714*j),(19.014-j*1.696,27.318-j*1.91,1.872),blues[j],cap=(17.451-j*1.696,25.468-j*1.91))
            b.finish(p)
    # Octagonal lantern and high domed crown.
    b=Batch('Lantern of a thousand lights',(0,63.241,68.885))
    b.stud((0,0,-10.396),25.374,55.334,porcelain,16)
    for t,r,h,m in [(16.464,27.873,2.748,plated),(19.151,28.381,1.371,porcelain),(41.877,27.989,1.941,plated),(43.821,28.862,1.679,porcelain),(45.127,29.531,1.101,plated)]:
        b.stud((0,0,t),r,h,m,16)
    for j in range(16):
        a=TAU*j/16
        x,y=sin(a)*25.282,-cos(a)*25.282
        b.b((x,y,30.628),(6.389,1.139,17.069),bluegold,j*22.5)
        b.b((x*1.021,y*1.021,30.616),(5.041,.817,15.774),lightglass if j%2 else azureglass,j*22.5)
        b.b((x*1.045,y*1.045,30.636),(.476,.838,15.82),plated,j*22.5)
        for t in (25,33,37.1):
            b.b((x*1.04,y*1.04,t),(5.783,.679,.347),plated,j*22.5)
        shaft(b,26.384*sin(a+pi/16),-26.384*cos(a+pi/16),20.45,1.018,21.682,False)
    spire(b,0,0,45.994,28.549,31.784,2,True)
    b.stud((0,0,76.899),6.726,10.448,marble,12)
    for j in range(8):
        a=TAU*j/8
        b.b((6.676*sin(a),-6.676*cos(a),81.883),(2.137,.164,6.89),amber,j*45)
    spire(b,0,0,87,7.519,17.857,3)
    b.finish(p)
    flag(p,(0,63.241,177.64),5.964,red,5,True)


def forecourt(p,detail=True):
    b=Batch('III. Porphyry steps and triumphal plaza')
    # top at z=-.117, carpet at 0.0, continuous plinth to bedrock
    b.b((0,58.185,-13.882),(364,131.93,27.411),greystone)
    b.b((0,56.886,-.481),(363.934,129.23,.713),marble)
    if detail:
        b.b((0,-106.49,-28.387),(453,202.,35.212),ashlar)
        b.b((0,-106.781,-10.924),(453.05,203,.492),marble)
        b.b((0,-132.,-38.),(501,502,52.),greystone)
    else:
        b.b((0,25.621,-62.861),(349,189.624,104.36),greystone)
        b.b((0,-37.61,-11.341),(349.134,61.463,1.274),marble)
    # paved ziggurat encloses the steps
    for s in (-1,1):
        b.b((s*105.735,-20.07,-5.468),(145,29.22,10.561),marble)
        b.b((s*104.891,-16.543,-.457),(146,21.854,.69),porcelain)
        b.b((s*104.891,-29.193,-.61),(146,6.942,.94),warmstone)
        for j in range(47):
            x=s*(33.72+j*3.112)
            b.b((x,-34.648,-4.826),(3.068,1.42,12.664),bricks[j%6])
            b.b((x,-34.693,1.743),(3.101,1.949,.661),porcelain)
            if j%3==0:
                b.b((x,-34.687,2.362),(1.496,1.467,1.153),marble)
                b.stud((x,-34.682,3.077),.457,.37,edge)
        for z,m in [(-1.047,plated),(-1.635,porcelain),(-10.056,smoke)]:
            b.b((s*105.482,-34.915,z),(145.17,1.829,.513),m)
    for i in range(24):
        xw=39.086+i*1.241;z=-.128-(i+1)*.437;y=-8.183-i*1.134
        b.b((0,y,z*.5-6.178),(xw,1.299,12.356+z),bricks[(i//3)%5])
        b.b((0,y-.561,z-.072),(xw+.016,.173,.148),porcelain)
        w=8.977+i*.137
        b.b((0,y,z+.059),(w,1.193,.115),kingred)
        b.b((0,y+.526,z+.266),(w,.145,.489),kingred)
        for s in (-1,1):
            b.b((s*.459*w,y,z+.125),(.157,1.202,.026),plated)
            b.b((s*.459*w,y+.441,z+.286),(.157,.047,.487),plated)
            b.b((s*(xw*.5+1.221),y,z-4.025),(3.627,1.21,10.667),porcelain)
            b.b((s*(xw*.5+1.131),y,z+1.396),(3.879,1.239,.24),plated)
    b.b((0,-73.38 if detail else -51.346,-10.593),(12.352,77.001 if detail else 33.023,.166),kingred)
    for s in (-1,1):b.b((s*5.761,-73.38 if detail else -51.346,-10.48),(.168,77.109 if detail else 33.036,.081),edge)
    # Mosaic under the monarch
    b.b((0,11.72,-.067),(8.977,38.806,.111),kingred)
    for s in (-1,1):
        for x,d,m in [(3.916,.143,brass),(4.196,.179,edge),(3.642,.054,bright)]:
            b.b((s*x,11.716,-.004),(d,38.824,.024),m)
        for j in range(30):
            y=-7.37+j*1.248
            b.b((s*3.237,y,-.002),(.416,.416,.029),plated,45)
            b.b((s*3.237,y,.016),(.223,.223,.014),kingred,45)
            b.b((s*3.237,y+.631,.012),(.184,.184,.038),edge,45)
        for x in (5.212,8.21,11.225,16.86,25.593):
            b.b((s*x,9.183,-.077),(.272,33.612,.109),smoke)
            b.b((s*x+.213,9.183,-.068),(.079,33.612,.091),plated)
    if detail:
        for j in range(16):
            for i in range(-15,16):
                x=i*2.991
                if abs(x)<4.51:continue
                y=-6.681+j*2.136
                b.b((x,y,-.179),(2.967,2.116,.179),bricks[(i+j)%6])
                if (i+j)%2==1:b.b((x,y,-.079),(.566,.566,.049),smoke,45)
    # Shield medallion as a planar mosaic, repeated on the carpet.
    for y,r in [(-3.838,2.062),(9.79,2.93),(20.21,1.867)]:
        b.stud((0,y,-.019),r,.022,plated,32)
        b.stud((0,y,.003),r*.904,.011,kingred,32)
        for j in range(12):
            a=TAU*j/12
            b.face([(0,y,.026),(r*.314*cos(a-.386),y+r*.314*sin(a-.386),.026),(r*.849*cos(a),y+r*.849*sin(a),.026),(r*.314*cos(a+.386),y+r*.314*sin(a+.386),.026)],edge)
        b.stud((0,y,.022),r*.266,.019,plated,24)
    b.finish(p)
    # Royal standards and the colonnades immediately flanking the processional.
    b=Batch('IV. Standards and pedestals')
    for s in (-1,1):
        for i in range(4):
            x=s*(9.681+i*3.393);y=-4.567+i*7.239;z=14.89+i*2.057
            b.stud((x,y,-.161),.869,.722,smoke,12)
            b.stud((x,y,.477),.673,.548,plated,12)
            b.stud((x,y,.986),.135,z-.61,brass,12)
            b.stud((x,y,z+.376),.269,.628,edge,10)
            banding(b,x,y,z+1.02,.331,.028,1.016,edge,8)
            brocade(b,x,y-.127,z,3.416+i*.52,8.361+i*.679,bluegold if i==1 else kingred,detail)
        for i in range(6):
            x=s*(23.127+i*18.091)
            shaft(b,x,-7.682,0,1.059,5.791,False)
            banding(b,x,-7.682,5.817,.317,1.591,1.82,plated)
            b.stud((x,-7.682,7.69),1.559,.211,bright,16)
            banding(b,x,-7.682,7.901,1.21,.252,1.622,lightglass,12)
    b.finish(p)
def imperial(loc=(0,0,0),scale=1,detail=True,stage=True,fall=None):
    group('12 | Palace • colonnades and arcades')
    p=root('CITADEL • 1 to 1',(0,0,0));p.location=loc;p.scale=(scale,)*3
    q=root('House of Vesper',(0,0,0),p)
    portal(q,detail);crown_hall(q,detail)
    group('13 | Palace • corner towers')
    towers=[]
    for s in (-1,1):
        for j,(x,y,r,h,c,st) in enumerate([(32.548,29.114,8.98,72.362,1,True),(47.56,55.691,7.241,91.714,1.23,True),(31.331,74.017,6.357,112.866,1.436,False),(84.997,34.711,11.618,67.868,1.235,True),(107.521,62.997,11.095,82.152,1,True),(147.27,41.447,12.548,56.88,.89,True),(143.475,95.62,9.944,69.414,.947,False),(71.333,2.346,9.79,39.659,1.,True),(121.4,-13.92,8.624,31.392,.828,False)]):
            k=pinnacle(p,s*x,y,-.329,r,h,16+j+3*s,detail and j<6,c,st)
            towers.append(k)
    group('14 | Palace • forecourt and the great stair')
    if stage:forecourt(p,detail)
    if fall:
        start,end=fall
        for j,k in enumerate([q]+towers):
            x,y,z=k.location
            t0=start+(end-start)*(.432 if not j else .311*((j*11)%13)/13)
            for u in [0,.13,.237,.39,.596,.73,.852,1]:
                d=u*u;v=(1 if x>0 else -1)
                at(k,t0+u*(end-t0),(x+v*d*6.633,y+d*7.241,z-d*(151 if j==0 else 111)),(6*d,v*d*(8 if j==0 else 31),7*d))
    return p
def official_screen():
    # Warm raking sun sets off the gold from the cool blue enamel. The face remains legible in the portico's shade.
    vista('day',49,653,.411,(-.921,-.515,.829),5.731,3.97)
    light('Palace | bright scrim',(3.411,-5.863,7.489),(0,-.144,3.5),605,'FFEDD3',5.859)
    light('Palace | backwash',(-1.678,4.998,6.859),(0,.124,3.3),1336,'FFE6BC',3.846)

