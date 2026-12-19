"""Mux the continuous timecode from the original FLAC. BGR frames are fed to FFmpeg in order."""
import numpy as np,cv2,os,sys,subprocess,json,time,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
home=Path(__file__).resolve().parents[1];os.chdir(home)
root=home/'renders'
ff=os.environ.get('FFMPEG',r'E:\chatgpt\资源库\VibeCoding-八件工具\FFmpeg\ffmpeg.exe')
probe=os.environ.get('FFPROBE',r'E:\chatgpt\资源库\VibeCoding-八件工具\npm\node_modules\@remotion\compositor-win32-x64-msvc\ffprobe.exe')
track=home/'audio'/'Viva la Vida.flac'
cv2.setNumThreads(2)
def frames(verse=False):
    fs={}
    for d in sorted(root.glob('*')):
        if d.name in {'01_oath','02_crown','03_reign','03_port','04_realm','03_imperial','03_canal','03_guild','04_kingdom','05_water'}:continue
        for fn in sorted(d.glob('f*.png')):
            fr=int(fn.stem[1:]);assert fr not in fs,(fr,d)
            fs[fr]=fn
    if verse:
        from refrain import CUES
        for name,(_,a,b,*_) in CUES.items():
            for i in range(a,b+1):
                fs[i]=home/'lyric_renders'/name/f'f{i:04d}.png'
    return fs
def tone(frame,i=0):
    global vig
    if vig is None:
        y,x=np.ogrid[-1:1:1080j,-1:1:1920j]
        gain=(1.026-.038*(x*x+y*y)-.032*(x*x+y*y)**2).astype('f')
        vig=cv2.merge([gain*.997,gain,gain*1.005])
    small=cv2.resize(frame,(480,270),interpolation=cv2.INTER_AREA)
    high=cv2.subtract(small,(162,162,162,0))
    bloom=cv2.addWeighted(cv2.GaussianBlur(high,(0,0),3.3),.128,cv2.GaussianBlur(high,(0,0),10.5),.165,0)
    bloom=cv2.resize(bloom,(1920,1080))
    fr=cv2.multiply(frame,vig,dtype=cv2.CV_8U)
    fr=cv2.addWeighted(fr,1.005,bloom,.87,-1.35)
    # On the inlaid star the rays hold their light across the change of scale.
    if 636<=i<=648:
        lift={636:.014,637:.046,638:.113,639:.201,640:.329,641:.62,642:.43,643:.258,644:.142,645:.061,646:.034,647:.014,648:0}[i]
        fr=cv2.addWeighted(fr,1-lift,np.full_like(fr,(241,249,253)),lift,0)
    if i<=6 and i>0:fr=cv2.convertScaleAbs(fr,alpha=.32+.68*np.sin(.5*np.pi*(i-1.)/5))
    if i>5748:
        t=min(1.,(i-5748)/44)
        fr=cv2.convertScaleAbs(fr,alpha=1-t*t*(3-2*t))
    return fr
vig=None
def edit(start,end,output,qual=16,verse=False):
    shots=frames(verse);missing=[i for i in range(start,end+1) if i not in shots or not shots[i].is_file()]
    if missing:raise RuntimeError('Incomplete sequence: '+str(missing[:8]))
    startT=(start-1)/24;dur=(end-start+1)/24;opath=Path(output)
    opath.parent.mkdir(exist_ok=True,parents=True)
    audio=['-af',f'afade=t=out:st={dur-.25:.6f}:d=0.24'] if end<5795 else []
    master=(start==1 and end==5795)
    options=['-g','72','-metadata','title='+('Viva La Vida | 最后一块金砖 · 飞字版' if verse else 'Viva La Vida | 最后一块金砖 · 无字版'),'-metadata','comment=The Last Gold Brick • 24 fps • 3D animated short'] if master else []
    cmd=[ff,'-hide_banner','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s:v','1920x1080','-r','24','-i','pipe:0','-ss',str(startT),'-i',str(track),'-map','0:v','-map','1:a:0','-t',f'{dur:.9f}','-c:v','libx264','-threads','6','-preset','slow' if master else 'fast','-crf',str(qual),*options,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','320k' if master else '288k',*audio,'-movflags','+faststart',str(opath)]
    pipe=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    def load(i):
        a=cv2.imdecode(np.fromfile(str(shots[i]),dtype=np.uint8),cv2.IMREAD_COLOR)
        if a is None or a.shape!=(1080,1920,3): raise RuntimeError(str(i))
        img=tone(a,i)
        # A memory is the only optical dissolve in the first movement.
        if 748<=i<=763:
            f=756 if i<756 else 755
            raw=cv2.imdecode(np.fromfile(str(shots[f]),dtype=np.uint8),cv2.IMREAD_COLOR)
            u=(i-747)/17;u=(3-2*u)*u*u
            other=u if i<756 else 1-u
            img=cv2.addWeighted(img,1-other,tone(raw,f),other,1.5*other)
        return img
    with ThreadPoolExecutor(3) as pool:
        for j,img in enumerate(pool.map(load,range(start,end+1),buffersize=6)):
            if j%120==0:print(start+j,end,flush=True)
            pipe.stdin.write(img.tobytes())
    pipe.stdin.close()
    assert pipe.wait()==0
    subprocess.run([ff,'-v','error','-xerror','-i',str(opath),'-f','null','NUL'],check=True)
    info=json.loads(subprocess.check_output([probe,'-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,duration,sample_rate:format=duration,size','-of','json',str(opath)]))
    assert int(info['streams'][0]['nb_frames'])==end-start+1
    opath.with_suffix('.json').write_text(json.dumps(info,indent=2),encoding='utf8')
    print(info,flush=True)
if __name__=='__main__':
    edit(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]) if len(sys.argv)>4 else 16,'verse' in sys.argv)

