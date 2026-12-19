"""Small review prints only. When a proof is based on a proxy it never enters the encoding folder."""
from uhd_encode import *
from gold_score import *
from overture import W
def one(f):
    path=FILES[False][f]
    if png_ok(path):
        native=True;im=load_frame(f,False)[0]
    else:
        native=False;p=ROOT/'renders'/path.parent.name/path.name
        proxy=cv2.imdecode(np.fromfile(str(p),dtype=np.uint8),cv2.IMREAD_COLOR)
        assert proxy is not None,p
        im=cv2.resize(proxy,DIM,interpolation=cv2.INTER_CUBIC)
    burn(im,f)
    dst=W/f'typeproof{f:04d}.jpg'
    cv2.imencode('.jpg',cv2.resize(im,(1216,684),interpolation=cv2.INTER_AREA),[1,96])[1].tofile(str(dst))
    if f in (365,421,1311,3796,2697,5322,3284):
        cr=im[1720:2100,1290:2550] if f not in (3796,2697) else (im[508:941,2160:3250] if f==3796 else im[156:611,205:1612])
        cv2.imencode('.jpg',cr,[1,98])[1].tofile(str(W/f'press{f}.jpg'))
    print(f,'CAMERA' if native else 'FOR PLACEMENT ONLY',flush=True)
if __name__=='__main__':
    check()
    init()
    ids=list(map(int,sys.argv[1:])) or [(q.a+q.b)//2 for q in SCORE]+[365,421,1311,3796,2697,5322,3284]
    for f in dict.fromkeys(ids):one(f)

