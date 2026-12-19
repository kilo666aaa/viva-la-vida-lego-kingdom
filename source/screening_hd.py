"""Full length 1080p screening from real RGB render passes.
One named intro, one continuous song and one coda. Prefer 2160p for complete
rolls. A complete 1080p roll takes over when the high resolution camera is still
busy. No workprint, video proxy, viewport, clay pass, resynthesis or upscaling.
This module never writes any files into the UHD camera or packet directories.
"""
from cinema import *
from curtain import rolls,REPRISE
import audit_cut,cut,uhd_encode,struct
from functools import lru_cache
from collections import Counter
FOLDER=ROOT/'work'/'screening'
FOLDER.mkdir(exist_ok=True,parents=True)
HD=(1920,1080)
FINAL=OUT/'00-最后一块金砖-电影版-1080p.mp4'
MEDIA=W/'assembled_signed.wav'
PROOF=OUT/'工程资料'/'电影版放映检查'
PROOF.mkdir(exist_ok=True,parents=True)
@lru_cache(maxsize=2)
def hd_frames(verse):
    result=cut.frames(verse)
    assert set(result)==set(range(1,END+1))
    return result
def reduce(im):
    assert im.dtype==np.uint8 and im.shape==(2160,3840,3)
    # Exact four-sample integration. Do not sharpen high contrast plastic edges.
    return cv2.resize(im,HD,interpolation=cv2.INTER_AREA)
def record(p,sha):
    rel=p.relative_to(ROOT).as_posix()
    assert rel.startswith(('work/large_format/clean/','work/large_format/lyric/','work/premiere/','renders/','lyric_renders/'))
    assert not any(w in rel.lower() for w in ['clay','plaster','dailies','whitebox','proof','preview','before','retired'])
    return [rel,sha,p.stat().st_size,p.stat().st_mtime_ns]
def body_image(fr,verse,native):
    if native:
        im,row=load_frame(fr,verse)
        return reduce(im),[record(FILES[verse][fr],row[3])]
    assert fr>763
    p=hd_frames(verse)[fr]
    if p.parent.name!=SOURCES[verse][fr].stem:raise ValueError(p)
    buf=np.fromfile(str(p),np.uint8)
    im=cv2.imdecode(buf,cv2.IMREAD_COLOR)
    assert im.shape==(1080,1920,3)
    return cut.tone(im,fr),[record(p,hashlib.sha256(buf).hexdigest())]
def intro_image(i):
    im,refs=plate(i)
    return reduce(im),[record(ROOT/p,h) for p,h in refs]
def end_image(f,availability):
    source,k=rolls(f)
    if source=='body':
        im,refs=body_image(k,False,availability[f])
    else:
        raw,entry=local_img(k,source)
        im=reduce(tone(raw));refs=[record(ROOT/entry[0],entry[1])]
    if f<=13:im=cv2.convertScaleAbs(im,alpha=.014+.986*ramp(f,1,13))
    if f>698:im=cv2.convertScaleAbs(im,alpha=1.-ramp(f,698,719))
    return im,refs
def movie(path,n):
    m=outputinfo(path);v=m['streams'][0]
    assert int(v['nb_frames'])==n and (v['width'],v['height'])==HD
    assert v['avg_frame_rate']=='24/1' and v['r_frame_rate']=='24/1' and v['time_base']=='1/24000' and float(v['start_time'])==0
    assert v['codec_name']=='h264' and v['pix_fmt']=='yuv420p' and v['color_space']==v['color_transfer']==v['color_primaries']=='bt709'
    assert abs(float(v['duration'])-n/FPS)<.0001
    return m
def intact(key,full=False):
    path=FOLDER/(key+'.mp4');aux=path.with_suffix('.json');ref=path.with_suffix('.npy')
    if not all(p.exists() for p in [path,aux,ref]):return False
    meta=readjson(aux)
    if path.stat().st_size!=meta['size']:return False
    if full:
        assert hash256(path)==meta['sha256']
        assert hash256(ref)==meta['reference_sha256']
    for row in meta['sources']:
        for part in row:
            p=ROOT/part[0]
            if not p.is_file():return False
            st=p.stat()
            if st.st_mtime_ns!=part[3] or st.st_size!=part[2]:return False
    return True
def encode_screen(key,start,end,render,credits):
    if intact(key):return
    init()
    if cut.vig is None:cut.tone(np.zeros((1080,1920,3),np.uint8))
    n=end-start+1
    target=FOLDER/(key+'.mp4');mid=target.with_suffix('.stage.mp4')
    cmd=[ff,'-v','error','-xerror','-nostdin','-y','-f','rawvideo','-pix_fmt','bgr24','-s:v','1920x1080','-r','24','-i','pipe:0',
        '-filter_threads','1','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709',
        '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-an','-c:v','libx264','-threads','4','-preset','medium','-crf','13',
        '-profile:v','high','-x264-params','keyint=72:min-keyint=12:bframes=3:open-gop=0:aq-mode=3:aq-strength=0.85:colorprim=bt709:transfer=bt709:colormatrix=bt709',
        '-video_track_timescale','24000','-movie_timescale','24000','-movflags','+faststart',str(mid)]
    report('BEGIN SCREENING',key,n)
    t=time.monotonic();pr=subprocess.Popen(cmd,stdin=subprocess.PIPE);refs=[];source=[]
    try:
        with ThreadPoolExecutor(2) as pool:
            for i,(im,files) in enumerate(pool.map(render,range(start,end+1),buffersize=3),start):
                if i%120==0:report('IMAGE',key,i)
                assert im.shape==(1080,1920,3)
                refs.append(thumb(im));source.append(files)
                pr.stdin.write(memoryview(im))
    finally:closepipe(pr)
    movie(mid,n);packet_check(mid,n)
    mid.replace(target);ref=target.with_suffix('.npy')
    np.save(str(ref),np.stack(refs))
    writejson(target.with_suffix('.json'),dict(length=n,start=start,end=end,credit=credits,sha256=hash256(target),size=target.stat().st_size,sources=source,reference_sha256=hash256(ref)))
    report('CONFORMED',key,n,round(n/(time.monotonic()-t),2),'fps')
def body(selected=None):
    for seg in cuts('fly'):
        if selected and seg.id not in selected:continue
        is4k=seg.ready();key=seg.id+('_2160' if is4k else '_1080')
        encode_screen(key,seg.a,seg.b,lambda f:body_image(f,seg.verse,is4k),'UHD' if is4k else 'HD')
def resolve_body():
    keys=[]
    for seg in cuts('fly'):
        key=seg.id+'_2160'
        if not intact(key):key=seg.id+'_1080'
        assert intact(key),key
        keys.append(key)
    return keys
def enddata():
    avail={};flags=[]
    for a,b,s,k,_ in REPRISE:
        native=(s!='body' or all(png_ok(FILES[False][j])for j in range(k,k+b-a+1)))
        flags.append(str(int(native)))
        avail.update({f:native for f in range(a,b+1)})
    return 'ending_'+''.join(flags),avail
def end():
    key,avail=enddata()
    encode_screen(key,1,N_TAIL,lambda f:end_image(f,avail),dict(Counter('UHD' if v else 'HD' for v in avail.values())))
def begin(item):
    a,b={'start':(1,N_CALL),'spell':(N_CALL+1,INTRO_B),'jump':(INTRO_B+1,N_HEAD)}[item]
    assert ready(a,b)
    encode_screen(item,a,b,intro_image,'UHD')
def playlist():
    key,_=enddata()
    if not intact(key):
        key=next(p.stem for p in sorted(FOLDER.glob('ending_*.json'),reverse=True)if intact(p.stem))
    return ['start','spell','jump',*resolve_body(),key,'signet']
def data(paths):
    rows=[];refs=[];sources=[];counts=Counter()
    for key in paths:
        assert intact(key,True),key
        meta=readjson(FOLDER/(key+'.json'));n=meta['length']
        rows.append((FOLDER/(key+'.mp4'),n));refs.append((FOLDER/(key+'.npy'),n,key))
        for row in meta['sources']:
            counts['UHD' if row[0][0].startswith('work/') else 'HD']+=1
            sources.append(row)
    assert len(sources)==TOTAL and sum(counts.values())==TOTAL
    assert all(('work/premiere/'+segment(i+1)+'/') in row[0][0] for i,row in enumerate(sources[:N_HEAD]))
    assert sum(len(row)==2 for row in sources)==N_HEAD-AIR_START+1
    for f in range(1,END+1):
        fn=sources[N_HEAD+f-1][0][0]
        assert fn.endswith('/f%04d.png'%f)
        assert fn in (FILES[True][f].relative_to(ROOT).as_posix(),hd_frames(True)[f].relative_to(ROOT).as_posix())
    return rows,refs,sources,counts
def chapter_file():
    p=FOLDER/'screening.ffmeta';lines=[';FFMETADATA1']
    for a,b,t in meta_rows(True):lines.extend(['[CHAPTER]','TIMEBASE=1/24',f'START={a}',f'END={b}','title='+t])
    p.write_text('\n'.join(lines)+'\n','utf8')
    return p
def verifychapters(path):
    cc=json.loads(subprocess.check_output([probe,'-v','error','-show_entries','chapter=start_time,end_time:chapter_tags=title','-of','json',str(path)]))['chapters']
    for c,(a,b,t) in zip(cc,meta_rows(True),strict=True):
        assert abs(float(c['start_time'])-a/FPS)<.002 and abs(float(c['end_time'])-b/FPS)<.002 and c['tags']['title']==t
    return cc
def finish():
    assert ready(1,N_HEAD),'The first or a later frame of a shot predates its Blender scene.'
    keys=playlist();rows,refs,sources,counts=data(keys)
    assert concat_list(FOLDER/'screening.ffconcat',rows)==TOTAL
    path=FOLDER/'proof.mp4'
    cmd=[ff,'-hide_banner','-nostdin','-v','warning','-xerror','-y','-f','concat','-safe','0','-i',str(FOLDER/'screening.ffconcat'),
            '-i',str(MEDIA),'-f','ffmetadata','-i',str(chapter_file()),'-map','0:v:0','-map','1:a:0','-map_chapters','2','-map_metadata','2',
            '-c:v','copy','-c:a','aac','-b:a','320k','-ar','44100','-ac','2','-movie_timescale','24000','-video_track_timescale','24000',
            '-metadata','title=最后一块金砖 · The Last Gold Brick | Viva La Vida','-metadata','artist=Coldplay','-metadata','comment=Blender | 1920 x 1080 | 24 fps',
            '-movflags','+faststart',str(path)]
    subprocess.run(cmd,check=True)
    report('VERIFY HD',TOTAL,counts)
    mm=movie(path,TOTAL);pk=packet_check(path,TOTAL);cc=verifychapters(path)
    aud=mm['streams'][1]
    assert aud['codec_name']=='aac' and int(aud['sample_rate'])==S and aud['channels']==2 and abs(float(aud['duration'])-TOTAL/24)<.051
    audit_cut.QC=PROOF
    scan=audit_cut.scan('HD',path,refs)
    sync=audit_cut.audioaudit('feature',path,MEDIA)
    assert scan['avg_diff']<1.45 and scan['max_diff']<2.80 and not scan['lost_motion'],scan
    for test in (sync,sync['song']):
        assert test['max_abs_delay_samples']<11 and test['min_correlation']>.954,test
    assert not any(63<f<TOTAL-30 and not (N_HEAD+5785<=f<=N_HEAD+END+3 or SIGNAL_AT-3<=f<SIGNAL_AT+LIT) for f in scan['black']),scan['black']
    note=dict(path=FINAL.name,sha256=hash256(path),rate=24,frames=TOTAL,clip_sources=keys,sizes=counts,upscaling=False,clay=False,video=mm,
              packets=pk,chapters=cc,scan=scan,sync=sync,voice=readjson(QC/'片头对白与口型.json')['credit'],audio_master=hash256(MEDIA))
    writejson(FOLDER/'compiled.json',note)
    (PROOF/'proof.frames.csv').replace(PROOF/'放映版逐帧复核.csv')
    writejson(PROOF/'放映版画面与声音.json',note)
    writejson(PROOF/'放映版底片清单.json',sources)
    if FINAL.exists():
        assert (FOLDER/'previous.mp4').resolve().is_relative_to(FOLDER.resolve())
        shutil.copyfile(FINAL,FOLDER/'previous.mp4')
    path.replace(FINAL)
    assert hash256(FINAL)==note['sha256']
    report('SAVED',FINAL,TOTAL,scan['avg_diff'],scan['max_diff'],sync['min_correlation'],sync['max_abs_delay_samples'],counts)
if __name__=='__main__':
    for task in sys.argv[1:]:
        if task in ('start','spell','jump'):begin(task)
        elif task=='body':body()
        elif task=='ending':end()
        elif task=='finish':finish()
        elif task=='smoke':body(['0001-0187_s',next(iter(cuts('fly'))).id,'4012-4178_s'])
        else:raise ValueError(task)
