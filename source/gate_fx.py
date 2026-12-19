"""Real space sparks, orbiting studs, and a spell springing from the actual wand socket."""
from gate_forge import *
from gate_stage import lamp
def wpos(s,o,f):
    s.frame_set(f)
    return o.matrix_world.translation.copy()
def throw(q,f,location,expire,vel,gravity=3.9,spin=1):
    phases=[0,.115,.384,.715,1.]
    for v in phases:
        t=expire*v/24.;z=.5*gravity*t*t;vscale=min(1.,.00001+v*8.73,.00001+3.09*(1-v))
        at(q,f+round(expire*v),location+t*vel-V((0.,0.,z)),(spin*t*338,spin*t*496,spin*t*273),vscale)
def sparkle(name,loc,r,ma,j):
    if j%8==0:return star(name,loc,r*2.211,ma,None,4,.275,r*.44)
    if j%4==0:return stud(name,loc,r*1.03,.94*r,ma,n=10)
    if j%3==1:return box(name,loc,(r*1.57,r*.771,r*1.691),ma,.003,seg=1)
    return orb(name,loc,r,ma,n=7)
def particlestream(s,q,seal,seed=191):
    rng=random.Random(seed)
    group('06 | Invocation • light from the hand')
    a,b=s.frame_start,s.frame_end
    hand={};title={}
    for f in range(63,215):
        s.frame_set(f);hand[f]=q.source.matrix_world.translation.copy();title[f]=seal.matrix_world.translation.copy()
    def arcs(t,f,k):
        z=hand[f]
        w=title[f]
        u=ease(f,72,86)*(1-ease(f,90,106)) if f<124 else ease(f,150,169)*(1-ease(f,182,203))
        # The last part of the trail is behind the mark. Keep its centre open.
        tr=t*.85
        r=.106+.142*sin(pi*tr)*(.76+u*.41)
        phi=TAU*(k*.5+tr*1.32)-f*.214
        curve=(1-tr)*z+tr*w+V((.072*cos(phi),r*cos(phi)+.682*tr,.507*sin(pi*tr)+r*sin(phi)))
        return curve,u
    for p0,p1 in [(70,99),(151,203)]:
        for k in [0,1]:
            last=None
            for j in range(31):
                t=j/31
                q0=root('Sweep | ivory' if not k else 'Sweep | amber')
                col=m('sky' if not k else 'star')
                o=cyl('Ray',(0,0,0),.0125 if k else .0107,1.,col,q0,n=7,b=.002)
                for f in range(p0,p1+1,2):
                    v,wgt=arcs(t,f,k);v2,_=arcs(t+1.051/31,f,k)
                    d=v2-v;delta=max(.0001,d.length)
                    env=ease(f,p0+t*7,p0+t*7+4)*(1-ease(f,p1-13+t*6,p1-5+t*5))
                    thickness=max(.00001,env*(.84+.34*sin(t*12-f*.411)))
                    key(q0,'location',.5*(v+v2),f)
                    eu=d.to_track_quat('Z','Y').to_euler('XYZ',last) if last is not None else d.to_track_quat('Z','Y').to_euler()
                    last=eu.copy();key(q0,'rotation_euler',eu,f)
                    key(q0,'scale',(thickness,thickness,delta if env>.001 else .00001),f)
                key(q0,'scale',(.00001,)*3,p1+1)
    for count,f0,f1,speed in [(39,65,78,1.72),(44,78,95,2.711),(53,151,175,2.2),(78,174,208,2.47)]:
        for j in range(count):
            f=rng.randint(f0,f1)
            if f<76:loc=hand[f]
            elif f<96:loc=title[f]+V((rng.uniform(-.69,.69),.162,rng.uniform(-.611,.611)))
            elif f<175:loc=arcs(rng.random(),f,j%2)[0]
            else:loc=title[f]+V((-.143,.124,rng.uniform(-.45,.45)))
            v=V((rng.uniform(-1.03,1.03),rng.uniform(-.61,.73),rng.uniform(-.516,1.369)))*speed
            if f>174:v.x+=.57
            r=rng.choice([.012,.016,.019,.026,.032])*(1.259 if f>177 else .866)
            ball=sparkle('Spun tile',loc,r,rng.choice([m('sky'),m('star'),m('star'),m('edge')]),j)
            throw(ball,f,loc,rng.randint(11,29),v,3.64,rng.uniform(-1,1))
    # One ring of fragments, first taking flight and then arriving in the door.
    for f0,f1,loc,rad in [(74,100,title[86],1.396),(198,224,V((16.42,.75,5.862)),2.46)]:
        for j in range(38):
            phi=TAU*j/38.;o=box('The first circumference',(0,0,0),(.031,.032,.066 if j%3 else .144),
                m('sky' if j%6 else 'star'),.009,seg=1)
            for dt,k,ss in [(-1,0,.00001),(4,.27,.171),(10,.82,1),(16,1.01,.521),(24,1.21,.00001)]:
                ph=phi+.018*dt;u,v=rad*k*sin(ph),rad*k*cos(ph)
                offset=(u,.197,v) if f0<80 else (-.076,u,v)
                at(o,f0+dt,loc+V(offset),(0,degrees(ph),0 if f0<80 else 90),ss)
def accoutre(s,q):
    group('07 | Becoming the brass knight')
    rng=random.Random(1970)
    # Six small waves follow the same anatomic anchors the plates actually lock onto.
    events=[(336,q.source,.213),(347,q.legs[-1],.41),(352,q.legs[1],.37),(358,q.fore[-1],.37),
        (361,q.fore[1],.37),(364,q.torso,.741),(370,q.arms[-1],.371),(373,q.arms[1],.471),(378,q.head,.723)]
    for idx,(f0,node,r0) in enumerate(events):
        center=wpos(s,node,f0)
        for j in range(21 if idx!=8 else 38):
            f=f0+rng.randint(-3,3)
            a=rng.uniform(0,TAU)
            loc=center+V((r0*cos(a),r0*sin(a),rng.uniform(-r0,r0)))
            if node==q.torso:loc.z+=.818
            col=rng.choice([m('star'),m('sky'),m('drop'),m('sun')])
            o=sparkle('The catch',loc,rng.uniform(.014,.052),col,j)
            v=V((rng.uniform(-1.4,2.4),rng.uniform(-2.7,2.65),rng.uniform(-.2,3.76)))
            throw(o,f,loc,rng.randint(9,21),v,9.,rng.uniform(-1.,1.))
        lamp('One flash on the catch',center+V((.469,-.53,.21)),'5CEFFF',
            [(f0-6,0),(f0-1,38 if idx!=8 else 89),(f0+1,21),(f0+7,0)],.47)
    for j in range(8):
        f0=337+j*8
        center=wpos(s,q.base,f0)
        for k in range(6):
            loc=center+V((rng.uniform(-.57,.21),rng.uniform(-.71,.68),.06))
            o=sparkle('Sparks at the sole',loc,rng.uniform(.017,.046),m('star' if k%2 else 'sun'),k)
            throw(o,f0,loc,9,V((rng.uniform(-2,1),rng.uniform(-1.43,1.54),rng.uniform(1.21,2.44))),9.8)
def conjure(s,key,q,seal):
    if seal:particlestream(s,q,seal)
    if key=='gallop':accoutre(s,q)

