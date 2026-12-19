"""A self-contained 19-second short. Only the making-of uses these Workbench camera passes."""
from gate_studies import *
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
from gate_finish import ease
from resonance import S,readwav,write
from math import cos,sin,pi
from collections import Counter
from pathlib import Path
import json,hashlib,wave
SHORT=BACKSTAGE/'01-从白模到积木王国-幕后花絮-原生4K.mp4'
CACHE=ROOT/'work'/'backstage'
CACHE.mkdir(parents=True,exist_ok=True)
MIX=BACKDOC/'幕后花絮-声音.wav'
SHOTS=[(1,60,772,'群山下的港湾'),(61,173,330,'王宫与卫队'),(174,355,443,'运河边的炼金铺'),(356,456,2575,'报信鸟的眼睛')]
L=456
PREF=CACHE/'reference.npy'
ALPHA=CACHE/'progress.csv'
CMPL=BACKDOC/'幕后花絮核验.json'
CAPTIONS=[(1,58,'VIVA LA VIDA     /     MAKING OF','从白模到积木王国'),(69,149,'01    /    THE ROYAL COURT','王宫与卫队'),(190,281,'02    /    THE CANAL','运河边的炼金铺'),(361,439,'03    /    THE MESSENGER','报信鸟的眼睛')]
def location(n):
    for a,b,k,name in SHOTS:
        if a<=n<=b:return k+n-a,name
    raise ValueError(n)
def progress(f):
    # A cut on the closing lock. Colour travels with the camera motion.
    if 339<=f<=442:return (ease(f,355,378)*.467+ease(f,387,414)*.533),1
    if 472<=f<=624:return (1.-ease(f,472,501)+.48*ease(f,510,533)+.52*ease(f,539,567)),-1
    if 2630<=f<=2675:return (ease(f,2640,2660)),1
    return 1.,0
def font(face,size):
    name={'read':'msyhbd.ttc','display':'FZSTK.TTF','thin':'Dengb.ttf','serif':'georgiab.ttf','roman':'constanb.ttf'}[face]
    return ImageFont.truetype(str(Path('C:/Windows/Fonts')/name),round(size))
def typeout(draw,x,y,text,f,spacing,color):
    for symbol in text:
        draw.text((round(x),round(y)),symbol,font=f,fill=color,anchor='ls')
        x+=f.getlength(symbol)+spacing
    return x
@lru_cache(6)
def titlelayer(j):
    a,b,en,cn=CAPTIONS[j]
    aa=2
    overlay=Image.new('RGBA',(1792*aa,340*aa))
    draw=ImageDraw.Draw(overlay)
    def gold(v=1):return (247,200,120,round(v*255))
    def ivory(v=1):return (255,247,227,round(v*255))
    def line(x1,y1,x2,y2,w,ink):
        draw.line((round(aa*x1),round(aa*y1),round(aa*x2),round(aa*y2)),ink,round(w*aa))
    # Tiny red stone and a four-ray compass cut from the movie's heraldry.
    cx=58;cy=80
    shape=[]
    for i in range(8):
        r=24 if i%2==0 else 8
        shape.append((aa*(cx+r*cos(pi*i/4)),aa*(cy+r*sin(pi*i/4))))
    draw.polygon(shape,fill=gold())
    draw.polygon([(cx*aa,(cy-7)*aa),((cx-7)*aa,cy*aa),(cx*aa,(cy+7)*aa),((cx+7)*aa,cy*aa)],fill=(179,38,27,255))
    line(97,cy,176,cy,2,gold(.87))
    typeout(draw,201*aa,94*aa,en,font('roman',39*aa),6*aa,gold())
    title=font('display',aa*(136 if j==0 else 109))
    typeout(draw,30*aa,(260 if j==0 else 237)*aa,cn,title,(8 if j==0 else 6)*aa,ivory())
    pix=np.array(overlay.resize((1792,340),Image.Resampling.LANCZOS))
    glyph=np.float32(pix[:,:,:3][:,:,::-1]);mat=pix[:,:,3].astype(np.float32)/255.
    shadow=cv2.GaussianBlur(mat,(0,0),5.11)
    return glyph,mat,shadow
@lru_cache(1)
def scrim():
    yy,xx=np.ogrid[0:870,0:2320]
    falloff=np.clip(1.-((xx-292.)/1988.)**2-((yy-814.)/780.)**2,0,1)
    return np.uint8((.715*(falloff**1.39))*255)
def label(im,n):
    j=next((i for i,(a,b,_,_) in enumerate(CAPTIONS) if a<=n<=b),None)
    if j is None:return im
    start,end,en,cn=CAPTIONS[j]
    k=ease(n,start-(4 if j==0 else 0),start+9)*(1.-ease(n,end-8,end))
    if k<=0:return im
    im=im.copy();ink,mask,haze=titlelayer(j)
    # Local optical falloff keeps the rest of the 3840x2160 camera plate untouched.
    region=im[-870:,:2320];shade=scrim()
    mul=cv2.convertScaleAbs(shade,alpha=-k,beta=255)
    cv2.multiply(region,cv2.merge([mul,mul,mul]),region,scale=1/255.)
    x=161;y=1699+round((1.-ease(n,start,start+13))*22)
    tile=np.float32(im[y:y+340,x:x+1792])
    tile*=1.-np.minimum(1.,haze[:,:,None]*k*.92)
    m=(mask*k)[:,:,None]
    im[y:y+340,x:x+1792]=np.uint8(np.clip(ink*m+tile*(1.-m),0.,255.))
    return im
def shot(n):
    f,title=location(n)
    amount,side=progress(f)
    full,rec=load_frame(f,False)
    raw='';clayhash=''
    if side:
        p=W/'clay'/f'p{f:04d}.png'
        clay,clayhash=rawfile(p);raw=p.relative_to(ROOT).as_posix()
        full=wipe(clay,full,amount,side)
    frame=label(full,n)
    return frame,[n,title,f,raw,clayhash,rec[1],rec[3],rec[2],round(float(amount),6)]
def sheet(ids,name,w=490,cols=2):
    cv2.setNumThreads(2)
    images=[]
    for n in ids:
        p,record=shot(n);images.append(cv2.resize(p,(w,round(w*9/16)),interpolation=cv2.INTER_AREA))
    contact(images,ids,CACHE/(name+'.jpg'),cols,w)
def encode_picture():
    cv2.setNumThreads(2);data=[];thumbs=[]
    dest=CACHE/'bts_4k.mp4';temp=dest.with_suffix('.stage.mp4')
    pipe=openpipe(temp,preset='medium',crf=13,threads=4)
    try:
        for f in range(1,L+1):
            im,record=shot(f)
            data.append(record);thumbs.append(thumb(im));send(pipe,im)
            if f%24==0:report('BACKSTAGE',f,L)
    finally:closepipe(pipe)
    assert len([r for r in data if r[3]])==303
    s=outputinfo(temp)['streams'][0];assert int(s['nb_frames'])==L and (s['width'],s['height'])==DIM
    pk=packet_check(temp,L)
    temp.replace(dest)
    np.save(PREF,np.array(thumbs))
    with ALPHA.open('w',encoding='utf-8-sig',newline='') as f:
        wr=csv.writer(f);wr.writerow(['帧号','镜头','MV 帧','白模','白模 SHA-256','成片路径','成片 SHA-256','对应工程','颜色覆盖']);wr.writerows(data)
    (BACKDOC/'花絮逐帧来源.csv').write_bytes(ALPHA.read_bytes())
    writejson(CACHE/'bts_build.json',dict(file=dest.name,sha256=hash256(dest),packets=pk,raw=hash256(ALPHA),ref=hash256(PREF),code=hash256(Path(__file__))))
    report('PICTURE READY',L,hash256(dest))

