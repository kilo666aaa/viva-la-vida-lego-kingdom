"""Map every master packet to its edit. Validate silent/exact regions and all subtitle timings.
No subjective quality grade is assigned by this test."""
from audit_cut import *
from english_cues import SCORE,BYFRAME,SRT
import itertools,re,hashlib
def packetmap(p):
    d=json.loads(subprocess.check_output([probe,'-v','error','-select_streams','v:0','-show_packets',
        '-show_entries','packet=pts,dts,size,data_hash','-show_data_hash','sha256','-of','json',str(p)]))['packets']
    out=[]
    for j,row in enumerate(sorted(d,key=lambda x:x['pts'])):
        assert row['pts']==j*1000 and row['data_hash'].startswith('SHA256:') and int(row['size'])>0
        out.append(row['data_hash'].split(':')[1])
    return out
def picturemap(p):
    """For a standalone camera roll versus a joined cut only.
    The concat muxer can insert redundant SPS/PPS before IDRs. Keep all coded slices
    and SEI. Final-to-final comparisons still hash every byte in the original packets.
    """
    stream=subprocess.check_output([ff,'-nostdin','-v','error','-xerror','-i',str(p),'-map','0:v:0','-c:v','copy',
        '-bsf:v','filter_units=remove_types=7|8','-f','framehash','-hash','sha256','pipe:1']).decode('ascii')
    assert '#tb 0: 1/24000' in stream
    pairs=[]
    for row in stream.splitlines():
        if not row or row[0]=='#':continue
        idx,dts,pts,dur,sz,digest=[v.strip() for v in row.split(',')]
        assert idx=='0' and int(sz)>0 and len(digest)==64
        pairs.append((int(pts),digest))
    pairs.sort()
    assert all(t==1000*i for i,(t,d) in enumerate(pairs))
    return [h for t,h in pairs]
def collapse(x):
    data=[]
    for _,g in itertools.groupby(enumerate(x),key=lambda p:p[1]-p[0]):
        arr=list(g);data.append([arr[0][1],arr[-1][1]])
    return data
def cues(p,shift):
    s=p.read_text(encoding='utf-8-sig').strip()
    fields=re.split(r'\n\s*\n',s)
    assert len(fields)==len(SCORE)
    def stamp(x):
        h,m,s,ms=map(int,re.split('[:,]',x))
        return (h*3600+m*60+s)*1000+ms
    spans=[]
    for row,q in zip(fields,SCORE,strict=True):
        i,t,*txt=row.strip().splitlines()
        assert int(i)==q.n and ' '.join(txt)==q.words,(q.n,txt)
        a,b=map(stamp,t.split(' --> '))
        assert abs(a-(q.a-1+shift)*1000/24)<=1.1 and abs(b-(q.b+shift)*1000/24)<=1.1,(a,b,q.n)
        assert b>a and (not spans or spans[-1][1]<=a)
        spans.append([a,b])
    return dict(file=p.name,sha256=hash256(p),count=len(fields),start_ms=spans[0][0],end_ms=spans[-1][1],offset_frames=shift)
def checkrefs(partial=False):
    changes=defaultdict(list);stats=defaultdict(list)
    for a,b,e in zip(cuts('fly'),cuts('clean'),cuts('eng'),strict=True):
        assert (a.a,a.b)==(b.a,b.b)==(e.a,e.b)
        done=lambda p:p.ref.exists() if partial else p.finished()
        if not all(done(x) for x in (a,b,e)):
            assert partial
            continue
        x,y,z=[np.load(c.ref,mmap_mode='r') for c in (a,b,e)]
        assert x.shape==y.shape==z.shape==(a.length,144,256)
        for label,src,ref in [('world',x,y),('complete',z,y)]:
            for i in range(0,len(src),16):
                v=np.abs(src[i:i+16].astype(np.int16)-ref[i:i+16])
                ids=np.nonzero(v.max((1,2)))[0]
                changes[label].extend((ids+i+a.a).tolist())
                stats[label].append(float(v.mean()))
    world={f for a,b in VARS.values() for f in range(a,b+1)}
    alltext=set(BYFRAME)
    assert set(changes['world'])<=world and set(changes['complete'])<=alltext
    per_line=[sum(q.a<=f<=q.b for f in changes['complete']) for q in SCORE]
    per_cue=[sum(a<=f<=b for f in changes['world']) for a,b in VARS.values()]
    if not partial:
        assert min(per_line)>=32 and min(per_cue)>=34,(per_line,per_cue)
    report('EFFECTIVE TEXT',len(changes['world']),len(changes['complete']),per_cue)
    return dict(overlay_frames={k:len(v) for k,v in changes.items()},eligible_frames=dict(world=len(world),complete=len(alltext)),world_per_cue=per_cue,complete_per_cue=per_line,unchanged_outside_cues=True)
def editions():
    report('Checking 3 subtitle cuts and the complete film at packet level')
    results=dict(subs=[cues(SRT,0),cues(SRT.parent/'完整英文歌词-含电影片头偏移.srt',N_HEAD)],refs=checkrefs())
    movies=[*MASTERS,TRACK,FILM]
    fly,clean,eng,film=[packetmap(p) for p in movies]
    assert len(film)==TOTAL and len(fly)==len(clean)==len(eng)==END
    assert film[N_HEAD:N_HEAD+END]==fly
    reel=picturemap(FILM)
    roll=sum([picturemap(W/(n+'.mp4')) for n in ['welcome','workshop']],[])
    assert roll==reel[:N_HEAD] and picturemap(W/'epilogue.mp4')==reel[N_HEAD+END:SIGNAL_AT]
    assert picturemap(W/'signet.mp4')==reel[SIGNAL_AT:] and packetmap(SIGN_PRINT)==film[SIGNAL_AT:]
    assert picturemap(EARLY)==picturemap(W/'welcome.mp4')
    assert packetmap(EARLY)==film[:N_CALL]
    assert packetmap(PREVIEW)==film[:N_HEAD]
    assert packetmap(FOREWORD)==film[:FOYER_END]
    assert all(readjson(QC/(p.stem+'.review.json'))['sha256']==hash256(p) for p in (EARLY,PREVIEW,FOREWORD,program('tail')[0],SIGN_PRINT,SIGN_CLIP))
    auth=readjson(QC/'片头无配乐与正片入点.json')
    assert auth['first_music_frame']==529 and auth['first_music_sample']==970200 and auth['intro_score_tracks']==0 and auth['voice_and_effects_only']
    assert auth['film_music_pcm_sha256']==auth['source_pcm_sha256'] and auth['intro_frames']==N_HEAD
    assert auth['voice_effects_sum_max_error']<.000115
    scenes=[]
    for roll in ['welcome','workshop']:
        for frame,src in readjson(W/(roll+'.json'))['frames']:
            assert len(src)==1+int(frame>=AIR_START)
            assert Path(src[0][0]).parent.name==segment(frame)
            if len(src)>1:assert Path(src[1][0]).parent.name=='kingdom_pov'
            scenes.append(frame)
    assert scenes==list(range(1,529))
    enabled={f for a,b in VARS.values() for f in range(a,b+1)}
    diff=[i for i,(x,y) in enumerate(zip(fly,clean),1) if x!=y]
    assert set(diff)<=enabled
    assert sum(b-a+1 for a,b in VARS.values())==601 and len(diff)>530
    aac=[original_sound.payload(m,'0:a:0','copy') for m in movies[:3]]
    assert len(set(aac))==1
    ledger=readjson(QC/'双画轨与无损原音.json')
    assert ledger['file']==SOUND_MASTER.name and ledger['sha256']==hash256(SOUND_MASTER)
    assert ledger['source_pcm_s16le_sha256']==ledger['mkv_pcm_s16le_sha256'] and ledger['decoded_both_streams']
    for t in movies:
        d=readjson(QC/(t.stem+'.review.json'));assert d['sha256']==hash256(t)
        assert not d['scan']['lost_motion']
        end_black=set(range(END-15,END+1))
        if t==FILM:
            allowed_black={n+N_HEAD for n in end_black}|set(range(N_HEAD-2,N_HEAD+1))|set(range(N_HEAD+END+1,N_HEAD+END+5))|set(range(TOTAL-9,TOTAL+1))|set(range(SIGNAL_AT-3,SIGNAL_AT+LIT))
        else:allowed_black=end_black
        black=d['scan']['black']
        assert set(black)<=allowed_black,(t.name,black)
    results.update(exact_film_song_packets=END,exact_foyer_packets=FOYER_END,exact_welcome_packets=N_CALL,
        camera_roll_method='SHA256, H264 packets excluding SPS/PPS, SEI kept',exact_prologue_packets=N_HEAD,first_music_frame=529,intro_input_blender_files=5,first_step=13,second_step=28,both_stopped=36,
        unchanged_song_frames_outside_windows=END-len(enabled),changed_song_packets=len(diff),changed_intervals=collapse(diff),
        aac_song_sha256=aac[0],flac_pcm_sha256=ledger['source_pcm_s16le_sha256'])
    writejson(QC/'各版剪辑与原音对应.json',results)
    report('ALL CUTS MATCH',len(diff),len(enabled),N_CALL,TOTAL)
if __name__=='__main__':
    if '--probe' in sys.argv:
        for p,shift in [(SRT,0),(SRT.parent/'完整英文歌词-含电影片头偏移.srt',N_HEAD)]:print(cues(p,shift),flush=True)
        print(checkrefs(True),flush=True)
    else:editions()

