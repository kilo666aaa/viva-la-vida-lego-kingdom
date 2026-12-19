"""Independent look-development short. No audio, narration or impact on the movie clock.
For each frame, use two native 4K renders through the same camera at the same time.
"""
from greeting import *
from uhd_guide import contact
import csv
BACKSTAGE=OUT/'幕后花絮'
BACKDOC=BACKSTAGE/'制作资料'
BACKDOC.mkdir(exist_ok=True,parents=True)
STUDY=BACKDOC/'原生4K同机位白模对照-无声.mp4'
STUDY_QC=BACKDOC/'白模对照记录.json'
CHANGES=[(339,442,1,17,70,'王宫与仪仗'),(472,624,-1,26,107,'运河与炼金街市'),(2630,2675,1,5,29,'报信鸟')]
LENGTH=sum(b-a+1 for a,b,*_ in CHANGES)
def wipe(clay,lit,u,side):
    assert clay.shape==lit.shape==(2160,3840,3)
    if u<=0:return clay
    if u>=1:return lit
    # Seven degrees of slant and a warm 3-pixel optical edge.
    t=.36*u+.64*u*u*(3-2*u)
    mid=-203+(3840+406)*t
    if side<0:mid=3840-mid
    tilt=.111*side
    x0=max(0,int(mid)-185);x1=min(3840,int(mid)+186)
    x0=min(3840,max(0,x0));x1=max(0,min(3840,x1))
    buf=clay.copy()
    if side>0:buf[:,:x0,:]=lit[:,:x0,:]
    else:buf[:,x1:,:]=lit[:,x1:,:]
    if x0>=x1:return buf
    xx=np.arange(x0,x1,dtype=np.float32)[None,:]
    yy=np.arange(2160,dtype=np.float32)[:,None]-1080
    dist=(xx-mid+yy*tilt)*float(side)
    a=np.clip(.5-dist*.17,0.,1.)[:,:,None]
    light=np.float32([.60,.85,1.])[None,None,:]*(np.exp(-abs(dist)/11)[:,:,None]*22.+np.clip(2.20-abs(dist),0,1)[:,:,None]*220.)
    tile=(lit[:,x0:x1,:]*a+buf[:,x0:x1,:]*(1-a))+light
    buf[:,x0:x1,:]=np.clip(tile,0,255).astype(np.uint8)
    return buf
def pair(i,row):
    a,b,side,l,r,title=row
    p=W/'clay'/f'p{i:04d}.png'
    clay,ch=rawfile(p);lit,rec=load_frame(i,False)
    u=(i-a-l)/(r-l)
    mixed=wipe(clay,lit,u,side)
    if u<=0:assert np.array_equal(mixed,clay)
    if u>=1:assert np.array_equal(mixed,lit)
    return mixed,[title,i,p.relative_to(ROOT).as_posix(),ch,rec[1],rec[3],rec[2],round(float(np.clip(u,0.,1.)),6)]
def tests():
    cv2.setNumThreads(2);ids=[];images=[]
    for row in CHANGES:
        a,b,side,l,r,title=row
        for i in (a+1,a+l+round(.46*(r-l)),b-4):
            ids.append(i);im,rec=pair(i,row);images.append(cv2.resize(im,(410,231),interpolation=cv2.INTER_AREA))
    contact(images,ids,ROOT/'work'/'gate'/'studies.jpg',3,410)
def movie(verify_only=False):
    cv2.setNumThreads(2)
    temp=STUDY.with_suffix('.checking.mp4')
    if verify_only:assert temp.is_file()
    pipe=None if verify_only else openpipe(temp,preset='medium',crf=13,threads=3)
    records=[];refs=[]
    try:
        for row in CHANGES:
            for i in range(row[0],row[1]+1):
                im,rec=pair(i,row)
                records.append([len(records)+1]+rec);refs.append(thumb(im))
                if pipe is not None:send(pipe,im)
                if len(records)%24==0:report('DEVELOPMENT',len(records),LENGTH)
    finally:
        if pipe is not None:closepipe(pipe)
    assert len(refs)==len(records)==LENGTH==303
    stream=outputinfo(temp)['streams']
    assert len(stream)==1 and stream[0]['codec_type']=='video' and int(stream[0]['nb_frames'])==LENGTH
    assert stream[0]['width']==3840 and stream[0]['height']==2160 and stream[0]['avg_frame_rate']=='24/1'
    packet=packet_check(temp,LENGTH)
    cmd=[ff,'-nostdin','-v','error','-xerror','-threads','3','-i',str(temp),'-filter_threads','2','-vf','scale=256:144:flags=area:in_range=tv:out_range=tv:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p,extractplanes=y','-pix_fmt','gray','-f','rawvideo','pipe:1']
    frames=np.frombuffer(subprocess.check_output(cmd),dtype=np.uint8).reshape(-1,144,256)
    assert len(frames)==LENGTH
    # Expand the coded BT.709 Y channel exactly once, after the area reduction.
    frames=np.clip((frames.astype(np.float32)-16.)*(255/219.),0,255)
    delta=np.abs(frames-np.array(refs)).mean(axis=(1,2))
    changes=np.mean(abs(np.diff(frames.astype(np.float32),axis=0)),axis=(1,2))
    print('REFERENCE ERROR',delta.mean(),delta.max(),'MIN CHANGE',changes.min(),flush=True)
    assert float(delta.mean())<2.35 and float(delta.max())<4.0 and changes.min()>.01
    temp.replace(STUDY)
    manifest=BACKDOC/'白模与彩色同帧来源.csv'
    with manifest.open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f);w.writerow(['对照短片帧','段落','原曲帧','白模','白模 SHA-256','彩色','彩色 SHA-256','工程','擦拭进度'])
        w.writerows(records)
    writejson(STUDY_QC,dict(sha256=hash256(STUDY),resolution=DIM,rate=24,segments=CHANGES,paired_frames=LENGTH,seconds=LENGTH/24,
        audio_streams=0,fully_decoded=True,packet_check=packet,avg_luma_error=float(np.mean(delta)),max_luma_error=float(np.max(delta)),min_interframe_change=float(changes.min()),manifest=manifest.name))
    report('VERIFIED',STUDY.name,STUDY.stat().st_size)
if __name__=='__main__':
    if 'test' in sys.argv:tests()
    elif 'movie' in sys.argv:movie()
    elif 'verify' in sys.argv:movie(True)
    else:raise SystemExit('Choose test or movie')
