"""One continuous camera from the river through to the merchant's landing.
The Phoenix stall is a physical extension of the original quayside, on the upper boardwalk.
"""
from arcane import *
from acting import *
from divination import prophecy,pier_life
ORIGIN=V((-9.033,-15.958,8.346))
U=.396
def landing():
    group('31 | Market • on the west wharf')
    before=set(sc.objects)
    g=random.Random(35627)
    q0=Batch('Pilings, deck, retaining wall and skywalk')
    q0.b((-.741,5.628,-.691),(23.415,35.56,.93),timber)
    q0.b((-.741,5.628,-.244),(23.315,35.559,.169),ashlar)
    for i in range(30):
        y=-11.544+i*1.177
        for j in range(9):
            x=-11.021+j*2.571
            q0.b((x,y,-.134),(2.544,1.152,.253),g.choice(cobble))
    for side in (-1,1):
        x=-.741+side*11.581
        for j in range(9):
            y=-11.224+j*4.246
            q0.stud((x,y,-22.1),.332,23.464,strut)
            q0.stud((x,y,.984),.402,.248,brass)
            q0.beam((x,y,-4.96),(x,y+2.851,-.671),.493,timber)
        for k in (0,1):q0.b((x,5.637,.481+.568*k),(.222,35.298,.136),brass)
    for j in range(14):
        x=-11.42+j*1.621
        q0.b((x,-11.956,-.694),(1.595,.783,1.246),marble)
        if abs(x)>6.089:
            q0.b((x,-11.961,.439),(.31,.239,1.038),plated)
            q0.b((x,-11.943,1.011),(1.626,.324,.154),porcelain)
    for i in (-1,1):
        for y in (6.711,15.633):
            x=9.253*i
            b=Batch('Linen of the cloth guild',(x,y,.023))
            for k in range(4):bunch(b,g.uniform(-.817,.817),g.uniform(-.487,.365),.114,3.047)
            b.finish()
            for t in (-1,1):q0.stud((x+t*2.128,y,.037),.121,6.038,brass)
            for k in range(9):
                m=g.choice([linen,silk]) if i>0 else (teal if k%2 else linen)
                q0.b((x+(k-4)*.541,y+.14,6.306),(.564,3.932,.129),m,(16,0,0))
                q0.b((x+(k-4)*.541,y-1.742,5.553),(.551,.147,.611),m)
            q0.b((x,y,1.061),(4.59,2.659,1.99),timber)
    q0.finish()
    # A two-storey shop on the landward side. Keep the central sight line down the canal open.
    o=facade(87,(-8.464,5.62,-.052),3.4,2,6.717,7.232,1,store=True)
    o.scale=(1.665,)*3
    for i in range(4):
        x=-9.434+i*5.611
        y=8.633+2.739*i
        lightpost(None,(x,y,.021),1.323)
    for y in (7.774,18.554):
        festoon(None,(-10.339,y,9.634),(9.66,y+.53,7.951),19,2.453,True)
    for i,(name,x,y,angle) in enumerate([('boy',1.668,3.74,-16),('porter',7.661,11.31,-65),('gardener',4.677,9.44,18),('sailor',2.213,17.32,-31),('weaver',-2.526,11.902,38),('florist',6.446,14.783,103),('runner',-1.8,15.494,-39),('merchant',3.291,20.315,181)]):
        a=Actor(name,(x,y,0),angle,.967)
        if i in (2,5):walking(a,F(42),F(58),(x-1.934,y-6.62,.01),reach=.73,look=(-7,4,-12),blinks=[491+i*10])
        else:listen(a,F(42),F(58),(-7,0,-7),(0,3,-32+5*i),547+i*4,i)
    guild_lane(platform=True)
    lane_actors(False,F(53))
    pier_life()
    prophecy(F(56)+4,F(61)-1)
    dust(54,6.383,5.821,6.383,.018,(0,1,.0))
    dusk=set(sc.objects)-before
    group('31 | The upper quay • units')
    origin=root('Phoenix • west pier',ORIGIN)
    origin.scale=(U,)*3
    for o in dusk:
        if o.parent is None:
            o.parent=origin
            if o.type=='LIGHT':o.data.energy*=U**2
    def place(pt):return ORIGIN+U*V(pt)
    light('Phoenix • striped bounce',place((-4.048,-6.06,6.32)),place((0,0,2.364)),167,'FFE0AF',2.128)
    light('Phoenix • rim',place((3.745,3.493,6.512)),place((0,0,2.593)),216,'FFB95E',1.662)
    return origin
def build():
    vista('day',22,359,.80,(.41,.9,1.045),6.757,4.8)
    canal();wharf();occupation()
    landing()
    group('90 | Canal • unbroken')
    driftcam('03b • Vesper Sound / Swan Street',[
        (F(42),(2.721,-35.62,23.363),(-1.41,-5.063),26.492,-.06,74,3.211),
        (F(44),(1.841,-34.418,22.919),(-1.113,-5.085),26.751,.062,73,3.311),
        (F(46),(.539,-33.021,22.392),(-.414,-5.329),26.936,.14,69,3.37),
        (F(48),(-1.012,-31.438,21.581),(.19,-5.799),27.24,.16,61.326,3.512),
        (F(49),(-1.924,-30.614,20.807),(.17,-6.68),27.186,-.066,54.127,3.414),
        (F(50),(-3.308,-29.487,19.442),(-2.913,-11.452),26.336,-1.114,38.441,3.704),
        (F(51),(-5.236,-28.441,17.401),(-8.913,-21.843),25.087,-2.087,22.831,3.766),
        (F(52),(-7.187,-27.381,14.844),(-8.82,-24.694),24.72,-2.211,13.33,3.402),
        (F(53),(-8.926,-25.916,12.819),(.345,-17.811),26.316,-1.12,10.439,3.072),
        (F(54),(-9.987,-24.293,11.46),(6.423,-12.24),28.229,-.38,8.699,3.038),
        (F(55),(-10.288,-22.851,10.371),(9.43,-6.98),30.688,.217,7.002,2.961),
        (F(56),(-10.111,-21.959,9.984),(9.934,-4.235),32.937,.296,6.124,2.911),
        (F(57),(-9.726,-21.503,9.861),(7.186,-3.449),34.169,.143,5.551,2.94),
        (F(58)-1,(-9.266,-21.209,9.789),(2.721,-2.812),34.766,-.065,5.268,2.987),
        (F(59),(-9.071,-20.511,9.744),(-2.921,-.821),37.63,-.16,3.938,2.881),
        (F(60),(-9.119,-18.713,9.826),(-5.827,1.917),43.222,.077,1.969,2.86),
        (F(61)-5,(-9.211,-17.547,9.894),(-7.835,1.072),49.113,.183,.816,3.845),
        (F(61)-1,(-9.322,-16.996,9.909),(-4.983,-.041),55.64,0,.182,3.478)],True)
    sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.312
    distant_clip()

