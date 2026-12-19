"""One sequential background render. Resumable, only missing 4K frames are requested.
The director's source files and the HD cut are read-only.
"""
from uhd_book import *
from datetime import datetime
import time,sys,subprocess,shutil,os,math,statistics,re
BL=os.environ.get('BLENDER') or shutil.which('blender') or r'E:\steam\steamapps\common\Blender\blender.exe'
LOG=PLATES/'batch.jsonl'
BASE={'01_vow':14,'02_ascend':14,'03_court':16,'03_flight':15,'04_sweeper':14,'04_past':17,
 '05_lane':14,'05_fortune':14,'06_trade':14,'06_chant':15,'07_sign':14,'07_keep':14,'08_bells':16,'08_song':14,
 '09_parade':15,'09_omen':17,'10_divide':14,'10_guild':16,'11_gale':16,'11_lock':15,'12_fall':16,'12_crown':14,
 '13_tide':15,'13_wing':15,'14_echo':14,'14_ruby':15,'15_mercy':14,'15_kneel':14,'16_hands':15,'16_gift':14,
 '17_bridge':15,'17_chain':14,'18_home':15,'18_heal':16,'19_return':17,'19_coda':19}
def stamp():return datetime.now().astimezone().isoformat(timespec='seconds')
def info(*items):print(stamp(),*items,flush=True)
def journal(**data):
    e={'time':stamp(),**data}
    with LOG.open('a',encoding='utf8') as f:f.write(json.dumps(e,ensure_ascii=False)+'\n')
def settings():
    p=PLATES/'settings.json'
    o={'scale':1.,'threshold':.096,'min_samples':9,'max_samples':22,'target_sec':10.35,'auto':True}
    if p.exists():o.update(json.loads(p.read_text('utf8')))
    return o
def samples(s):
    opts=settings();original=BASE[s.code]
    choice=original*opts['scale']
    if opts['auto'] and LOG.exists():
        records=[json.loads(v) for v in LOG.read_text('utf8').splitlines() if v]
        latest=[v for v in records if v['event']=='done' and v['num']>=15][-5:]
        if latest:
            cost=statistics.median([max(1,e['seconds']/e['num']-1.15)/e['sp'] for e in latest])
            ceiling=max(5,min(24,(opts['target_sec']-1.15)/cost))
            if len(latest)>1:
                choice=min(choice*1.13,ceiling*original/15)
            else:choice=min(choice,ceiling*original/15)
        same=[e for e in records if e.get('code')==s.code and e['event']=='done' and e['num']>=15]
        if same:
            prev=same[-1]
            dt=prev['seconds']/prev['num']
            if dt<=opts['target_sec']*1.24:choice=prev['sp']
            elif dt>opts['target_sec']*1.75:choice=min(choice,max(prev['sp']*.7,prev['sp']*opts['target_sec']/dt))
            else:choice=min(choice,prev['sp'])
    choice=max(opts['min_samples'],min(round(choice),opts['max_samples']))
    return int(opts.get('override',{}).get(s.spec,choice)),opts
def reserve_damaged(p):
    # Only quarantine a partial image from our own renderer, never a source file.
    assert p.parent.parent.parent.resolve()==PLATES.resolve() and re.match('^f[0-9]{4}.png$',p.name)
    target=PLATES/'incomplete'/p.parent.parent.name/p.parent.name
    target.mkdir(exist_ok=True,parents=True)
    dest=target/(p.stem+'_'+str(time.time_ns())+'.partial')
    assert dest.resolve().is_relative_to(PLATES.resolve())
    p.rename(dest)
def missing(s):
    return [f for f in s.frames() if not png_ok(s.file(f))]
def render(s):
    failures=[]
    for attempt in range(3):
        ids=missing(s)
        if not ids:return True
        for f in ids:
            if s.file(f).exists():reserve_damaged(s.file(f))
        sp,o=samples(s)
        if shutil.disk_usage(ROOT).free<12*1024**3:raise OSError('Less than 12 GiB free on the project volume')
        run_id=str(time.time_ns())
        p=JOBS/f'{s.label}_{run_id}.log'
        env={**os.environ,'OPTIX_CACHE_PATH':str(ROOT/'work'/'optix'),'VIVA_THRESHOLD':str(o['threshold'])}
        if o.get('small_tile') or attempt>=1:env['SMALL_TILE']='1'
        if o.get('cpu_denoise') or attempt>=2:env['CPU_DENOISE']='1'
        if o.get('bounces'):env['VIVA_BOUNCES']=str(o['bounces'])
        cmd=[BL,'-b','--factory-startup','--python-exit-code','1','--python','source/uhd_camera.py','--',f'{s.spec}@{sp}@{s.a}:{s.b}']
        t=time.monotonic()
        with p.open('wb') as out:
            proc=subprocess.Popen(cmd,cwd=ROOT,env=env,stdout=out,stderr=subprocess.STDOUT,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
            info('START',s.label,len(ids),sp,'PID',proc.pid,p.name)
            journal(event='started',job=s.label,code=s.code,log=p.name,sp=sp,frames=ids,alt=s.alt,pid=proc.pid,threshold=o['threshold'])
            rc=proc.wait()
        elapsed=round(time.monotonic()-t,2)
        remaining=missing(s)
        if not remaining:
            journal(event='done',job=s.label,code=s.code,log=p.name,sp=sp,frames=ids,alt=s.alt,num=len(ids),seconds=elapsed,exit_code=rc)
            info('OK',s.label,len(ids),elapsed,round(elapsed/len(ids),2),'s/frame')
            return True
        failures.append((rc,remaining[:5],p.name))
        info('RETRY',s.label,rc,len(remaining),p.name)
        journal(event='incomplete',job=s.label,code=s.code,log=p.name,sp=sp,alt=s.alt,missing=remaining,seconds=elapsed,exit_code=rc)
    info('PENDING',s.label,failures)
    return False
def main():
    if '--after' in sys.argv:
        import psutil
        pid=int(sys.argv[sys.argv.index('--after')+1])
        try:
            prev=psutil.Process(pid)
            if prev.name().lower()=='blender.exe' and 'uhd_camera.py' in ' '.join(prev.cmdline()):
                info('Waiting for the first in-progress camera pair',pid)
                prev.wait()
        except psutil.NoSuchProcess:pass
    todo=list(slate())
    if '--only' in sys.argv:
        names=sys.argv[sys.argv.index('--only')+1:];todo=[s for s in todo if s.spec in names]
    if '--review' in sys.argv:todo.sort(key=lambda s:not s.alt)
    errors=[]
    for seg in todo:
        for part in seg.jobs():
            if not render(part):errors.append(part.label)
        info('SEGMENT',seg.label,'ready' if not missing(seg) else 'needs review')
    print('CHECK TOTAL',tally(),flush=True)
    if errors:raise RuntimeError('Pending jobs '+str(errors))
    info('ALL SHOTS COMPLETE')
if __name__=='__main__':main()

