"""One verified set of the same-voice, pre-signet pressings. No shared file is modified in place."""
from uhd_book import *
from uhd_encode import hash256,readjson,writejson
import os,shutil
BACK=ROOT/'work'/'before_signature'
def before(p):return BACK/p.relative_to(ROOT)
def retain(p):
    o=before(p);o.parent.mkdir(parents=True,exist_ok=True)
    if p.suffix=='.mp4':
        if not o.is_file():os.link(p,o)
        assert os.path.samefile(o,p)
    else:shutil.copy2(p,o)
    return o
def protect():
    stamp=QC/'电影换声前后对比.json'
    movies=readjson(stamp)['clips']
    for row in movies:
        p=ROOT/row['file']
        assert hash256(p)==row['new_sha256']
        print(retain(p),flush=True)
        for a in QC.glob(p.stem+'.*'):retain(a)
    for p in [stamp,*[QC/name for name in ['放映版与原生电影对应.json','电影版原生素材与画面包.json','片头无配乐与正片入点.json','穿门与第一拍.json']],ROOT/'work/screening/compiled.json',OUT/'00-观影与工程说明.md',*list((OUT/'工程资料'/'电影版放映检查').rglob('*'))]:
        if p.is_file():retain(p)
    writejson(BACK/'preserved.json',dict(frames=7043,clips=movies,audio_master=hash256(ROOT/'work/premiere/assembled.wav')))
    print('KEPT',len(movies),flush=True)
if __name__=='__main__':protect()
