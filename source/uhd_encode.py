"""Native 2160p finishing room. No preview/proxy video is read. Each clip starts with a closed GOP.
Once a shot has finished rendering we can encode it while the GPU moves to the next camera.
All filenames retain the original absolute frame numbers, not offsets from a separate cut."""
from uhd_book import *
from cut import ff,probe
from verify import hash256
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from datetime import datetime
import cv2,numpy as np,os,sys,time,subprocess,hashlib,shutil,csv
from dataclasses import replace
cv2.setNumThreads(1)
FILES={v:{f:s.file(f) for s in spans(v) for f in s.frames()} for v in [False,True]}
SOURCES={v:{f:s.scene for s in spans(v) for f in s.frames()} for v in [False,True]}
def report(*a): print(datetime.now().astimezone().isoformat(timespec='seconds'),*a,flush=True)
def writejson(p,d):p.write_text(json.dumps(d,indent=1,ensure_ascii=False),encoding='utf8')
def readjson(p):return json.loads(p.read_text('utf8'))
def outputinfo(p):
    return json.loads(subprocess.check_output([probe,'-v','error','-show_entries','stream=codec_type,codec_name,start_time,width,height,r_frame_rate,avg_frame_rate,nb_frames,bits_per_raw_sample,duration,sample_rate,channels,has_b_frames,pix_fmt,color_space,color_transfer,color_primaries,time_base,level:format=duration,size,bit_rate','-of','json',str(p)]))
def movie_ok(p,n,b=True):
    meta=outputinfo(p);s=meta['streams'][0]
    assert int(s['nb_frames'])==n and (s['width'],s['height'])==DIM and s['r_frame_rate']=='24/1',s
    assert s['color_space']=='bt709' and s['codec_name']=='h264' and s['pix_fmt']=='yuv420p' and s['time_base']=='1/24000',s
    if b:assert s['has_b_frames']==2,s
    assert float(s['start_time'])==0 and abs(float(s['duration'])-n/FPS)<.0002,s
    return meta
def packet_check(p,n):
    data=json.loads(subprocess.check_output([probe,'-v','error','-select_streams','v:0','-show_entries','packet=pts,dts,duration,flags','-of','json',str(p)]))['packets']
    pts=[int(i['pts']) for i in data];dts=[int(i['dts']) for i in data]
    assert sorted(pts)==list(range(0,n*1000,1000)),[(i+1,z) for i,z in enumerate(sorted(pts)) if i*1000!=z][:8]
    assert dts==list(range(-2000,(n-2)*1000,1000)),[(i+1,z) for i,z in enumerate(dts) if (i-2)*1000!=z][:8]
    assert set(int(i['duration']) for i in data)=={1000}
    return dict(packets=len(data),time_base='1/24000',each_duration=1000,first_pts=min(pts),last_pts=max(pts),dts_start=dts[0],dts_end=dts[-1],idr_frames=[1+int(x['pts'])//1000 for x in data if 'K' in x['flags']])
def order0():
    # Tiny clean tails must share a GOP with the adjacent unlettered shot.
    order=[[s.a,s.b,s.alt] for s in spans(True)]
    while any(b-a<15 for a,b,v in order):
        i=next(i for i,(a,b,v) in enumerate(order) if b-a<15)
        a,b,v=order[i]
        if i>0 and order[i-1][2]==v: order[i-1][1]=b
        elif i+1<len(order) and order[i+1][2]==v:order[i+1][0]=a
        else:raise AssertionError(order[i])
        order.pop(i)
    assert all(a==b0+1 for (_,b0,_),(a,_,_) in zip(order,order[1:])) and order[0][0]==1 and order[-1][1]==END
    return order
ORDER=order0()
@dataclass(frozen=True)
class Piece:
    label:str
    a:int
    b:int
    @property
    def id(self):return f'{self.a:04d}-{self.b:04d}_{self.label}'
    @property
    def packet(self):return CACHE/(self.id+'.mp4')
    @property
    def side(self):return CACHE/(self.id+'.json')
    @property
    def ref(self):return CACHE/(self.id+'.npy')
    @property
    def length(self):return self.b+1-self.a
    @property
    def verse(self):return self.label=='v'
    def frames(self):return range(self.a,self.b+1)
    def needs(self):
        return list(self.frames())+([755,756] if self.a<=763 and self.b>=748 else [])
    def ready(self):
        fs=FILES[self.verse]
        return png_ok(fs[self.b]) and all(png_ok(fs[i]) for i in self.needs())
    def finished(self):
        if not self.side.exists() or not self.packet.exists() or not self.ref.exists():return False
        meta=readjson(self.side)
        return self.packet.stat().st_size==meta['bytes'] and len(meta['frames'])==self.length and all(FILES[self.verse][i].stat().st_mtime_ns==t for i,t in meta['timestamps'])
def cuts(name):
    for a,b,diff in ORDER:
        if name=='eng':
            from gold_score import affected
            label='eng' if affected(a,b) else ('v' if diff else 's')
        else:label=('v' if name=='fly' else 'c') if diff else 's'
        yield Piece(label,a,b)
def batch(*modes):
    return list(dict.fromkeys(p for n in modes for p in cuts(n)))
VIGNETTE=None
def init():
    global VIGNETTE
    if VIGNETTE is None:
        y,x=np.ogrid[-1:1:2160j,-1:1:3840j]
        r2=x*x+y*y
        k=(1.026-.038*r2-.032*r2*r2).astype(np.float32)
        VIGNETTE=cv2.merge([k*.997,k,k*1.005])
def tone(frame,i=0):
    assert frame.shape==(2160,3840,3) and frame.dtype==np.uint8
    if VIGNETTE is None:init()
    # Only the light scatter pass is diffused. The full resolution RGB is never scaled.
    small=cv2.resize(frame,(480,270),interpolation=cv2.INTER_AREA)
    high=cv2.subtract(small,(162,162,162,0))
    bloom=cv2.addWeighted(cv2.GaussianBlur(high,(0,0),3.3),.128,cv2.GaussianBlur(high,(0,0),10.5),.165,0)
    fr=cv2.multiply(frame,VIGNETTE,dtype=cv2.CV_8U)
    del small,high
    fr=cv2.addWeighted(fr,1.005,cv2.resize(bloom,DIM),.87,-1.35)
    if 636<=i<=648:
        lift=[.014,.046,.113,.201,.329,.62,.43,.258,.142,.061,.034,.014,0][i-636]
        fr=cv2.addWeighted(fr,1-lift,np.full_like(fr,(241,249,253)),lift,0)
    if 0<i<=6:fr=cv2.convertScaleAbs(fr,alpha=.32+.68*np.sin(.5*np.pi*(i-1.)/5))
    if i>5748:
        t=min(1.,(i-5748)/44)
        fr=cv2.convertScaleAbs(fr,alpha=1-t*t*(3-2*t))
    return fr
def rawfile(p):
    assert png_ok(p),p
    contents=np.fromfile(str(p),dtype=np.uint8)
    source_sha=hashlib.sha256(contents).hexdigest()
    raw=cv2.imdecode(contents,cv2.IMREAD_COLOR)
    if raw is None or raw.shape!=(2160,3840,3):raise ValueError(str(p))
    return raw,source_sha
@lru_cache(maxsize=2)
def endpoint(f):
    return tone(rawfile(FILES[False][f])[0],f)
def load_frame(f,verse=True):
    p=FILES[verse][f]
    raw,sha=rawfile(p)
    img=tone(raw,f);del raw
    if 748<=f<=763:
        u=(f-747)/17;u=u*u*(3-2*u)
        other=u if f<756 else 1-u
        img=cv2.addWeighted(img,1-other,endpoint(756 if f<756 else 755),other,1.5*other)
    rec=[f,p.relative_to(ROOT).as_posix(),SOURCES[verse][f].relative_to(ROOT).as_posix(),sha,p.stat().st_size]
    return img,rec
def thumb(img):
    small=cv2.resize(img,(256,144),interpolation=cv2.INTER_AREA)
    return cv2.transform(small,np.array([.0722,.7152,.2126],np.float32).reshape(1,3))
def openpipe(path,preset='medium',crf=14,threads=5):
    cmd=[ff,'-v','error','-xerror','-nostdin','-y','-f','rawvideo','-pix_fmt','bgr24','-s:v','3840x2160','-r','24','-i','pipe:0',
         '-filter_threads','2','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
         '-an','-c:v','libx264','-threads',str(threads),'-crf',str(crf),'-preset',preset,'-profile:v','high','-level:v','5.1',
         '-x264-params','open-gop=0:keyint=72:min-keyint=6:ref=4:bframes=3:b-adapt=1:rc-lookahead=26:vbv-maxrate=180000:vbv-bufsize=180000',
         '-movie_timescale','24000','-video_track_timescale','24000','-movflags','+faststart',str(path)]
    return subprocess.Popen(cmd,stdin=subprocess.PIPE,creationflags=getattr(subprocess,'BELOW_NORMAL_PRIORITY_CLASS',0)|getattr(subprocess,'CREATE_NO_WINDOW',0))
def send(pipe,img):
    assert img.shape==(2160,3840,3) and img.dtype==np.uint8
    pipe.stdin.write(memoryview(np.ascontiguousarray(img)))
def closepipe(pipe):
    if not pipe.stdin.closed:pipe.stdin.close()
    if pipe.wait()!=0:raise RuntimeError('Video encoding error')
def make(seg):
    if not seg.ready():return False
    if shutil.disk_usage(ROOT).free<8*1024**3:raise OSError('Project disk capacity')
    report('BEGIN',seg.id,seg.length);t0=time.monotonic()
    init();frames=[];refs=[];ts=[]
    paint=None
    if seg.label=='eng':
        from gold_score import burn
        paint=burn
    out=seg.packet;staging=out.with_suffix('.stage.mp4')
    pipe=openpipe(staging)
    try:
        with ThreadPoolExecutor(2) as pool:
            for i,(img,row) in zip(seg.frames(),pool.map(lambda k:load_frame(k,seg.verse),seg.frames(),buffersize=3)):
                if i%60==0:report('GRADE',seg.id,i)
                if paint:paint(img,i)
                refs.append(thumb(img));frames.append(row)
                ts.append((i,FILES[seg.verse][i].stat().st_mtime_ns))
                send(pipe,img)
    finally:closepipe(pipe)
    info=movie_ok(staging,seg.length)
    packet_check(staging,seg.length)
    staging.replace(out)
    np.save(str(seg.ref),np.array(refs,dtype=np.uint8),allow_pickle=False)
    seconds=round(time.monotonic()-t0,2)
    staged=seg.side.with_suffix('.stage.json')
    writejson(staged,dict(file=out.name,bytes=out.stat().st_size,seconds=seconds,source_resolution=DIM,streams=info['streams'],sha256=hash256(out),timestamps=ts,frames=frames))
    staged.replace(seg.side)
    report('GRADED',seg.id,round(seg.length/seconds,2),'fps',round(out.stat().st_size/1048576,2),'MiB')
    return True
def concat_list(path,items):
    lines=['ffconcat version 1.0'];n=0
    for p,count in items:
        assert p.is_file() and count>0
        lines.append("file '"+p.resolve().as_posix().replace("'","'\\''")+"'")
        lines.append(f'duration {(round(1e6*(n+count)/FPS)-round(1e6*n/FPS))/1e6:.6f}')
        n+=count
    path.write_text('\n'.join(lines)+'\n',encoding='utf8')
    return n
def join(name,items,audio,out,title,chapter=None):
    playlist=CACHE/(name+'.ffconcat')
    n=concat_list(playlist,items)
    temp=out.with_suffix('.stage.mp4')
    extra=['-f','ffmetadata','-i',str(chapter)] if chapter else []
    chapters=['-map_chapters','2'] if chapter else []
    cmd=[ff,'-hide_banner','-nostdin','-v','warning','-xerror','-y','-f','concat','-safe','0','-i',str(playlist),'-i',str(audio),*extra,
         '-map','0:v:0','-map','1:a:0',*chapters,'-map_metadata',('2' if chapter else '-1'),'-c:v','copy',
         '-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','320k','-ar','44100','-ac','2',
         '-movie_timescale','24000','-video_track_timescale','24000','-metadata','title='+title,'-metadata',('artist=Coldplay' if name in ('clean','fly','eng','feature','foyer') else 'artist=The Last Gold Brick'),'-metadata','comment=The Last Gold Brick | Blender | 3840 x 2160 | 24 fps','-movflags','+faststart',str(temp)]
    subprocess.run(cmd,check=True)
    stats=movie_ok(temp,n)
    assert tagged709(stats)
    pk=packet_check(temp,n)
    assert abs(float(stats['streams'][1]['duration'])-n/24)<.05,stats
    temp.replace(out)
    writejson(QC/(out.stem+'.container.json'),dict(streams=stats,packets=pk,sha256=hash256(out),items=[(p.name,c) for p,c in items]))
    report('ASSEMBLED',out.name,n,out.stat().st_size)
def tagged709(stats):
    v=stats['streams'][0]
    return all(v.get(q)=='bt709' for q in ('color_primaries','color_transfer','color_space'))
def master(mode):
    if mode=='eng':
        from gold_score import TRACK
        out=TRACK;name='英文歌词版'
    else:
        out=MASTERS[int(mode=='clean')];name='飞字版' if mode=='fly' else '无字版'
    parts=list(cuts(mode))
    assert all(p.finished() for p in parts) and sum(p.length for p in parts)==END
    note=QC/(out.stem+'.container.json')
    if out.is_file() and note.is_file() and min(out.stat().st_mtime_ns,note.stat().st_mtime_ns)>max(x.side.stat().st_mtime_ns for x in parts):
        if tagged709(outputinfo(out)):return
    join(mode,[(p.packet,p.length) for p in parts],MUSIC,out,'Viva La Vida | 最后一块金砖 · 原生 4K · '+name)
def encode(modes,follow=0):
    jobs=batch(*modes)
    report('QUEUE',len(jobs),modes)
    while True:
        progress=False
        for p in jobs:
            if p.finished():continue
            if modes==['eng'] and follow and p.label!='eng':continue
            if p.ready():
                make(p);progress=True
        pending=[]
        for name in modes:
            if all(p.finished() for p in cuts(name)):master(name)
            else:pending.append(name)
        if not pending:break
        if not follow:break
        import psutil
        if not psutil.pid_exists(follow):raise RuntimeError('Render queue ended. Check pending cuts: '+str(pending))
        if not progress:time.sleep(42)
    report('CLOSED',len([p for p in jobs if p.finished()]),'of',len(jobs))
if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--follow',type=int,default=0);ap.add_argument('names',nargs='*',default=['fly','clean'])
    opts=ap.parse_args()
    encode(opts.names,opts.follow)

