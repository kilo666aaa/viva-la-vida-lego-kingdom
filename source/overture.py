"""The overture. All references are final camera plates, with two time directions meeting at the clock hub."""
from uhd_encode import *
from functools import lru_cache
from math import sin,cos,pi,floor,sqrt
from pathlib import Path
import numpy as np,cv2
W=ROOT/'work'/'premiere'
W.mkdir(exist_ok=True,parents=True)
LOOK=INFO/'试映与对比'
LOOK.mkdir(exist_ok=True,parents=True)
QC.mkdir(exist_ok=True,parents=True)
N_HOOK=96
N_IN=528
N_OUT=720
from hook_ramp import ramp
def smooth(t):
    k=min(1,max(0,t));return k*k*(3-2*k)
def frame_sources(f):
    # 23.976 conversions are deliberately disallowed; all cuts lie on the 24-fps grid.
    if f<=18:return [(182+f,1.)]
    if f<=64:
        c=ramp(f);w=max(.001,(ramp(f+.5)-ramp(f-.5))*.68)
        # Integrate a finite shutter over the time ramp without generating optical-flow frames.
        samples={}
        for shift,weight in [(-.43,.12),(-.215,.20),(0,.36),(.215,.20),(.43,.12)]:
            k=round(c+shift*w);k=min(3176,max(3057,k))
            samples[k]=samples.get(k,0)+weight
        return sorted(samples.items())
    if f<=90:return [(269-f,1.)]
    if f<=96:return [(178-(f-91),1.)]
    if f<=249:return [(f+375,1.)]
    if f<=295:return [(f+2380,1.)]
    if f<=399:return [(f+43,1.)]
    raise ValueError(f)
def beam(img,x,y,brightness,radius,col):
    if brightness<=.002:return img
    y0=max(0,round(y-radius*2));y1=min(2160,round(y+radius*2))
    x0=max(0,round(x-radius*2));x1=min(3840,round(x+radius*2))
    if x0>=x1 or y0>=y1:return img
    v,u=np.ogrid[y0:y1,x0:x1]
    u=np.float32(u-x)/radius;v=np.float32(v-y)/radius
    val=np.float32(brightness*(np.exp(-3.88*(u*u+v*v))*.80+.18*np.exp(-1.74*(u*u+90*v*v))))
    img[y0:y1,x0:x1]=cv2.add(img[y0:y1,x0:x1],np.uint8(np.clip(val[:,:,None]*np.float32(col),0,255)))
    return img
def shot(f):
    seq=frame_sources(f)
    im=None;rows=[];weight=0.
    for r,fac in seq:
        nextim,meta=load_frame(r,False);rows.append([r,round(fac,4),meta[1],meta[3]])
        if im is None:im=nextim
        else:im=cv2.addWeighted(im,weight/(weight+fac),nextim,fac/(weight+fac),0.)
        weight+=fac
    if f<=18:
        u=(f-1)/17
        beam(im,1740+215*u,1344-150*u,.59*np.exp(-((f-7)/2.1)**2),454,(45,82,144))
    if 19<=f<=32:
        # A single cold exposure from the lightning rod, followed by the warm detonation under the dome.
        lift={19:.011,20:.082,21:.413,22:.212,23:.094,24:.053,25:.026,26:.012}.get(f,0)
        if lift:im=cv2.addWeighted(im,1.-lift,np.full_like(im,(255,238,212)),lift,0.)
        beam(im,1937,298,lift*3.,1250,(176,145,108))
        beam(im,1942,344,1.02*np.exp(-((f-27)/3.4)**2),749,(28,66,122))
    if 61<=f<=69:
        a={61:.049,62:.115,63:.192,64:.424,65:.293,66:.148,67:.083,68:.041,69:.013}[f]
        beam(im,1905 if f<=64 else 2109,1076 if f<=64 else 1008,a,1570,(49,116,223))
    return im,rows
def encode_part(tag,a,b,fn,crf=14):
    dest=W/(tag+'.mp4')
    tmp=W/(tag+'.stage.mp4')
    refs=[];log=[];start=time.monotonic();init()
    pipe=openpipe(tmp,crf=crf)
    try:
        with ThreadPoolExecutor(2) as pool:
            for i,(img,src) in zip(range(a,b+1),pool.map(fn,range(a,b+1),buffersize=2)):
                if i%24==0:report('BOOKEND',tag,i,b,round(time.monotonic()-start,2))
                refs.append(thumb(img))
                log.append([i,src])
                send(pipe,img)
    finally:closepipe(pipe)
    meta=movie_ok(tmp,b-a+1);pk=packet_check(tmp,b-a+1)
    tmp.replace(dest)
    np.save(str(W/(tag+'.npy')),np.stack(refs),allow_pickle=False)
    writejson(W/(tag+'.json'),dict(file=dest.name,bytes=dest.stat().st_size,sha256=hash256(dest),camera_range=[a,b],streams=meta,packets=pk,frames=log))
    report('DONE',tag,len(log),dest.stat().st_size)
if __name__=='__main__':
    print([(f,frame_sources(f)) for f in (1,18,19,22,45,64,65,90,96)],flush=True)
    encode_part('clasp',1,N_HOOK,shot,13)
