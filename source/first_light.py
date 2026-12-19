"""Opening camera auditions. Uninterrupted 24 fps plates and a registered clay pass.
A: the medallion releases colour on the first violin, the camera exits the royal court.
B: the child's swallow lifts off. Match the size and rightward momentum of the dragon at the first choral entrance.
"""
from overture import W,LOOK,encode_part,smooth,beam
from uhd_encode import *
from resonance import Stage,S,readwav,write,clock,taper,noise
from math import sin,cos,pi
TAKES={
 'dawn':(339,609,0.,'A-红宝石与王城-原生4K.mp4'),
 'soar':(2630,2842,181.472-46/24,'B-从掌心到风暴-原生4K.mp4')}
def points(t,keys):
    return tuple(float(np.interp(t,[p[0] for p in keys],[p[i] for p in keys])) for i in range(1,len(keys[0])))
def clay_dark(src):
    # Fine-scale recesses and booleans remain visible in pearl. Film toe, cool skylight, slightly warm keys.
    x=np.float32([0,40,88,132,178,212,236,255])
    y=np.float32([[9,17,45,86,151,207,230,247],[5,11,34,72,144,204,231,249],[4,9,28,64,136,202,236,255]])
    lut=np.uint8([np.interp(np.arange(256),x,v) for v in y]).T.copy()
    return cv2.LUT(src,lut.reshape(256,1,3))
def paint(f,camera,img,trial=False):
    if camera=='dawn':
        n=f-338
        if n>34:return img,None
        x,y=points(n,[(1,.498,.672),(5,.494,.646),(9,.493,.637),(12,.494,.651),(15,.492,.673),(18,.490,.706),(22,.485,.730),(26,.482,.748),(34,.476,.777)])
        r=.010+.009*smooth((n-1)/3)+.728*max(0.,(n-4)/30)**1.216
        h=1.22
        tau=.23+.77*smooth((n-1)/6)
    else:
        n=f-2629
        if n>27:return img,None
        x,y=points(n,[(1,.377,.40),(5,.366,.31),(9,.397,.234),(13,.431,.22),(17,.442,.274),(21,.469,.393),(27,.452,.424)])
        r=.025+.758*(max(0.,n-2)/25)**1.45
        h=1.32;tau=.80
    p=W/'clay'/f'p{f:04d}.png'
    raw,sha=rawfile(p)
    clay=clay_dark(raw);del raw
    # Project the advancing light on the geometry. Its edge responds to the highlights in both passes.
    v,u=np.ogrid[0:1:540j,0:1:960j]
    u=np.float32(u-x);v=np.float32((v-y)*.5625)
    d=np.sqrt(u*u+v*v/h**2)
    z=cv2.resize(cv2.cvtColor(clay,cv2.COLOR_BGR2GRAY),(960,540),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    b=cv2.resize(cv2.cvtColor(img,cv2.COLOR_BGR2GRAY),(960,540),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    k=min(1.,r/.135)
    dist=(d-r)-(.013*z+.019*b-.010)*k
    fth=.0053+.055*k
    alpha=np.clip(.5-.5*dist/fth,0.,1.)
    alpha*=alpha*(3-2*alpha)
    shine=(tau*np.exp(-(dist/(fth*1.94))**2)*(.43+.9*b)*(.62+.45*z)).astype(np.float32)
    alpha=cv2.resize(alpha,DIM)
    frame=cv2.blendLinear(img,clay,alpha,1-alpha)
    del clay,alpha
    glow=cv2.resize(np.clip(np.float32([11,29,62])*shine[:,:,None],0,255).astype(np.uint8),DIM)
    frame=cv2.add(frame,glow)
    if n<14:beam(frame,x*3840,y*2160,np.exp(-((n-5.7)/3.05)**2),386,(52,92,130))
    return frame,[p.relative_to(ROOT).as_posix(),sha,round(r,5)]
def frame(take,i):
    a,b,t,title=TAKES[take]
    f=i+a-1
    img,m=load_frame(f,False)
    img,other=paint(f,take,img)
    return img,[m,other]
def excerpt(take):
    a,b,t,title=TAKES[take];length=(b-a+1)/24
    track=Stage(length,127446)
    original=readwav(MUSIC,False)[round(S*t):round(S*t)+round(S*length)].astype(np.float64)
    assert len(original)==round(S*length)
    if take=='dawn':
        track.snap(.154,.091,1.312,.008)
        track.toll(.178,80,.035,2.,.12)
        track.wind(.57,3.5,.009)
        track.bass(1.713,.055,46.25,1.71)
        track.wind(4.263,5.859,.011)
        for k in (8.617,8.936,9.032):track.snap(k,.024,1.5+k%1,-.6)
    else:
        track.wind(.055,length-.055,.011)
        track.toll(.121,82,.038,1.575,-.1)
        track.toll(.344,85,.025,1.396,.12)
        track.bass(46/24,.071,46.25,2.516)
        for p in [1.885,2.846,3.686,4.692,5.481,6.445,7.326]:
            tau=clock(.61);vol=.012*(1-.042*p)
            v=noise(track.rng,tau,61,439,.75)*taper(tau,.154,.386)
            track.put('foley',p-.11,v,vol,.22-.055*p,.32)
    track.room();natural=sum(track.tracks.values())
    mix=original*(.922 if take=='dawn' else .835)+natural
    mix*=taper(clock(length),.011 if t==0 else .163,.536)[:,None]
    mix*=min(1.,.969/np.max(np.abs(mix)))
    out=W/(take+'.wav');write(out,mix)
    return out
def shoot(take):
    a,b,t,title=TAKES[take];n=b-a+1
    snd=excerpt(take)
    encode_part(take,1,n,lambda i:frame(take,i),13)
    join('view_'+take,[(W/(take+'.mp4'),n)],snd,LOOK/title,'The Last Gold Brick | '+take.title()+' • UHD camera study')
if __name__=='__main__':
    for t in sys.argv[1:]:shoot(t)
