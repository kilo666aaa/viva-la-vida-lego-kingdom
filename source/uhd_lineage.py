"""Freeze one audit trail for this specific native 4K cut. No proxy files or HD renders.
--probe reports coverage while the cameras are still running. The default is a full SHA-256 pass.
"""
from cinema import *
from collections import Counter,defaultdict
import re,io
def rp(p):
    return Path(p).relative_to(ROOT).as_posix()
def lines(p):
    for n,x in enumerate(p.read_text('utf8').splitlines(),1):
        if x.strip():yield n,json.loads(x)
def history():
    seen={};sources=PLATES/'passes.jsonl'
    for n,j in lines(sources):
        assert tuple(j['resolution'])==DIM
        for f in j['rendered']:
            key=(j['source'],f)
            seen[key]=('CYCLES',j['device'],j['samples'],j['denoiser'],rp(sources)+f'#{n}')
    # Stop/resume can leave a fully written frame before the batch summary is appended.
    # Only count these if Blender's per-frame log names the precise PNG and camera.
    logs=[ROOT/'work'/'uhd_coda.log',*sorted(JOBS.glob('*.log'))]
    for file in logs:
        if not file.exists():continue
        spec=None;saved=None;dev='';samples=''
        for line,txt in enumerate(file.read_text('utf8',errors='replace').splitlines(),1):
            if txt.startswith('START '):
                parts=txt.split()
                if len(parts)<3 or not parts[2].isdigit():continue
                spec=parts[1].lstrip('+');samples=int(parts[2]);dev=''
            if txt.startswith('CAMERA ') and '3840 2160' in txt:dev=txt.split()[-1]
            if 'Saved: ' in txt:saved=txt.split('Saved: ',1)[1].strip().strip("'\"").replace('\\','/')
            if not spec or not saved or not txt.startswith('FRAME '):continue
            tokens=txt.split()
            if len(tokens)<3 or tokens[1].lstrip('+')!=spec or not tokens[2].isdigit():continue
            f=int(tokens[2])
            for alt in (False,True):
                s=Span(spec,f,f,alt)
                key=(rp(s.scene),f)
                if key not in seen and saved.lower()==s.file(f).as_posix().lower():
                    seen[key]=('CYCLES',dev,samples,'',rp(file)+f'#{line}')
    inserts={}
    journal=W/'insert_passes.jsonl'
    for line,j in lines(journal):
        if 'frames' not in j:continue
        assert tuple(j['resolution'])==DIM
        kind=j['action']
        for f in j['frames']:
            p=W/'clay'/f'p{f:04d}.png' if kind=='plaster' else W/kind/f'f{f:04d}.png'
            inserts[rp(p)]=(j['source'],f,j['engine'],j.get('device',''),j.get('samples',''),'',rp(journal)+f'#{line}')
    return seen,inserts
def save_csv(path,head,rows):
    stage=path.with_suffix('.stage.csv')
    with stage.open('w',newline='',encoding='utf-8-sig') as fp:
        w=csv.writer(fp);w.writerow(head);w.writerows(rows)
    stage.replace(path)
def trace(probe=False):
    passes,extra=history()
    use=defaultdict(set);frames={};packs=defaultdict(set)
    skipped=0;rolls=[]
    for part in batch('fly','clean','eng'):
        if not part.finished():
            if probe:skipped+=1;continue
            raise FileNotFoundError(part.id)
        d=readjson(part.side)
        if not probe:assert hash256(part.packet)==d['sha256']
        assert tuple(d['source_resolution'])==DIM
        rolls.append((part.id,part.a,part.b,d['bytes'],d['sha256']))
        for i,row in zip(part.frames(),d['frames'],strict=True):
            f,p,m,h,sz=row
            assert f==i and p==rp(FILES[part.verse][i]) and m==rp(SOURCES[part.verse][i])
            assert frames.setdefault(p,(m,f,h.lower(),sz))==(m,f,h.lower(),sz)
            packs[p].add(part.id)
    for tag in ('fly','clean','eng'):
        for part in cuts(tag):
            for f in part.frames():use[rp(FILES[part.verse][f])].add(tag)
    inserts=[];filmframes=set();tailcounts=Counter()
    for sn,a,b,offset in [('welcome',1,N_CALL,0),('workshop',N_CALL+1,N_HEAD,0),('epilogue',1,N_TAIL,N_HEAD+END),('signet',1,N_SIGN,SIGNAL_AT)]:
        if probe and not (W/(sn+'.mp4')).exists():continue
        d=readjson(W/(sn+'.json'))
        assert d['camera_range']==[a,b] and len(d['frames'])==b-a+1
        if not probe:assert d['sha256']==hash256(W/(sn+'.mp4'))
        rolls.append((sn,a,b,d['bytes'],d['sha256']))
        for expected,(i,assets) in zip(range(a,b+1),d['frames'],strict=True):
            assert i==expected and i+offset not in filmframes
            filmframes.add(i+offset)
            for row in assets:
                if row is None:continue
                if isinstance(row[0],int):
                    f,p,m,h,sz=row
                    assert p==rp(FILES[False][f]) and m==rp(SOURCES[False][f])
                    if not probe or p in frames:assert frames[p]==(m,f,h.lower(),sz)
                    kind='正片复用'
                else:
                    p,h=row[:2]
                    m,f=extra[p][:2]
                    kind=Path(p).parent.name
                    sz=(ROOT/p).stat().st_size
                    assert frames.setdefault(p,(m,f,h.lower(),sz))==(m,f,h.lower(),sz)
                use[p].add(sn);packs[p].add(sn)
                inserts.append([i+offset,tc(i+offset),sn,kind,m,f,p,h.lower()])
                tailcounts[kind]+=1
    expected=[(rp(s.file(f)),rp(s.scene),f) for s in slate() for f in s.frames()]
    available=[(p,m,f) for p,m,f in expected if png_ok(ROOT/p)]
    missing=[p for p,m,f in available if (m,f) not in passes]
    report('NATIVE',len(available),'of',len(expected),'missing log (incl current)',len(missing),'packets outstanding',skipped,'bookend frames',len(filmframes))
    if missing:report('LOGS',missing[0],missing[-1])
    report('INSERT LAYERS',dict(tailcounts))
    if probe:return
    assert len(available)==len(expected)==6396 and not missing
    assert len(filmframes)==N_HEAD+N_TAIL+N_SIGN
    assert all(k in frames for k in use) and len(frames)==len(use)
    assert all(sum(t in v for v in use.values())==END for t in ('fly','clean','eng'))
    native={p for p,_,_ in expected}
    rows=[];models={};total=0;hist=Counter();workers=Counter();fallback=0
    for j,(p,(m,f,h,sz)) in enumerate(sorted(frames.items()),1):
        img=ROOT/p;scene=ROOT/m;isbody=p in native
        assert scene.suffix=='.blend' and scene.is_file() and img.stat().st_size==sz and png_ok(img),p
        assert hash256(img).lower()==h,p
        if m not in models:models[m]=(scene.stat().st_size,hash256(scene).lower())
        if isbody:
            engine,device,sp,dn,record=passes[m,f]
            if '.log#' in record:fallback+=1
        else:
            mm,fframe,engine,device,sp,dn,record=extra[p]
            assert (mm,fframe)==(m,f)
        hist[str(sp or 'workbench')]+=1;workers[engine]+=1
        total+=sz
        rows.append(['正片' if isbody else '片头片尾',f,tc(f) if isbody else '',m,p,*DIM,sz,h,engine,sp,device,dn,record,
            ' '.join(sorted(use[p])),' '.join(sorted(packs[p]))])
        if j%600==0:report('HASHED',j,len(frames))
    export=QC/'帧来源'
    export.mkdir(exist_ok=True)
    save_csv(export/'原生像素与相机来源.csv',['部分','工程帧','正片时码','三维工程','原始帧','宽','高','字节数','SHA256','引擎','最高采样数','设备','降噪','渲染记录与行号','使用版本','成片分段'],rows)
    save_csv(export/'片头片尾逐层对应.csv',['电影帧','电影时码','段落','分层','三维工程','工程帧','原始帧','SHA256'],inserts)
    save_csv(export/'三维工程校验.csv',['相对项目根路径','字节数','SHA256'],[[p,*k] for p,k in sorted(models.items())])
    save_csv(export/'成片分段校验.csv',['段名','首帧','末帧','字节数','SHA256'],rolls)
    meta=dict(resolution=DIM,rate=FPS,all_native_png=len(frames),byte_count=total,song_unique=6396,shared=END-601,
        each_song_cut=END,alternate=601,film_frames=TOTAL,head_frames=N_HEAD,tail_frames=N_TAIL,signature_frames=N_SIGN,
        other_native_png=len(frames)-6396,bookend_layers=tailcounts,model_count=len(models),packets=len(rolls),evidence_from_resumed_logs=fallback,
        engine_counts=workers,sample_limits=hist,all_sha256_identical=True)
    writejson(export/'核验.json',meta)
    report('VERIFIED ORIGINS',meta)
if __name__=='__main__':trace('--probe' in sys.argv)

