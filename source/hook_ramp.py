"""Exposure times of the accelerated dolly. Functions have no third-party imports so Blender can also sample them."""
FRAME_MAP=[(19,3057),(21,3059),(23,3064),(28,3080),(36,3096),(44,3109),(48,3118),(54,3137),(59,3155),(64,3176)]
def ramp(t,pts=FRAME_MAP):
    if t<=pts[0][0]:return pts[0][1]
    if t>=pts[-1][0]:return pts[-1][1]
    def deriv(i):
        if i==0:return 1.
        if i==len(pts)-1:return 4.
        a,b=pts[i-1];c,d=pts[i];g,h=pts[i+1]
        j=(d-b)/(c-a);k=(h-d)/(g-c)
        return 2*j*k/(j+k) if j*k>0 else 0.
    for j,((a,b),(x,y)) in enumerate(zip(pts,pts[1:])):
        if a<=t<=x:
            u=(t-a)/(x-a)
            return b*(1+2*u)*(1-u)**2+y*(3-2*u)*u*u+(x-a)*(u*(1-u)**2*deriv(j)+u*u*(u-1)*deriv(j+1))
