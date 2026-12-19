"""Finish the live camera's coverage; only light scatter, no resize of the original pixels."""
from sign_clock import *
from uhd_encode import *
import math
from functools import lru_cache
def wash(x,sigma,sy=None):
    return cv2.GaussianBlur(x,(0,0),sigma,sigmaY=sigma if sy is None else sy,borderType=cv2.BORDER_CONSTANT)
@lru_cache(1)
def layouts():
    r,c=np.ogrid[0:540,0:960];x=(c-479.5);y=r-269.5
    text=((abs(x)<190)&(abs(y+90)<20)).astype(np.float32)
    mark=(((x*x+(y-24)**2)<80**2)&(y> -59)).astype(np.float32)
    star=1.-np.maximum(mark,text)
    return np.stack([text,mark,star],axis=2)
def glow(raw,f,strength=1.):
    assert raw.shape in [(2160,3840,3),(540,960,3)]
    h,w=raw.shape[:2]
    if not energy(f):return np.zeros_like(raw,dtype=np.uint8)
    mx=65535 if raw.dtype==np.uint16 else 255
    # Use coverage to split the blue-white mark, warm cast letters and depth glints.
    small=cv2.resize(raw,(960,540),interpolation=cv2.INTER_AREA).astype('float32')/mx
    mask=layouts()
    lum=small.max(2);lum=lum**1.51
    ember=np.square(small)*mask[:,:,2,None]
    title=lum*mask[:,:,0];white=lum*mask[:,:,1]
    fire=math.exp(-((f-12.)/7.45)**2)
    L=(.45+.55*fire)*strength
    # The warm glancing light is motivated by the moving softbox on the bevel.
    colour=title[:,:,None]*np.float32([.28,.66,1.])+white[:,:,None]*np.float32([1.,.675,.34])
    plate=wash(colour,3.15)*(.19*L)+wash(colour,12.71)*(.25*L)
    raised=cv2.resize(colour,(240,135),interpolation=cv2.INTER_AREA)
    flare=cv2.resize(wash(raised,9.45),(960,540),interpolation=cv2.INTER_LINEAR)
    aura=flare*(.30*L)
    micro=wash(ember,1.32)*.87+wash(ember,3.36)*1.24+wash(ember,8.53)*1.97
    shine=wash(ember,6.16,.601)*.382+wash(ember,.765,4.869)*.217
    mist=plate+aura+(micro+shine)*(.753+.37*fire)*strength
    # A short, narrow reflection appears exactly as the stamp lights.
    if fire>.035:
        mist+=wash(colour,18.4,.999)*(.041*fire*strength)
    # Scatter light onto unlit pixels and leave the white cutout intact.
    under=cv2.resize(mist,(w,h),interpolation=cv2.INTER_LINEAR)
    val=raw.astype('float32')/mx
    v=val+(1.-val)*under.clip(0.,1.)
    # Quantise dark halos softly while retaining pure zero outside of them.
    if w==3840:
        rng=np.random.default_rng(14082026)
        dither=rng.random((h,w,1),np.float32)
        return np.uint8(np.minimum(255.,np.floor(v*255.+dither)))
    return np.uint8(np.round(v.clip(0.,1.)*255))
def shot(f):
    p=SIGN_DIR/f'f{f:04d}.png'
    assert p.stat().st_mtime_ns>SIGN_BLEND.stat().st_mtime_ns and png_ok(p),p
    buf=np.fromfile(p,np.uint8);img=cv2.imdecode(buf,cv2.IMREAD_UNCHANGED)
    assert img.shape==(2160,3840,3) and img.dtype==np.uint16
    if energy(f)==0:assert img.max()==0
    else:assert img.max()>1000
    return glow(img,f),[[p.relative_to(ROOT).as_posix(),hashlib.sha256(buf).hexdigest()]]
def drafts(numbers):
    for f in numbers:
        full=SIGN_DIR/f'f{f:04d}.png'
        thumb=SIGN_DIR/f'pilot{f:04d}.png'
        if png_ok(full) and full.stat().st_mtime_ns>SIGN_BLEND.stat().st_mtime_ns:
            screen,_=shot(f)
            screen=cv2.resize(screen,(1120,630),interpolation=cv2.INTER_AREA)
        else:screen=glow(cv2.imdecode(np.fromfile(str(thumb),np.uint8),cv2.IMREAD_UNCHANGED),f)
        cv2.imencode('.png',screen)[1].tofile(SIGN_DIR/f'test{f:04d}.png')
if __name__=='__main__':
    drafts([int(x)for x in sys.argv[1:]])
