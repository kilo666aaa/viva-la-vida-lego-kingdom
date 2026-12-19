"""Bell of the Scheldt, the last clock that kept time with the heart of the city."""
from horology import *
from realm import region
from palace import clock
from flight import flock,storm,dragon
def gantry(loc=(31.6,-31.7,46.12),broken=False):
    group('20 | North bell tower')
    q=root('The North bell',loc)
    b=Batch('The clock lodge')
    b.b((0,0,-26.051),(11.931,10.882,31.892),porcelain)
    for j in range(12):
        z= -40.03+j*2.27
        for i in range(4):
            b.b(((i-1.5)*2.959,-5.517,z),(2.932,.362,2.24),bricks[(j+2*i)%len(bricks)])
    clock(q,(0,-5.963,-16.46),2.638,True,(11,47),silkblue)
    for i in (-1,1):
        for j in (-1,1):
            x=i*5.932;y=j*5.34
            b.b((x,y,-26),(1.37,1.366,32.26),marble)
            for t in range(5):
                zz=-37.27+5.864*t
                b.b((x,y,zz),(1.846,1.701,.293),edge)
                shaft(b,x,y,zz+.239,.581,5.46,False)
            # Fluted columns around an open arched belfry.
            shaft(b,x,y,-10.58,.645,14.39,True)
            for side in (-1,1):
                shaft(b,x+.614*side,y,-10.34,.272,13.046,False,plated)
            b.b((x,y,-10.278),(2.314,2.311,1.799),marble)
            b.b((x,y,-9.416),(2.414,2.414,.333),plated)
            b.b((x,y,2.276),(2.609,2.596,1.378),marble)
            b.b((x,y,2.132),(2.704,2.709,.276),plated)
            b.b((x,y,5.92),(2.63,2.634,4.78),porcelain)
            spire(b,x,y,8.27,2.216,6.74,11+j)
            b.b((x,y,3.383),(3.026,3.021,.276),brass)
        brocade(b,5.782*i,-6.784,-11.617,2.126,10.75,kingred,True)
        for jj in range(9):
            x=(-4+jj)*1.16
            y=5.271*i
            b.b((x,y,-9.177),(.366,.453,2.596),porcelain)
            b.stud((x,y,-7.976),.222,.133,brass,12)
        b.b((0,5.271*i,-8.273),(11.065,.591,.336),golden)
        for t in range(13):
            a=pi*t/13;d=pi*(t+1)/13
            b.beam((5.923*cos(a),i*5.29,.364+4.236*sin(a)),(5.923*cos(d),i*5.29,.364+4.236*sin(d)),1.164,porcelain,1.211)
            b.rod((5.674*cos(a),i*5.91,.334+3.901*sin(a)),(5.674*cos(d),i*5.91,.334+3.901*sin(d)),.137,edge,10)
    for i,h in enumerate((-25.161,-23.021,-22.47,-11.184,-10.633,-10.219,-9.921,4.987,5.46,5.889,6.541,7.987,8.538)):
        a=(.109,.48,.171)[i%3]
        b.b((0,0,h),(13.53+a*2,11.406+2*a,.26+a*.477),[plated,warmstone,marble][i%3])
    b.b((0,0,6.688),(12.111,11.311,3.228),smoke)
    for i in range(17):
        x=(i-8)*.707
        b.b((x,-5.891,7.119),(.198,.424,1.72),edge)
        b.star((x,-6.151,7.126),.163,bright,4)
    spire(b,0,0,8.627,7.873,15.306,75,True)
    b.b((0,0,.718),(13.103,.871,1.163),timber)
    for i in (-1,1):
        b.b((2.241*i,0,.767),(.741,1.231,1.719),brass)
        disc(b,i*2.241,-.786,.841,.236,.289,edge,12)
        b.beam((i*4.967,0,.448),(i*1.671,0,4.727),.617,timber,.744)
        b.b((5.16*i,0,-4.497),(.757,.723,10.948),timber)
        b.b((5.16*i,0,.239),(1.016,8.561,.621),timber)
        b.rod((4.217*i,-1.077,.968),(4.217*i,-1.077,-9.926),.084,bronze,10)
    b.finish(q)
    j=gear(q,(4.43,-.978,.419),1.301,28,sc.frame_start,sc.frame_end,1,1)
    gear(q,(5.57,-1.209,-1.497),.846,18,sc.frame_start,sc.frame_end,-1,2)
    bell,c=chime_body((0,0,-.397),3.54,True);bell.parent=q
    if not broken:peal(bell,c,sc.frame_start,sc.frame_end,41.739,17.761,1.037)
    else:
        for f,t in [(0,.0),(15,-7),(21,9),(26,1),(37,-12),(45,9),(52,-11)]:
            at(bell,sc.frame_start+f,(.042*f,-.0039*f*f,-.397-.00973*max(0,f-16)**2),(t*1.2,18+t,f*.253))
        for f in range(53,130,3):
            u=(f-52)/24
            at(bell,sc.frame_start+f,(2.184+1.943*u,-10.546-9.686*u,-13.007-15.91*u-12.662*u*u),(-13-u*140,7+171*u,13+28*u))
    rope=root('Ringer',(4.16,-1.066,.641),q)
    for i in range(18):
        line('Braided cord',(0,0,-i*.464),(0,0,-i*.464-.483),.083,tobacco,rope,12)
        cyl('Bead',(0,0,-i*.464),.103,.188,bronze,rope,n=12)
    for f in range(sc.frame_start,sc.frame_end+3,3):at(rope,f,rot=(.624*cos(f*.12),3.262*sin(f*TAU/41.739),0))
    return q,bell
def bellset(stormy=False,loc=(31.6,-31.7,46.12)):
    vista('storm' if stormy else 'sunset',71,699,.623,(-.864,-.478,.584),1.462 if stormy else 6.34,4.162)
    region(False,True,False)
    grand_staircase()
    q,bell=gantry(loc,stormy)
    light('Copper reflection',V(loc)+V((-4.216,-9.189,3.537)),V(loc)+V((0,0,-4.1)),2992,'8297CC' if stormy else 'FFDA88',7.427)
    light('City glow',V(loc)+V((2.773,3.781,-4.511)),V(loc)+V((0,0,-4.003)),2151,'FFB051',4.609)
    return q,bell


def grand_staircase():
    group('36 | Lanterns, the stair and cypresses')
    b=Batch('The stairway to the upper city')
    g=random.Random(3571)
    for i in range(66):
        y=41.784+i*.99;z=3.328+i*.466
        w=(28.943-8.423*i/66)
        b.b((0,y,z-1.631),(w,1.04,3.275),bricks[i%6])
        b.b((0,y-.052,z+.039),(w+.23,1.087,.101),porcelain)
        b.b((0,y-.073,z+.132),(7.377,.983,.16),silk)
        for s in (-1,1):
            b.b((s*3.5,y-.076,z+.199),(.161,.997,.056),plated)
            b.b((s*w*.493,y,z+.371),(.669,1.043,1.876),marble)
            b.b((s*w*.493,y,z+1.319),(.761,1.057,.174),plated)
            if i%6==1:
                x=s*w*.493
                b.stud((x,y,z+1.384),.223,2.07,brass)
                b.stud((x,y,z+3.402),.361,.784,amber)
                banding(b,x,y,z+4.223,.586,.067,.691,plated,8)
            if i%7==0:
                x=s*(w*.511+3.386);h=3.02+2.397*g.random()
                b.b((x,y,z*.5-1.144),(5.866,7.779,z+1.478),warmstone)
                b.b((x,y,z-.517),(5.941,7.748,.468),porcelain)
                for j in range(3):banding(b,x,y,z+h*j*.222,2.103-.337*j,.52,h*.763,leaf if j%2 else green,12)
            if i%4==1:
                x=6.991*s
                b.stud((x,y,z+.061),.292,.556,ink,8)
                b.b((x,y,z+.827),(.679,.472,.691),navy)
                b.stud((x,y,z+1.171),.32,.398,sun,10)
                b.stud((x,y,z+1.497),.351,.233,plated,12)
                b.b((x,y,z+1.886),(.114,.362,.407),red)
    b.b((0,111.463,33.371),(20.359,13.626,.461),marble)
    b.b((0,112.541,33.659),(7.291,15.208,.123),silk)
    for s in (-1,1):
        for k in range(8):
            x=s*(19.04+6.514*k)
            z=30.42
            b.b((x,104.984,20.124),(6.484,1.143,26.68),bricks[k%6])
            shaft(b,x-2.632,104.17,9.683,.451,24.213,False,marble)
            tracery(b,x,104.183,15.142,3.661,15.65,True,False)
            b.b((x,104.297,32.877),(6.531,1.812,.567),plated)
            if k%2==0:brocade(b,x,103.511,31.416,2.93,8.934,kingred,True)
        for i in range(11):
            x=s*(16.981+i*4.57)
            b.b((x,105.061,33.815),(4.369,.982,1.427),porcelain)
            b.stud((x,105.,34.558),.398,1.06,edge,10)
            b.stud((x,105.,35.597),.364,.732,amber,12)
        for i in range(4):
            x=(17.334+i*14.723)*s
            b.b((x,110.361,33.86),(8.293,7.26,.477),green)
            for j in range(3):banding(b,x,110.255,33.993+j*1.827,3.262-j*.66,.221,4.944,leaf if (i+j)%2 else green,12)
    b.finish()

