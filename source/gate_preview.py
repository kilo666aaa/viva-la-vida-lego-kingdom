"""Internal dailies for motion only. This module never supplies frames to a released movie."""
from greeting import *
from uhd_guide import contact
from audit_cut import pcm44,alignment
import csv,time
D=ROOT/'work'/'gate'
R=D/'dailies'
def recordplan():
    from shelf import MODELS
    actors={m.key:m for m in MODELS[:5]}
    assert [f for a,b,*eq in EDIT for f in range(a,b+1)]==list(range(1,GATE+1))
    with (INFO/'电影片头剪辑表.csv').open('w',newline='',encoding='utf-8-sig') as handle:
        w=csv.writer(handle)
        w.writerow(['镜头','动作','电影首帧','电影末帧','入点','出点（不含）','前景文件','工程帧区间','远景文件','远景工程帧区间'])
        for a,b,name,k,note in EDIT:
            assert segment(a)==segment(b)==k
            w.writerow([name,note,a,b,tc(a),tc(b+1),actors[k].location(),f'{a}–{b}',actors['kingdom_pov'].location() if b>=AIR_START else '',
                f'{max(a,AIR_START)+CLOCK_SHIFT}–{b+CLOCK_SHIFT}' if b>=AIR_START else ''])
    from cinema import chapters
    chapters(True);chapters(False)
    clockbook=readjson(D/'lines.json')
    print('DIALOGUE',[(i['spoken'],round(i['frame_zero_based']/24+i['words'][0][1],3),round(i['frame_zero_based']/24+i['last_word_s'],3)) for i in clockbook])
    def vdata(name):
        d=readjson(D/(name+'_footing.json'))
        return {q['frame']:q for q in d}
    inc=vdata('incantation');run=vdata('gallop')
    close={f:round(run[f]['lock_face']-run[f]['toe_max'],4) for f in range(404,417)}
    assert [f for f,d in close.items() if d<=0]==[410,411,412]
    assert min(x['heel_min'] for x in inc.values())>=-.009 and min(x['heel_min'] for x in run.values())>=-.018
    writejson(QC/'序幕落脚与门闩.json',dict(kick_frame=410,clearance_bounds_blender_units=close,
        note='在脚底与 D、P 两个立体字上量取沿门法向的包围范围。正值为仍有间距。落地表面位于原点以下，圆台为 -0.008，过道为 -0.018。',
        heel_first=min(x['heel_min'] for x in inc.values()),heel_run=min(x['heel_min'] for x in run.values())))
def read(n,f):
    path=R/n/f'f{f:04d}.png'
    assert path.is_file(),path
    im=cv2.imdecode(np.fromfile(str(path),np.uint8),cv2.IMREAD_UNCHANGED)
    assert im is not None and im.shape[:2]==(360,640),path
    return im
def make(f):
    fg=read(segment(f),f)
    bg=None if f<AIR_START else read('kingdom_pov',f+CLOCK_SHIFT)
    img=enrich(f,fg,bg)
    assert img.shape==(360,640,3)
    return img
def proof(a,b,output,sound=None):
    # Sound and picture remain on a common 24 Hz clock. The proof is never enlarged.
    n=b-a+1;wav=sound if sound is not None else INFO/'片头片尾声音'/'overture_final.wav'
    dest=D/(output+'.mp4');tmp=D/(output+'.stage.mp4')
    args=[ff,'-v','error','-xerror','-y','-nostdin','-f','rawvideo','-s:v','640x360','-r','24','-pix_fmt','bgr24','-i','pipe:0',
        '-ss',str((a-1)/24),'-t',str(n/24),'-i',str(wav),'-map','0:v:0','-map','1:a:0','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
        '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-preset','medium','-crf','14','-threads','3','-c:a','aac','-b:a','256k',
        '-movflags','+faststart','-video_track_timescale','24000','-movie_timescale','24000',str(tmp)]
    pipe=subprocess.Popen(args,stdin=subprocess.PIPE)
    results=[];thumbseq=[]
    try:
        prev=None
        for f in range(a,b+1):
            im=make(f)
            if f%48==0:print('DAILIES',f,flush=True)
            v=thumb(im);thumbseq.append(v)
            delta=round(float(cv2.absdiff(prev,v).mean()),3) if prev is not None else 0.
            results.append([f,delta,round(float(v.mean()),3)])
            prev=v
            pipe.stdin.write(memoryview(im))
    finally:closepipe(pipe)
    meta=outputinfo(tmp);stream=meta['streams'][0]
    assert int(stream['nb_frames'])==n and stream['width']==640 and stream['height']==360
    assert abs(float(meta['streams'][1]['duration'])-n/24)<.047
    test=subprocess.run([ff,'-nostdin','-v','error','-xerror','-i',str(tmp),'-f','null','-'],check=True,capture_output=True)
    sync=alignment(pcm44(wav)[round((a-1)*44100/24):round(b*44100/24)],pcm44(tmp))
    assert sync['max_abs_delay_samples']<3 and sync['min_correlation']>.96,sync
    tmp.replace(dest)
    np.save(D/(output+'.npy'),np.array(thumbseq))
    writejson(D/(output+'.json'),dict(a=a,b=b,file=dest.name,sha256=hash256(dest),motion=results,metadata=meta,sync=sync))
    print('REVIEW',dest.name,n,'largest changes',sorted(results,key=lambda q:-q[1])[:13],sync['min_correlation'],flush=True)
def board(name,fset,w=320,c=3):
    contact([make(f) for f in fset],fset,D/(name+'.jpg'),c,w)
if __name__=='__main__':
    for v in sys.argv[1:]:
        if v=='plan':recordplan()
        elif v=='full':proof(1,528,'魔法门-完整动作试剪-360p')
        elif v=='early':proof(1,188,'白袍法师-动作试剪-360p')
        elif v=='sprint':proof(322,421,'装甲-动作试剪-360p')
        elif v=='runway':proof(390,528,'跃进王国-动作试剪-360p')
        elif v=='leap':proof(322,528,'变装-破门-第一视角-完整试剪-360p',D/'casting'/'quieter_coat.wav')
        elif v=='gallery':
            board('arc01',[1,13,26,39,42,47,52,60,67,72,79,86,98,112,134,153,165,174,182,188],289,4)
            board('arc02',[189,198,208,213,223,229,237,247,251,258,259,265,273,283,292,301,308,311,318,321],289,4)
            board('arc03',[322,338,344,351,357,361,367,374,377,382,388,395,399,404,407,410,412,416,421,426],289,4)
            board('arc04',[427,431,434,437,440,444,447,450,453,454,455,458,461,467,470,474,478,483,489,496],289,4)
            board('arc05',[499,503,507,510,513,516,518,520,522,524,526,528],289,4)
        elif v=='spot':board('glance',[1,6,10,13,19,26,28,34,38,42,46,49,52,55,59,63],289,4)
        else:raise ValueError(v)

