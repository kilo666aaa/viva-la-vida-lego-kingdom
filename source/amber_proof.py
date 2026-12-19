from uhd_encode import *
import amber_subs as S
from enamel import *
from book import BRANCHES
from amber_book import SCORE
def preview(f):
    p=FILES[False][f]
    fresh=png_ok(p)
    if fresh:im=load_frame(f,False)[0]
    else:
        p=ROOT/'renders'/p.parent.name/p.name
        # For typography blocking ONLY, this half-size layout lives in work and is never used for editing.
        a=cv2.imdecode(np.fromfile(str(p),np.uint8),cv2.IMREAD_COLOR)
        from cut import tone as tonetest
        im=cv2.resize(tonetest(a,f),DIM,interpolation=cv2.INTER_LINEAR)
    return im,fresh
def write(fn,im):
    dest=ROOT/'work'/'premiere'/(fn+'.jpg')
    cv2.imencode('.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,96])[1].tofile(str(dest))
def city(frames):
    for f in frames:
        im,fresh=preview(f)
        S.burn(im,f)
        print('LOOK',f,fresh,flush=True)
        write(f'z{f}',cv2.resize(im,(1200,675),interpolation=cv2.INTER_AREA))
        if f in (429,324,1007,261,520,3796,1031,3279,5259,5310,567,612,451,483):
            write(f'crop{f}',im[1610:2080,1120:2720])
def sheet(index,spec=None,cols=3):
    fs=spec or [(q.a+q.b)//2 for q in SCORE[(index-1)*11:index*11]]
    out=np.zeros((262*((len(fs)+cols-1)//cols),464*cols,3),np.uint8)
    for i,f in enumerate(fs):
        im,_=preview(f)
        S.burn(im,f)
        tile=cv2.resize(im,(464,261),interpolation=cv2.INTER_AREA)
        cv2.putText(tile,str(f),(4,17),cv2.FONT_HERSHEY_PLAIN,1,(0,0,0),2,cv2.LINE_AA)
        cv2.putText(tile,str(f),(4,17),cv2.FONT_HERSHEY_PLAIN,1,(255,255,255),1,cv2.LINE_AA)
        yy,xx=i//cols*262,i%cols*464
        out[yy:yy+261,xx:xx+464]=tile
    write(f'sheet{index}',out)
if __name__=='__main__':
    if sys.argv[1]=='all':
        for i in range(1,5):sheet(i);print('SHEET',i,flush=True)
    elif sys.argv[1]=='survey':sheet(0,[int(x) for x in sys.argv[2:]])
    else:city(list(map(int,sys.argv[1:])))
