"""Test the feature film independently from the optional subtitle editions."""
from check_editions import *
from color_lock import BACKDOC,STUDY_QC,front,rear,relative
import csv
def confirm():
    alt=readjson(STUDY_QC)
    with (BACKDOC/'白模与彩色同帧来源.csv').open('r',encoding='utf-8-sig') as f:
        data=list(csv.DictReader(f))
    assert len(data)==alt['paired_frames']==303
    clay_path={a['白模']for a in data};clay_hash={a['白模 SHA-256'].lower()for a in data}
    inputs=[];files={}
    def check(n,listing,paths):
        assert n==len(inputs)+1
        for entry,p in zip(listing,paths,strict=True):
            rel,h=entry[:2] if len(entry)==2 else (entry[1],entry[3])
            assert rel==relative(p) and rel not in clay_path and h.lower() not in clay_hash
            assert files.setdefault(rel,h.lower())==h.lower() and len(h)==64 and png_ok(p)
        inputs.append(len(listing))
    def card_check(tag,lo,hi,offset,func):
        js=readjson(W/(tag+'.json'))
        assert js['camera_range']==[lo,hi] and js['sha256']==hash256(W/(tag+'.mp4'))
        for i,(n,refs) in zip(range(lo,hi+1),js['frames'],strict=True):
            assert i==n
            check(i+offset,refs,func(i))
    card_check('welcome',1,N_CALL,0,front)
    card_check('workshop',N_CALL+1,N_HEAD,0,front)
    for s in cuts('fly'):
        assert s.finished()
        side=readjson(s.side)
        assert tuple(side['source_resolution'])==DIM and side['sha256']==hash256(s.packet)
        for f,entry in zip(s.frames(),side['frames'],strict=True):
            assert f==entry[0];check(f+N_HEAD,[entry],[FILES[True][f]])
    card_check('epilogue',1,N_TAIL,N_HEAD+END,rear)
    card_check('signet',1,N_SIGN,SIGNAL_AT,lambda i:[SIGN_DIR/f'f{i:04d}.png'])
    assert len(inputs)==TOTAL and sum(inputs)==TOTAL+106
    report('FEATURE SOURCES',len(inputs),sum(inputs),len(files),'No matching clay paths or hashes')
    v,a=packetmap(FILM),packetmap(MASTERS[0])
    assert len(v)==TOTAL and len(a)==END and v[N_HEAD:N_HEAD+END]==a
    assert packetmap(PREVIEW)==v[:N_HEAD] and packetmap(FOREWORD)==v[:FOYER_END]
    assert packetmap(program('tail')[0])==v[SONG_END:]
    assert packetmap(SIGN_PRINT)==v[SIGNAL_AT:]
    report('IDENTICAL VIDEO PACKETS',len(a),N_HEAD,N_TAIL,FOYER_END)
    rec=dict(frame_count=TOTAL,plate_count=sum(inputs),unique_paths=len(files),clay_paths=0,clay_hashes=0,compared_clay_frames=len(data),
            movie=FILM.name,prologue=N_HEAD,song=END,coda=N_TAIL,signet=N_SIGN,act_one=FOYER_END,all_packets_matched=True,
            movie_sha256=hash256(FILM),song_sha256=hash256(MASTERS[0]))
    for p,h in [(FILM,rec['movie_sha256']),(MASTERS[0],rec['song_sha256'])]:
        assert tagged709(outputinfo(p)) and h==readjson(QC/(p.stem+'.container.json'))['sha256']
    writejson(QC/'电影版原生素材与画面包.json',rec)
    report('FEATURE SOURCES VERIFIED',rec['movie_sha256'])
if __name__=='__main__':confirm()
