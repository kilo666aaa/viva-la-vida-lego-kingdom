"""Picture editor for the two 48-second editions. All indexing is zero based on the cut,
and addresses the absolute original camera frames. No online assets or audio are read."""
from pathlib import Path
import numpy as np, cv2, json, math, os, sys, time, csv, subprocess, hashlib, functools
from concurrent.futures import ThreadPoolExecutor
from uhd_encode import load_frame,rawfile,tone,ff,probe,FILES
from functools import lru_cache
from atelier_gate import bloom
cv2.setNumThreads(2)
R=Path(__file__).resolve().parents[1];W=R/'work'/'atelier';T=W/'type';P=R/'work'/'premiere'/'clay'
D=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场';OUT=R/'deliver'/'幕后花絮'/'抖音成片'
OUT.mkdir(exist_ok=True,parents=True)
CHAP=json.loads((T/'edit.json').read_text('utf-8'))
B=json.loads((D/'金桥-机位与运动数据.json').read_text('utf-8'))
M=np.asarray(B['matrices'],dtype=float)
RIBS=[]
for name,coords in B['coords'].items():
    if name.split('.')[0] not in ('Arch stone','Paving','Bridge parapet','Keystone','Rail','Buttress'):continue
    index=0 if '.' not in name else int(name.split('.')[-1])
    if name.startswith('Arch stone') and index%3!=1:continue
    if name.startswith('Paving') and index%5!=2:continue
    if name.startswith(('Rail','Bridge parapet')) and index%3!=1:continue
    a=np.asarray(coords);k=np.linalg.norm(a-a[0],axis=1);l=np.linalg.norm(a-a[-1],axis=1)
    RIBS.append((name,int(np.where(k>.01)[0][0]),int(np.where(l>.01)[0][-1])+1,np.c_[a,np.ones(len(a))]))
CUTS={'court':(0,152),'track':(152,350),'spell':(350,416),'print':(416,468),'eye':(468,612),'wings':(612,732),'bridge':(732,876),'city':(876,1152)}
def segname(i):return next(k for k,(a,b) in CUTS.items() if a<=i<b)
def ease(a,b,v):t=min(1.,max(0.,(v-a)/(b-a)));return t*t*(3.-2*t)
def lerp(t,points):
    for (a,v),(b,w) in zip(points,points[1:]):
        if t<=b:return v+(w-v)*ease(a,b,t)
    return points[-1][1]
def load(p,rgba=False):
    a=cv2.imdecode(np.fromfile(str(p),dtype='uint8'),cv2.IMREAD_UNCHANGED if rgba else cv2.IMREAD_COLOR)
    if a is None:raise IOError('Missing picture '+str(p))
    return a
def source(d,prefix,f,proof):
    v=W/d/(prefix+f'{f:04d}.png')
    if proof and (not v.is_file() or v.stat().st_size<20000):
        cand=list((W/(d+'_test')).glob(prefix+'*.png'));v=min(cand,key=lambda p:abs(int(p.stem[1:])-f))
    im=load(v)
    if not proof:
        size=(1920,1080) if d=='vertical' else (2160,3840)
        assert im.shape[:2]==size,(v,im.shape)
    if d=='vertical':
        if im.shape[:2]!=(1920,1080):im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_CUBIC)
        return im
    if im.shape[:2]!=(2160,3840):im=cv2.resize(im,(3840,2160),interpolation=cv2.INTER_CUBIC)
    return im
def clay(f):
    v=P/f'p{f:04d}.png'
    if not v.exists():v=W/'wax'/v.name
    im=load(v)
    assert im.shape==(2160,3840,3)
    return im
def color(f):
    raw=load(FILES[False][f])
    assert raw.shape==(2160,3840,3)
    return tone(raw,0)
def edge(A,B,u,side=1,tilt=.105):
    # Optical seam in the current pixel grid, with a narrow amber filament.
    if u<=0:return A
    if u>=1:return B
    assert A.shape==B.shape
    h,w=A.shape[:2];k=max(.73,w/1920);r=int(abs(tilt)*h*.5+26*k)
    x=(w+2*r)*u-r
    if side<0:x=w-x
    a=max(0,min(w,int(x)-r));b=max(0,min(w,int(x)+r+1))
    out=A.copy()
    if side>0:out[:,:a]=B[:,:a]
    else:out[:,b:]=B[:,b:]
    if b<=a:return out
    dist=(np.arange(a,b,dtype='f')[None,:]-x+(np.arange(h,dtype='f')[:,None]-h*.5)*tilt)*side
    blend=np.clip(.5-dist*(.36/k),0,1)[:,:,None]
    glow=(np.exp(-np.abs(dist)/(5.5*k))*33+np.clip(1.6*k-abs(dist),0,1)*205)[:,:,None]*np.float32([.448,.823,1])
    out[:,a:b]=np.clip(A[:,a:b]*(1-blend)+B[:,a:b]*blend+glow,0,255).astype('uint8')
    return out
def port(src,cx=.5,hh=1920):
    # The horizontal field of view is selected per shot, with no simulated background fill.
    h,w=src.shape[:2];ww=min(w,int(round(1080*h/hh)))
    left=max(0,min(w-ww,int(round(cx*w-ww*.5))))
    return cv2.resize(src[:,left:left+ww],(1080,hh),interpolation=cv2.INTER_AREA if ww>=1080 else cv2.INTER_LANCZOS4)
def ribbon(img,f):
    j=f-4692
    if not 24<=j<=126:return img
    out=img.copy()
    for name,a,b,pos in RIBS:
        if j<a-3 or j>b+3:continue
        m=M[j];r=min(j,b);start=max(a-1,j-12);end=min(b,j+5)
        def proj(p):
            q=(m@p.T).T
            return np.column_stack([(q[:,0]/q[:,3]+1)*1920,(1-q[:,1]/q[:,3])*1080]).round().astype(np.int32)
        pts=proj(pos[start:end+1]);hot=proj(pos[j:j+1])[0]
        if np.any(abs(hot)>5700):continue
        tint=(24,176,255) if name.startswith(('Arch','Keystone','Buttress')) else (244,227,54)
        for k in range(1,len(pts)):
            if k+start>j and k%2:continue
            t=max(0,min(1,(k+start-(j-12))/12))
            cv2.line(out,pts[k-1],pts[k],(48,48,29),int(5+10*t),cv2.LINE_AA)
            cv2.line(out,pts[k-1],pts[k],tint,int(2+8*t),cv2.LINE_AA)
        cv2.circle(out,hot,20,(29,45,57),-1,cv2.LINE_AA);cv2.circle(out,hot,15,tint,-1,cv2.LINE_AA);cv2.circle(out,hot,7,(211,252,255),-1,cv2.LINE_AA)
    return cv2.addWeighted(img,.036,out,.964,0)
@lru_cache(maxsize=32)
def graphic(path):
    m=load(T/(path+'.png'),True);assert m.ndim==3 and m.shape[2]==4
    x,y,w,h=cv2.boundingRect(m[:,:,3].copy())
    return (np.ascontiguousarray(m[y:y+h,x:x+w]),x,y,m.shape[1],m.shape[0])
def put(img,name,cx,cy,k=1):
    if k<=0:return
    a,u,v,ww,hh=graphic(name);h,w=img.shape[:2]
    x=round(cx-ww/2)+u;y=round(cy-hh/2)+v
    if y<0:a=a[-y:];y=0
    if x<0:a=a[:,-x:];x=0
    a=a[:h-y,:w-x];hh,ww=a.shape[:2]
    if not hh or not ww:return
    tile=img[y:y+hh,x:x+ww]
    alpha=a[:,:,3:4].astype('f')*(k/255)
    tile[:]=np.clip(tile*(1-alpha)+a[:,:,:3]*alpha+.499,0,255).astype('uint8')
@lru_cache(maxsize=100)
def ramp(h,w,y,extent,style):
    yy=np.arange(h,dtype='f')-y
    if style==1:yy=np.minimum(0,yy)
    if style==-1:yy=np.maximum(0,yy)
    return np.exp(-.82*(yy/extent)**2).astype('f')
def shade(img,cy,r,level,style=0):
    h,w=img.shape[:2];lo=0 if style==-1 else max(0,round(cy-2.35*r))
    hi=h if style==1 else min(h,round(cy+2.35*r))
    if hi<=lo:return
    a=ramp(h,w,round(cy),round(r),style)[lo:hi]
    matte=(1.-level*a)[:,None]
    weight=np.tile(matte,(1,w))
    layer=img[lo:hi]
    cv2.multiply(layer,cv2.merge((weight,weight,weight)),layer,dtype=cv2.CV_8U)
def titles(img,i,v):
    h,w=img.shape[:2];unit='V' if v else 'H'
    for n,(a,b,tag,line) in enumerate(CHAP):
        if not a<=i<=b:continue
        front=1. if n==0 else ease(a,a+(11 if n==10 else 5),i)
        back=ease(b+1,b-(8 if n==10 else 4),i)
        alpha=front*back
        if n==2:yy=.117 if v else .151;style=-1
        elif n==10:yy=.496 if v else .553;style=0
        else:yy=.716 if v else .856;style=0 if v else 1
        # Shift the shadow to the centre of the two-line inscription.
        mid=h*yy
        shade(img,mid-(.013*h if tag else 0),h*(.106 if v else .139) if n<10 else h*(.155 if v else .223),
            alpha*(.43 if v else .44) if n<10 else alpha*.517,style)
        put(img,unit+'c'+str(n),w*.5,mid+(1-front)*(.009*h),alpha)
    return img
def tracked(beauty,rig,j,v):
    # Same shutter at both lenses. The straight join grows into the frame.
    k=ease(5,32,j)*(1-ease(159,190,j));ctr=ease(29,37,j)*(1-ease(155,161,j))
    if v:
        height=int(round(911*k))
        if not height:
            # Stay with the turquoise centre as it approaches the lens instead of cutting it off.
            cx=lerp(j,[(0,.5),(150,.498),(186,.472),(190,.455),(193,.445),(194,.430),(195,.405),(196,.376),(197,.322)])
            return port(beauty,cx)
        top=port(rig,lerp(j,[(0,.436),(86,.485),(142,.518),(188,.538)]),911)
        tx=lerp(j,[(0,.5),(88,.456),(126,.48),(158,.514),(197,.454)])
        low=port(beauty,tx,1920-height)
        img=np.concatenate([top[911-height:],low],axis=0)
        img[max(0,height-3):height+2,:]=(80,181,249)
        if ctr>0:put(img,'Vf'+str(j+1),540,height,ctr)
    else:
        width=round(1856*k)
        if not width:return beauty
        img=np.empty_like(beauty)
        center=lerp(j,[(0,.428),(90,.459),(137,.496),(184,.511)])
        x=max(0,min(3840-width,round(center*3840-width*.5)))
        img[:,:width]=rig[:,x:x+width]
        off=round(width*.5+lerp(j,[(0,0),(80,-100),(130,-58),(158,10),(191,0)])*k)
        img[:,width:]=beauty[:,off:off+3840-width]
        img[:,max(0,width-4):width+4]=(73,173,243)
        if ctr>0:put(img,'Hf'+str(j+1),width,1960,ctr)
    return img
def harbour(j):
    return 5400+j+round(120*ease(21,245,j))
def ref(i):
    if i<48:return 'draft',i+371
    if i<152:return 'court',i-48+339
    if i<350:return 'track',i-152+443
    if i<416:return 'spell',i-350+2595
    if i<468:return 'print',i-415
    if i<612:return 'eye',i-467
    if i<636:return 'bird',i-612+2652
    if i<732:return 'dragon',i-636+2676
    if i<876:return 'bridge',i-732+4692
    return 'city',harbour(i-876)
def picture(i,proof=False,only=None,raw=False):
    label,f=ref(i)
    H=V=None
    h=only!='V';v=only!='H'
    if label=='draft':
        a=tone(source('draft','d',f,proof),0)
        if h:H=a
        if v:V=port(a,lerp(f,[(371,.499),(397,.492),(418,.49)]))
    elif label=='court':
        z=ease(351,393,f)
        a=color(f) if z>0 else None;b=clay(f) if z<1 else None
        if h:H=edge(b,a,z,1,-.091)
        if v:V=edge(port(b) if z<1 else None,port(a) if z>0 else None,z,1,-.059)
    elif label=='track':
        j=f-443
        a=color(f);b=source('rig','c',f,proof)
        if v:V=tracked(a,b,j,True)
        if h:H=tracked(a,b,j,False)
        if i>=344:
            before=color(2595+i-350) if i>=346 else None
            if h:H=bloom(H,before,i-350)
            if v:V=bloom(V,port(before,.592) if before is not None else None,i-350)
    elif label=='spell':
        a=color(f)
        if h:H=a
        if v:V=port(a,lerp(f,[(2595,.592),(2606,.56),(2616,.495),(2624,.458),(2636,.447),(2648,.485),(2660,.555)]))
        if i<=356:
            if h:H=bloom(H,None,i-350)
            if v:V=bloom(V,None,i-350)
    elif label=='print':
        a=source('print','a',f,proof)
        if h:H=a
        if v:V=port(a,lerp(f,[(1,.594),(17,.608),(52,.551)]))
    elif label=='eye':
        if h:H=source('iris','e',f,proof)
        if v:V=source('vertical','v',f,proof)
    elif label in ('bird','dragon'):
        u=ease(2656,2673,f)*(1-ease(2682,2716,f))
        a=color(f) if u<1 else None;b=clay(f) if u>0 else None
        x=lerp(f,[(2652,.496),(2660,.556),(2675,.673),(2676,.799),(2695,.765),(2711,.689),(2728,.635),(2743,.602),(2757,.552),(2771,.535)])
        if h:H=edge(a,b,u,-1,.078)
        if v:V=edge(port(a,x) if u<1 else None,port(b,x) if u>0 else None,u,-1,.052)
    elif label=='bridge':
        u=ease(4713,4735,f)*(1-ease(4779,4819,f))
        a=color(f) if u<1 else None;b=ribbon(clay(f),f) if u>0 else None
        if h:H=edge(a,b,u,1,-.089)
        if v:
            if u<=0:V=port(a)
            else:
                # A roof view of the trajectories and the final effect play concurrently.
                top=port(b,.5,912)
                size=round(u*912)
                if a is None:a=color(f)
                low=port(a,.5,1920-size)
                V=np.concatenate([top[912-size:],low],axis=0)
                if size:V[max(0,size-2):size+2]=(81,173,244)
    elif label=='city':
        a=color(f)
        u=ease(5485,5558,f);q=ease(5512,5585,f)
        b=clay(f) if 0<u and q<1 else None
        x=lerp(f,[(5400,.477),(5412,.492),(5438,.731),(5462,.658),(5498,.51),(5541,.504),(5599,.465),(5676,.404),(5761,.503),(5795,.523)])
        if h:H=edge(edge(a,b,u,1,-.085),a,q,1,-.085) if b is not None else a
        if v:
            p=port(a,x)
            V=edge(edge(p,port(b,x),u,1,-.057),p,q,1,-.057) if b is not None else p
    if raw:return H,V
    for vflag,img in ((False,H),(True,V)):
        if img is None:continue
        titles(img,i,vflag)
        if i>=1142:cv2.convertScaleAbs(img,img,alpha=1.-ease(1141,1151,i))
    return H,V
def writepng(p,img):
    p.parent.mkdir(parents=True,exist_ok=True);cv2.imencode('.png',img,[cv2.IMWRITE_PNG_COMPRESSION,2])[1].tofile(str(p))
def frameset(frames,proof=True,raw=False,group='snapshot'):
    for i in frames:
        h,v=picture(i,proof,raw=raw)
        writepng(W/group/f'h{i:04d}.png',cv2.resize(h,(800,450),interpolation=cv2.INTER_AREA))
        writepng(W/group/f'v{i:04d}.png',cv2.resize(v,(360,640),interpolation=cv2.INTER_AREA))
        print('proof',i,ref(i),flush=True)
def encoder(p,v,n,quick=False):
    w,h=(1080,1920) if v else (3840,2160)
    if quick:w,h=(540,960) if v else (1280,720)
    peak='23M' if v else '78M';buf='46M' if v else '156M'
    cmd=[str(ff),'-nostdin','-v','error','-y','-f','rawvideo','-pixel_format','bgr24','-video_size',str(w)+'x'+str(h),'-framerate','24','-i','pipe:0','-an',
        '-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p','-color_range','tv','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709',
        '-frames:v',str(n),'-c:v','libx264','-profile:v','high','-level:v','4.1' if v or quick else '5.1','-threads','4' if v else '7','-preset','veryfast' if quick else 'fast','-crf','16' if quick else ('15' if v else '15.6'),'-maxrate',peak,'-bufsize',buf,
        '-g','48','-keyint_min','24','-bf','3','-x264-params','open-gop=0:scenecut=0:aq-mode=3:aq-strength=0.86:deblock=-1,-1','-video_track_timescale','24000','-movflags','+faststart',str(p)]
    return subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,bufsize=0)
def trackinfo(p):
    return json.loads(subprocess.check_output([str(probe),'-v','error','-show_streams','-show_format','-of','json',str(p)]))
def inspect(p,count,v):
    x=trackinfo(p)['streams'][0]
    assert (x['width'],x['height'])==((1080,1920) if v else (3840,2160))
    assert x['r_frame_rate']=='24/1' and x['pix_fmt']=='yuv420p' and x['color_space']=='bt709' and int(x['nb_frames'])==count
    assert abs(float(x['duration'])-count/24)<.0001
    return [x['nb_frames'],x['width'],x['height']]
def send(pipe,img):
    data=memoryview(np.ascontiguousarray(img)).cast('B')
    while data:
        n=pipe.stdin.write(data)
        if not n:raise IOError('ffmpeg pipe closed')
        data=data[n:]
def section(key,only=None,quick=False):
    lo,hi=CUTS[key]
    folder=W/('offline' if quick else ('refine' if 'refine' in sys.argv else 'online'));folder.mkdir(exist_ok=True)
    names=['H','V'] if not only else [only]
    names=[n for n in names if quick or not (folder/(n+'-'+key+'.ok')).is_file()]
    if not names:return
    # In a local pipelined render do not start an encoder until its last plate is complete.
    if not quick and (W/'conform.active').exists():
        needs=[]
        if key=='court':needs.append(W/'draft'/'d0418.png')
        if key=='eye' and 'H' in names:needs.append(W/'iris'/'e0144.png')
        if key=='eye' and 'V' in names:needs.append(W/'vertical'/'v0144.png')
        if key=='print':needs.append(W/'print'/'a0052.png')
        for req in needs:
            print('Confirming render',req.name,flush=True)
            while True:
                if req.exists() and req.stat().st_size>24000:
                    with req.open('rb') as r:
                        r.seek(-8,2)
                        if r.read(4)==b'IEND':break
                if (W/'conform.failed').exists():raise RuntimeError('Render needs attention')
                time.sleep(5)
    files={n:folder/(n+'-'+key+'.mp4') for n in names}
    outputs={n:encoder(files[n],n=='V',hi-lo,quick) for n in names}
    start=time.monotonic();print('CUT',key,'pass',names,flush=True)
    try:
        with ThreadPoolExecutor(max_workers=2) as pool:
            for i in range(lo,hi):
                outs=picture(i,quick,only=names[0] if len(names)==1 else None)
                sent=[]
                for n in names:
                    im=outs[int(n=='V')]
                    if quick:im=cv2.resize(im,(540,960) if n=='V' else (1280,720),interpolation=cv2.INTER_AREA)
                    sent.append(pool.submit(send,outputs[n],im))
                for fut in sent:fut.result()
                if (i-lo)%24==0 or i==hi-1:print('FRAME',key,i,ref(i),round(time.monotonic()-start,2),flush=True)
    finally:
        for proc in outputs.values():
            try:proc.stdin.close()
            except Exception:pass
        for n,proc in outputs.items():
            ret=proc.wait()
            assert ret==0,(key,n,ret)
    if not quick:
        for n,p in files.items():
            summary=inspect(p,hi-lo,n=='V')
            (folder/(n+'-'+key+'.ok')).write_text(json.dumps([summary,p.stat().st_size]),encoding='utf-8')
    print('FINISHED',key,round(time.monotonic()-start,2),flush=True)
def concatenate(n):
    v=n=='V'
    folder=W/'online';seq=folder/(n+'-play.txt')
    files=[folder/(n+'-'+k+'.mp4') for k in CUTS]
    for p,k in zip(files,CUTS):
        assert p.with_suffix('.ok').exists(),p
        inspect(p,CUTS[k][1]-CUTS[k][0],v)
    seq.write_text(''.join("file '"+p.name+"'\nduration %.9f\n"%((CUTS[k][1]-CUTS[k][0])/24) for p,k in zip(files,CUTS)),encoding='ascii')
    dest=OUT/('01-最后一块金砖-幕后花絮-抖音竖版.mp4' if v else '02-最后一块金砖-幕后花絮-横版4K.mp4')
    mix=D/'配乐与音效'/'00-镜头之外-混音.wav'
    # Preserve an already verified master when the companion format finishes later.
    certified=W/'firstH.json'
    if not v and certified.is_file() and dest.is_file() and max(p.stat().st_mtime for p in [*files,mix])<=dest.stat().st_mtime:
        r=json.loads(certified.read_text(encoding='utf-8'));dig=hashlib.sha256()
        with dest.open('rb') as source_file:
            for chunk in iter(lambda:source_file.read(4<<20),b''):dig.update(chunk)
        if dig.hexdigest()==r.get('sha256'):
            print('MASTER unchanged',dest,inspect(dest,1152,False),flush=True)
            return
    cmd=[str(ff),'-loglevel','error','-nostdin','-y','-f','concat','-safe','0','-i',str(seq),'-i',str(mix),'-map','0:v:0','-map','1:a:0','-c:v','copy','-bsf:v','h264_metadata=video_full_range_flag=0:colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','aac','-b:a','288k','-ar','48000','-af','aresample=48000:filter_size=64','-metadata','title=最后一块金砖 | 制作手记','-metadata','comment=Viva La Vida · Behind the Scenes · 镜头之外','-movflags','+faststart+write_colr','-video_track_timescale','24000',str(dest)]
    subprocess.run(cmd,check=True)
    print('MASTER',dest,inspect(dest,1152,v),dest.stat().st_size,flush=True)
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='proof':frameset([int(x) for x in a[1:]])
    if a[0]=='true':frameset([int(x) for x in a[1:]],False,False,'proof')
    if a[0]=='naked':frameset([int(x) for x in a[1:]],False,True,'naked')
    if a[0]=='quick':
        for k in a[1:]:section(k,quick=True)
    if a[0]=='refine':
        for k in a[1:]:section(k)
    if a[0] in ('both','H','V'):
        for k in a[1:]:section(k,None if a[0]=='both' else a[0])
    if a[0]=='join':
        for tag in (a[1:] or ['V','H']):concatenate(tag)
