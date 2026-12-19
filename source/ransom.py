"""The second audience. The crown never leaves the wreckage, only the inscribed brick does."""
from weight import *
FRET=(.092,-2.126,.03)
PIN=(0,-.749,.386)
BENT=dict(pos=FRET,yaw=12.7,torso=(27.447,6.81,-3.6),head=(12.8,-4.66,25),r=(-61.42,-2.116,0),l=(-7.03,19.629,0),legs=(1,-5.3),el=(-11,-24),brow=9)
def badge(a):
    return jewel(a.torso,PIN,.956)
def relic():
    court_at_midnight(True)
    group('23 | A single missing pearl')
    cap,seal,parts=crown(None,REST)
    cap.rotation_euler=tuple(map(R,CROWNROT))
    p=next(o for o in parts[2].children if o.name.startswith('Pearl'))
    p.hide_render=True;p.hide_viewport=True
    orb('Wayward pearl',(5.472,-4.367,.152),.114,bright)
    light('The ruins • facing the windows',(-2.16,-5.681,5.271),(0,1.43,2.73),306,'FFE4AF',4.231)
    light('The moon comes through',(-3.723,3.418,8.24),(-1.314,.211,3.079),539,'76D9FF',3.721)
    light('The tolling camera',(2.771,-4.279,9.477),(1.196,-1.64,4.761),243,'BFDFFF',3.711)
    light('The weight of a promise',(4.917,-.681,4.411),(2,-2.067,.813),169,'FFA059',2.191)
    group('43 | Cold dust')
    g=random.Random(29333)
    for i in range(58):
        x=g.uniform(-6.4,6.1);z=g.uniform(.461,6.719);y=g.uniform(-.23,8.616)
        r=g.uniform(.008,.034)
        p=box('One mote',(x,y,z),(r,r*1.44,r*.83),g.choice([brass,pearl,bright,edge,amber]),.002,seg=2)
        for j in range(6):
            t=(sc.frame_start-3678)+j*35
            at(p,sc.frame_start+j*35,(x+.084*sin(t*.021+i)+.00351*t,y+.411*cos(t*.026+i),z-t*.00961),(i*17+t*1.46,i*161+t*.913,t*.93))
    return cap,seal
def point_at(ob,f,at0=(0,0,0)):
    sc.frame_set(f)
    return tuple(ob.matrix_world@V(at0))
def oldlight(cx,base=1):
    k=light('Gold in his eyes',(1.56,-4.771,2.384),cx,34*base,'FFAF52',2.012)
    return k
def world_pose(o):
    w=o.matrix_world
    return (w.translation.copy(),tuple(map(math.degrees,w.to_euler())),tuple(w.to_scale()))
def pin_pose(a):
    t=a.torso.matrix_world.copy()
    return t@V(PIN),tuple(map(math.degrees,t.to_euler()))
def impulse(p,first,last,color=azurefire,seed=2):
    g=random.Random(seed)
    for i in range(19):
        a=g.uniform(0,TAU);b=g.uniform(.311,.963)
        f0=first+g.randrange(8);d=g.uniform(.51,1)*(last-first)
        r=g.uniform(.008,.037);o=box('A glint',p,(r,.79*r,r*1.116),color,r*.23,seg=2)
        for n in range(7):
            u=n/6;v=sin(u*.5*pi)
            at(o,f0+u*d,V(p)+V((v*b*cos(a),-v*b*.232,v*b*sin(a)+.229*u)),(u*120,i*85*u,u*95),min(u*7,(1-u)*2.7,1))

