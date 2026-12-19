"""Place the new seal after the already colour-approved same-voice print, including its last black frame."""
from cinema import *
from curtain import ENDCARD,view
from sign_glass import shot
from keep_before_sign import BACK,before
from resonance import A,readwav
from foyer_sound import savefloat,digest
from check_editions import packetmap
import audit_cut,screening_hd,cinema,math
TMP=W/'signed_conform';TMP.mkdir(exist_ok=True,parents=True)
def sound():
    old=readwav(W/'assembled.wav',False);coda=readwav(A/'epilogue_final.wav',False)
    fig=readwav(SIGN_SOUND,False);pivot=round(SIGNAL_AT*S/FPS)
    assert len(old)==pivot==12941512 and len(fig)==154350 and len(coda)==1323000
    assert not fig[:round((LIT-1)*S/FPS)].any()
    previous=readjson(BACK/'preserved.json')
    assert hash256(W/'assembled.wav')==previous['audio_master']
    assert np.max(abs(old[-len(coda):]-coda))<.000065
    copies=[('question',coda[-round(SIGN_PREFIX*S/FPS):].copy()),('epilogue',coda),('assembled',old)]
    for name,a in copies:
        if name=='question':
            # Short audition starts between lines, before the wizard draws breath.
            a[:round(.016*S)]*=np.linspace(0.,1.,round(.016*S))[:,None]
        p=W/(name+'_signed.wav')
        savefloat(p,np.concatenate((a,fig)))
        y=readwav(p,False)
        assert np.array_equal(y[:len(a)],a) and np.array_equal(y[len(a):],fig)
        report('WAV',name,len(y),round(len(y)/S,6))
    assert len(y)==round(TOTAL*S/FPS)
    oldstats=readjson(before(QC/'片头无配乐与正片入点.json'))
    assert oldstats['film_pcm_sha256']==digest(old)
    newstats=dict(oldstats)
    newstats.update(signet_start=pivot,original_pcm_sha256=digest(old),signet_sha256=digest(fig),
         signet_duration_s=len(fig)/S,signet_frames=N_SIGN,first_light_frame=SIGNAL_AT+LIT,
         pcm_duration_s=len(y)/S,film_pcm_sha256=digest(y),unchanged_up_to_signet=True)
    writejson(QC/'片头无配乐与正片入点.json',newstats)
def question():
    p=W/'question.mp4'
    if not p.is_file() or not p.with_suffix('.json').exists() or p.stat().st_mtime_ns<(W/'epilogue.mp4').stat().st_mtime_ns:
        encode_part('question',N_TAIL-SIGN_PREFIX+1,N_TAIL,view,13)
    assert readjson(p.with_suffix('.json'))['frames']==readjson(W/'epilogue.json')['frames'][-SIGN_PREFIX:]
    assert np.array_equal(np.load(str(p.with_suffix('.npy'))),np.load(str(W/'epilogue.npy'))[-SIGN_PREFIX:])
    report('LAST LINE',SIGN_PREFIX,'frames from actual master plates')
def place():
    assert all(png_ok(SIGN_DIR/f'f{j:04d}.png')for j in range(1,N_SIGN+1))
    encode_part('signet',1,N_SIGN,shot,10)
    sig=card('signet',N_SIGN)
    join('signet',[sig],SIGN_SOUND,SIGN_PRINT,'GPT 6.3 ASTRA | Wand at lights out | Native UHD')
    join('signpreview',[card('question',SIGN_PREFIX),sig],W/'question_signed.wav',SIGN_CLIP,'最后一问 · GPT 6.3 ASTRA | Native UHD')
    report('SHORT PRINTS READY',SIGN_CLIP)
def verify_extension(path,q,n):
    proof=readjson(BACK/'preserved.json')
    baseline=next(x for x in proof['clips'] if x['file']==path.relative_to(ROOT).as_posix())
    oldpath=before(path)
    assert hash256(oldpath)==baseline['new_sha256']
    stamps=packetmap(q)
    assert len(stamps)==n+N_SIGN and n==baseline['equal_video_packets']
    pfx=hashlib.sha256(''.join(stamps[:n]).encode('ascii')).hexdigest()
    assert pfx==baseline['packets_sequence_sha256']
    if path!=screening_hd.FINAL:
        assert stamps[n:]==packetmap(SIGN_PRINT)
    left=readwav(oldpath,False);right=readwav(q,False)
    cut=round(n*S/FPS)
    assert len(right)-len(left)>150000
    changes=np.flatnonzero(np.any(left[:cut]!=right[:cut],axis=1))
    eq=int(changes[0]) if len(changes) else cut
    assert eq>=cut-3072,(eq,cut)
    reference=audit_cut.pcm44(SIGN_SOUND);film=audit_cut.pcm44(q)
    comp=audit_cut.alignment(reference,film,cut)
    assert comp['max_abs_delay_samples']<=1 and comp['min_correlation']>.98
    stats=dict(file=baseline['file'],prior_sha256=baseline['new_sha256'],final_sha256=hash256(q),
         previous_frames=n,extension=N_SIGN,new_frames=len(stamps),previous_picture_packet_hash=pfx,
         picture_bytes_before_append_equal=True,equal_aac_samples=eq,sound_alignment=comp)
    writejson(TMP/(path.stem+'.append.json'),stats)
    print('CHECKED',path.name,n,len(stamps),eq,comp['max_abs_delay_samples'],comp['min_correlation'],flush=True)
    q.replace(path)
    report('READY',path,stats['final_sha256'])
def coda():
    p=TMP/ENDCARD.name
    join('epilogue',[card('epilogue',N_TAIL),card('signet',N_SIGN)],W/'epilogue_signed.wav',p,'The Last Gold Brick | In the pause | Native UHD')
    verify_extension(ENDCARD,p,N_TAIL)
def uhd():
    cinema.FILM=TMP/FILM.name
    q=cinema.assemble(True)
    verify_extension(FILM,q,SIGNAL_AT)
def scaled(f):
    im,refs=shot(f)
    return screening_hd.reduce(im),[screening_hd.record(ROOT/p,h) for p,h in refs]
def hd():
    h=screening_hd
    h.encode_screen('signet',1,N_SIGN,scaled,dict(UHD=N_SIGN))
    assert h.playlist()[:-1]==readjson(before(h.FOLDER/'compiled.json'))['clip_sources']
    path=h.FINAL;h.FINAL=TMP/path.name
    try:h.finish()
    finally:h.FINAL=path
    verify_extension(path,TMP/path.name,SIGNAL_AT)
def evidence():
    presses=[FILM,screening_hd.FINAL,ENDCARD]
    results=[readjson(TMP/(p.stem+'.append.json'))for p in presses]
    for item,p in zip(results,presses,strict=True):assert item['final_sha256']==hash256(p)
    song=readjson(QC/'片头无配乐与正片入点.json')
    assert song['unchanged_up_to_signet']
    record=dict(verified=results,mode='No re-encoding of any preceding pictures',old_frames=SIGNAL_AT,added_frames=N_SIGN,final_frames=TOTAL,
        locked_text='GPT 6.3 ASTRA',fps=24,signature_first=SIGNAL_AT+1,light_and_sound=SIGNAL_AT+LIT,
        signet_source_sha256=hash256(SIGN_BLEND),signature_audio_sha256=hash256(SIGN_SOUND),
        prior_audio_equal_samples=song['signet_start'],new_duration_s=TOTAL/FPS)
    writejson(QC/'黑幕落款与原电影核对.json',record)
    report('SAME ACTOR AND PICTURES, NEW SIGNATURE',TOTAL)
if __name__=='__main__':
    for k in sys.argv[1:]:
        {'sound':sound,'question':question,'print':place,'coda':coda,'uhd':uhd,'hd':hd,'proof':evidence}[k]()
