"""Match the saved edit and optional long-take proof frames to their sources, plus compare both finished streams."""
import numpy as np,cv2,subprocess,json
from pathlib import Path
from book import END,ROOT,CHECK,OUT,MUSIC,BRANCHES,reels
from cut import frames,ff
from verify import pcm
from original_sound import payload
folder=ROOT/'work'/'editor_check'
def read(p):
    return cv2.imdecode(np.fromfile(str(p),np.uint8),cv2.IMREAD_COLOR)
def decode(p,f):
    raw=subprocess.check_output([ff,'-v','error','-nostdin','-xerror','-ss',f'{(f-1)/24:.8f}','-threads','5','-i',str(p),'-an','-frames:v','1','-pix_fmt','bgr24','-f','rawvideo','pipe:1'])
    return np.frombuffer(raw,np.uint8).reshape(1080,1920,3)
def measure(a,b):
    err=cv2.absdiff(a,b)
    gray=lambda a:cv2.cvtColor(cv2.resize(a,(480,270),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
    y,x=gray(a),gray(b)
    return {'mean_rgb_difference':round(float(err.mean()),6),'mean_luma_difference':round(float(cv2.absdiff(y,x).mean()),6),'peak_rgb_difference':int(err.max()),'luma_correlation':round(float(cv2.matchTemplate(x,y,cv2.TM_CCOEFF_NORMED)[0,0]),7)}
def stills():
    fs={'clean':frames(False),'verse':frames(True)}
    ms={'clean':OUT/BRANCHES[1],'verse':OUT/BRANCHES[0]}
    comparisons={}
    for p in sorted(folder.glob('*.png')):
        if not p.name.startswith(('cut_','raw_','coda_')):continue
        stem=p.stem.split('_');f=int(stem[-1]);ver=stem[1] if len(stem)>2 else 'clean'
        src=decode(ms[ver],f) if stem[0]=='cut' else read(fs[ver][f])
        result=measure(src,read(p))
        comparisons[p.stem]=result
        print(p.stem,list(result.values()),flush=True)
    assert len(comparisons)>=24
    a=pcm(MUSIC);b=pcm(folder/'vse_mix.flac');offsets=[]
    for sec in [.72,27.3,84.1,114.3,200.35,238.8]:
        i=round(sec*22050);h=44100;w=3000
        corr=cv2.matchTemplate(b[i-w:i+h+w].reshape(1,-1),a[i:i+h].reshape(1,-1),cv2.TM_CCOEFF_NORMED).ravel()
        offsets.append([sec,int(corr.argmax()-w),round(float(corr.max()),7)])
    print('Edit audio',offsets,flush=True)
    doc={'samples':comparisons,'edit_audio_lag_samples_22050':offsets}
    (CHECK/'剪辑与三维回渲比对.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2),encoding='utf8')
    assert all(abs(r[1])<=1 for r in offsets)
    assert all(x['mean_luma_difference']<3 and x['luma_correlation']>.99 for x in comparisons.values())
def decoded_frames(p):
    cmd=[ff,'-v','error','-nostdin','-xerror','-threads','5','-i',str(p),'-map','0:v:0','-vf','scale=384:216:flags=area,format=gray','-pix_fmt','gray','-f','rawvideo','pipe:1']
    proc=subprocess.Popen(cmd,stdout=subprocess.PIPE,bufsize=1048576)
    while True:
        data=proc.stdout.read(384*216)
        if not data:break
        yield np.frombuffer(data,np.uint8).reshape(216,384)
    assert proc.wait()==0
def films():
    hash0,hash1=[payload(OUT/n,'0:a:0','copy') for n in BRANCHES]
    assert hash0==hash1
    masks=np.zeros(END+1,np.int32);sheets=list(reels(True))
    for i,k in enumerate(sheets,1):
        masks[k['a']:k['b']+1]=i
    peaks=[];lumas=[];errors=[]
    for f,(a,b) in enumerate(zip(*(decoded_frames(OUT/n) for n in BRANCHES),strict=True),1):
        delta=cv2.absdiff(a,b)
        peaks.append(int(delta.max()));lumas.append(float(delta.mean()))
        if masks[f]==0 and lumas[-1]>2:errors.append([f,lumas[-1]])
    assert f==END
    def series(idx):
        a=np.asarray(lumas)[masks[1:]==idx]
        return {'frames':len(a),'average_luma_difference':round(float(a.mean()),6),'largest_luma_difference':round(float(a.max()),6),'peak_position':int(np.argmax(np.array(lumas)*(masks[1:]==idx))+1)}
    docs={k['code']:series(i) for i,k in enumerate(sheets,1)}
    other=series(0)
    doc={'matching_mp4_aac_streams_sha256':hash0,'all_frames_one_version':f,'outside_of_cues':other,'alternate_segments':docs,'offcue_difference_gt_2':errors}
    print('BOTH RELEASES',doc,flush=True)
    (CHECK/'两版逐帧比对.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2),encoding='utf8')
    assert not errors and other['frames']==5194 and len(docs)==8
    assert all(x['largest_luma_difference']>.65 for x in docs.values())
if __name__=='__main__':
    stills()
    films()

