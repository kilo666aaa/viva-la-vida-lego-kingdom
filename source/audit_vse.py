"""Independently compare rendered Blender editorial frames with the matching original media.
All color comparisons start from the decoded full image. The movie uses 4:2:0 chroma, so
use Y' and record the RGB loss separately to accommodate differences in chroma siting.
"""
from audit_cut import program,alignment,pcm44
from cinema import *
from english_cues import SCORE
from functools import lru_cache
folder=ROOT/'work'/'check_4k'
def project_source(idx,ch,at):
    pos=at-N_HEAD if idx==1 else at
    if not 1<=pos<=END:
        assert idx==1
        return FILM,at
    verse=ch==3 and any(a<=pos<=b for a,b in VARS.values())
    if idx==3:
        assert ch in (2,3)
        return FILES[verse][pos],pos
    if ch==4 and any(q.a<=pos<=q.b for q in SCORE):return TRACK,pos
    return MASTERS[0 if verse else 1],pos
def decoded(p,at):
    if p.suffix=='.png':return rawfile(p)[0]
    out=subprocess.check_output([ff,'-v','error','-xerror','-nostdin','-ss','%.9f'%((at-1)/24),'-threads','3',
        '-i',str(p),'-map','0:v:0','-an','-frames:v','1','-filter_threads','1','-vf',
        'scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=bgr24','-threads','1','-f','rawvideo','pipe:1'])
    return np.frombuffer(out,np.uint8).reshape(2160,3840,3)
def compare(p,idx,ch,at):
    orig,n=project_source(idx,ch,at)
    v=rawfile(p)[0];src=decoded(orig,n)
    y=lambda x:cv2.transform(x,np.array([[.0722,.7152,.2126]],np.float32))
    d=cv2.absdiff(y(v),y(src))
    rgb=cv2.mean(cv2.absdiff(v,src))[:3]
    mae=float(d.mean());p99=float(np.partition(d.reshape(-1),int(d.size*.99))[int(d.size*.99)])
    result=dict(still=p.name,source=orig.relative_to(ROOT).as_posix(),frame=n,channel=ch,mean_luma_error=round(mae,4),
        mean_bgr_error=[round(t,4) for t in rgb],luma_p99=p99,sha256=hash256(p))
    report('COMPARE',p.name,orig.name,n,round(mae,4),p99)
    # For an ungraded image strip the expected error is zero.
    assert mae<(0.51 if idx==3 else 2.35) and p99<=(2 if idx==3 else 7) and max(rgb)<3.72,result
    return result
def stereo16(p):
    z=subprocess.check_output([ff,'-v','error','-xerror','-nostdin','-i',str(p),'-map','0:a:0','-vn',
        '-ac','2','-ar','44100','-f','s16le','pipe:1'])
    return np.frombuffer(z,dtype='<i2').reshape(-1,2)
def mixcheck(idx,p):
    src=pcm44(W/'assembled_signed.wav' if idx==1 else MUSIC)
    dst=pcm44(p)
    info=alignment(src,dst)
    info['samples_overhang']=len(dst)-len(src)
    if idx==1:info['song']=alignment(pcm44(MUSIC),dst,int(44100*N_HEAD/FPS))
    for audit in [info]+([info['song']] if idx==1 else []):
        report('VSE AUDIO',p.name,audit['max_abs_delay_samples'],audit['min_correlation'],info['samples_overhang'])
        assert audit['max_abs_delay_samples']<12 and audit['min_correlation']>.985,audit
    # Movie boundaries are rounded to the next whole frame.
    assert abs(info['samples_overhang'])<1900
    song=stereo16(MUSIC);audio=stereo16(p)
    section=info['song'] if idx==1 else info
    actual=section['offset_samples']+int(round(np.median([r[1] for r in section['seconds_samples_correlation']])))
    body=audio[actual:actual+len(song)]
    assert body.shape==song.shape
    info['flac_sample_count']=len(song)
    info['actual_song_start']=actual
    info['stereo_identical']=bool(np.array_equal(body,song))
    info['pcm_sha256']=hashlib.sha256(body).hexdigest()
    report('STEREO ALIGNMENT',actual,info['stereo_identical'],len(song))
    assert info['stereo_identical']
    return info
def run():
    films=readjson(QC/'剪辑工程复开.json')
    assert len(films)==3
    results=[]
    for idx,item in enumerate(films,1):
        info=dict(name=item['scene'],frames=item['frames'],checked_sources=item['checked_sources'])
        comparisons=[compare(folder/name,idx,ch,at) for name,ch,at in item['stills']]
        assert len(comparisons)=={1:30,2:8,3:4}[idx]
        if idx<3:info['mix']=mixcheck(idx,folder/f's{idx}_mix.flac')
        info['renders']=comparisons;results.append(info)
    writejson(QC/'剪辑工程画面与混音.json',dict(editor=EDITOR.name,sha256=hash256(EDITOR),scenes=results))
    report('VSE VERIFIED',sum(len(s['renders']) for s in results))
if __name__=='__main__':
    if 'dry' in sys.argv:
        for idx in [1,2]:mixcheck(idx,folder/f'dry{idx}.flac')
    else:run()

