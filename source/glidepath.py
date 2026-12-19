"""A single lens path shared by harbour and court coordinates, plus a 32 frame handle for change of detail."""
import math
from mathutils import Vector as V
from math import sin,cos,radians as R,degrees,atan2,log,exp,pi
N=42
END=149+N
HANDLE=32
ORIGIN=V((0.,132.85,37.78))
SCALE=.396
def glide(t):
    # Ends at the first frame of calltime.audience_cam. Velocity is constrained in log distance.
    q=(t-149)/N
    def cubic(start,end,v0,v1):
        return start+(end-start)*q*q*(3-2*q)+N*(q*(1-q)*(1-q)*v0+q*q*(q-1)*v1)
    p0=(V((-.628,-182.971,49.33))-ORIGIN)/SCALE;p1=V((4.24,-103.821,14.171))
    xd=cubic(p0.x,p1.x,1.01,-.09)
    distance=exp(cubic(log(-p0.y+3.34),log(-p1.y+3.34),-3.116/317,-1.296/107.16))
    yd=3.34-distance
    zd=cubic(p0.z,p1.z,-.839,-.072)+5.736*sin(pi*q)**2
    mm=cubic(46.338,35.617,.552,-.186)
    z0=V((.206,-16.722,3.418))-p1
    d0=degrees(atan2(z0.x,z0.y));e0=degrees(atan2(z0.z,math.hypot(z0.x,z0.y)))
    hu=q*q*(3-2*q)
    # Horizontal and vertical angles are independent, as the camera brakes at the stair.
    az=R(cubic(.26,d0,-.082,-.008)-.622*sin(pi*q)**2)
    el=R(cubic(.623,e0,.141,-.228))
    r=cubic(-.246,-.258,-.011,-.014)-.541*sin(2*pi*q)*sin(pi*q)**2
    eye=V((xd,yd,zd));ray=V((sin(az)*cos(el),cos(az)*cos(el),sin(el)))
    target=eye+100*ray
    focus=max(3,distance*(.906-.124*hu))
    return eye,target,mm,r,focus,cubic(6.731,4.56,0,-.018)
def harbor(t):
    p,q,f,r,d,a=glide(t)
    return (5570+t,ORIGIN+SCALE*p,ORIGIN+SCALE*q,f,r,d*SCALE,a)
def stage(i):return (i,*glide(END-HANDLE+i))

