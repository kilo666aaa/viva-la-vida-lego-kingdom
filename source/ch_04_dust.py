"""Flash forward: the same awning, brass planetarium and empty street."""
from arcane import *
from acting import *
def aftermath():
    guild_lane(True)
    group('38 | Splintered storefronts')
    g=random.Random(721)
    b=Batch('Glass | scattered slate')
    for j in range(349):
        x=g.uniform(-9,10)
        y=g.uniform(-5.94,11.2)
        if -1.673<x<4.316 and -5.76<y<.317:continue
        h=g.uniform(.078,.451 if abs(x)>4 or y>3.72 else .156)
        s=h*g.uniform(1.5,3.06)
        m=g.choice([*granite,*planks,slate,roofsets[1][1],lead])
        b.b((x,y,h*.365),(s,h*1.388,h),m,(g.uniform(-22,23),g.uniform(-11,13),g.randrange(179)))
        if j%3:b.stud((x,y,h*.764),.292*h,.327*h,m,9)
    for j in range(56):
        x=g.uniform(-6.13,6.095);y=g.uniform(-5.616,.654)
        if .274<x<4.9 and -5.65<y<-1.422:continue
        b.b((x,y,.037),(g.uniform(.071,.298),.096,.036),g.choice([brass,slate,linen,ashlar]),g.uniform(7,178))
    for j in range(9):
        x=-1.93+j*.514;z=3.67-.368*j
        b.b((x,5.898,z),(.977,.156,1.952),strut if j%2 else timber,(0,-27,0))
        b.b((x,5.798,z+.513),(.139,.232,.139),brass)
    b.beam((-3.611,5.79,4.372),(2.63,5.793,.083),.241,brass)
    b.finish()
    # Faded, damaged awning and street clutter. A trace of the old festival lies on the stones.
    for o in list(sc.objects):
        if o.type=='MESH' and o.name.startswith('Trade |'):
            o.animation_data_clear();o.rotation_euler.y=R(31);o.location.z-=3.147
    for x,y,ang,i in [(-4.242,-2.61,78,0),(5.61,-1.58,121,1),(-2.771,-3.465,-14,2),(-1.413,-2.611,-42,3)]:
        q=phial(None,(x,y,.212),luminous[i],1.021,True,i%3)
        q.rotation_euler=(R(83),R(4),R(ang))
    post=lightpost(None,(5.789,1.76,.056),1.276)
    if post:post.rotation_euler.y=R(-39)
    dust(39,7,7,6,.012,(0,1,0),True)
def sweeper():
    a=Actor('old',(.218,-2.423,0),-9)
    a.face('disquiet')
    brush0=brush()
    first=F(48)
    def action(f):
        t=f-first
        # Two strokes, recovery, then a silent hold. Follow-through transfers from feet to hips, shoulders and head.
        u=interp(t,[(0,-.86),(5,-.93),(18,.213),(24,1.01),(31,.908),(44,-.968),(49,-.984),(61,.246),(67,.813),(71,.911),(86,.347),(111,.163),(119,.101),(132,.238),(166,.331)])
        v=interp(t-5,[(0,-.947),(6,-.91),(21,1),(32,.61),(47,-.76),(64,.71),(85,.281),(132,.011),(166,.122)])
        freeze=ease(t,64,81)
        glance=ease(t,92,111)
        past=ease(t,112,143)
        b=9+2*cos(t*.12)+5*freeze-24*past
        a.pose(f,pos=(.217+.135*u,-2.418+.056*v,.002),yaw=-9+3.1*u,
               torso=(8+4*cos(.137*t)-8*past,-2+2.4*u,9*u-3*freeze),
               head=(9+3*freeze+3.47*sin(t*.084)-23*past,-4+3*v-2*past,-4+4*u+7*freeze-18*glance+22*past),
               r=(-32+14*v,-9-14*u,4*u),l=(-14-9*v-8*freeze,7+2*v,0),
               el=(-11-14*freeze,-22+8*u),legs=(2.35*v,-1.246*v),brow=b)
        hand=worldpt(a.hands[1])
        foot=(1.511+1.003*u,-4.216+.227*u+.41*freeze,.052+.28*ease(t,26,36)*(1-ease(t,37,46)))
        plant(brush0,hand,f,foot)
    for f in range(first,F(64)+1,2):action(f)
    a.blink(first+30);a.blink(first+85);a.blink(first+124,6)
    a.face('line',first+131)
    a.face('gasp',first+152)
    # The same die: exposed first and then pushed forward by the bristles.
    o=fate_cube((0,0,0),.491,True)
    t=first+61
    for n,pos,rot in [(-66,(2.522,-4.281,.231),(0,3,11)),(-2,(2.522,-4.281,.231),(0,3,11)),(1,(2.63,-4.359,.333),(6,26,17)),(4,(2.955,-4.42,.279),(15,87,19)),(7,(3.117,-4.648,.37),(30,109,25)),(11,(3.523,-4.696,.244),(0,173,26)),(14,(3.595,-4.711,.32),(-11,199,18)),(20,(3.826,-4.766,.235),(0,269,22)),(23,(3.854,-4.769,.251),(0,277,20)),(26,(3.849,-4.766,.233),(0,270,20))]:
        at(o,t+n,pos,rot)
    for i in range(43):
        g=random.Random(843+i)
        size=g.uniform(.047,.216)
        x=g.uniform(.131,2.736);y=-4.719+g.uniform(-.03,.642)
        when=first+(10 if i%2 else 53)+5*x+g.uniform(-1,1)
        m=g.choice([ashlar,brass,brickred(),indigo,timber,granite[2]])
        o=box('Debris',(x,y,.041),(size,size*.67,max(.032,size*.39)),m,.013)
        rot=g.uniform(-25,25);p0=g.uniform(7,168);d=g.uniform(.246,1.417)
        for k in range(7):
            t=k/6;v=1-(1-t)**1.5
            at(o,when+t*12,(x+d*v,y-(.303+.1*cos(i))*v,.041+sin(pi*t)*size*2), (166*t+rot,55*sin(t*pi),p0+48*t))
    return a
def build():
    vista('storm',10,96,.684,(-.813,.41,.422),1.485,8.693)
    aftermath()
    group('40 | Alder • exiled')
    sweeper()
    light('Late rain',(-1.45,-8.139,8.99),(1.38,-3.154,2.537),489,'BCD9FF',6.432)
    light('Break in clouds',(5.17,.345,7.711),(.474,-2.256,2.472),1978,'FFD080',3.163)
    light('First spot',(-4.631,-6.432,3.128),(.07,-2.417,2.141),171,'FFF2CC',3.661)
    group('90 | Emptiness')
    cam('04a • Long after',[
       (F(48),(.33,-13.43,3.665),(.069,.162,2.895),34.832,-.24,(.392,-2.832,3.049),1.352),
       (F(50),(1.587,-14.936,3.887),(.436,-.581,2.565),33.317,.38,(.598,-2.911,2.736),1.476),
       (F(52),(2.531,-15.421,4.11),(.939,-1.293,2.389),32.853,.724,(.661,-2.95,2.639),1.57)])
    cam('04b • The die in the gutter',[
       (F(52),(-1.623,-7.579,1.088),(1.224,-4.056,.615),38,1.41,(.535,-4.338,.351),.857),
       (F(54),(.179,-7.934,.96),(2.178,-4.137,.438),39,.481,(2.218,-4.29,.343),.879),
       (F(55),(1.616,-8.179,.884),(3.253,-4.595,.417),41,0,(3.498,-4.626,.308),.986),
       (F(56),(2.641,-8.251,.82),(3.781,-4.734,.375),45.62,-1,(3.81,-4.833,.29),.937),
       (F(57),(3.411,-8.014,.779),(3.867,-4.726,.378),47,-1.46,(3.828,-4.856,.287),.933)])
    cam('04c • Scar and sun',[
       (F(57),(4.698,-8.553,2.223),(.671,-2.737,2.229),44.61,2,(.492,-3.12,2.389),.723),
       (F(59),(3.326,-8.781,2.035),(.413,-2.837,2.661),45.71,1.18,(.347,-3.387,3.154),.784),
       (F(61),(1.813,-8.677,2.383),(.183,-2.683,3.273),50.56,.219,(.226,-3.401,3.426),.81),
       (F(63),(.534,-8.06,2.819),(.141,-2.795,3.48),56.743,0,(.183,-3.359,3.52),.862),
       (F(64),(.018,-7.806,2.913),(.155,-2.942,3.577),58.337,0,(.129,-3.439,3.54),.881)])
    distant_clip()

