"""Compare the HD screening to the completed native film, without scaling the latter in delivery.
All frame numbers are presentation order, not coded order.
"""
from screening_hd import FINAL,FOLDER,PROOF,MEDIA,verifychapters
from audit_cut import *
def compare(partial=False):
    rep=readjson(PROOF/'放映版画面与声音.json')
    hd=readjson(PROOF/'放映版底片清单.json')
    assert rep['frames']==len(hd)==TOTAL and rep['audio_master']==hash256(MEDIA)
    names=rep['clip_sources']
    assert names[:3]==['start','spell','jump'] and names[-2].startswith('ending') and names[-1]=='signet'
    rows=[];sub=[];identical=0
    def verify(tag,src,a,b,refs):
        nonlocal identical
        roll=src.with_suffix('.npy')
        if partial and not roll.exists():return
        cutscreen=np.load(str(roll),mmap_mode='r')
        assert cutscreen.shape==(b-a+1,144,256) and len(refs)==b-a+1
        versions=np.load(str(FOLDER/(tag+'.npy')),mmap_mode='r')
        if tag=='spell':cutscreen=cutscreen[:INTRO_B-N_CALL]
        if tag=='jump':cutscreen=cutscreen[INTRO_B-N_CALL:]
        assert versions.shape==cutscreen.shape
        first=a+({'spell':0,'jump':INTRO_B-N_CALL}.get(tag,0))
        diffs=[]
        for i,(img,r) in enumerate(zip(cutscreen,versions,strict=True)):
            frame=first+i; new=refs[frame-a]
            early=hd[frame-1]
            assert len(new)==len(early)
            for left,right in zip(early,new,strict=True):
                path,digest=left[:2]
                if isinstance(right[0],int):alt,orig=right[1],right[3]
                else:alt,orig=right[:2]
                if path==alt:assert digest==orig,(frame,path)
                else:
                    assert path.startswith(('renders/','lyric_renders/'))
                    assert alt.startswith('work/large_format/')
                    assert path.split('/')[-2:]==alt.split('/')[-2:],(frame,path,alt)
            same=early[0][0].startswith('work/')
            identical+=int(same)
            val=float(cv2.absdiff(img,r).mean())
            diffs.append(val)
            rows.append([frame,tag,int(same),round(val,6)])
        sub.append(dict(label=tag,first=first,last=first+len(diffs)-1,avg=round(float(np.mean(diffs)),6),
                        highest=round(max(diffs),5),worst_frame=first+int(np.argmax(diffs))))
    def head(tag,roll,a,b):
        p=W/(roll+'.mp4')
        if partial and not p.is_file():return
        refs=readjson(p.with_suffix('.json'))['frames']
        assert [v[0] for v in refs]==list(range(a-(N_HEAD+END if roll=='epilogue' else SIGNAL_AT if roll=='signet' else 0),b-(N_HEAD+END if roll=='epilogue' else SIGNAL_AT if roll=='signet' else 0)+1))
        verify(tag,p,a,b,[v[1] for v in refs])
    head('start','welcome',1,N_CALL)
    head('spell','workshop',N_CALL+1,N_HEAD)
    head('jump','workshop',N_CALL+1,N_HEAD)
    for tag,s in zip(names[3:-2],cuts('fly'),strict=True):
        if partial and not s.finished():continue
        assert s.finished() and tag.startswith(s.id+'_')
        verify(tag,s.packet,s.a+N_HEAD,s.b+N_HEAD,[[v] for v in readjson(s.side)['frames']])
    head(names[-2],'epilogue',N_HEAD+END+1,SIGNAL_AT)
    head(names[-1],'signet',SIGNAL_AT+1,TOTAL)
    peak=max(rows,key=lambda v:v[-1])
    report('CROSS CHECK',len(rows),'frames,',identical,'original images retained. Highest brightness error at',peak)
    if partial:return
    assert [r[0]for r in rows]==list(range(1,TOTAL+1)) and identical==rep['sizes']['UHD']
    assert len(sub)==len(names)==50 and peak[-1]<6.0,peak
    assert rep['sha256']==hash256(FINAL)
    film=readjson(QC/(FILM.stem+'.review.json'));assert film['sha256']==hash256(FILM)
    original=original_sound.payload(FINAL,'0:a:0','copy')
    assert original==original_sound.payload(FILM,'0:a:0','copy')
    ci=verifychapters(FINAL);ck=verifychapters(FILM)
    assert len(ci)==len(ck)==21
    result=dict(screening=rep['sha256'],native=film['sha256'],aligned_video_frames=TOTAL,matching_chapters=21,
                same_aac_sha256=original,matching_original=identical,rerendered_native=TOTAL-identical,
                diagnostic_thumbnail=[256,144],avg_diff=round(float(np.mean([z[-1]for z in rows])),6),
                max_diff=peak[-1],worst_frame=peak[0],segments=sub)
    writejson(QC/'放映版与原生电影对应.json',result)
    report('SAME EDIT AND AAC',TOTAL,original)
if __name__=='__main__':compare('--probe' in sys.argv)
