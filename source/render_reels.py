"""Render verified shot packs, one GPU job at a time. Resume with the same names."""
import os,sys,time,subprocess,json,datetime,shutil
from pathlib import Path
home=Path(__file__).resolve().parents[1]
os.chdir(home)
os.environ['OPTIX_CACHE_PATH']=str(home/'work'/'optix')
bl=os.environ.get('BLENDER',r'E:\steam\steamapps\common\Blender\blender.exe')
def log(*args):print(datetime.datetime.now().isoformat('seconds') if False else datetime.datetime.now().strftime('%H:%M:%S'), *args,flush=True)
def render(pack):
    name,*opts=pack.split('@')
    verse=name.startswith('+')
    tag=name
    if verse:name=name[1:]
    n=int(opts[0]) if opts else 18
    if shutil.disk_usage(home).free<6*1024**3:raise RuntimeError("Insufficient space")
    log('Starting',tag,'samples',n)
    args=[bl,'-b','--factory-startup','--python-exit-code','1','--python','source/film.py','--',name,'production','-','1920',str(n)]
    if verse:args.append('verse')
    path=home/'work'/('prod_'+tag+'.log')
    with path.open('wb') as stream:
        rc=subprocess.run(args,stdout=stream,stderr=subprocess.STDOUT).returncode
    if rc!=0:raise RuntimeError(f'Blender exited {rc} during {name} see {path}')
    info=json.loads((home/('lyric_shots' if verse else 'shots')/(name+'.json')).read_text('utf8'))
    base=home/('lyric_renders' if verse else 'renders')/name
    for i in range(info['first'],info['last']+1):
        fn=base/f'f{i:04d}.png'
        assert fn.stat().st_size>25000,(name,i)
        with fn.open('rb') as f:
            f.seek(-8,2)
            assert f.read(4)==b'IEND',(name,i,'not finished')
    log('Verified PNG range',tag,info['first'],info['last'])
if __name__=='__main__':
    bad=[]
    for pack in sys.argv[1:]:
        try:render(pack)
        except Exception as exc:
            bad.append(pack);log('Failed',pack,str(exc))
    if bad:raise SystemExit('Failed: '+', '.join(bad))
    log('Finished')

