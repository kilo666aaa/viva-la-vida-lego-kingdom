"""Measure the final exports. The camera protocol checks first light, clean interval and drift in the encoded shot."""
from cinema import *
from audit_cut import program,pcm44,alignment
from sign_clock import LIGHT_END
from screening_hd import FINAL
from curtain import ENDCARD
from keep_before_sign import before
import hashlib
def bounds(media,count):
    info=outputinfo(media);r=info['streams'][0]
    start=(count-N_SIGN)/FPS
    assert int(r['nb_frames'])==count
    W2,H=960,540
    cmd=[ff,'-v','error','-nostdin','-xerror','-ss',format(start,'.9f'),'-threads','3','-i',str(media),'-an',
         '-filter_threads','1','-vf','scale=960:540:flags=area:in_color_matrix=bt709:in_range=tv:out_range=pc,format=gray',
         '-frames:v',str(N_SIGN),'-fps_mode','passthrough','-pix_fmt','gray','-c:v','rawvideo','-threads:v','1','-f','rawvideo','pipe:1']
    data=subprocess.check_output(cmd)
    assert len(data)==N_SIGN*W2*H,(len(data),N_SIGN*W2*H)
    im=np.frombuffer(data,dtype=np.uint8).reshape(N_SIGN,H,W2)
    x,y=np.meshgrid(np.arange(W2,dtype='float32')+.5,np.arange(H,dtype='float32')+.5)
    title=(np.abs(y-179.9)<20.5)&(np.abs(x-480.)<190)
    outer=(x-480)**2+(y-294)**2
    logo=(outer<76**2)
    dust=(outer>85**2)&(~title)&((abs(y-179.9)>27.6)|(abs(x-480.)>196))
    records=[]
    for k,a in enumerate(im,1):
        q=a>47;mq=q&dust
        row,c=np.nonzero(mq)
        note=dict(frame=k,full_peak=int(a.max()),lit_blossom=int(np.count_nonzero(q&logo)),lit_text=int(np.count_nonzero(q&title)),
                 glint_pixels=int(len(c)),mean_dust_y=round(float(row.mean()),2) if len(row) else None,
                 rms=round(float(np.sqrt(np.mean(a.astype(np.float32)**2))),3))
        records.append(note)
    first={k:next(r['frame'] for r in records if r[k]>10)for k in ['lit_blossom','lit_text','glint_pixels']}
    print(media.name,'FIRST',first,'BLACK',max(r['full_peak']for r in records[:6]),'END',max(r['full_peak']for r in records[80:]),flush=True)
    assert set(first.values())=={LIT}
    assert max(x['full_peak'] for x in records[:6]+records[80:])<8
    assert all(r['lit_text']>510 and r['lit_blossom']>2510 for r in records[11:66])
    early=records[12];mid=records[30];settled=records[59]
    assert early['glint_pixels']>200 and mid['glint_pixels']>63 and settled['glint_pixels']<8
    disp=round(mid['mean_dust_y']-early['mean_dust_y'],2)
    assert disp>22,(early,mid)
    cue=pcm44(SIGN_SOUND)
    src=pcm44(media);at=round((count-N_SIGN)*S/FPS)
    hit=alignment(cue,src,at)
    n=int(np.flatnonzero(np.abs(src[at:])>.01)[0])
    dt_ms=(n/S-.25)*1000
    print('DRIFT',disp,' / 540 PIXELS. SOUND',round(dt_ms,4),'ms, DELAY',hit['max_abs_delay_samples'],'samples.',flush=True)
    assert abs(dt_ms)<2.2 and hit['max_abs_delay_samples']<2 and hit['min_correlation']>.98
    assert np.max(abs(src[at:at+round(.226*S)]))<.004
    return dict(file=media.name,dimensions=[r['width'],r['height']],first_lit=first,frame_count=count,film_first_light=count-N_SIGN+LIT,glint_y_displacement_at_540p=disp,
        audio_first_1pct_relative_ms=round(dt_ms,5),audio_corr=hit['min_correlation'],delay_samples=hit['max_abs_delay_samples'],measurements=records)
def measure(short=False):
    pose=readjson(QC/'星印三维动作与轮廓.json')
    assert pose['signature_equals_wand'] and pose['sha256']==hash256(SIGN_BLEND).lower()
    assert pose['downward_after_one_second']==pose['spreading_outwards']==pose['particles']==182
    sound=readjson(QC/'落款音效.json');assert sound['sha256']==hash256(SIGN_SOUND).lower()
    rolls=[(SIGN_PRINT,N_SIGN),(SIGN_CLIP,SIGN_PREFIX+N_SIGN)]
    if not short:rolls.extend([(ENDCARD,N_TAIL+N_SIGN),(FILM,TOTAL),(FINAL,TOTAL)])
    hits=[bounds(m,f) for m,f in rolls]
    out=dict(name=pose['wording'],logo_geometry_sha256=pose['geometry']['sha256'],actor_shot_logo_geometry_identical=True,
        total_geometry_particles=pose['particles'],initial_dark_frames=LIT-1,last_dark_frames=N_SIGN-LIGHT_END,first_lit_frame=LIT,
        total_film_frames=TOTAL,main_onset_frame=SIGNAL_AT+LIT,main_onset_seconds=(SIGNAL_AT+LIT-1)/FPS,
        audio_first_sample=sound['first_sample'],checks=hits)
    writejson((SIGN_DIR/'pilot-proof.json') if short else (QC/'黑幕星印时序.json'),out)
    print('SIGNET PASS',len(hits),out['main_onset_seconds'])
if __name__=='__main__':measure('short' in sys.argv)
