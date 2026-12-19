import os,sys,cv2,numpy as np
from pathlib import Path
from glob import glob
import re
pat=sys.argv[1];n=int(sys.argv[2]);w=int(sys.argv[3]);h=round(w*9/16)
dir1=Path('review')
files=sorted(glob(str(dir1/(pat+'_*.png'))))
if len(sys.argv)>4:
    files=[str(dir1/(pat+'_'+str(int(i)).zfill(5)+'.png')) for i in sys.argv[4].split(',')]
if not files:sys.exit('empty')
rgb=np.zeros((((len(files)+n-1)//n)*(h+3),n*(w+3),3),'uint8')
for i,f in enumerate(files):
    if not os.path.exists(f):continue
    a=cv2.imdecode(np.fromfile(f,dtype=np.uint8),cv2.IMREAD_COLOR)
    if a is None: continue
    a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
    label=Path(f).stem.split('_')[-1]
    cv2.putText(a,label,(8,h-8),cv2.FONT_HERSHEY_SIMPLEX,.47,(10,10,10),3,cv2.LINE_AA)
    cv2.putText(a,label,(8,h-8),cv2.FONT_HERSHEY_SIMPLEX,.47,(255,255,255),1,cv2.LINE_AA)
    x=i%n*(w+3);y=i//n*(h+3)
    rgb[y:y+h,x:x+w]=a
cv2.imwrite('review/check.jpg',rgb,[cv2.IMWRITE_JPEG_QUALITY,94])
