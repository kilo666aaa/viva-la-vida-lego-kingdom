"""Verify separation between the production camera rolls and the making-of."""
from cinema import *
from curtain import rolls
from gate_studies import BACKDOC,BACKSTAGE,STUDY,STUDY_QC
from gate_finish import segment
from gate_route import FIRST,CLOCK_SHIFT
from collections import Counter
import csv
LOCK=QC/'电影与花絮分离核验.json'
def relative(p):
    return p.relative_to(ROOT).as_posix()
def front(i):
    p=[W/segment(i)/f'f{i:04d}.png']
    if i>=FIRST:p.append(W/'kingdom_pov'/f'f{i+CLOCK_SHIFT:04d}.png')
    return p
def rear(i):
    name,f=rolls(i)
    assert name in ('body','breath','town')
    return [FILES[False][f] if name=='body' else W/name/f'f{f:04d}.png']
def verify(plan=False):
    with (BACKDOC/'白模与彩色同帧来源.csv').open('r',encoding='utf-8-sig') as stream:data=list(csv.DictReader(stream))
    assert len(data)==readjson(STUDY_QC)['paired_frames']==303
    hashes={r['白模 SHA-256'].lower()for r in data};rejected={r['白模']for r in data}
    assert len(rejected)==303 and not DEST.is_relative_to(BACKSTAGE) and not BACKSTAGE.is_relative_to(DEST)
    if not plan:
        assert readjson(STUDY_QC)['sha256']==hash256(STUDY)
        for r in data:assert hash256(ROOT/r['白模']).lower()==r['白模 SHA-256'].lower()
    seen=set();counts=Counter();unique=Counter()
    def check(channel,p,record=None):
        r=relative(p)
        assert r not in rejected and 'clay/' not in r.lower() and 'plaster/' not in r.lower()
        assert not p.is_relative_to(BACKSTAGE)
        assert p.is_relative_to(PLATES/'clean') or p.is_relative_to(PLATES/'lyric') or p.parent.name in {'incantation','keystone','gallop','through','kingdom_pov','town','breath','signet'},p
        if not plan:
            iff=record[0] if len(record)==2 else record[1]
            sha=record[1] if len(record)==2 else record[3]
            assert iff==r and sha.lower() not in hashes and len(sha)==64,(r,record)
        if r not in seen:unique[channel]+=1
        seen.add(r);counts[channel]+=1
    for mode in ('fly','clean','eng'):
        ids=[]
        for piece in cuts(mode):
            seq=[None]*piece.length if plan else readjson(piece.side)['frames']
            for i,row in zip(piece.frames(),seq,strict=True):
                check(mode,FILES[piece.verse][i],row);ids.append(i)
        assert ids==list(range(1,END+1))
    for tag,lo,hi,res in [('welcome',1,N_CALL,front),('workshop',N_CALL+1,N_HEAD,front),('epilogue',1,N_TAIL,rear),('signet',1,N_SIGN,lambda f:[SIGN_DIR/f'f{f:04d}.png'])]:
        frames=range(lo,hi+1)
        if plan:
            for i in frames:
                for p in res(i):check(tag,p)
        else:
            notes=readjson(W/(tag+'.json'))
            assert notes['camera_range']==[lo,hi]
            for i,(n,layers) in zip(frames,notes['frames'],strict=True):
                assert n==i
                for p,item in zip(res(i),layers,strict=True):check(tag,p,item)
    assert counts['welcome']+counts['workshop']==N_HEAD+N_HEAD-FIRST+1 and counts['epilogue']==N_TAIL and counts['signet']==N_SIGN
    assert counts['fly']==counts['clean']==counts['eng']==5795
    print('INPUTS',counts,'unique',len(seen),flush=True)
    result=dict(stage='planned' if plan else 'actual',film_frame_count=TOTAL,opener=N_HEAD,body=END,epilogue=N_TAIL,signet=N_SIGN,
        comparison_source_frames=len(data),unique_source_paths=len(seen),verified_source_references=dict(counts),clay_path_hits=0,
        clay_content_hits=None if plan else 0,alternate_exports_checked=['fly','clean','eng'])
    if not plan:
        trace=readjson(QC/'帧来源'/'核验.json')
        assert trace['all_native_png']==len(seen) and trace['all_sha256_identical']
        result['all_frame_source_hashes_confirmed']=True
        writejson(LOCK,result)
    print(result,flush=True)
if __name__=='__main__':verify('--plan' in sys.argv)

