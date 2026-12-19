"""Speech for the two short bookends only. No song or media is transmitted for TTS."""
from pathlib import Path
import asyncio,sys,json,time,os
import edge_tts
ROOT=Path(__file__).resolve().parents[1]
STUDIO=ROOT/'work'/'voices'
STUDIO.mkdir(exist_ok=True,parents=True)
async def record(label,txt,voice='Yunxi',rate='-5%',pitch='-3Hz'):
    path=STUDIO/(label+'.mp3');words=[]
    if path.is_file() and path.with_suffix('.json').exists() and json.loads(path.with_suffix('.json').read_text('utf8'))['params']==[txt,voice,rate,pitch]:return
    for j in range(3):
        try:
            tts=edge_tts.Communicate(txt,'zh-CN-'+voice+'Neural',rate=rate,pitch=pitch,boundary='WordBoundary',connect_timeout=12,receive_timeout=30)
            words=[]
            with path.with_suffix('.new').open('wb') as out:
                async for p in tts.stream():
                    if p['type']=='audio':out.write(p['data'])
                    elif p['type']=='WordBoundary':
                        words.append([p['text'],round(p['offset']/1e7,4),round(p['duration']/1e7,4)])
            assert path.with_suffix('.new').stat().st_size>4500
            path.with_suffix('.new').replace(path)
            path.with_suffix('.json').write_text(json.dumps(dict(params=[txt,voice,rate,pitch],words=words),ensure_ascii=False,indent=1),encoding='utf8')
            print(path.name,path.stat().st_size,words[:2],words[-2:],flush=True)
            return True
        except Exception as e:
            print(label,j,str(e)[:200],flush=True)
            await asyncio.sleep(1.5+j)
    return False
async def main():
    if len(sys.argv)==1:
        for v in ['Yunxi','Yunjian','Xiaoxiao']:
            await record('hook_'+v,'拿走一块积木，能让一个王国倒下吗？',v,'-5%','-5Hz')
    else:
        from prelude_text import LIST
        for ll,params in LIST.items():
            if 'all' in sys.argv or ll in sys.argv:assert await record(ll,*params)
if __name__=='__main__':asyncio.run(main())
