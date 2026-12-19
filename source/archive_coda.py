"""Keep the previous local print and original sound/stem reports for A/B checks."""
from cinema import *
from curtain import ENDCARD
from screening_hd import FINAL,PROOF,FOLDER
from resonance import A
from pathlib import Path
import os,json,shutil
BASE=ROOT/'work'/'before_coda_1215'
COMPARE=LOOK/'旧版对比'/'下一块积木-原配音-原生4K.mp4'
def older(p):
    return BASE/p.relative_to(ROOT)
def remember(p,hard=False):
    q=older(p)
    if q.is_file():return q
    q.parent.mkdir(parents=True,exist_ok=True)
    if hard:os.link(p,q)
    else:
        q0=q.with_suffix(q.suffix+'.tmp')
        shutil.copy2(p,q0)
        assert hash256(p)==hash256(q0),str(p)
        q0.replace(q)
    return q
if __name__=='__main__':
    assert not (BASE/'snap.json').exists()
    assert hash256(FILM).lower()=='603e70239e15fa5cee32a00ef2fc89a59fd47b942792d1b17a322b99c6922e9c'
    assert hash256(FINAL)==readjson(FOLDER/'compiled.json')['sha256']
    for p in [FILM,FINAL,ENDCARD]:
        print('Save',remember(p,True),flush=True)
    COMPARE.parent.mkdir(parents=True,exist_ok=True)
    if not COMPARE.exists():os.link(older(ENDCARD),COMPARE)
    assert hash256(COMPARE)==hash256(ENDCARD)
    for p in [W/'assembled.wav',FOLDER/'compiled.json',OUT/'00-观影与工程说明.md',*A.glob('epilogue_*'),*QC.glob(FILM.stem+'.*'),*QC.glob(ENDCARD.stem+'.*'),
       *[QC/k for k in ('epilogue_voice.json','片头无配乐与正片入点.json','电影版原生素材与画面包.json','放映版与原生电影对应.json','穿门与第一拍.json')],*PROOF.rglob('*')]:
        if p.is_file():remember(p)
    snap={p.relative_to(ROOT).as_posix():hash256(older(p)) for p in (FILM,FINAL,ENDCARD,W/'assembled.wav')}
    writejson(BASE/'snap.json',snap)
    print('ARCHIVED',snap,flush=True)
