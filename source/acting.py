"""Performance utilities for the Vesper brick casts: offset actions, eyelines, contact poses."""
from drama import *
from math import asin,ceil
def delta(a,b):return (b-a+180)%360-180
def heading(a,b):return math.degrees(atan2(b[0]-a[0],a[1]-b[1]))
def interp(t,table):
    # Local, shape-preserving cubic interpolation between acting beats. Includes a settle at either end.
    if len(table)<2 or t<=table[0][0]:return table[0][1]
    if t>=table[-1][0]:return table[-1][1]
    for i,((a,x),(b,y)) in enumerate(zip(table,table[1:])):
        if t>b:continue
        l,va=table[max(0,i-1)];h,vb=table[min(i+2,len(table)-1)]
        u=(t-a)/(b-a);u2=u*u;u3=u*u*u
        def curve(prev,z0,z1,nxt):
            if isinstance(z0,(tuple,list,V)):return tuple(curve(*r) for r in zip(prev,z0,z1,nxt))
            d=(z1-z0)/(b-a)
            def k(s):return 2*d*s/(s+d) if d*s>0 else 0.
            ra=k((z0-prev)/(a-l)) if l<a else 0.
            rb=k((nxt-z1)/(h-b)) if b<h else 0.
            return (1-3*u2+2*u3)*z0+(3*u2-2*u3)*z1+(u3-2*u2+u)*(b-a)*ra+(u3-u2)*(b-a)*rb
        return curve(va,x,y,vb)
def perform(a,beats,expressions=(),blinks=(),breath=.67,phase=0,start=None,end=None,stride=3):
    # Only specified channels need keyframes. Each channel follows its own sequence.
    start=beats[0][0] if start is None else start
    end=beats[-1][0] if end is None else end
    c={}
    for f,params in beats:
        for k,v in params.items():c.setdefault(k,[]).append((f,v))
    times=sorted(set(list(range(start,end+1,stride))+[start,end]+[t[0] for t in beats]))
    for f in times:
        opts={k:interp(f,seq) for k,seq in c.items()}
        if breath:
            u=(f-start)*.089+phase
            b=breath
            T=opts.get('torso',(0,0,0));H=opts.get('head',(0,0,0));L=opts.get('l',(-6,7,0));R0=opts.get('r',(-6,-7,0))
            opts['torso']=(T[0]+b*.617*cos(u),T[1]+b*.51*sin(u*.671),T[2]+b*.495*cos(u*.629))
            opts['head']=(H[0]-.431*b*cos(u-.351)+.241*b*sin(u*2.108),H[1]+.682*b*sin(u*.617),H[2]-.617*b*cos(.8*u))
            opts['l']=(L[0]-.845*b*cos(u-.32),L[1]+b*sin(u*.54),L[2])
            opts['r']=(R0[0]-.841*b*cos(u-.72),R0[1]+b*cos(u*.56),R0[2])
        a.pose(f,**opts)
    for f,mood in expressions:a.face(mood,f)
    for f in blinks:a.blink(f)
    return a
def listen(a,first,last,look1,look2,pivot,phase=0,arm=-13,surprise=False):
    # See, anticipate, turn, settle. The shoulders only start after the first glance.
    p=pivot
    perform(a,[(first,dict(head=look1,torso=(0,1,0),brow=2,r=(arm,-8,0))),
               (p-4,dict(head=look1,torso=(.41,0,0),brow=3)),
               (p,dict(head=(look1[0]+1,look1[1]-2,look1[2]-2),brow=7)),
               (p+7,dict(head=(look2[0]-.784,look2[1],look2[2]+2),torso=(-1,1,look2[2]*.074),brow=16)),
               (p+13,dict(head=look2,torso=(-3,2,look2[2]*.263),brow=12,r=(arm-16,-14,0))),
               (last,dict(head=look2,torso=(-2,0,look2[2]*.214),r=(arm-7,-11,0),brow=7))],
            [(p+6,'gasp')] if surprise else [],[p-6],phase=phase)
    return a
def walking(a,start,end,to,pace=1.0,reach=.913,look=(1,0,0),carry=None,turn=None,blinks=(),face_at_end=None,curve=True):
    # A rigid toy boot rolls from heel to toe. The pivot of the weight-bearing leg follows the planted foot.
    s=a.scale;P=V(a.pos);Q=V(to)
    v=Q-P;D=math.hypot(v[0],v[1])
    if D<.02:raise ValueError('Use perform() for a static pose')
    N=max(2,round(D/(s*reach)));step=D/N/s
    A=heading(P,Q)
    sign=1 if cos(R(A-a.angle))>=0 else -1
    yaw=a.angle+delta(a.angle,A+(180 if sign==-1 else 0))
    tmax=end-start
    def distance(t):
        u=sat((t-start)/tmax)
        if not curve:return u*N
        ramp=min(.22,1.18/N)
        if u<ramp:return N*.5*u*u/(ramp*(1-ramp))
        if u>1-ramp:return N-N*.5*(1-u)**2/(ramp*(1-ramp))
        return N*(u-.5*ramp)/(1-ramp)
    for f in sorted(set(list(range(start,end,2))+[end])):
        n=distance(f)
        i=min(N-1,int(n));sw=n-i
        amp=min(1,1.73*n,1.73*(N-n))
        st=(sw-.5)*step*sign
        fr=(sw+.5-2*smooth(sw))*step*sign
        ground=math.degrees(asin(max(-.85,min(.85,st/1.059))))*amp
        free=math.degrees(asin(max(-.85,min(.85,fr/1.059))))*amp
        legs0=(ground,free) if i%2==0 else (free,ground)
        lift=amp*.119*sin(sw*pi)**2
        travel=(n/N);pos=tuple(P.lerp(Q,travel))
        wave=sin(pi*(n-.48))*amp
        sway=.058*s*sin(pi*n);axis=V((cos(R(yaw)),sin(R(yaw)),0))
        pos=V(pos)+axis*sway
        pos.z+=s*(.054*amp+.042*cos(2*pi*n)*amp)
        p0=ease(f,start,start+min(12,tmax*.294));p1=ease(f,end-min(11,tmax*.216),end)
        angle=mix(a.angle,yaw,p0)+(delta(yaw,turn)*p1 if turn is not None else 0)
        r=(-11-24*wave,-9-sin(n*pi)*2,1)
        l=(-13+24*wave,9+sin(n*pi)*2,-2)
        if carry is not None:l,r=carry
        H=lerp(look,face_at_end or look,p1)
        a.pose(f,pos=pos,yaw=angle,torso=(2*amp+1.131*cos(pi*2*n),-2.3*sin(pi*n),5.37*wave),head=(H[0]-.92*amp*cos(n*pi*2),H[1]+1.3*sin(pi*n),H[2]-3.929*wave),legs=legs0,l=l,r=r,el=(-11-4*amp,-12-3*amp),swing=9+8*amp+4*wave)
        for j,h in enumerate((-1,1)):
            angle0=R(legs0[j])
            heel=max(0,1.059*cos(angle0)+abs(sin(angle0))*(.621 if angle0>0 else .437)-1.059)
            extra=lift if i%2!=j else 0.
            at(a.legs[h],f,(.392*h,0,1.06+max(0,heel-.06)+extra))
    for f in blinks:a.blink(f)
    return a
def toss(o,start,end,src,dest,height=1.89,rot0=(0,0,0),rot1=(114,174,-51),bounce=.16):
    d=end-start
    for n in range(13):
        u=n/12
        p=V(lerp(src,dest,u));p.z+=4*height*u*(1-u)
        at(o,start+u*d,tuple(p),lerp(rot0,rot1,u))
    if bounce:
        for n in range(1,6):
            u=n/5;v=4*u*(1-u);p=V(dest);p.z+=v*height*bounce
            at(o,end+u*max(d*math.sqrt(bounce),4),p,(rot1[0]-8*v,rot1[1]+7*v,rot1[2]+4*v))
    return o


def driftcam(label,rows,angles=False):
    """Interpolate position, heading, pitch, lens, roll, focus and iris independently.
    A change in focus distance has no influence on camera aim.
    """
    pts=[]
    for f,eye,tgt,mm,roll,foc,iris in rows:
        eye=V(eye)
        if angles:az,el=tgt;az=R(az);el=R(el)
        else:
            ray=V(tgt)-eye;az=atan2(ray.x,ray.y);el=atan2(ray.z,math.hypot(ray.x,ray.y))
        if pts:
            while az-pts[-1][1][1]>pi:az-=TAU
            while az-pts[-1][1][1]<-pi:az+=TAU
        v=V((sin(az)*cos(el),cos(az)*cos(el),sin(el)))
        fd=foc if isinstance(foc,(int,float)) else (V(foc)-eye).dot(v)
        pts.append((f,(tuple(eye),az,el,mm,roll,fd,iris)))
    keys=[]
    for f in range(rows[0][0],rows[-1][0]+1):
        x,a,e,l,r,d,i=interp(f,pts)
        v=V((sin(a)*cos(e),cos(a)*cos(e),sin(e)))
        keys.append((f,x,V(x)+v*100,l,r,d,i))
    return cam(label,keys)
