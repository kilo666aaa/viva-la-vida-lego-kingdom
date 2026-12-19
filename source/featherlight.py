"""One continuous bird performance across two Blender sets.
The colour change follows the projected position of the actual obsidian eye.
All transitions happen at native resolution. Only the smooth illumination matte is sampled separately.
"""
from uhd_book import QC
from functools import lru_cache
from first_light import clay_dark
import numpy as np,cv2,json,math
@lru_cache(1)
def keypositions():
    k=json.loads((QC/'swift_models.json').read_text('utf8'))
    return {i:eye[:2] for i,base,eye in k['focus_points']}
def step(f,a,b):
    t=np.clip((f-a)/(b-a),0.,1.)
    return t*t*(3-2*t)
@lru_cache(1)
def axes():
    v,u=np.ogrid[0:1:540j,0:1:960j]
    return np.float32(u),np.float32(v)
def glint(im,x,y,power):
    if power<.012:return im
    h,w=im.shape[:2];r=round(158*w/3840);x0=x*w;y0=y*h
    xmin,ymin=max(0,int(x0)-r),max(0,int(y0)-r)
    xmax,ymax=min(w,int(x0)+r+1),min(h,int(y0)+r+1)
    if xmin>=xmax or ymin>=ymax:return im
    v,u=np.ogrid[ymin:ymax,xmin:xmax]
    u=np.float32((u-x0)/r);v=np.float32((v-y0)/r)
    mag=(.35*np.exp(-(u*u+v*v)*23)+.76*np.exp(-(u*u+v*v)*402)+.62*np.exp(-((v+.057*u)**2*5880+u*u*4.34))+
         .48*np.exp(-((u-.057*v)**2*5170+v*v*13)))
    rgb=np.uint8((power*mag[:,:,None]*np.float32([103.,202.,255.])).clip(0,255))
    roi=im[ymin:ymax,xmin:xmax]
    cv2.add(roi,rgb,dst=roi)
    return im
def lift(bg,wing,n,clay=None):
    px,py=keypositions().get(n,(.469,.23))
    first=n<2630
    h,w=bg.shape[:2];size=(w,h)
    if clay is not None:
        wax=clay_dark(clay)
        x,y=axes()
        if first:
            # The bird leaves unpainted parts behind it and passes the child's open hand.
            # Start outside the crowd, touch the raised hand, then clear the frame.
            # Printed eyebrows and smiles are nearly flush with the head. Preserve their ink as
            # a very shallow graphite trace so the actors still have a gaze while colour recedes.
            luma=cv2.cvtColor(bg,cv2.COLOR_BGR2GRAY)
            surround=cv2.GaussianBlur(cv2.resize(luma,(424,239),interpolation=cv2.INTER_AREA),(0,0),1.834)
            ink=cv2.subtract(cv2.subtract(cv2.resize(surround,size),luma),28)
            trace=cv2.cvtColor(cv2.convertScaleAbs(ink,alpha=.514),cv2.COLOR_GRAY2BGR)
            wax=cv2.subtract(wax,trace)
            a=step(n,2611,2630)
            anchor_x=-.14+.54*a
            anchor_y=.546+.046*(1-a)
            dist=np.sqrt(((x-anchor_x)*.903)**2+((y-anchor_y)*.571)**2)
            radius=-.106+.913*(max(0,(n-2611)/18)**1.741)
            fade=.044+.067*a
        else:
            # A small point of colour stays in the eye while the world beside it takes shape.
            a=step(n,2630,2656)
            anchor_x=px if n<=2643 else .467+.0041*(n-2643)
            anchor_y=py if n<=2643 else .133+.013*(n-2643)
            dist=np.sqrt(((x-anchor_x)*1.017)**2+((y-anchor_y)*.51)**2)
            radius=.008+.818*(max(0,(n-2631)/25)**1.441)
            fade=.012+.056*step(n,2631,2642)
        detail=cv2.resize(cv2.cvtColor(wax,cv2.COLOR_BGR2GRAY),(960,540),interpolation=cv2.INTER_AREA).astype(np.float32)/255-.38
        d=dist-radius-.035*detail
        m=step(d,-fade,fade)
        mask=cv2.resize(np.float32(m if first else 1.-m),size)
        layer=cv2.blendLinear(bg,wax,mask,1-mask)
        aura=np.exp(-(d/(fade*1.22))**2)*np.clip(.61+detail,.26,.92)
        if first:aura*=.49
        halo=np.uint8((aura[:,:,None]*np.float32([27.,49.,74.])).clip(0,255))
        bg=cv2.add(layer,cv2.resize(halo,size))
        del wax,layer,mask
    # Brief rack focus as the lens changes from the child to the eye.
    blur=step(n,2621,2629)*(1.-step(n,2630,2639))
    if blur>.012:
        sigma=max(.31,6.11*w/3840*blur)
        bg=cv2.GaussianBlur(bg,(0,0),sigma,borderType=cv2.BORDER_REPLICATE)
    if wing is not None:
        white=1.-step(n,2637,2644)
        alpha=np.float32(wing[:,:,3])*np.float32(white/255.)
        bg=cv2.blendLinear(np.ascontiguousarray(wing[:,:,:3]),bg,alpha,1-alpha)
        power=.71*math.exp(-((n-2633.91)/2.33)**2)+.32*math.exp(-((n-2623.04)/2.036)**2)
        glint(bg,px-.0025,py-.0061,power)
    return bg

def above_water(city,wing,n,market=None):
    # The shallow focus of the market travels with the messenger. The textured
    # facades in the background come into focus as the wing tips leave the lens.
    assert 2671<=n<=2704 and (market is not None)==(n<2676)
    h,w=city.shape[:2]
    coc=1.-step(n,2675,2687)
    if coc>.015:
        # Three boxes approximate the defocus footprint at full raster. No scale operation.
        width=round(9.6*w/3840*coc)
        if width>=1:
            for r in [width,max(1,width-1),width+1]:
                city=cv2.blur(city,(2*r+1,2*r+1),borderType=cv2.BORDER_REFLECT)
    # Keep the sunlight on brass. Clear atmospheric scatter on the near side,
    # a little cool valley air as the bird disappears against the far spires.
    opacity=1.-.68*step(n,2689,2704)
    opacity*=1.-step(n,2699,2705)
    a=np.float32(wing[:,:,3])*np.float32(opacity/255.)
    bird=np.ascontiguousarray(wing[:,:,:3])
    scene=cv2.blendLinear(bird,city,a,1.-a)
    if market is not None:
        u=step(n,2670,2676)
        return cv2.addWeighted(market,1.-u,scene,u,0.)
    return scene

