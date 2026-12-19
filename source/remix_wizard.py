"""Retain the checked pictures of both films and conform only the final dialogue."""
from archive_coda import BASE,COMPARE,older
from cinema import *
from curtain import ENDCARD
from coda_performance import STUDIO,CREDIT,SHA,TAKE
from resonance import A,readwav
from check_editions import packetmap
import foyer_sound,screening_hd,cinema,os,sys,shutil,hashlib
stage=STUDIO/'current'
stage.mkdir(exist_ok=True)
PCM=W/'assembled.wav'
START=round(SONG_END*S/FPS)
def verify_master():
    old=older(PCM)
    assert hash256(old)==readjson(BASE/'snap.json')[PCM.relative_to(ROOT).as_posix()]
    prior=readwav(old,False);curr=readwav(PCM,False)
    assert prior.shape==curr.shape and np.array_equal(prior[:START],curr[:START])
    assert np.array_equal(readwav(MUSIC,False),curr[int(N_HEAD*S/FPS):int(N_HEAD*S/FPS)+len(readwav(MUSIC,False))])
    assert np.max(abs(prior[START:]-curr[START:]))>.2
    dry=readwav(A/'epilogue_voice.wav',False);bed=readwav(A/'epilogue_stage.wav',False)
    delta=float(np.max(abs(foyer_sound.fit(np.float64(dry)+np.float64(bed),.885)-curr[START:])))
    assert delta<.00012
    print('SAME PCM BEFORE EPILOGUE',START,'sample frames. Stem error',delta,flush=True)
    return dict(equal_samples_before_coda=START,pcm_sha256_before_coda=hashlib.sha256(curr[:START].tobytes()).hexdigest(),stem_max_error=delta)
def mix():
    old=older(PCM);assert old.is_file()
    y=foyer_sound.tail()
    for f in A.glob('epilogue_*.wav'):
        assert SHA(f)==SHA(STUDIO/f.name)
    x=readwav(old,False)[:round(N_HEAD*S/FPS)].copy()
    foyer_sound.assemble(x,y)
    writejson(STUDIO/'overlap.json',verify_master())
    t=stage/ENDCARD.name
    join('epilogue',[(W/'epilogue.mp4',N_TAIL)],A/'epilogue_final.wav',t,'The Last Gold Brick | In the pause | Native UHD')
    verify_clip(ENDCARD,t,N_TAIL)
    t.replace(ENDCARD)
    print('FRESH CODA',ENDCARD,hash256(ENDCARD),flush=True)
def verify_clip(oldpath,fresh,n):
    orig=older(oldpath)
    key=oldpath.relative_to(ROOT).as_posix();record=readjson(BASE/'snap.json')
    assert orig.is_file() and hash256(orig)==record[key]
    h0=packetmap(orig);h1=packetmap(fresh)
    assert h0==h1 and len(h1)==n
    identical=0
    if n==TOTAL:
        v0=readwav(orig,False);v1=readwav(fresh,False)
        assert v0.shape==v1.shape
        identical=int(np.flatnonzero(np.any(v0!=v1,axis=1))[0])
        assert START-3*1024<identical<START+3*1024,(identical,START)
        # The AAC analysis window normally crosses a cut by a few milliseconds.
        assert (abs(v0[START:]-v1[START:])).max()>.2
    result=dict(file=key,old_sha256=record[key],new_sha256=hash256(fresh),equal_video_packets=n,
        packets_sequence_sha256=hashlib.sha256(''.join(h1).encode('ascii')).hexdigest(),
        identical_aac_decoded_samples_from_start=identical,first_aac_difference_seconds=round(identical/S,7),
        difference_before_first_coda_sample=START-identical if n==TOTAL else None)
    print('MATCH',result,flush=True)
    writejson(STUDIO/(oldpath.stem+'.changes.json'),result)
    return result
def uhd():
    assert readjson(QC/'片尾同声复核.json')['source_sha256']==TAKE
    cinema.FILM=stage/FILM.name
    where=cinema.assemble(True)
    verify_clip(FILM,where,TOTAL)
    where.replace(FILM)
    print('NEW UHD READY',FILM,flush=True)
def hd():
    assert readjson(QC/'片尾同声复核.json')['source_sha256']==TAKE
    assert screening_hd.playlist()==readjson(older(screening_hd.FOLDER/'compiled.json'))['clip_sources']
    path=screening_hd.FINAL
    screening_hd.FINAL=stage/path.name
    screening_hd.finish()
    verify_clip(path,screening_hd.FINAL,TOTAL)
    screening_hd.FINAL.replace(path)
    print('NEW HD READY',path,flush=True)
def proof():
    tests=[readjson(STUDIO/(p.stem+'.changes.json'))for p in (FILM,screening_hd.FINAL,ENDCARD)]
    for p,r in zip((FILM,screening_hd.FINAL,ENDCARD),tests):
        assert hash256(p)==r['new_sha256'] and hash256(older(p))==r['old_sha256']
    assert hash256(COMPARE)==tests[-1]['old_sha256']
    recording=readjson(QC/'片尾同声复核.json')
    assert all((SHA(A/f'epilogue_{k}.wav')==v['sha256'])for k,v in recording['levels'].items())
    doc=dict(actor=CREDIT,source_sha256=TAKE,changed='最后30秒对白与相应混音',pictures_unchanged=True,comparison=COMPARE.relative_to(ROOT).as_posix(),
         clips=tests,**verify_master())
    writejson(QC/'电影换声前后对比.json',doc)
    print('CONFIRMED CODA',doc['actor'],[c['equal_video_packets']for c in tests])
if __name__=='__main__':
    for step in sys.argv[1:]:{'mix':mix,'uhd':uhd,'hd':hd,'proof':proof}[step]()
