"""The polished blue glass of the apothecary star fills the lens. The last bright
four frames act as the mattes for the gaze transfer into the next camera's pre-roll."""
import numpy as np,cv2
def silk(t):t=min(1,max(0,t));return t*t*(3-2*t)
def bloom(a,post,i):
    # i is the global source-frame offset, t=0 marks the first frame of the girl's shot.
    if i< -6 or i>6:return a
    h,w=a.shape[:2];portrait=w<h
    x=.498 if portrait else { -6:.444,-5:.431,-4:.42,-3:.402,-2:.372,-1:.321 }.get(i,.321)
    y=.531+.017*(i+4)
    u=(np.arange(w,dtype='f')[None,:]-x*w)/w
    v=(np.arange(h,dtype='f')[:,None]-y*h)/h
    fall=np.sqrt((u*1.22)**2+v**2)
    l=silk((i+6)/6)*(1-silk(i/6))
    # The white paint and brass lift for one beat, without a white-out.
    if i<0 and i>=-4 and post is not None:
        k=silk((i+5)/5)
        radius=-.08+(1.13+.08)*k**1.46
        q=np.clip(.50+(radius-fall)*3.28,0,1)
        q=q*q*(3-2*q)
        halo=np.exp(-((fall-radius)*8)**2)*.165
        k=q[:,:,None]
        rgb=a*(1-k)+post*k
    else:rgb=a;halo=0
    tint=np.float32([238,249,255])
    alpha=(l*.207*np.exp(-fall*1.476)+halo)[:,:,None]
    return (rgb*(1-alpha)+alpha*tint).clip(0.,255.).astype('uint8')
if __name__=='__main__':
    from atelier_edit import color,port,writepng,W
    for i in range(-7,8):
        a=color(641+i if i<0 else 2595+i)
        b=color(2595+i) if -4<=i<0 else None
        for v in (0,1):
            orig=port(a,.5 if i<0 else .592) if v else a
            prop=port(b,.592) if b is not None and v else b
            out=bloom(orig,prop,i)
            size=(204,360) if v else (384,216)
            s=np.concatenate([cv2.resize(p,size,interpolation=cv2.INTER_AREA) for p in (orig,out)],axis=0 if not v else 1)
            writepng(W/'seam'/(('v' if v else 'h')+f'{i+7:02d}.png'),s)
