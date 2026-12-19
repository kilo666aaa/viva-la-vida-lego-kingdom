"""The royal foundry. Signed-distance relief lettering, built from the installed SC typeface.
Each character has an independent extruded foot, polished rim, face bevel and a few keyed stud bosses.
All working colour is BGR in native screen coordinates. Alpha is premultiplied in the glyph cache.
"""
import math,os
from pathlib import Path
from functools import lru_cache
import numpy as np,cv2
from PIL import Image,ImageFont,ImageDraw
from math import sin,cos,radians as rad,pi,exp
FONTS=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
@lru_cache(maxsize=32)
def font(n,weight=815,kind='SC'):
    path={'SC':'NotoSansSC-VF.ttf','roma':'GARABD.TTF','book':'GARA.TTF','serif':'constan.ttf','text':'NotoSans-Bold.ttf'}[kind]
    ft=ImageFont.truetype(str(FONTS/path),n)
    if kind=='SC':ft.set_variation_by_axes([weight])
    return ft
def clamp(v):return min(1.,max(0.,v))
def ease(t):
    t=clamp(t);return t*t*(3.-2.*t)
def hex3(h):return np.array([int(h[i:i+2],16) for i in (4,2,0)],np.float32)
def _rise(H,col,shine,deep,top):
    # A broad studio softbox above, strip light grazing the lower right bevel.
    dx=cv2.Sobel(H,cv2.CV_32F,1,0,ksize=3,scale=.125)
    dy=cv2.Sobel(H,cv2.CV_32F,0,1,ksize=3,scale=.125)
    q=1/np.sqrt(1.+dx*dx+dy*dy)
    rim=(.39*dx+.68*dy+.615)*q
    spec=np.clip((.217*dx+.356*dy+.909)*q,0.,1.)**52
    edge=(.11*dx-.564*dy+.819)*q
    key=.739+np.minimum(rim,.9)*.415
    for k,c in enumerate(col):
        H0=(c*key+spec*shine+np.maximum(edge,0.)**42*deep+top)
        yield H0
def find_studs(dist,n,diam,count):
    xl=int(n*.12);best=cv2.dilate(dist,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*xl+1,2*xl+1)))
    yy,xx=np.nonzero((dist>=best-.205)&(dist>diam*.62))
    if len(xx)==0:return []
    picks=[];pool=list(zip(xx,yy))
    # Choose separated, fully supported positions on the broadest strokes first.
    for i in range(count):
        def energy(v):
            x,y=v;sep=min([math.hypot(x-u,y-w) for u,w in picks] or [n])
            return min(dist[y,x],diam*.97)+min(.45*n,sep)*.17-.019*(x+y) if sep>.216*n else -1000
        pos=max(pool,key=energy)
        if energy(pos)<0:break
        picks.append(pos)
    return picks
PALETTE={
    'cream':('FFF1D4','E7A355','84431E','10223C'),
    'amber':('FFBB3C','FFF19B','BE5615','192136'),
    'cream_blue':('ECFFF8','77E1DF','15788B','08182F'),
    'aqua':('80F2EA','F8FFD7','21758D','10273F'),
    'warm':('FFCE7A','FFF0BB','B25513','122037'),
    'paper':('FFF4DC','DEA973','894217','0C1D32'),
    'title':('FFDA83','FFF0AC','8D3D12','102239'),
    'brass':('F2C97B','FFF2B3','A26526','112337'),
}
def flatmask(glyph,n,kind='SC',weight=815):
    side=int(n*1.57)//2*2
    if glyph=='✦':
        u=np.zeros((side,side),np.uint8)
        x=side/2;y=x
        pts=[(x+n*d*cos(j*pi/4),y+n*d*sin(j*pi/4)*1.24) for j,d in enumerate([.309,.155]*4)]
        cv2.fillPoly(u,[np.int32(pts)],255)
        return u
    ft=font(n,weight,kind)
    im=Image.new('L',(side,side))
    t=ImageDraw.Draw(im)
    x0,y0,x1,y1=ft.getbbox(glyph)
    baseline=ft.getbbox('国') if kind=='SC' else ft.getbbox('M')
    cy=(baseline[1]+baseline[3])/2
    if kind=='SC' and (ord(glyph)<128 or glyph in '？！，。'):cy=(y0+y1)/2
    t.text(((side-x0-x1)/2,side*.5-cy),glyph,font=ft,fill=255)
    return np.array(im)
def sd(mask):
    a=np.uint8(mask>127);return cv2.distanceTransform(a,cv2.DIST_L2,5)-cv2.distanceTransform(1-a,cv2.DIST_L2,5)
def shift(im,dx,dy):
    return cv2.warpAffine(im,np.float32([[1,0,dx],[0,1,dy]]),im.shape[1::-1],flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=-12000)
@lru_cache(maxsize=280)
def glyph(key,size,shade='cream',style='quiet',kind='SC'):
    hi=style in ('hero','title')
    scale=3 if size<181 else 2
    n=int(size*scale)
    face,border,side,base=map(hex3,PALETTE[shade])
    if key=='✦':hi=True
    weight=845 if hi else 810
    if style=='title':weight=870
    mask=flatmask(key,n,kind,weight)
    z=sd(mask);h,w=z.shape
    y,x=np.indices(z.shape,dtype=np.float32)
    yn=(y-h*.5)/n;xn=(x-w*.5)/n
    # The tiny glints follow the curvature of the ABS and metal surfaces.
    top=(3.-14*yn+6*np.sin((yn+.194*xn)*7.-.59))
    thick=n*(.065 if hi else .048)
    rim=n*(.0142 if hi else .0098)
    bottom=shift(z,.023*n,thick)
    bed=np.maximum.reduce([bottom,z,shift(z,.013*n,thick*.5)])+(.046 if hi else .043)*n
    edge=np.float32(np.clip(bed+1,0,1));col=np.zeros((h,w,3),np.float32)
    deep=np.clip((bed*1.25),0,.023*n)
    darkedge=np.float32(np.clip(1.0-bed/(.033*n),0,1))
    for k,l in enumerate(_rise(deep,base,15.,7.,6-9*yn)):
        col[:,:,k]=l*(1-.61*darkedge)
    shoulder=z+rim+.013*n
    metal=z+rim
    # Under-cut brass and enamel band.
    def lay(field,brim,color,ss,edgepow,light):
        hit=np.clip(field+1.,0,1.)
        profile=np.clip(field,0.,brim)
        profile=np.sqrt(np.maximum(0.,brim**2-(profile-brim)**2))
        profile=cv2.GaussianBlur(profile,(0,0),max(.62,n*.0022))
        for k,c in enumerate(_rise(profile,color,ss,edgepow,light)):
            old=col[:,:,k];old+=hit*(c-old)
    lay(shoulder,.011*n,side,51.,31.,-14.+6*xn)
    lay(metal,.0098*n,border,59.,43.,-13.+.92*top)
    lay(z,n*(.012 if hi else .009),face,31.,41.,top-(5. if hi else 1.))
    # Wide stroke mounting points, chosen by a clearance test against the entire contour.
    if (style!='quiet' or shade in ['amber','aqua','warm']) and kind=='SC':
        diam=(.068 if hi else .054)*n
        pts=find_studs(z,n,diam,6 if hi else 2)
        if key=='✦':pts=[(w//2,h//2)];diam=n*.16
        for u,v in pts:
            R=min(.51*diam,z[v,u]*.762)
            if R<n*.019:continue
            l=int(R*1.86)+2
            sl=np.s_[v-l:v+l+1,u-l:u+l+1]
            xr=(x[sl]-u)/R;yr=(y[sl]-v)/R
            r=np.hypot(xr,yr)
            clip=np.clip((1.42-np.hypot(xr-.10,yr-.19))*3,0,1.)
            foot=np.clip((1.23-np.hypot(xr-.05,yr-.15))*7,0,1.)
            cap=np.clip((1.045-r)*R,0,1.)
            bevel=np.clip((r-.67)*3.01,0,1)
            keyshine=np.exp(-((xr+.39)**2+(yr+.58)**2)*11.)
            lit=1-(.35*yr+.176*xr)*bevel
            m=col[sl]
            for k,c in enumerate(face):
                a=m[:,:,k]
                a*=1.-(.28 if hi else .17)*clip
                a+=foot*(c*(.755-.13*yr-.09*xr)-a)
                a+=cap*(c*lit+keyshine*94.+(.7-yr)*11-a)
    # Drop light with soft penumbra. A narrow navy silhouette stays crisp on the brightest frames.
    soft=cv2.GaussianBlur(edge,(0,0),n*.034, borderType=cv2.BORDER_CONSTANT)
    soft=shift(soft,n*.007,n*.037)
    soft=np.clip(soft*.69,0.,1.)
    shadow=soft*(1.-edge)
    alpha=edge+shadow
    col=col.clip(0,255)*edge[:,:,None]+shadow[:,:,None]*hex3('041324')
    res=np.dstack([col,alpha*255])
    w1=round(w/scale/2)*2
    return cv2.resize(np.uint8(res.clip(0,255)+.48),(w1,w1),interpolation=cv2.INTER_AREA)
def advance(c,size,kind='SC'):
    if c in ' 　':return size*.44
    if c=='✦':return size*.88
    if c in '，。！？':return size*.62
    if ord(c)<128:
        return size*(font(256,800,kind).getlength(c)/256+.022)
    return size
def measure(msg,size,tracking=0.,kind='SC'):
    return sum(advance(c,size,kind) for c in msg)+tracking*(len(msg)-1)
def layout(msg,size,tracking,kind='SC'):
    x=-measure(msg,size,tracking,kind)*.5
    for j,ch in enumerate(msg):
        dx=advance(ch,size,kind)
        if ch not in ' 　':yield j,ch,x+dx*.5
        x+=dx+tracking
def composite(img,spr,x,y,opacity=1.,tilt=0.,scale=1.,yaw=0.,pitch=0.,sheen=0.):
    if opacity<.0001 or scale<.005:return
    h,w=spr.shape[:2]
    if abs(tilt)>.001 or abs(scale-1.)>.001 or abs(yaw)>.001 or abs(pitch)>.001 or abs(round(x)-x)>.01 or abs(round(y)-y)>.01:
        sinz,cosz=sin(rad(tilt)),cos(rad(tilt));sn,cs=sin(rad(yaw)),cos(rad(yaw));cp=cos(rad(pitch));sp=sin(rad(pitch))
        vertices=np.float32([[0,0],[w,0],[w,h],[0,h]])
        d=vertices-np.float32([[w/2,h/2]])
        xx=d[:,0]*cs+d[:,1]*sp*sn;yy=d[:,1]*cp
        fac=scale/(1.+(-d[:,0]*sn+d[:,1]*sp*cs)/(w*2.68))
        pts=np.float32(np.stack((x+(xx*cosz-yy*sinz)*fac,y+(xx*sinz+yy*cosz)*fac),axis=-1))
        px,py=np.int32(np.floor(pts.min(axis=0)))
        if px>=img.shape[1] or py>=img.shape[0]:return
        ow,oh=np.int32(np.ceil(pts.max(axis=0))-[px,py])+1
        if px+ow<=0 or py+oh<=0:return
        rot=cv2.getPerspectiveTransform(vertices,np.float32(pts-[px,py]))
        spr=cv2.warpPerspective(spr,rot,(int(ow),int(oh)),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    else:px=int(round(x))-w//2;py=int(round(y))-h//2
    dx=max(0,px);dy=max(0,py);rx=min(img.shape[1],px+spr.shape[1]);ry=min(img.shape[0],py+spr.shape[0])
    if rx<=dx or ry<=dy:return
    slab=spr[dy-py:ry-py,dx-px:rx-px]
    dest=img[dy:ry,dx:rx]
    a=(slab[:,:,3:].astype(np.float32)*(opacity/255))
    top=slab[:,:,:3].astype(np.float32)
    if sheen>.002:top+=np.clip((top-69.)*.33,0,56.)*sheen
    dest[:]=np.uint8(np.clip(dest*(1-a)+top*opacity+.5,0,255))
def printline(img,msg,x,y,size,accent='',style='quiet',alpha=1,tracking=None,blue=False,shade='cream',kind='SC'):
    tracking=size*.078 if tracking is None else tracking
    k=msg.find(accent) if accent else -1
    for j,ch,dx in layout(msg,size,tracking,kind):
        h=shade
        if blue:h='cream_blue'
        if k>=0 and k<=j<k+len(accent):h='aqua' if blue else 'amber'
        a=glyph(ch,size,h,style,kind)
        composite(img,a,round(x+dx),round(y),alpha)

