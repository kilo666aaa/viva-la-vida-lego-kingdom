"""Vael, rider of the tide. Armour scales are attached to the articulated parts, never billboards."""
from flood import *
from campanile import grand_staircase,region,gantry
from mathutils import Matrix
shellblue=surf('Scutes | petrol enamel','174361','iron',.267,.432)
scarlet0=surf('The scarlet sail','BC3141','canvas',.362,.133)
blackhorn=surf('Burr oak horn','904B27','wood',.268,.372)
eyeember=mat('Eye | molten','FF691C',.051,.137,4.716)
def vael(keys,s=1,phase=0,period=50,hero=True):
    # Steering and roll are smooth, but lift, the wrist, neck and tail have different delays.
    first=keys[0][0];last=keys[-1][0]
    samples=[(k,(p,r)) for k,p,r in keys]
    data=[(f,*interp(f,samples)) for f in sorted(set([a[0] for a in samples]+list(range(first,last+1,2))))]
    q=dragon(data,s,phase,period)
    if not hero:return q
    children=list(q.children_recursive)
    torso=next(o for o in q.children if o.name.startswith('Lift'))
    head=next(o for o in children if o.name.startswith('Dragon | head'))
    group('06 | Vael • trim and articulating sails')
    # Natural seams between chest plates, two rows of filigree, pronounced brow ridges.
    for side in (-1,1):
        e=root('Copper eyelids',(.188,side*.493,.124),head,(0,-16,0))
        prism('Kohl',(.01,side*.008,0),[(-.247,.126),(-.072,-.068),(.116,-.085),(.206,.031),(.076,.112)],.046,ink,e,.009)
        prism('Iris',(.01,side*.035,0),[(-.181,.071),(-.066,-.036),(.086,-.046),(.141,.022),(.063,.076)],.027,eyeember,e,.007)
        cyl('Pupil',(.037,side*.064,.015),.031,.026,black,e,(90,0,0),18,b=.005).scale.y=1.741
        orb('Catchlight',(.061,side*.077,.044),.017,moon,e,n=14)
        line('Ear',(-.11,.364*side,.204),(-.967,.727*side,.716),.067,blackhorn,head,9)
        for j in range(3):
            x=-.226-.11*j
            prism('Flared cheek',(x,side*(.498+j*.012),.046-j*.084),[(.224,.058),(-.463,.286-j*.103),(-.217,.007),(.124,-.093)],.072,shellblue if j!=1 else edge,head,.016,(12*side,-11,-21*side))
        for i in range(5):
            u=i/4;w=.101-.063*u
            line('Horn | chasing',(-.435-.578*u,.305*side,.401+.449*u),(-.548-.578*u,.306*side,.466+.449*u),w,edge if i in (0,1) else blackhorn,head,10)
        for j in range(6):
            x=(j-2.5)*.385;h=1.359-abs(j-2)*.126
            ang=8*cos(j)
            prism('Plate | beveled rim',(x,.489*side*h,.293),[(.174,.084),(.134,-.096),(-.096,-.261),(-.319,-.236),(-.211,.154)],.088,shellblue if j%2 else navy,torso,.015,(side*14,ang,0))
            cyl('Rivet',(x-.053,h*side*.529,.327),.057,.048,bronze,torso,(90,0,0),12,.009)
            if not j%2:
                line('Spur',(x-.168,side*.38,.554),(x-.458,side*.536,.871),.076,blackhorn,torso,8)
    star('The old star',(.219,0,.399),.214,plated,head,4,.452,.043,(90,0,0))
    for o in children:
        if o.name.startswith('Cervical'):
            j=int(o.name[9:11].strip(' .') or '0')
            w=.513-j*.032
            cyl('Neck seal',(0,0,.0),w*1.012,.049,shellblue,o,(0,90,0),12,.011)
            for side in (-1,1):
                stud('Silver buckle',(-.13,w*.972*side,.091),.061,.055,bronze,o,(90,0,0),10)
        if o.name.startswith('Wing finger'):
            side=1 if o.location.y>0 else -1
            for j,(x,y) in enumerate([(-2.129,.065),(-2.506,.836),(-2.788,2.297),(-3.007,3.552),(-2.771,4.609)]):
                if j==4:continue
                for u in (.26,.54,.82):
                    cyl('Wing joint',(x*u,side*y*u,.048),.092,.073,shellblue if u<.6 else bronze,o,n=10,b=.009)
                line('Membrane vein',(-.301,.151*side,.055),(x*.92,y*side*.883,.066),.024,scarlet0,o,8)
            for x,y in [(-2.772,4.612),(-2.989,3.542),(-2.73,2.307)]:
                prism('Brass spur',(x,side*y,0),[(0,.01),(-.419,.026),(.019,.174)],.088,blackhorn,o,.011,(-90*side,0,0))
        if o.name.startswith('Tail | '):
            j=int(o.name.split('| ')[1].split('.')[0])
            if j%2:
                w=.428-j*.025
                cyl('Copper band',(.091,0,0),w*1.043,.046,bronze,o,(0,90,0),12,.007)
    return q
def vael_light(p,size=1):
    # Local rim tracks the moving animal for metallic reflection, like the light from cloudbreaks.
    a=light('Sky rake',(0,0,0),(0,1,0),1619,'7DD5FF',5.947)
    a.parent=p;a.location=(1.237,4.511,5.641)
    a.rotation_euler=(-a.location).to_track_quat('-Z','Y').to_euler()
    a.data.energy=69*p.scale.x**2*size;a.data.size=3.214*p.scale.x
    c=light('The warmth of the city',(0,0,0),(0,1,0),1414,'FF9E4F',4.711)
    c.parent=p;c.location=(3.729,-4.87,-2.143)
    c.rotation_euler=(V((1.557,0,0))-c.location).to_track_quat('-Z','Y').to_euler()
    c.data.energy=33*p.scale.x**2*size
    return a,c
def shrine_night(b,night=True):
    # Sconces along the fillets of the city's river.
    for s in (-1,1):
        for j in range(29):
            x=14.187*s;y=-80.179+4.095*j;z=4.04
            b.stud((x,y,z),.084,2.084,brass,8);b.stud((x,y,z+2.031),.251,.481,amber,8)
            b.rod((x,y,z+2.565),(x,y,z+3.073),.349,plated,8,.027)
def sound(ruin=False,hero=True,clock=True):
    group('32 | Moonlit Vesper')
    region(ruin,True,hero)
    grand_staircase()
    b=Batch('The night watch')
    shrine_night(b)
    b.finish()
    if clock:gantry()
    for s in (-1,1):
        for j in range(6):
            x=s*(14.91+j*22.811);y=-70.627+14.521*sin(j*1.172)
            luminary('Lantern district',(x,y,18.81+7.143*sin(2*j)), 'FF9637',981,6.77)
    light('The crown under cloud',(-24,49.963,89.171),(0,128,51),68426,'FFD687',39.49)
    light('Navigator',(45,-115.77,62.382),(-15,-111,8.277),41439,'73D9FF',37.63)
    light('Backwash',(-55,-127.12,30.321),(-77,-117.41,12.877),14638,'FFB36A',21.463)

