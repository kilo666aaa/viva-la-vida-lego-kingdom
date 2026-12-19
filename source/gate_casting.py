"""Offline audition and commit. No music, no external API, no identity reference.
A performance JSON directs the 24 fps mouth pass. Commit after listening to the takes.
"""
from gate_performance import *
from gate_audio import make_mix
from uhd_book import INFO,QC
import csv
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def form(name,credit,score,notice='',direct=False):
    records=[];digests={}
    for n,line in enumerate(score):
        fr,beg,end,marks,*options=line
        opts=options[0] if options else {}
        src=opts.get('take',name)
        digests[src]=digest(TAKES/(src+'.wav'))
        # Use absolute take positions (seconds), accepting either syllables or short phrases.
        words=[]
        for i,part in enumerate(marks):
            text,lo,*tail=part
            hi=tail[0] if tail else marks[i+1][1]
            assert beg<=lo<hi<=end+.001
            if i:assert words[-1][2]<=lo+.0001
            words.append([text,lo,hi])
        records.append(dict(frame=fr,range=[beg,end],spans=words,**opts))
    p=C/(name+'-performance.json')
    obj=dict(take=name,credit=credit,cues=records,digests=digests,notice=notice)
    if direct:obj.update(direct=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=1),'utf8')
    return p
def loudness(p):
    cmd=[ff,'-nostdin','-hide_banner','-nostats','-loglevel','info','-i',str(p),'-vn','-filter_threads','1','-af','ebur128=peak=true:framelog=verbose','-f','null','-']
    r=subprocess.run(cmd,check=True,capture_output=True)
    t=r.stderr.decode('utf8',errors='ignore').rsplit('Summary:',1)[-1]
    import re
    return dict(lufs=float(re.search(r'I:\s+([-.0-9]+) LUFS',t)[1]),true_peak_dbfs=float(re.search(r'Peak:\s+([-.0-9]+) dBFS',t)[1]))
def audit(score,voice,rec,vis):
    results=[]
    for idx,item in enumerate(rec):
        start=item['frame_zero_based']+1
        count=round(item['last_word_s']*24)
        stop=start+count-1
        gaps=[round(w[1]-u[1]-u[2],4)for u,w in zip(item['words'],item['words'][1:])]
        voice_window=voice[round((start-1)/24*S):round(stop/24*S)].mean(axis=1)
        level=np.array([rms(x)for x in np.array_split(voice_window,count)])
        features=np.array([vis.get(k,[0,0])[0]for k in range(start,stop+1)])
        cc=[]
        for k in range(-3,4):
            x=np.roll(level,k)
            delta=np.corrcoef(np.sqrt(x.clip(0,None)),features)[0,1]
            cc.append((round(float(delta),4),k))
        best=max(cc)
        beats=int(np.sum((features>.18)&(np.r_[0,features[:-1]]<=.18)))
        quiet=[p for p in timeline(voice_window,threshold=-35) if p[1]-p[0]>.19]
        print(item['spoken'],'frames',start,stop,'peaks',beats,'corr',best,'pauses',quiet,flush=True)
        assert best[0]>.42 and abs(best[1])<=1,(item['spoken'],cc)
        assert np.max(features)>.48
        if idx==0:assert 35<=start<=51 and 56<=stop<=85
        if idx==1:assert 72<=start<=109 and stop<=211
        if idx==2:assert stop<269
        if idx==3:assert 258<=start<=279 and stop<=318
        results.append(dict(line=item['spoken'],frame_first=start,frame_last=stop,motion_and_voice_correlation=best[0],
                  best_delay_frames=best[1],max_annotated_gap_s=max(gaps or [0]),rests_over_190_ms=quiet,opening_cycles=beats))
    return dict(dialogue=results,credit=score['credit'],frame_rate=24,take_sha256=score['digests'],samples=len(voice),rate_hz=S)
def audition(name,commit=False):
    p=C/(name+'-performance.json')
    sc=loadscore(p)
    voice,rec,vis=score_mix(sc)
    checks=audit(sc,voice,rec,vis)
    if sc.get('direct',False):
        from gate_import import straight_copy
        checks['straight_copy']=straight_copy(sc,voice,rec)
    whole,fx=make_mix((voice.copy(),rec))
    out=C/(name+'-dry.wav')
    k=round((rec[0]['frame_zero_based']/24-.127)*S)
    stop=round(13.34*S)
    write(out,voice[k:stop])
    write(C/(name+'-stage.wav'),whole[:round(13.62*S)])
    write(C/(name+'-full.wav'),whole)
    levels={n:loudness(C/(name+'-'+n+'.wav'))for n in ('dry','stage','full')}
    checks['sound']=levels
    print('LEVELS',levels,flush=True)
    checks['raw_wave_hash']=digest(out)
    checks['print_master_hash']=digest(C/(name+'-full.wav'))
    checks['score_sha256']=digest(p)
    assert len(voice)==970200 and np.max(abs(whole))<=.928
    (C/(name+'-test.json')).write_text(json.dumps(checks,ensure_ascii=False,indent=1),'utf8')
    if commit:
        assert all(-19.5<=d['lufs']<=-11.8 and d['true_peak_dbfs']<-.26 for d in levels.values())
        sc_temp=SELECTED.with_suffix('.tmp')
        sc_temp.write_bytes(p.read_bytes());sc_temp.replace(SELECTED)
        x,_,_=score_mix(sc,save=True)
        assert np.allclose(x,voice,atol=3.1e-5)
        checks['mouth_sha256']=digest(D/'mouth.json')
        checks['lines_sha256']=digest(D/'lines.json')
        (QC/'片头对白与口型.json').write_text(json.dumps(checks,ensure_ascii=False,indent=1),'utf8')
        with (INFO/'片头对白时间.csv').open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.writer(f);w.writerow(['段','对白','字词','电影起始秒','电影止点秒','开始帧','结束帧','引擎','录音来源','速度倍率'])
            for i,r in enumerate(rec,1):
                base=r['frame_zero_based']/24
                for text,start,length in r['words']:
                    w.writerow([i,r['spoken'],text,round(base+start,5),round(base+start+length,5),1+math.floor(24*(base+start)),math.ceil(24*(base+start+length)),r['engine'],r['original_sha256'],r['tempo']])
        print('SELECTED',sc['credit'],checks['score_sha256'],flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]:
        if not n.startswith('--'):audition(n,'--commit' in sys.argv)

