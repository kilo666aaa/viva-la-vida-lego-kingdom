"""Reprint the exact same photographed cuts with the dialogue-only foyer and a clean music start."""
from foyer_sound import *
from audit_cut import program,audit
from greeting import join,EARLY,PREVIEW,LOOK,W,N_CALL,LEAD
from wave_study import STUDY,COUNT
from check_editions import packetmap
from uhd_encode import hash256,writejson
import os
def short(source,output,start,n,dip=.317,fadein=.0):
    beg=round(start*S/24);end=beg+round(n*S/24)
    filters=f'atrim=start_sample={beg}:end_sample={end},asetpts=PTS-STARTPTS,afade=t=out:st={n/24-dip-.012:.6f}:d={dip:.6f}'
    if fadein:filters+=f',afade=t=in:st=0:d={fadein:.6f}'
    subprocess.run([ff,'-v','error','-xerror','-y','-i',str(source),'-af',filters,'-c:a','pcm_s16le',str(output)],check=True)
def reprint(k,n,roll,track,title):
    film=program(k)[0]
    old=ROOT/'work'/'retired_prefade'/film.relative_to(ROOT)
    join(roll,[(W/(roll+'.mp4'),n)],track,film,title)
    assert packetmap(old)==packetmap(film)
    print('UNCHANGED CAMERA',k,n,flush=True)
def run():
    make_mix(True)
    short(P/'welcome.wav',P/'slow-beat.wav',0,125)
    reprint('lento',125,'lento',P/'slow-beat.wav','两步，回头，灯火 | Dialogue & Foley | Native UHD')
    short(P/'welcome.wav',P/'curtain_call.wav',210,COUNT,.167,.128)
    reprint('wave',COUNT,'curtain_call',P/'curtain_call.wav','全城挥手 | Court ambience & Foley | Native UHD')
    make_mix(True,True)
    short(P/'early-room.wav',P/'first-beat.wav',0,105)
    reprint('first',105,'first',P/'first-beat.wav','入场到亮城 | First blocking, dialogue & Foley | Native UHD')
    head=make_mix()
    cached=ROOT/'work'/'retired_prefade'/'work'/'premiere'/'assembled.wav'
    tail0=readwav(cached,False)[-round(N_TAIL*S/24):]
    assemble(head,tail0)
    check=readwav(W/'assembled.wav',False)
    song=readwav(MUSIC,False)
    assert np.array_equal(np.float32(head),check[:len(head)])
    assert np.array_equal(check[len(head):len(head)+len(song)],song)
    assert np.array_equal(check[-len(tail0):],tail0)
    p=A/'overture_music.wav';dest=ROOT/'work'/'retired_prefade'/p.relative_to(ROOT)
    if p.exists():
        assert dest.exists() and hash256(dest)==hash256(p)
        hold=dest.with_name('previous_music_stem.wav')
        if not hold.exists():p.rename(hold)
    stats=dict(sample_rate=S,opening_frames=N_HEAD,opening_seconds=N_HEAD/24,
        fx_and_voice_only=True,score_peak=0,source_recording_first_frame=N_HEAD+1,
        first_sample_zero_based=len(head),source_stereo_samples=len(song),shape=list(check.shape),
        song_identical=True,epilogue_unchanged=True,final_silent_samples_min=round(S*.132),
        picture_packets_unchanged={'first':105,'lento':125,'wave':COUNT},
        sha256={p.name:hash256(p) for p in (P/'assembled.wav',A/'overture_final.wav',A/'overture_stage.wav',A/'overture_voice.wav',MUSIC)})
    writejson(QC/'片头无配乐与正片入点.json',stats)
    print('MATCHED',len(head),len(song),flush=True)
    for k in ['lento','wave','first']:audit(k)
if __name__=='__main__':run()

