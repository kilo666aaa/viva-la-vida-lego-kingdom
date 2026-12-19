"""Review print to compare just the time it takes the actor to enter. This never feeds the UHD master."""
from greeting import *
import greeting as gc
import uhd_encode as ue
def tap():
    init()
    gc.EYES=readjson(W/'eyeline.json')
    size=(672,378)
    w,h=size
    ids=LEAD+105
    out=W/'步伐排练-仅看节奏-672x378.mp4'
    pipe=subprocess.Popen([ff,'-v','error','-y','-xerror','-f','rawvideo','-pix_fmt','bgr24','-s:v',f'{w}x{h}','-r','24','-i','pipe:0','-i',str(W/'welcome.wav'),'-af',f'atrim=end_sample={round(ids*44100/24)},afade=t=out:st={4.07+DELTA:.6f}:d=0.305','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-c:v','libx264','-threads','3','-crf','13','-c:a','aac','-b:a','224k','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
    vign=cv2.resize(ue.VIGNETTE,size,interpolation=cv2.INTER_AREA)
    for k in range(1,LEAD+42):
        a=cv2.imdecode(np.fromfile(str(W/f'pace_p{k:04d}.png'),dtype=np.uint8),-1)
        assert a.shape[:2]==(h,w)
        im=gc.perform(k-LEAD,a,None)
        light=cv2.resize(im,(96,54),interpolation=cv2.INTER_AREA)
        high=cv2.subtract(light,(162,162,162,0))
        bloom=cv2.addWeighted(cv2.GaussianBlur(high,(0,0),.68),.128,cv2.GaussianBlur(high,(0,0),2.05),.165,0)
        im=cv2.multiply(im,vign,dtype=cv2.CV_8U)
        im=cv2.addWeighted(im,1.005,cv2.resize(bloom,size),.87,-1.35)
        pipe.stdin.write(im.tobytes())
    tail=subprocess.check_output([ff,'-v','error','-xerror','-threads','3','-i',str(W/'first.mp4'),'-an','-vf',r'select=gte(n\,41),scale=672:378:flags=area:in_color_matrix=bt709,format=bgr24','-fps_mode','passthrough','-f','rawvideo','pipe:1'])
    assert len(tail)==64*w*h*3
    pipe.stdin.write(tail);pipe.stdin.close();assert pipe.wait()==0
    print(out,flush=True)
if __name__=='__main__':tap()
