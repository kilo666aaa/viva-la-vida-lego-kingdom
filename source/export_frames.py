"""Extract frame-accurate, unannotated stills from the release streams for quick review."""
from book import ROOT,OUT,DATA,CHECK,BRANCHES,tc
from reel import FILE
from cut import ff
from verify import hash256
from pathlib import Path
import os,shutil,subprocess,struct,json
stills=[(429,'日光王宫'),(513,'运河与市集'),(601,'炼金摊前'),(799,'王都和船队'),(2323,'双龙与山城'),(2675,'小鸟的眼睛'),(4741,'拱桥归来'),(5296,'积木飞字'),(5398,'女孩和小鸟'),(5556,'三桅船'),(5744,'万家灯火')]
plates=[(135,'河港的模型与成片'),(609,'积木字的模型与成片'),(884,'帆船的模型与成片')]
def export():
    temp=ROOT/'work'/'extract'
    temp.mkdir(exist_ok=True,parents=True)
    dst=DATA/'成片截帧'
    dst.mkdir(exist_ok=True,parents=True)
    log=[]
    for src,names,label in [(OUT/BRANCHES[0],stills,'正片'),(FILE,plates,'幕后')]:
        assert sorted(names)==names
        expr="select='"+"+".join(f'eq(n,{f-1})' for f,t in names)+"'"
        subprocess.run([ff,'-hide_banner','-v','error','-nostdin','-y','-xerror','-i',str(src),'-an','-vf',expr,'-fps_mode','vfr','-frames:v',str(len(names)),'-c:v','png','-compression_level','6',str(temp/(label+'_%02d.png'))],check=True)
        for i,(f,t) in enumerate(names,1):
            p=temp/f'{label}_{i:02d}.png'
            f2=dst/f'{label}-{i:02d}-{t}-F{f:04d}.png'
            with p.open('rb') as h:
                h.seek(16);assert struct.unpack('>II',h.read(8))==(1920,1080)
            shutil.copyfile(p,f2)
            assert hash256(p)==hash256(f2)
            log.append({'file':f2.name,'master':src.name,'frame':f,'timecode':tc(f),'sha256':hash256(f2)})
        print('STILLS',len(names),flush=True)
    (CHECK/'成片截帧.json').write_text(json.dumps(log,ensure_ascii=False,indent=2),encoding='utf8')
if __name__=='__main__':export()

