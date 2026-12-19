"""4K linear-light mattes, subtle atmospheric depth and specular response for the prologue."""
from uhd_encode import *
from gate_timing import *
from gate_route import CLOCK_SHIFT, FIRST, LAST
import math
from math import sin,cos,pi,exp
W=ROOT/'work'/'premiere';D=ROOT/'work'/'gate'
def segment(f):
    return next(k for k,(a,b,*_) in SHOTS.items() if a<=f<=b)
def ease(x,a,b):
    t=min(1.,max(0.,(x-a)/(b-a)));return t*t*(3.-2*t)
@lru_cache(12)
def uv(k):return readjson(QC/(k+'_models.json'))['focus_points']
@lru_cache(2)
def grid():
    y,x=np.ogrid[0:1:405j,0:1:720j]
    return np.float32(x),np.float32(y)
def drawdust(f,tab,track):
    rng=np.random.default_rng(163);fac=min(1.,.137+.86*ease(f,2,61))
    drift=ease(f,14,97)*.213+ease(f,147,228)*1.14+ease(f,321,397)*.41+ease(f,425,460)*.187
    if f>=454:fac*=1-ease(f,454,478)
    for i,(x,y,u,v,t,g) in enumerate(rng.random((231,6))):
        x=(x-drift*(.178+u*.344)+.0137*sin(f*.024+g*7)+.026*v)%1
        y=(y-(.0209+v*.123)*f/124+.017*cos(f*.028+v*4))%1
        if y>.93:continue
        flick=(.75+.25*cos(t*19+f*.085))*(.491+.405*cos(f*.044+23*g))
        z=flick*fac*(.42+.58*u)
        r=max(1,round(2.03*u**4+.11))
        if z>0:cv2.circle(tab,(round(x*720),round(y*405)),r,tuple(float(k*z) for k in ((80,155,239) if i%3 else (229,162,81))),-1,cv2.LINE_AA)
def atmosphere(f,look,shape):
    x,y=grid();w,h=shape
    bgr=np.float32
    pan=look['head'][0] if f<231 else .374
    pan=max(-.08,min(pan,.62))
    # Dim pools on oxidised stone, moonlight arriving diagonally from the gallery.
    d0=ease(f,2,55)
    d1=ease(f,51,92)
    stage=.186+.648*d0+.194*d1
    ray=(x-pan-.162+.394*y)
    plume=np.exp(-2.438*(ray/(.117+.263*y))**2)*np.exp(-2.381*y*y)
    plaster=np.exp(-1.861*(((x-pan-.04)/.638)**2+((y-.35)/.839)**2))
    sha=.927+.067*np.cos(85*ray+.027*f)+.044*np.sin(ray*153+.004*f)
    bg=bgr([3,2,1])+stage*plaster[:,:,None]*bgr([37,18,5])+stage*(plume*sha)[:,:,None]*bgr([37,27,14])
    moon=np.exp(-4.73*(((x-.801)/.691)**2+((y-.324)/.863)**2))
    bg+=stage*moon[:,:,None]*bgr([29,15,3])
    v=np.zeros((405,720,3),np.uint8);drawdust(f,v,look)
    if f<206:
        hx,hy=look['mark'][:2]
        dx=x-hx;dy=(y-hy)*.5625
        diffuse=(ease(f,69,87)*(1-ease(f,181,209)))*np.exp(-44*(dx*dx+dy*dy))
        bg+=diffuse[:,:,None]*bgr([74,37,3])
    o=cv2.add(np.uint8(bg.clip(0,255)),cv2.GaussianBlur(v,(5,5),1.043))
    return o
def point(g,xy,power,c=(255.,218.,88.),a=.055,s=1):
    if power<.006 or xy[2]<.02:return
    x,y=grid()
    d=(x-xy[0]);u=(y-xy[1])*.5625
    turn=.029*sin(xy[0]*24.)
    v=u+turn*d
    d2=(d*d+u*u)/(a*a)
    val=power*(.724*np.exp(-d2*.396)+.661*np.exp(-d2*4.292)+.512*np.exp(-d2*18.8))
    if s:val+=power*s*(.683*np.exp(-(d*d*.091+v*v*61.)/(a*a))+.627*np.exp(-(d*d*.475+v*v*541.)/(a*a)))
    g+=np.float32(c)*val[:,:,None]
def enrich(f,fg,background=None):
    k=segment(f);look=uv(k)[str(f)];h,w=fg.shape[:2];size=(w,h)
    mist=atmosphere(f,look,size)
    airy=np.float32(mist)
    alpha=np.float32(fg[:,:,3])*(1./255.)
    if background is None:
        background=cv2.resize(np.uint8(airy),size,interpolation=cv2.INTER_CUBIC)
    elif f<480:
        if background.shape[:2]!=fg.shape[:2]:raise ValueError('The city and foreground must be the same native size')
        u=1.-ease(f,442,466)
        if u>0:
            background=cv2.addWeighted(background,1.-.458*u,np.full_like(background,(207,230,248)),.458*u,0.)
        if f<448 or 'cutout' in look:
            # Different focal distances. Project the outline of the actual aperture at this frame.
            layer=np.zeros((h,w),np.uint8)
            if 'cutout' in look:
                poly=np.float32([p[:2] for p in look['cutout']])
                cv2.fillPoly(layer,[np.int32(np.rint(np.clip(poly,-15.,15.)*[w,h]))],255,lineType=cv2.LINE_AA)
            else:layer[:]=255
            layer=cv2.GaussianBlur(layer,(0,0),.69*w/1920)
            gate=np.float32(layer)*(ease(f,FIRST-1,444)/255.)
            outside=cv2.resize(mist,size,interpolation=cv2.INTER_CUBIC)
            background=cv2.blendLinear(background,outside,gate,1.-gate)
            del layer,gate,outside
        if f<462:
            pix=w/3840*(2.25+11.8*(1.-ease(f,442,462)))
            if pix>.35:background=cv2.GaussianBlur(background,(0,0),pix)
    # The atmospheric scattering is added to the darkest architecture, never to the face.
    bgr=np.ascontiguousarray(fg[:,:,:3])
    pic=cv2.blendLinear(bgr,background,alpha,1.-alpha)
    del bgr,alpha
    scale=cv2.resize(pic,(720,405),interpolation=cv2.INTER_AREA)
    lum=cv2.cvtColor(scale,cv2.COLOR_BGR2GRAY)
    mask=np.float32(1.-np.clip(lum/78.,0,1))
    strength=.392*(1.-ease(f,417,468))+.23*ease(f,52,96)*(1-ease(f,157,235))
    glow=airy*(mask[:,:,None]*np.float32(strength))
    if 'wand' in look and f<=344:
        p=.017+.89*exp(-((f-76)/4.183)**2)+.204*exp(-((f-85)/7.49)**2)+.071*ease(f,59,79)
        p+=.829*exp(-((f-165)/4.8)**2)+.67*exp(-((f-338)/3.717)**2)
        point(glow,look['wand'],p*(1-ease(f,339,344)),(89,189,251),.043,.719)
    if f<214:
        point(glow,look['mark'],.91*exp(-((f-80)/3.161)**2)+.861*exp(-((f-210)/4.02)**2),(255,208,116),.067,.84)
    if 199<=f<=234:point(glow,look['focus'],.813*exp(-((f-212)/6.83)**2),(255,215,139),.123,.58)
    if 402<=f<=450:
        p=.666*ease(f,409.,410.5)*exp(-((f-411.75)/1.75)**2)+.147*exp(-((f-420)/5.1)**2)+.729*exp(-((f-440)/5.733)**2)
        point(glow,look['gate'],p,(123,211,255),.093,.623)
    halo=cv2.subtract(scale,(170,171,169,0))
    glow+=np.float32(cv2.GaussianBlur(halo,(0,0),4.31))*.181
    extra=cv2.resize(np.uint8(glow.clip(0,255)),size,interpolation=cv2.INTER_CUBIC)
    pic=cv2.add(extra,pic)
    if 452<=f<=459:
        # A brief edge wipe from the actual helmet to the view inside it.
        u=ease(f,451.2,454.65)*(1.-ease(f,455.12,459.14))
        x,y=grid();r=((x-.529)/.697)**2+((y-.527)/.509)**2
        cover=.966*u*np.clip(.555+r*.478,0,1)
        matte=cv2.resize(np.float32(1.-cover),size,interpolation=cv2.INTER_LINEAR)
        pic=cv2.multiply(pic,cv2.merge([matte,matte,matte]),dtype=cv2.CV_8U)
    if size==DIM:pic=tone(pic)
    if f>=524:
        # The musical cut starts in half-light on precisely this same ruby.
        pic=cv2.convertScaleAbs(pic,alpha=1.-.661*ease(f,523.5,528.6))
    return pic
def sample(ids,suffix='c',name='test',columns=3,wide=420):
    gridpic=np.zeros((((len(ids)+columns-1)//columns)*(wide*9//16),columns*wide,3),np.uint8)
    for j,f in enumerate(ids):
        k=segment(f)
        file=W/f'{k}{suffix}_p{f:04}.png'
        if not file.exists():continue
        src=cv2.imdecode(np.fromfile(str(file),np.uint8),cv2.IMREAD_UNCHANGED)
        bg=None
        if f>=FIRST:
            for variant in dict.fromkeys([suffix,'b','a']):
                p=W/f'kingdom_pov{variant}_p{f+CLOCK_SHIFT:04}.png'
                if p.exists():
                    orig=cv2.imdecode(np.fromfile(str(p),np.uint8),cv2.IMREAD_COLOR)
                    bg=cv2.resize(orig,(src.shape[1],src.shape[0]));break
        frame=enrich(f,src,bg)
        tile=cv2.resize(frame,(wide,wide*9//16),interpolation=cv2.INTER_AREA)
        x,y=j%columns*wide,j//columns*(wide*9//16)
        gridpic[y:y+tile.shape[0],x:x+wide]=tile
    cv2.imwrite(str(Path('work')/'gate'/(name+'.jpg')),gridpic,[1,96])
if __name__=='__main__':
    sample([int(x) for x in sys.argv[3:]],sys.argv[1],sys.argv[2])

