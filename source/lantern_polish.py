"""Native finishing. Only the brushed brass receives ray-noise reduction.
Keep the cast characters' high-contrast edges and the specks on the dark field untouched."""
import os,ctypes as C,hashlib
from pathlib import Path
import sys
from uhd_encode import cv2,np,ROOT,ff,report
from sign_clock import curve
from functools import lru_cache
BASE=ROOT/'work'/'lantern'
DIR=BASE/'type'
def native(p):
    buf=np.fromfile(p,np.uint8);raw=cv2.imdecode(buf,cv2.IMREAD_UNCHANGED)
    assert raw.shape==(2160,3840,3) and raw.dtype==np.uint16,p
    return raw,hashlib.sha256(buf).hexdigest()
class Region:
    def __init__(self,h,w):
        # Blender's bundled Intel Open Image Denoise CPU library. Shared, persistent
        # float3 buffers avoid an extra 4K full-frame denoise pass for one small object.
        where=Path(os.environ.get('BLENDER',r'E:\steam\steamapps\common\Blender\blender.exe')).parent/'blender.shared'
        os.environ['PATH']=str(where)+os.pathsep+os.environ.get('PATH','')
        self.libpath=os.add_dll_directory(str(where))
        self.cpu=C.CDLL(str(where/'OpenImageDenoise_device_cpu.dll'))
        self.lib=L=C.CDLL(str(where/'OpenImageDenoise.dll'))
        ptr=C.c_void_p;sz=C.c_size_t;integer=C.c_int;txt=C.c_char_p
        def api(name,ret,*types):
            f=getattr(L,'oidn'+name);f.restype=ret;f.argtypes=types
            return f
        self.error=api('GetDeviceError',integer,ptr,C.POINTER(txt))
        self.dev=api('NewDevice',ptr,integer)(1)
        if not self.dev:raise RuntimeError('Blender OIDN CPU device unavailable')
        api('SetDeviceInt',None,ptr,txt,integer)(self.dev,b'numThreads',3)
        api('SetDeviceBool',None,ptr,txt,C.c_bool)(self.dev,b'setAffinity',False)
        api('CommitDevice',None,ptr)(self.dev);self.check()
        self.f=api('NewFilter',ptr,ptr,txt)(self.dev,b'RT')
        self.src=np.empty((h,w,3),np.float32);self.dst=np.empty_like(self.src)
        image=api('SetSharedFilterImage',None,ptr,txt,ptr,integer,sz,sz,sz,sz,sz)
        for label,x in [(b'color',self.src),(b'output',self.dst)]:
            image(self.f,label,x.ctypes.data,3,w,h,0,12,12*w)
        api('SetFilterBool',None,ptr,txt,C.c_bool)(self.f,b'srgb',True)
        api('CommitFilter',None,ptr)(self.f);self.check()
        self.run=api('ExecuteFilter',None,ptr)
        self.release_filter=api('ReleaseFilter',None,ptr)
        self.release_device=api('ReleaseDevice',None,ptr)
    def check(self):
        msg=C.c_char_p()
        if self.error(self.dev,C.byref(msg)): raise RuntimeError(msg.value)
    def clean(self,bgr):
        self.src[:]=bgr[:,:,::-1]
        self.run(self.f);self.check()
        assert np.isfinite(self.dst).all()
        return self.dst[:,:,::-1].clip(0,1)
    def close(self):
        self.release_filter(self.f);self.release_device(self.dev)
@lru_cache(1)
def engine():
    return Region(688,800)
def finish(raw,frame):
    # Pad the entire tumbling trajectory of the stone by at least 40 pixels.
    # The lower crop stops above the first ideograph.
    piece=raw[276:964,1520:2320].astype('f')/65535
    rub=engine().clean(piece)
    # Feather to untouched black (the filter cannot erase the distant free particles).
    y,x=np.ogrid[0:688,0:800]
    fade=(np.minimum(np.minimum(x-10,789-x),np.minimum(y-10,677-y))/53.).clip(0.,1.).astype('f')
    mix=fade[:,:,None]*.948
    result=np.uint16(np.round((rub*mix+piece*(1.-mix))*65535))
    raw[276:964,1520:2320]=result
    # A faint glow on the sweep; never scale the letters or the jewel in the edit.
    img=cv2.convertScaleAbs(raw,alpha=255/65535)
    blur=cv2.resize(img,(960,540),interpolation=cv2.INTER_AREA)
    blur=cv2.subtract(blur,(156,156,156,0))
    spread=cv2.addWeighted(cv2.GaussianBlur(blur,(0,0),3.04),.181,cv2.GaussianBlur(blur,(0,0),13.3),.252,0)
    a=curve((frame-.36)/4.)*(1.-curve((frame-54.)/12.))
    return cv2.addWeighted(img,a,cv2.resize(spread,(3840,2160)),a*.83,0)
if __name__=='__main__':
    from time import perf_counter
    ref,_=native(DIR/'reference24.png')
    for i in [24,13]:
        test,_=native(DIR/('look%04d.png'%i));before=test[500:900,1580:2260].astype('f')/257
        t=perf_counter();o=finish(test,i);after=test[500:900,1580:2260].astype('f')/257.
        target=ref[500:900,1580:2260].astype('f')/257.
        if i==24:print('against full-frame OIDN',float(np.mean(abs(before-target))),float(np.mean(abs(after-target))),flush=True)
        cv2.imencode('.png',o[500:900,1580:2260])[1].tofile(DIR/f'glass{i}.png')
        report('GRADED',i,round(perf_counter()-t,2))
    engine().close()
