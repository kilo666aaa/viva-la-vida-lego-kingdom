"""The lower ward: glassblowers, dye masters and the guild that can weigh a promise."""
from drama import *
from honour import knight,plated,edge,bluegold,marble,porcelain,vermilion,azureglass,lightglass,darksteel,steel,brocade
indigo=surf('Constellations | dye','372065','canvas',.361)
viola=mat('Twilight resin','6741A6',.205,.263)
citrine=mat('Tincture | amber','FF9215',.192,.169,.87)
aqua=mat('Tincture | lake','03D7DF',.242,.163,1.47)
poppy=mat('Tincture | carmine','F72B4D',.214,.226,1.007)
absinthe=mat('Tincture | absinthe','9DE837',.188,.217,.87)
cosmic=mat('Tincture | violet','B94AFF',.18,.184,1.135)
ice=mat('Fire | core','A4FFFB',.048,.173,3.258)
spark=mat('Fire | sparks','FFF0A0',.014,.217,6.3)
luminous=[aqua,citrine,poppy,absinthe,cosmic]
def loop(parent,loc,r,rr,m,angle=(0,0,0),n=32):
    # Smooth round wire in the XZ plane.
    points=[];faces=[]
    for i in range(n):
        t=TAU*i/n
        for j in range(8):
            a=TAU*j/8
            points.append(((r+rr*cos(a))*cos(t),rr*sin(a),(r+rr*cos(a))*sin(t)))
            k=i*8+j;v=i*8+(j+1)%8
            faces.append((k,v,(v+8)%(8*n),(k+8)%(8*n)))
    me=meshdata(('Wire ring',r,rr,n),points,faces,0,smooth_faces=True)
    return obj('Ring',me,loc,m,parent,angle)
def phial(parent,loc,color,s=1,cork=True,variant=0,tilt=0):
    q=root('Vial | glass',(loc[0],loc[1],loc[2]),parent,(0,tilt,0));q.scale=(s,)*3
    if variant==1:
        shape=[(.113,0),(.192,.024),(.206,.062),(.206,.366),(.185,.41),(.079,.489),(.071,.589)]
    elif variant==2:
        shape=[(.231,0),(.255,.018),(.274,.061),(.149,.352),(.084,.458),(.078,.607)]
    else:
        shape=[(.147,.0),(.206,.044),(.254,.147),(.249,.261),(.188,.341),(.091,.407),(.072,.599)]
    lathe('Stained bottle | toy glass',(0,0,0),shape,color,q,n=16)
    cyl('Flared lip',(0,0,.553),.119,.086,edge,q,n=20)
    if cork:cyl('Cork',(0,0,.641),.078,.124,tobacco,q,n=12)
    if variant==1:
        cyl('Label',(0,0,.235),.209,.158,linen,q,n=16)
        star('Seal',(0,-.211,.235),.078,lead,q,4)
    else:
        box('Caustic',(-.132,-.189,.236),(.036,.03,.097),ice if color==aqua else pearl,.016,q,(0,-7,-37))
    return q
def apothecary(loc=(-2.714,1.09,0),yaw=19):
    a=Actor('merchant',loc,yaw)
    a.face('smile');q=a.head;p=a.torso
    for s in (-1,1):
        # two fine brass rings around each printed eye
        e=root('Optician | tilted rim',(.346*s,-.949,.006),q,(0,0,s*17))
        loop(e,(0,0,0),.306,.043,brass)
        loop(e,(0,-.03,0),.279,.019,edge)
        line('Frame',(.202*s,-.011,.224),(.264*s,-.054,.126),.022,cream,e)
        line('Hinge',(.622*s,-.846,.041),(.969*s,-.271,.128),.033,bronze,q)
        cyl('Joint',(.951*s,-.243,.156),.076,.135,gold,q,(0,90,0))
    line('Bridge',(-.076,-1.041,.024),(.078,-1.041,.024),.032,brass,q)
    # A dark bottle-green toque, faceted lens rig and coiled feather.
    lathe('Master’s cap',(0,0,.834),[(1.074,-.209),(1.082,-.086),(1.011,.029),(.972,.307),(.871,.538),(.561,.627),(.376,.689)],teal,q,40)
    cyl('Brim braid',(0,0,.714),1.094,.122,plated,q,n=40)
    band(q,'Dark band',(0,0,0),1.047,.793,1.051,leather,-91,91,.036)
    feather(q,(.774,-.477,1.067),silk,(-13,19,26))
    for s in (-1,1):
        e=root('Lenses',(.341*s,-1.018,.912),q,(-8,0,17*s))
        cyl('Bezel',(0,0,0),.282,.176,bronze,e,(90,0,0),32,b=.032)
        cyl('Bezel | leaf',(0,-.062,0),.247,.167,gold,e,(90,0,0),32,b=.029)
        cyl('Blue lens',(0,-.133,0),.196,.097,bluegold,e,(90,0,0),32,b=.037)
        orb('Glint',(-.071,-.198,.073),.039,ice,e)
    # Work apron, pen and travelling scales
    box('Pinafore',(0,-.524,.774),(1.218,.115,.981),timber,.049,p)
    for s in (-1,1):
        box('Strap',(.435*s,-.55,1.289),(.155,.141,.407),leather,.036,p,(0,s*24,0))
        stud('Rivet',(.401*s,-.627,1.212),.055,.044,edge,p,(90,0,0))
    for i in range(3):phial(p,((i-1)*.322,-.694,.327),luminous[(i+1)%5],.633,True,i)
    box('Case',(0,-.826,.446),(1.139,.079,.166),leather,.018,p)
    for j in (-1,1):stud('Stud',(j*.453,-.888,.451),.057,.042,edge,p,(90,0,0))
    loop(p,(0,-.617,.961),.166,.024,plated)
    star('Order',(0,-.645,.966),.127,bright,p,5)
    return a
def conjurer(loc=(1.87,.461,0),yaw=-24):
    a=Actor('weaver',loc,yaw);a.face('line')
    p=a.head;c=a.torso
    q=root('Gnomon | folded hat',(0,0,.609),p,(-5,3,0))
    cyl('Broad brim',(0,0,0),1.497,.166,indigo,q,n=48,b=.059)
    cyl('Braid',(0,0,-.048),1.499,.047,edge,q,n=48)
    lathe('Cone',(0,0,0),[(1.119,.009),(1.086,.297),(.886,.614),(.629,1.145),(.422,1.549),(.262,1.764)],indigo,q,32)
    cyl('Band',(0,0,.216),1.131,.211,viola,q,n=44)
    for z in (.113,.327):cyl('Braided rim',(0,0,z),1.131,.035,bright,q,n=44)
    star('Primus',(0,-1.147,.322),.307,gold,q,8,.433)
    cyl('Sapphire',(0,-1.203,.322),.106,.113,aqua,q,(90,0,0))
    tip=root('Hat | soft tip',(.052,.019,1.438),q,(6,25,0))
    lathe('Point',(0,0,0),[(.409,-.023),(.277,.391),(.168,.624),(.079,.971)],indigo,tip,24)
    orb('Star pearl',(0,0,.998),.139,bright,tip)
    for i in range(14):
        h=.484+(i*37%13)*.077;a0=R((i*61+21)%149-72)
        T=1.17-h*.464
        star('Zodiac',(T*sin(a0),-T*cos(a0),h),.087 if i%3 else .153,edge,q,4,.337,.031,(26,0,math.degrees(a0)))
    wedge('Full robe',(0,.118,-.367),(2.016,1.467,1.431,.916,1.501),indigo,c,.058)
    for j in (-1,1):
        box('Lapel',(j*.305,-.554,.917),(.161,.107,1.066),edge,.029,c,(0,j*36,0))
        box('Ribbon',(j*.305,-.549,.713),(.269,.081,.649),indigo,.025,c,(0,j*18,0))
    star('Moon disc',(0,-.667,.849),.292,bright,c,8,.461)
    cyl('Moon core',(0,-.727,.849),.145,.134,aqua,c,(90,0,0))
    for j in range(5):star('Fireflies',((j-2)*.311,-.617,-.837+.093*(j%2)),.112,edge,c,4,.432)
    for j in range(3):
        orb('Cowl',((j-1)*.268,-.401,1.483),.268,indigo,c)
    return a
def fate_cube(loc=(0,0,0),s=1,enchanted=False,parent=None):
    q=root('Fate | six faces',loc,parent);q.scale=(s,)*3
    co=bluegold if enchanted else pearl
    box('Die',(0,0,0),(.939,.939,.939),co,.124,q,seg=6)
    dots=[[],[(0,0)],[(-1,-1),(1,1)],[(-1,-1),(0,0),(1,1)],[(-1,-1),(1,1),(-1,1),(1,-1)],[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],[(-1,-1),(1,1),(-1,1),(1,-1),(-1,0),(1,0)]]
    for i,(axis,b) in enumerate([((0,0,0),1),((0,0,90),2),((90,0,0),3),((-90,0,0),4),((0,0,-90),5),((0,0,180),6)]):
        f=root('Pips | '+str(b),(0,0,0),q,axis)
        for x,z in dots[b]:
            if b==1:star('Single sun',(0,-.474,0),.314,bright if enchanted else gold,f,8,.467,.032)
            cyl('Pip',(.226*x,-.475,.226*z),.127 if b==1 else .075,.03,(ice if enchanted else gem) if b==1 else (aqua if enchanted else bluegold),f,(90,0,0),16,.008)
    return q
def luminary(name,loc,col,power,r=.821):
    data=bpy.data.lights.new(name,'POINT');data.energy=power;data.color=srgb(col)[:3];data.shadow_soft_size=r
    return obj(name,data,loc)
def astro(loc=(-5.437,-.679,2.13),s=.811):
    a=root('Armillary',loc);a.scale=(s,)*3
    lathe('Meridian | base',(0,0,0),[(.658,0),(.663,.147),(.338,.264),(.173,.481),(.244,.614),(.095,.746)],plated,a,24)
    q=root('Orrery',(0,0,1.419),a)
    for i in range(4):
        rr=loop(q,(0,0,0),1.06-i*.133,.048,brass if i%2 else edge,(30*i,0,47*i))
        n=orb('Orb',(.0,0,1.06-i*.133),.134,luminous[i],rr)
        for j in range(13):
            t=j/12
            at(rr,sc.frame_start+duration*t,rot=(30*i+188*t,(-1 if i%2 else 1)*(132+199*t),47*i+213*t))
    orb('Helios',(0,0,0),.336,citrine,q)
    return a


def guild_lane(abandoned=False,platform=False,panic=False):
    g=random.Random(981)
    if not platform:
        group('31 | At the sign of the phoenix')
        g=random.Random(981)
        tilefloor(None,(0,.184,0),19,12,1.037,cobble,.051)
        b=Batch('Setts | extension')
        b.b((0,29,-1.367),(85,86,2.118),ashlar)
        for j in range(-4,48):
            y=6.956+j*1.227
            for i in range(-10,11):
                x=i*2.493+1.13*(j%2)
                if y<6.61 and abs(x)<11:continue
                b.b((x,y,-.238),(2.454,1.207,.459),g.choice(cobble))
        b.finish()
        for s in (-1,1):
            for j in range(6):
                x=s*(11.94+.421*sin(3.0*j))+1.817;y=5.611+j*11.891
                a=facade((j+5)*29+s*10+32,(x,y,-.09),-s*(17 if j==0 else 85)+3.766*cos(j*5),4+(j%4),7.837 if not j else 5.82,10.38,int(j<3),store=1)
                a.scale=(2.173,)*3
            for j in range(3):
                lightpost(None,(s*5.611+2.139,10.823+j*15.839,0),1.491)
                if j%2==0:
                    tree(None,(s*6.84+1.818,14.71+j*12.533,0),2.194,j%2)
    b=Batch('Apothecary | shelves and silk awning')
    for x in (-8.049,-.197):
        b.stud((x,2.604,0),.138,6.882,timber,12)
        for z in (.221,2.138,4.922,6.441):b.stud((x,2.604,z),.178,.139,brass,10)
        b.beam((x,2.633,6.374),(x,5.821,7.682),.188,timber)
    # Worn scalloped striped canvas over the booth.
    for j in range(15):
        x=-8.44+.609*j
        m=teal if j%2 else linen
        b.b((x,4.211,7.046),(.646,4.227,.114),m,(21,0,0))
        b.b((x,2.262,6.164),(.614,.144,.676),m)
        b.poly([(x-.305,6.074),(x-.267,5.804),(x-.13,5.727),(x+.13,5.727),(x+.267,5.804),(x+.305,6.074)],2.234,.161,m)
        b.b((x,2.111,5.999),(.609,.046,.069),brass)
    for j in range(5):
        x=-6.927+j*1.016
        b.b((x,3.926,2.631),(.996,.369,5.191),g.choice(planks))
    for j in range(4):
        z=1.284+1.012*j
        b.b((-5.066,3.457,z),(5.465,1.027,.132),timber)
        b.b((-5.066,2.94,z+.022),(5.553,.133,.161),brass)
        for k in range(10):
            x=-7.496+k*.53;col=g.choice(luminous)
            h=g.uniform(.34,.615);r=g.uniform(.111,.23)
            b.stud((x,3.372,z+.073),r,h,col,10)
            b.stud((x,3.372,z+.071+h),r*.49,.212,brass,8)
            b.stud((x,3.372,z+.164),r*1.035,.124,ivory,10)
    for j in (-1,1):
        for k in range(4):
            barrel(b,(j*(6.797+g.uniform(.75,1.26)),k*2.1-.662,.014),g.uniform(1.42,1.94))
    for i in range(5):
        x=7.292+g.uniform(-1.33,1.751);y=4.489+g.uniform(-2.73,3.481)
        crates(b,(x,y,.019),g.uniform(1.36,2.116))
        for j in range(3):bunch(b,x+g.uniform(-.887,.877),y,1.5+j*.115,3.393)
    b.finish()
    if not platform:
        for j in range(3):
            y=7.84+j*10.53
            festoon(None,(-8.1,y,10.67+j*2.014),(11.6,y+3.762,8.616+j*2.254),19,2.185,True)
        guild_sign(5.61,7.266,7.552,1,2,2.893,4.18)
        guild_sign(-1.863,19.184,9.089,-1,1,3.31,5.474)
        # Church at the vanishing point
        for j in range(-3,4):
            x=15.451*j-2.17
            fac=facade(618+j,(x,60.24+g.uniform(-2,4),-.125),3+j,5+j%3,7.111,8.552,0,store=False)
            fac.scale=(2.269,)*3
        distant_palace((0,139,16),.542)
        group('32 | Passing trade')
        for i,(name,x,y,ang) in enumerate([('lady',4.91,7.749,-41),('builder',-1.356,9.796,15),('boy',1.493,13.988,179),('florist',6.439,15.417,-31),('weaver',3.237,19.485,-56),('sailor',.611,25.443,19),('mother',5.068,28.081,12),('girl',2.39,28.248,18),('watch',.817,40.314,71),('baker',4.624,33.271,-13),('runner',2.613,38.917,-35)]):
            if abandoned:break
            s=Actor(name,(x,y,0),ang,.94)
            if panic:
                from acting import walking,heading
                s.face('gasp');s.angle=173 if i%2 else 192
                walking(s,sc.frame_start-i*3,sc.frame_end+2,(x+2.451*cos(i*1.64),y+16.662,.016),look=(3,-1,26 if i%2 else -21),reach=1.085,blinks=[sc.frame_start+13+i*3,sc.frame_start+78+i*5])
            elif i in (0,1,3,6,7,9):
                s.wave(sc.frame_start,sc.frame_end,i*1.33,.676,1 if i%2 else -1)
            else:s.walk(sc.frame_start,sc.frame_end,(x+sin(R(ang))*duration*.051,y-cos(R(ang))*duration*.051,.0),26+i%3)
    group('33 | The brass retort')
    q=root('Table | black oak',(-3.141,-.505,0))
    for i in range(5):
        box('Board',(0,(i-2)*.414,1.841),(6.659,.406,.216),planks[i],.038,q)
    for s in (-1,1):
        for t in (-1,1):
            box('Leg',(s*2.841,t*.678,.863),(.269,.247,1.743),timber,.036,q)
            cyl('Shoes',(s*2.841,t*.678,.241),.234,.208,brass,q,n=12)
    box('Panel',(0,-.833,1.242),(6.377,.293,.979),timber,.035,q)
    for i in range(4):
        x=(i-1.5)*1.538
        box('Drawer',(x,-1.021,1.252),(1.491,.147,.786),planks[2],.041,q)
        box('Frame',(x,-1.111,1.253),(1.293,.113,.584),strut,.036,q)
        box('Face',(x,-1.161,1.253),(1.214,.087,.519),planks[0],.04,q)
        orb('Knob',(x,-1.259,1.253),.101,edge,q)
    for i,(x,y,s) in enumerate([(-2.923,-.726,.981),(-2.317,-.679,1.12),(-1.532,.226,1.351),(-1.641,-.695,.699),(-1.152,-.694,.838),(-.526,-.715,.911),(2.712,.582,1.233),(2.996,-.373,.821)]):
        phial(q,(x,y,1.954),luminous[(i*2+2)%5],s,True,i%3)
    for i in range(3):
        p=root('Chemist’s journal',(-1.097+i*.086,.445,2.107+i*.298),q,(0,0,11-13*i))
        box('Book',(0,0,0),(1.174,.763,.218),linen,.041,p)
        for s in (-1,1):box('Binding',(0,0,.119*s),(1.241,.813,.065),[silk,silkblue,leaf][i],.026,p)
        box('Spine',(0,-.381,0),(1.242,.145,.252),[silk,silkblue,leaf][i],.053,p)
        for s in (-1,1):box('Spine | gold',(s*.469,-.459,0),(.056,.019,.217),edge,.006,p)
    if not abandoned:astro((-5.521,-.091,1.95),.906)
    else:
        a=astro((-5.2,-3.529,.975),.785)
        a.rotation_euler=(0,-1.638,.26)
        for ob in list(a.children_recursive):
            if ob.animation_data:ob.animation_data_clear()
        for mat0 in luminous+[amber,glow]:
            mat0.node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=.024
    # Bowl, tripod, three brass feet
    pot=root('Crucible | mercury stars',(-1.643,-.679,1.958))
    for i in range(3):
        t=i*TAU/3;line('Tripod',(.484*cos(t),.484*sin(t),0),(.374*cos(t),.374*sin(t),.391),.071,plated,pot)
    lathe('Bowl',(0,0,0),[(.266,.087),(.528,.149),(.711,.382),(.731,.617),(.637,.781),(.569,.849),(.623,.906),(.64,.955),(.553,.983)],darksteel,pot,n=32)
    for z,r in [(.211,.603),(.638,.727),(.929,.673)]:cyl('Bands',(0,0,z),r,.056,edge,pot)
    for s in (-1,1):loop(pot,(s*.779,0,.527),.184,.048,brass)
    cyl('Brew',(0,0,.96 if abandoned else .992),.563,.052,lead if abandoned else aqua,pot)
    return pot
def stardust(q0=(-1.643,-.679,3.009),q1=(.455,-.751,4.019),f0=464,f1=504,small=False):
    rng=random.Random(4417)
    start=V(q0);end=V(q1)
    for i in range(60 if not small else 33):
        phase=rng.random()*TAU
        t0=f0+rng.uniform(-17,(f1-f0)*.714)
        d=rng.uniform(24,41)
        m=ice if i%3 else spark
        o=star('Alchemy',(0,0,0),rng.uniform(.032,.104),m,None,4,.324,.019) if i%3 else orb('Star',(0,0,0),rng.uniform(.017,.062),m,n=8)
        o.visible_diffuse=False;o.visible_shadow=False
        for j in range(10):
            u=j/9;t=t0+u*d
            e=ease(t,f0+14,f1)
            mid=start.lerp(end,e)
            θ=TAU*u*1.048+phase
            rr=.461*(1.-.514*u)+.536*sin(pi*u)*e
            pt=mid+V((rr*sin(θ)+.348*u,rr*cos(θ),u*(1.117+.483*sin(phase))+sin(u*pi)*.388-e*.897))
            at(o,t,pt,(0,191*u,0),min(1,5.91*u,5.013*(1-u)))
def lane_actors(longer,episode=None):
    start=sc.frame_start if episode is None else episode;end=sc.frame_end
    duration=end-start+1
    group('36 | The distiller, the conjurer and the knight')
    a=apothecary((-3.132,.672,0),8)
    c=conjurer((1.598,.635,0),-28)
    k=knight(Actor('guard',(6.311,-.436,0),-44,1.036),1)
    bottle=phial(None,(0,0,0),aqua,1.072,False,1)
    drops=[orb('Elixir | droplet',(0,0,0),.066,ice,n=14) for k0 in range(5)]
    stream=cyl('Dropping aqua',(0,0,0),.033,1.0,aqua,n=10,b=.007)
    prev=None;prevWater=None
    for j in range(0,duration+4,3):
        f=start+j
        u=j/(duration-1)
        # Lift a vial, tip, then draw back as the orb takes form.
        pour=path(u,(0,.18),(.17,.741),(.3,1),(.423,1),(.61,.221),(.76,.04),(1,.08)) if longer else .481+.517*ease(u,.064,.64)-.18*ease(u,.762,1)
        turn=ease(u,.438,.778)
        a.pose(f,head=(15-23*turn+3*sin(3.121*u),4-12*pour,11+17*turn),torso=(1.4-2.15*pour,-4,2*turn),l=(-51+34*turn,9,-2),r=(-112-44*pour,-8+9*pour,3),el=(-9,-28+21*pour),brow=2+14*turn)
        hand=worldpt(a.hands[1])
        tilt=R(9+106*ease(pour,.47,1.))
        axis=V((.581*sin(tilt),-.814*sin(tilt),cos(tilt))).normalized()
        rot=V((0,0,1)).rotation_difference(axis)
        prev=rot.to_euler('XYZ',prev) if prev is not None else rot.to_euler()
        at(bottle,f,hand-axis*.225,tuple(map(math.degrees,prev)))
        lip=hand+axis*.408
        fall=V((-1.652,-.608,2.997))-lip
        w=ease(pour,.838,.974)
        if j%24==0:print('@@ wrist',f,tuple(round(v,3) for v in hand),'lip',tuple(round(v,3) for v in lip),w,flush=True)
        q=fall.to_track_quat('Z','Y')
        prevWater=q.to_euler('XYZ',prevWater) if prevWater is not None else q.to_euler()
        at(stream,f,lip+fall*.504,tuple(map(math.degrees,prevWater)),(w,w,fall.length*w))
        for n,d0 in enumerate(drops):
            r=(n*.207+.073*j)%1.
            at(d0,f,lip+fall*r+V((.028*sin(n+f),-.023,r*(1-r)*.09)),size=(.68*w,.62*w,.942*w))
        catch=path(u,(0,.1),(.24,.32),(.429,.869),(.672,1),(.88,.714),(1,.887)) if longer else .12+.709*ease(u,.1,.78)
        c.pose(f,head=(2-11*catch,-7+7*turn,-7+19*turn),torso=(4-8*catch,4,-4),l=(-27-68*catch,11+4*catch,-8),r=(-13-73*catch,-18+14*catch,-1),el=(-26*catch-6,-9-39*catch),brow=-4+16*turn)
        walk=min(1,u/.403) if longer else min(1,u/.716)
        theta=walk*TAU*(2.0 if longer else 1)
        w=sin(theta)
        aside=ease(u,.437,.643) if longer else 0
        P=(mix(5.87,4.461,walk)+.702*aside,mix(.388,-.635,walk)+.937*aside,.088*abs(w)+.086*sin(pi*aside))
        k.pose(f,pos=P,yaw=-55+38*ease(walk,.6,1)-8*aside,head=(5-18*turn+23*sin(pi*aside),3*w,-11-28*ease(walk,.26,.971)),torso=(2*w,-3*w,-4*w),l=(-9+23*w-15*turn,11,0),r=(-19-21*w-24*turn,-15,0),legs=(25*w-23*sin(aside*pi),-25*w+24*sin(aside*pi)),brow=-15+24*turn)
        at(k.visor,f,rot=(6*ease(walk,.56,1),0,0))
    a.blink(start+11);c.blink(start+22)
    a.face('gasp',start+int(.523*duration));c.face('smile',start+int(.583*duration))
    f0=start+int(duration*.223);f1=start+int(duration*.792)
    stardust(f0=f0,f1=f1,small=not longer)
    o=fate_cube(enchanted=True)
    if not longer:
        for mem in o.children_recursive:mem.hide_render=True
    lamp=luminary('Pool of starlight',(-1.65,-.687,3.271),'1FE5F4',24,.626)
    for j in range(0,duration+4,2):
        t=j/(duration-1);f=start+j
        U=ease(t,.333,.793) if longer else .601*ease(t,.26,.99)
        P=(-1.634+2.232*U,-.721-.26*U,3.054+.993*U+sin(U*pi)*.637+.134*sin(j*.187))
        size=path(t,(0,0.0001),(.276,.001),(.427,.21),(.64,.616),(.741,.823),(.814,.761),(1,.927)) if longer else mix(.001,.463,U)
        at(o,f,P,(19-27*U,216*(1-U)+7*sin(j*.173),-234*(1-U)+17),size)
        at(lamp,f,(P[0]+.06,P[1]-.331,P[2]+.201))
        key(lamp.data,'energy',(26+11*sin(j*.255)+51*U)*(1 if longer else .161),f)
    return a,c,k
def guild(longer=True):
    vista('day',13.24,144,.781,(-.567,-.334,.962),6.113,5.26)
    sunsetkey(642)
    guild_lane();lane_actors(longer)
    if longer:little_witness()
    dust(72,6.47,7.15,6.225,.017,(0,3.719,.222))
    distant_clip()


def little_witness():
    from acting import perform,walking
    group('37 | Room for the girl')
    # The child at the bridge wants a closer look. The knight steps back.
    a=Actor('child',(3.542,2.317,0),-11)
    a.face('smile')
    walking(a,F(80),F(85),(3.104,-1.603,0),reach=.796,look=(-9,-3,-27),turn=-64,face_at_end=(-18,-4,-9))
    b=F(85)
    p=(3.104,-1.603,0)
    perform(a,[(b,dict(yaw=-64,pos=p,head=(-18,-4,-9),torso=(0,1,-2),l=(-13,8,0),r=(-18,-8,0))),
               (b+6,dict(head=(-21,3,-11),torso=(7,-3,-4),pos=(3.086,-1.614,-.013),r=(-31,-12,3),brow=5)),
               (b+13,dict(head=(-17,-4,1),torso=(-5,-4,4),pos=(3.023,-1.695,.146),l=(-43,12,0),r=(-89,-9,3),brow=14,tilt=6)),
               (b+19,dict(head=(-21,-7,5),pos=(3.073,-1.624,.097),tilt=5)),
               (b+26,dict(head=(-23,-3,4),torso=(-5,0,4),pos=p,l=(-21,8,0),r=(-70,-13,-2),brow=8,tilt=1)),
               (F(92),dict(head=(-19,6,11),pos=p,torso=(1,1,0),r=(-36,-14,-7),tilt=0))],[(b+10,'gasp'),(b+25,'smile')],[b+2])
    # Second child leaning around the side of the stall, a beat ahead of the group.
    t=Actor('boy',(-.524,1.344,0),-23,.965)
    t.face('gasp')
    perform(t,[(F(80),dict(head=(6,-3,-14),pos=(-.524,1.344,0),torso=(4,-7,-4),r=(-41,-11,-7),l=(-26,11,0))),
               (F(81),dict(head=(1,-6,-21),torso=(3,-1,0),pos=(-.56,1.294,.012))),
               (F(82),dict(head=(-8,-4,-9),pos=(-.574,1.289,.108),tilt=5,torso=(3,-5,7),l=(-97,7,0))),
               (F(83),dict(head=(-16,2,1),pos=(-.56,1.293,.087),tilt=4)),
               (F(84),dict(head=(-13,4,11),pos=(-.504,1.348,0),tilt=0,l=(-62,19,-1))),
               (F(86),dict(head=(-24,3,38),r=(-75,-12,-7))),
               (F(92),dict(head=(-23,3,57),r=(-21,-14,0)))],[(F(83),'smile')],[F(84)+5])

