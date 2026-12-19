"""Recreate onset evidence. Run from project root after decoding mono 22050 Hz f32le."""
import numpy as np, json
from pathlib import Path
x=np.fromfile('work/mono.f32',np.float32)
sr=22050
hop=110
stft=np.lib.stride_tricks.sliding_window_view(x,2048)[::hop]
w=np.hanning(2048).astype('f')
S=np.vstack([np.abs(np.fft.rfft(stft[i:i+1500]*w))[:,:720] for i in range(0,len(stft),1500)]).astype('f')
bands=[[0,15],[15,80],[80,720]]
fun=lambda arr: np.sqrt(np.mean(arr**2,axis=1))
en=np.array([fun(S[:,a:b]) for a,b in bands])
log=np.log(1+S*3)
onsets=np.maximum(0,log[3:]-log[:-3]).mean(1)
tm=(np.arange(len(onsets))+1.5)*hop/sr+1024/sr
def pulse(lo,hi,low=132,high=144):
    mask=(tm>lo)&(tm<hi)
    tt,oo=tm[mask],onsets[mask]
    vals=[]
    for bpm in np.arange(low,high,.01):
        roots=np.exp((2j*np.pi*bpm/60)*tt)
        co=np.sum(oo*roots)/oo.sum()
        vals.append((abs(co)+.4*abs(np.sum(oo*roots**2)/oo.sum()),bpm,np.angle(co)/np.pi*.5*60/bpm))
    return max(vals)
for lo,hi in [(0,240),(0,30),(30,62),(62,90),(90,120),(120,150),(150,180),(180,210),(210,238)]:
    print(lo,hi,np.round(pulse(lo,hi),4))
t0=np.nonzero(np.abs(x)>.002)[0][0]/sr
print('first',t0)
pk=np.nonzero((onsets[1:-1]>onsets[:-2])&(onsets[1:-1]>=onsets[2:]))[0]+1
keep=[]
for p in sorted(pk,key=lambda p:-onsets[p]):
    if all(abs(p-q)>20 for q in keep[-3000:]):keep.append(p)
keep=sorted(keep)
print('landmarks',[(round(float(tm[p]),3),round(float(onsets[p]),3)) for p in keep if tm[p]<16 and onsets[p]>.019])
np.savez('work/music.npz',en=en,tm=tm,on=onsets,pk=np.array(keep))

