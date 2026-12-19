"""Audit the final multiplex. Sample every frame and compare the decoded audio with the uncut original."""
import sys,subprocess,hashlib,json
from pathlib import Path
import csv
from cut import ff,probe,home,track,frames
import numpy as np
import cv2
def hash256(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest().upper()
def pcm(p):
    return np.frombuffer(subprocess.check_output([ff,'-v','error','-nostdin','-xerror','-i',str(p),'-map','0:a:0','-ac','1','-ar','22050','-f','f32le','pipe:1']),dtype='<f4')
def check(p,start=1,end=5795):
    p=Path(p)
    assert p.is_file()
    base=p.with_suffix('')
    shots=frames()
    markers={}
    for d in set(q.parent.name for k,q in shots.items() if start<=k<=end):
        doc=json.loads((home/'shots'/(d+'.json')).read_text(encoding='utf8'))
        for cut in doc['camera_keys']:markers[cut['at']]=cut['name']
    info=json.loads(subprocess.check_output([probe,'-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,duration,sample_rate,channels,start_time,pix_fmt,color_space:format=duration,size,bit_rate','-of','json',str(p)]))
    movie=info['streams'][0]
    assert (int(movie['nb_frames']),movie['width'],movie['height'],movie['r_frame_rate'])==(end-start+1,1920,1080,'24/1')
    assert abs(float(info['streams'][1]['duration'])-float(movie['duration']))<.05
    cmd=[ff,'-loglevel','error','-nostdin','-xerror','-i',str(p),'-map','0:v:0','-vf','scale=256:144:flags=area,format=gray','-pix_fmt','gray','-f','rawvideo','pipe:1']
    proc=subprocess.Popen(cmd,stdout=subprocess.PIPE,bufsize=1048576)
    fr=start-1;prev=None;rows=[]
    while True:
        buf=proc.stdout.read(256*144)
        if not buf:break
        fr+=1
        a=np.frombuffer(buf,np.uint8).reshape(144,256)
        mad=-1. if prev is None else cv2.absdiff(prev,a).mean()
        prev=a.copy()
        rows.append([fr,round((fr-1)/24,5),round(float(a.mean()),3),round(float(a.std()),3),round(float(mad),4),markers.get(fr,''),shots[fr].parent.name])
    assert proc.wait()==0 and fr==end,(fr,end)
    with base.with_suffix('.frames.csv').open('w',encoding='utf-8-sig',newline='') as out:
        csv.writer(out).writerows([['Frame','Seconds','Luma','Contrast','MeanAbsDiff','Camera marker','Chapter']]+rows)
    core=[r for r in rows if r[0]<5749 and r[0]>6 and r[0]!=start]
    txt=[r for r in core if r[2]<3.1 or r[3]<1.61]
    sudden=[r for r in core if r[4]>22 and not r[5]]
    duplicates=[r for r in core if r[4]<.008]
    held=[];first=None
    for r in rows:
        if r[4]>=0 and r[4]<.119 and r[0]<5749:
            if first is None:first=r[0]
        else:
            if first is not None and r[0]-first>=5:held.append([first,r[0]-1])
            first=None
    print('Decoded',fr,'markers',len(markers),'dark',len(txt),'non-marker delta>22',len(sudden),'duplicates',len(duplicates),'holds',held,flush=True)
    print('Highest differences away from cut markers',sorted([r for r in core if not r[5]],key=lambda r:-r[4])[:12],flush=True)
    a=pcm(track);b=pcm(p);sr=22050
    startpts=int(round((start-1)/24*sr));a=a[startpts:startpts+len(b)]
    checks=[]
    for t in np.linspace(.712,len(a)/sr-2.53,13):
        i=int(t*sr);l=round(1.76*sr);w=2997
        x=np.ascontiguousarray(a[i:i+l]);y=np.ascontiguousarray(b[i-w:i+l+w])
        result=cv2.matchTemplate(y.reshape(1,-1),x.reshape(1,-1),cv2.TM_CCOEFF_NORMED).ravel()
        offset=int(result.argmax())-w
        checks.append(dict(at_seconds=round(float(t),3),lag_samples_at_22050=offset,lag_ms=round(1000*offset/sr,5),correlation=round(float(result.max()),6)))
    print('Audio compare',checks[0],checks[-1],flush=True)
    meta=dict(file=p.name,sha256=hash256(p),music_source_sha256=hash256(track),streams=info,decoded_first_frame=start,decoded_last_frame=fr,frame_count=len(rows),camera_markers=len(markers),end_fade_after_frame=5748,blank_frames_before_fade=txt,repeated_frames_before_fade=duplicates,near_still_runs=held,off_marker_differences_over_22=sudden,motion_median=float(np.median([r[4] for r in core if not r[5]])),audio_comparison=checks)
    base.with_suffix('.audit.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf8')
    return meta
if __name__=='__main__':check(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))

