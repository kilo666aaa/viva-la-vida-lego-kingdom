"""Check both deliverables byte-for-byte and play every coded frame through the decoder."""
from pathlib import Path
import sys,json,subprocess,hashlib,wave,os,collections,re,csv,math,time
import numpy as np,cv2
from cut import ff,probe
from gate_casting import loudness
R=Path(__file__).resolve().parents[1];W=R/'work'/'atelier'
O=R/'deliver'/'幕后花絮'/'抖音成片';D=R/'deliver'/'幕后花絮'/'制作资料'/'拆镜现场'
Q=D/'交付核查';Q.mkdir(exist_ok=True)
M=D/'配乐与音效'/'00-镜头之外-混音.wav';N=1152
def call(cmd):
    return subprocess.check_output(list(map(str,cmd)))
def ffc(*argv):return call([ff,'-nostdin','-loglevel','error','-xerror',*argv])
def stats(p,mode):
    d={'info':['-show_format','-show_streams'],'time':['-select_streams','v:0','-show_entries','packet=pts,dts,duration,flags']}[mode]
    return json.loads(call([probe,'-v','error',*d,'-of','json',p]))
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for part in iter(lambda:f.read(4<<20),b''):h.update(part)
    return h.hexdigest()
def pixels(p,v):
    w,h=(72,128) if v else (128,72)
    proc=subprocess.Popen([str(ff),'-nostdin','-v','error','-xerror','-threads','4','-i',str(p),'-map','0:v:0','-an','-filter_threads','2','-vf',f'scale={w}:{h}:flags=area,format=gray','-fps_mode','passthrough','-c:v','rawvideo','-threads','1','-pix_fmt','gray','-f','rawvideo','pipe:1'],stdout=subprocess.PIPE)
    last=None;rows=[];bad=[]
    while True:
        buf=proc.stdout.read(w*h)
        if not buf:break
        assert len(buf)==w*h,('partial decode',len(rows))
        im=np.frombuffer(buf,dtype='uint8').astype('f')
        delta=0 if last is None else float(np.mean(np.abs(last-im)))
        m=float(im.mean());r=float(im.std());i=len(rows)
        if i<1145 and (r<2 or m<4 or m>252):bad.append(i)
        rows.append([i,round(i/24,5),round(m,3),round(r,3),round(delta,4)])
        last=im
    assert proc.wait()==0 and len(rows)==N and not bad,(p,len(rows),bad)
    with (Q/('竖版逐帧.csv' if v else '横版逐帧.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        wri=csv.writer(f);wri.writerow(['帧号从零开始','时间 s','亮度平均值','亮度标准差','相邻帧平均绝对差']);wri.writerows(rows)
    delta=np.array(rows)[:,4];static=[];a=0
    for i,z in enumerate(delta):
        if z>=.1:
            if i-a>5:static.append([a,i-1])
            a=i+1
    assert not static,static
    return {'decoded':len(rows),'black_before_fade':bad,'frozen_sequences':static,'exact_duplicate_count':int(np.sum(delta[1:]==0)),'cuts_by_luma':np.argsort(-delta)[:12].tolist(),'last_mean':rows[-1][2]}
def pcm(path):
    b=ffc('-threads','1','-i',path,'-map','0:a:0','-vn','-ac','2','-ar','48000','-t','48','-f','f32le','pipe:1')
    data=np.frombuffer(b,dtype='<f4').reshape(-1,2)
    assert data.shape==(48*48000,2) and np.isfinite(data).all(),data.shape
    return data
def check(p,v,source):
    met=stats(p,'info');vs=[s for s in met['streams'] if s['codec_type']=='video'];au=[s for s in met['streams'] if s['codec_type']=='audio']
    assert len(vs)==len(au)==1
    video,audio=vs[0],au[0]
    assert video['codec_name']=='h264' and video['pix_fmt']=='yuv420p' and video['color_space']==video['color_transfer']==video['color_primaries']=='bt709'
    assert [video['width'],video['height']]==([1080,1920] if v else [3840,2160])
    assert video['time_base']=='1/24000' and video['r_frame_rate']=='24/1' and int(video['nb_frames'])==N
    assert audio['codec_name']=='aac' and audio['sample_rate']=='48000' and int(audio['channels'])==2
    assert all(abs(float(t['duration'])-48)<.001 and abs(float(t['start_time']))<.0001 for t in (video,audio,met['format']))
    packets=stats(p,'time')['packets'];pts=sorted(int(t['pts']) for t in packets);dts=[int(t['dts']) for t in packets]
    assert pts==list(range(0,N*1000,1000)),[(n,p) for n,p in enumerate(pts) if p!=1000*n][:10]
    assert all(b-a==1000 for a,b in zip(dts,dts[1:]))
    assert all(int(t['duration'])==1000 for t in packets)
    assert all(x in [int(z['pts'])//1000 for z in packets if 'K' in z['flags']] for x in [0,152,350,416,468,612,732,876])
    with p.open('rb') as fp:
        head=fp.read(600000)
        assert 0<head.find(b'moov')<head.find(b'mdat')
    print('Timing OK',p.name,flush=True)
    motion=pixels(p,v)
    print('Playback',p.name,motion,flush=True)
    comp=pcm(p);meter=loudness(p)
    corr=[float(np.corrcoef(comp[:,k],source[:,k])[0,1]) for k in range(2)]
    assert min(corr)>.97 and meter['true_peak_dbfs']<=-.8 and -17.1<meter['lufs']<-13.3,(corr,meter)
    rms=np.sqrt(np.mean(comp.reshape(96,24000,2)**2,axis=(1,2)))
    assert np.min(rms[:-1])>.002 and float(np.max(abs(comp)))<1.
    digest=hashlib.sha256(comp.tobytes()).hexdigest()
    print('Mix',meter,'correlation',corr,flush=True)
    return dict(file=p.name,size=p.stat().st_size,sha256=sha(p),frames=N,seconds=48,frame_rate='24/1',geometry=[video['width'],video['height']],codec='H.264 High, YUV 420p, BT.709',track='AAC 48 kHz stereo',faststart=True,pts_regular=True,video_checks=motion,meter=meter,track_match=corr,pcm_sha256=digest)
def contact(p,v,frames,cols,sz,name):
    sel='+'.join('eq(n\\,%d)'%t for t in frames)
    filt='select='+sel+',scale='+str(sz)+':-2:flags=lanczos,tile='+str(cols)+'x'+str(math.ceil(len(frames)/cols))+':padding=3:margin=3:color=0x07121e'
    ffc('-y','-threads','4','-i',p,'-filter_threads','2','-vf',filt,'-map','0:v','-an','-frames:v','1','-q:v','2',Q/(name+'.jpg'))
def validate():
    music=pcm(M);docs=[]
    for v,glob in [(True,'01-*.mp4'),(False,'02-*.mp4')]:
        p=next(O.glob(glob));docs.append(check(p,v,music))
        f=[0,26,49,78,124,175,229,275,318,343,375,413,448,479,520,556,580,605,628,646,686,750,790,826,859,891,930,971,1044,1120]
        contact(p,v,f,6 if v else 5,248 if v else 424,'01-竖版成片抽查' if v else '02-横版成片抽查')
        contact(p,v,[0,12,25,44,47,48,62,74,86,100,114,121],6 if v else 4,225 if v else 432,'03-开场竖' if v else '04-开场横')
    assert docs[0]['pcm_sha256']==docs[1]['pcm_sha256']
    for pattern,size in [('03-*.jpg',(1620,2160)),('04-*.jpg',(2880,2160))]:
        p=next(O.glob(pattern));a=stats(p,'info')['streams'][0]
        assert (a['width'],a['height'])==size and p.stat().st_size<2*1024**2
        ffc('-i',p,'-frames:v','1','-f','null','-')
        docs.append(dict(file=p.name,size=p.stat().st_size,geometry=size,sha256=sha(p)))
    tx=next(O.glob('05-*.txt'));caption=tx.read_text(encoding='utf-8-sig').splitlines()[1]
    assert len(caption)<=30 and all(k for k in caption)
    docs.append(dict(file=tx.name,sha256=sha(tx),headline=caption,characters=len(caption)))
    (Q/'交付检测.json').write_text(json.dumps(docs,indent=2,ensure_ascii=False),encoding='utf8')
    (Q/'SHA256.txt').write_text('\n'.join(r['sha256']+'  '+r['file'] for r in docs)+'\n',encoding='utf8')
    print('ALL CHECKS PASSED',flush=True)
if __name__=='__main__':validate()
