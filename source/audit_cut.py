"""Decodes every delivered frame, measures it against its 709 camera reference and correlates the audio.
Playback frames are numbered from 1. Size/PTS and source correspondence are separate tests.
"""
import sys,subprocess,json,csv,os
from pathlib import Path
from cinema import *
from collections import defaultdict
TEST_AUDIO=44100
def program(key):
    def wr(a,b,c=None):return (W/(a+'.npy'),b,c or a)
    def pieces(mode):return [(q.ref,q.length,q.id) for q in cuts(mode)]
    def one(a,n):return [wr(a,n)]
    calls=one('welcome',N_CALL)
    h=calls+[wr('workshop',N_HEAD-N_CALL)]
    sig=one('signet',N_SIGN)
    tail=one('epilogue',N_TAIL)+sig
    if key in ('clean','fly','eng'):return {'fly':MASTERS[0],'clean':MASTERS[1],'eng':TRACK}[key],pieces(key),MUSIC
    if key=='feature':return FILM,h+pieces('fly')+tail,W/'assembled_signed.wav'
    if key=='welcome':return EARLY,calls,W/'welcome.wav'
    if key=='prologue':return PREVIEW,h,INFO/'片头片尾声音'/'overture_final.wav'
    if key=='foyer':return FOREWORD,h+pieces('fly')[:len(movement_rolls())],W/'foyer_short.wav'
    if key=='tail':return LOOK/'03-下一块积木-电影尾声-原生4K.mp4',tail,W/'epilogue_signed.wav'
    if key=='signet':return SIGN_PRINT,sig,SIGN_SOUND
    if key=='signature':return SIGN_CLIP,one('question',SIGN_PREFIX)+sig,W/'question_signed.wav'
    raise ValueError(key)
def pcm44(p):
    cmd=[ff,'-v','error','-xerror','-nostdin','-threads','2','-i',str(p),'-map','0:a:0','-vn','-ar',str(TEST_AUDIO),'-ac','1','-f','f32le','pipe:1']
    return np.frombuffer(subprocess.check_output(cmd),dtype='<f4')
def alignment(src,dst,offset=0):
    sr=TEST_AUDIO;n=min(len(src),len(dst)-offset)
    times=sorted(set([.11,.29,1.12,1.76,2.56,3.14,5.09,8.17,12.457,n/sr-1.21,n/sr-.76]+[4.9+i*13.327 for i in range(26)]))
    results=[]
    for t in times:
        start=round(t*sr);end=min(n,start+round(.659*sr))
        if not 0<=start<=n-round(.286*sr):continue
        a=max(0,start+offset-round(sr*.27));b=min(len(dst),end+offset+round(sr*.27))
        if b-a<end-start:continue
        target=src[start:end]
        if np.std(target)<.001:continue
        search=dst[a:b]
        arr=cv2.matchTemplate(search.reshape(1,-1),target.reshape(1,-1),cv2.TM_CCOEFF_NORMED)
        pos=int(arr.argmax());val=float(arr[0,pos])
        results.append([round(t,5),pos+a-start-offset,round(val,7)])
    assert results and len(results)>min(10.,n/sr/2),results
    return dict(reference_duration=len(src)/sr,sample_rate=sr,offset_samples=offset,decoded_samples=len(dst),matched_intervals=len(results),max_abs_delay_samples=max(abs(r[1]) for r in results),min_correlation=min(r[2] for r in results),seconds_samples_correlation=results)
def audioaudit(key,path,src):
    orig=pcm44(src);record=pcm44(path)
    snap=alignment(orig,record)
    if key in ('feature','foyer'):
        music=pcm44(MUSIC)
        if key=='foyer':music=music[:round((FIRST_MOVEMENT/FPS-.5)*TEST_AUDIO)]
        body=alignment(music,record,TEST_AUDIO*N_HEAD//FPS)
        snap['song']=body
    return snap
def read_image(pipe,n):
    first=pipe.stdout.read(n)
    if not first:return b''
    raw=first
    while len(raw)<n:
        data=pipe.stdout.read(n-len(raw))
        if not data:break
        raw+=data
    return raw
def scan(key,path,playlist):
    n=sum(q[1] for q in playlist)
    # Retain native Y' until reduction. 16-235 in the coded stream vs full-range RGB source in the reference.
    gray='scale=256:144:flags=area:in_range=tv:out_range=tv:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p,extractplanes=y'
    args=[ff,'-v','error','-nostdin','-xerror','-threads',os.getenv('AUDIT_THREADS','4'),'-filter_threads','1','-i',str(path),
          '-map','0:v:0','-an','-vf',gray,'-fps_mode','passthrough','-c:v','rawvideo','-threads:v','1','-pix_fmt','gray','-f','rawvideo','pipe:1']
    p=subprocess.Popen(args,stdout=subprocess.PIPE)
    total=0;last=None;r_last=None;meta=[];t=time.monotonic()
    try:
        for src,count,tag in playlist:
            thumb=np.load(str(src),mmap_mode='r')
            assert thumb.shape==(count,144,256),(src,count,thumb.shape)
            for i,ref in enumerate(thumb):
                raw=read_image(p,144*256)
                assert len(raw)==144*256,(key,total+1,len(raw))
                im=np.frombuffer(raw,np.uint8).reshape(144,256)
                observed=np.clip((im.astype(np.float32)-16.)*(255/219.),0,255)
                r=np.float32(ref)
                if last is None:delta=motion=0.;duplicate=locked=0
                else:
                    delta=np.abs(observed-last).mean()
                    motion=np.abs(r-r_last).mean()
                    duplicate=int(np.array_equal(last,observed));locked=int(np.array_equal(r,r_last))
                error=float(np.abs(observed-r).mean())
                total+=1
                meta.append([total,tag,round(float(observed.mean()),4),round(float(observed.std()),4),round(error,5),round(float(delta),5),round(float(motion),5),duplicate,locked])
                if total%720==0:report('DECODE',key,total,n,round(total/(time.monotonic()-t),2),'fps')
                last=observed;r_last=r
        assert not p.stdout.read(1),'extra decoded image beyond last frame'
        assert p.wait()==0
    finally:
        if p.poll() is None:p.terminate();p.wait()
        p.stdout.close()
    assert total==n
    with (QC/(path.stem+'.frames.csv')).open('w',newline='',encoding='utf-8-sig') as f:
        wr=csv.writer(f);wr.writerow(['帧','段','亮度均值','亮度标准差','与源帧的平均绝对亮度差','前后帧变化','源文件前后帧变化','重复帧','源帧相同'])
        wr.writerows(meta)
    err=[m[4] for m in meta]
    pairs=[m[0] for m in meta if m[7]]
    return dict(decoded_frames=total,avg_diff=round(float(np.mean(err)),4),p99_diff=round(float(np.quantile(err,.99)),5),max_diff=max(err),worst_frame=1+int(np.argmax(err)),black=[m[0] for m in meta if m[2]<.8 and m[3]<1.3],identical_decoded_pairs=pairs,identical_source_pairs=[m[0] for m in meta if m[8]],lost_motion=[m[0] for m in meta if m[7] and m[6]>.7],largest_cuts=[(m[0],m[5]) for m in sorted(meta,key=lambda r:-r[5])[:12]])
def audit(key):
    m,seq,src=program(key);n=sum(z[1] for z in seq)
    report('VERIFY',m.name,n)
    meta=movie_ok(m,n);pk=packet_check(m,n)
    sound=meta['streams'][1]
    assert sound['codec_name']=='aac' and int(sound['sample_rate'])==44100 and sound['channels']==2
    assert abs(float(sound['duration'])-n/24)<.051
    ledger=readjson(QC/(m.stem+'.container.json'))
    digest=hash256(m)
    assert ledger['sha256']==digest and ledger['packets']['packets']==n
    scan1=scan(key,m,seq)
    a=audioaudit(key,m,src)
    data=dict(name=m.name,sha256=digest,video=meta['streams'][0],audio=sound,packets=pk,scan=scan1,sync=a)
    writejson(QC/(m.stem+'.review.json'),data)
    report('CHECK',key,n,scan1,'SOUND',a['min_correlation'],a['max_abs_delay_samples'])
    assert scan1['avg_diff']<1.45 and scan1['max_diff']<2.80 and not scan1['lost_motion'],scan1
    for d in ([a,a['song']] if 'song' in a else [a]):
        assert d['max_abs_delay_samples']<11 and d['min_correlation']>.954,d
    report('AUDITED',key,n,'monotonic pts, all frames and audio')
    return data
if __name__=='__main__':
    for mode in sys.argv[1:] or ['fly','clean','eng','feature']:audit(mode)

