"""One legible English line or one articulated phrase. No simultaneous under-title.
The letters are downsampled from the project's own high-resolution Cycles alphabet.
All compositing is in native film pixels. Uncaptioned intervals pass through unchanged.
"""
from english_cues import *
import cv2,numpy as np
from math import sin,cos,pi,exp,radians
from functools import lru_cache
from enamel import composite
from pathlib import Path
ATLAS=json.loads((STAMPS/'排字坐标.json').read_text(encoding='utf8'))
BOX=ATLAS['px'];CELL=ATLAS['cell']
CROP={(g['pal'],g['c']):g for g in ATLAS['atlas']}
def ease(t):
    t=max(0.,min(1.,t));return t*t*(3.-2.*t)
@lru_cache(maxsize=1)
def bank():
    p=STAMPS/'移动字模.png'
    q=cv2.imdecode(np.fromfile(str(p),dtype=np.uint8),cv2.IMREAD_UNCHANGED)
    assert q.shape==(BOX*12,BOX*8,4),q.shape
    all={}
    for id,g in CROP.items():
        y,x=g['row']*BOX,g['col']*BOX
        b=np.float32(q[y:y+BOX,x:x+BOX])
        a=b[:,:,3:]/255.
        assert np.sum(a)>.008*BOX*BOX,id
        assert max(a[0].max(),a[-1].max(),a[:,0].max(),a[:,-1].max())<.1,(id,g)
        # Transparency is premultiplied only once. The ink and stud channels are protected at reduction.
        color=np.clip(b[:,:,:3]*1.041-2.93,0,255)
        a0=np.roll(cv2.GaussianBlur(a[:,:,0],(0,0),BOX*.0194),round(BOX*.023),axis=0)[:,:,None]*.38*(1.-a)
        out=np.uint8(np.clip(np.dstack([color*a+np.float32([21,9,2])*a0,(a+a0)*255])+.5,0,255))
        all[id]=out
    return all
@lru_cache(maxsize=1024)
def tile(i,c,px):
    n=round(px*CELL/9.)
    return cv2.resize(bank()[(i,c)],(n,n),interpolation=cv2.INTER_AREA)
def size_of(c):
    return CROP[(0,c)]['adv']
def kern(a,b):
    if not b:return 0.
    if a=="'" or b=="'":return -.72
    if a in ',.':return -.37
    if b in ',.':return -.55
    if a+b in ('VA','AT','AY','YA','OT','AV','LV','LY','FA','WA','AW','TA','LT','LA','TO','TY','YO'):return -.369
    return 0.
def typeset(text,acc,h0,limit,gear=0):
    word=text.upper();accent=word.find(acc.upper()) if acc else -1
    cursor=0;positions=[]
    for j,c in enumerate(word):
        if c==' ':
            cursor+=3.788;continue
        w=size_of(c)
        emphasis=accent!=-1 and accent<=j<accent+len(acc)
        positions.append((c,cursor+w*.5,emphasis))
        after=word[j+1] if j+1<len(word) else ''
        delta=kern(c,after)
        cursor+=w+3.11+delta
    full=cursor-3.11
    h=min(h0,int(limit*9./(full+3.66)))
    return h,[(c,(x-.5*full)*h/9.,a) for c,x,a in positions],(full+3.66)*h/9.
def specs(q):
    # Placement is measured from clear space in the actual shot; larger lines stay clear of dialogue and the red brick.
    x=.5;y=.893;arc=q.arc
    if not arc:
        shade=2 if q.n in (22,23,24,25,26,27) else 1
        return [(q.words,q.accent,105,3100,x,y,shade)]
    if arc=='cheer':return [('Now the old king is dead,','',94,2690,.5,.841,1),('long live the king','long live the king',132,2980,.5,.905,1)]
    if arc=='wind':return [('It was the wicked','',95,1390,.241,.128,2),('and wild wind','wild wind',130,1498,.243,.201,2)]
    if arc=='name':return [("I know Saint Peter",'',91,1564,.731,.299,1),("won't call my name",'my name',106,1510,.732,.366,1)]
    if arc=='crown':return [(q.words,q.accent,144,3006,.499,.888,1)]
    if arc=='dice':return [(q.words,q.accent,137,2820,.498,.887,1)]
    if arc=='chime':return [(q.words,q.accent,131,3140,.5,.884,1)]
    if arc=='question':return [(q.words,q.accent,124,3150,.5,.884,1)]
    if arc=='bridge':return [(q.words,q.accent,126,3110,.5,.885,1)]
    if arc=='home':return [(q.words,q.accent,126,3086,.5,.908,1)]
    raise ValueError(arc)
@lru_cache(maxsize=128)
def layout(q):
    rows=[]
    for txt,acc,h0,lim,x,y,shade in specs(q):
        h,glyphs,w=typeset(txt,acc,h0,lim)
        rows.append((h,glyphs,w,x*3840,y*2160,shade))
    return rows
def moves(q,f,idx,x,y,u,w,size,row):
    age=f-q.a;tail=q.b-f
    t=age/max(1.,q.length-1.)
    hero=bool(q.arc)
    if not hero:
        opacity=.12+.88*min(ease((age+.95)/4.15),ease((tail+1.08)/3.82))
        lift=14.*(1-ease((age+1.)/6.28))-3.*(1.-ease((tail+1.)/3.85))
        return x,y+lift,opacity,0.,1.,0.,0.,0.
    # The line travels as a unit while each casting settles on a slightly different beat.
    strong=q.arc
    rev=strong in ('wind','question')
    order=1.-u if rev else u
    if strong in ('chime','bridge'):order=abs(2*u-1)
    inp=ease((age+.98-3.7*order)/10.31);out=ease((tail+1.07-2.85*(1-order))/8.728)
    tin=1.-inp;tout=1.-out
    wave=sin(2*pi*t+u*2.29+q.n*.43)
    j=2*u-1
    rib=0 if strong in ('wind','name','cheer') else (18.6 if strong in ('crown','bridge') else 7.5)
    tilt=0.
    launch=86.3*size/121
    if strong=='wind':
        x+=41.7*(.5-t)+77.6*tin-35.*tout;y+=12.*j+4.51*wave
        tilt=1.42
    elif strong=='name':
        y+=6.*j+2.2*wave;tilt=.51
    elif strong=='dice':
        y+=7.35*cos(2.*pi*t+.313)-8.3*j*(t-.5)
        tilt=2.1*cos(2.*pi*t+.192)
    elif strong=='home':launch=39.5
    elif strong=='cheer':launch=47.5
    elif strong=='question':
        y+=9.21*wave+7.1*j
        tilt=-1.6*wave
    elif strong in ('chime','bridge'):
        y+=5.62*sin(4*pi*t+1.23*u)
    y-=rib*j*j
    y+=launch*(tin-tout)+3.4*wave
    x+=(tin*.89-tout*.671)*j*53.
    tilt+=.5*wave-(rib*4./max(w,1.)*55.2)*j+(tin-tout)*16.3*cos(idx*1.742)
    alpha=ease((age+1.05-3.1*order)/5.4)*ease((tail+1.05-2.2*(1-order))/5.46)
    shade=.813*exp(-((t-.256-.43*u)/.072)**2)
    return x,y,alpha,tilt,1.-.188*tin-.11*tout,(tin*32.1-tout*24.11)*sin(1.+idx*2.9),tin*-24.+tout*12.,shade
def burn(img,f):
    q=BYFRAME.get(f)
    if q is None:return
    assert img.shape==(2160,3840,3)
    for j,(h,gl,w,cx,cy,pal) in enumerate(layout(q)):
        for i,(c,x,selected) in enumerate(gl):
            m=moves(q,f,i,cx+x,cy,i/(len(gl)-1),w,h,j)
            if m[2]<.001:continue
            spr=tile(pal if selected else 0,c,h)
            composite(img,spr,*m)
def check():
    from uhd_encode import cuts
    assert len(bank())==96
    assert all(a.verse==False for a in cuts('eng'))
    r=[]
    for q in SCORE:
        for row,(h,gl,w,cx,cy,pal) in enumerate(layout(q)):
            assert h>=71,(q.n,h)
            R=[]
            for f in range(q.a,q.b+1):
                for i,(c,x,selected) in enumerate(gl):
                    o,p,lev,deg,s,_,_,_=moves(q,f,i,cx+x,cy,i/(len(gl)-1),w,h,row)
                    if lev<.25:continue
                    z=h*.59*s
                    R.append([o-z,p-z,o+z,p+z])
            a,b=np.min(R,axis=0)[:2]
            c,d=np.max(R,axis=0)[2:]
            assert a>87 and c<3753 and b>70 and d<2102,(q.n,a,b,c,d)
            r.append(dict(cue=q.n,row=row,frames=[q.a,q.b],height=int(h),box=[round(v,1) for v in (a,b,c,d)],flight=q.arc or None))
    (QC/'english_layout.json').write_text(json.dumps(r,indent=1),encoding='utf8')
    export()
    print('NATIVE GLYPHS',len(r),'line layouts','Height',min(u['height'] for u in r),max(u['height'] for u in r),'frames',len(BYFRAME),flush=True)
if __name__=='__main__':check()

