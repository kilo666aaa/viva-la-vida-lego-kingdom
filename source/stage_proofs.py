from greeting import *
from concurrent.futures import ThreadPoolExecutor
def still(f):
    if f<=N_CALL:pic,rec=welcome(f)
    else:pic,rec=workshop(f)
    fname=W/f'exposure{f:04d}.jpg'
    ok,vec=cv2.imencode('.jpg',cv2.resize(pic,(1216,684),interpolation=cv2.INTER_AREA),[1,96])
    assert ok
    fname.write_bytes(vec.tobytes())
    print('EXPOSURE',f,round(float(pic.mean()),3),flush=True)
if __name__=='__main__':
    init()
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(still,list(map(int,sys.argv[1:]))))

