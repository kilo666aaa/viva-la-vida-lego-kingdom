"""Independent trailer. Reads unlettered physical camera plates and freshly modeled title only.
All times are 24fps. No audio is sourced from the MV or its voice actors."""
from uhd_encode import *
from lantern_polish import BASE,DIR,finish as polish,native,engine
from functools import partial
EXTRA=ROOT/'deliver'/'独立预告'
ART=EXTRA/'预告工程'
GEM=ART/'红宝石与片名.blend'
MIX=ART/'桥心石-预告混音.wav'
M4=EXTRA/'02-最后一块金砖-独立预告-原生4K.mp4'
M1=EXTRA/'01-最后一块金砖-独立预告-1080p.mp4'
EDL_RECORDS=[[48,78,"别拿走它"],[172,254,"桥心石"],[274,297,"加冕"],[339,442,"皇宫仪仗"],[443,527,"入城"],[1352,1381,"缺口的花"],[1398,1448,"裂开"],[2637,2675,"星屑唤醒小鸟"],[2676,2732,"龙翼接过鸟翼"],[2378,2473,"断桥"],[3079,3126,"高塔震塌"],[3194,3265,"失冠"],[3294,3343,"陨落"],[3866,3931,"取回金砖"],[4217,4288,"赠花"],[4632,4678,"最后一掷"],[4718,4834,"起桥"],[4986,5074,"等他点头"],[5114,5164,"复位"],[5647,5795,"万家灯火"]]
ACTIONS=[]
for start,end,name in EDL_RECORDS:
    ACTIONS.extend([(k,name) for k in range(start,end+1)])
assert len(ACTIONS)==1361
ROWS=[('first',0,955),('river',955,1361),('jewel',1361,1428)]
def piece(name,s,e):
    out=BASE/(name+'.mp4')
    return out,out.with_suffix('.json'),out.with_suffix('.npy')
def render(name,start,stop):
    out,side,ref=piece(name,start,stop)
    title=name=='jewel'
    n=stop-start
    if title:
        images=[DIR/('f%04d.png'%i) for i in range(1,68)]
        assert all(p.exists() and p.stat().st_mtime_ns>GEM.stat().st_mtime_ns for p in images),'wait for complete camera pass'
        def prepare(i):
            p=images[i]
            raw,h=native(p)
            return polish(raw,i+1),[i+1,p.relative_to(ROOT).as_posix(),GEM.relative_to(ROOT).as_posix(),h,p.stat().st_size]
    else:
        init()
        images=[FILES[False][k] for k,_ in ACTIONS[start:stop]]
        assert all(png_ok(p) for p in images),'missing camera plate'
        assert not any('clay' in str(p).lower() for p in images)
        def prepare(i):return load_frame(ACTIONS[start+i][0],False)
    if out.exists() and side.exists() and ref.exists():
        data=readjson(side)
        if data['stamps']==[[str(p.relative_to(ROOT)),p.stat().st_mtime_ns] for p in images] and data['sha256']==hash256(out):
            report('CURRENT',name);return
    staging=out.with_suffix('.stage.mp4')
    t0=time.monotonic()
    samples=[];takes=[];report('PREPARE',name,n)
    pipe=openpipe(staging,preset='fast',crf=14,threads=5)
    try:
        with ThreadPoolExecutor(1 if title else 2) as pool:
            for i,(frame,row) in enumerate(pool.map(prepare,range(n),buffersize=2 if title else 3)):
                takes.append(row);samples.append(thumb(frame))
                send(pipe,frame)
                if (i+1)%(10 if title else 60)==0:report('PROGRESS',name,i+1,n,round((i+1)/(time.monotonic()-t0),2))
    finally:
        closepipe(pipe)
        if title:engine().close()
    info=movie_ok(staging,n);packet_check(staging,n)
    staging.replace(out)
    np.save(ref,np.array(samples,dtype=np.uint8),allow_pickle=False)
    stamps=[[str(p.relative_to(ROOT)),p.stat().st_mtime_ns] for p in images]
    writejson(side,dict(tag=name,sha256=hash256(out),stamps=stamps,frames=takes,format=info))
    report('READY',name,n,out.stat().st_size,round(time.monotonic()-t0,2))
def assemble():
    import uhd_encode
    uhd_encode.QC=BASE
    rec=[]
    for r in ROWS:
        p,j,_=piece(*r);d=readjson(j)
        assert d['sha256']==hash256(p) and len(d['frames'])==r[2]-r[1]
        rec+=d['frames']
    assert [q[0] for q in rec[:1361]]==[k for k,s in ACTIONS]
    assert [q[0] for q in rec[1361:]]==list(range(1,68))
    assert len(rec)==1428
    assert MIX.is_file()
    join('indietrail',[(piece(*r)[0],r[2]-r[1]) for r in ROWS],MIX,M4,'最后一块金砖 | The Last Gold Brick • 独立预告')
    writejson(BASE/'pictures.json',rec)
def web():
    movie_ok(M4,1428);p=M1.with_suffix('.stage.mp4')
    cmd=[ff,'-v','error','-nostdin','-y','-xerror','-threads','3','-i',str(M4),'-map','0:v:0','-map','0:a:0','-filter_threads','2','-vf','scale=1920:1080:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p','-map_metadata','-1','-map_chapters','-1','-c:v','libx264','-crf','15','-preset','slow','-profile:v','high','-level:v','4.1','-pix_fmt','yuv420p','-threads','7','-maxrate','28M','-bufsize','56M','-x264-params','keyint=72:min-keyint=6:bframes=3:ref=4:open-gop=0','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy','-movie_timescale','24000','-video_track_timescale','24000','-metadata','title=最后一块金砖 | The Last Gold Brick • 独立预告','-movflags','+faststart',str(p)]
    subprocess.run(cmd,check=True)
    assert p.stat().st_size<500_000_000;packet_check(p,1428)
    p.replace(M1)
    report('HD',M1.name,M1.stat().st_size)
def audit():
    import audit_cut as q
    q.QC=BASE
    r0=readjson(BASE/'pictures.json')
    assert len(r0)==1428
    for f,fp,src,h,n in r0:
        assert (ROOT/fp).stat().st_size==n and (ROOT/src).is_file()
        assert 'clay' not in fp.lower() and '白模' not in fp
    out=[]
    channels=[]
    for m,d in [(M4,DIM),(M1,(1920,1080))]:
        info=outputinfo(m);v,a=info['streams']
        assert (v['width'],v['height'])==d and tagged709(info) and v['r_frame_rate']=='24/1'
        assert a['codec_name']=='aac' and a['channels']==2 and int(a['sample_rate'])==44100
        assert int(v['nb_frames'])==1428 and abs(float(a['duration'])-59.5)<.03
        pk=packet_check(m,1428)
        data=q.scan(m.name,m,[(piece(*r)[2],r[2]-r[1],r[0]) for r in ROWS])
        align=q.audioaudit('trailer',m,MIX)
        sound=subprocess.check_output([ff,'-v','error','-i',str(m),'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-']).decode().strip()
        channels.append(sound)
        report(m.name,data,align['max_abs_delay_samples'],align['min_correlation'])
        assert align['max_abs_delay_samples']<9 and align['min_correlation']>.96
        assert data['avg_diff']<1.62 and data['max_diff']<2.95 and not data['lost_motion']
        out.append(dict(file=m.name,sha256=hash256(m),container=info,packets=pk,frames=data,sound=align,aac=sound))
    assert len(set(channels))==1
    writejson(ART/'两版预告核验.json',out)
    report('TRAILER AUDITED',1428,channels[0])
if __name__=='__main__':
    for job in sys.argv[1:]:
        if job in ('assemble','web','audit'):globals()[job]()
        else:render(*next(r for r in ROWS if r[0]==job))

