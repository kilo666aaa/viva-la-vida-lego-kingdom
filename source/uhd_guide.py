"""Contact sheet for checking the cut and sight lines. No contact sheet goes into the video."""
from uhd_encode import *
import sys
def jpg(p,im):
    cv2.imencode('.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,93])[1].tofile(str(p))
def contact(paths,labels,out,cols=4,width=400):
    h=9*width//16
    buf=np.zeros((((len(paths)+cols-1)//cols)*(h+2),cols*(width+2),3),dtype=np.uint8)
    for i,(p,label) in enumerate(zip(paths,labels)):
        if isinstance(p,np.ndarray):a=p
        else:
            if not p.is_file(): print('MISSING',p,flush=True);continue
            a=cv2.imdecode(np.fromfile(str(p),np.uint8),cv2.IMREAD_COLOR)
        img=cv2.resize(a,(width,h),interpolation=cv2.INTER_AREA)
        cv2.putText(img,str(label),(6,19),cv2.FONT_HERSHEY_DUPLEX,.53,(0,0,0),4,cv2.LINE_AA)
        cv2.putText(img,str(label),(6,19),cv2.FONT_HERSHEY_DUPLEX,.53,(244,244,255),1,cv2.LINE_AA)
        y=i//cols*(h+2);x=i%cols*(width+2);buf[y:y+h,x:x+width]=img
    jpg(out,buf)
if __name__=='__main__':
    n=sys.argv[1];ffr=list(map(int,sys.argv[2:]))
    contact([ROOT/'renders'/FILES[False][k].parent.name/FILES[False][k].name for k in ffr],ffr,ROOT/'work'/'premiere'/(n+'.jpg'),4,368)
