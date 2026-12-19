"""Inspect the red jewel across the *decoded* 22 s join.
All measures refer to a 640 x 360 diagnostic scan. Retain original image and
the film time base. The thumbnail and the markers are never put in the edit.
"""
from cinema import *
from uhd_guide import contact
from audit_cut import pcm44,alignment
def inspect(path,output):
    stats=outputinfo(path)
    n=int(stats['streams'][0]['nb_frames'])
    assert n>=550
    width,height=[stats['streams'][0][key] for key in ('width','height')]
    args=[ff,'-nostdin','-xerror','-v','error','-ss',str(402/24),'-threads','3','-filter_threads','1','-i',str(path),
          '-map','0:v:0','-an','-vf','scale=640:360:flags=area:in_color_matrix=bt709,format=bgr24','-frames:v','142','-fps_mode','passthrough','-threads:v','1','-f','rawvideo','-pix_fmt','bgr24','pipe:1']
    frames=np.frombuffer(subprocess.check_output(args),np.uint8).reshape(-1,360,640,3)
    assert len(frames)==142
    def img(f):return frames[f-403]
    def jewel(f):
        h,s,v=cv2.split(cv2.cvtColor(img(f),cv2.COLOR_BGR2HSV))
        m=((h<=8)|(h>=171))&(s>120)&(v>28)
        n,labels,stats,cent=cv2.connectedComponentsWithStats(m.astype(np.uint8))
        cand=[(int(area),c.tolist(),[int(w),int(h)])for (x,y,w,h,area),c in zip(stats[1:],cent[1:]) if area>340 and 300<c[0]<490 and 139<c[1]<275]
        assert cand,(f,stats[:10])
        a,p,dim=max(cand)
        return dict(frame=f,ruby_px=a,center=[round(v,2) for v in p],w_h=dim,mean_luma=round(float(thumb(img(f)).mean()),3))
    track=[jewel(i)for i in range(524,535)]
    u,v=track[4:6]
    assert (u['frame'],v['frame'])==(528,529)
    d=float(np.linalg.norm(np.subtract(u['center'],v['center'])))
    ratio=v['ruby_px']/u['ruby_px']
    voice=pcm44(INFO/'片头片尾声音'/'overture_final.wav')
    excerpt=pcm44(path)[:44100*29]
    song=pcm44(MUSIC)[:44100*7]
    dialogue=alignment(voice,excerpt)
    air=alignment(song,excerpt,970200)
    cut=970200
    lead=excerpt[cut-4800:cut-1324]
    actualrms=round(float(np.sqrt(np.mean(lead**2))),8)
    data=dict(name=path.name,actual_dimensions=[width,height],fps=24,proof_dimensions=[640,360],
        origin='Top left. Distance is between the centroids of the dominant red region within the frame-specific window.',
        handover=[528,529],distance_px_640=round(d,3),percent_of_width=round(d/640*100,3),area_ratio=round(ratio,4),track=track,
        intro_peak_alignment=dialogue,song_alignment=air,quiet_pre_roll_rms=actualrms,source_hash=hash256(path))
    output.mkdir(parents=True,exist_ok=True)
    writejson(output/'穿门与第一拍.json',data)
    ids=[409,410,413,418,424,435,441,446,451,454,455,459,465,475,484,494,501,510,516,521,525,528,529,534]
    contact([img(i) for i in ids],ids,ROOT/'work/check_4k'/('jump_'+str(width)+'.jpg'),4,296)
    print('MATCH',width,'x',height,u,v,'shift',d,'area',ratio,'pre-music',actualrms,'sync',dialogue['max_abs_delay_samples'],air['max_abs_delay_samples'])
    assert d<.018*640 and .85<ratio<1.32
    assert abs(u['mean_luma']-v['mean_luma'])<16
    assert actualrms<.001
    for p in [dialogue,air]:assert p['max_abs_delay_samples']<8 and p['min_correlation']>.954
if __name__=='__main__':
    if 'hd' in sys.argv:
        from screening_hd import FINAL,PROOF
        inspect(FINAL,PROOF)
    elif 'preview' in sys.argv:inspect(FOREWORD,QC/'片头复检')
    else:inspect(FILM,QC)
